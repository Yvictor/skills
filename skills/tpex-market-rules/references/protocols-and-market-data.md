# Protocols And Market Data

FIX、主機連線、成交回報、行情 feed、線路與測試。業務規則、應用訊息與傳輸拓樸是不同層次。

## Scope and source routes

### 004. FIX4.4電文規範作業手冊.docx

Source: `assets/source-files/004_regular-stock_FIX4.4電文規範作業手冊.docx`; text: `assets/extracted-text/004_FIX4.4電文規範作業手冊.txt`; date: 2025-05-15.

- L215: FIX訊息中所有的欄位都必需以分隔符號區分開來。採用ASCII “SOH”(字碼為0x01，本規範中表示為<SOH>)用來做為分隔符號，所有的訊息都會由“8=FIX.4.4<SOH>”開始，最後結束則是“10=nnn<SOH>”，nnn是CheckSum計算出來的結果。
- L218: 8=FIX.4.4<SOH>9=80<SOH>35=A<SOH>49=T1020X2<SOH>56=XTAI<SOH>34=1<SOH>52=20150213-10:22:13.301<SOH>98=0<SOH>108=10<SOH>95=5<SOH>96=57194<SOH>10=086<SOH>

### 005. TPEx主機連線作業手冊

Source: `assets/source-files/005_regular-stock_TPEx主機連線作業手冊.doc`; text: `assets/extracted-text/005_TPEx主機連線作業手冊.txt`; date: 2026-03-17.

- L40: 新增B38查詢作業類別03：FIX PVC配置查詢
- L41: 04：FIX 版本別查詢

### 007. 當日全量備援電腦作業說明.docx

Source: `assets/source-files/007_regular-stock_當日全量備援電腦作業說明.docx`; text: `assets/extracted-text/007_當日全量備援電腦作業說明.txt`; date: 2026-03-17.

- L91: １、採用證券交易資訊網路者:
- L115: ２、備援中心啟動後將提供相關資訊供證券商進行資料同步確認，共有三個檔案分別為:【證商PVC LAST ORDER檔】(T38)、【證券商成交回報末筆資料檔】(T39) 、【備援重啟後傳送FIX斷線前委託單檔】(T90)，訊息格式於第肆章中詳細說明。

### 022. 上櫃股票證券行情資料檔格式.docx

Source: `assets/source-files/022_regular-stock_上櫃股票證券行情資料檔格式.docx`; text: `assets/extracted-text/022_上櫃股票證券行情資料檔格式.txt`; date: 2026-06-05.

- L167: 註二：格式二為總成交值資訊，證券代號為“999901”，說明如下：
- L168: • “999901”：上櫃股票之總成交資訊。

### 023. C10-C80證券商營業額統計檔

Source: `assets/source-files/023_regular-stock_C10-C80證券商營業額統計檔.doc`; text: `assets/extracted-text/023_C10-C80證券商營業額統計檔.txt`; date: 109.07.21.

- L57: 每日下午鉅額(逐筆及配對)交易結束後，約PM 5:10由櫃買中心主動傳送。
- L59: 資料格式內容請參考(C10: 證商營業額統計檔)格式。

### 026. T32_外幣計價暨非千股有價證券資料檔.docx

Source: `assets/source-files/026_regular-stock_T32_外幣計價暨非千股有價證券資料檔.docx`; text: `assets/extracted-text/026_T32_外幣計價暨非千股有價證券資料檔.txt`; date: 109.07.21.

- L14: 22.檔案名稱︰外幣計價暨非千股(受益權單位)交易單位有價證券資料檔
- L15: 檔案長度︰ 50 檔案代號︰T32

### 028. CARCAS櫃買指數行情單.docx

Source: `assets/source-files/028_regular-stock_CARCAS櫃買指數行情單.docx`; text: `assets/extracted-text/028_CARCAS櫃買指數行情單.txt`; date: 2026-06-05.

- L15: (一) 指數行情單 頁次 ：_1_- 1
- L16: 檔案結構：U 檔案長度：120 檔案代號：CAR

### 033. N01(BN1)-興櫃股票基本資料檔(20151019).doc

Source: `assets/source-files/033_regular-stock_N01_BN1_-興櫃股票基本資料檔_20151019.doc`; text: `assets/extracted-text/033_N01_BN1_-興櫃股票基本資料檔_20151019.txt`; date: 104.08.06.

- L16: 檔案名稱 : 中文名稱 : 興櫃股票基本資料檔(N01)
- L9: - SHA256: e8de158bdae3d4f2cb84359f576fa05e396d19caf3006d85d89bc5fe0204fabb

### 040. 第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc

Source: `assets/source-files/040_regular-stock_第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc`; text: `assets/extracted-text/040_第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.txt`; date: 99.08.31.

- L30: 配合「交易系統欄位擴編案」，修改「成交回報資料(R7)」委託書編號可為文數字。(實施日期：99/06/28)
- L153: 2.MTHQTY ：[成交數量]，八位數字，表示：

### 043. OTC當日全量備援電腦作業說明v11

Source: `assets/source-files/043_regular-stock_OTC當日全量備援電腦作業說明v11.doc`; text: `assets/extracted-text/043_OTC當日全量備援電腦作業說明v11.txt`; date: 91.10.01.

- L66: 作業系統: GUARDIAN D45.00，與主中心版本相同。
- L87: １、採用證券交易資訊網路者:

### 089. 上櫃股票IP行情網路規格書(V.12.19 TCPIP)(115年12月07日生效)

