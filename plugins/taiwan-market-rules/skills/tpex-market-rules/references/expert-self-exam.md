# TPEx Expert Self-Exam

Answers are routing guardrails. Exact operational values must still be verified against the cited source corpus.

## Integration prompts

| ID | Prompt | Expected answer | Route |
| --- | --- | --- | --- |
| A01 | 如何判斷一個問題屬於上櫃、興櫃、債券、衍生品、TR 或 ETF RFQ？ | 先辨識 owning system，不能只看共同名詞。 | `rule-model.md` |
| A02 | 為什麼 TPEx 與 TWSE 都有信用/借券文件時不能直接共用答案？ | 市場所有者、系統、訊息與版本可能不同，必須雙邊查證。 | `rule-model.md` |
| A03 | 文件標示未來生效日時應如何回答？ | 同時說明現行與未來版本，依問題日期選版。 | `rule-model.md` |
| A04 | 附件雜湊能否證明今天仍是最新版？ | 不能；雜湊只固定下載快照，仍須回官方入口查新版本。 | `rule-model.md` |
| A05 | 何時應由 synthesized guide 回到原始附件？ | 只要涉及精確代碼、欄位、時間、資格或例外就應回原文。 | `rule-model.md` |
| S01 | 借券一詞至少要區分哪些生命週期？ | 交易前借貸/借券賣出、券源處理、交割缺口修補與返還等。 | `rule-model.md` |
| S02 | 補正借券與一般借券能否視為同一操作？ | 不能；前者是特定缺口/交割修補流程。 | `rule-model.md` |
| S03 | 信用交易旗標是否等同法律資格？ | 不是；協定欄位不能取代帳戶與法規資格檢核。 | `rule-model.md` |
| S04 | 錯帳、更正帳號、遲延交割與違約是否同一狀態？ | 不是；它們分屬不同成交後/交割例外生命週期。 | `rule-model.md` |
| S05 | 興櫃改帳能否套用上櫃等價交易流程？ | 不能，應使用興櫃改帳平台文件。 | `rule-model.md` |
| P01 | FIX、主機連線與行情 feed 是否同一 protocol？ | 不是；分別是應用訊息、連線/傳輸與行情散布層。 | `rule-model.md` |
| P02 | 看到 TCP/IP 是否可推定是 TCP stream？ | 不可，必須從該規格確認 transport 與拓樸。 | `rule-model.md` |
| P03 | 行情規格有中英文與不同生效版時怎麼選？ | 依語言交叉驗證、有效日與部署日期明確選版。 | `rule-model.md` |
| P04 | 成交回報遺漏應只靠即時連線重送嗎？ | 不可預設；依該系統回報、補送與對帳文件設計。 | `rule-model.md` |
| P05 | 為何 raw message/file 要保留？ | 供重播、序號缺口、版本差異、稽核與事故還原。 | `rule-model.md` |

## Whole-source coverage prompts

