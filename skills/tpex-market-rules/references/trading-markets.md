# Trading Markets

上櫃等價、盤中/盤後零股、盤後定價、鉅額、定期定額與 ETF RFQ。先確認交易板別與交易機制，再查委託、回報及檔案。

## Scope and source routes

### 001. 上櫃股票-等價交易電腦作業手冊.docx

Source: `assets/source-files/001_regular-stock_上櫃股票-等價交易電腦作業手冊.docx`; text: `assets/extracted-text/001_上櫃股票-等價交易電腦作業手冊.txt`; date: 2026-03-17.

- L36: 因ETF樣本調整日盤中停止交易作業，新增Status Code:45
- L86: • 新增錯誤代碼”50”，代表該筆委託已無剩餘委託量。 上線日期：103/12/29

### 002. 自營商營業處所議價電腦作業手冊.docx

Source: `assets/source-files/002_regular-stock_自營商營業處所議價電腦作業手冊.docx`; text: `assets/extracted-text/002_自營商營業處所議價電腦作業手冊.txt`; date: 2023-09-15.

- L132: │ 15:00 │7.買賣申報查詢 │
- L1216: FUNCTION-CODE 04 : 查詢第一筆成交行情訊息

### 003. 上櫃股票-盤中零股交易電腦作業手冊

Source: `assets/source-files/003_regular-stock_上櫃股票-盤中零股交易電腦作業手冊.doc`; text: `assets/extracted-text/003_上櫃股票-盤中零股交易電腦作業手冊.txt`; date: 2025-05-15.

- L116: =31,32委託正確，但需注意委內容已被變更
- L277: QUANTITY ︰不滿一交易單位者稱為零股，每筆委託仍維持最多為999股 (證券自營商亦適用)，必須大於0，且須小於一交易單位【例如：如一交易單位為200股，以小於或等於199股為零股，但每筆委託股數須小於或等於199股；如一交易單位為2000股，以小於或等於1999股為零股，但每筆零股委託最多為999股】。減量委託時，此欄位為欲減少數量。

### 008. 零股交易電腦作業手冊.doc

Source: `assets/source-files/008_regular-stock_零股交易電腦作業手冊.doc`; text: `assets/extracted-text/008_零股交易電腦作業手冊.txt`; date: 108.07.31.

- L30: 新增 1)錯誤訊息代碼：35
- L38: 1.修改「零股價格資料檔」(FILE-CODE：O40) 中「最近成交日期」欄位數值。

### 009. 盤後定價交易電腦作業手冊.doc

Source: `assets/source-files/009_regular-stock_盤後定價交易電腦作業手冊.doc`; text: `assets/extracted-text/009_盤後定價交易電腦作業手冊.txt`; date: 108.07.31.

- L32: 配合「盤中暫停/恢復交易案」，新增錯誤代碼”43”，代表該股票已暫停交易，不允許委託輸入作業。 (預定實施日期：100/08/01)
- L47: 委託輸入(P010)與回報(P020)訊息格式比照等價交易及零股交易格式：

### 015. 上櫃股票-鉅額逐筆交易電腦作業手冊.doc

Source: `assets/source-files/015_regular-stock_上櫃股票-鉅額逐筆交易電腦作業手冊.doc`; text: `assets/extracted-text/015_上櫃股票-鉅額逐筆交易電腦作業手冊.txt`; date: 107.10.19.

- L54: 逐筆交易時間調整為09:00~17:00
- L66: 將檔案L01可查詢時間與檔案L00可查詢時間提早至07:30。

### 017. 上櫃股票_現股當日沖銷交易電腦作業手冊.docx

Source: `assets/source-files/017_regular-stock_上櫃股票_現股當日沖銷交易電腦作業手冊.docx`; text: `assets/extracted-text/017_上櫃股票_現股當日沖銷交易電腦作業手冊.txt`; date: 109.10.14.

- L82: • 價格欄位修改：BC8、BC9、BCB、BCC。
- L83: • 金額欄位修改：BC8、BC9、BCA、BCD、BCI。

### 024. C76鉅額成交彙總表.docx

Source: `assets/source-files/024_regular-stock_C76鉅額成交彙總表.docx`; text: `assets/extracted-text/024_C76鉅額成交彙總表.txt`; date: 109.07.21.

- L15: 檔案結構︰U 檔案長度︰210 檔案代號︰C76 頁次：2-1
- L100: (1)本資料屬於鉅額交易(T+2日交割)成交資料。

### 025. C77鉅額買賣明細表檔.docx

Source: `assets/source-files/025_regular-stock_C77鉅額買賣明細表檔.docx`; text: `assets/extracted-text/025_C77鉅額買賣明細表檔.txt`; date: 109.07.21.

- L15: 檔案結構︰U 檔案長度︰80 檔案代號︰C77 頁次：1
- L76: (1)本資料屬於鉅額交易(T+2日交割)成交明細資料。

