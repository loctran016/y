#!/usr/bin/env python3
"""Liệt kê Markdown cùng metadata cơ bản và số khối ClinicalMatrix."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


MATRIX_OPEN = re.compile(r"^\s*```matrix\b", re.IGNORECASE)
HEADING = re.compile(r"^\s{0,3}#\s+(.+?)\s*#*\s*$")
FRONTMATTER_KEY = re.compile(r"^([A-Za-z0-9_-]+)\s*:\s*(.*?)\s*$")
METADATA_LINE_LIMIT = 256
METADATA_CHAR_LIMIT = 65536


def scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_tags(value: str) -> list[str]:
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        return [scalar(item) for item in value[1:-1].split(",") if item.strip()]
    return [scalar(value)] if value else []


def extract_metadata(lines: list[str]) -> dict[str, Any]:
    metadata: dict[str, Any] = {}
    in_frontmatter = bool(lines and lines[0].strip() == "---")
    frontmatter_finished = False

    line_index = 0
    metadata_lines = lines[:METADATA_LINE_LIMIT]
    while line_index < len(metadata_lines):
        line = metadata_lines[line_index]
        if in_frontmatter and not frontmatter_finished:
            if line_index > 0 and line.strip() == "---":
                frontmatter_finished = True
                line_index += 1
                continue
            match = FRONTMATTER_KEY.match(line)
            if match:
                key, value = match.groups()
                normalized = key.lower().replace("-", "_")
                if normalized == "tags":
                    metadata["tags"] = parse_tags(value)
                    if not value:
                        block_tags = []
                        next_index = line_index + 1
                        while next_index < len(metadata_lines):
                            tag_match = re.match(r"^\s+-\s+(.+?)\s*$", metadata_lines[next_index])
                            if not tag_match:
                                break
                            block_tags.append(scalar(tag_match.group(1)))
                            next_index += 1
                        metadata["tags"] = block_tags
                        line_index = next_index
                        continue
                elif normalized in {
                    "title",
                    "description",
                    "y_nghia",
                    "source_skill",
                    "generated_by",
                }:
                    metadata[normalized] = scalar(value)
            line_index += 1
            continue

        if not metadata.get("title"):
            match = HEADING.match(line)
            if match:
                metadata["title"] = match.group(1).strip()
        line_index += 1

    if "description" not in metadata and "y_nghia" in metadata:
        metadata["description"] = metadata["y_nghia"]
    metadata.setdefault("tags", [])
    return metadata


def inspect_markdown(path: Path, relative_path: str) -> dict[str, Any]:
    metadata_lines: list[str] = []
    metadata_size = 0
    matrix_count = 0
    metadata_window_open = True

    try:
        with path.open("r", encoding="utf-8-sig", errors="strict") as source:
            for line_number, line in enumerate(source, start=1):
                if metadata_window_open:
                    if line_number <= METADATA_LINE_LIMIT and metadata_size < METADATA_CHAR_LIMIT:
                        metadata_lines.append(line.rstrip("\r\n"))
                        metadata_size += len(line.encode("utf-8"))
                    else:
                        metadata_window_open = False
                if MATRIX_OPEN.match(line):
                    matrix_count += 1
    except UnicodeDecodeError as error:
        raise ValueError(f"không đọc được UTF-8 tại byte {error.start}") from error

    metadata = extract_metadata(metadata_lines)
    return {
        "path": relative_path,
        "title": metadata.get("title") or path.stem,
        "description": metadata.get("description"),
        "y_nghia": metadata.get("y_nghia"),
        "tags": metadata["tags"],
        "has_matrix": matrix_count > 0,
        "matrix_count": matrix_count,
        "source_skill": metadata.get("source_skill") or metadata.get("generated_by"),
        "size_bytes": path.stat().st_size,
    }


def find_markdown(input_path: Path) -> tuple[list[Path], Path]:
    if input_path.is_file():
        if input_path.suffix.lower() != ".md":
            raise ValueError("đường dẫn file phải có phần mở rộng .md")
        return [input_path], input_path.parent
    if not input_path.is_dir():
        raise ValueError(f"không tìm thấy đường dẫn: {input_path}")
    return sorted(input_path.rglob("*.md")), input_path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Liệt kê file Markdown, metadata và số khối ```matrix```."
    )
    parser.add_argument("path", type=Path, help="đường dẫn tới thư mục hoặc file .md")
    parser.add_argument("--json", action="store_true", help="xuất kết quả dạng JSON")
    args = parser.parse_args()

    try:
        paths, root = find_markdown(args.path)
    except ValueError as error:
        print(f"Lỗi: {error}", file=sys.stderr)
        return 2

    records: list[dict[str, Any]] = []
    failures = 0
    for path in paths:
        try:
            records.append(inspect_markdown(path, path.relative_to(root).as_posix()))
        except (OSError, ValueError) as error:
            failures += 1
            print(f"Lỗi đọc {path}: {error}", file=sys.stderr)

    if args.json:
        print(json.dumps(records, ensure_ascii=False, indent=2))
    else:
        if not records:
            print("Không tìm thấy file Markdown đọc được.")
        for record in records:
            title = record["title"] or "(chưa có tiêu đề)"
            description = record["description"] or record["y_nghia"] or ""
            tags = ", ".join(record["tags"])
            matrix = f"{record['matrix_count']} khối matrix"
            print(f"{record['path']}  |  {title}  |  {matrix}  |  {record['size_bytes']} byte")
            if description or tags or record["source_skill"]:
                details = []
                if description:
                    details.append(f"Mô tả: {description}")
                if tags:
                    details.append(f"Tags: {tags}")
                if record["source_skill"]:
                    details.append(f"Skill nguồn: {record['source_skill']}")
                print("  " + " | ".join(details))
        print(f"Tổng: {len(records)} file đọc được / {len(paths)} file Markdown")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
