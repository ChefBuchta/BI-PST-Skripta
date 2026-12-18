"""Compare the built HTML and its illustrations against the independent PDF input."""

import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

import pymupdf as pdf
from PIL import Image, ImageChops, ImageDraw

from textbook import EDITION, ROOT, SOURCE


def compact(value: str) -> str:
    return "".join(c for c in value.replace("\u00ad", "-") if not c.isspace() and ord(c) >= 32)


class Article(HTMLParser):
    def __init__(self, path: Path):
        super().__init__()
        self.active = False
        self.page = 0
        self.in_page_link = False
        self.toc_link = None
        self.text = defaultdict(list)
        self.toc = []
        self.anchors = set()
        self.crops = []
        self.cards = Counter()
        html = path.read_text(encoding="utf-8")
        assert not re.search(r'<p class="admonition-title">[^\n]*?</p>\s*</div>', html), path
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "article":
            self.active = True
        if not self.active:
            return
        if "id" in a:
            assert a["id"] not in self.anchors, a["id"]
            self.anchors.add(a["id"])
        classes = a.get("class", "").split()
        if "source-page" in classes:
            self.page = int(a["id"].split("-")[1])
            assert a["href"].endswith(f".pdf#page={self.page}")
            self.in_page_link = True
        if "contents-row" in classes:
            self.toc_link = [a["href"], ""]
        if "admonition" in classes:
            self.cards[classes[-1]] += 1
        if "proof" in classes:
            assert tag == "details" and "open" not in a
            self.cards["proof"] += 1
        if "data-crop" in a:
            rect = tuple(map(int, a["data-crop"].split(",")))
            assert rect[0] == self.page
            self.crops.append((rect, a["data-label-masks"], None))
        if tag == "img" and a["src"].startswith("assets/sazba/"):
            rect, masks, _ = self.crops[-1]
            self.crops[-1] = rect, masks, a["src"]

    def handle_data(self, data):
        if self.active and not self.in_page_link:
            self.text[self.page].append(data)
        if self.toc_link is not None:
            self.toc_link[1] += data

    def handle_endtag(self, tag):
        if tag == "a":
            self.in_page_link = False
            if self.toc_link is not None:
                self.toc.append(self.toc_link)
                self.toc_link = None
        if tag == "article":
            self.active = False

    def full_text(self):
        return compact("".join("".join(parts) for parts in self.text.values()))


def verify(source: Path, site: Path) -> None:
    for path in (source, SOURCE, site / "assets/BI-PST-Textbook.pdf"):
        assert hashlib.sha256(path.read_bytes()).hexdigest() == EDITION, path
    files = [site / "organizace.html", *sorted(site.glob("kapitola-*.html"))]
    pages = {}
    crops = defaultdict(list)
    articles = {file.name: Article(file) for file in files}
    subsections = {file.name: Article(file) for file in site.glob("oddil-*.html")}
    destinations = articles | subsections
    index = json.loads((site / "search/search_index.json").read_text(encoding="utf-8"))
    indexed = {doc["location"].partition("#")[0] for doc in index["docs"]}
    assert {*destinations, "index.html"} <= indexed, "Chybějící stránka v indexu vyhledávání."
    cards = Counter()
    for article in articles.values():
        cards.update(article.cards)
        for number, parts in article.text.items():
            if number:
                assert number not in pages, number
                pages[number] = compact("".join(parts))
        for rect, masks, path in article.crops:
            crops[rect[0]].append((rect[1:], masks, path))
    cover = Article(site / "index.html")
    failures = []
    with pdf.open(source) as doc:
        assert set(pages) == set(range(5, len(doc) + 1))
        title_text = compact("".join(cover.text[0]))
        for block in doc[0].get_text("blocks")[:8]:
            assert compact(block[4]) in title_text, block[4]
        outline = doc.get_toc(False)
        links = [(p, link) for p in list(doc)[:4] for link in p.get_links()]
        assert len(links) == len(cover.toc) == len(outline)
        subsection_texts = defaultdict(list)
        for (page, link), (url, label), (level, _, target, dest) in zip(links, cover.toc, outline):
            file, anchor = url.split("#")
            assert anchor in destinations[file].anchors
            assert dest["nameddest"] == link["nameddest"]
            assert anchor == dest["nameddest"].replace("*", "-star").replace(".", "-")
            # Compare the label and the printed page number independently of the outline.
            box = link["from"]
            printed = page.get_textbox(box)
            right = next(w[4] for w in page.get_text("words") if w[0] > 497 and w[4].isdigit()
                         and box.y0 <= (w[1] + w[3]) / 2 <= box.y1)
            assert compact(label) == compact(printed + right) and int(right) == target, label
            assert f"strana-{target}" in destinations[file].anchors
            if anchor.startswith(("subsection-", "subsubsection-")):
                chapter, subsection = anchor.split("-")[1:3]
                assert file == f"oddil-{chapter}-{subsection}.html", url
                if level == 2:
                    subsection_texts[f"kapitola-{int(chapter):02}.html"].append(subsections[file].full_text())
        for chapter, parts in subsection_texts.items():
            assert articles[chapter].full_text().endswith("".join(parts)), chapter
        for number, actual in pages.items():
            page = doc[number - 1]
            lines = [line for b in page.get_text("dict")["blocks"] if "lines" in b
                     for line in b["lines"] if 88 < line["bbox"][1] < 761.8]
            strings = [compact("".join(s["text"] for s in line["spans"])) for line in lines]
            expected = Counter("".join(strings))
            found = Counter(actual)
            if found != expected:
                failures.append(f"p{number} character differences +{found-expected} -{expected-found}")
            for value in strings:
                if value not in actual:
                    failures.append(f"p{number} line missing or reordered: {value[:100]}")
            if not crops[number]:
                continue
            original = page.get_pixmap(matrix=pdf.Matrix(3, 3)).pil_image()
            for rect, masks, path in crops[number]:
                sample = original.crop(rect)
                for mask in masks.split():
                    # In these small regions the label has moved to the HTML card title.
                    ImageDraw.Draw(sample).rectangle(tuple(map(int, mask.split(","))), fill="white")
                with Image.open(site / path) as figure:
                    assert figure.size == sample.size
                    assert not ImageChops.difference(figure.convert("RGB"), sample).getbbox(), path
    if failures:
        raise ValueError("\n".join(failures))
    # Counts independently inventoried from headings in this particular edition.
    assert cards == {"example": 139, "note": 14, "definition": 50, "theorem": 45, "proof": 42}, cards
    print(f"PDF SHA-256 {EDITION}\n156 stran, {len(links)} položek obsahu, "
          f"{sum(map(len, crops.values()))} shodných výřezů.\nBloky {dict(cards)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, default=SOURCE)
    parser.add_argument("--site", type=Path, default=ROOT / "site")
    args = parser.parse_args()
    verify(args.pdf, args.site)
