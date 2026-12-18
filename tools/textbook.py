"""Rebuild the Material reader from the supplied edition of the BI-PST textbook."""

from __future__ import annotations

import hashlib
import math
import re
from collections import defaultdict
from dataclasses import dataclass, field
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

import pymupdf as pdf
from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SOURCE = DOCS / "assets/BI-PST-Textbook.pdf"
EDITION = "f2d95f7902e5bdfdc368f5b3e2c9cb036e53f5f2e1f0b6284c69921f80ed0d4a"
SCALE = 3
BODY_TOP, BODY_BOTTOM = 88, 761.8
KINDS = {"Definice": "definition", "Věta": "theorem", "Lemma": "theorem",
         "Příklad": "example", "Příklady": "example", "Poznámka": "note", "Poznámky": "note"}
LABEL = re.compile(r"^(Definice|Věta|Lemma|Příklady?|Příklad|Poznámka)\s+\d+\.\d+\.?")


@dataclass
class Line:
    block: int
    rect: pdf.Rect
    spans: list[dict]
    horizontal: bool

    @property
    def text(self) -> str:
        return "".join(span["text"] for span in self.spans)


def lines_of(page: pdf.Page) -> list[Line]:
    blocks = page.get_text("rawdict", flags=pdf.TEXTFLAGS_RAWDICT & ~pdf.TEXT_PRESERVE_IMAGES)["blocks"]
    result = []
    for block in blocks:
        for line in block["lines"]:
            for span in line["spans"]:
                chars = span.pop("chars")
                parts = []
                for i, char in enumerate(chars):
                    if i and char["bbox"][0] - chars[i-1]["bbox"][2] > span["size"] * .17:
                        parts.append(" ")
                    parts.append(char["c"])
                span["text"] = "".join(parts)
            result.append(Line(block["number"], pdf.Rect(line["bbox"]), line["spans"], line["dir"] == (1, 0)))
    return result


@dataclass
class Section:
    level: int
    title: str
    page: int
    y: float
    anchor: str
    file: str


def sections_of(doc: pdf.Document) -> list[Section]:
    sections = []
    for level, title, page, dest in doc.get_toc(False):
        name = dest["nameddest"]
        number = "" if "*" in name else name.split(".", 1)[1]
        if level == 1:
            file = f"kapitola-{int(number):02}" if number else "organizace"
        label = f"{number} {title}" if number else title
        sections.append(Section(level, label, page, doc[page-1].rect.height - dest["to"].y,
                                name.replace("*", "-star").replace(".", "-"), file))
    return sections


def write_cover(doc: pdf.Document, sections: list[Section]) -> None:
    page = doc[0]
    blocks = page.get_text("blocks")
    cover = [" ".join(b[4].split()) for b in blocks[:7]]
    logo = page.get_drawings()[0]["rect"] + (-1, -1, 1, 1)
    page.get_pixmap(matrix=pdf.Matrix(3, 3), clip=logo, alpha=True).save(DOCS / "assets/cvut.png")
    university = "<br>".join(escape(s) for s in blocks[4][4].splitlines())
    out = [f"# {cover[0]}", '<div class="cover">', f'<p class="edition">{cover[1]}<br>{cover[2]}</p>',
           '<img src="assets/cvut.png" alt="ČVUT">',
           f"<p>{cover[3]}<br>{university}</p>", f'<p class="print-credits">{cover[5]} {cover[6]}</p>',
           '<a class="pdf-link" href="assets/BI-PST-Textbook.pdf">Otevřít původní PDF ↗</a>', "</div>", "## Obsah"]
    by_anchor = {s.anchor: s for s in sections}
    for source_page in list(doc)[:4]:
        words = source_page.get_text("words")
        for link in source_page.get_links():
            anchor = link["nameddest"].replace("*", "-star").replace(".", "-")
            s = by_anchor[anchor]
            # The printed contents and the outline occasionally spell math differently.
            area = link["from"]
            label = " ".join(w[4] for w in words if area.contains(
                ((w[0] + w[2]) / 2, (w[1] + w[3]) / 2)))
            out.append(f'<a class="contents-row level-{s.level}" href="{s.file}.html#{anchor}">'
                       f'<span>{escape(label)}</span><span>{s.page}</span></a>')
    (DOCS / "index.md").write_text("\n\n".join(out) + "\n", encoding="utf-8")


@dataclass
class Event:
    y: float
    kind: str
    label: str = ""
    section: Section | None = None


