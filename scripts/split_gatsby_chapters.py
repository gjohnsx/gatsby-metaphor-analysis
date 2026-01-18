#!/usr/bin/env python3
"""Split the Great Gatsby text into chapter files."""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path


START_MARKER = "*** START OF THE PROJECT GUTENBERG EBOOK THE GREAT GATSBY ***"
END_MARKER = "*** END OF THE PROJECT GUTENBERG EBOOK THE GREAT GATSBY ***"
ROMAN_RE = re.compile(r"^\s*[IVXLCDM]+\s*$")


def find_marker_index(lines: list[str], marker: str) -> int | None:
    for idx, line in enumerate(lines):
        if marker in line:
            return idx
    return None


def previous_non_empty(lines: list[str], idx: int) -> str | None:
    current = idx - 1
    while current >= 0:
        if lines[current].strip():
            return lines[current]
        current -= 1
    return None


def next_non_empty(lines: list[str], idx: int) -> str | None:
    current = idx + 1
    while current < len(lines):
        if lines[current].strip():
            return lines[current]
        current += 1
    return None


def detect_chapter_starts(lines: list[str]) -> list[tuple[int, str]]:
    starts: list[tuple[int, str]] = []
    for idx, line in enumerate(lines):
        if not ROMAN_RE.match(line):
            continue
        prev_line = previous_non_empty(lines, idx)
        next_line = next_non_empty(lines, idx)
        if prev_line and ROMAN_RE.match(prev_line):
            continue
        if next_line and ROMAN_RE.match(next_line):
            continue
        starts.append((idx, line.strip()))
    return starts


def trim_blank_edges(lines: list[str]) -> list[str]:
    start = 0
    end = len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return lines[start:end]


def copy_source(input_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / input_path.name
    if destination.resolve() == input_path.resolve():
        return
    shutil.copyfile(input_path, destination)


def split_chapters(input_path: Path, output_dir: Path) -> None:
    text = input_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    start_idx = find_marker_index(lines, START_MARKER)
    if start_idx is None:
        start_idx = 0
    else:
        start_idx += 1

    end_idx = find_marker_index(lines, END_MARKER)
    if end_idx is None:
        end_idx = len(lines)

    body_lines = lines[start_idx:end_idx]
    chapter_starts = detect_chapter_starts(body_lines)
    if not chapter_starts:
        raise SystemExit("No chapter headings found.")

    chapters_dir = output_dir / "chapters"
    chapters_dir.mkdir(parents=True, exist_ok=True)

    for chapter_index, (start_line, roman_numeral) in enumerate(chapter_starts, start=1):
        end_line = (
            chapter_starts[chapter_index][0]
            if chapter_index < len(chapter_starts)
            else len(body_lines)
        )
        content_lines = trim_blank_edges(body_lines[start_line + 1 : end_line])
        output_lines = [f"Chapter {roman_numeral}", ""] + content_lines
        output_path = chapters_dir / f"chapter-{chapter_index:02d}.txt"
        output_path.write_text("\n".join(output_lines).rstrip() + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent
    default_input = repo_root / "the-great-gatsby.txt"
    default_output = repo_root / "book"

    parser = argparse.ArgumentParser(description="Split The Great Gatsby into chapter files.")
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


if __name__ == "__main__":
    main()
