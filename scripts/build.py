#!/usr/bin/env python3
"""Converts legal/*.md into static HTML using templates/legal.html.

Handles only the markdown subset used by legal/privacy.md and legal/terms.md:
headings (#, ##), tables, bullet lists, bold, and paragraphs. Run manually
after editing a .md source, then commit the regenerated HTML alongside it.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "templates" / "legal.html").read_text()

PAGES = [
    ("privacy", "Privacy Policy"),
    ("terms", "Beta Terms"),
]


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return text


def render_table(lines):
    header_cells = [c.strip() for c in lines[0].strip("|").split("|")]
    body_rows = [
        [c.strip() for c in row.strip("|").split("|")] for row in lines[2:]
    ]
    out = ['<div class="table-wrap">', "<table>", "<thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in header_cells]
    out += ["</tr></thead>", "<tbody>"]
    for row in body_rows:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
    out += ["</tbody>", "</table>", "</div>"]
    return "\n".join(out)


def convert(md_text):
    lines = md_text.rstrip("\n").split("\n")
    out = []
    title = None
    updated = None
    i = 0
    paragraph = []

    def flush_paragraph():
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            flush_paragraph()
            i += 1
            continue

        if stripped.startswith("# "):
            flush_paragraph()
            title = stripped[2:].strip()
            i += 1
            continue

        if stripped.startswith("## "):
            flush_paragraph()
            out.append(f"<h2>{inline(stripped[3:].strip())}</h2>")
            i += 1
            continue

        if stripped.lower().startswith("last updated:"):
            flush_paragraph()
            updated = stripped
            i += 1
            continue

        if stripped.startswith("|"):
            flush_paragraph()
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            out.append(render_table(table_lines))
            continue

        if stripped.startswith("- "):
            flush_paragraph()
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ul>")
            continue

        paragraph.append(stripped)
        i += 1

    flush_paragraph()
    return title, updated, "\n".join(out)


def main():
    for slug, title_suffix in PAGES:
        md_path = ROOT / "legal" / f"{slug}.md"
        md_text = md_path.read_text()
        title, updated, body_html = convert(md_text)

        content = [f"<h1>{inline(title)}</h1>"]
        if updated:
            content.append(f'<p class="updated">{inline(updated)}</p>')
        content.append(body_html)

        page_html = TEMPLATE.replace("{{TITLE}}", html.escape(title_suffix, quote=False))
        page_html = page_html.replace("{{CONTENT}}", "\n".join(content))

        out_dir = ROOT / slug
        out_dir.mkdir(exist_ok=True)
        (out_dir / "index.html").write_text(page_html)
        print(f"wrote {out_dir / 'index.html'}")


if __name__ == "__main__":
    main()