def events_for(page: pdf.Page, lines: list[Line], drawings: list, sections: list[Section]):
    events = []
    headings = set()
    for section in sections:
        candidates = [line for line in lines if section.y - 2 <= line.rect.y0 <= section.y + 17
                      and "Bold" in line.spans[0]["font"]]
        if not candidates:
            raise ValueError(f"Missing heading on page {section.page}: {section.title}")
        first = min(candidates, key=lambda line: (line.rect.y0, line.rect.x0))
        heading = [line for line in lines if line.block == first.block
                   and abs(line.rect.y0 - first.rect.y0) < 3]
        heading.sort(key=lambda line: line.rect.x0)
        title = " ".join(line.text for line in heading)
        events.append(Event(min(line.rect.y0 for line in heading) - .3, "section", title, section))
        headings.update(id(line) for line in heading)
    for line in lines:
        if id(line) in headings or abs(line.rect.x0 - 81) > 2:
            continue
        match = LABEL.match(line.text)
        font = line.spans[0]["font"]
        kind = label = ""
        if match and ("Bold" in font or match[1] == "Poznámka"):
            kind = KINDS.get(match[1], "plain")
            label = match[0] if kind != "plain" else ""
        elif line.text.startswith(("Poznámka:", "Poznámky:")):
            kind = "note"
            label = line.text.partition(":")[0] + ":"
        elif line.text.startswith(("Důkaz.", "Důkaz věty – pokračování.", "Důkaz –")):
            kind = "proof"
            label = line.text.partition(".")[0] + "." if "Italic" in font else "Důkaz"
        elif all("Bold" in s["font"] for s in line.spans if s["text"].strip()):
            word = line.text.split()[0] if line.text.split() else ""
            kind = KINDS.get(word, "plain")
            label = line.text if kind != "plain" else ""
        if kind:
            # A formula in the same row can start higher than its italic proof label.
            adjacent = [l.rect.y0 for l in lines if l.rect.x0 >= line.rect.x1 - 1
                        and line.rect.y0 - 8 < l.rect.y0 <= line.rect.y0
                        and l.rect.y1 > line.rect.y0 + 4]
            events.append(Event(min([line.rect.y0, *adjacent]) - .8, kind, label))
    # LaTeX draws the terminal square as four short rules at the right margin.
    for drawing in drawings:
        r = drawing["rect"]
        if abs(r.x0 - 514.286) < .1 and r.width < .1 and abs(r.height - 7.364) < .1:
            # Include the entire final line in the proof.
            bottom = max([r.y1] + [line.rect.y1 for line in lines
                                    if r.y0 - 1 < line.rect.y1 and line.rect.y0 < r.y1])
            events.append(Event(bottom + .4, "end-proof"))
    return sorted(events, key=lambda event: event.y), headings


@dataclass
class Group:
    rect: pdf.Rect
    lines: list[Line] = field(default_factory=list)
    graphic: bool = False


def groups_for(lines: list[Line], graphics: list[pdf.Rect], top: float, bottom: float):
    blocks = defaultdict(list)
    for line in lines:
        if top <= line.rect.y0 < bottom:
            blocks[line.block].append(line)
    parts = []
    for block in blocks.values():
        bounds = pdf.Rect(block[0].rect)
        for line in block[1:]:
            bounds |= line.rect
        parts.append(Group(bounds, block))
    for r in graphics:
        if r.y0 < bottom and r.y1 > top:
            parts.append(Group(pdf.Rect(r.x0, max(top, r.y0), r.x1, min(bottom, r.y1)), [], True))
    groups = []
    for part in sorted(parts, key=lambda p: p.rect.y0):
        if groups and part.rect.y0 < groups[-1].rect.y1 + .6:
            group = groups[-1]
            group.rect |= part.rect
            group.lines.extend(part.lines)
            group.graphic |= part.graphic
        else:
            groups.append(part)
    # Upper and lower limits, matrix rows and plot labels are frequently separate
    # PDF blocks. Keep their baseline and horizontal alignment in one illustration.
    combined = []
    for group in groups:
        if (combined and not native(group) and not native(combined[-1])
                and group.rect.y0 - combined[-1].rect.y1 < 18):
            previous = combined[-1]
            previous.rect |= group.rect
            previous.lines.extend(group.lines)
            previous.graphic = True
        else:
            combined.append(group)
    return combined


