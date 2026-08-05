# TAIFEX Broker–Exchange Integration

## State and interface layers

1. **Contract/product** defines multiplier, series, expiry, settlement and product scope.
2. **Order/execution** owns session, order, acknowledgement, reject, cancel/change and trade reports.
3. **Position/risk** owns open interest, offset, limits, margin and controls.
4. **Clearing/settlement** owns clearing members, collateral, P&L, exercise/assignment, settlement and default.
5. **Interfaces** include TMP/FIX sockets, market-data feeds, file/SFTP, MTS WEB API and OTC portal/SFTP.
6. **Operations** owns version migration, tests, backup, replay and reconciliation.

Never infer business eligibility from a message field or collapse order, position and clearing state.

## Official integration sources

### 001. 臺灣期貨交易所115年度交易系統假日測試日期

- Source: `assets/source-files/001_technical_臺灣期貨交易所115年度交易系統假日測試日期.pdf`
- Updated: 2026-07-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=65
- Evidence L18: 115年度交易系統假日測試日期
- Evidence L19: 製表日期：115/07/20
- Evidence L44: 註1：倘該月份假日測試無業者申請，將暫停該次假日測試服務。

### 002. 期交所TCP/IP TMP電文規範 — 期交所TCPIP_TMP_v2.18.8

- Source: `assets/source-files/002_technical_期交所TCP_IP_TMP電文規範_期交所TCPIP_TMP_v2.18.8.pdf`
- Updated: 2026-07-06
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=4
- Evidence L20: 版本: 2026/03/18 第 2.18.8 版
- Evidence L196: 日夜盤各提供兩台 sftp server(日盤: sftp1.taifex:22999、sftp2.taifex:22999，
- Evidence L197: 夜盤: sftp1.taifex1:22999 、sftp2.taifex1:22999)進行檔案傳輸，各盤別兩

### 003. 期交所檔案傳輸格式 — 期交所檔案傳輸格式_v1.15.0

- Source: `assets/source-files/003_technical_期交所檔案傳輸格式_期交所檔案傳輸格式_v1.15.0.pdf`
- Updated: 2026-07-06
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=27
- Evidence L20: 版本: 2026/03/13 第 1.15.0 版
- Evidence L142: 附錄:交易幣別代碼表 ................................ ................... 240
- Evidence L640: 註 3：產生該檔案之交易時段，分別有兩種時段：

### 004. 期交所檔案傳輸格式 — 期交所檔案傳輸格式(客製化商品)_v1.0.3

- Source: `assets/source-files/004_technical_期交所檔案傳輸格式_期交所檔案傳輸格式_客製化商品__v1.0.3.pdf`
- Updated: 2026-07-06
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=27
- Evidence L22: 版本: 第 1.0.3 版
- Evidence L81: 附錄 1:交易幣別代碼表 ................................ .................... 3
- Evidence L377: 註 1：打 V 代表該檔案為公用檔案，存放於 sftp server 之公用檔案目錄下，期

### 005. 期貨交易所資訊傳輸整合網路FAQ — 期貨交易所資訊傳輸整合網路FAQ_1150604.pdf

- Source: `assets/source-files/005_technical_期貨交易所資訊傳輸整合網路FAQ_期貨交易所資訊傳輸整合網路FAQ_1150604.pdf`
- Updated: 2026-06-04
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=6
- Evidence L55: Taiwan Fixed Network: +886 2 6606 2977
- Evidence L64: 1. 交易線路部分：可全天候 ping 期交所 ping 伺服器以測試線路是否連通，
- Evidence L67: 2. 行情線路部分：可全天候接收測試用行情資料。行情傳輸網段詳[附表 6]。

### 006. 115上半年行情測試資料檔 — 2026上半年新制行情測試資料檔 Test market data for 2026H1.pdf

