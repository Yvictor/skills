#!/usr/bin/env python3
"""Extract searchable text from the downloaded TAIFEX corpus."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

from odf import teletype
from odf.opendocument import load as load_odf
from odf.text import P
from openpyxl import load_workbook
from pptx import Presentation
from pypdf import PdfReader
import xlrd


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_SUFFIXES = {".doc", ".docx", ".pdf", ".pptx", ".xls", ".xlsx", ".odt", ".ods", ".txt", ".csv", ".zip"}


def clean_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\x00", "")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    return text.strip() + "\n"


def extract_word(path: Path) -> str:
    result = subprocess.run(["textutil", "-convert", "txt", "-stdout", str(path)], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.decode("utf-8", errors="replace")


def extract_pdf(path: Path) -> str:
    pages = []
    for page_number, page in enumerate(PdfReader(str(path)).pages, 1):
        pages.append(f"\n\n--- page {page_number} ---\n\n{page.extract_text() or ''}")
    return "".join(pages)


def extract_pptx(path: Path) -> str:
    slides = []
    for number, slide in enumerate(Presentation(str(path)).slides, 1):
        text = "\n".join(shape.text for shape in slide.shapes if hasattr(shape, "text") and shape.text)
        slides.append(f"\n\n--- slide {number} ---\n\n{text}")
    return "".join(slides)


def extract_xlsx(path: Path) -> str:
    workbook = load_workbook(path, read_only=True, data_only=True)
    parts: list[str] = []
    for sheet in workbook.worksheets:
        parts.append(f"\n\n--- sheet {sheet.title} ---\n")
        for row in sheet.iter_rows(values_only=True):
            values = [str(value) if value is not None else "" for value in row]
            if any(values):
                parts.append("\t".join(values).rstrip())
    return "\n".join(parts)


def extract_xls(path: Path) -> str:
    workbook = xlrd.open_workbook(path)
    parts: list[str] = []
    for sheet in workbook.sheets():
        parts.append(f"\n\n--- sheet {sheet.name} ---\n")
        for row_number in range(sheet.nrows):
            values = [str(sheet.cell_value(row_number, column)) for column in range(sheet.ncols)]
            if any(values):
                parts.append("\t".join(values).rstrip())
    return "\n".join(parts)


def extract_odf(path: Path) -> str:
    document = load_odf(str(path))
    return "\n".join(teletype.extractText(paragraph) for paragraph in document.getElementsByType(P))


def extract_zip(path: Path, depth: int = 0) -> str:
    if depth > 2:
        raise ValueError("archive nesting exceeds two levels")
    parts: list[str] = []
    with zipfile.ZipFile(path) as archive, tempfile.TemporaryDirectory() as temp_dir:
        for number, member in enumerate(archive.infolist(), 1):
            if member.is_dir():
                continue
            suffix = Path(member.filename).suffix.lower()
            if suffix not in ARCHIVE_SUFFIXES:
                continue
            temp_path = Path(temp_dir) / f"{number:04d}{suffix}"
            temp_path.write_bytes(archive.read(member))
            text, method = extract_file(temp_path, depth + 1)
            parts.append(f"\n\n=== archive member {member.filename} ({method}) ===\n\n{text}")
    if not parts:
        raise ValueError(f"no supported documents in archive: {path.name}")
    return "".join(parts)


def extract_file(path: Path, depth: int = 0) -> tuple[str, str]:
    suffix = path.suffix.lower()
    if suffix in {".doc", ".docx"}:
        return extract_word(path), "textutil"
    if suffix == ".pdf":
        return extract_pdf(path), "pypdf"
    if suffix == ".pptx":
        return extract_pptx(path), "python-pptx"
    if suffix == ".xlsx":
        return extract_xlsx(path), "openpyxl"
    if suffix == ".xls":
        return extract_xls(path), "xlrd"
    if suffix in {".odt", ".ods"}:
        return extract_odf(path), "odfpy"
    if suffix == ".zip":
        return extract_zip(path, depth), "archive-recursive"
    if suffix in {".txt", ".csv"}:
        return path.read_text(encoding="utf-8", errors="replace"), "plain-text"
    raise ValueError(f"unsupported file type: {path}")


def output_name(index: str, title: str) -> str:
    title = re.sub(r"\.(?:docx?|pdf|pptx?|xlsx?|od[ts]|csv|txt|zip)$", "", title, flags=re.IGNORECASE)
    safe = re.sub(r"[^\w\u4e00-\u9fff.-]+", "_", title, flags=re.UNICODE).strip("_")[:160]
    return f"{int(index):03d}_{safe}.txt"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", type=Path, default=ROOT / "references/source-manifest.json")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "assets/extracted-text")
    args = parser.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report: list[dict[str, str]] = []
    failures = 0
    for item in manifest:
        source = ROOT / item["file"]
        try:
            body, method = extract_file(source)
            body = clean_text(body)
            out_path = args.output_dir / output_name(item["index"], item["title"])
            header = (
                f"# {item['title']}\n\n- 交易所: TAIFEX\n- 分類: {item['category']}\n"
                f"- 更新日期: {item['updated']}\n- 來源頁: {item['source_page']}\n"
                f"- 原始 URL: {item['download_url']}\n- 來源檔案: {item['file']}\n"
                f"- SHA256: {item['sha256']}\n- 抽取方式: {method}\n\n---\n\n"
            )
            out_path.write_text(header + body, encoding="utf-8")
            status = "ok" if len(body.strip()) >= 20 else "no-text"
            row = {"index": item["index"], "category": item["category"], "title": item["title"], "source_file": item["file"], "text_file": out_path.relative_to(ROOT).as_posix(), "method": method, "chars": str(len(body)), "status": status, "error": ""}
            print(f"{int(item['index']):03d} {method:18s} {len(body):9d} {status:7s} {out_path.name}")
        except Exception as exc:
            failures += 1
            row = {"index": item["index"], "category": item["category"], "title": item["title"], "source_file": item["file"], "text_file": "", "method": "", "chars": "0", "status": "error", "error": f"{type(exc).__name__}: {exc}"}
            print(f"ERROR {item['index']} {source.name}: {row['error']}")
        report.append(row)
    (ROOT / "references/extraction-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Extracted {len(report) - failures}/{len(report)} TAIFEX documents")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
