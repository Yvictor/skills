#!/usr/bin/env python3
"""Build TAIFEX integration handbook, feed cards, and system mind map."""

from __future__ import annotations

from collections import Counter

from knowledge_common import ROOT, clean, evidence_anchors, load_rows


def sections(items: list[dict[str, str]], extraction: dict[str, dict[str, str]], limit: int) -> list[str]:
    out: list[str] = []
    for item in items:
        report = extraction[item["index"]]
        out.extend([f"### {int(item['index']):03d}. {clean(item['title'])}", "", f"- Source: `{item['file']}`", f"- Updated: {clean(item.get('updated', '')) or 'not stated'}", f"- Official entry: {item['source_page']}"])
        out.extend(f"- Evidence L{line}: {text}" for line, text in evidence_anchors(report["text_file"], limit))
        out.append("")
    return out


def main() -> int:
    manifest, extraction = load_rows()
    integration_items = [item for item in manifest if item["category"] in {"technical", "change-briefing"}]
    handbook = ["# TAIFEX Broker–Exchange Integration", "", "## State and interface layers", "", "1. **Contract/product** defines multiplier, series, expiry, settlement and product scope.", "2. **Order/execution** owns session, order, acknowledgement, reject, cancel/change and trade reports.", "3. **Position/risk** owns open interest, offset, limits, margin and controls.", "4. **Clearing/settlement** owns clearing members, collateral, P&L, exercise/assignment, settlement and default.", "5. **Interfaces** include TMP/FIX sockets, market-data feeds, file/SFTP, MTS WEB API and OTC portal/SFTP.", "6. **Operations** owns version migration, tests, backup, replay and reconciliation.", "", "Never infer business eligibility from a message field or collapse order, position and clearing state.", "", "## Official integration sources", ""] + sections(integration_items, extraction, 3)
    feed_terms = ["資訊傳輸手冊", "逐筆行情", "行情測試"]
    feed_items = [item for item in manifest if item["category"] == "technical" and any(term in item["title"] for term in feed_terms)]
    feed = ["# TAIFEX Market-Data Format Cards", "", "Pin aggregate, tick-by-tick, S-variant, and customized-product specifications independently. The attachment update date is not necessarily the production cutover date.", "", "## Decoder checklist", "", "- Product/feed family, version and session are explicit.", "- Transport, packet/message header, sequence, data type, numeric scaling and code tables come from one selected version.", "- Gap recovery, duplicates, reset, failover and test vectors are covered.", "", "## Official feed sources", ""] + sections(feed_items, extraction, 6)
    counts = Counter(item["category"] for item in manifest)
    mind = ["# TAIFEX Trading and Clearing Mind Map", "", "```mermaid", "flowchart TD", '  T["TAIFEX official corpus: 180 attachments"]', '  T --> C["Contracts and trading rules"]', '  T --> O["Orders / TMP / FIX / execution"]', '  T --> P["Positions / limits / margin"]', '  T --> CL["Clearing / settlement / default"]', '  T --> M["Aggregate / tick / customized feeds"]', '  T --> X["Testing / change / backup"]', '  T --> OTC["OTC CCP / portal / SFTP"]', '  O --> POS["Execution creates or offsets position"]', '  POS --> P', '  P --> CL', '  M --> REC["Independent sequencing and recovery"]', "```", "", "## Corpus counts", "", "| Category | Documents |", "| --- | ---: |"]
    mind.extend(f"| {category} | {count} |" for category, count in sorted(counts.items()))
    mind.extend(["", "## Ambiguity map", "", "| Term | Required split |", "| --- | --- |", "| 保證金 | customer, FCM, or clearing-member level; initial/maintenance/clearing/collateral |", "| 回報 | order ack/reject, execution report, file delivery, regulatory report, or clearing response |", "| API | TMP/FIX socket, MTS WEB API, portal, SFTP, or public web data |", "| 結算 | daily clearing/P&L, expiry settlement, exercise/assignment, collateral, or default |", "| 股票期貨 | TAIFEX derivative contract; not a TWSE/TPEx cash-equity order |", ""])
    (ROOT / "references/broker-exchange-integration.md").write_text("\n".join(handbook), encoding="utf-8")
    (ROOT / "references/market-data-format-cards.md").write_text("\n".join(feed), encoding="utf-8")
    (ROOT / "references/taifex-system-mind-map.md").write_text("\n".join(mind), encoding="utf-8")
    print(f"Built integration handbook from {len(integration_items)} documents and {len(feed_items)} feed cards")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