Source: `assets/source-files/089_market-data_上櫃股票IP行情網路規格書_V.12.19_TCPIP_115年12月07日生效.pdf`; text: `assets/extracted-text/089_上櫃股票IP行情網路規格書_V.12.19_TCPIP_115年12月07日生效.txt`; date: 115.06.09.

- L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- L86: 2、 新增格式十二：新編櫃買指數資料

### 090. 上櫃股票IP行情網路規格書(V.12.18 TCPIP)(115年05月18日生效)

Source: `assets/source-files/090_market-data_上櫃股票IP行情網路規格書_V.12.18_TCPIP_115年05月18日生效.pdf`; text: `assets/extracted-text/090_上櫃股票IP行情網路規格書_V.12.18_TCPIP_115年05月18日生效.txt`; date: 115.05.06.

- L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- L86: 2、 新增格式十二：新編櫃買指數資料

### 091. 櫃檯買賣IP行情網路規格書(5.4p版)(115年12月07日生效)

Source: `assets/source-files/091_market-data_櫃檯買賣IP行情網路規格書_5.4p版_115年12月07日生效.pdf`; text: `assets/extracted-text/091_櫃檯買賣IP行情網路規格書_5.4p版_115年12月07日生效.txt`; date: 115.06.09.

- L39: 格式一 : 參考價 ................................................. 12
- L40: 格式二 : 債券等殖成交資訊 ....................................... 13

### 092. 櫃檯買賣IP行情網路規格書(5.4o版)(115年06月15日生效)

Source: `assets/source-files/092_market-data_櫃檯買賣IP行情網路規格書_5.4o版_115年06月15日生效.pdf`; text: `assets/extracted-text/092_櫃檯買賣IP行情網路規格書_5.4o版_115年06月15日生效.txt`; date: 115.03.25.

- L39: 格式一 : 參考價 ................................................. 12
- L40: 格式二 : 債券等殖成交資訊 ....................................... 13

### 093. Main Board Stock IP Feed Specification (V.12.19 TCPIP)(Effective on December 07, 2026)

Source: `assets/source-files/093_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.19_TCPIP_Effective_on_December_07_2026.pdf`; text: `assets/extracted-text/093_Main_Board_Stock_IP_Feed_Specification_V.12.19_TCPIP_Effective_on_December_07_2026.txt`; date: 115.06.09.

- L655: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 36
- L656: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 38

### 094. Main Board Stock IP Feed Specification (V.12.18 TCPIP)(Effective on May 18, 2026)

Source: `assets/source-files/094_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.18_TCPIP_Effective_on_May_18_2026.pdf`; text: `assets/extracted-text/094_Main_Board_Stock_IP_Feed_Specification_V.12.18_TCPIP_Effective_on_May_18_2026.txt`; date: 115.05.06.

- L631: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 35
- L632: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 37

### 095. TPEx IP Feed Network Specifications(5.4p)(Effective on December 07, 2026)

Source: `assets/source-files/095_market-data_TPEx_IP_Feed_Network_Specifications_5.4p_Effective_on_December_07_2026.pdf`; text: `assets/extracted-text/095_TPEx_IP_Feed_Network_Specifications_5.4p_Effective_on_December_07_2026.txt`; date: 115.06.09.

- L871: is fixed 0 (does not mean to delete).
- L4706: 2. Transmission of specific files (Fixed Filecode)

### 096. TPEx IP Feed Network Specifications(5.4o)(Effective on June 15, 2026)

Source: `assets/source-files/096_market-data_TPEx_IP_Feed_Network_Specifications_5.4o_Effective_on_June_15_2026.pdf`; text: `assets/extracted-text/096_TPEx_IP_Feed_Network_Specifications_5.4o_Effective_on_June_15_2026.txt`; date: 115.03.25.

- L844: is fixed 0 (does not mean to delete).
- L4685: 2. Transmission of specific files (Fixed Filecode)

### 097. 櫃檯買賣IP行情網路簡介

Source: `assets/source-files/097_market-data_櫃檯買賣IP行情網路簡介.pdf`; text: `assets/extracted-text/097_櫃檯買賣IP行情網路簡介.txt`; date: 108.01.14.

- L114: 註：L01、L02、Q01、F11 等訊息格式請參照本中心公告之櫃檯買賣 IP 行情網路規格書
- L155: 註：數字型態欄位一律右靠左補 0

### 098. 全天候交易測試申請及異動程序

Source: `assets/source-files/098_integration_全天候交易測試申請及異動程序.docx`; text: `assets/extracted-text/098_全天候交易測試申請及異動程序.txt`; date: 106.11.24.

- L220: 註二：平日下午測試環境開放時間為每一營業日下午3點至6點。
- L221: 註三：全天候測試環境開放時間為每日(含例假日)上午7點至下午11點。

### 099. 交易暨行情傳輸網路線路申請及異動程序

Source: `assets/source-files/099_integration_交易暨行情傳輸網路線路申請及異動程序.doc`; text: `assets/extracted-text/099_交易暨行情傳輸網路線路申請及異動程序.txt`; date: 109.02.03.

- L46: 註一『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000001.docx" 證券期貨周邊單位資訊整合案－網路整合交易線路申請表單』
- L47: 『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000002.docx" 證券期貨周邊單位資訊整合案－網路整合行情資訊線路申請表單』

### 100. 證券櫃檯買賣中心核心系統資訊架構標準

Source: `assets/source-files/100_promotion_證券櫃檯買賣中心核心系統資訊架構標準.docx`; text: `assets/extracted-text/100_證券櫃檯買賣中心核心系統資訊架構標準.txt`; date: 108.11.22.

- L71: FIX 4.4、TMP電文格式
- L74: FAST1.1、TMP電文格式
