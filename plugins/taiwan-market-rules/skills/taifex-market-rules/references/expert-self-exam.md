# TAIFEX Expert Self-Exam

Integration prompts test lifecycle and interface boundaries; whole-source prompts ensure every attachment has an explicit owner.

## Integration prompts

| ID | Prompt | Expected answer | Route |
| --- | --- | --- | --- |
| A01 | 為什麼委託成交不等於已完成結算？ | 成交建立/沖銷部位；保證金、部位與結算有獨立狀態。 | `rule-model.md` |
| A02 | 股票期貨可以套用現股借券語意嗎？ | 不行；股票期貨是 TAIFEX 衍生契約與保證金部位。 | `rule-model.md` |
| A03 | 商品專屬規格與一般交易規章衝突時如何處理？ | 先確認適用層級與最新生效版本，必要時向期交所/會員確認。 | `rule-model.md` |
| A04 | 附件雜湊能否證明目前仍是最新版？ | 不能；雜湊只固定快照，須回官方 detail/list page 查新版本。 | `rule-model.md` |
| A05 | 公開規格是否代表可匿名連正式交易環境？ | 不是；仍需會員資格、線路、Session、IP、憑證與申請。 | `rule-model.md` |
| O01 | TMP 與 FIX 是否可混用同一序號/Session 模型？ | 不可預設；依各自版本規格建模與測試。 | `rule-model.md` |
| O02 | COD、整批撤銷與 Kill Switch 是否同一功能？ | 不是；觸發者、範圍、條件與生命週期不同。 | `rule-model.md` |
| O03 | 斷線後如何確認訂單最終狀態？ | 依協定重連/補送並以回報、查詢、檔案及對帳重建。 | `rule-model.md` |
| O04 | 錯帳與更正帳號是訂單修改嗎？ | 不是；是成交後的專門申報/處理流程。 | `rule-model.md` |
| O05 | 夜盤與日盤可以只用一個 session flag 推導全部規則嗎？ | 不行；商品、交易日歸屬、時段與結算生命週期都要確認。 | `rule-model.md` |
| C01 | 客戶保證金與結算保證金是否同一層？ | 不是；交易人/期貨商/結算會員責任層級不同。 | `rule-model.md` |
| C02 | 成交部位、組合部位與保證金部位可以只存一個數量嗎？ | 不宜；沖銷、組合、移轉、風險與結算狀態需分層。 | `rule-model.md` |
| C03 | 有價證券抵繳保證金是否等於賣出該證券？ | 不是；它是抵繳/擔保品處理。 | `rule-model.md` |
| C04 | 結算會員違約與委託人違約是否同一程序？ | 不是；責任主體與 default waterfall/處理程序不同。 | `rule-model.md` |
| C05 | 到期結算與每日損益結算是否同一事件？ | 不是；應依契約與結算規章分開建模。 | `rule-model.md` |
| M01 | 一般行情、逐筆行情與客製化商品 feed 可共用同一 decoder 嗎？ | 只能共用基礎元件；schema、版本與測試須獨立。 | `rule-model.md` |
| M02 | 看到 TCP/IP 是否足以判定行情是 TCP stream？ | 不足；需從選定行情規格確認 transport。 | `rule-model.md` |
| M03 | 資訊傳輸手冊日期是否等於生產切換日？ | 不一定；需同查公告、說明會與測試/生效資訊。 | `rule-model.md` |
| M04 | 行情 gap recovery 能否靠忽略序號解決？ | 不能；須依規格處理 gap、snapshot/recovery、reset 與 failover。 | `rule-model.md` |
| M05 | 交易資訊公開是否代表可任意再散布？ | 不是；資訊使用辦法、契約、資格與費用另有規範。 | `rule-model.md` |
| X01 | MTS WEB API 與 TMP/FIX 是同一 API 嗎？ | 不是；前者屬結算介面/申請，後者是交易連線協定。 | `rule-model.md` |
| X02 | OTC CCP portal 與集中市場結算流程可合併嗎？ | 不可；產品、會員、介面與結算規則不同。 | `rule-model.md` |
| X03 | SFTP 報表能否當成即時成交回報？ | 不能；檔案交付與即時交易回報是不同 channel。 | `rule-model.md` |
| X04 | 舊說明會資料是否可凌駕現行正式規格？ | 不可；用來理解變更，精確實作仍以現行正式文件為準。 | `rule-model.md` |
| X05 | 表單存在是否代表申請已核准？ | 不是；表單只描述申請內容，仍須完成審核與配置。 | `rule-model.md` |

