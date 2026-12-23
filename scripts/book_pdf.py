"""Builds the book as a PDF, with cover and contents, from the website sections.

Usage:  python3 scripts/book_pdf.py [site-folder]   (default: _site)
Output: <site-folder>/book/book.pdf

The order of chapters and sections comes from the book menu in _quarto.yml.
Quarto creates the PDF with Typst, which it already includes. Standard library only.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STYLE = ROOT / "resources" / "book-pdf"
SITE = "https://pagliares.github.io/ai-augmented-software-engineering/"
TITLE = "AI-Augmented Software Engineering"
AUTHOR = "Rodrigo Martins Pagliares"
COVER_LINES = ["A Living Book", "Universidade Federal de Alfenas (UNIFAL-MG)"]
NOTE = f"This book is under development. The latest version is at {SITE}book/."


def read_menu():
    """Returns [(chapter title, [section files])], in menu order."""
    chapters = []
    for line in (ROOT / "_quarto.yml").read_text(encoding="utf-8").splitlines():
        if m := re.match(r'\s*- section: "(Chapter .+)"\s*$', line):
            chapters.append((m[1], []))
        elif m := re.match(r"\s*- (book/\d+-\d+-\S+\.qmd)\s*$", line):
            if not chapters:
                sys.exit(f"{m[1]} is outside a chapter in _quarto.yml")
            chapters[-1][1].append(ROOT / m[1])
    # A section missing from the menu would silently be missing from the PDF.
    listed = {s for _, sections in chapters for s in sections}
    missing = set((ROOT / "book").glob("[0-9]*.qmd")) - listed
    if not listed or missing:
        sys.exit("Sections missing from the _quarto.yml menu: "
                 + (", ".join(sorted(f.name for f in missing)) or "all"))
    return chapters


def read_section(file):
    """Reads a section, moving its title to level 2 and the others one level down."""
    m = re.match(r"---\n(.*?)\n---\n(.*)", file.read_text(encoding="utf-8"), flags=re.S)
    title = m and re.search(r'^title: "(.+)"\s*$', m[1], flags=re.M)
    if not title:
        sys.exit(f'{file.name}: missing header with title: "..."')
    chapter, section = file.name.split("-")[:2]
    lines = [f"## {title[1]} {{#book-{chapter}-{section}}}", ""]
    fence = None  # inside a code block, "#" is a comment, not a heading
    for line in m[2].splitlines():
        if fence:
            if re.fullmatch(rf"\s*{fence[0]}{{{len(fence)},}}\s*", line):
                fence = None
        elif m_fence := re.match(r"\s*(`{3,}|~{3,})", line):
            fence = m_fence[1]
        elif re.match(r"#{1,5} ", line):
            line = "#" + line
        lines.append(line)
    return "\n".join(lines) + "\n"


def assemble():
    now = datetime.now(timezone(timedelta(hours=-3)))
    version = f"Version of {now:%B} {now.day}, {now.year}"
    s = json.dumps  # a JSON string is also a valid Typst and YAML string
    parts = [f"""---
lang: en
site-address: {s(SITE)}
filters:
  - filter.lua
format:
  typst:
    papersize: a4
    margin: {{x: 2.5cm, y: 2.5cm}}
    fontsize: 11pt
    mainfont: Libertinus Serif
    codefont: DejaVu Sans Mono
    include-in-header: style.typ
---

```{{=typst}}
#set document(title: {s(TITLE)}, author: {s(AUTHOR)})
#cover({s(TITLE)}, {s(AUTHOR)}, ({", ".join(map(s, COVER_LINES))},), {s(version)})
#contents()
#v(1fr)
#text(size: 0.9em, {s(NOTE)})
```
"""]
    for title, sections in read_menu():
        parts.append(f"```{{=typst}}\n#pagebreak(weak: true)\n```\n\n# {title}\n")
        parts.extend(read_section(file) for file in sections)
    return "\n".join(parts)


def main():
    site = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site").resolve()
    target = site / "book" / "book.pdf"
    if not target.parent.is_dir():
        sys.exit(f"{target.parent} does not exist. Run first: quarto render")
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        book = folder / "book"
        shutil.copytree(ROOT / "book", book, ignore=shutil.ignore_patterns("*.qmd"))
        shutil.copytree(STYLE, book, dirs_exist_ok=True)
        (folder / "_quarto.yml").write_text("project:\n  type: default\n", encoding="utf-8")
        (book / "book.qmd").write_text(assemble(), encoding="utf-8")
        subprocess.run(["quarto", "render", "book/book.qmd", "--to", "typst"], cwd=folder, check=True)
        shutil.copyfile(book / "book.pdf", target)
    print("PDF created:", target)


if __name__ == "__main__":
    main()
