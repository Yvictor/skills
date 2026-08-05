# TPEx Market-Data Format Cards

The corpus retains Chinese and English specifications and multiple effective versions. Select by deployment date; use language pairs as cross-checks, not as permission to merge versions.

## Version-selection checklist

- Identify main-board stock feed versus broader TPEx feed.
- Pin language, version label, publication/update date, and effective date.
- Verify transport, channel, sequence, data type, scaling, code table, and recovery behavior in the selected source.
- Test the future version before its effective date and retain the old decoder until cutover is complete.

## Official specification cards

### 089. 上櫃股票IP行情網路規格書(V.12.19 TCPIP)(115年12月07日生效)

- Source: `assets/source-files/089_market-data_上櫃股票IP行情網路規格書_V.12.19_TCPIP_115年12月07日生效.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- Evidence L86: 2、 新增格式十二：新編櫃買指數資料
- Evidence L127: 上櫃產業類別增加「32：文化創意業」 ，調整格式三傳輸
- Evidence L189: 1.修訂格式十二：新編櫃買指數資料。
- Evidence L253: 3. 新增「附錄五：行情線路傳輸設定一覽表」。

### 090. 上櫃股票IP行情網路規格書(V.12.18 TCPIP)(115年05月18日生效)

- Source: `assets/source-files/090_market-data_上櫃股票IP行情網路規格書_V.12.18_TCPIP_115年05月18日生效.pdf`
- Effective/update label: 115.05.06
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- Evidence L86: 2、 新增格式十二：新編櫃買指數資料
- Evidence L127: 上櫃產業類別增加「32：文化創意業」 ，調整格式三傳輸
- Evidence L189: 1.修訂格式十二：新編櫃買指數資料。
- Evidence L253: 3. 新增「附錄五：行情線路傳輸設定一覽表」。

### 091. 櫃檯買賣IP行情網路規格書(5.4p版)(115年12月07日生效)

- Source: `assets/source-files/091_market-data_櫃檯買賣IP行情網路規格書_5.4p版_115年12月07日生效.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L39: 格式一 : 參考價 ................................................. 12
- Evidence L40: 格式二 : 債券等殖成交資訊 ....................................... 13
- Evidence L41: 格式三 : 五分鐘行情 ............................................. 14
- Evidence L42: 格式四 : 收盤行情 ............................................... 15
- Evidence L43: 格式五 : 全體市場統計國內公債，新台幣 ........................... 16

### 092. 櫃檯買賣IP行情網路規格書(5.4o版)(115年06月15日生效)

- Source: `assets/source-files/092_market-data_櫃檯買賣IP行情網路規格書_5.4o版_115年06月15日生效.pdf`
- Effective/update label: 115.03.25
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L39: 格式一 : 參考價 ................................................. 12
- Evidence L40: 格式二 : 債券等殖成交資訊 ....................................... 13
- Evidence L41: 格式三 : 五分鐘行情 ............................................. 15
- Evidence L42: 格式四 : 收盤行情 ............................................... 16
- Evidence L43: 格式五 : 全體市場統計國內公債，新台幣 ........................... 17

### 093. Main Board Stock IP Feed Specification (V.12.19 TCPIP)(Effective on December 07, 2026)

- Source: `assets/source-files/093_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.19_TCPIP_Effective_on_December_07_2026.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L655: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 36
- Evidence L656: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 38
- Evidence L657: Format 9: Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks .............................................................. 40
- Evidence L658: Format 10: Trading Order Statistics Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks ....................... 42
- Evidence L779: Length (RL): Fixed length 114 bytes

### 094. Main Board Stock IP Feed Specification (V.12.18 TCPIP)(Effective on May 18, 2026)

- Source: `assets/source-files/094_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.18_TCPIP_Effective_on_May_18_2026.pdf`
- Effective/update label: 115.05.06
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L631: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 35
- Evidence L632: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 37
- Evidence L633: Format 9: Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks .............................................................. 39
- Evidence L634: Format 10: Trading Order Statistics Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks ....................... 41
- Evidence L750: Length (RL): Fixed length 114 bytes

### 095. TPEx IP Feed Network Specifications(5.4p)(Effective on December 07, 2026)

- Source: `assets/source-files/095_market-data_TPEx_IP_Feed_Network_Specifications_5.4p_Effective_on_December_07_2026.pdf`
- Effective/update label: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L871: is fixed 0 (does not mean to delete).
- Evidence L4706: 2. Transmission of specific files (Fixed Filecode)
- Evidence L4708: Download Operation” using the fixed Filecode. (see Appendix 3 for specific file
- Evidence L733: System Name: “Electronic Bond Trading System (EBTS)” and “Fixed Income Securities
- Evidence L9: - SHA256: 6d04ca710e3306f055e89be46324c0bf81947eb3db429ceefc2d57c71d45a59d

### 096. TPEx IP Feed Network Specifications(5.4o)(Effective on June 15, 2026)

- Source: `assets/source-files/096_market-data_TPEx_IP_Feed_Network_Specifications_5.4o_Effective_on_June_15_2026.pdf`
- Effective/update label: 115.03.25
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L844: is fixed 0 (does not mean to delete).
- Evidence L4685: 2. Transmission of specific files (Fixed Filecode)
- Evidence L4687: Download Operation” using the fixed Filecode. (see Appendix 3 for specific file
- Evidence L706: System Name: “Electronic Bond Trading System (EBTS)” and “Fixed Income Securities
- Evidence L9: - SHA256: a924379ac485d3fbb2d371b188891eb79e4ff8c213e47ded4ae523f1710ef020

### 097. 櫃檯買賣IP行情網路簡介

- Source: `assets/source-files/097_market-data_櫃檯買賣IP行情網路簡介.pdf`
- Effective/update label: 108.01.14
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Evidence L114: 註：L01、L02、Q01、F11 等訊息格式請參照本中心公告之櫃檯買賣 IP 行情網路規格書
- Evidence L155: 註：數字型態欄位一律右靠左補 0
- Evidence L187: 「88」:櫃檯買賣 IP 行情網路
- Evidence L36: 1.電腦議價部分(含比對交易)
- Evidence L130: 依據 Q02 下傳之傳檔代號 ， 在依序取得回補檔案 ， 再利用本
