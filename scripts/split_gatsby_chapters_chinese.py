#!/usr/bin/env python3
"""Split the Chinese Great Gatsby text into chapter files."""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path


# Chinese chapter pattern: 第一章, 第二章, etc.
CHAPTER_RE = re.compile(r"^第[一二三四五六七八九十]+章\s*$")

# Map Chinese numerals to Arabic numerals
CHINESE_TO_ARABIC = {
    "一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
    "六": 6, "七": 7, "八": 8, "九": 9, "十": 10,
}


def chinese_to_number(chinese_num: str) -> int:
    """Convert Chinese numerals to Arabic numerals (1-10)."""
    if chinese_num == "十":
        return 10
    if chinese_num in CHINESE_TO_ARABIC:
        return CHINESE_TO_ARABIC[chinese_num]
    return 0


def detect_chapter_starts(lines: list[str]) -> list[tuple[int, str, int]]:
    """Find chapter markers and return (line_index, chinese_numeral, chapter_number)."""
    starts: list[tuple[int, str, int]] = []
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if CHAPTER_RE.match(stripped):
            # Extract the Chinese numeral part (between 第 and 章)
            numeral = stripped[1:-1]
            chapter_num = chinese_to_number(numeral)
            starts.append((idx, numeral, chapter_num))
    return starts


def trim_blank_edges(lines: list[str]) -> list[str]:
    """Remove leading and trailing blank lines."""
    start = 0
    end = len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return lines[start:end]


def copy_source(input_path: Path, output_dir: Path) -> None:
    """Copy source file to output directory."""
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / input_path.name
    if destination.resolve() == input_path.resolve():
        return
    shutil.copyfile(input_path, destination)


def split_chapters(input_path: Path, output_dir: Path) -> None:
    """Split the Chinese text into chapter files."""
    text = input_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    chapter_starts = detect_chapter_starts(lines)
    if not chapter_starts:
        raise SystemExit("No chapter headings found.")

    chapters_dir = output_dir / "chapters-chinese"
    chapters_dir.mkdir(parents=True, exist_ok=True)

    for i, (start_line, chinese_numeral, chapter_num) in enumerate(chapter_starts):
        # Determine end line (start of next chapter or end of file)
        end_line = (
            chapter_starts[i + 1][0]
            if i + 1 < len(chapter_starts)
            else len(lines)
        )

        # Get content (skip the chapter heading line)
        content_lines = trim_blank_edges(lines[start_line + 1 : end_line])

        # Create output with chapter header
        output_lines = [f"第{chinese_numeral}章", ""] + content_lines
        output_path = chapters_dir / f"chapter-{chapter_num:02d}.txt"
        output_path.write_text("\n".join(output_lines).rstrip() + "\n", encoding="utf-8")
        print(f"Created: {output_path.name}")


def parse_args() -> argparse.Namespace:
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent
    default_input = repo_root / "book" / "the-great-gatsby-chinese.txt"
    default_output = repo_root / "book"

    parser = argparse.ArgumentParser(description="Split Chinese Great Gatsby into chapter files.")
    parser.add_argument("--input", type=Path, default=default_input)
    parser.add_argument("--output", type=Path, default=default_output)
    parser.add_argument(
        "--no-copy-source",
        action="store_true",
        help="Do not copy the source text into the output folder.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path = args.input
    output_dir = args.output

    if not input_path.exists():
        raise SystemExit(f"Input file not found: {input_path}")

    if not args.no_copy_source:
        copy_source(input_path, output_dir)

    split_chapters(input_path, output_dir)
    print(f"\nDone! Chapters saved to: {output_dir / 'chapters-chinese'}")


if __name__ == "__main__":
    main()