def native(group: Group) -> bool:
    if group.graphic or not group.lines:
        return False
    if not any(re.search(r"[^\W\d_]{3,}", l.text) for l in group.lines):
        return False
    if group.rect.x0 > 135 and any("Math" in s["font"] for l in group.lines for s in l.spans):
        return False
    for line in group.lines:
        if not line.horizontal:
            return False
        for span in line.spans:
            if not span["font"].startswith(("LMRoman", "LMMono", "LMMathItalic", "LMMathSymbols")):
                return False
            # The symbol font maps some calligraphic capitals to plain ASCII in Unicode.
            if "MathSymbols" in span["font"] and re.search(r"[A-Za-z]", span["text"]):
                return False
            if any(ord(c) < 32 or 0xe000 <= ord(c) <= 0xf8ff for c in span["text"]):
                return False
    # Multiple PDF text blocks at the same height can form columns or an equation.
    return len({line.block for line in group.lines}) == 1 and not any(
        line.rect.y0 < prev.rect.y1 - 4 for prev, line in zip(group.lines, group.lines[1:]))


def html_text(line: Line, links: list[dict], skip: int = 0) -> str:
    chunks = []
    baseline = max(line.spans, key=lambda s: s["size"])["origin"][1]
    last_x = None
    for span in line.spans:
        txt = span["text"]
        txt, skip = txt[skip:], max(0, skip - len(txt))
        if not txt:
            continue
        value = escape(txt)
        font = span["font"]
        if txt.strip():
            if "Italic" in font:
                value = f"<em>{value}</em>"
            if "Bold" in font:
                value = f"<strong>{value}</strong>"
            delta = span["origin"][1] - baseline
            if abs(delta) > 1.4:
                tag = "sub" if delta > 0 else "sup"
                value = f"<{tag}>{value}</{tag}>"
            for link in links:
                rect = pdf.Rect(span["bbox"])
                if link["from"].contains((rect.tl + rect.br) / 2):
                    value = f'<a href="{escape(link["href"], quote=True)}">{value}</a>'
                    break
        if last_x is not None and span["bbox"][0] - last_x > 1.6:
            chunks.append(" ")
        chunks.append(value)
        last_x = span["bbox"][2]
    return "".join(chunks).strip()


def safe_text(text: str) -> str:
    # The PDF font maps some delimiter pieces to control characters.
    return "".join(c for c in text if ord(c) >= 32 or c in "\n\t")


def paragraph(lines: list[Line], links: list[dict], skip: dict) -> str:
    parts = []
    for i, line in enumerate(lines):
        rendered = html_text(line, links, skip.get(id(line), 0))
        # Convert the printed discretionary break to a browser-controlled break.
        if (i + 1 < len(lines) and line.text.endswith("-")
                and lines[i+1].text[:1].islower()):
            parts.append(re.sub(r"-(?=(?:</\w+>)*$)", "&shy;", rendered))
        else:
            parts.append(rendered + " ")
    value = "".join(parts).strip()
    # PDF font runs can split an italic or bold phrase into a tag for every word.
    for tag in ("em", "strong"):
        value = re.sub(fr"</{tag}>(\s*)<{tag}>", r"\1", value)
    tokens = re.split(r"(<[^>]+>)", value)
    for i in range(0, len(tokens), 2):
        prose = tokens[i].replace("„ ", "„").replace(" “", "“")
        prose = re.sub(r"\b([ksvzouia]) (?=[^\W\d_]|$)", r"\1 ", prose, flags=re.IGNORECASE)
        tokens[i] = re.sub(r"(?<=\d) (?=(?:b|Kč|km|cm|mm|kg|MB)\b|%)", " ", prose)
    return "".join(tokens)


ITEM = re.compile(r"^(•|–(?=\s)|(?:[ivx]+|[a-z]|\d+)[)](?=\s)|\d+\.(?=\s))\s*")


def subheading(line: Line) -> bool:
    return (abs(line.rect.x0 - 81) < 2 and bool(line.text.strip())
            and all("Bold" in span["font"] for span in line.spans if span["text"].strip()))


def paragraphs_from(lines: list[Line]) -> list[list[Line]]:
    paragraphs = []
    for line in lines:
        continuation = False
        if paragraphs and not ITEM.match(line.text) and not subheading(line):
            previous = paragraphs[-1][-1]
            first = paragraphs[-1][0]
            indent = line.rect.x0 - first.rect.x0
            hanging = ITEM.match(first.text) and 0 <= indent <= 19
            # A full printed line followed at normal leading can span two PDF blocks.
            wrapped = (previous.rect.x1 >= 490 and -2 < line.rect.y0 - previous.rect.y1 < 5
                       and (abs(indent) < 2 or hanging or -19 <= indent < 0))
            continuation = not subheading(previous) and (line.block == previous.block or wrapped)
        if continuation:
            paragraphs[-1].append(line)
        else:
            paragraphs.append([line])
    return paragraphs


