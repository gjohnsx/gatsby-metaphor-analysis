#!/usr/bin/env python3
"""Convert Spanish Great Gatsby epub to txt and split into chapter files."""

from __future__ import annotations

import argparse
import re
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET


class HTMLTextExtractor(HTMLParser):
    """Extract text from HTML, preserving paragraph breaks."""

    def __init__(self) -> None:
        super().__init__()
        self.text_parts: list[str] = []
        self.current_text: list[str] = []
        self.in_body = False
        self.skip_tags = {"script", "style", "head"}
        self.skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in self.skip_tags:
            self.skip_depth += 1
        if tag == "body":
            self.in_body = True

    def handle_endtag(self, tag: str) -> None:
        if tag in self.skip_tags:
            self.skip_depth -= 1
        if tag in ("p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "br", "li"):
            if self.current_text:
                self.text_parts.append("".join(self.current_text).strip())
                self.current_text = []

    def handle_data(self, data: str) -> None:
        if self.skip_depth == 0 and self.in_body:
            self.current_text.append(data)

    def get_text(self) -> str:
        if self.current_text:
            self.text_parts.append("".join(self.current_text).strip())
        return "\n\n".join(part for part in self.text_parts if part)


def extract_text_from_html(html_content: str) -> str:
    """Extract plain text from HTML content."""
    parser = HTMLTextExtractor()
    parser.feed(html_content)
    return parser.get_text()


def get_spine_order(epub_path: Path) -> list[str]:
    """Get the reading order of HTML files from the epub's content.opf."""
    with zipfile.ZipFile(epub_path, "r") as zf:
        opf_content = zf.read("content.opf").decode("utf-8")

    root = ET.fromstring(opf_content)
    ns = {"opf": "http://www.idpf.org/2007/opf"}

    manifest = {}
    for item in root.findall(".//opf:manifest/opf:item", ns):
        item_id = item.get("id")
        href = item.get("href")
        media_type = item.get("media-type")
        if media_type == "application/xhtml+xml" and item_id and href:
            manifest[item_id] = href

    spine_order = []
    for itemref in root.findall(".//opf:spine/opf:itemref", ns):
        idref = itemref.get("idref")
        if idref and idref in manifest:
            spine_order.append(manifest[idref])

    return spine_order


def extract_epub_text(epub_path: Path) -> str:
    """Extract all text from an epub file in reading order."""
    spine_order = get_spine_order(epub_path)
    all_text_parts: list[str] = []

    with zipfile.ZipFile(epub_path, "r") as zf:
        for html_file in spine_order:
            if html_file in ("cover.xhtml", "titulo.html"):
                continue
            try:
                html_content = zf.read(html_file).decode("utf-8")
                text = extract_text_from_html(html_content)
                if text.strip():
                    all_text_parts.append(text)
            except KeyError:
                continue

    return "\n\n".join(all_text_parts)


CHAPTER_PATTERN = re.compile(r"^Capítulo\s+([IVXLCDM]+)$", re.IGNORECASE)


def split_into_chapters(text: str) -> list[tuple[str, str]]:
    """Split text into chapters based on 'Capítulo' markers."""
    lines = text.split("\n")
    chapters: list[tuple[str, str]] = []
    current_chapter_lines: list[str] = []
    current_chapter_num: str | None = None

    for line in lines:
        match = CHAPTER_PATTERN.match(line.strip())
        if match:
            if current_chapter_num is not None and current_chapter_lines:
                content = "\n".join(current_chapter_lines).strip()
                chapters.append((current_chapter_num, content))
            current_chapter_num = match.group(1)
            current_chapter_lines = []
        elif current_chapter_num is not None:
            current_chapter_lines.append(line)

    if current_chapter_num is not None and current_chapter_lines:
        content = "\n".join(current_chapter_lines).strip()
        chapters.append((current_chapter_num, content))

    return chapters


def roman_to_int(roman: str) -> int:
    """Convert Roman numeral to integer."""
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    result = 0
    prev = 0
    for char in reversed(roman.upper()):
        curr = values.get(char, 0)
        if curr < prev:
            result -= curr
        else:
            result += curr
        prev = curr
    return result


def convert_epub(epub_path: Path, output_dir: Path) -> None:
    """Convert epub to txt and split into chapter files."""
    full_text = extract_epub_text(epub_path)

    output_dir.mkdir(parents=True, exist_ok=True)
    full_txt_path = output_dir / "el-gran-gatsby.txt"
    full_txt_path.write_text(full_text, encoding="utf-8")
    print(f"Wrote full text to {full_txt_path}")

    chapters = split_into_chapters(full_text)
    if not chapters:
        print("Warning: No chapters detected in the text.")
        return

    chapters_dir = output_dir / "chapters-es"
    chapters_dir.mkdir(parents=True, exist_ok=True)

    for roman_num, content in chapters:
        chapter_int = roman_to_int(roman_num)
        output_lines = [f"Capítulo {roman_num}", "", content]
        chapter_path = chapters_dir / f"chapter-{chapter_int:02d}.txt"
        chapter_path.write_text("\n".join(output_lines) + "\n", encoding="utf-8")
        print(f"Wrote {chapter_path}")


def parse_args() -> argparse.Namespace:
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent.parent
    default_input = repo_root / "El_gran_Gatsby-Francis_Scott_Fitzgerald.epub"
    default_output = script_dir.parent / "book"

    parser = argparse.ArgumentParser(
        description="Convert Spanish Great Gatsby epub to txt and chapter files."
    )
    parser.add_argument("--input", type=Path, default=default_input)
    parser.add_argument("--output", type=Path, default=default_output)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    epub_path = args.input
    output_dir = args.output

    if not epub_path.exists():
        raise SystemExit(f"Input file not found: {epub_path}")

    convert_epub(epub_path, output_dir)
    print("Done!")


if __name__ == "__main__":
    main()
