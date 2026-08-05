#!/usr/bin/env python3
"""Discover and download official TPEx computer-information documents."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urljoin, urlparse, urlunparse

import requests
import urllib3
from bs4 import BeautifulSoup

BASE_URL = "https://dsp.tpex.org.tw"
USER_AGENT = "Mozilla/5.0 (compatible; yvictor-skill-builder/1.0)"
SKILL_ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "regular-stock": "/web/system/mainboard.php",
    "emerging-stock": "/web/system/emerging.php",
    "emerging-account-change": "/web/system/emg_account_change.php",
    "bond": "/web/system/bond.php",
    "derivatives": "/web/system/tads.php",
    "trade-repository": "/web/system/tr.php",
    "etf-rfq": "/web/system/etfrfq.php",
    "market-data": "/web/system/trainsmit.php",
    "integration": "/web/system/integration.php",
    "co-location": "/web/system/co_location.php",
    "promotion": "/web/system/promotion.php",
}
DOCUMENT_EXTENSIONS = {".doc", ".docx", ".pdf", ".pptx", ".xls", ".xlsx", ".odt", ".ods", ".csv", ".txt"}
ARCHIVE_HINTS = ("手冊", "規格", "說明", "文件", "申請", "guide", "manual", "format", "spec")
SKIP_PATH_PARTS = ("04000001個人資料管理政策聲明", "/mops/home/java/", "/storage/tandem/")


@dataclass(frozen=True)
class InventoryItem:
    category: str
    title: str
    updated: str
    source_page: str
    download_url: str
    suffix: str
    selected: bool
    selection_reason: str


def quote_url(url: str) -> str:
    parsed = urlparse(url)
    path = quote(unquote(parsed.path), safe="/%")
    query = quote(unquote(parsed.query), safe="=&?/:,+%")
    return urlunparse((parsed.scheme, parsed.netloc, path, parsed.params, query, parsed.fragment))


def request_bytes(session: requests.Session, url: str) -> bytes:
    response = session.get(quote_url(url), timeout=90)
    response.raise_for_status()
    return response.content


def normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def suffix_from_url(url: str) -> str:
    return Path(unquote(urlparse(url).path)).suffix.lower()


def update_from_url(url: str) -> str:
    value = parse_qs(urlparse(url).query).get("t", [""])[0]
    return f"{value[:4]}-{value[4:6]}-{value[6:]}" if re.fullmatch(r"20\d{6}", value) else value


def select_document(url: str, title: str, suffix: str) -> tuple[bool, str]:
    lower_url = unquote(url).lower()
    searchable = f"{title} {unquote(urlparse(url).path)}".lower()
    if any(part.lower() in lower_url for part in SKIP_PATH_PARTS):
        return False, "site-global-or-live-data"
    if suffix in DOCUMENT_EXTENSIONS:
        return True, "document-extension"
    if suffix == ".zip" and any(hint in searchable for hint in ARCHIVE_HINTS):
        return True, "documentation-archive"
    if suffix in {".exe", ".msi", ".dat"}:
        return False, "binary-or-live-data"
    return False, "unsupported-or-application-archive"


def row_update(row_text: str, url: str) -> str:
    from_url = update_from_url(url)
    if from_url:
        return from_url
    match = re.search(r"(?<!\d)(\d{2,3}[./-]\d{1,2}[./-]\d{1,2})(?!\d)", row_text)
    return match.group(1) if match else ""


def parse_page(html: str, category: str, source_page: str) -> list[InventoryItem]:
    soup = BeautifulSoup(html, "html.parser")
    found: list[InventoryItem] = []
    for anchor in soup.select("a[href]"):
        href = normalize_text(anchor.get("href", ""))
        absolute = urljoin(source_page, href)
        parsed = urlparse(absolute)
        if parsed.netloc not in {"dsp.tpex.org.tw", "www.tpex.org.tw"} or "/storage/" not in parsed.path:
            continue
        row = anchor.find_parent("tr")
        cells = row.find_all(["th", "td"]) if row else []
        row_text = normalize_text(" ".join(cell.get_text(" ", strip=True) for cell in cells))
        title = normalize_text(cells[0].get_text(" ", strip=True)) if cells else ""
        if not title or title.startswith("下載"):
            title = normalize_text(anchor.get("title", "")) or normalize_text(anchor.get_text(" ", strip=True))
        title = re.sub(r"^(?:開啟新視窗，連結至：|下載(?:DOC|PDF|檔案)?\s*)", "", title).strip()
        if title.lower() in {"鏈結頁面名稱", "zip", "doc", "pdf", "下載"}:
            title = Path(unquote(parsed.path)).stem
        suffix = suffix_from_url(absolute)
        selected, reason = select_document(absolute, title, suffix)
        found.append(InventoryItem(category, title or Path(unquote(parsed.path)).name, row_update(row_text, absolute), source_page, absolute, suffix, selected, reason))
    return found


def deduplicate(items: list[InventoryItem]) -> list[InventoryItem]:
    unique: dict[tuple[str, str], InventoryItem] = {}
    for item in items:
        key = (item.category, unquote(urlparse(item.download_url).path))
        previous = unique.get(key)
        if previous is None or (item.updated and item.updated > previous.updated):
            unique[key] = item
    return list(unique.values())


def safe_name(value: str) -> str:
    return re.sub(r"[^\w\u4e00-\u9fff.-]+", "_", value, flags=re.UNICODE).strip("_.")[:150]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with path.with_suffix(".csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else [], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def load_pages(session: requests.Session, pages_dir: Path | None) -> list[InventoryItem]:
    items: list[InventoryItem] = []
    for category, page_path in PAGES.items():
        source_page = urljoin(BASE_URL, page_path)
        if pages_dir:
            html = (pages_dir / f"tpex-{Path(page_path).stem}.html").read_text(encoding="utf-8")
        else:
            html = request_bytes(session, source_page).decode("utf-8", errors="replace")
        items.extend(parse_page(html, category, source_page))
    return deduplicate(items)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory-only", action="store_true")
    parser.add_argument("--insecure", action="store_true", help="Disable TLS verification for TPEx's legacy certificate")
    parser.add_argument("--pages-dir", type=Path)
    parser.add_argument("--sleep", type=float, default=0.15)
    parser.add_argument("--output-dir", type=Path, default=SKILL_ROOT / "assets/source-files")
    parser.add_argument("--inventory", type=Path, default=SKILL_ROOT / "references/source-inventory.json")
    parser.add_argument("--manifest", type=Path, default=SKILL_ROOT / "references/source-manifest.json")
    args = parser.parse_args()

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})
    if args.insecure:
        session.verify = False
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    inventory = load_pages(session, args.pages_dir)
    write_rows(args.inventory, [asdict(item) for item in inventory])
    selected = [item for item in inventory if item.selected]
    print(f"Discovered {len(inventory)} unique links; selected {len(selected)} documents")
    if args.inventory_only:
        return 0

    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, object]] = []
    for index, item in enumerate(selected, start=1):
        content = request_bytes(session, item.download_url)
        title_for_file = re.sub(r"\.(?:docx?|pdf|pptx|xlsx?|od[ts]|csv|txt|zip)$", "", item.title, flags=re.I)
        filename = f"{index:03d}_{safe_name(item.category)}_{safe_name(title_for_file)}{item.suffix}"
        path = args.output_dir / filename
        path.write_bytes(content)
        manifest.append({"index": str(index), "exchange": "TPEx", "category": item.category, "title": item.title, "updated": item.updated, "source_page": item.source_page, "download_url": item.download_url, "file": path.relative_to(SKILL_ROOT).as_posix(), "bytes": str(path.stat().st_size), "sha256": sha256(path)})
        print(f"{index:03d} {item.category} {item.title} -> {path.name}")
        time.sleep(args.sleep)
    write_rows(args.manifest, manifest)
    print(f"Downloaded {len(manifest)} TPEx documents")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
