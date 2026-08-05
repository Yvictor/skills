#!/usr/bin/env python3
"""Shared routing and evidence helpers for TAIFEX knowledge artifacts."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATEGORY_DOMAIN = {
    "technical": "交易/行情技術與連線",
    "change-briefing": "版本變更與測試",
    "trading-rule": "交易制度與契約",
    "clearing-rule": "結算、保證金與部位",
    "information-rule": "交易資訊使用與連線契約",
    "clearing-form": "結算會員與期貨商作業表單",
    "otc-clearing": "店頭衍生品集中結算",
}


def load_rows() -> tuple[list[dict[str, str]], dict[str, dict[str, str]]]:
    manifest = json.loads((ROOT / "references/source-manifest.json").read_text(encoding="utf-8"))
    extraction = json.loads((ROOT / "references/extraction-report.json").read_text(encoding="utf-8"))
    return manifest, {row["index"]: row for row in extraction}


def clean(value: str) -> str:
    return " ".join(value.replace("|", "/").replace("`", "'").split())


def text_lines(text_file: str) -> list[tuple[int, str]]:
    text = (ROOT / text_file).read_text(encoding="utf-8", errors="replace")
    return [(number, clean(line)) for number, line in enumerate(text.splitlines(), 1) if clean(line)]


def evidence_anchors(text_file: str, limit: int = 3) -> list[tuple[int, str]]:
    keywords = re.compile(
        r"TMP|FIX|SFTP|Session|欄位|格式|代號|時間|交易|委託|成交|回報|部位|保證金|結算|契約|行情|版本|生效|錯誤|風險|價格|數量",
        re.IGNORECASE,
    )
    candidates: list[tuple[int, int, str]] = []
    for number, line in text_lines(text_file):
        if line.startswith(("#", "- 交易所:", "- 原始 URL:", "- 來源檔案:", "- 更新日期:", "- 分類:", "- 來源頁:", "- SHA256:", "- 抽取方式:")):
            continue
        if not 12 <= len(line) <= 240:
            continue
        score = 3 * bool(keywords.search(line)) + 2 * bool(re.search(r"\d", line))
        score += bool(re.search(r"[:：=]|T\+\d|\d{1,2}[:：]\d{2}", line))
        candidates.append((score, number, line))
    candidates.sort(key=lambda row: (-row[0], row[1]))
    out: list[tuple[int, str]] = []
    seen: set[str] = set()
    for _score, number, line in candidates:
        key = re.sub(r"\W", "", line)[:70]
        if key in seen:
            continue
        seen.add(key)
        out.append((number, line))
        if len(out) == limit:
            break
    return out


def guide_for(item: dict[str, str]) -> str:
    category, title = item["category"], item["title"]
    if category == "technical":
        if any(term in title for term in ["測試", "假開盤"]):
            return "testing-change-and-operations.md"
        if any(term in title for term in ["資訊傳輸手冊", "逐筆行情", "行情測試", "交易資訊申報"]):
            return "market-data-and-information-use.md"
        if any(term in title for term in ["CCP", "店頭衍生"]):
            return "otc-clearing.md"
        return "protocols-and-connectivity.md"
    if category == "change-briefing":
        return "testing-change-and-operations.md"
    if category == "trading-rule":
        if "契約交易規則" in title or "契約規格" in title or "鉅額交易" in title or "造市者" in title:
            return "trading-and-contracts.md"
        return "order-session-and-risk-controls.md"
    if category == "clearing-rule":
        return "clearing-margin-and-positions.md"
    if category == "information-rule":
        return "market-data-and-information-use.md"
    if category == "clearing-form":
        return "forms-and-member-operations.md"
    if category == "otc-clearing":
        return "otc-clearing.md"
    return "query-guide.md"
