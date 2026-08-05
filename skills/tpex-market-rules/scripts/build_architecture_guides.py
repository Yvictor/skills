#!/usr/bin/env python3
"""Build TPEx broker-integration, market-data, and system-map references."""

from __future__ import annotations

from collections import Counter

from knowledge_common import ROOT, clean, evidence_anchors, load_rows


def source_sections(items: list[dict[str, str]], extraction: dict[str, dict[str, str]], anchor_count: int) -> list[str]:
    out: list[str] = []
    for item in items:
        report = extraction[item["index"]]
        out.extend([f"### {int(item['index']):03d}. {clean(item['title'])}", "", f"- Source: `{item['file']}`", f"- Effective/update label: {clean(item.get('updated', '')) or 'not stated'}", f"- Official entry: {item['source_page']}"])
        out.extend(f"- Evidence L{line}: {text}" for line, text in evidence_anchors(report["text_file"], anchor_count))
        out.append("")
    return out


def main() -> int:
    manifest, extraction = load_rows()
    integration_terms = ["FIX", "主機連線", "備援", "成交回報", "行情", "網路", "資訊架構", "測試"]
    integration_items = [item for item in manifest if item["category"] in {"market-data", "integration", "promotion"} or any(term in item["title"] for term in integration_terms)]
    handbook = [
        "# TPEx Broker–Exchange Integration", "",
        "## Layer model", "",
        "1. **Business workflow** owns account, order, execution, correction, lending, and settlement meaning.",
        "2. **Application protocol** encodes that meaning in FIX, TPEx host messages, reports, or files.",
        "3. **Transport/session** owns connectivity, login, heartbeat, sequence, reconnect, replay, and failover.",
        "4. **Market-data distribution** is a separate feed contract with its own versions, sequencing, formats, and effective dates.",
        "5. **Operations and reconciliation** use backup, secondary report, files, testing, and raw evidence to prove state.", "",
        "Do not infer transport from the phrase TCP/IP, do not infer legal eligibility from a protocol field, and do not merge current and future-effective feed versions.", "",
        "## Source-backed integration routes", "",
    ] + source_sections(integration_items, extraction, 3)

    feed_items = [item for item in manifest if item["category"] == "market-data"]
    feed = [
        "# TPEx Market-Data Format Cards", "",
        "The corpus retains Chinese and English specifications and multiple effective versions. Select by deployment date; use language pairs as cross-checks, not as permission to merge versions.", "",
        "## Version-selection checklist", "",
        "- Identify main-board stock feed versus broader TPEx feed.",
        "- Pin language, version label, publication/update date, and effective date.",
        "- Verify transport, channel, sequence, data type, scaling, code table, and recovery behavior in the selected source.",
        "- Test the future version before its effective date and retain the old decoder until cutover is complete.", "",
        "## Official specification cards", "",
    ] + source_sections(feed_items, extraction, 5)

    counts = Counter(item["category"] for item in manifest)
    mind = [
        "# TPEx Broker and Market-System Mind Map", "",
        "```mermaid", "flowchart TD", '  TPEx["TPEx official corpus: 100 attachments"]',
        '  TPEx --> REG["上櫃股票 / regular-stock"]', '  TPEx --> EMG["興櫃 / emerging"]',
        '  TPEx --> BOND["債券 / bond"]', '  TPEx --> DER["衍生品與 TR"]',
        '  TPEx --> RFQ["ETF RFQ"]', '  TPEx --> DATA["行情、網路、整合"]',
        '  REG --> ORDER["等價、零股、盤後、鉅額、定期定額"]',
        '  REG --> RISK["信用、借券、標借/標購、違約、改帳"]',
        '  REG --> PROTO["FIX、主機連線、回報、檔案"]',
        '  DER --> REPORT["申報格式、機構代號、Web/API、操作手冊"]',
        '  DATA --> VERSION["現行版與未來生效版分流"]', "```", "",
        "## Corpus counts", "", "| Category | Documents |", "| --- | ---: |",
    ]
    mind.extend(f"| {category} | {count} |" for category, count in sorted(counts.items()))
    mind.extend(["", "## Ambiguity map", "", "| Term | Required first split |", "| --- | --- |", "| 借券 | credit/short sale, SBL, tender borrow/purchase, or settlement-shortfall repair |", "| 回報 | order acknowledgement, execution report, secondary channel, file/report, or regulatory filing |", "| 行情 | broker reference file or real-time IP feed; then select version/effective date |", "| 改帳/違約 | account correction, emerging-account change, delayed settlement, or default |", "| 衍生品 | TPEx OTC/reporting system versus TAIFEX exchange-traded derivatives |", ""])

    (ROOT / "references/broker-exchange-integration.md").write_text("\n".join(handbook), encoding="utf-8")
    (ROOT / "references/market-data-format-cards.md").write_text("\n".join(feed), encoding="utf-8")
    (ROOT / "references/tpex-broker-mind-map.md").write_text("\n".join(mind), encoding="utf-8")
    print(f"Built integration handbook from {len(integration_items)} documents and {len(feed_items)} feed cards")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
