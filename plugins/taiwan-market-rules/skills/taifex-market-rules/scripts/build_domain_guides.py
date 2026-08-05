#!/usr/bin/env python3
"""Generate source-grounded TAIFEX lifecycle guides and rule cards."""

from __future__ import annotations

from collections import defaultdict

from knowledge_common import ROOT, clean, evidence_anchors, guide_for, load_rows


GUIDES = {
    "trading-and-contracts.md": "契約規格、商品、交易時段、到期、結算方式、鉅額交易與造市。具體商品規則必須回到該契約文件。",
    "order-session-and-risk-controls.md": "委託、錯帳、更正帳號、違約、整批撤銷、斷線撤單、價格穩定、故障中斷與備援。",
    "clearing-margin-and-positions.md": "結算會員、保證金、部位、抵繳、移轉、交割結算基金、違約與風控生命週期。",
    "protocols-and-connectivity.md": "TMP、FIX、檔案傳輸、連線申請、Session、序號、重送、Kill Switch、COD、備援與 SFTP。",
    "market-data-and-information-use.md": "一般/逐筆/客製化行情、資訊傳輸版本、測試資料、資訊使用契約與費用。",
    "testing-change-and-operations.md": "半年度資訊系統調整、測試、假開盤、假日測試、版本遷移與營運準備。",
    "forms-and-member-operations.md": "結算會員與期貨商的申請、身分認證、帳戶、保證金、部位與結算作業表單。",
    "otc-clearing.md": "店頭衍生品 CCP、IRS、會員營運、入口網站、SFTP 報表、內控與連線。",
}


def main() -> int:
    manifest, extraction = load_rows()
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    cards = ["# TAIFEX Rule, Protocol, and Format Cards", "", "Each card is a source-routing aid. Exact rules remain in the original attachment and current official page.", ""]
    for item in manifest:
        report = extraction[item["index"]]
        target = guide_for(item)
        grouped[target].append(item)
        cards.extend([f"## {int(item['index']):03d}. {clean(item['title'])}", "", f"- Category: `{item['category']}`", f"- Updated: {clean(item.get('updated', '')) or 'not stated'}", f"- Official entry: {item['source_page']}", f"- Original: `{item['file']}`", f"- Text: `{report['text_file']}`", f"- Route: `{target}`", ""])
        cards.extend(f"- Evidence L{line}: {text}" for line, text in evidence_anchors(report["text_file"], 3))
        cards.append("")
    for filename, intro in GUIDES.items():
        lines = [f"# {filename.removesuffix('.md').replace('-', ' ').title()}", "", intro, "", "## Source routes", ""]
        for item in grouped.get(filename, []):
            report = extraction[item["index"]]
            lines.extend([f"### {int(item['index']):03d}. {clean(item['title'])}", "", f"Source: `{item['file']}`; text: `{report['text_file']}`; update: {clean(item.get('updated', '')) or 'not stated'}.", ""])
            lines.extend(f"- L{line}: {text}" for line, text in evidence_anchors(report["text_file"], 2))
            lines.append("")
        (ROOT / "references" / filename).write_text("\n".join(lines), encoding="utf-8")

    rule_model = """# TAIFEX Rule Model

Model each answer as:

`product/contract × actor/account × trading session × order/execution state × position × margin × clearing/settlement × interface × version/effective date`

## Non-negotiable boundaries

1. An order/execution is not a position; a position is not a margin or clearing state.
2. Futures margin is not securities margin purchase, and futures positions do not use securities-borrowing semantics.
3. TMP, FIX, file transfer, market-data feeds, MTS WEB API, and OTC portal/SFTP are different interfaces.
4. Contract rules own product-specific multipliers, months, expiry, settlement and sessions; general trading rules own cross-product procedures.
5. Current and announced future versions must be kept separate by effective date.
6. Public specifications document interfaces but do not grant production/test access.

## Evidence ladder

Use official list/detail pages for currency, attachments plus SHA-256 for snapshots, extracted text for search, and synthesized guides for routing only. Recheck current TAIFEX publication before production or compliance decisions.
"""
    query = """# TAIFEX Query Guide

1. Identify product/contract and normal or after-hours session.
2. Identify actor: trader, FCM, clearing member, information vendor, or OTC clearing member.
3. Identify lifecycle: order, execution, position, margin, clearing, settlement, default, information distribution, or operations.
4. Select the owning guide through `manual-domain-matrix.md`.
5. Search `rg -n "<term>" assets/extracted-text` and read surrounding context.
6. Pin attachment version/update date and interface (TMP/FIX/feed/file/API/portal).
7. Cite the official page and attachment; label inference and historical material.
"""
    checklist = """# TAIFEX System Design Checklists

## Trading gateway

- Product, contract month/series, session, account and position effect are explicit.
- Session logon, sequence, resend/replay, duplicate handling, COD, mass cancel and kill switch follow the selected TMP/FIX version.
- Order acknowledgement, reject, execution, correction and reconciliation states are separate.

## Position, margin and clearing

- Position creation/offset, combination, transfer, exercise/assignment and settlement are modeled explicitly.
- Initial/maintenance/clearing margin, collateral, realized P&L and default resources are not conflated.
- Clearing-member and FCM responsibilities are distinct.

## Market data and files

- Aggregate, tick-by-tick and customized-product feeds are separately versioned.
- Sequence gap, duplicate, out-of-order, snapshot/recovery, failover and cutover are tested.
- SFTP/file schemas, encoding, delivery schedule and reconciliation are pinned.

## Provenance/access

- Record detail-page ID, attachment URL, update/effective date, retrieval date and SHA-256.
- Public documentation is not production entitlement; retain credentials and network approvals outside the corpus.
"""
    (ROOT / "references/rule-cards.md").write_text("\n".join(cards), encoding="utf-8")
    (ROOT / "references/rule-model.md").write_text(rule_model, encoding="utf-8")
    (ROOT / "references/query-guide.md").write_text(query, encoding="utf-8")
    (ROOT / "references/system-design-checklists.md").write_text(checklist, encoding="utf-8")
    print(f"Built {len(GUIDES)} lifecycle guides and {len(manifest)} source cards")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
