#!/usr/bin/env python3
"""Shared source-routing helpers for TPEx knowledge artifacts."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROUTES = {
    "regular-stock": ("上櫃股票交易、帳務與交割", "trading-markets.md"),
    "emerging-stock": ("興櫃交易與券商作業", "emerging-bonds-and-derivatives.md"),
    "emerging-account-change": ("興櫃改帳", "accounts-settlement-and-exceptions.md"),
    "bond": ("債券議價系統", "emerging-bonds-and-derivatives.md"),
    "derivatives": ("衍生性商品申報", "emerging-bonds-and-derivatives.md"),
    "trade-repository": ("交易資訊儲存庫與媒體申報", "emerging-bonds-and-derivatives.md"),
    "etf-rfq": ("ETF RFQ", "trading-markets.md"),
    "market-data": ("行情傳輸", "protocols-and-market-data.md"),
    "integration": ("網路、測試與整合", "protocols-and-market-data.md"),
    "promotion": ("核心系統架構", "protocols-and-market-data.md"),
}


def load_rows() -> tuple[list[dict[str, str]], dict[str, dict[str, str]]]:
    manifest = json.loads((ROOT / "references/source-manifest.json").read_text(encoding="utf-8"))
    extraction = json.loads((ROOT / "references/extraction-report.json").read_text(encoding="utf-8"))
    return manifest, {row["index"]: row for row in extraction}


def clean(value: str) -> str:
    return " ".join(value.replace("|", "/").replace("`", "'").split())


def text_lines(text_file: str) -> list[tuple[int, str]]:
    text = (ROOT / text_file).read_text(encoding="utf-8", errors="replace")
    return [(n, clean(line)) for n, line in enumerate(text.splitlines(), 1) if clean(line)]


def evidence_anchors(text_file: str, limit: int = 3) -> list[tuple[int, str]]:
    candidates: list[tuple[int, int, str]] = []
    keywords = re.compile(
        r"AP.?CODE|FIX|TCP/?IP|欄位|格式|代號|時間|交易|申報|回報|委託|成交|借券|信用|交割|行情|版本|生效|錯誤|資料檔",
        re.IGNORECASE,
    )
    for number, line in text_lines(text_file):
        if line.startswith(("#", "- 原始 URL:", "- 來源檔案:", "- 更新日期:", "- 文件名稱:", "- 類別:")):
            continue
        if not 12 <= len(line) <= 220:
            continue
        score = 3 * bool(keywords.search(line)) + 2 * bool(re.search(r"\d", line))
        score += bool(re.search(r"[:：=]|T\+\d|\d{1,2}[:：]\d{2}", line))
        candidates.append((score, number, line))
    candidates.sort(key=lambda row: (-row[0], row[1]))
    selected: list[tuple[int, str]] = []
    seen: set[str] = set()
    for _score, number, line in candidates:
        key = re.sub(r"\W", "", line)[:60]
        if key in seen:
            continue
        seen.add(key)
        selected.append((number, line))
        if len(selected) == limit:
            break
    return selected


def route(category: str) -> tuple[str, str]:
    return ROUTES.get(category, ("其他官方文件", "query-guide.md"))


def guide_for(item: dict[str, str]) -> str:
    """Choose the synthesized guide by owning system plus title-level workflow."""
    title = item["title"]
    if item["category"] == "regular-stock":
        if any(term in title for term in ["信用", "借", "標購", "標借", "融通"]):
            return "financing-lending-and-shortfall.md"
        if any(term in title for term in ["開戶", "帳", "違約", "交割"]):
            return "accounts-settlement-and-exceptions.md"
        if any(term in title for term in ["FIX", "主機連線", "成交回報", "備援", "行情", "資訊架構", "資料檔", "統計檔"]):
            return "protocols-and-market-data.md"
        if any(term in title for term in ["ETF", "流動量", "定期定額"]):
            return "products-liquidity-and-issuance.md"
    return route(item["category"])[1]
