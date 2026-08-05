# TPEx Broker–Exchange Integration

## Layer model

1. **Business workflow** owns account, order, execution, correction, lending, and settlement meaning.
2. **Application protocol** encodes that meaning in FIX, TPEx host messages, reports, or files.
3. **Transport/session** owns connectivity, login, heartbeat, sequence, reconnect, replay, and failover.
4. **Market-data distribution** is a separate feed contract with its own versions, sequencing, formats, and effective dates.
5. **Operations and reconciliation** use backup, secondary report, files, testing, and raw evidence to prove state.

Do not infer transport from the phrase TCP/IP, do not infer legal eligibility from a protocol field, and do not merge current and future-effective feed versions.

## Source-backed integration routes

### 004. FIX4.4電文規範作業手冊.docx

- Source: `assets/source-files/004_regular-stock_FIX4.4電文規範作業手冊.docx`
- Effective/update label: 2025-05-15
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Evidence L215: FIX訊息中所有的欄位都必需以分隔符號區分開來。採用ASCII “SOH”(字碼為0x01，本規範中表示為<SOH>)用來做為分隔符號，所有的訊息都會由“8=FIX.4.4<SOH>”開始，最後結束則是“10=nnn<SOH>”，nnn是CheckSum計算出來的結果。
- Evidence L218: 8=FIX.4.4<SOH>9=80<SOH>35=A<SOH>49=T1020X2<SOH>56=XTAI<SOH>34=1<SOH>52=20150213-10:22:13.301<SOH>98=0<SOH>108=10<SOH>95=5<SOH>96=57194<SOH>10=086<SOH>
- Evidence L376: 本章節說明證券商傳送訊息至櫃買中心後，預期各項回覆訊息的流程說明。在委託回報/成交回報(Execution Report)中，需依欄位ExecType(150)表示此次回報的目的，欄位值說明如下：

### 005. TPEx主機連線作業手冊

- Source: `assets/source-files/005_regular-stock_TPEx主機連線作業手冊.doc`
- Effective/update label: 2026-03-17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Evidence L40: 新增B38查詢作業類別03：FIX PVC配置查詢
- Evidence L41: 04：FIX 版本別查詢
- Evidence L42: 新增B37申報作業類別03：FIX PVC密碼申報

### 007. 當日全量備援電腦作業說明.docx

- Source: `assets/source-files/007_regular-stock_當日全量備援電腦作業說明.docx`
- Effective/update label: 2026-03-17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Evidence L91: １、採用證券交易資訊網路者:
- Evidence L115: ２、備援中心啟動後將提供相關資訊供證券商進行資料同步確認，共有三個檔案分別為:【證商PVC LAST ORDER檔】(T38)、【證券商成交回報末筆資料檔】(T39) 、【備援重啟後傳送FIX斷線前委託單檔】(T90)，訊息格式於第肆章中詳細說明。
- Evidence L155: １、等價交易、盤中零股交易:

### 022. 上櫃股票證券行情資料檔格式.docx

- Source: `assets/source-files/022_regular-stock_上櫃股票證券行情資料檔格式.docx`
- Effective/update label: 2026-06-05
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Evidence L167: 註二：格式二為總成交值資訊，證券代號為“999901”，說明如下：
- Evidence L168: • “999901”：上櫃股票之總成交資訊。
- Evidence L169: 註三：C79檔案於每日下午鉅額（逐筆及配對）交易結束後，約17:10由本中心主動傳送，此時段之行情單資料包含一般、盤後定價、零股、鉅額逐筆及配對成交資料。

### 028. CARCAS櫃買指數行情單.docx

- Source: `assets/source-files/028_regular-stock_CARCAS櫃買指數行情單.docx`
- Effective/update label: 2026-06-05
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Evidence L15: (一) 指數行情單 頁次 ：_1_- 1
- Evidence L16: 檔案結構：U 檔案長度：120 檔案代號：CAR
- Evidence L100: 2.指數代號，如:櫃買富櫃50指數為GTSM50，櫃買富櫃50報酬指數為IR0060；

### 040. 第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc

- Source: `assets/source-files/040_regular-stock_第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc`
- Effective/update label: 99.08.31
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Evidence L30: 配合「交易系統欄位擴編案」，修改「成交回報資料(R7)」委託書編號可為文數字。(實施日期：99/06/28)
- Evidence L153: 2.MTHQTY ：[成交數量]，八位數字，表示：
- Evidence L156: 3.MTHPR ：[成交價格]，四位整數，二位小數，單位為元。