- Source: `assets/source-files/006_technical_115上半年行情測試資料檔_2026上半年新制行情測試資料檔_Test_market_data_for_2026H1.pdf`
- Updated: 2026-06-04
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=70
- Evidence L21: ⽇盤共有 11 個檔案，夜盤共有 8 個檔案 (There are a total of 11 files in the regular session data, and 8 files in the after-hours session data):
- Evidence L25: Future512k_long.log.gzFutures market data(symbol format linked with TWSE stock ID) 期貨⼀般⾏情測試資料 ( ⻑格式 )
- Evidence L26: Future512k_bt.log.gzFutures market data for block trade 期貨鉅額交易⾏情測試資料

### 007. 期貨暨選擇權市場電腦連線申請及使用說明手冊

- Source: `assets/source-files/007_technical_期貨暨選擇權市場電腦連線申請及使用說明手冊.odt`
- Updated: 2026-06-01
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=69
- Evidence L114: 註3：證交所與電信公司申請表請逕行至「證交所國內業務宣導網站(https://dsp.twse.com.tw/) 電腦資訊 TCPIP證券交易資訊網路文件」，下載「網路整合-交易線路申請表單/行情資訊線路申請表單」電子檔案，或向證交所窗口索取。
- Evidence L115: 第二階段(LAN IP申請)：申請人於取得新線路之WAN IP與線路編號後，倘欲申請將此新線路連接期交所交易/行情傳輸網路，則以期交所『期貨交易暨行情傳輸網路作業申請函』(附件1)填附『期交所交易/行情傳輸LAN IP配置申請表』(附件2、3、4) ，加蓋公司大小章後，函送（寄）期交所(台北市羅斯福路2段100號14樓)。
- Evidence L116: 註4：期交所執行線路LAN IP配置後，回覆『期交所交易線路/行情傳輸LAN IP配置申請表』給申請人及電信公司。

### 008. 期交所資訊傳輸手冊 — 資訊傳輸作業手冊(V2.31.0)

- Source: `assets/source-files/008_technical_期交所資訊傳輸手冊_資訊傳輸作業手冊_V2.31.0.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=66
- Evidence L130: 至少 10M 乙太網路傳輸 wan port 之路由器(ex:Cisco 1941 or higher) 與「寬頻行情
- Evidence L188: I011、I120、I130 等參考資料，一般交易時段因應流程群組 6 開盤時間 8:00，傳輸
- Evidence L189: 時間提前至每日 6:45 開始 ，並於 8:30 結束傳輸；盤後交易時段傳送時間將從 14:40

### 009. 期交所資訊傳輸手冊 — 資訊傳輸作業手冊(V2.31.0S)

- Source: `assets/source-files/009_technical_期交所資訊傳輸手冊_資訊傳輸作業手冊_V2.31.0S.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=66
- Evidence L127: 至少 10M 乙太網路傳輸 wan port 之路由器(ex:Cisco 1941 or higher) 與「寬頻行情
- Evidence L183: I011、I120、I130 等參考資料，一般交易時段因應流程群組 6 開盤時間 8:00，傳
- Evidence L184: 輸時間提前至每日 6:45 開始，並於 8:30 結束傳輸；盤後交易時段傳送時間將從

### 010. 期交所逐筆行情資訊傳輸手冊 — 逐筆行情資訊傳輸作業手冊(V1.11.0)

- Source: `assets/source-files/010_technical_期交所逐筆行情資訊傳輸手冊_逐筆行情資訊傳輸作業手冊_V1.11.0.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=67
- Evidence L106: 三、 訊息回補機制之訊息格式定義： ......................................... 107
- Evidence L318: 乙太網路傳輸 wan port 之路由器(ex:Cisco 2911 or higher)與「寬頻行情資訊傳輸網
- Evidence L451: I130 與 I010、I012 一般交易時段因應流程群組(FLOW GROUP: 6)開盤時間，傳輸時

### 011. 期交所資訊傳輸手冊(客製化商品) — 資訊傳輸作業手冊(客製化商品)(V1.0.2)

- Source: `assets/source-files/011_technical_期交所資訊傳輸手冊_客製化商品_資訊傳輸作業手冊_客製化商品_V1.0.2.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=68
- Evidence L144: X010、X011、X012 一般交易時段傳輸時間每日 6：45 開始，並於 8：30 結束傳
- Evidence L150: 2.訊息格式與內容: 訊息代號 X000。
- Evidence L158: 2. 訊息格式與內容: 訊息代號 X010。

### 012. 臺灣期貨交易所核心系統資訊架構標準

- Source: `assets/source-files/012_technical_臺灣期貨交易所核心系統資訊架構標準.pdf`
- Updated: 2025-08-19
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=23
- Evidence L16: 臺灣期貨交易所核心系統資訊架構標準 114.08
- Evidence L62: 12 交易前台傳輸協定標準 FIX4.4、TMP 電文格式
- Evidence L63: 13 行情傳輸協定標準 TMP 電文格式

### 013. 交易系統假開盤測試申請表

- Source: `assets/source-files/013_technical_交易系統假開盤測試申請表.pdf`
- Updated: 2025-06-18
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=2
- Evidence L18: 期貨及選擇權交易系統於每日上午 5:30 至 5:45，將進行假開盤作業，各期
- Evidence L20: 核後，於測試前一個交易日中午 12:00 前，傳真至本公司板橋機房：
- Evidence L73: (1) 期間：自本公司受理您所屬公司傳真申請之日起至交易系統假開盤測試有效期間止。您於 「交

### 014. 交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書。 — 媒體申報系統交易資訊申報作業使用手冊

- Source: `assets/source-files/014_technical_交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書_媒體申報系統交易資訊申報作業使用手冊.pdf`
- Updated: 2025-04-09
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=43
- Evidence L16: 1 版本日期：2020/2/27
- Evidence L26: 2 版本日期：2020/2/27
- Evidence L30: 申報系統（https://report.taifex.com.tw）」「32.交易資訊申報作業」功

### 015. 交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書。 — 期貨商辦理非揭示使用業務聲明暨申請書

- Source: `assets/source-files/015_technical_交易資訊申報作業說明及期貨商非揭示使用業務聲明暨申請書_期貨商辦理非揭示使用業務聲明暨申請書.pdf`
- Updated: 2025-04-09
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=43
- Evidence L104: (3) 對象：本公司辦理交易資訊使用管理之相關人員。
- Evidence L105: (4) 方式：您個人資料之蒐集，將用於本公辦理交易資訊使用管理作業時聯繫。
- Evidence L94: （069） 契約、類似契約或其他法律關係事務

### 016. 店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書 — 店頭衍生性金融商品集中結算電腦連線申請說明書

- Source: `assets/source-files/016_technical_店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書_店頭衍生性金融商品集中結算電腦連線申請說明書.odt`
- Updated: 2025-03-26
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=52
- Evidence L107: 每一線路請填寫一張「店頭衍生性金融商品集中結算線路申請表」，與填妥之電信股份有限公司專線租用及異動申請書用印後一同送件，送件地址：台北市中正區羅斯福路2段100號14樓【資訊作業部收】。
- Evidence L21: 有意願申請成為本公司店頭結算會員之金融機構，於申請連線前，請洽本公司資訊作業部取得裝訂之「店頭衍生性金融商品集中結算電腦連線契約」後，檢附（1）經用印之「店頭衍生性金融商品集中結算電腦連線契約」1式2份、（2）經主管機關核准從事衍生性金融商品交易或辦理衍生性金融商品業務之證明文件及（3）申請函辦理簽約，申請函範本請參閱本說明書第4頁。
- Evidence L22: 店頭結算會員倘同意其客戶申請連線至本公司「店頭衍生性金融商品集中結算入口網站」，請先洽本公司資訊作業部取得裝訂之「店頭衍生性金融商品集中結算電腦連線契約（適用結算會員客戶）」後，由店頭結算會員檢附（1）完成結算會員、結算會員客戶用印之「店頭衍生性金融商品集中結算電腦連線契約（適用結算會員客戶）」1式3份及（2）申請函辦理簽約，申請函範本請參閱本說明書第4頁。

### 017. 店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書 — 電信公司專線租用及異動申請書

- Source: `assets/source-files/017_technical_店頭衍生性商品集中結算電腦連線申請說明書暨電信公司專線申請書_電信公司專線租用及異動申請書.zip`
- Updated: 2025-03-26
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=52
- Evidence L378: 立契約人 甲方：台灣固網股份有限公司 統一編號：28468548
- Evidence L523: 台灣大哥大 商務服務 網站 HYPERLINK "http://www.twmsolution.com" http://www.twmsolution.com 免費客服專線 0809-000-809 申請人請詳閱服務契約 113年9月版
- Evidence L886: === archive member 中華電信_電路申請書_CCP結算專線用戶_20230428.docx (textutil) ===

### 018. 期貨交易所店頭衍生性商品集中結算(CCP)FAQ

- Source: `assets/source-files/018_technical_期貨交易所店頭衍生性商品集中結算_CCP_FAQ.pdf`
- Updated: 2024-12-11
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=59
- Evidence L52: Taiwan Fixed Network: +886 2 6606 2977
- Evidence L140: 1. 每日日終結帳作業完成後，產製結算相關報表(測試環境 17:00 後，正
- Evidence L367: ccpsftp1.taifex.com.tw：22999 192.168.231.76:22999 192.168.236.76:22999

### 019. 臺灣期貨交易所TCP/IP FIX 電文規範 — 臺灣期貨交易所TCPIP_FIX_v3.1.2

- Source: `assets/source-files/019_technical_臺灣期貨交易所TCP_IP_FIX_電文規範_臺灣期貨交易所TCPIP_FIX_v3.1.2.pdf`
- Updated: 2023-12-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=3
- Evidence L42: 3.5 使用 FIX Email MsgType：C 進行鉅額交易 ...................................................................................................................................................................................................... 16
- Evidence L54: 4.6 Session 拒絕訊息（Reject session-level）MsgType：3 ...................................................................................................................................................................................... 28
- Evidence L58: 5.2 單式委託輸入訊息（New Order Single）MsgType：D ..................................................................................................................................................................................... 31

### 020. 備援交易競價終端機系統操作手冊 — 1.備援交易競價終端機SSL VPN使用手冊

- Source: `assets/source-files/020_technical_備援交易競價終端機系統操作手冊_1.備援交易競價終端機SSL_VPN使用手冊.pdf`
- Updated: 2023-12-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=20
- Evidence L16: 臺灣期貨交易所備援交易競價終端機 SSL VPN 連線網址：
- Evidence L59: 進入備援交易競價終端機系統，畫面如下圖：
- Evidence L14: --- page 1 ---

### 021. 備援交易競價終端機系統操作手冊 — 2.備援交易競價終端機系統使用手冊

- Source: `assets/source-files/021_technical_備援交易競價終端機系統操作手冊_2.備援交易競價終端機系統使用手冊.pdf`
- Updated: 2023-12-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=20
- Evidence L67: 8 附錄： 錯誤代碼列表 ....................................................................................... 38
- Evidence L229: 註：此為期交所 TMP 電文請求登錄（L40）訊息之『逾時自動取
- Evidence L231: 0：表不逾時自動取消委託單，即任何檢核通過之委託單不論延

### 022. 期交所開放資料集清冊

- Source: `assets/source-files/022_technical_期交所開放資料集清冊.pdf`
- Updated: 2017-12-19
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=30
- Evidence L30: 3 選擇權每日Delta值 商品,買賣權,到期月份(週別),履約價格,Delta值 http://data.gov.tw/node/11321
- Evidence L38: 交價格,成交數量 http://data.gov.tw/node/11323
- Evidence L54: 交數量,最高價格,最低價格 http://data.gov.tw/node/11591

### 023. 「115年上半年資訊系統調整」說明會議事錄 — 20260313資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/023_change-briefing_115年上半年資訊系統調整_說明會議事錄_20260313資訊系統調整說明會議事錄.zip`
- Updated: 2026-03-18
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=42
- Evidence L14: === archive member 20260313附件9_期貨商交易網路日常維運應注意事項.pdf (pypdf) ===
- Evidence L84: 註4：CC-29000系統開發及維護 (十三)系統維護：8.網路下單交易軟體相關系統進行開發與維護時，應於程式上線前與期交所
- Evidence L116: 註2：臺灣期貨交易所股份有限公司期貨集中交易市場電腦連線契約第十三條

### 024. 「114年下半年資訊系統調整」說明會議事錄 — 20250807資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/024_change-briefing_114年下半年資訊系統調整_說明會議事錄_20250807資訊系統調整說明會議事錄.zip`
- Updated: 2025-08-14
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=41
- Evidence L14: === archive member 20250807附件5-3-2_SPAN(保證金預警).pdf (pypdf) ===
- Evidence L40: • 每日第一盤及第二盤模擬SPAN參數檔分別於15:00及17:00主動發送SFTP推播
- Evidence L43: • 相關檔案於保證金調整公告日17:30及保證金調整公告次日7:00主動發送SFTP

### 025. 「114年上半年資訊系統調整」說明會議事錄 — 20250303資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/025_change-briefing_114年上半年資訊系統調整_說明會議事錄_20250303資訊系統調整說明會議事錄.zip`
- Updated: 2025-03-05
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=40
- Evidence L183: 註：現行TXO部位限制：自然人25,000口、法人85,000口，期貨自營商/造市者255,000口。另TXO法人部位限
- Evidence L278: • 到期結算時點：到期日（即最後交易日)下午2時30分起辦理到期交割作業
- Evidence L297:  盤後交易時段(17:30~次日5:00)，倘結算會員新增委託所需保證金逾其超額保證金加計超額保證金20%之數額，本公司將採取

### 026. 「113年下半年資訊系統調整」說明會議事錄 — 20240823資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/026_change-briefing_113年下半年資訊系統調整_說明會議事錄_20240823資訊系統調整說明會議事錄.zip`
- Updated: 2024-08-27
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=39
- Evidence L228: === archive member 20240823附件2_東證期貨納入夜盤交易.pdf (pypdf) ===
- Evidence L314: • 同日本股市開盤時間，現行交易時間為8:00~16:15
- Evidence L334: 註：契約價值以2024年8月14日東證期貨收盤價2573計算。

### 027. 「113年上半年資訊系統調整」說明會議事錄 — 20240426資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/027_change-briefing_113年上半年資訊系統調整_說明會議事錄_20240426資訊系統調整說明會議事錄.zip`
- Updated: 2024-04-30
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=38
- Evidence L268: 算術平均價係以交易時間內每次揭示之加權股價指數(交易時段13:00(不含)至13:25(含)，加計最後一筆
- Evidence L298: 幣10元，與TX(200元)、MTX(50元)之契約乘數比例分別為1:20、1:5
- Evidence L320: • 盤後交易時段(17:30~次日5:00)，倘結算會員新增委託所

### 028. 「112年下半年資訊系統調整」說明會議事錄 — 20230821資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/028_change-briefing_112年下半年資訊系統調整_說明會議事錄_20230821資訊系統調整說明會議事錄.zip`
- Updated: 2023-08-24
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=37
- Evidence L14: === archive member 20230821附件3_ETF期貨加掛小型契約規劃.pdf (pypdf) ===
- Evidence L76: • 夜盤部位處理申請，得於次一日盤(上午7：00開始)，透過MTS辦理
- Evidence L151: 2.訊息格式與內容: 訊息代號 X074。

### 029. 「客製化商品交易平台資訊系統調整」說明會議事錄 — 20230529資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/029_change-briefing_客製化商品交易平台資訊系統調整_說明會議事錄_20230529資訊系統調整說明會議事錄.zip`
- Updated: 2023-06-02
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=36
- Evidence L75: 契約到期日 X(6) Flex 市場:YYMMDD
- Evidence L82: 註: 商品代號=契約代碼+版號+型別 (依[P09 契約基本資料檔]為準)
- Evidence L115: 系統代號 9(1) 0：結算系統

### 030. 「112年上半年資訊系統調整」說明會議事錄 — 20230220資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/030_change-briefing_112年上半年資訊系統調整_說明會議事錄_20230220資訊系統調整說明會議事錄.zip`
- Updated: 2023-03-01
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=35
- Evidence L74: === archive member 20230220附件1_黃金選擇權動態價格穩定措施.pdf (pypdf) ===
- Evidence L151:  黃金選擇權=臺幣黃金期貨最近到期契約最近之每日結算價×2%
- Evidence L159:  本公司行情資訊網站(http://info512.taifex.com.tw/Future/index_home.aspx)

### 031. 「111年下半年資訊系統調整」說明會議事錄 — 20220805資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/031_change-briefing_111年下半年資訊系統調整_說明會議事錄_20220805資訊系統調整說明會議事錄.zip`
- Updated: 2022-08-11
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=34
- Evidence L14: === archive member 20220805附件5_交易系統汰換全市場測試事宜.pdf (pypdf) ===
- Evidence L58: 說 明：本項商品及結算作業規劃，詳附件 1。
- Evidence L83: 說 明：本公司規劃 111 年 10 月 3 日新交易系統上線 ， 並於9 月起

### 032. 「111年上半年資訊系統調整」說明會議事錄 — 「111年上半年資訊系統調整」說明會議事錄.zip

- Source: `assets/source-files/032_change-briefing_111年上半年資訊系統調整_說明會議事錄_111年上半年資訊系統調整_說明會議事錄.zip`
- Updated: 2022-03-10
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=33
- Evidence L246:  交易標的：臺灣指數公司臺灣全市場半導體精選30指數
- Evidence L247:  契約乘數：新臺幣50元
- Evidence L257:  一般交易時段之交易時間為營業日上午 8:45~下午1:45；到期月份契約最

### 033. 「TXO以外選擇權商品契約規格調整」資訊系統調整說明會議事錄 — 20211019資訊系統調整說明會議事錄.zip

- Source: `assets/source-files/033_change-briefing_TXO以外選擇權商品契約規格調整_資訊系統調整說明會議事錄_20211019資訊系統調整說明會議事錄.zip`
- Updated: 2021-10-22
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=31
- Evidence L14: === archive member 20211019附件_選擇權契約規格調整.pdf (pypdf) ===
- Evidence L280:  例子：以TEO 202201買權契約為例
- Evidence L42:  TEO、TFO、TGO及STO(含ETO)僅保留3個較近月份契約

### 034. 「期貨市場逐筆交易資訊說明會」議事錄 — 20190925逐筆交易資訊說明會議事錄

- Source: `assets/source-files/034_change-briefing_期貨市場逐筆交易資訊說明會_議事錄_20190925逐筆交易資訊說明會議事錄.zip`
- Updated: 2019-10-03
- Official entry: https://www.taifex.com.tw/cht/8/infoDocsDetails?idx=26
- Evidence L14: === archive member 附件1_2_逐筆行情揭示_平日測試計畫.pdf (pypdf) ===
- Evidence L41: 附表 2：交易系統測試檢核項目 ............................................................... 15
- Evidence L53: 1. 不具結算功能測試環境(DNS: 192.168.179.66)