## Whole-source coverage prompts

| ID | Prompt | Expected route |
| --- | --- | --- |
| W001 | 「臺灣期貨交易所115年度交易系統假日測試日期」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `testing-change-and-operations.md` → `assets/source-files/001_technical_臺灣期貨交易所115年度交易系統假日測試日期.pdf` |
| W002 | 「期交所TCP/IP TMP電文規範 — 期交所TCPIP_TMP_v2.18.8」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/002_technical_期交所TCP_IP_TMP電文規範_期交所TCPIP_TMP_v2.18.8.pdf` |
| W003 | 「期交所檔案傳輸格式 — 期交所檔案傳輸格式_v1.15.0」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/003_technical_期交所檔案傳輸格式_期交所檔案傳輸格式_v1.15.0.pdf` |
| W004 | 「期交所檔案傳輸格式 — 期交所檔案傳輸格式(客製化商品)_v1.0.3」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/004_technical_期交所檔案傳輸格式_期交所檔案傳輸格式_客製化商品__v1.0.3.pdf` |
| W005 | 「期貨交易所資訊傳輸整合網路FAQ — 期貨交易所資訊傳輸整合網路FAQ_1150604.pdf」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/005_technical_期貨交易所資訊傳輸整合網路FAQ_期貨交易所資訊傳輸整合網路FAQ_1150604.pdf` |
| W006 | 「115上半年行情測試資料檔 — 2026上半年新制行情測試資料檔 Test market data for 2026H1.pdf」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `testing-change-and-operations.md` → `assets/source-files/006_technical_115上半年行情測試資料檔_2026上半年新制行情測試資料檔_Test_market_data_for_2026H1.pdf` |
| W007 | 「期貨暨選擇權市場電腦連線申請及使用說明手冊」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/007_technical_期貨暨選擇權市場電腦連線申請及使用說明手冊.odt` |
| W008 | 「期交所資訊傳輸手冊 — 資訊傳輸作業手冊(V2.31.0)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `market-data-and-information-use.md` → `assets/source-files/008_technical_期交所資訊傳輸手冊_資訊傳輸作業手冊_V2.31.0.pdf` |
| W009 | 「期交所資訊傳輸手冊 — 資訊傳輸作業手冊(V2.31.0S)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `market-data-and-information-use.md` → `assets/source-files/009_technical_期交所資訊傳輸手冊_資訊傳輸作業手冊_V2.31.0S.pdf` |
| W010 | 「期交所逐筆行情資訊傳輸手冊 — 逐筆行情資訊傳輸作業手冊(V1.11.0)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `market-data-and-information-use.md` → `assets/source-files/010_technical_期交所逐筆行情資訊傳輸手冊_逐筆行情資訊傳輸作業手冊_V1.11.0.pdf` |
| W011 | 「期交所資訊傳輸手冊(客製化商品) — 資訊傳輸作業手冊(客製化商品)(V1.0.2)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `market-data-and-information-use.md` → `assets/source-files/011_technical_期交所資訊傳輸手冊_客製化商品_資訊傳輸作業手冊_客製化商品_V1.0.2.pdf` |
| W012 | 「臺灣期貨交易所核心系統資訊架構標準」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/012_technical_臺灣期貨交易所核心系統資訊架構標準.pdf` |
| W013 | 「交易系統假開盤測試申請表」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `testing-change-and-operations.md` → `assets/source-files/013_technical_交易系統假開盤測試申請表.pdf` |
| W014 | 「交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書。 — 媒體申報系統交易資訊申報作業使用手冊」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `market-data-and-information-use.md` → `assets/source-files/014_technical_交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書_媒體申報系統交易資訊申報作業使用手冊.pdf` |
| W015 | 「交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書。 — 期貨商辦理非揭示使用業務聲明暨申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `market-data-and-information-use.md` → `assets/source-files/015_technical_交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書_期貨商辦理非揭示使用業務聲明暨申請書.pdf` |
| W016 | 「店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書 — 店頭衍生性金融商品集中結算電腦連線申請說明書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `otc-clearing.md` → `assets/source-files/016_technical_店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書_店頭衍生性金融商品集中結算電腦連線申請說明書.odt` |
| W017 | 「店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書 — 電信公司專線租用及異動申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `otc-clearing.md` → `assets/source-files/017_technical_店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書_電信公司專線租用及異動申請書.zip` |
| W018 | 「期貨交易所店頭衍生性商品集中結算(CCP)FAQ」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `otc-clearing.md` → `assets/source-files/018_technical_期貨交易所店頭衍生性商品集中結算_CCP_FAQ.pdf` |
| W019 | 「臺灣期貨交易所TCP/IP FIX 電文規範 — 臺灣期貨交易所TCPIP_FIX_v3.1.2」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/019_technical_臺灣期貨交易所TCP_IP_FIX_電文規範_臺灣期貨交易所TCPIP_FIX_v3.1.2.pdf` |
| W020 | 「備援交易競價終端機系統操作手冊 — 1.備援交易競價終端機SSL VPN使用手冊」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/020_technical_備援交易競價終端機系統操作手冊_1.備援交易競價終端機SSL_VPN使用手冊.pdf` |
| W021 | 「備援交易競價終端機系統操作手冊 — 2.備援交易競價終端機系統使用手冊」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/021_technical_備援交易競價終端機系統操作手冊_2.備援交易競價終端機系統使用手冊.pdf` |
| W022 | 「期交所開放資料集清冊」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易/行情技術與連線; `protocols-and-connectivity.md` → `assets/source-files/022_technical_期交所開放資料集清冊.pdf` |
| W023 | 「「115年上半年資訊系統調整」說明會議事錄 — 20260313資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/023_change-briefing_115年上半年資訊系統調整_說明會議事錄_20260313資訊系統調整說明會議事錄.zip` |
| W024 | 「「114年下半年資訊系統調整」說明會議事錄 — 20250807資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/024_change-briefing_114年下半年資訊系統調整_說明會議事錄_20250807資訊系統調整說明會議事錄.zip` |
| W025 | 「「114年上半年資訊系統調整」說明會議事錄 — 20250303資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/025_change-briefing_114年上半年資訊系統調整_說明會議事錄_20250303資訊系統調整說明會議事錄.zip` |
| W026 | 「「113年下半年資訊系統調整」說明會議事錄 — 20240823資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/026_change-briefing_113年下半年資訊系統調整_說明會議事錄_20240823資訊系統調整說明會議事錄.zip` |
| W027 | 「「113年上半年資訊系統調整」說明會議事錄 — 20240426資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/027_change-briefing_113年上半年資訊系統調整_說明會議事錄_20240426資訊系統調整說明會議事錄.zip` |
| W028 | 「「112年下半年資訊系統調整」說明會議事錄 — 20230821資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/028_change-briefing_112年下半年資訊系統調整_說明會議事錄_20230821資訊系統調整說明會議事錄.zip` |
| W029 | 「「客製化商品交易平台資訊系統調整」說明會議事錄 — 20230529資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/029_change-briefing_客製化商品交易平台資訊系統調整_說明會議事錄_20230529資訊系統調整說明會議事錄.zip` |
| W030 | 「「112年上半年資訊系統調整」說明會議事錄 — 20230220資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/030_change-briefing_112年上半年資訊系統調整_說明會議事錄_20230220資訊系統調整說明會議事錄.zip` |
| W031 | 「「111年下半年資訊系統調整」說明會議事錄 — 20220805資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/031_change-briefing_111年下半年資訊系統調整_說明會議事錄_20220805資訊系統調整說明會議事錄.zip` |
| W032 | 「「111年上半年資訊系統調整」說明會議事錄 — 「111年上半年資訊系統調整」說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/032_change-briefing_111年上半年資訊系統調整_說明會議事錄_111年上半年資訊系統調整_說明會議事錄.zip` |
| W033 | 「「TXO以外選擇權商品契約規格調整」資訊系統調整說明會議事錄 — 20211019資訊系統調整說明會議事錄.zip」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/033_change-briefing_TXO以外選擇權商品契約規格調整_資訊系統調整說明會議事錄_20211019資訊系統調整說明會議事錄.zip` |
| W034 | 「「期貨市場逐筆交易資訊說明會」議事錄 — 20190925逐筆交易資訊說明會議事錄」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 版本變更與測試; `testing-change-and-operations.md` → `assets/source-files/034_change-briefing_期貨市場逐筆交易資訊說明會_議事錄_20190925逐筆交易資訊說明會議事錄.zip` |
| W035 | 「臺灣證券交易所未含金融電子類股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/035_trading-rule_臺灣證券交易所未含金融電子類股價指數期貨契約交易規則.odt` |
| W036 | 「黃金期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/036_trading-rule_黃金期貨契約交易規則.odt` |
| W037 | 「新臺幣計價黃金期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/037_trading-rule_新臺幣計價黃金期貨契約交易規則.odt` |
| W038 | 「交易經手費收費標準」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/038_trading-rule_交易經手費收費標準.odt` |
| W039 | 「黃金選擇權契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/039_trading-rule_黃金選擇權契約交易規則.odt` |
| W040 | 「股票期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/040_trading-rule_股票期貨契約交易規則.odt` |
| W041 | 「股票選擇權契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/041_trading-rule_股票選擇權契約交易規則.odt` |
| W042 | 「華僑及外國人與大陸地區投資人申請投資國內有價證券或從事國內期貨交易登記作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/042_trading-rule_華僑及外國人與大陸地區投資人申請投資國內有價證券或從事國內期貨交易登記作業要點.odt` |
| W043 | 「臺灣證券交易所電子類股價指數選擇權契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/043_trading-rule_臺灣證券交易所電子類股價指數選擇權契約交易規則.odt` |
| W044 | 「期貨經紀商受託契約準則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/044_trading-rule_期貨經紀商受託契約準則.odt` |
| W045 | 「臺灣證券交易所股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/045_trading-rule_臺灣證券交易所股價指數期貨契約交易規則.odt` |
| W046 | 「臺灣證券交易所股價指數小型期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/046_trading-rule_臺灣證券交易所股價指數小型期貨契約交易規則.odt` |
| W047 | 「臺灣證券交易所股價指數小型期貨契約客製化契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/047_trading-rule_臺灣證券交易所股價指數小型期貨契約客製化契約交易規則.odt` |
| W048 | 「臺灣證券交易所股價指數微型期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/048_trading-rule_臺灣證券交易所股價指數微型期貨契約交易規則.odt` |
| W049 | 「動態價格穩定措施作業辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/049_trading-rule_動態價格穩定措施作業辦法.odt` |
| W050 | 「美元兌人民幣匯率期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/050_trading-rule_美元兌人民幣匯率期貨契約交易規則.odt` |
| W051 | 「小型美元兌人民幣匯率期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/051_trading-rule_小型美元兌人民幣匯率期貨契約交易規則.odt` |
| W052 | 「歐元兌美元匯率期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/052_trading-rule_歐元兌美元匯率期貨契約交易規則.odt` |
| W053 | 「美元兌日圓匯率期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/053_trading-rule_美元兌日圓匯率期貨契約交易規則.odt` |
| W054 | 「英鎊兌美元匯率期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/054_trading-rule_英鎊兌美元匯率期貨契約交易規則.odt` |
| W055 | 「澳幣兌美元匯率期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/055_trading-rule_澳幣兌美元匯率期貨契約交易規則.odt` |
| W056 | 「臺灣證券交易所股價指數選擇權契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/056_trading-rule_臺灣證券交易所股價指數選擇權契約交易規則.odt` |
| W057 | 「美國那斯達克100股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/057_trading-rule_美國那斯達克100股價指數期貨契約交易規則.odt` |
| W058 | 「美國費城半導體股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/058_trading-rule_美國費城半導體股價指數期貨契約交易規則.odt` |
| W059 | 「英國富時100指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/059_trading-rule_英國富時100指數期貨契約交易規則.odt` |
| W060 | 「美國S&P 500股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/060_trading-rule_美國S_P_500股價指數期貨契約交易規則.odt` |
| W061 | 「美國道瓊工業平均股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/061_trading-rule_美國道瓊工業平均股價指數期貨契約交易規則.odt` |
| W062 | 「布蘭特原油期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/062_trading-rule_布蘭特原油期貨契約交易規則.odt` |
| W063 | 「東京證券交易所股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/063_trading-rule_東京證券交易所股價指數期貨契約交易規則.odt` |
| W064 | 「臺灣證券交易所金融保險類股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/064_trading-rule_臺灣證券交易所金融保險類股價指數期貨契約交易規則.odt` |
| W065 | 「小型金融期貨交易規則及契約規格」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/065_trading-rule_小型金融期貨交易規則及契約規格.odt` |
| W066 | 「臺灣中型100指數期貨契約交易規則及契約規格」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/066_trading-rule_臺灣中型100指數期貨契約交易規則及契約規格.odt` |
| W067 | 「期貨商申報委託人違約案件處理作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/067_trading-rule_期貨商申報委託人違約案件處理作業要點.odt` |
| W068 | 「鉅額交易作業辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/068_trading-rule_鉅額交易作業辦法.odt` |
| W069 | 「交易系統與交易資訊傳輸系統發生故障及中斷之處理措施」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/069_trading-rule_交易系統與交易資訊傳輸系統發生故障及中斷之處理措施.odt` |
| W070 | 「因應證券市場暫停交易之處理措施」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/070_trading-rule_因應證券市場暫停交易之處理措施.odt` |
| W071 | 「期貨交易備援帳戶作業程序」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/071_trading-rule_期貨交易備援帳戶作業程序.odt` |
| W072 | 「客製化契約交易作業辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/072_trading-rule_客製化契約交易作業辦法.odt` |
| W073 | 「小型電子期貨交易規則及契約規格」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/073_trading-rule_小型電子期貨交易規則及契約規格.odt` |
| W074 | 「臺灣證券交易所金融保險類股價指數選擇權契約」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/074_trading-rule_臺灣證券交易所金融保險類股價指數選擇權契約.odt` |
| W075 | 「臺灣證券交易所電子類股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/075_trading-rule_臺灣證券交易所電子類股價指數期貨契約交易規則.odt` |
| W076 | 「中華民國證券櫃檯買賣中心股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/076_trading-rule_中華民國證券櫃檯買賣中心股價指數期貨契約交易規則.odt` |
| W077 | 「期貨商、結算會員停業、終止營業處理程序」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/077_trading-rule_期貨商_結算會員停業_終止營業處理程序.odt` |
| W078 | 「期貨商使用斷線後撤銷買賣申報作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/078_trading-rule_期貨商使用斷線後撤銷買賣申報作業要點.odt` |
| W079 | 「期貨商辦理買賣申報整批撤銷作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/079_trading-rule_期貨商辦理買賣申報整批撤銷作業要點.odt` |
| W080 | 「臺灣半導體30指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/080_trading-rule_臺灣半導體30指數期貨契約交易規則.odt` |
| W081 | 「臺灣證券交易所航運類股價指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/081_trading-rule_臺灣證券交易所航運類股價指數期貨契約交易規則.odt` |
| W082 | 「期貨商錯帳及更正帳號申報處理作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/082_trading-rule_期貨商錯帳及更正帳號申報處理作業要點.odt` |
| W083 | 「FTSE4GOOD臺灣指數公司臺灣永續指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/083_trading-rule_FTSE4GOOD臺灣指數公司臺灣永續指數期貨契約交易規則.odt` |
| W084 | 「臺灣指數公司臺灣上市上櫃生技醫療指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/084_trading-rule_臺灣指數公司臺灣上市上櫃生技醫療指數期貨契約交易規則.odt` |
| W085 | 「櫃買富櫃200指數期貨契約交易規則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/085_trading-rule_櫃買富櫃200指數期貨契約交易規則.odt` |
| W086 | 「法人機構申請放寬部位限制作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/086_trading-rule_法人機構申請放寬部位限制作業要點.odt` |
| W087 | 「天然災害侵襲暨選舉投票日應否休市之規定」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/087_trading-rule_天然災害侵襲暨選舉投票日應否休市之規定.odt` |
| W088 | 「證券商、期貨商電子憑證交付作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/088_trading-rule_證券商_期貨商電子憑證交付作業要點.odt` |
| W089 | 「期貨商辦理以電子方式填具買賣委託書作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/089_trading-rule_期貨商辦理以電子方式填具買賣委託書作業要點.odt` |
| W090 | 「期貨商合併、營業讓與應行注意事項」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/090_trading-rule_期貨商合併_營業讓與應行注意事項.odt` |
| W091 | 「期貨商因不可抗力事故申請繼續營業之處理要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/091_trading-rule_期貨商因不可抗力事故申請繼續營業之處理要點.odt` |
| W092 | 「期貨經理事業接受共同委任從事全權委託期貨交易登記作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/092_trading-rule_期貨經理事業接受共同委任從事全權委託期貨交易登記作業要點.odt` |
| W093 | 「期貨業受雇人員查詢客戶資料管理作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/093_trading-rule_期貨業受雇人員查詢客戶資料管理作業要點.odt` |
| W094 | 「交易業務委員會組織細則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/094_trading-rule_交易業務委員會組織細則.odt` |
| W095 | 「造市者作業辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `trading-and-contracts.md` → `assets/source-files/095_trading-rule_造市者作業辦法.odt` |
| W096 | 「期貨經紀商辦理電子式專屬線路下單作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/096_trading-rule_期貨經紀商辦理電子式專屬線路下單作業要點.odt` |
| W097 | 「期貨商、結算會員申請復業、恢復結算交割業務處理程序」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/097_trading-rule_期貨商_結算會員申請復業_恢復結算交割業務處理程序.odt` |
| W098 | 「市場交易監視辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/098_trading-rule_市場交易監視辦法.pdf` |
| W099 | 「期貨集中交易市場使用契約」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易制度與契約; `order-session-and-risk-controls.md` → `assets/source-files/099_trading-rule_期貨集中交易市場使用契約.odt` |
| W100 | 「期貨商、結算會員辦理結算交割作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/100_clearing-rule_期貨商_結算會員辦理結算交割作業要點.odt` |
| W101 | 「結算服務費收費標準」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/101_clearing-rule_結算服務費收費標準.odt` |
| W102 | 「期貨商申請緊急支應調整後淨資本額不足作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/102_clearing-rule_期貨商申請緊急支應調整後淨資本額不足作業要點.odt` |
| W103 | 「結算會員未能持續符合結算會員資格標準之處理作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/103_clearing-rule_結算會員未能持續符合結算會員資格標準之處理作業要點.odt` |
| W104 | 「結算保證金收取方式及標準」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/104_clearing-rule_結算保證金收取方式及標準.odt` |
| W105 | 「結算會員申請程序」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/105_clearing-rule_結算會員申請程序.odt` |
| W106 | 「結算會員辦理結算交割業務後繳存交割結算基金作業辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/106_clearing-rule_結算會員辦理結算交割業務後繳存交割結算基金作業辦法.odt` |
| W107 | 「結算會員違約之分擔比例及處理程序」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/107_clearing-rule_結算會員違約之分擔比例及處理程序.odt` |
| W108 | 「境外華僑及外國人與大陸地區投資人從事期貨交易「累計新臺幣已實現盈餘」計算方式」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/108_clearing-rule_境外華僑及外國人與大陸地區投資人從事期貨交易_累計新臺幣已實現盈餘_計算方式.odt` |
| W109 | 「有價證券抵繳保證金抵繳標的增刪作業程序」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/109_clearing-rule_有價證券抵繳保證金抵繳標的增刪作業程序.odt` |
| W110 | 「期貨商、結算會員辦理有價證券抵繳保證金作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/110_clearing-rule_期貨商_結算會員辦理有價證券抵繳保證金作業要點.odt` |
| W111 | 「期貨商委任證券商經營期貨交易輔助業務應行注意事項」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/111_clearing-rule_期貨商委任證券商經營期貨交易輔助業務應行注意事項.odt` |
| W112 | 「市場部位監視作業辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/112_clearing-rule_市場部位監視作業辦法.odt` |
| W113 | 「期貨結算交割契約」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/113_clearing-rule_期貨結算交割契約.odt` |
| W114 | 「新臺幣計價黃金期貨契約暨黃金選擇權契約到期轉為黃金現貨作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/114_clearing-rule_新臺幣計價黃金期貨契約暨黃金選擇權契約到期轉為黃金現貨作業要點.odt` |
| W115 | 「期貨商辦理更換受託結算會員作業應行注意事項」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/115_clearing-rule_期貨商辦理更換受託結算會員作業應行注意事項.odt` |
| W116 | 「結算會員處理委託期貨商部位作業程序」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/116_clearing-rule_結算會員處理委託期貨商部位作業程序.odt` |
| W117 | 「期貨商辦理期貨交易人部位移轉作業應行注意事項」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/117_clearing-rule_期貨商辦理期貨交易人部位移轉作業應行注意事項.odt` |
| W118 | 「結算會員更換結算銀行作業應行注意事項」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/118_clearing-rule_結算會員更換結算銀行作業應行注意事項.odt` |
| W119 | 「結算會員受託辦理結算交割業務作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/119_clearing-rule_結算會員受託辦理結算交割業務作業要點.odt` |
| W120 | 「期貨商、結算會員以自有資金繳存保證金專戶應行注意事項」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/120_clearing-rule_期貨商_結算會員以自有資金繳存保證金專戶應行注意事項.odt` |
| W121 | 「結算會員資格標準」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/121_clearing-rule_結算會員資格標準.odt` |
| W122 | 「結算業務委員會組織細則」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算、保證金與部位; `clearing-margin-and-positions.md` → `assets/source-files/122_clearing-rule_結算業務委員會組織細則.odt` |
| W123 | 「交易資訊使用費收費標準」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/123_information-rule_交易資訊使用費收費標準.pdf` |
| W124 | 「交易資訊使用管理辦法」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/124_information-rule_交易資訊使用管理辦法.pdf` |
| W125 | 「連線處理費收費標準」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/125_information-rule_連線處理費收費標準.pdf` |
| W126 | 「期貨集中交易市場電腦連線契約」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/126_information-rule_期貨集中交易市場電腦連線契約.pdf` |
| W127 | 「期貨競價終端設備管理要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/127_information-rule_期貨競價終端設備管理要點.pdf` |
| W128 | 「交易資訊使用契約（適用電信業者、資訊公司、新聞媒體機構、廣播電視事業業者、網際網路業者、外國專業投資機構）」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/128_information-rule_交易資訊使用契約_適用電信業者_資訊公司_新聞媒體機構_廣播電視事業業者_網際網路業者_外國專業投資機構.pdf` |
| W129 | 「對申請使用者及資訊用戶規避或拒絕訪查之認定標準及緊急應變措施作業要點」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/129_information-rule_對申請使用者及資訊用戶規避或拒絕訪查之認定標準及緊急應變措施作業要點.pdf` |
| W130 | 「交易資訊使用契約(適用結算會員、期貨商、期貨交易輔助人)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 交易資訊使用與連線契約; `market-data-and-information-use.md` → `assets/source-files/130_information-rule_交易資訊使用契約_適用結算會員_期貨商_期貨交易輔助人.pdf` |
| W131 | 「交割結算基金退回申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/131_clearing-form_交割結算基金退回申請書.odt` |
| W132 | 「交割結算基金繳存明細表」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/132_clearing-form_交割結算基金繳存明細表.odt` |
| W133 | 「個股選擇權結算作業各項表單」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/133_clearing-form_個股選擇權結算作業各項表單.odt` |
| W134 | 「備援帳戶部位移轉申報表」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/134_clearing-form_備援帳戶部位移轉申報表.odt` |
| W135 | 「備援帳戶部位移轉明細申請書(期貨或選擇權單一部位)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/135_clearing-form_備援帳戶部位移轉明細申請書_期貨或選擇權單一部位.odt` |
| W136 | 「備援帳戶部位移轉明細申請書(選擇權組合部位)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/136_clearing-form_備援帳戶部位移轉明細申請書_選擇權組合部位.odt` |
| W137 | 「期貨契約當日沖銷交易盤後留有未沖銷部位餘額申報表」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/137_clearing-form_期貨契約當日沖銷交易盤後留有未沖銷部位餘額申報表.ods` |
| W138 | 「期貨商_結算會員以自有資金繳存客戶保證金專戶各項作業表單」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/138_clearing-form_期貨商_結算會員以自有資金繳存客戶保證金專戶各項作業表單.odt` |
| W139 | 「期貨商有價證券抵繳保證金專戶之開設、變更或終止申報書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/139_clearing-form_期貨商有價證券抵繳保證金專戶之開設_變更或終止申報書.odt` |
| W140 | 「期貨商自動履約名冊刪除申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/140_clearing-form_期貨商自動履約名冊刪除申請書.odt` |
| W141 | 「期貨商更換受託結算會員申報書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/141_clearing-form_期貨商更換受託結算會員申報書.odt` |
| W142 | 「期貨商客戶保證金專戶之開設、變更或終止申報書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/142_clearing-form_期貨商客戶保證金專戶之開設_變更或終止申報書.odt` |
| W143 | 「期貨商指定部位沖銷申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/143_clearing-form_期貨商指定部位沖銷申請書.odt` |
| W144 | 「期貨商指定部位組合申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/144_clearing-form_期貨商指定部位組合申請書.odt` |
| W145 | 「期貨商部位調整申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/145_clearing-form_期貨商部位調整申請書.odt` |
| W146 | 「期貨商辦理交易人有價證券匯出(入)申報書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/146_clearing-form_期貨商辦理交易人有價證券匯出_入_申報書.odt` |
| W147 | 「期貨結算系統連線作業身分認證註冊申請單(含MTS WEB API)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/147_clearing-form_期貨結算系統連線作業身分認證註冊申請單_含MTS_WEB_API.odt` |
| W148 | 「期貨結算經理人及業務員登記表」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/148_clearing-form_期貨結算經理人及業務員登記表.odt` |
| W149 | 「結算保證金存入通知書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/149_clearing-form_結算保證金存入通知書.odt` |
| W150 | 「結算保證金次日提領申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/150_clearing-form_結算保證金次日提領申請書.odt` |
| W151 | 「結算保證金當日提領申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/151_clearing-form_結算保證金當日提領申請書.odt` |
| W152 | 「結算會員以已實現損益繳交保證金申報書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/152_clearing-form_結算會員以已實現損益繳交保證金申報書.odt` |
| W153 | 「結算會員申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/153_clearing-form_結算會員申請書.odt` |
| W154 | 「結算會員交割結算基金繳存通知書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/154_clearing-form_結算會員交割結算基金繳存通知書.odt` |
| W155 | 「結算會員更換結算銀行申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/155_clearing-form_結算會員更換結算銀行申請書.odt` |
| W156 | 「結算會員取消限制停止委託期貨商交易申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/156_clearing-form_結算會員取消限制停止委託期貨商交易申請書.odt` |
| W157 | 「結算會員限制停止委託期貨商交易申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/157_clearing-form_結算會員限制停止委託期貨商交易申請書.odt` |
| W158 | 「結算會員基本資料申報表」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/158_clearing-form_結算會員基本資料申報表.odt` |
| W159 | 「結算會員部位及保證金移轉申請書(1)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/159_clearing-form_結算會員部位及保證金移轉申請書_1.odt` |
| W160 | 「結算會員結匯申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/160_clearing-form_結算會員結匯申請書.odt` |
| W161 | 「結算會員註冊費及年度證照費繳交通知書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/161_clearing-form_結算會員註冊費及年度證照費繳交通知書.odt` |
| W162 | 「結算會員註銷資格申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/162_clearing-form_結算會員註銷資格申請書.odt` |
| W163 | 「結算會員達市場部位監視作業辦法控管標準申報表」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/163_clearing-form_結算會員達市場部位監視作業辦法控管標準申報表.odt` |
| W164 | 「結算會員變更印鑑申請書」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 結算會員與期貨商作業表單; `forms-and-member-operations.md` → `assets/source-files/164_clearing-form_結算會員變更印鑑申請書.odt` |
| W165 | 「擔保型與損益型結算契約之研析比較」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/165_otc-clearing_擔保型與損益型結算契約之研析比較.pdf` |
| W166 | 「Introduction to Settled-to-market (STM) and Collateralized-to-market (CTM)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/166_otc-clearing_Introduction_to_Settled-to-market_STM_and_Collateralized-to-market_CTM.pdf` |
| W167 | 「結算會員內部控制制度原則性規範」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/167_otc-clearing_結算會員內部控制制度原則性規範.pdf` |
| W168 | 「Clearing Member Internal Control Principle」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/168_otc-clearing_Clearing_Member_Internal_Control_Principle.pdf` |
| W169 | 「美國交換契約資訊儲存機構(SDR)基本資料設定及提交後補充資訊填報作業 (2024/5/10)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/169_otc-clearing_美國交換契約資訊儲存機構_SDR_基本資料設定及提交後補充資訊填報作業_2024_5_10.pdf` |
| W170 | 「修正店頭衍生性金融商品集中結算業務內部控制制度原則性規範(2025/6/3)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/170_otc-clearing_修正店頭衍生性金融商品集中結算業務內部控制制度原則性規範_2025_6_3.pdf` |
| W171 | 「114年3月26日說明會」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/171_otc-clearing_114年3月26日說明會.pdf` |
| W172 | 「114年3月4日說明會」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/172_otc-clearing_114年3月4日說明會.pdf` |
| W173 | 「114年2月26日說明會」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/173_otc-clearing_114年2月26日說明會.pdf` |
| W174 | 「113年11月27日說明會」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/174_otc-clearing_113年11月27日說明會.pdf` |
| W175 | 「112年5月25日說明會」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/175_otc-clearing_112年5月25日說明會.pdf` |
| W176 | 「111年6月28日說明會」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/176_otc-clearing_111年6月28日說明會.pdf` |
| W177 | 「店頭衍生性金融商品結算會員營運手冊 (2024/7)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/177_otc-clearing_店頭衍生性金融商品結算會員營運手冊_2024_7.pdf` |
| W178 | 「Taiwan Futures Exchange OTC Derivatives Clearing Member Manual (July 2024)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/178_otc-clearing_Taiwan_Futures_Exchange_OTC_Derivatives_Clearing_Member_Manual_July_2024.pdf` |
| W179 | 「店頭衍生性商品集中結算系統入口網站使用者手冊(2025/11)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/179_otc-clearing_店頭衍生性商品集中結算系統入口網站使用者手冊_2025_11.zip` |
| W180 | 「店頭衍生性商品集中結算系統SFTP報表服務規範 Version: 1.2.10 (2024/9/5)」負責哪個 TAIFEX 領域，精確內容去哪裡查？ | 店頭衍生品集中結算; `otc-clearing.md` → `assets/source-files/180_otc-clearing_店頭衍生性商品集中結算系統SFTP報表服務規範_Version_1.2.10_2024_9_5.zip` |
