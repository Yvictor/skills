#!/usr/bin/env python3
"""Discover and download the public official TAIFEX rule/technical corpus."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

import requests
import urllib3
from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
BASE = "https://www.taifex.com.tw"
USER_AGENT = "taifex-market-rules-corpus/1.0 (+official-document-archiver)"
DOCUMENT_SUFFIXES = {".pdf", ".doc", ".docx", ".odt", ".ods", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".csv", ".zip"}
OFFICIAL_HOSTS = {"www.taifex.com.tw", "taifex.com.tw", "report.taifex.com.tw", "activity.taifex.com.tw"}
LEGACY_TLS_HOSTS = {"activity.taifex.com.tw"}
DETAIL_LISTS = [
    ("technical", f"{BASE}/cht/8/techDocs", "techDocsDetails", "TechDocs"),
    ("change-briefing", f"{BASE}/cht/8/infoDocs", "infoDocsDetails", "InfoDocs"),
]
DIRECT_PAGES = [
    ("trading-rule", f"{BASE}/cht/6/tradingRule", "/file/taifex/CHINESE/6/trade/"),
    ("clearing-rule", f"{BASE}/cht/6/clearingRule", "/file/taifex/CHINESE/6/clear/"),
    ("information-rule", f"{BASE}/cht/6/iTRule", "/file/taifex/CHINESE/6/tech/"),
    ("clearing-form", f"{BASE}/cht/8/settlementForms", "/file/taifex/CHINESE/8/8_2_5/"),
]
CCP_PAGE = "https://report.taifex.com.tw/file/taifex/event/cht/CCP/index.html"
DATE_RE = re.compile(r"\b(?:19|20)\d{2}[/-]\d{1,2}[/-]\d{1,2}\b")


@dataclass(frozen=True)
class InventoryItem:
    category: str
    title: str
    updated: str
    source_page: str
    detail_id: str
    download_url: str
    suffix: str
    selected: bool
    reason: str


def fetch(session: requests.Session, url: str) -> BeautifulSoup:
    response = session.get(url, timeout=60)
    response.raise_for_status()
    return BeautifulSoup(response.content, "html.parser", from_encoding="utf-8")


def download_response(session: requests.Session, url: str, allow_legacy_tls: bool) -> requests.Response:
    host = (urlparse(url).hostname or "").lower()
    verify = not (allow_legacy_tls and host in LEGACY_TLS_HOSTS)
    response = session.get(url, timeout=120, verify=verify)
    response.raise_for_status()
    return response


def suffix_for(url: str) -> str:
    return Path(unquote(urlparse(url).path)).suffix.lower()


def normalize_date(value: str) -> str:
    match = DATE_RE.search(value)
    return match.group(0).replace("/", "-") if match else ""


def clean_title(value: str) -> str:
    return " ".join(value.replace("\xa0", " ").split()).strip(" -–—")


def selection(url: str) -> tuple[bool, str]:
    host = (urlparse(url).hostname or "").lower()
    suffix = suffix_for(url)
    if host not in OFFICIAL_HOSTS:
        return False, "non-official-host"
    if suffix not in DOCUMENT_SUFFIXES:
        return False, "unsupported-extension"
    return True, "official-document"


def detail_items(session: requests.Session) -> list[InventoryItem]:
    items: list[InventoryItem] = []
    for category, list_url, detail_name, attachment_dir in DETAIL_LISTS:
        page = fetch(session, list_url)
        for row in page.select("tr"):
            link = row.select_one(f'a[href*="{detail_name}?idx="]')
            if not link:
                continue
            detail_url = urljoin(list_url, link.get("href", ""))
            detail_id = re.search(r"idx=(\d+)", detail_url).group(1)  # type: ignore[union-attr]
            title = clean_title(link.get_text(" ", strip=True))
            updated = normalize_date(row.get_text(" ", strip=True))
            detail = fetch(session, detail_url)
            path_marker = f"/file/taifex/CHINESE/11/{attachment_dir}/{detail_id}/"
            attachments = []
            for anchor in detail.select("a[href]"):
                url = urljoin(detail_url, anchor.get("href", "").strip())
                if path_marker.lower() not in unquote(urlparse(url).path).lower():
                    continue
                attachments.append((anchor, url))
            for anchor, url in attachments:
                label = clean_title(anchor.get_text(" ", strip=True)) or Path(unquote(urlparse(url).path)).stem
                item_title = title if len(attachments) == 1 and label in title else f"{title} — {label}"
                selected, reason = selection(url)
                items.append(InventoryItem(category, item_title, updated, detail_url, detail_id, url, suffix_for(url), selected, reason))
    return items


def direct_items(session: requests.Session) -> list[InventoryItem]:
    items: list[InventoryItem] = []
    for category, page_url, path_marker in DIRECT_PAGES:
        page = fetch(session, page_url)
        for row in page.select("tr"):
            anchor = next((a for a in row.select("a[href]") if path_marker.lower() in unquote(urlparse(urljoin(page_url, a.get("href", ""))).path).lower()), None)
            if not anchor:
                continue
            url = urljoin(page_url, anchor.get("href", "").strip())
            values = [clean_title(value) for value in row.stripped_strings if clean_title(value) and clean_title(value) != "下載"]
            title = next((value for value in values if not value.isdigit() and not DATE_RE.fullmatch(value)), Path(unquote(urlparse(url).path)).stem)
            updated = next((normalize_date(value) for value in values if normalize_date(value)), "")
            selected, reason = selection(url)
            items.append(InventoryItem(category, title, updated, page_url, "", url, suffix_for(url), selected, reason))
    return items


def ccp_items(session: requests.Session) -> list[InventoryItem]:
    page = fetch(session, CCP_PAGE)
    items: list[InventoryItem] = []
    for anchor in page.select("a[href]"):
        url = urljoin(CCP_PAGE, anchor.get("href", "").strip())
        decoded_path = unquote(urlparse(url).path).lower()
        if "/ccp/" not in decoded_path and "ccp_" not in decoded_path:
            continue
        selected, reason = selection(url)
        if suffix_for(url) not in DOCUMENT_SUFFIXES:
            continue
        title = clean_title(anchor.get_text(" ", strip=True)) or Path(unquote(urlparse(url).path)).stem
        items.append(InventoryItem("otc-clearing", title, normalize_date(title), CCP_PAGE, "", url, suffix_for(url), selected, reason))
    return items


def deduplicate(items: list[InventoryItem]) -> list[InventoryItem]:
    unique: dict[str, InventoryItem] = {}
    for item in items:
        key = item.download_url.strip()
        previous = unique.get(key)
        if previous is None or (not previous.title and item.title):
            unique[key] = item
    return list(unique.values())


def safe_name(value: str) -> str:
    value = re.sub(r"\.(?:docx?|pdf|pptx?|xlsx?|od[ts]|csv|txt|zip)$", "", value, flags=re.IGNORECASE)
    return re.sub(r"[^\w\u4e00-\u9fff.-]+", "_", value, flags=re.UNICODE).strip("_.")[:150]


def digest(path: Path) -> str:
    sha = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with path.with_suffix(".csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else [], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory-only", action="store_true")
    parser.add_argument("--insecure-legacy-hosts", action="store_true", help="Disable TLS verification only for the explicit legacy TAIFEX host allowlist")
    parser.add_argument("--sleep", type=float, default=0.1)
    parser.add_argument("--inventory", type=Path, default=ROOT / "references/source-inventory.json")
    parser.add_argument("--manifest", type=Path, default=ROOT / "references/source-manifest.json")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "assets/source-files")
    args = parser.parse_args()

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})
    if args.insecure_legacy_hosts:
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    inventory = deduplicate(detail_items(session) + direct_items(session) + ccp_items(session))
    write_rows(args.inventory, [asdict(item) for item in inventory])
    selected = [item for item in inventory if item.selected]
    print(f"Discovered {len(inventory)} unique TAIFEX documents; selected {len(selected)}")
    if args.inventory_only:
        return 0

    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, object]] = []
    for index, item in enumerate(selected, 1):
        filename = f"{index:03d}_{safe_name(item.category)}_{safe_name(item.title)}{item.suffix}"
        path = args.output_dir / filename
        if path.exists() and path.stat().st_size:
            print(f"{index:03d} reuse {filename}")
        else:
            response = download_response(session, item.download_url, args.insecure_legacy_hosts)
            path.write_bytes(response.content)
        manifest.append({
            "index": str(index), "exchange": "TAIFEX", "category": item.category,
            "title": item.title, "updated": item.updated, "source_page": item.source_page,
            "detail_id": item.detail_id, "download_url": item.download_url,
            "file": path.relative_to(ROOT).as_posix(), "bytes": str(path.stat().st_size), "sha256": digest(path),
        })
        print(f"{index:03d} {item.category} {item.title} -> {filename}")
        time.sleep(args.sleep)
    write_rows(args.manifest, manifest)
    print(f"Downloaded {len(manifest)} TAIFEX documents")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
