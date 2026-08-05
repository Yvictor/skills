#!/usr/bin/env python3
"""Build TPEx integration and whole-corpus self-exam prompts."""

from __future__ import annotations

from knowledge_common import ROOT, clean, load_rows, route


INTEGRATION = [
    ("A", "如何判斷一個問題屬於上櫃、興櫃、債券、衍生品、TR 或 ETF RFQ？", "先辨識 owning system，不能只看共同名詞。"),
    ("A", "為什麼 TPEx 與 TWSE 都有信用/借券文件時不能直接共用答案？", "市場所有者、系統、訊息與版本可能不同，必須雙邊查證。"),
    ("A", "文件標示未來生效日時應如何回答？", "同時說明現行與未來版本，依問題日期選版。"),
    ("A", "附件雜湊能否證明今天仍是最新版？", "不能；雜湊只固定下載快照，仍須回官方入口查新版本。"),
    ("A", "何時應由 synthesized guide 回到原始附件？", "只要涉及精確代碼、欄位、時間、資格或例外就應回原文。"),
    ("S", "借券一詞至少要區分哪些生命週期？", "交易前借貸/借券賣出、券源處理、交割缺口修補與返還等。"),
    ("S", "補正借券與一般借券能否視為同一操作？", "不能；前者是特定缺口/交割修補流程。"),
    ("S", "信用交易旗標是否等同法律資格？", "不是；協定欄位不能取代帳戶與法規資格檢核。"),
    ("S", "錯帳、更正帳號、遲延交割與違約是否同一狀態？", "不是；它們分屬不同成交後/交割例外生命週期。"),
    ("S", "興櫃改帳能否套用上櫃等價交易流程？", "不能，應使用興櫃改帳平台文件。"),
    ("P", "FIX、主機連線與行情 feed 是否同一 protocol？", "不是；分別是應用訊息、連線/傳輸與行情散布層。"),
    ("P", "看到 TCP/IP 是否可推定是 TCP stream？", "不可，必須從該規格確認 transport 與拓樸。"),
    ("P", "行情規格有中英文與不同生效版時怎麼選？", "依語言交叉驗證、有效日與部署日期明確選版。"),
    ("P", "成交回報遺漏應只靠即時連線重送嗎？", "不可預設；依該系統回報、補送與對帳文件設計。"),
    ("P", "為何 raw message/file 要保留？", "供重播、序號缺口、版本差異、稽核與事故還原。"),
]


def main() -> int:
    manifest, _extraction = load_rows()
    out = ["# TPEx Expert Self-Exam", "", "Answers are routing guardrails. Exact operational values must still be verified against the cited source corpus.", "", "## Integration prompts", "", "| ID | Prompt | Expected answer | Route |", "| --- | --- | --- | --- |"]
    counters: dict[str, int] = {}
    for prefix, prompt, answer in INTEGRATION:
        counters[prefix] = counters.get(prefix, 0) + 1
        out.append(f"| {prefix}{counters[prefix]:02d} | {prompt} | {answer} | `rule-model.md` |")
    out.extend(["", "## Whole-source coverage prompts", "", "| ID | Prompt | Expected route |", "| --- | --- | --- |"])
    for item in manifest:
        domain, next_ref = route(item["category"])
        out.append(f"| W{int(item['index']):03d} | 「{clean(item['title'])}」負責哪個系統/領域，精確答案應去哪裡查？ | {domain}; `{next_ref}` → `{item['file']}` |")
    (ROOT / "references/expert-self-exam.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Built {len(INTEGRATION)} integration and {len(manifest)} whole-source exam prompts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