### 027. T89 證券緊急變更交易資訊檔.docx

Source: `assets/source-files/027_regular-stock_T89_證券緊急變更交易資訊檔.docx`; text: `assets/extracted-text/027_T89_證券緊急變更交易資訊檔.txt`; date: 112.06.06.

- L15: 證券緊急變更交易資訊檔 頁次 ：1- 1
- L16: 檔案結構：U 檔案長度：20 檔案代號：T89

### 031. T46上櫃財務重點專區資料.docx

Source: `assets/source-files/031_regular-stock_T46上櫃財務重點專區資料.docx`; text: `assets/extracted-text/031_T46上櫃財務重點專區資料.txt`; date: 107.10.19.

- L15: 檔案結構：U 檔案長度：230 檔案代號：T46
- L36: (1) 自 96/08/13 起，本作業每日早上8:30 交易所主動傳送。

### 032. T48除權息及上下櫃資訊檔.docx

Source: `assets/source-files/032_regular-stock_T48除權息及上下櫃資訊檔.docx`; text: `assets/extracted-text/032_T48除權息及上下櫃資訊檔.txt`; date: 107.10.19.

- L15: 檔案結構：U 檔案長度：260 檔案代號：T48
- L102: (1)本檔案於生效日期當日開盤前傳送給所有證券商。本檔案第一筆記錄僅記載生效日期欄位，其餘欄位為零(numeric欄位)或空白(character欄位)，當生效日期無任何相關資料時，本檔案僅記錄第一筆生效日期記錄。

### 034. T47授信機構所需停止過戶等資訊彙總表使用同意書

Source: `assets/source-files/034_regular-stock_T47授信機構所需停止過戶等資訊彙總表使用同意書.doc`; text: `assets/extracted-text/034_T47授信機構所需停止過戶等資訊彙總表使用同意書.txt`; date: 96.11.27.

- L9: - SHA256: 45179a241621c605e25760fa4ec2f18f45c494df79473591665bef0ee64db264
- L18: 該資訊係彙整各上櫃公司申報之內容而成，故正確性悉依各上櫃公司之申報為準，財團法人中華民國證券櫃檯買賣中心僅提供資訊平臺，若因任何不正確資訊造成之損害，均與財團法人中華民國證券櫃檯買賣中心無關，財團法人中華民國證券櫃檯買賣中心不負任何法律責任。

### 037. 上櫃股票-鉅額配對交易電腦作業手冊.doc

Source: `assets/source-files/037_regular-stock_上櫃股票-鉅額配對交易電腦作業手冊.doc`; text: `assets/extracted-text/037_上櫃股票-鉅額配對交易電腦作業手冊.txt`; date: 107.04.12.

- L58: 調整配對鉅額交易時間為08:00~08:30、09:00~17:00
- L71: 原有控管方式：賣方確認申報L52(L56)時檢核。

### 086. UserGuide.pdf

Source: `assets/source-files/086_etf-rfq_UserGuide.pdf`; text: `assets/extracted-text/086_UserGuide.txt`; date: not stated.

- L85: 二、功能說明 :1. 使用者登入分兩階段登入：a. 第一階段帳號/密碼驗證：輸入使用者帳號及密碼，驗證成功後則透過SMS或EMAIL即時系統發送OPT驗證碼。b. 第二階段OPT驗證：輸入系統發送的驗證碼，驗證成功後方可登入至首頁畫面。2. 若輸入5次錯誤密碼會鎖住帳號禁止登入，待15分鐘後便可重新登入。
- L220: 絕」2 「序號」之規則 1. 依回應順序編排號碼( 共六碼 ) 。e.g.0001之詢價單詢價對象為全市場，第一回應者為甲證券，則此筆單號為000101，第二回應者為丁證券，則此筆單號為0001022. 詢價序號的排序方式：網頁重新整理時，按照詢價單序號之前四碼排序。3 詢價單計時時間 計時時間為「5分鐘」，詢價單送出後，開始計時5分鐘，5分鐘內無回應，系統自動取消該筆詢價單。

### 087. ETFRFQLoginDoc.pdf

Source: `assets/source-files/087_etf-rfq_ETFRFQLoginDoc.pdf`; text: `assets/extracted-text/087_ETFRFQLoginDoc.txt`; date: not stated.

- L43: 註二：驗證碼輸入錯誤，重新輸入接收到的驗證碼即可
- L9: - SHA256: 5d93a20617ba82d98de066fb9bc08e0455f5b0a8a4263ce2fc85793cd1cf7a86

### 088. 測試環境使用申請表.doc

Source: `assets/source-files/088_etf-rfq_測試環境使用申請表.doc`; text: `assets/extracted-text/088_測試環境使用申請表.txt`; date: 2025-04-28.

- L46: 衍生性商品交易資訊儲存庫(TR) ：請填寫7碼「機構代號」。
- L49: 興櫃股票(含黃金、開放式基金)改帳作業平台：請填寫4碼「券商代號」。