@dataclass
class ListItem:
    marker: str
    indent: float
    body: str
    children: list[ListItem] = field(default_factory=list)


def render_list(items: list[ListItem]) -> str:
    parts = []
    current = ""
    for item in items:
        tag = "ul" if item.marker in {"–", "•"} else "ol"
        if tag != current:
            if current:
                parts.append(f"</{current}>")
            parts.append(f'<{tag} class="reading-list" role="list">')
            current = tag
        hidden = ' aria-hidden="true"' if tag == "ul" else ""
        parts.append(f'<li><span class="item-marker"{hidden}>{item.marker}</span> '
                     f'{item.body}{render_list(item.children)}</li>')
    if current:
        parts.append(f"</{current}>")
    return "\n".join(parts)


class Reader:
    def __init__(self, doc: pdf.Document, sections: list[Section]):
        self.doc = doc
        self.sections = sections
        self.kind = ""
        self.section_level = 1
        self.out = []
        self.assets = DOCS / "assets" / "sazba"
        self.assets.mkdir(parents=True, exist_ok=True)

    def close(self):
        if self.kind == "example" and self.out[-1].startswith('<div class="admonition example">'):
            # A topic heading can immediately precede the numbered example it introduces.
            title = self.out.pop().split('class="admonition-title">', 1)[1][:-4]
            tag = f"h{self.section_level + 1}"
            self.out.append(f'<{tag} class="topic-heading">{title}</{tag}>')
        elif self.kind:
            self.out.append("</details>" if self.kind == "proof" else "</div>")
        self.kind = ""

    def event(self, event: Event, page_link: str = ""):
        if event.kind == "end-proof" and self.kind != "proof":
            return
        self.close()
        if page_link:
            self.out.append(page_link)
        if event.section:
            s = event.section
            self.section_level = s.level
            self.out.append(f"{'#' * s.level} {event.label} {{#{s.anchor}}}")
        elif event.kind == "proof":
            self.kind = event.kind
            self.out.append(f'<details class="proof"><summary>{escape(event.label)}</summary>')
        elif event.kind in KINDS.values():
            self.kind = event.kind
            self.out.append(f'<div class="admonition {self.kind}">'
                            f'<p class="admonition-title">{escape(event.label)}</p>')

    def prose(self, lines: list[Line], links: list[dict], skip: dict):
        roots = []
        stack = []
        for rows in paragraphs_from(lines):
            first = rows[0]
            item = ITEM.match(first.text) if id(first) not in skip else None
            if item:
                node = ListItem(item[1], first.rect.x0,
                                paragraph(rows, links, {**skip, id(first): item.end()}))
                while stack and node.indent < stack[-1].indent + 18:
                    stack.pop()
                (stack[-1].children if stack else roots).append(node)
                stack.append(node)
                continue
            if roots:
                self.out.append(render_list(roots))
                roots.clear()
                stack.clear()
            body = paragraph(rows, links, skip)
            if not body:
                continue
            if (self.kind in KINDS.values() and self.out[-1].endswith("</p>")
                    and self.out[-1].startswith('<div class="admonition')):
                name = re.match(r"(\([^<>]+?\)(?:<strong>\.</strong>|\.))\s*", body)
                if name:
                    self.out[-1] = (self.out[-1][:-4] + ' <span class="statement-name">'
                                    + name[1] + "</span></p>")
                    body = body[name.end():]
            if len(rows) == 1 and subheading(first) and id(first) not in skip:
                tag = f"h{self.section_level + 1}"
                self.out.append(f'<{tag} class="topic-heading">{body}</{tag}>')
            elif body:
                self.out.append(f"<p>{body}</p>")
        if roots:
            self.out.append(render_list(roots))

    def links(self, page: pdf.Page):
        result = []
        for link in page.get_links():
            href = link.get("uri", "")
            if urlsplit(href).scheme in {"http", "https", "mailto"}:
                result.append({**link, "href": href})
            elif "page" in link and link["page"] >= 0:
                target = link["page"] + 1
                chapter = next((s for s in reversed(self.sections) if s.page <= target), None)
                href = f"{chapter.file}.html#strana-{target}" if chapter else "index.html"
                result.append({**link, "href": href})
        return result

    def page(self, page: pdf.Page):
        number = page.number + 1
        lines = [line for line in lines_of(page) if BODY_TOP < line.rect.y0 < BODY_BOTTOM]
        drawings = page.get_drawings()
        graphics = [d["rect"] + (-.35, -.35, .35, .35) for d in drawings]
        graphics.extend(pdf.Rect(im["bbox"]) for im in page.get_image_info())
        sections = [s for s in self.sections if s.page == number]
        events, headings = events_for(page, lines, drawings, sections)
        lines = [line for line in lines if id(line) not in headings]
        links = self.links(page)
        page_link = (f'<a class="source-page" id="strana-{number}" '
                     f'href="assets/BI-PST-Textbook.pdf#page={number}">Strana {number}</a>')
        image = page.get_pixmap(matrix=pdf.Matrix(SCALE, SCALE)).pil_image()
        events = [Event(BODY_TOP, "continue"), *events, Event(BODY_BOTTOM, "stop")]
        for event, after in zip(events, events[1:]):
            groups = groups_for(lines, graphics, event.y, after.y)
            if event.kind == "continue" and not groups:
                continue
            if event.kind != "continue" and not (event.kind == "end-proof" and self.kind != "proof"):
                self.event(event, page_link)
            elif page_link:
                self.out.append(page_link)
            page_link = ""
            skip_label = event.label if event.kind in {*KINDS.values(), "proof"} else ""
            pending = []
            skip = {}
            for group in groups:
                if skip_label:
                    first = next((l for l in group.lines if l.text.startswith(skip_label)), None)
                    if first:
                        skip[id(first)] = len(skip_label)
                        skip_label = ""
                if native(group):
                    pending.extend(group.lines)
                else:
                    self.prose(pending, links, skip)
                    pending.clear()
                    self.figure(image, number, group, skip, event.y, after.y)
            self.prose(pending, links, skip)

    def figure(self, image: Image.Image, number: int, group: Group, skip: dict, top: float, bottom: float):
        r = group.rect + (-2.5, -2, 2.5, 2)
        x0, y0 = max(0, math.floor(r.x0*SCALE)), max(0, math.floor(max(top, r.y0)*SCALE))
        x1, y1 = min(image.width, math.ceil(r.x1*SCALE)), min(image.height, math.ceil(min(bottom, r.y1)*SCALE))
        if x1 <= x0 or y1 <= y0:
            return
        crop = image.crop((x0, y0, x1, y1))
        masks = []
        for line in group.lines:
            count = skip.get(id(line), 0)
            for span in line.spans:
                if count <= 0:
                    break
                chars = len(span["text"])
                b = pdf.Rect(span["bbox"])
                b.x1 = b.x0 + b.width * min(1, count / max(1, chars))
                mask = tuple(int(v) for v in (b.x0*SCALE-x0, b.y0*SCALE-y0,
                                              b.x1*SCALE-x0, b.y1*SCALE-y0))
                ImageDraw.Draw(crop).rectangle(mask, fill="white")
                masks.append(",".join(map(str, mask)))
                count -= chars
        ink = ImageChops.invert(crop).getbbox()
        if not ink:
            return
        name = f"p{number:03}-{x0}-{y0}.webp"
        crop.save(self.assets / name, lossless=True, method=2)
        transcript = " ".join(l.text[skip.get(id(l), 0):] for l in group.lines).strip()
        width = crop.width / SCALE / 10.9091
        self.out.append(f'<div class="facsimile" style="width:{width:.3f}em" '
                        f'data-crop="{number},{x0},{y0},{x1},{y1}" data-label-masks="{" ".join(masks)}">'
                        f'<img src="assets/sazba/{name}" loading="lazy" width="{crop.width}" '
                        f'height="{crop.height}" alt="{"" if transcript else "Obrázek, strana " + str(number)}">'
                        f'<span class="transcript">{escape(safe_text(transcript))}</span></div>')

    def build(self):
        chapters = [s for s in self.sections if s.level == 1]
        for i, chapter in enumerate(chapters):
            self.out = []
            end = chapters[i+1].page - 1 if i+1 < len(chapters) else len(self.doc)
            for number in range(chapter.page, end+1):
                self.page(self.doc[number-1])
            self.close()
            (DOCS / f"{chapter.file}.md").write_text("\n\n".join(self.out) + "\n", encoding="utf-8")


def main() -> None:
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != EDITION:
        raise SystemExit("Vstupní PDF se liší od doloženého vydání.")
    with pdf.open(SOURCE) as doc:
        sections = sections_of(doc)
        write_cover(doc, sections)
        Reader(doc, sections).build()


if __name__ == "__main__":
    main()
