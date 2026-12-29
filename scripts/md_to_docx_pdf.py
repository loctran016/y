#!/usr/bin/env python3
"""Chuyển Markdown sang DOCX và PDF bằng mdmint hoặc pandoc."""

from __future__ import annotations

import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path


def markdown_files(input_path: Path) -> list[Path]:
    if input_path.is_file():
        if input_path.suffix.lower() != ".md":
            raise ValueError("đường dẫn file phải có phần mở rộng .md")
        return [input_path]
    if not input_path.is_dir():
        raise ValueError(f"không tìm thấy đường dẫn: {input_path}")
    return sorted(input_path.rglob("*.md"))


def select_converter() -> tuple[str, list[str]]:
    mdmint = shutil.which("mdmint")
    if mdmint:
        return "mdmint", [mdmint]
    if importlib.util.find_spec("mdmint") is not None:
        return "mdmint", [sys.executable, "-m", "mdmint"]
    pandoc = shutil.which("pandoc")
    if pandoc:
        return "pandoc", [pandoc]
    raise RuntimeError(
        "Không tìm thấy mdmint hoặc pandoc. Cài mdmint bằng "
        "`python3 -m pip install mdmint`, hoặc cài pandoc và bộ máy PDF "
        "(ví dụ LaTeX) để xuất PDF."
    )


def convert(converter: list[str], source: Path, target: Path) -> None:
    # mdmint và pandoc đều nhận file nguồn cùng tùy chọn -o cho file đích.
    result = subprocess.run(
        [*converter, str(source), "-o", str(target)],
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip() or "không có thông tin lỗi"
        raise RuntimeError(detail)
    if not target.is_file():
        raise RuntimeError(f"công cụ kết thúc không lỗi nhưng không tạo {target.name}")


def process_file(source: Path, converter_name: str, converter: list[str], overwrite: bool) -> bool:
    targets = [source.with_suffix(".docx"), source.with_suffix(".pdf")]
    missing = [target for target in targets if not target.exists()]

    if overwrite:
        missing = targets
    elif len(missing) != len(targets):
        existing = [target.name for target in targets if target.exists()]
        print(f"  Giữ nguyên file đã có: {', '.join(existing)}")

    if not missing:
        print("  Bỏ qua: cả DOCX và PDF đã tồn tại (không ghi đè).")
        return True

    for target in missing:
        print(f"  Tạo {target.name} bằng {converter_name}...")
        try:
            convert(converter, source, target)
        except (OSError, RuntimeError) as error:
            print(f"  Lỗi khi tạo {target.name}: {error}", file=sys.stderr)
            return False
    return all(target.is_file() for target in targets)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Tạo file .docx và .pdf kế bên file Markdown."
    )
    parser.add_argument("path", type=Path, help="file .md hoặc thư mục cần duyệt đệ quy")
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="cho phép ghi đè file DOCX/PDF đã có",
    )
    args = parser.parse_args()

    try:
        files = markdown_files(args.path)
        converter_name, converter = select_converter()
    except (ValueError, RuntimeError) as error:
        print(f"Lỗi: {error}", file=sys.stderr)
        return 2

    total = len(files)
    completed = 0
    print(f"Dùng {converter_name}; tìm thấy {total} file Markdown.")
    for number, source in enumerate(files, start=1):
        print(f"[{number}/{total}] {source}")
        if process_file(source, converter_name, converter, args.overwrite):
            completed += 1

    print(f"Hoàn tất: {completed}/{total} file có đủ DOCX và PDF.")
    return 0 if completed == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