| ID | Prompt | Expected route |
| --- | --- | --- |
| W001 | 「上櫃股票-等價交易電腦作業手冊.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/001_regular-stock_上櫃股票-等價交易電腦作業手冊.docx` |
| W002 | 「自營商營業處所議價電腦作業手冊.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/002_regular-stock_自營商營業處所議價電腦作業手冊.docx` |
| W003 | 「上櫃股票-盤中零股交易電腦作業手冊」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/003_regular-stock_上櫃股票-盤中零股交易電腦作業手冊.doc` |
| W004 | 「FIX4.4電文規範作業手冊.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/004_regular-stock_FIX4.4電文規範作業手冊.docx` |
| W005 | 「TPEx主機連線作業手冊」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/005_regular-stock_TPEx主機連線作業手冊.doc` |
| W006 | 「上櫃股票-信用交易電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/006_regular-stock_上櫃股票-信用交易電腦作業手冊.doc` |
| W007 | 「當日全量備援電腦作業說明.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/007_regular-stock_當日全量備援電腦作業說明.docx` |
| W008 | 「零股交易電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/008_regular-stock_零股交易電腦作業手冊.doc` |
| W009 | 「盤後定價交易電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/009_regular-stock_盤後定價交易電腦作業手冊.doc` |
| W010 | 「標借電腦作業手冊.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/010_regular-stock_標借電腦作業手冊.docx` |
| W011 | 「標購電腦作業說明書.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/011_regular-stock_標購電腦作業說明書.doc` |
| W012 | 「證金及借貸標購作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/012_regular-stock_證金及借貸標購作業手冊.doc` |
| W013 | 「流動量提供者報價規則電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/013_regular-stock_流動量提供者報價規則電腦作業手冊.doc` |
| W014 | 「錯帳及更正帳號電腦作業說明.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/014_regular-stock_錯帳及更正帳號電腦作業說明.doc` |
| W015 | 「上櫃股票-鉅額逐筆交易電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/015_regular-stock_上櫃股票-鉅額逐筆交易電腦作業手冊.doc` |
| W016 | 「上櫃股票-綜合交易帳戶.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/016_regular-stock_上櫃股票-綜合交易帳戶.doc` |
| W017 | 「上櫃股票_現股當日沖銷交易電腦作業手冊.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/017_regular-stock_上櫃股票_現股當日沖銷交易電腦作業手冊.docx` |
| W018 | 「上櫃股票-定期定額業務電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/018_regular-stock_上櫃股票-定期定額業務電腦作業手冊.doc` |
| W019 | 「上櫃股票-投資人開戶電腦作業說明.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/019_regular-stock_上櫃股票-投資人開戶電腦作業說明.doc` |
| W020 | 「上櫃股票-補正借券電腦作業手冊.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/020_regular-stock_上櫃股票-補正借券電腦作業手冊.docx` |
| W021 | 「上櫃ETF轉換相關檔案格式與錯誤訊息.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/021_regular-stock_上櫃ETF轉換相關檔案格式與錯誤訊息.docx` |
| W022 | 「上櫃股票證券行情資料檔格式.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/022_regular-stock_上櫃股票證券行情資料檔格式.docx` |
| W023 | 「C10-C80證券商營業額統計檔」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/023_regular-stock_C10-C80證券商營業額統計檔.doc` |
| W024 | 「C76鉅額成交彙總表.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/024_regular-stock_C76鉅額成交彙總表.docx` |
| W025 | 「C77鉅額買賣明細表檔.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/025_regular-stock_C77鉅額買賣明細表檔.docx` |
| W026 | 「T32_外幣計價暨非千股有價證券資料檔.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/026_regular-stock_T32_外幣計價暨非千股有價證券資料檔.docx` |
| W027 | 「T89 證券緊急變更交易資訊檔.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/027_regular-stock_T89_證券緊急變更交易資訊檔.docx` |
| W028 | 「CARCAS櫃買指數行情單.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/028_regular-stock_CARCAS櫃買指數行情單.docx` |
| W029 | 「借貸款項融通擔保品額度分配檔T51.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/029_regular-stock_借貸款項融通擔保品額度分配檔T51.doc` |
| W030 | 「T52不限用途款項借貸擔保品分配檔.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/030_regular-stock_T52不限用途款項借貸擔保品分配檔.docx` |
| W031 | 「T46上櫃財務重點專區資料.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/031_regular-stock_T46上櫃財務重點專區資料.docx` |
| W032 | 「T48除權息及上下櫃資訊檔.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/032_regular-stock_T48除權息及上下櫃資訊檔.docx` |
| W033 | 「N01(BN1)-興櫃股票基本資料檔(20151019).doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/033_regular-stock_N01_BN1_-興櫃股票基本資料檔_20151019.doc` |
| W034 | 「T47授信機構所需停止過戶等資訊彙總表使用同意書」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/034_regular-stock_T47授信機構所需停止過戶等資訊彙總表使用同意書.doc` |
| W035 | 「OTC鉅額交割清單資料檔(T日交割)C53-960417」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/035_regular-stock_OTC鉅額交割清單資料檔_T日交割_C53-960417.doc` |
| W036 | 「CAT_CAU證券商外幣證券轉換新臺幣帳戶申報作業.docx」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/036_regular-stock_CAT_CAU證券商外幣證券轉換新臺幣帳戶申報作業.docx` |
| W037 | 「上櫃股票-鉅額配對交易電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/037_regular-stock_上櫃股票-鉅額配對交易電腦作業手冊.doc` |
| W038 | 「上櫃股票-普通違約及信用違約電腦作業說明.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/038_regular-stock_上櫃股票-普通違約及信用違約電腦作業說明.doc` |
| W039 | 「證金議借電腦作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/039_regular-stock_證金議借電腦作業手冊.doc` |
| W040 | 「第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/040_regular-stock_第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc` |
| W041 | 「OTC遲延交割申報電腦作業手冊_20131113.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/041_regular-stock_OTC遲延交割申報電腦作業手冊_20131113.doc` |
| W042 | 「OTC遲延交割,綜合交易帳戶,券商電子式下單錯誤訊息代碼-960417」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/042_regular-stock_OTC遲延交割_綜合交易帳戶_券商電子式下單錯誤訊息代碼-960417.doc` |
| W043 | 「OTC當日全量備援電腦作業說明v11」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/043_regular-stock_OTC當日全量備援電腦作業說明v11.doc` |
| W044 | 「證券商借用櫃檯買賣中心端機申請書.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 上櫃股票交易、帳務與交割; `trading-markets.md` → `assets/source-files/044_regular-stock_證券商借用櫃檯買賣中心端機申請書.doc` |
| W045 | 「四合一網路版：(TPEx)」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃交易與券商作業; `emerging-bonds-and-derivatives.md` → `assets/source-files/045_emerging-stock_四合一網路版_TPEx.docx` |
| W046 | 「興櫃軟體操作手冊」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃交易與券商作業; `emerging-bonds-and-derivatives.md` → `assets/source-files/046_emerging-stock_興櫃軟體操作手冊.pdf` |
| W047 | 「(1) 軟體安裝注意事項與常見問題：」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃交易與券商作業; `emerging-bonds-and-derivatives.md` → `assets/source-files/047_emerging-stock_1_軟體安裝注意事項與常見問題.pdf` |
| W048 | 「(3) 110/10 說明會興櫃軟體異動介紹投影片：」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃交易與券商作業; `emerging-bonds-and-derivatives.md` → `assets/source-files/048_emerging-stock_3_110_10_說明會興櫃軟體異動介紹投影片.pdf` |
| W049 | 「資訊系統連通異動申請表」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃交易與券商作業; `emerging-bonds-and-derivatives.md` → `assets/source-files/049_emerging-stock_資訊系統連通異動申請表.doc` |
| W050 | 「EnvSetUpDoc.pdf」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃改帳; `accounts-settlement-and-exceptions.md` → `assets/source-files/050_emerging-account-change_EnvSetUpDoc.pdf` |
| W051 | 「UserGuide.pdf」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃改帳; `accounts-settlement-and-exceptions.md` → `assets/source-files/051_emerging-account-change_UserGuide.pdf` |
| W052 | 「LoginDoc.pdf」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃改帳; `accounts-settlement-and-exceptions.md` → `assets/source-files/052_emerging-account-change_LoginDoc.pdf` |
| W053 | 「測試環境使用申請表.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃改帳; `accounts-settlement-and-exceptions.md` → `assets/source-files/053_emerging-account-change_測試環境使用申請表.doc` |
| W054 | 「興櫃改帳平台功能操作手冊_部分功能異動手冊_黃金制度調整」負責哪個系統/領域，精確答案應去哪裡查？ | 興櫃改帳; `accounts-settlement-and-exceptions.md` → `assets/source-files/054_emerging-account-change_興櫃改帳平台功能操作手冊_部分功能異動手冊_黃金制度調整.pdf` |
| W055 | 「資訊系統連通異動申請表」負責哪個系統/領域，精確答案應去哪裡查？ | 債券議價系統; `emerging-bonds-and-derivatives.md` → `assets/source-files/055_bond_資訊系統連通異動申請表.doc` |
| W056 | 「Tran10R格式下載」負責哪個系統/領域，精確答案應去哪裡查？ | 債券議價系統; `emerging-bonds-and-derivatives.md` → `assets/source-files/056_bond_Tran10R格式下載.pdf` |
| W057 | 「軟體安裝注意事項與常見問題.pdf」負責哪個系統/領域，精確答案應去哪裡查？ | 衍生性商品申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/057_derivatives_軟體安裝注意事項與常見問題.pdf` |
| W058 | 「衍生性金融商品交易系統操作手冊.pdf」負責哪個系統/領域，精確答案應去哪裡查？ | 衍生性商品申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/058_derivatives_衍生性金融商品交易系統操作手冊.pdf` |
| W059 | 「宣導說明會投影片.pptx」負責哪個系統/領域，精確答案應去哪裡查？ | 衍生性商品申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/059_derivatives_宣導說明會投影片.pptx` |
| W060 | 「資訊系統連通異動申請表」負責哪個系統/領域，精確答案應去哪裡查？ | 衍生性商品申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/060_derivatives_資訊系統連通異動申請表.doc` |
| W061 | 「UserGuide」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/061_trade-repository_UserGuide.zip` |
| W062 | 「TRCertRelease.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/062_trade-repository_TRCertRelease.doc` |
| W063 | 「CBASO_Web_API申請單.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/063_trade-repository_CBASO_Web_API申請單.doc` |
| W064 | 「申請函」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/064_trade-repository_申請函.doc` |
| W065 | 「申請表」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/065_trade-repository_申請表.doc` |
| W066 | 「TR_統一編號申請單.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/066_trade-repository_TR_統一編號申請單.doc` |
| W067 | 「OBU及OSU國際債券成交申報tran06」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/067_trade-repository_OBU及OSU國際債券成交申報tran06.docx` |
| W068 | 「OBU及OSU固定收益即時成交申報tran07」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/068_trade-repository_OBU及OSU固定收益即時成交申報tran07.docx` |
| W069 | 「SNT媒體檔案申報格式﹙結構型商品交易申報﹚」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/069_trade-repository_SNT媒體檔案申報格式_結構型商品交易申報.odt` |
| W070 | 「SNT媒體檔案申報格式﹙結構型商品交易申報﹚(2023年1月3日起適用)」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/070_trade-repository_SNT媒體檔案申報格式_結構型商品交易申報_2023年1月3日起適用.odt` |
| W071 | 「SNP媒體檔案申報格式﹙結構型商品最新參考市值申報﹚」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/071_trade-repository_SNP媒體檔案申報格式_結構型商品最新參考市值申報.doc` |
| W072 | 「RPRS媒體檔案申報格式﹙轉換債及債券ETF附條件交易申報﹚(112年11月10日起適用)」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/072_trade-repository_RPRS媒體檔案申報格式_轉換債及債券ETF附條件交易申報_112年11月10日起適用.doc` |
| W073 | 「RPRS媒體檔案申報格式﹙轉換債及債券ETF附條件交易申報﹚(112年11月10日起適用)」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/073_trade-repository_RPRS媒體檔案申報格式_轉換債及債券ETF附條件交易申報_112年11月10日起適用.pdf` |
| W074 | 「EOT媒體檔案申報格式﹙股權衍生性商品交易申報﹚(2023年1月3日起適用)」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/074_trade-repository_EOT媒體檔案申報格式_股權衍生性商品交易申報_2023年1月3日起適用.odt` |
| W075 | 「EOT媒體檔案申報格式﹙股權衍生性商品交易申報﹚(2024年12月23日起適用)」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/075_trade-repository_EOT媒體檔案申報格式_股權衍生性商品交易申報_2024年12月23日起適用.odt` |
| W076 | 「EOTM媒體檔案申報格式﹙股權衍生性商品履約數量異動申報﹚(2024年12月23日起適用)」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/076_trade-repository_EOTM媒體檔案申報格式_股權衍生性商品履約數量異動申報_2024年12月23日起適用.odt` |
| W077 | 「CFD媒體檔案申報格式﹙保證金或差價契約交易申報﹚」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/077_trade-repository_CFD媒體檔案申報格式_保證金或差價契約交易申報.ods` |
| W078 | 「CFD媒體檔案申報格式﹙保證金或差價契約交易申報)(2022年3月1日起適用)」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/078_trade-repository_CFD媒體檔案申報格式_保證金或差價契約交易申報_2022年3月1日起適用.pdf` |
| W079 | 「tran03M 媒體檔案申報格式﹙公債庫存月申報﹚」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/079_trade-repository_tran03M_媒體檔案申報格式_公債庫存月申報.doc` |
| W080 | 「CFDO媒體檔案申報格式﹙保證金或差價契約流通餘額申報﹚」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/080_trade-repository_CFDO媒體檔案申報格式_保證金或差價契約流通餘額申報.xlsx` |
| W081 | 「COA媒體檔案申報格式﹙衍生性商品流通餘額申報﹚」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/081_trade-repository_COA媒體檔案申報格式_衍生性商品流通餘額申報.pdf` |
| W082 | 「(表A)金融機構代號一覽表」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/082_trade-repository_表A_金融機構代號一覽表.ods` |
| W083 | 「(表B)國際貨幣代碼一覽表」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/083_trade-repository_表B_國際貨幣代碼一覽表.xls` |
| W084 | 「(表C)境外結構型商品發行及保證機構代號一覽表」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/084_trade-repository_表C_境外結構型商品發行及保證機構代號一覽表.ods` |
| W085 | 「測試環境使用申請表.doc」負責哪個系統/領域，精確答案應去哪裡查？ | 交易資訊儲存庫與媒體申報; `emerging-bonds-and-derivatives.md` → `assets/source-files/085_trade-repository_測試環境使用申請表.doc` |
| W086 | 「UserGuide.pdf」負責哪個系統/領域，精確答案應去哪裡查？ | ETF RFQ; `trading-markets.md` → `assets/source-files/086_etf-rfq_UserGuide.pdf` |
| W087 | 「ETFRFQLoginDoc.pdf」負責哪個系統/領域，精確答案應去哪裡查？ | ETF RFQ; `trading-markets.md` → `assets/source-files/087_etf-rfq_ETFRFQLoginDoc.pdf` |
| W088 | 「測試環境使用申請表.doc」負責哪個系統/領域，精確答案應去哪裡查？ | ETF RFQ; `trading-markets.md` → `assets/source-files/088_etf-rfq_測試環境使用申請表.doc` |
| W089 | 「上櫃股票IP行情網路規格書(V.12.19 TCPIP)(115年12月07日生效)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/089_market-data_上櫃股票IP行情網路規格書_V.12.19_TCPIP_115年12月07日生效.pdf` |
| W090 | 「上櫃股票IP行情網路規格書(V.12.18 TCPIP)(115年05月18日生效)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/090_market-data_上櫃股票IP行情網路規格書_V.12.18_TCPIP_115年05月18日生效.pdf` |
| W091 | 「櫃檯買賣IP行情網路規格書(5.4p版)(115年12月07日生效)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/091_market-data_櫃檯買賣IP行情網路規格書_5.4p版_115年12月07日生效.pdf` |
| W092 | 「櫃檯買賣IP行情網路規格書(5.4o版)(115年06月15日生效)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/092_market-data_櫃檯買賣IP行情網路規格書_5.4o版_115年06月15日生效.pdf` |
| W093 | 「Main Board Stock IP Feed Specification (V.12.19 TCPIP)(Effective on December 07, 2026)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/093_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.19_TCPIP_Effective_on_December_07_2026.pdf` |
| W094 | 「Main Board Stock IP Feed Specification (V.12.18 TCPIP)(Effective on May 18, 2026)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/094_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.18_TCPIP_Effective_on_May_18_2026.pdf` |
| W095 | 「TPEx IP Feed Network Specifications(5.4p)(Effective on December 07, 2026)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/095_market-data_TPEx_IP_Feed_Network_Specifications_5.4p_Effective_on_December_07_2026.pdf` |
| W096 | 「TPEx IP Feed Network Specifications(5.4o)(Effective on June 15, 2026)」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/096_market-data_TPEx_IP_Feed_Network_Specifications_5.4o_Effective_on_June_15_2026.pdf` |
| W097 | 「櫃檯買賣IP行情網路簡介」負責哪個系統/領域，精確答案應去哪裡查？ | 行情傳輸; `protocols-and-market-data.md` → `assets/source-files/097_market-data_櫃檯買賣IP行情網路簡介.pdf` |
| W098 | 「全天候交易測試申請及異動程序」負責哪個系統/領域，精確答案應去哪裡查？ | 網路、測試與整合; `protocols-and-market-data.md` → `assets/source-files/098_integration_全天候交易測試申請及異動程序.docx` |
| W099 | 「交易暨行情傳輸網路線路申請及異動程序」負責哪個系統/領域，精確答案應去哪裡查？ | 網路、測試與整合; `protocols-and-market-data.md` → `assets/source-files/099_integration_交易暨行情傳輸網路線路申請及異動程序.doc` |
| W100 | 「證券櫃檯買賣中心核心系統資訊架構標準」負責哪個系統/領域，精確答案應去哪裡查？ | 核心系統架構; `protocols-and-market-data.md` → `assets/source-files/100_promotion_證券櫃檯買賣中心核心系統資訊架構標準.docx` |
