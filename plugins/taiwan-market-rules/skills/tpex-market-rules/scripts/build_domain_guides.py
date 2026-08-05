#!/usr/bin/env python3
"""Generate source-grounded TPEx domain guides and rule cards."""

from __future__ import annotations

from collections import defaultdict

from knowledge_common import ROOT, clean, evidence_anchors, guide_for, load_rows


GUIDE_INTROS = {
    "trading-markets.md": "上櫃等價、盤中/盤後零股、盤後定價、鉅額、定期定額與 ETF RFQ。先確認交易板別與交易機制，再查委託、回報及檔案。",
    "financing-lending-and-shortfall.md": "信用、標借、標購、證金標購/議借、補正借券與借貸款項。『借券』不是單一流程；必須辨識交易前借貸、借券賣出、或交割缺口修補。",
    "accounts-settlement-and-exceptions.md": "開戶、綜合交易帳戶、錯帳更正、違約、遲延交割、興櫃改帳。不要把成交前拒絕、成交後改帳與交割違約混為一談。",
    "protocols-and-market-data.md": "FIX、主機連線、成交回報、行情 feed、線路與測試。業務規則、應用訊息與傳輸拓樸是不同層次。",
    "emerging-bonds-and-derivatives.md": "興櫃、債券、衍生性商品、交易資訊儲存庫及媒體申報。每套系統有自己的角色、狀態與申報格式。",
    "products-liquidity-and-issuance.md": "ETF 轉換/RFQ、流動量提供者與定期定額等產品或參與者專用流程。先辨識產品角色，再查交易或檔案細節。",
}


def main() -> int:
    manifest, extraction = load_rows()
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    cards = [
        "# TPEx Rule and Format Cards", "",
        "These are retrieval cards, not independent legal rules. Each card preserves its owning system, version label, official source, and verbatim text anchors.", "",
    ]
    for item in manifest:
        report = extraction[item["index"]]
        anchors = evidence_anchors(report["text_file"], 3)
        target = guide_for(item)
        grouped[target].append(item)
        cards.extend([
            f"## {int(item['index']):03d}. {clean(item['title'])}", "",
            f"- System/category: `{item['category']}`",
            f"- Updated/effective: {clean(item.get('updated', '')) or 'not stated'}",
            f"- Official entry: {item['source_page']}",
            f"- Original file: `{item['file']}`",
            f"- Searchable text: `{report['text_file']}`",
            f"- Route: `{target}`", "",
        ])
        cards.extend(f"- Evidence L{line}: {text}" for line, text in anchors)
        cards.append("")

    for filename, intro in GUIDE_INTROS.items():
        lines = [f"# {filename.removesuffix('.md').replace('-', ' ').title()}", "", intro, "", "## Scope and source routes", ""]
        for item in grouped.get(filename, []):
            report = extraction[item["index"]]
            anchors = evidence_anchors(report["text_file"], 2)
            lines.extend([f"### {int(item['index']):03d}. {clean(item['title'])}", "", f"Source: `{item['file']}`; text: `{report['text_file']}`; date: {clean(item.get('updated', '')) or 'not stated'}.", ""])
            lines.extend(f"- L{line}: {text}" for line, text in anchors)
            lines.append("")
        (ROOT / "references" / filename).write_text("\n".join(lines), encoding="utf-8")

    rule_model = """# TPEx Rule Model

Model every answer as a scoped tuple:

`market/system × product × actor/account × lifecycle × business action × protocol/file × version/effective date`

## Required distinctions

1. **Market/system**: 上櫃等價、興櫃、債券、衍生性商品、TR、ETF RFQ and market data are separate systems.
2. **Lifecycle**: account eligibility, order entry, acknowledgement, execution, post-trade correction, settlement, and default repair are not interchangeable.
3. **Business versus encoding**: an AP-CODE, FIX tag, file field, or message value encodes a workflow but does not alone establish legal eligibility.
4. **Version time**: the corpus can contain current and future-effective specifications. State the effective date and do not silently merge versions.
5. **Cross-market ownership**: TPEx terminology can resemble TWSE or TAIFEX terminology. Preserve the owning institution and verify both sources before comparing.

## Evidence ladder

Use the official source page for currency, the attachment and SHA-256 snapshot for exact content, extracted text for search, and synthesized guides only for routing. For production or compliance decisions, re-open the current official publication.
"""
    query_guide = """# TPEx Query Guide

1. Name the market/system and product.
2. Identify actor/account and lifecycle stage.
3. Use `topic-map.md` or `manual-domain-matrix.md` to select sources.
4. Search: `rg -n "<term>" assets/extracted-text`.
5. Compare exact document version/effective date in `manual-index.md`.
6. Read surrounding source text; do not answer from a search hit alone.
7. Cite the official entry URL and attachment title. Label any inference.

Ambiguous terms requiring disambiguation: 借券、信用、違約、改帳、回報、備援、行情、申報、興櫃、債券。
"""
    checklist = """# TPEx System Design Checklists

## Trading/order integration

- Board/system and product are explicit.
- Account/actor eligibility is checked outside protocol serialization.
- Order, acknowledgement, execution report, cancel/change, replay, and reconciliation states are modeled separately.
- Idempotency and sequence-gap recovery are tested.

## Lending, credit, and settlement

- Distinguish margin short sale, securities borrowing/lending, tender borrow/purchase, and shortfall repair.
- Model inventory/availability, sale marking, collateral, settlement, return, recall, fees, and exceptions independently where applicable.
- Do not infer business permission from one message flag.

## Protocol and market data

- Separate FIX/session semantics, host connectivity, file transfer, and market-data feed transport.
- Pin message/file/feed version and effective date.
- Preserve raw messages/files for audit and replay.
- Test duplicate, out-of-order, gap, disconnect, failover, and future-version activation.

## Source control

- Record source page, attachment URL, published/effective date, download time, and SHA-256.
- Recheck current official sources before production rollout or compliance sign-off.
"""
    (ROOT / "references/rule-cards.md").write_text("\n".join(cards), encoding="utf-8")
    (ROOT / "references/rule-model.md").write_text(rule_model, encoding="utf-8")
    (ROOT / "references/query-guide.md").write_text(query_guide, encoding="utf-8")
    (ROOT / "references/system-design-checklists.md").write_text(checklist, encoding="utf-8")
    print(f"Built {len(GUIDE_INTROS)} domain guides and {len(manifest)} source-grounded cards")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