### 043. OTC當日全量備援電腦作業說明v11

- Source: `assets/source-files/043_regular-stock_OTC當日全量備援電腦作業說明v11.doc`
- Effective/update label: 91.10.01
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Evidence L66: 作業系統: GUARDIAN D45.00，與主中心版本相同。
- Evidence L87: １、採用證券交易資訊網路者:
- Evidence L110: ２、備援中心啟動後將提供相關資訊供證券商進行資料同步確認，新增二檔案分別為:【證商PVC LAST ORDER檔】(T38)、【證券商成交回報末筆資料檔】(T39)，將於第肆章中詳細說明。

### 045. 四合一網路版：(TPEx)

- Source: `assets/source-files/045_emerging-stock_四合一網路版_TPEx.docx`
- Effective/update label: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/emerging.php
- Evidence L95: 文件更新時間:2026/05/13
- Evidence L9: - SHA256: 1e160a5d7d6a51332dd5e534d6ff9715cb196ddc822178c7c132acbd445921d7
- Evidence L17: 系統別： □正式環境 □平日下午測試環境(15:00~18:00)

### 053. 測試環境使用申請表.doc

- Source: `assets/source-files/053_emerging-account-change_測試環境使用申請表.doc`
- Effective/update label: 2025-04-28
- Official entry: https://dsp.tpex.org.tw/web/system/emg_account_change.php
- Evidence L46: 衍生性商品交易資訊儲存庫(TR) ：請填寫7碼「機構代號」。
- Evidence L49: 興櫃股票(含黃金、開放式基金)改帳作業平台：請填寫4碼「券商代號」。
- Evidence L50: 興櫃雲端備援終端機：請填寫4碼「券商代號」。

### 085. 測試環境使用申請表.doc

- Source: `assets/source-files/085_trade-repository_測試環境使用申請表.doc`
- Effective/update label: 2025-04-28
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Evidence L46: 衍生性商品交易資訊儲存庫(TR) ：請填寫7碼「機構代號」。
- Evidence L49: 興櫃股票(含黃金、開放式基金)改帳作業平台：請填寫4碼「券商代號」。
- Evidence L50: 興櫃雲端備援終端機：請填寫4碼「券商代號」。

### 088. 測試環境使用申請表.doc

- Source: `assets/source-files/088_etf-rfq_測試環境使用申請表.doc`
- Effective/update label: 2025-04-28
- Official entry: https://dsp.tpex.org.tw/web/system/etfrfq.php
- Evidence L46: 衍生性商品交易資訊儲存庫(TR) ：請填寫7碼「機構代號」。
- Evidence L49: 興櫃股票(含黃金、開放式基金)改帳作業平台：請填寫4碼「券商代號」。
- Evidence L50: 興櫃雲端備援終端機：請填寫4碼「券商代號」。

### 089. 上櫃股票IP行情網路規格書(V.12.19 TCPIP)(115年12月07日生效)

- Source: `assets/source-files/089_market-data_上櫃股票IP行情網路規格書_V.12.19_TCPIP_115年12月07日生效.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- Evidence L86: 2、 新增格式十二：新編櫃買指數資料
- Evidence L127: 上櫃產業類別增加「32：文化創意業」 ，調整格式三傳輸

### 090. 上櫃股票IP行情網路規格書(V.12.18 TCPIP)(115年05月18日生效)

- Source: `assets/source-files/090_market-data_上櫃股票IP行情網路規格書_V.12.18_TCPIP_115年05月18日生效.pdf`
- Effective/update label: 115.05.06
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- Evidence L86: 2、 新增格式十二：新編櫃買指數資料
- Evidence L127: 上櫃產業類別增加「32：文化創意業」 ，調整格式三傳輸

### 091. 櫃檯買賣IP行情網路規格書(5.4p版)(115年12月07日生效)

- Source: `assets/source-files/091_market-data_櫃檯買賣IP行情網路規格書_5.4p版_115年12月07日生效.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L39: 格式一 : 參考價 ................................................. 12
- Evidence L40: 格式二 : 債券等殖成交資訊 ....................................... 13
- Evidence L41: 格式三 : 五分鐘行情 ............................................. 14

### 092. 櫃檯買賣IP行情網路規格書(5.4o版)(115年06月15日生效)

