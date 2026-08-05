# TAIFEX Market-Data Format Cards

Pin aggregate, tick-by-tick, S-variant, and customized-product specifications independently. The attachment update date is not necessarily the production cutover date.

## Decoder checklist

- Product/feed family, version and session are explicit.
- Transport, packet/message header, sequence, data type, numeric scaling and code tables come from one selected version.
- Gap recovery, duplicates, reset, failover and test vectors are covered.

## Official feed sources

### 006. 115上半年行情測試資料檔 — 2026上半年新制行情測試資料檔 Test market data for 2026H1.pdf

- Source: `assets/source-files/006_technical_115上半年行情測試資料檔_2026上半年新制行情測試資料檔_Test_market_data_for_2026H1.pdf`
- Updated: 2026-06-04
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=70
- Evidence L21: ⽇盤共有 11 個檔案，夜盤共有 8 個檔案 (There are a total of 11 files in the regular session data, and 8 files in the after-hours session data):
- Evidence L25: Future512k_long.log.gzFutures market data(symbol format linked with TWSE stock ID) 期貨⼀般⾏情測試資料 ( ⻑格式 )
- Evidence L26: Future512k_bt.log.gzFutures market data for block trade 期貨鉅額交易⾏情測試資料
- Evidence L29: flx_Future512k.log.gzFutures market data for flex(regular session only) 期貨 FLEX 交易⾏情測試資料 ( 僅於⽇盤檔案提供 )
- Evidence L30: flx_Future512k_bt.log.gzFutures market data for flex block trade(regular session only)期貨鉅額 FLEX 交易⾏情測試資料 ( 僅於⽇盤檔案
- Evidence L33: Option512k_long.log.gzOptions market data(symbol format linked with TWSE stock ID) 選擇權⼀般⾏情測試資料 ( ⻑格式 )

### 008. 期交所資訊傳輸手冊 — 資訊傳輸作業手冊(V2.31.0)

- Source: `assets/source-files/008_technical_期交所資訊傳輸手冊_資訊傳輸作業手冊_V2.31.0.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=66
- Evidence L130: 至少 10M 乙太網路傳輸 wan port 之路由器(ex:Cisco 1941 or higher) 與「寬頻行情
- Evidence L188: I011、I120、I130 等參考資料，一般交易時段因應流程群組 6 開盤時間 8:00，傳輸
- Evidence L189: 時間提前至每日 6:45 開始 ，並於 8:30 結束傳輸；盤後交易時段傳送時間將從 14:40
- Evidence L191: I010、I012 一般交易時段因應流程群組 6 開盤時間 8:00，傳輸時間提前至每日 6:45
- Evidence L192: 開始 ，並於 8:30 結束傳輸， 盤後交易時段傳送時間將從14:40 開始傳送至收盤為止。
- Evidence L205: 2. 訊息格式與內容: 訊息代號 I010。

### 009. 期交所資訊傳輸手冊 — 資訊傳輸作業手冊(V2.31.0S)

- Source: `assets/source-files/009_technical_期交所資訊傳輸手冊_資訊傳輸作業手冊_V2.31.0S.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=66
- Evidence L127: 至少 10M 乙太網路傳輸 wan port 之路由器(ex:Cisco 1941 or higher) 與「寬頻行情
- Evidence L183: I011、I120、I130 等參考資料，一般交易時段因應流程群組 6 開盤時間 8:00，傳
- Evidence L184: 輸時間提前至每日 6:45 開始，並於 8:30 結束傳輸；盤後交易時段傳送時間將從
- Evidence L186: I010 、I012 一般交易時段因應流程群組 6 開盤時間 8:00，傳輸時間提前至每日
- Evidence L187: 6:45 開始，並於 8:30 結束傳輸，盤後交易時段傳送時間將從 14:40 開始傳送至收
- Evidence L200: 2. 訊息格式與內容: 訊息代號 I010。

### 010. 期交所逐筆行情資訊傳輸手冊 — 逐筆行情資訊傳輸作業手冊(V1.11.0)

- Source: `assets/source-files/010_technical_期交所逐筆行情資訊傳輸手冊_逐筆行情資訊傳輸作業手冊_V1.11.0.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=67
- Evidence L106: 三、 訊息回補機制之訊息格式定義： ......................................... 107
- Evidence L318: 乙太網路傳輸 wan port 之路由器(ex:Cisco 2911 or higher)與「寬頻行情資訊傳輸網
- Evidence L451: I130 與 I010、I012 一般交易時段因應流程群組(FLOW GROUP: 6)開盤時間，傳輸時
- Evidence L452: 間約每日 6:45，並輪播至收盤為止；盤後交易時段傳送時間約 14:40，並輪播至收盤
- Evidence L615: 逐筆行情資訊傳輸訊息序號區分如下 2 種層級：
- Evidence L767: PROD-ID：為傳輸複式商品代碼，將 PROD-ID 欄位長度設定為 20 bytes。

### 011. 期交所資訊傳輸手冊(客製化商品) — 資訊傳輸作業手冊(客製化商品)(V1.0.2)

- Source: `assets/source-files/011_technical_期交所資訊傳輸手冊_客製化商品_資訊傳輸作業手冊_客製化商品_V1.0.2.pdf`
- Updated: 2026-01-21
- Official entry: https://www.taifex.com.tw/cht/8/techDocsDetails?idx=68
- Evidence L144: X010、X011、X012 一般交易時段傳輸時間每日 6：45 開始，並於 8：30 結束傳
- Evidence L150: 2.訊息格式與內容: 訊息代號 X000。
- Evidence L158: 2. 訊息格式與內容: 訊息代號 X010。
- Evidence L164: 3. 簽約資訊公司、期貨商(結算會員)應處理事項：
- Evidence L170: 1.訊息發生情況：盤前揭示，每一輪訊息間隔 60 秒，所有契約全部揭示。
- Evidence L171: 2.訊息格式與內容: 訊息代號 X011。
