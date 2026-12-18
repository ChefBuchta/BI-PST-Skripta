"""Build the chapter menu and standalone subsection pages from the textbook headings."""

import re

from mkdocs.structure.files import File


SUBSECTION = re.compile(r"^## (.+) \{#subsection-(\d+-\d+)\}$", re.MULTILINE)
PAGE_MARKER = re.compile(r'^<a class="source-page" [^\n]+</a>$', re.MULTILINE)


def on_files(files, *, config):
    for item in config.nav:
        title, path = next(iter(item.items()))
        if not isinstance(path, str) or not re.fullmatch(r"kapitola-\d+\.md", path):
            continue

        source = files.get_file_from_path(path).content_string
        headings = list(SUBSECTION.finditer(source))
        if not headings:
            continue
        children = [{"Celá kapitola": path}]
        item[title] = children
        page_marker = PAGE_MARKER.findall(source[:headings[0].start()])[-1]

        for i, heading in enumerate(headings):
            end = headings[i + 1].start() if i + 1 < len(headings) else len(source)
            body = source[heading.end():end].strip()
            markers = PAGE_MARKER.findall(body)
            # A marker immediately before the next heading belongs to that subsection.
            if markers and body.endswith(markers[-1]):
                body = body.removesuffix(markers[-1]).rstrip()

            name, number = heading.groups()
            uri = f"oddil-{number}.md"
            body = re.sub(r"^### ", "## ", body, flags=re.MULTILINE)
            content = f"# {name} {{#subsection-{number}}}\n\n{page_marker}\n\n{body}\n"
            files.append(File.generated(config, uri, content=content))
            children.append({name: uri})
            if markers:
                page_marker = markers[-1]


def on_page_markdown(markdown, *, page, **kwargs):
    if re.fullmatch(r"kapitola-\d+\.md", page.file.src_uri):
        # Index the chapter introduction here and each subsection on its own page.
        return re.sub(r"\{#(sub(?:sub)?section-[\d-]+)\}", r"{#\1 data-search-exclude=true}", markdown)


def on_page_content(html, **kwargs):
    # The printed contents and exercise solutions refer to headings in the full chapters.
    return re.sub(
        r'href="((?:\.\./)*)kapitola-\d+\.html#(sub(?:sub)?section-(\d+-\d+)(?:-\d+)?)"',
        r'href="\1oddil-\3.html#\2"',
        html,
    )
