#!/usr/bin/env python3
"""Build TAIFEX lifecycle integration and whole-source exam prompts."""

from __future__ import annotations

from knowledge_common import CATEGORY_DOMAIN, ROOT, clean, guide_for, load_rows


INTEGRATION = [
    ("A", "為什麼委託成交不等於已完成結算？", "成交建立/沖銷部位；保證金、部位與結算有獨立狀態。"),
    ("A", "股票期貨可以套用現股借券語意嗎？", "不行；股票期貨是 TAIFEX 衍生契約與保證金部位。"),
    ("A", "商品專屬規格與一般交易規章衝突時如何處理？", "先確認適用層級與最新生效版本，必要時向期交所/會員確認。"),
    ("A", "附件雜湊能否證明目前仍是最新版？", "不能；雜湊只固定快照，須回官方 detail/list page 查新版本。"),
    ("A", "公開規格是否代表可匿名連正式交易環境？", "不是；仍需會員資格、線路、Session、IP、憑證與申請。"),
    ("O", "TMP 與 FIX 是否可混用同一序號/Session 模型？", "不可預設；依各自版本規格建模與測試。"),
    ("O", "COD、整批撤銷與 Kill Switch 是否同一功能？", "不是；觸發者、範圍、條件與生命週期不同。"),
    ("O", "斷線後如何確認訂單最終狀態？", "依協定重連/補送並以回報、查詢、檔案及對帳重建。"),
    ("O", "錯帳與更正帳號是訂單修改嗎？", "不是；是成交後的專門申報/處理流程。"),
    ("O", "夜盤與日盤可以只用一個 session flag 推導全部規則嗎？", "不行；商品、交易日歸屬、時段與結算生命週期都要確認。"),
    ("C", "客戶保證金與結算保證金是否同一層？", "不是；交易人/期貨商/結算會員責任層級不同。"),
    ("C", "成交部位、組合部位與保證金部位可以只存一個數量嗎？", "不宜；沖銷、組合、移轉、風險與結算狀態需分層。"),
    ("C", "有價證券抵繳保證金是否等於賣出該證券？", "不是；它是抵繳/擔保品處理。"),
    ("C", "結算會員違約與委託人違約是否同一程序？", "不是；責任主體與 default waterfall/處理程序不同。"),
    ("C", "到期結算與每日損益結算是否同一事件？", "不是；應依契約與結算規章分開建模。"),
    ("M", "一般行情、逐筆行情與客製化商品 feed 可共用同一 decoder 嗎？", "只能共用基礎元件；schema、版本與測試須獨立。"),
    ("M", "看到 TCP/IP 是否足以判定行情是 TCP stream？", "不足；需從選定行情規格確認 transport。"),
    ("M", "資訊傳輸手冊日期是否等於生產切換日？", "不一定；需同查公告、說明會與測試/生效資訊。"),
    ("M", "行情 gap recovery 能否靠忽略序號解決？", "不能；須依規格處理 gap、snapshot/recovery、reset 與 failover。"),
    ("M", "交易資訊公開是否代表可任意再散布？", "不是；資訊使用辦法、契約、資格與費用另有規範。"),
    ("X", "MTS WEB API 與 TMP/FIX 是同一 API 嗎？", "不是；前者屬結算介面/申請，後者是交易連線協定。"),
    ("X", "OTC CCP portal 與集中市場結算流程可合併嗎？", "不可；產品、會員、介面與結算規則不同。"),
    ("X", "SFTP 報表能否當成即時成交回報？", "不能；檔案交付與即時交易回報是不同 channel。"),
    ("X", "舊說明會資料是否可凌駕現行正式規格？", "不可；用來理解變更，精確實作仍以現行正式文件為準。"),
    ("X", "表單存在是否代表申請已核准？", "不是；表單只描述申請內容，仍須完成審核與配置。"),
]


def main() -> int:
    manifest, _ = load_rows()
    out = ["# TAIFEX Expert Self-Exam", "", "Integration prompts test lifecycle and interface boundaries; whole-source prompts ensure every attachment has an explicit owner.", "", "## Integration prompts", "", "| ID | Prompt | Expected answer | Route |", "| --- | --- | --- | --- |"]
    counters: dict[str, int] = {}
    for prefix, prompt, answer in INTEGRATION:
        counters[prefix] = counters.get(prefix, 0) + 1
        out.append(f"| {prefix}{counters[prefix]:02d} | {prompt} | {answer} | `rule-model.md` |")
    out.extend(["", "## Whole-source coverage prompts", "", "| ID | Prompt | Expected route |", "| --- | --- | --- |"])
    for item in manifest:
        out.append(f"| W{int(item['index']):03d} | 「{clean(item['title'])}」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | {CATEGORY_DOMAIN.get(item['category'], '其他')}; `{guide_for(item)}` → `{item['file']}` |")
    (ROOT / "references/expert-self-exam.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Built {len(INTEGRATION)} integration and {len(manifest)} whole-source prompts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