- Source: `assets/source-files/092_market-data_櫃檯買賣IP行情網路規格書_5.4o版_115年06月15日生效.pdf`
- Effective/update label: 115.03.25
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L39: 格式一 : 參考價 ................................................. 12
- Evidence L40: 格式二 : 債券等殖成交資訊 ....................................... 13
- Evidence L41: 格式三 : 五分鐘行情 ............................................. 15

### 093. Main Board Stock IP Feed Specification (V.12.19 TCPIP)(Effective on December 07, 2026)

- Source: `assets/source-files/093_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.19_TCPIP_Effective_on_December_07_2026.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L655: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 36
- Evidence L656: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 38
- Evidence L657: Format 9: Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks .............................................................. 40

### 094. Main Board Stock IP Feed Specification (V.12.18 TCPIP)(Effective on May 18, 2026)

- Source: `assets/source-files/094_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.18_TCPIP_Effective_on_May_18_2026.pdf`
- Effective/update label: 115.05.06
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L631: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 35
- Evidence L632: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 37
- Evidence L633: Format 9: Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks .............................................................. 39

### 095. TPEx IP Feed Network Specifications(5.4p)(Effective on December 07, 2026)

- Source: `assets/source-files/095_market-data_TPEx_IP_Feed_Network_Specifications_5.4p_Effective_on_December_07_2026.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L871: is fixed 0 (does not mean to delete).
- Evidence L4706: 2. Transmission of specific files (Fixed Filecode)
- Evidence L4708: Download Operation” using the fixed Filecode. (see Appendix 3 for specific file

### 096. TPEx IP Feed Network Specifications(5.4o)(Effective on June 15, 2026)

- Source: `assets/source-files/096_market-data_TPEx_IP_Feed_Network_Specifications_5.4o_Effective_on_June_15_2026.pdf`
- Effective/update label: 115.03.25
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L844: is fixed 0 (does not mean to delete).
- Evidence L4685: 2. Transmission of specific files (Fixed Filecode)
- Evidence L4687: Download Operation” using the fixed Filecode. (see Appendix 3 for specific file

### 097. 櫃檯買賣IP行情網路簡介

- Source: `assets/source-files/097_market-data_櫃檯買賣IP行情網路簡介.pdf`
- Effective/update label: 108.01.14
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L114: 註：L01、L02、Q01、F11 等訊息格式請參照本中心公告之櫃檯買賣 IP 行情網路規格書
- Evidence L155: 註：數字型態欄位一律右靠左補 0
- Evidence L187: 「88」:櫃檯買賣 IP 行情網路

### 098. 全天候交易測試申請及異動程序

- Source: `assets/source-files/098_integration_全天候交易測試申請及異動程序.docx`
- Effective/update label: 106.11.24
- Official entry: https://dsp.tpex.org.tw/web/system/integration.php
- Evidence L220: 註二：平日下午測試環境開放時間為每一營業日下午3點至6點。
- Evidence L221: 註三：全天候測試環境開放時間為每日(含例假日)上午7點至下午11點。
- Evidence L226: (一)、Target ID：SM01-債券SM02-衍生性交易SM03-興櫃 (櫃買中心之FIX ID)

### 099. 交易暨行情傳輸網路線路申請及異動程序

- Source: `assets/source-files/099_integration_交易暨行情傳輸網路線路申請及異動程序.doc`
- Effective/update label: 109.02.03
- Official entry: https://dsp.tpex.org.tw/web/system/integration.php
- Evidence L46: 註一『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000001.docx" 證券期貨周邊單位資訊整合案－網路整合交易線路申請表單』
- Evidence L47: 『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000002.docx" 證券期貨周邊單位資訊整合案－網路整合行情資訊線路申請表單』
- Evidence L83: 註五『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000001.docx" 證券期貨周邊單位資訊整合案－網路整合交易線路申請表單』

### 100. 證券櫃檯買賣中心核心系統資訊架構標準

- Source: `assets/source-files/100_promotion_證券櫃檯買賣中心核心系統資訊架構標準.docx`
- Effective/update label: 108.11.22
- Official entry: https://dsp.tpex.org.tw/web/system/promotion.php
- Evidence L71: FIX 4.4、TMP電文格式
- Evidence L74: FAST1.1、TMP電文格式
- Evidence L9: - SHA256: c651c9a20cf89a7ef7245ab3f3091c69268b79cb3302a58423350c05fa95f859
