#!/usr/bin/env python3
"""Render a Markdown file to a print-quality PDF (A4, styled tables, page numbers).

Usage:
    md_to_pdf.py <input.md> [output.pdf] [--title "Document title"]

Requires: markdown, weasyprint (both in the Hermes agent venv).
"""
import argparse
import sys
from pathlib import Path

import markdown
from weasyprint import HTML

PAGE_CSS = """
@page {
  size: A4;
  margin: 18mm 16mm 20mm 16mm;
  @bottom-center {
    content: "Page " counter(page) " of " counter(pages);
    font-family: "DejaVu Sans", sans-serif;
    font-size: 8pt;
    color: #888;
  }
  @top-right {
    content: "__RUNNING_TITLE__";
    font-family: "DejaVu Sans", sans-serif;
    font-size: 7.5pt;
    color: #999;
  }
}
body {
  font-family: "DejaVu Sans", "Noto Sans", sans-serif;
  font-size: 9.2pt;
  line-height: 1.45;
  color: #1a1a1a;
}
h1 {
  font-size: 17pt;
  color: #0d2a45;
  border-bottom: 2px solid #0d2a45;
  padding-bottom: 4pt;
  margin: 0 0 10pt 0;
}
h2 {
  font-size: 12.5pt;
  color: #1f4e79;
  margin: 16pt 0 6pt 0;
  border-bottom: 1px solid #cfd8e3;
  padding-bottom: 2pt;
  page-break-after: avoid;
}
h3 {
  font-size: 10.5pt;
  color: #1f4e79;
  margin: 11pt 0 4pt 0;
  page-break-after: avoid;
}
p, li { margin: 3pt 0; }
ul, ol { margin: 4pt 0 4pt 14pt; padding: 0; }
strong { color: #0d2a45; }
code {
  font-family: "DejaVu Sans Mono", monospace;
  font-size: 8.2pt;
  background: #f2f4f7;
  padding: 1pt 3pt;
  border-radius: 2pt;
}
pre {
  background: #f6f8fa;
  border: 1px solid #e1e4e8;
  border-radius: 3pt;
  padding: 6pt;
  font-size: 8pt;
  white-space: pre-wrap;
  page-break-inside: avoid;
}
table {
  border-collapse: collapse;
  width: 100%;
  margin: 7pt 0 10pt 0;
  font-size: 8.2pt;
  page-break-inside: avoid;
}
th {
  background: #1f4e79;
  color: #ffffff;
  text-align: left;
  padding: 4pt 5pt;
  border: 1px solid #1f4e79;
  font-weight: bold;
}
td {
  padding: 3.5pt 5pt;
  border: 1px solid #d4dae2;
  vertical-align: top;
}
tbody tr:nth-child(even) td { background: #f5f7fa; }
blockquote {
  border-left: 3pt solid #c55a11;
  background: #fdf6f1;
  margin: 8pt 0;
  padding: 5pt 9pt;
  color: #4a4a4a;
  font-size: 8.8pt;
}
hr {
  border: none;
  border-top: 1px solid #cfd8e3;
  margin: 12pt 0;
}
em { color: #555; }
h2, h3, table, blockquote { page-break-inside: avoid; }
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<style>{css}</style></head><body>
{body}
</body></html>"""

MARKDOWN_EXTENSIONS = ["tables", "fenced_code", "sane_lists", "nl2br", "attr_list"]


def build_css(running_title):
    safe_title = running_title.replace('"', "'")
    return PAGE_CSS.replace("__RUNNING_TITLE__", safe_title)


def render_html(markdown_text, title, css):
    body = markdown.markdown(markdown_text, extensions=MARKDOWN_EXTENSIONS)
    return HTML_TEMPLATE.format(title=title, css=css, body=body)


def convert(input_path, output_path, title=None):
    markdown_text = Path(input_path).read_text(encoding="utf-8")
    document_title = title or Path(input_path).stem
    html = render_html(markdown_text, document_title, build_css(document_title))
    HTML(string=html).write_pdf(str(output_path))
    return Path(output_path)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Render Markdown to PDF")
    parser.add_argument("input", help="input .md path")
    parser.add_argument("output", nargs="?", help="output .pdf path (default: alongside input)")
    parser.add_argument("--title", help="title shown in the PDF header")
    args = parser.parse_args(argv)

    input_path = Path(args.input)
    if not input_path.exists():
        sys.exit(f"Input not found: {input_path}")

    output_path = Path(args.output) if args.output else input_path.with_suffix(".pdf")
    result = convert(input_path, output_path, args.title)
    print(f"PDF written: {result} ({result.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
