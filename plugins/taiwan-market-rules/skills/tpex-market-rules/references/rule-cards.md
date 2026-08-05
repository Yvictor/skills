# TPEx Rule and Format Cards

These are retrieval cards, not independent legal rules. Each card preserves its owning system, version label, official source, and verbatim text anchors.

## 001. 上櫃股票-等價交易電腦作業手冊.docx

- System/category: `regular-stock`
- Updated/effective: 2026-03-17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/001_regular-stock_上櫃股票-等價交易電腦作業手冊.docx`
- Searchable text: `assets/extracted-text/001_上櫃股票-等價交易電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L36: 因ETF樣本調整日盤中停止交易作業，新增Status Code:45
- Evidence L86: • 新增錯誤代碼”50”，代表該筆委託已無剩餘委託量。 上線日期：103/12/29
- Evidence L119: 修改T30檔案格式中表二「證券種類及產業類別 代碼對照表」，增加期權策略型指數投資證券ETN證券代號定義。 (實施日期：民國111年4月25日)

## 002. 自營商營業處所議價電腦作業手冊.docx

- System/category: `regular-stock`
- Updated/effective: 2023-09-15
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/002_regular-stock_自營商營業處所議價電腦作業手冊.docx`
- Searchable text: `assets/extracted-text/002_自營商營業處所議價電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L132: │ 15:00 │7.買賣申報查詢 │
- Evidence L1216: FUNCTION-CODE 04 : 查詢第一筆成交行情訊息
- Evidence L1217: 08 : 查詢次一筆成交行情訊息

## 003. 上櫃股票-盤中零股交易電腦作業手冊

- System/category: `regular-stock`
- Updated/effective: 2025-05-15
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/003_regular-stock_上櫃股票-盤中零股交易電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/003_上櫃股票-盤中零股交易電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L116: =31,32委託正確，但需注意委內容已被變更
- Evidence L277: QUANTITY ︰不滿一交易單位者稱為零股，每筆委託仍維持最多為999股 (證券自營商亦適用)，必須大於0，且須小於一交易單位【例如：如一交易單位為200股，以小於或等於199股為零股，但每筆委託股數須小於或等於199股；如一交易單位為2000股，以小於或等於1999股為零股，但每筆零股委託最多為999股】。減量委託時，此欄位為欲減少數量。
- Evidence L281: PRICE-TYPE ：請註明委託方式為2 –限價。

## 004. FIX4.4電文規範作業手冊.docx

- System/category: `regular-stock`
- Updated/effective: 2025-05-15
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/004_regular-stock_FIX4.4電文規範作業手冊.docx`
- Searchable text: `assets/extracted-text/004_FIX4.4電文規範作業手冊.txt`
- Route: `protocols-and-market-data.md`

- Evidence L215: FIX訊息中所有的欄位都必需以分隔符號區分開來。採用ASCII “SOH”(字碼為0x01，本規範中表示為<SOH>)用來做為分隔符號，所有的訊息都會由“8=FIX.4.4<SOH>”開始，最後結束則是“10=nnn<SOH>”，nnn是CheckSum計算出來的結果。
- Evidence L218: 8=FIX.4.4<SOH>9=80<SOH>35=A<SOH>49=T1020X2<SOH>56=XTAI<SOH>34=1<SOH>52=20150213-10:22:13.301<SOH>98=0<SOH>108=10<SOH>95=5<SOH>96=57194<SOH>10=086<SOH>
- Evidence L376: 本章節說明證券商傳送訊息至櫃買中心後，預期各項回覆訊息的流程說明。在委託回報/成交回報(Execution Report)中，需依欄位ExecType(150)表示此次回報的目的，欄位值說明如下：

## 005. TPEx主機連線作業手冊

- System/category: `regular-stock`
- Updated/effective: 2026-03-17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/005_regular-stock_TPEx主機連線作業手冊.doc`
- Searchable text: `assets/extracted-text/005_TPEx主機連線作業手冊.txt`
- Route: `protocols-and-market-data.md`

- Evidence L40: 新增B38查詢作業類別03：FIX PVC配置查詢
- Evidence L41: 04：FIX 版本別查詢
- Evidence L42: 新增B37申報作業類別03：FIX PVC密碼申報

## 006. 上櫃股票-信用交易電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 110.05.17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/006_regular-stock_上櫃股票-信用交易電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/006_上櫃股票-信用交易電腦作業手冊.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L41: 業，本項申報作業改為每日例行作業，並修改「自有證券餘額檔申報作業(C91)」說明。(實施日期：99/05/17)
- Evidence L61: 1、修改「信用交易餘額彙總檔(T40)」檔案內容及相關說明 (實施日期：100/07/11)
- Evidence L81: 6、新增錯誤訊息代碼(CZ、D0、、、DB)及相關說明。 (實施日期：100/11/28)

## 007. 當日全量備援電腦作業說明.docx

- System/category: `regular-stock`
- Updated/effective: 2026-03-17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/007_regular-stock_當日全量備援電腦作業說明.docx`
- Searchable text: `assets/extracted-text/007_當日全量備援電腦作業說明.txt`
- Route: `protocols-and-market-data.md`

- Evidence L91: １、採用證券交易資訊網路者:
- Evidence L115: ２、備援中心啟動後將提供相關資訊供證券商進行資料同步確認，共有三個檔案分別為:【證商PVC LAST ORDER檔】(T38)、【證券商成交回報末筆資料檔】(T39) 、【備援重啟後傳送FIX斷線前委託單檔】(T90)，訊息格式於第肆章中詳細說明。
- Evidence L155: １、等價交易、盤中零股交易:

## 008. 零股交易電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 108.07.31
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/008_regular-stock_零股交易電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/008_零股交易電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L30: 新增 1)錯誤訊息代碼：35
- Evidence L38: 1.修改「零股價格資料檔」(FILE-CODE：O40) 中「最近成交日期」欄位數值。
- Evidence L55: 配合「證券簡稱位元組擴充」案，修改O40、O50檔案格式中「股票中文名稱」長度。(實施日期：104年10月19日)

## 009. 盤後定價交易電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 108.07.31
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/009_regular-stock_盤後定價交易電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/009_盤後定價交易電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L32: 配合「盤中暫停/恢復交易案」，新增錯誤代碼”43”，代表該股票已暫停交易，不允許委託輸入作業。 (預定實施日期：100/08/01)
- Evidence L47: 委託輸入(P010)與回報(P020)訊息格式比照等價交易及零股交易格式：
- Evidence L309: ORDER-NO ：委託書編號，供證券商自由規劃彈性運用。輸入範圍為0~9、A~Z、a~z，委託書編號不得重複。

## 010. 標借電腦作業手冊.docx

- System/category: `regular-stock`
- Updated/effective: 108.07.31
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/010_regular-stock_標借電腦作業手冊.docx`
- Searchable text: `assets/extracted-text/010_標借電腦作業手冊.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L313: ORDER-NO ：委託書編號，供證券商自由規劃彈性 運用。輸入範圍為0~9、A~Z、a~z，委託書編號不得重複。
- Evidence L701: “30” ：股票代號錯誤
- Evidence L702: “46” ：標借數量或價格欄位含非數字

## 011. 標購電腦作業說明書.doc

- System/category: `regular-stock`
- Updated/effective: 108.07.31
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/011_regular-stock_標購電腦作業說明書.doc`
- Searchable text: `assets/extracted-text/011_標購電腦作業說明書.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L44: 配合民國100年年序轉換，修改E01、E02檔案格式 (實施日期：97/12/01)
- Evidence L47: 配合民國100年年序轉換，修改標購委託回報訊息格式(E020)日期欄位（ORDER-DATE）定義並新增E08（一般標購買賣統計表）、E09 （一般標購合併交割代價表）兩項作業。 (實施日期：97/12/01)
- Evidence L51: 境外指數股票型基金交易單位：得不以1000受益權單位為限。

## 012. 證金及借貸標購作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 108.07.31
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/012_regular-stock_證金及借貸標購作業手冊.doc`
- Searchable text: `assets/extracted-text/012_證金及借貸標購作業手冊.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L41: 境外指數股票型基金交易單位：得不以1000受益權單位為限。
- Evidence L47: 修改「證金標購委託輸入訊息(E110)」、「證金標購委託回報訊息格式及代碼(E120)」格式，委託書編號可為文數字。 (實施日期：99/06/28)
- Evidence L52: 2.修改「證金標購股票基本資料檔(E03) 」當日收盤價欄位說明。 (實施日期：100/03/28)

## 013. 流動量提供者報價規則電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 108.01.14
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/013_regular-stock_流動量提供者報價規則電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/013_流動量提供者報價規則電腦作業手冊.txt`
- Route: `products-liquidity-and-issuance.md`

- Evidence L47: (一) 流動量提供者申報之價格應包含買進及賣出價格，為識別為同一組報價，委託書編號為前四碼須相同，第五碼依照買及賣分別以相對應一組文、數字做識別，其規則為文字大寫為買，其對應之文字小寫為賣，數字則以01、23、45、67、89為買賣組別。以表格說明如下：
- Evidence L37: 報價委託書編號規則……………………………………..............4
- Evidence L52: (二) 以股票代號02001為例，若該檔流動量提供者申報買進價格之委託書編號為A000A，則其對應賣出價格之委託書編號為A000a；若流動量提供者申報買進價格之委託書編號為Aaaa2，則其對應賣出價格之委託書編號為Aaaa3。

## 014. 錯帳及更正帳號電腦作業說明.doc

- System/category: `regular-stock`
- Updated/effective: 108.04.02
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/014_regular-stock_錯帳及更正帳號電腦作業說明.doc`
- Searchable text: `assets/extracted-text/014_錯帳及更正帳號電腦作業說明.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L70: 格式調整：B02、B54、B71、B73、B95、B96
- Evidence L286: 「錯誤別」歸責證券商："1"：股票代號錯誤、"2"：股數錯誤、
- Evidence L287: "3"：價格錯誤、 "4"：買賣別錯誤、

## 015. 上櫃股票-鉅額逐筆交易電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 107.10.19
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/015_regular-stock_上櫃股票-鉅額逐筆交易電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/015_上櫃股票-鉅額逐筆交易電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L54: 逐筆交易時間調整為09:00~17:00
- Evidence L66: 將檔案L01可查詢時間與檔案L00可查詢時間提早至07:30。
- Evidence L75: 有價證券價格欄位擴充：L00、L01、L11、L12、L13、L14、L15、L16、L17、L18

## 016. 上櫃股票-綜合交易帳戶.doc

- System/category: `regular-stock`
- Updated/effective: 107.11.14
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/016_regular-stock_上櫃股票-綜合交易帳戶.doc`
- Searchable text: `assets/extracted-text/016_上櫃股票-綜合交易帳戶.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L43: 修改C62 綜合交易帳戶成交日(T日)成交分配申報/成交日後第一營業日(T+1日) 針對T日分配資料做部分調整分配申報作業
- Evidence L48: 修改C64 & C65開放T+1日修改T日綜合帳戶代表人(指定交易人)委託申報及查詢作業
- Evidence L51: 配合「綜合交易帳戶開放措施案」實施，新增修改下列作業(實施日期：98/05/25)：

## 017. 上櫃股票_現股當日沖銷交易電腦作業手冊.docx

- System/category: `regular-stock`
- Updated/effective: 109.10.14
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/017_regular-stock_上櫃股票_現股當日沖銷交易電腦作業手冊.docx`
- Searchable text: `assets/extracted-text/017_上櫃股票_現股當日沖銷交易電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L82: • 價格欄位修改：BC8、BC9、BCB、BCC。
- Evidence L83: • 金額欄位修改：BC8、BC9、BCA、BCD、BCI。
- Evidence L104: 2.現股先買後賣當日沖銷明細申報作業(BC8)：8000筆。

## 018. 上櫃股票-定期定額業務電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 107.11.14
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/018_regular-stock_上櫃股票-定期定額業務電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/018_上櫃股票-定期定額業務電腦作業手冊.txt`
- Route: `products-liquidity-and-issuance.md`

- Evidence L50: 定期定額成交分配檔(證券商傳送)(CAJ):檔案長度200。
- Evidence L52: 3.定期定額交易彙總檔(證券商接收)(CAI)：檔案長度80。
- Evidence L53: 4.財富管理申報作業檔(證券商傳送)(CAL)：檔案長度250。

## 019. 上櫃股票-投資人開戶電腦作業說明.doc

- System/category: `regular-stock`
- Updated/effective: 107.11.02
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/019_regular-stock_上櫃股票-投資人開戶電腦作業說明.doc`
- Searchable text: `assets/extracted-text/019_上櫃股票-投資人開戶電腦作業說明.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L51: 檔案結構：U 檔案長度：550 檔案代號：B40
- Evidence L183: 檔案名稱:全權委託投資人開戶訊息回覆檔 檔案代號: 檔案長度:13
- Evidence L261: 5.BROKER-ID ：填入所要求重傳資料之證券商代號

## 020. 上櫃股票-補正借券電腦作業手冊.docx

- System/category: `regular-stock`
- Updated/effective: 113.09.29
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/020_regular-stock_上櫃股票-補正借券電腦作業手冊.docx`
- Searchable text: `assets/extracted-text/020_上櫃股票-補正借券電腦作業手冊.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L96: • 應屆交付借券證券明細檔 (B12)：檔案長度80。
- Evidence L98: • 借券費用明細檔(B31)：檔案長度 120。
- Evidence L102: • 借券明細(含續借)檔(B61)：檔案長度 80。

## 021. 上櫃ETF轉換相關檔案格式與錯誤訊息.docx

- System/category: `regular-stock`
- Updated/effective: 2023-11-21
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/021_regular-stock_上櫃ETF轉換相關檔案格式與錯誤訊息.docx`
- Searchable text: `assets/extracted-text/021_上櫃ETF轉換相關檔案格式與錯誤訊息.txt`
- Route: `products-liquidity-and-issuance.md`

- Evidence L53: 申請時間08:30~17:00，由客戶透過證券商申請，證券商轉向本中心
- Evidence L64: (7).轉換後部位代號(幣別)：人民幣: CNY、美金:USD、台幣:TWD。
- Evidence L160: • 若回覆CA7-ERROR-CODE =”00”，表示該筆外幣證券轉換申報已完成，並回覆轉換後證券代號，轉換時間。

## 022. 上櫃股票證券行情資料檔格式.docx

- System/category: `regular-stock`
- Updated/effective: 2026-06-05
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/022_regular-stock_上櫃股票證券行情資料檔格式.docx`
- Searchable text: `assets/extracted-text/022_上櫃股票證券行情資料檔格式.txt`
- Route: `protocols-and-market-data.md`

- Evidence L167: 註二：格式二為總成交值資訊，證券代號為“999901”，說明如下：
- Evidence L168: • “999901”：上櫃股票之總成交資訊。
- Evidence L169: 註三：C79檔案於每日下午鉅額（逐筆及配對）交易結束後，約17:10由本中心主動傳送，此時段之行情單資料包含一般、盤後定價、零股、鉅額逐筆及配對成交資料。

## 023. C10-C80證券商營業額統計檔

- System/category: `regular-stock`
- Updated/effective: 109.07.21
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/023_regular-stock_C10-C80證券商營業額統計檔.doc`
- Searchable text: `assets/extracted-text/023_C10-C80證券商營業額統計檔.txt`
- Route: `protocols-and-market-data.md`

- Evidence L57: 每日下午鉅額(逐筆及配對)交易結束後，約PM 5:10由櫃買中心主動傳送。
- Evidence L59: 資料格式內容請參考(C10: 證商營業額統計檔)格式。
- Evidence L15: 檔案代號︰C10 檔案長度︰20 檔案名稱︰證商營業額統計檔

## 024. C76鉅額成交彙總表.docx

- System/category: `regular-stock`
- Updated/effective: 109.07.21
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/024_regular-stock_C76鉅額成交彙總表.docx`
- Searchable text: `assets/extracted-text/024_C76鉅額成交彙總表.txt`
- Route: `trading-markets.md`

- Evidence L15: 檔案結構︰U 檔案長度︰210 檔案代號︰C76 頁次：2-1
- Evidence L100: (1)本資料屬於鉅額交易(T+2日交割)成交資料。
- Evidence L101: (2)本作業於每日下午5:10 起主動傳送至當日有鉅額交易之

## 025. C77鉅額買賣明細表檔.docx

- System/category: `regular-stock`
- Updated/effective: 109.07.21
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/025_regular-stock_C77鉅額買賣明細表檔.docx`
- Searchable text: `assets/extracted-text/025_C77鉅額買賣明細表檔.txt`
- Route: `trading-markets.md`

- Evidence L15: 檔案結構︰U 檔案長度︰80 檔案代號︰C77 頁次：1
- Evidence L76: (1)本資料屬於鉅額交易(T+2日交割)成交明細資料。
- Evidence L77: (2)本作業於每日下午5:10 起主動傳送至當日有鉅額交易之

## 026. T32_外幣計價暨非千股有價證券資料檔.docx

- System/category: `regular-stock`
- Updated/effective: 109.07.21
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/026_regular-stock_T32_外幣計價暨非千股有價證券資料檔.docx`
- Searchable text: `assets/extracted-text/026_T32_外幣計價暨非千股有價證券資料檔.txt`
- Route: `protocols-and-market-data.md`

- Evidence L14: 22.檔案名稱︰外幣計價暨非千股(受益權單位)交易單位有價證券資料檔
- Evidence L15: 檔案長度︰ 50 檔案代號︰T32
- Evidence L53: 註1.本檔案包含外幣計價暨非千股(受益權單位)交易單位有價證券

## 027. T89 證券緊急變更交易資訊檔.docx

- System/category: `regular-stock`
- Updated/effective: 112.06.06
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/027_regular-stock_T89_證券緊急變更交易資訊檔.docx`
- Searchable text: `assets/extracted-text/027_T89_證券緊急變更交易資訊檔.txt`
- Route: `trading-markets.md`

- Evidence L15: 證券緊急變更交易資訊檔 頁次 ：1- 1
- Evidence L16: 檔案結構：U 檔案長度：20 檔案代號：T89
- Evidence L64: 1. SETTYPE值為1時，表示此證券為變更交易需全額交割或ETF預收款券

## 028. CARCAS櫃買指數行情單.docx

- System/category: `regular-stock`
- Updated/effective: 2026-06-05
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/028_regular-stock_CARCAS櫃買指數行情單.docx`
- Searchable text: `assets/extracted-text/028_CARCAS櫃買指數行情單.txt`
- Route: `protocols-and-market-data.md`

- Evidence L15: (一) 指數行情單 頁次 ：_1_- 1
- Evidence L16: 檔案結構：U 檔案長度：120 檔案代號：CAR
- Evidence L100: 2.指數代號，如:櫃買富櫃50指數為GTSM50，櫃買富櫃50報酬指數為IR0060；

## 029. 借貸款項融通擔保品額度分配檔T51.doc

- System/category: `regular-stock`
- Updated/effective: 108.10.21
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/029_regular-stock_借貸款項融通擔保品額度分配檔T51.doc`
- Searchable text: `assets/extracted-text/029_借貸款項融通擔保品額度分配檔T51.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L36: 1.作業時間：每日早上7：40 AM － 12：00 AM。
- Evidence L43: 7.說明: 每一數量為一股票交易單位。
- Evidence L16: 檔案結構︰U 檔案長度︰30 檔案代號︰T51

## 030. T52不限用途款項借貸擔保品分配檔.docx

- System/category: `regular-stock`
- Updated/effective: 108.12.09
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/030_regular-stock_T52不限用途款項借貸擔保品分配檔.docx`
- Searchable text: `assets/extracted-text/030_T52不限用途款項借貸擔保品分配檔.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L36: 1.作業時間：每日早上7：40 AM － 12：00 AM。
- Evidence L42: 7.說明: 每一數量為一股票交易單位。
- Evidence L16: 檔案結構︰U 檔案長度︰30 檔案代號︰T52

## 031. T46上櫃財務重點專區資料.docx

- System/category: `regular-stock`
- Updated/effective: 107.10.19
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/031_regular-stock_T46上櫃財務重點專區資料.docx`
- Searchable text: `assets/extracted-text/031_T46上櫃財務重點專區資料.txt`
- Route: `trading-markets.md`

- Evidence L15: 檔案結構：U 檔案長度：230 檔案代號：T46
- Evidence L36: (1) 自 96/08/13 起，本作業每日早上8:30 交易所主動傳送。
- Evidence L37: (2) 作業時間為 8:30 ~ 1200

## 032. T48除權息及上下櫃資訊檔.docx

- System/category: `regular-stock`
- Updated/effective: 107.10.19
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/032_regular-stock_T48除權息及上下櫃資訊檔.docx`
- Searchable text: `assets/extracted-text/032_T48除權息及上下櫃資訊檔.txt`
- Route: `trading-markets.md`

- Evidence L15: 檔案結構：U 檔案長度：260 檔案代號：T48
- Evidence L102: (1)本檔案於生效日期當日開盤前傳送給所有證券商。本檔案第一筆記錄僅記載生效日期欄位，其餘欄位為零(numeric欄位)或空白(character欄位)，當生效日期無任何相關資料時，本檔案僅記錄第一筆生效日期記錄。
- Evidence L168: (2)本檔案資料內容為1. 生效日期除權息計算結果及、2. 生效日期之後的除權息預告資料、3.生效日期上櫃證券、4. 生效日期下櫃證券（除權息資料僅含普通股及特別股，上下櫃證券資料包含所有的商品）。

## 033. N01(BN1)-興櫃股票基本資料檔(20151019).doc

- System/category: `regular-stock`
- Updated/effective: 104.08.06
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/033_regular-stock_N01_BN1_-興櫃股票基本資料檔_20151019.doc`
- Searchable text: `assets/extracted-text/033_N01_BN1_-興櫃股票基本資料檔_20151019.txt`
- Route: `protocols-and-market-data.md`

- Evidence L16: 檔案名稱 : 中文名稱 : 興櫃股票基本資料檔(N01)
- Evidence L9: - SHA256: e8de158bdae3d4f2cb84359f576fa05e396d19caf3006d85d89bc5fe0204fabb
- Evidence L15: 系統名稱 :興櫃系統 頁次 :___- 1

## 034. T47授信機構所需停止過戶等資訊彙總表使用同意書

- System/category: `regular-stock`
- Updated/effective: 96.11.27
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/034_regular-stock_T47授信機構所需停止過戶等資訊彙總表使用同意書.doc`
- Searchable text: `assets/extracted-text/034_T47授信機構所需停止過戶等資訊彙總表使用同意書.txt`
- Route: `trading-markets.md`

- Evidence L9: - SHA256: 45179a241621c605e25760fa4ec2f18f45c494df79473591665bef0ee64db264
- Evidence L18: 該資訊係彙整各上櫃公司申報之內容而成，故正確性悉依各上櫃公司之申報為準，財團法人中華民國證券櫃檯買賣中心僅提供資訊平臺，若因任何不正確資訊造成之損害，均與財團法人中華民國證券櫃檯買賣中心無關，財團法人中華民國證券櫃檯買賣中心不負任何法律責任。
- Evidence L4: - 分類: regular-stock

## 035. OTC鉅額交割清單資料檔(T日交割)C53-960417

- System/category: `regular-stock`
- Updated/effective: 96.04.17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/035_regular-stock_OTC鉅額交割清單資料檔_T日交割_C53-960417.doc`
- Searchable text: `assets/extracted-text/035_OTC鉅額交割清單資料檔_T日交割_C53-960417.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L61: 2. RQST-BRKID ：填入所要求重傳資料之證券商代號
- Evidence L68: 檔案名稱：鉅額交割清單資料檔(T日交割) 頁次： 1 - 1
- Evidence L69: 檔案結構：U 檔案長度：120 檔案代號：C53

## 036. CAT_CAU證券商外幣證券轉換新臺幣帳戶申報作業.docx

- System/category: `regular-stock`
- Updated/effective: 2023-10-18
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/036_regular-stock_CAT_CAU證券商外幣證券轉換新臺幣帳戶申報作業.docx`
- Searchable text: `assets/extracted-text/036_CAT_CAU證券商外幣證券轉換新臺幣帳戶申報作業.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L81: • 申報時間說明：08:30~17:30。
- Evidence L280: 1. 查詢時間：08:30~17:30。
- Evidence L16: 檔案結構︰U 檔案長度︰ 150 檔案代號︰CAT

## 037. 上櫃股票-鉅額配對交易電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 107.04.12
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/037_regular-stock_上櫃股票-鉅額配對交易電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/037_上櫃股票-鉅額配對交易電腦作業手冊.txt`
- Route: `trading-markets.md`

- Evidence L58: 調整配對鉅額交易時間為08:00~08:30、09:00~17:00
- Evidence L71: 原有控管方式：賣方確認申報L52(L56)時檢核。
- Evidence L72: 現行控管方式：1.賣方確認申報L52(L56)時不檢核，

## 038. 上櫃股票-普通違約及信用違約電腦作業說明.doc

- System/category: `regular-stock`
- Updated/effective: 2026-06-02
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/038_regular-stock_上櫃股票-普通違約及信用違約電腦作業說明.doc`
- Searchable text: `assets/extracted-text/038_上櫃股票-普通違約及信用違約電腦作業說明.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L43: 1、修改下列申報查詢作業中有關委託類別說明：
- Evidence L59: 配合「代理人違約申報及有價證券違約公告檔」作業新增錯誤訊息代碼及相關說明。(實施日期：民國104年8月03日)
- Evidence L253: 違約結案申報(FDM-CODE="2")時，只須輸入證券商代號及身份證字號，其餘欄位為空白。(表示此身份證字號之投資人在該證券商之所有違約情形皆已結案)。

## 039. 證金議借電腦作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 103.06.20
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/039_regular-stock_證金議借電腦作業手冊.doc`
- Searchable text: `assets/extracted-text/039_證金議借電腦作業手冊.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L29: 配合先賣後買現股當沖乙案，當沖有券差時，於T+1證金標借亦不足，可透過證金議借，申報議借時增加現股當沖券差議借功能。
- Evidence L48: 網路層 : X.25 或 TCP/IP
- Evidence L54: 證金議借交易申報輸入（V07）: 證金公司將議借交易申報資料檔傳送至本中心。

## 040. 第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc

- System/category: `regular-stock`
- Updated/effective: 99.08.31
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/040_regular-stock_第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.doc`
- Searchable text: `assets/extracted-text/040_第二成交回報通道及TCPIP網路擴充版成交回報作業手冊.txt`
- Route: `protocols-and-market-data.md`

- Evidence L30: 配合「交易系統欄位擴編案」，修改「成交回報資料(R7)」委託書編號可為文數字。(實施日期：99/06/28)
- Evidence L153: 2.MTHQTY ：[成交數量]，八位數字，表示：
- Evidence L156: 3.MTHPR ：[成交價格]，四位整數，二位小數，單位為元。

## 041. OTC遲延交割申報電腦作業手冊_20131113.doc

- System/category: `regular-stock`
- Updated/effective: 102.11.14
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/041_regular-stock_OTC遲延交割申報電腦作業手冊_20131113.doc`
- Searchable text: `assets/extracted-text/041_OTC遲延交割申報電腦作業手冊_20131113.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L43: 1.遲延交割資料申報(證券商傳送)(C55) ：檔案長度 48。
- Evidence L44: 2.遲延交割資料查詢(證券商接收)(C56) ：檔案長度 80。
- Evidence L45: 3.遲延交割撤銷申報(證券商接收)(C61) ：檔案長度 48。

## 042. OTC遲延交割,綜合交易帳戶,券商電子式下單錯誤訊息代碼-960417

- System/category: `regular-stock`
- Updated/effective: 96.04.17
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/042_regular-stock_OTC遲延交割_綜合交易帳戶_券商電子式下單錯誤訊息代碼-960417.doc`
- Searchable text: `assets/extracted-text/042_OTC遲延交割_綜合交易帳戶_券商電子式下單錯誤訊息代碼-960417.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L92: 遲延交割撤銷資料需於T+2(或T+3)日申報
- Evidence L200: T+1日申報資料已做過後續作業,請先撤銷後續作業,再重新申報
- Evidence L316: T+1日部分調整分配只能申報ODRTPE=0,5,6資料

## 043. OTC當日全量備援電腦作業說明v11

- System/category: `regular-stock`
- Updated/effective: 91.10.01
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/043_regular-stock_OTC當日全量備援電腦作業說明v11.doc`
- Searchable text: `assets/extracted-text/043_OTC當日全量備援電腦作業說明v11.txt`
- Route: `protocols-and-market-data.md`

- Evidence L66: 作業系統: GUARDIAN D45.00，與主中心版本相同。
- Evidence L87: １、採用證券交易資訊網路者:
- Evidence L110: ２、備援中心啟動後將提供相關資訊供證券商進行資料同步確認，新增二檔案分別為:【證商PVC LAST ORDER檔】(T38)、【證券商成交回報末筆資料檔】(T39)，將於第肆章中詳細說明。

## 044. 證券商借用櫃檯買賣中心端機申請書.doc

- System/category: `regular-stock`
- Updated/effective: 105.03.11
- Official entry: https://dsp.tpex.org.tw/web/system/mainboard.php
- Original file: `assets/source-files/044_regular-stock_證券商借用櫃檯買賣中心端機申請書.doc`
- Searchable text: `assets/extracted-text/044_證券商借用櫃檯買賣中心端機申請書.txt`
- Route: `financing-lending-and-shortfall.md`

- Evidence L29: 註1：依證券櫃檯買賣中心業務規則第23條之1第3項第2款規定，證券商因交易傳輸系統發生重大不可抗力事故，致設備故障時得借用本中心市場備用（含雲端）之設備，最多以兩套為限，應先行電話接洽，並檢送加蓋公司章及負責人印章之申請書向本中心申請。
- Evidence L30: 註2：證券商傳真02-2369-0682加蓋公司章之「證券商借用證券櫃檯買賣中心備用設備申請書」(請於本中心網頁/證券商服務/電腦作業/上櫃股票交易系統/相關文件，下載使用)，並以電話通知櫃檯買賣中心交易部，該證券商據點確實斷線始可借用。所派赴人員，應攜帶身分證及登記證 〔受託買賣或事務員(營業櫃檯)〕。
- Evidence L19: 進行：全備援(普通交易、零股、盤後定價、標借、一般標購、證金標購）。

## 045. 四合一網路版：(TPEx)

- System/category: `emerging-stock`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/emerging.php
- Original file: `assets/source-files/045_emerging-stock_四合一網路版_TPEx.docx`
- Searchable text: `assets/extracted-text/045_四合一網路版_TPEx.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L95: 文件更新時間:2026/05/13
- Evidence L9: - SHA256: 1e160a5d7d6a51332dd5e534d6ff9715cb196ddc822178c7c132acbd445921d7
- Evidence L17: 系統別： □正式環境 □平日下午測試環境(15:00~18:00)

## 046. 興櫃軟體操作手冊

- System/category: `emerging-stock`
- Updated/effective: 2026-05-25
- Official entry: https://dsp.tpex.org.tw/web/system/emerging.php
- Original file: `assets/source-files/046_emerging-stock_興櫃軟體操作手冊.pdf`
- Searchable text: `assets/extracted-text/046_興櫃軟體操作手冊.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L32: 105/7/20 新增 : 報價規則、點選成交規則。
- Evidence L38: 108/06/25 更新：全文件價格與委託、報價及成交回報揭示之時間欄位相關之截圖，價
- Evidence L42: 108/09/02 更新： 「行情揭示」一節，新增股票訊息面暫平交易資訊揭示功能

## 047. (1) 軟體安裝注意事項與常見問題：

- System/category: `emerging-stock`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/emerging.php
- Original file: `assets/source-files/047_emerging-stock_1_軟體安裝注意事項與常見問題.pdf`
- Searchable text: `assets/extracted-text/047_1_軟體安裝注意事項與常見問題.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L30: (一) 支援作業系統版本:
- Evidence L72: 答：新版軟體會自動保留最近三個版本程式，故不需移除較舊版本程式。
- Evidence L75: 答：此次僅針對興櫃交易軟體進行換版，不包含 OTA 軟體，因此仍維持現行

## 048. (3) 110/10 說明會興櫃軟體異動介紹投影片：

- System/category: `emerging-stock`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/emerging.php
- Original file: `assets/source-files/048_emerging-stock_3_110_10_說明會興櫃軟體異動介紹投影片.pdf`
- Searchable text: `assets/extracted-text/048_3_110_10_說明會興櫃軟體異動介紹投影片.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L43: ◼ 點選視窗：強化未到價委託單資料(C07)處理效能。
- Evidence L56: 1. 接收訊息總量：每秒可接收500筆(包含行情與未到價委託單訊息)。
- Evidence L57: 2. 建議推薦證券商開啟點選成交視窗上限：30個。

## 049. 資訊系統連通異動申請表

- System/category: `emerging-stock`
- Updated/effective: 2026-03-24
- Official entry: https://dsp.tpex.org.tw/web/system/emerging.php
- Original file: `assets/source-files/049_emerging-stock_資訊系統連通異動申請表.doc`
- Searchable text: `assets/extracted-text/049_資訊系統連通異動申請表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L50: 註二：債券和衍生性交易系統平日下午測試環境開放時間為每一營業日下午4點至6點。
- Evidence L51: 註三：興櫃平日下午測試環境開放時間為每一營業日下午3點至6點。
- Evidence L52: 註四：興櫃全天候測試環境開放時間為每日(含例假日)上午7點至下午11點。

## 050. EnvSetUpDoc.pdf

- System/category: `emerging-account-change`
- Updated/effective: 2024-11-05
- Official entry: https://dsp.tpex.org.tw/web/system/emg_account_change.php
- Original file: `assets/source-files/050_emerging-account-change_EnvSetUpDoc.pdf`
- Searchable text: `assets/extracted-text/050_EnvSetUpDoc.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L27: 更新時間:2024/06/17
- Evidence L105: 碼：36897 , 錯誤描述：晶片密碼錯誤，請重新輸入，若連
- Evidence L36: 2. 檢視目前已安裝版本及 IC 卡自我檢測 ................................ 4

## 051. UserGuide.pdf

- System/category: `emerging-account-change`
- Updated/effective: 2024-11-11
- Official entry: https://dsp.tpex.org.tw/web/system/emg_account_change.php
- Original file: `assets/source-files/051_emerging-account-change_UserGuide.pdf`
- Searchable text: `assets/extracted-text/051_UserGuide.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L27: 文件更新時間:2024/11/20
- Evidence L65: 圖 1：流程圖-應經由交易相對方確認之改帳
- Evidence L166: 1. 單筆申報：以成交序號(7 碼數字，不足則前方補 0)查詢成交資料後，申報單

## 052. LoginDoc.pdf

- System/category: `emerging-account-change`
- Updated/effective: 2026-05-25
- Official entry: https://dsp.tpex.org.tw/web/system/emg_account_change.php
- Original file: `assets/source-files/052_emerging-account-change_LoginDoc.pdf`
- Searchable text: `assets/extracted-text/052_LoginDoc.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L25: 文件更新時間:2026/05/13
- Evidence L91: 2. 請使用興櫃股票電腦議價點選系統券商代號\使用者帳號\密碼進行第一階段登入(如果
- Evidence L44: 憑證 PIN 碼若輸入三次錯誤鎖卡，請洽憑證發卡中心（https://moeaca.nat.gov.tw/

## 053. 測試環境使用申請表.doc

- System/category: `emerging-account-change`
- Updated/effective: 2025-04-28
- Official entry: https://dsp.tpex.org.tw/web/system/emg_account_change.php
- Original file: `assets/source-files/053_emerging-account-change_測試環境使用申請表.doc`
- Searchable text: `assets/extracted-text/053_測試環境使用申請表.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L46: 衍生性商品交易資訊儲存庫(TR) ：請填寫7碼「機構代號」。
- Evidence L49: 興櫃股票(含黃金、開放式基金)改帳作業平台：請填寫4碼「券商代號」。
- Evidence L50: 興櫃雲端備援終端機：請填寫4碼「券商代號」。

## 054. 興櫃改帳平台功能操作手冊_部分功能異動手冊_黃金制度調整

- System/category: `emerging-account-change`
- Updated/effective: 2025-06-24
- Official entry: https://dsp.tpex.org.tw/web/system/emg_account_change.php
- Original file: `assets/source-files/054_emerging-account-change_興櫃改帳平台功能操作手冊_部分功能異動手冊_黃金制度調整.pdf`
- Searchable text: `assets/extracted-text/054_興櫃改帳平台功能操作手冊_部分功能異動手冊_黃金制度調整.txt`
- Route: `accounts-settlement-and-exceptions.md`

- Evidence L25: 文件更新時間:2025/07/01
- Evidence L127: 1. 匯入檔請依下表所示欄位順序、欄位規格編輯：
- Evidence L141: 2: 更正錯誤之更正價格

## 055. 資訊系統連通異動申請表

- System/category: `bond`
- Updated/effective: 2026-03-24
- Official entry: https://dsp.tpex.org.tw/web/system/bond.php
- Original file: `assets/source-files/055_bond_資訊系統連通異動申請表.doc`
- Searchable text: `assets/extracted-text/055_資訊系統連通異動申請表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L50: 註二：債券和衍生性交易系統平日下午測試環境開放時間為每一營業日下午4點至6點。
- Evidence L51: 註三：興櫃平日下午測試環境開放時間為每一營業日下午3點至6點。
- Evidence L52: 註四：興櫃全天候測試環境開放時間為每日(含例假日)上午7點至下午11點。

## 056. Tran10R格式下載

- System/category: `bond`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/bond.php
- Original file: `assets/source-files/056_bond_Tran10R格式下載.pdf`
- Searchable text: `assets/extracted-text/056_Tran10R格式下載.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L27: [1=新增]者，(原)申報日期、(原)
- Evidence L29: [2=修改、3=刪除] 者，(原)申報日
- Evidence L35: [3=刪除 ]者， 僅需填 (原)申報日

## 057. 軟體安裝注意事項與常見問題.pdf

- System/category: `derivatives`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tads.php
- Original file: `assets/source-files/057_derivatives_軟體安裝注意事項與常見問題.pdf`
- Searchable text: `assets/extracted-text/057_軟體安裝注意事項與常見問題.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L33: (一) 支援作業系統版本:
- Evidence L86: (二) 行情揭示自選商品：否，請於新版軟體重新設定自
- Evidence L96: (一) 交易員額度與交易商額度：可。

## 058. 衍生性金融商品交易系統操作手冊.pdf

- System/category: `derivatives`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tads.php
- Original file: `assets/source-files/058_derivatives_衍生性金融商品交易系統操作手冊.pdf`
- Searchable text: `assets/extracted-text/058_衍生性金融商品交易系統操作手冊.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L225: 4. 每日可登入時間：08：00~18：30
- Evidence L316: 2. 遠期利率系統之交易時間為 09：00~16：00。
- Evidence L525: 所保證金不足等問題致交易傳送 CCP 經拒絕時，T+1 日前可使

## 059. 宣導說明會投影片.pptx

- System/category: `derivatives`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tads.php
- Original file: `assets/source-files/059_derivatives_宣導說明會投影片.pptx`
- Searchable text: `assets/extracted-text/059_宣導說明會投影片.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L96: 電腦現行交易軟體版本：2.10A版
- Evidence L97: 交易主機最新版本：2.20版
- Evidence L288: 測試時間：109年11月10日~12月3日

## 060. 資訊系統連通異動申請表

- System/category: `derivatives`
- Updated/effective: 2026-03-24
- Official entry: https://dsp.tpex.org.tw/web/system/tads.php
- Original file: `assets/source-files/060_derivatives_資訊系統連通異動申請表.doc`
- Searchable text: `assets/extracted-text/060_資訊系統連通異動申請表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L50: 註二：債券和衍生性交易系統平日下午測試環境開放時間為每一營業日下午4點至6點。
- Evidence L51: 註三：興櫃平日下午測試環境開放時間為每一營業日下午3點至6點。
- Evidence L52: 註四：興櫃全天候測試環境開放時間為每日(含例假日)上午7點至下午11點。

## 061. UserGuide

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/061_trade-repository_UserGuide.zip`
- Searchable text: `assets/extracted-text/061_UserGuide.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L977: （注意：刪除使用者需要等到隔日才會生效）。
- Evidence L1780: （注意：此動作會將所有已申報至主機之資料全部刪
- Evidence L7058: 全部已確認：將資料列上的所有資料，已確認欄位

## 062. TRCertRelease.doc

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/062_trade-repository_TRCertRelease.doc`
- Searchable text: `assets/extracted-text/062_TRCertRelease.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L9: - SHA256: e642ac665970bb0ae61952b966fe8848a458241e1180107fe00d99a0547a4064
- Evidence L15: 衍生性商品資訊儲存庫申報系統
- Evidence L40: (傳真：(02)2365-7861，連絡窗口債券部李小姐，電話：(02)2366-5966)

## 063. CBASO_Web_API申請單.doc

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/063_trade-repository_CBASO_Web_API申請單.doc`
- Searchable text: `assets/extracted-text/063_CBASO_Web_API申請單.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L48: 註一：本中心收到申請表正本後始可辦理，申請表請於生效日期前送達。
- Evidence L9: - SHA256: 27ab698c0553b2fa355cf3a56356c32257798972c2307738439fd114d1c52ad3
- Evidence L15: 衍生性商品資訊儲存庫申報系統

## 064. 申請函

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/064_trade-repository_申請函.doc`
- Searchable text: `assets/extracted-text/064_申請函.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L21: 主旨：申請本公司店頭市場衍生性金融商品資訊申報系統終端設
- Evidence L9: - SHA256: 3e65127ec8dfe108024a11ce2d52c2f69615fe4a5db7927d5e46a59810949143
- Evidence L15: 店頭市場衍生性金融商品資訊申報系統

## 065. 申請表

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/065_trade-repository_申請表.doc`
- Searchable text: `assets/extracted-text/065_申請表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L20: 申報機構代號 ： (7位文數字)
- Evidence L21: ◎使用者代號 ： （8位文數字內）
- Evidence L39: 1.有註記◎欄位請務必輸入資料。

## 066. TR_統一編號申請單.doc

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/066_trade-repository_TR_統一編號申請單.doc`
- Searchable text: `assets/extracted-text/066_TR_統一編號申請單.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L9: - SHA256: b937a0208cf3e210bdae9310848ff08ba0891e4db38f1e4adf8b58de57906aaf
- Evidence L15: 衍生性商品資訊儲存庫申報系統
- Evidence L16: 申報機構統一編號登錄申請表

## 067. OBU及OSU國際債券成交申報tran06

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/067_trade-repository_OBU及OSU國際債券成交申報tran06.docx`
- Searchable text: `assets/extracted-text/067_OBU及OSU國際債券成交申報tran06.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L213: • 傳輸時間：營業日 9:00 ～ 17:00。交易商於傳輸時間內上傳至本中心，逾時不得更改已傳輸之資料。
- Evidence L110: • 浮動利率債券以百元價申報介於 20 ~ 150之間
- Evidence L111: • 固定利率債券以殖利率申報介於0 ~ 50之間

## 068. OBU及OSU固定收益即時成交申報tran07

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/068_trade-repository_OBU及OSU固定收益即時成交申報tran07.docx`
- Searchable text: `assets/extracted-text/068_OBU及OSU固定收益即時成交申報tran07.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L79: 處所議價交易時間為每營業日09:00~15:00，OBU及OSU應於該類國際債券確定成交後60分鐘內，將資料申報至本中心，故申報時間為每營業日09:00~16:00。
- Evidence L14: OBU及OSU固定收益證券即時成交申報媒體資料格式(OBU及OSU Tran07)
- Evidence L59: 1.浮動利率債券，以百元價申報，介於20 ~ 150之間

## 069. SNT媒體檔案申報格式﹙結構型商品交易申報﹚

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/069_trade-repository_SNT媒體檔案申報格式_結構型商品交易申報.odt`
- Searchable text: `assets/extracted-text/069_SNT媒體檔案申報格式_結構型商品交易申報.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L55: 證券商：三位券商代號+0000
- Evidence L103: 槓桿交易商客戶為國外法人、個人(含境內外華僑及外國人)：請填報外資編號(F+8位數字)；若無外資編號，國外個人請填報A，國外法人請填報B
- Evidence L137: 「標的風險類別」為「3：權益證券相關」者，本欄為必要欄位。

## 070. SNT媒體檔案申報格式﹙結構型商品交易申報﹚(2023年1月3日起適用)

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/070_trade-repository_SNT媒體檔案申報格式_結構型商品交易申報_2023年1月3日起適用.odt`
- Searchable text: `assets/extracted-text/070_SNT媒體檔案申報格式_結構型商品交易申報_2023年1月3日起適用.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L55: 證券商：三位券商代號+0000
- Evidence L103: 槓桿交易商客戶為國外法人、個人(含境內外華僑及外國人)：請填報外資編號(F+8位數字)；若無外資編號，國外個人請填報A，國外法人請填報B
- Evidence L137: 「標的風險類別」為「3：權益證券相關」者，本欄為必要欄位。

## 071. SNP媒體檔案申報格式﹙結構型商品最新參考市值申報﹚

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/071_trade-repository_SNP媒體檔案申報格式_結構型商品最新參考市值申報.doc`
- Searchable text: `assets/extracted-text/071_SNP媒體檔案申報格式_結構型商品最新參考市值申報.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L43: 證券商：三位券商代號+0000
- Evidence L86: 傳輸時間：每一營業日 09：00～17：00
- Evidence L14: 【SNP】結構型商品參考市值申報媒體格式 105.01.13

## 072. RPRS媒體檔案申報格式﹙轉換債及債券ETF附條件交易申報﹚(112年11月10日起適用)

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/072_trade-repository_RPRS媒體檔案申報格式_轉換債及債券ETF附條件交易申報_112年11月10日起適用.doc`
- Searchable text: `assets/extracted-text/072_RPRS媒體檔案申報格式_轉換債及債券ETF附條件交易申報_112年11月10日起適用.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L39: 總公司均以自營部代號表示 (EX. 980T:元大證券)
- Evidence L121: ‘異動別’為’A’時，一律補’0’，餘則依回報序號填入
- Evidence L125: 請填報自營帳戶(xxxT)項下交割轉換公司債之七碼帳號。例如指定臺股股權衍生性商品避險專戶時，請填報”8888881”。債券ETF請填報造市專戶”7777777”專戶或自營帳戶(T帳戶)

## 073. RPRS媒體檔案申報格式﹙轉換債及債券ETF附條件交易申報﹚(112年11月10日起適用)

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/073_trade-repository_RPRS媒體檔案申報格式_轉換債及債券ETF附條件交易申報_112年11月10日起適用.pdf`
- Searchable text: `assets/extracted-text/073_RPRS媒體檔案申報格式_轉換債及債券ETF附條件交易申報_112年11月10日起適用.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L27: 輸入券商代號 X(4) 四位文數字 總公司均以自營部代號表示 (EX. 980T:元大證
- Evidence L30: 交易別 X(1) 一位文數字
- Evidence L35: 交易證券商 X(4) 四位文數字

## 074. EOT媒體檔案申報格式﹙股權衍生性商品交易申報﹚(2023年1月3日起適用)

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/074_trade-repository_EOT媒體檔案申報格式_股權衍生性商品交易申報_2023年1月3日起適用.odt`
- Searchable text: `assets/extracted-text/074_EOT媒體檔案申報格式_股權衍生性商品交易申報_2023年1月3日起適用.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L46: 證券商：三位券商代號+0000
- Evidence L138: 槓桿交易商客戶為外國個人、法人及政府機構 ：請填報外資編號(F+8位數字)；若無外資編號，國外個人請填報A，國外法人請填報B
- Evidence L170: 同時連結多個標的時，請依算數平均申報預計履約數量，例如：同時連結五檔，名目金額為1000萬，則各標的之預計履約金額為200萬（1000/5=200），將各標的之預計履約金額除以原始履約價格得預計履約數量。

## 075. EOT媒體檔案申報格式﹙股權衍生性商品交易申報﹚(2024年12月23日起適用)

- System/category: `trade-repository`
- Updated/effective: 2024-05-30
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/075_trade-repository_EOT媒體檔案申報格式_股權衍生性商品交易申報_2024年12月23日起適用.odt`
- Searchable text: `assets/extracted-text/075_EOT媒體檔案申報格式_股權衍生性商品交易申報_2024年12月23日起適用.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L19: 2. 如遇連結標的預計履約數量異動(例如：交易提前到期、提前解約、連結標的除權息等) ，應做履約數量異動申報。
- Evidence L138: 槓桿交易商客戶為外國個人、法人及政府機構 ：請填報外資編號(F+8位數字)；若無外資編號，國外個人請填報A，國外法人請填報B
- Evidence L170: 同時連結多個標的時，請依算數平均申報預計履約數量，例如：同時連結五檔，名目金額為1000萬，則各標的之預計履約金額為200萬（1000/5=200），將各標的之預計履約金額除以原始履約價格得預計履約數量。

## 076. EOTM媒體檔案申報格式﹙股權衍生性商品履約數量異動申報﹚(2024年12月23日起適用)

- System/category: `trade-repository`
- Updated/effective: 2024-05-30
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/076_trade-repository_EOTM媒體檔案申報格式_股權衍生性商品履約數量異動申報_2024年12月23日起適用.odt`
- Searchable text: `assets/extracted-text/076_EOTM媒體檔案申報格式_股權衍生性商品履約數量異動申報_2024年12月23日起適用.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L105: 傳輸時間：每一營業日 09：00～17：00
- Evidence L109: 申報機構於2024/03/01與某一客戶承作一筆股權選擇權交易(產品代號EquityOption001)，此產品連結3檔個股(股票代碼：2330、2303、2344)，原EOT交易申報相關欄位資料如下：
- Evidence L131: 如該交易於2024/03/29全數提前解約，無餘額，EOTM申報相關欄位資料如下：

## 077. CFD媒體檔案申報格式﹙保證金或差價契約交易申報﹚

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/077_trade-repository_CFD媒體檔案申報格式_保證金或差價契約交易申報.ods`
- Searchable text: `assets/extracted-text/077_CFD媒體檔案申報格式_保證金或差價契約交易申報.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L87: 1.國內金融機構與國內金融機構海外分公司：「金融機構代號一覽表」代號
- Evidence L162: 五、傳輸時間：營業日 9:00 ～ 17:00。
- Evidence L14: 【CFD】保證金或差價契約交易申報媒體格式 2022.1.3起適用

## 078. CFD媒體檔案申報格式﹙保證金或差價契約交易申報)(2022年3月1日起適用)

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/078_trade-repository_CFD媒體檔案申報格式_保證金或差價契約交易申報_2022年3月1日起適用.pdf`
- Searchable text: `assets/extracted-text/078_CFD媒體檔案申報格式_保證金或差價契約交易申報_2022年3月1日起適用.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L135: 五、傳輸時間：營業日 9:00 ～ 17:00。
- Evidence L17: 1 X(20) 申報機構自行編製 資料序號不得重覆(含歷史已申報資料)
- Evidence L19: 2 X(7) 依「金融機構代號一覽表」輸入 參照【表A】「金融機構代號一覽表」

## 079. tran03M 媒體檔案申報格式﹙公債庫存月申報﹚

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/079_trade-repository_tran03M_媒體檔案申報格式_公債庫存月申報.doc`
- Searchable text: `assets/extracted-text/079_tran03M_媒體檔案申報格式_公債庫存月申報.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L45: 1=交易日基礎,2=交割日基礎
- Evidence L112: 每月申報一次，傳輸時間為每月10日(日曆日)前9:00 ～ 17:00。
- Evidence L36: 金資中心3碼代號加四個0，同一金融機構僅提供一組金融機構代號，請彙整由總公司申報。

## 080. CFDO媒體檔案申報格式﹙保證金或差價契約流通餘額申報﹚

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/080_trade-repository_CFDO媒體檔案申報格式_保證金或差價契約流通餘額申報.xlsx`
- Searchable text: `assets/extracted-text/080_CFDO媒體檔案申報格式_保證金或差價契約流通餘額申報.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L34: 五、傳輸時間：請於每月1日至15日上午9:00~下午5:00申報上月資料，申報截止日遇假日順延。
- Evidence L18: 1 未平倉契約原資料序號 X(20) 申報機構自行編製 請填報截至月底當天未平倉契約原交易申報（CFD）時所申報之"資料序號"。 【檢核原資料序號為有效的資料序號】 123456 CFD0052689452
- Evidence L19: 2 申報機構代號 X(7) 依「金融機構代號一覽表」輸入 參照【表A】「金融機構代號一覽表」 【檢核登人系統機構代號】 0200000 0170000

## 081. COA媒體檔案申報格式﹙衍生性商品流通餘額申報﹚

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/081_trade-repository_COA媒體檔案申報格式_衍生性商品流通餘額申報.pdf`
- Searchable text: `assets/extracted-text/081_COA媒體檔案申報格式_衍生性商品流通餘額申報.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L133: 槓桿交易商：元大:220T；群益:221T；
- Evidence L173: 註：1.格式型態為 9 者，一律右靠左補 0。
- Evidence L224: c3：信用違約連結商品（CLN）

## 082. (表A)金融機構代號一覽表

- System/category: `trade-repository`
- Updated/effective: 2026-04-06
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/082_trade-repository_表A_金融機構代號一覽表.ods`
- Searchable text: `assets/extracted-text/082_表A_金融機構代號一覽表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L14: 【表A】金融機構代號一覽表115.4.6
- Evidence L9: - SHA256: 36b7dd0881cfc8ea8f74ff4bfe6f2514fc41155acb62d4d2ffabcf5ed1d8c177
- Evidence L4: - 分類: trade-repository

## 083. (表B)國際貨幣代碼一覽表

- System/category: `trade-repository`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/083_trade-repository_表B_國際貨幣代碼一覽表.xls`
- Searchable text: `assets/extracted-text/083_表B_國際貨幣代碼一覽表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L75: 註：綠色或黃色網底顯示之貨幣，代表該貨幣換算匯率有建檔，如欲申報無色底之貨幣請先通知本中心。
- Evidence L9: - SHA256: 0d5f17cdffc09da9a2eb6a590b2c9c399965d4c82ef32c7502e4e31076f63caa
- Evidence L4: - 分類: trade-repository

## 084. (表C)境外結構型商品發行及保證機構代號一覽表

- System/category: `trade-repository`
- Updated/effective: 2026-06-25
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/084_trade-repository_表C_境外結構型商品發行及保證機構代號一覽表.ods`
- Searchable text: `assets/extracted-text/084_表C_境外結構型商品發行及保證機構代號一覽表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L14: 【表C】境外結構型商品發行及保證機構代號一覽表 115.06
- Evidence L9: - SHA256: 09b9580084f5c8e0008ea762f94f1f50d2ea2f56d5384b00a8d8d7995090e790
- Evidence L35: ABN AMRO FX Note (Series 3) Ltd

## 085. 測試環境使用申請表.doc

- System/category: `trade-repository`
- Updated/effective: 2025-04-28
- Official entry: https://dsp.tpex.org.tw/web/system/tr.php
- Original file: `assets/source-files/085_trade-repository_測試環境使用申請表.doc`
- Searchable text: `assets/extracted-text/085_測試環境使用申請表.txt`
- Route: `emerging-bonds-and-derivatives.md`

- Evidence L46: 衍生性商品交易資訊儲存庫(TR) ：請填寫7碼「機構代號」。
- Evidence L49: 興櫃股票(含黃金、開放式基金)改帳作業平台：請填寫4碼「券商代號」。
- Evidence L50: 興櫃雲端備援終端機：請填寫4碼「券商代號」。

## 086. UserGuide.pdf

- System/category: `etf-rfq`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/etfrfq.php
- Original file: `assets/source-files/086_etf-rfq_UserGuide.pdf`
- Searchable text: `assets/extracted-text/086_UserGuide.txt`
- Route: `trading-markets.md`

- Evidence L85: 二、功能說明 :1. 使用者登入分兩階段登入：a. 第一階段帳號/密碼驗證：輸入使用者帳號及密碼，驗證成功後則透過SMS或EMAIL即時系統發送OPT驗證碼。b. 第二階段OPT驗證：輸入系統發送的驗證碼，驗證成功後方可登入至首頁畫面。2. 若輸入5次錯誤密碼會鎖住帳號禁止登入，待15分鐘後便可重新登入。
- Evidence L220: 絕」2 「序號」之規則 1. 依回應順序編排號碼( 共六碼 ) 。e.g.0001之詢價單詢價對象為全市場，第一回應者為甲證券，則此筆單號為000101，第二回應者為丁證券，則此筆單號為0001022. 詢價序號的排序方式：網頁重新整理時，按照詢價單序號之前四碼排序。3 詢價單計時時間 計時時間為「5分鐘」，詢價單送出後，開始計時5分鐘，5分鐘內無回應，系統自動取消該筆詢價單。
- Evidence L297: 3 價格與申報日輸入 1. 價格格式：5位整數2位小數。2. 申報日：T日或T+1日，為申報鉅額買賣日期。4 計時 1. 收到詢價單後，開始計時5分鐘，於計時時間內未回應或拒

## 087. ETFRFQLoginDoc.pdf

- System/category: `etf-rfq`
- Updated/effective: not stated
- Official entry: https://dsp.tpex.org.tw/web/system/etfrfq.php
- Original file: `assets/source-files/087_etf-rfq_ETFRFQLoginDoc.pdf`
- Searchable text: `assets/extracted-text/087_ETFRFQLoginDoc.txt`
- Route: `trading-markets.md`

- Evidence L43: 註二：驗證碼輸入錯誤，重新輸入接收到的驗證碼即可
- Evidence L9: - SHA256: 5d93a20617ba82d98de066fb9bc08e0455f5b0a8a4263ce2fc85793cd1cf7a86
- Evidence L24: 一、登入操作說明：1. 開

## 088. 測試環境使用申請表.doc

- System/category: `etf-rfq`
- Updated/effective: 2025-04-28
- Official entry: https://dsp.tpex.org.tw/web/system/etfrfq.php
- Original file: `assets/source-files/088_etf-rfq_測試環境使用申請表.doc`
- Searchable text: `assets/extracted-text/088_測試環境使用申請表.txt`
- Route: `trading-markets.md`

- Evidence L46: 衍生性商品交易資訊儲存庫(TR) ：請填寫7碼「機構代號」。
- Evidence L49: 興櫃股票(含黃金、開放式基金)改帳作業平台：請填寫4碼「券商代號」。
- Evidence L50: 興櫃雲端備援終端機：請填寫4碼「券商代號」。

## 089. 上櫃股票IP行情網路規格書(V.12.19 TCPIP)(115年12月07日生效)

- System/category: `market-data`
- Updated/effective: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/089_market-data_上櫃股票IP行情網路規格書_V.12.19_TCPIP_115年12月07日生效.pdf`
- Searchable text: `assets/extracted-text/089_上櫃股票IP行情網路規格書_V.12.19_TCPIP_115年12月07日生效.txt`
- Route: `protocols-and-market-data.md`

- Evidence L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- Evidence L86: 2、 新增格式十二：新編櫃買指數資料
- Evidence L127: 上櫃產業類別增加「32：文化創意業」 ，調整格式三傳輸

## 090. 上櫃股票IP行情網路規格書(V.12.18 TCPIP)(115年05月18日生效)

- System/category: `market-data`
- Updated/effective: 115.05.06
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/090_market-data_上櫃股票IP行情網路規格書_V.12.18_TCPIP_115年05月18日生效.pdf`
- Searchable text: `assets/extracted-text/090_上櫃股票IP行情網路規格書_V.12.18_TCPIP_115年05月18日生效.txt`
- Route: `protocols-and-market-data.md`

- Evidence L84: V .09.04 99/03 修改 1、 修改格式一 ： 上櫃股票個股基本資料 ， 增加其他資料
- Evidence L86: 2、 新增格式十二：新編櫃買指數資料
- Evidence L127: 上櫃產業類別增加「32：文化創意業」 ，調整格式三傳輸

## 091. 櫃檯買賣IP行情網路規格書(5.4p版)(115年12月07日生效)

- System/category: `market-data`
- Updated/effective: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/091_market-data_櫃檯買賣IP行情網路規格書_5.4p版_115年12月07日生效.pdf`
- Searchable text: `assets/extracted-text/091_櫃檯買賣IP行情網路規格書_5.4p版_115年12月07日生效.txt`
- Route: `protocols-and-market-data.md`

- Evidence L39: 格式一 : 參考價 ................................................. 12
- Evidence L40: 格式二 : 債券等殖成交資訊 ....................................... 13
- Evidence L41: 格式三 : 五分鐘行情 ............................................. 14

## 092. 櫃檯買賣IP行情網路規格書(5.4o版)(115年06月15日生效)

- System/category: `market-data`
- Updated/effective: 115.03.25
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/092_market-data_櫃檯買賣IP行情網路規格書_5.4o版_115年06月15日生效.pdf`
- Searchable text: `assets/extracted-text/092_櫃檯買賣IP行情網路規格書_5.4o版_115年06月15日生效.txt`
- Route: `protocols-and-market-data.md`

- Evidence L39: 格式一 : 參考價 ................................................. 12
- Evidence L40: 格式二 : 債券等殖成交資訊 ....................................... 13
- Evidence L41: 格式三 : 五分鐘行情 ............................................. 15

## 093. Main Board Stock IP Feed Specification (V.12.19 TCPIP)(Effective on December 07, 2026)

- System/category: `market-data`
- Updated/effective: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/093_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.19_TCPIP_Effective_on_December_07_2026.pdf`
- Searchable text: `assets/extracted-text/093_Main_Board_Stock_IP_Feed_Specification_V.12.19_TCPIP_Effective_on_December_07_2026.txt`
- Route: `protocols-and-market-data.md`

- Evidence L655: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 36
- Evidence L656: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 38
- Evidence L657: Format 9: Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks .............................................................. 40

## 094. Main Board Stock IP Feed Specification (V.12.18 TCPIP)(Effective on May 18, 2026)

- System/category: `market-data`
- Updated/effective: 115.05.06
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/094_market-data_Main_Board_Stock_IP_Feed_Specification_V.12.18_TCPIP_Effective_on_May_18_2026.pdf`
- Searchable text: `assets/extracted-text/094_Main_Board_Stock_IP_Feed_Specification_V.12.18_TCPIP_Effective_on_May_18_2026.txt`
- Route: `protocols-and-market-data.md`

- Evidence L631: Format 7: Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ......................................................................... 35
- Evidence L632: Format 8: Trading Order Statistics Information on Fixed-price Trading for (TPEx) Main Board Stocks ................................................... 37
- Evidence L633: Format 9: Information on Fixed-price Trading of Single Stocks for (TPEx) Main Board Stocks .............................................................. 39

## 095. TPEx IP Feed Network Specifications(5.4p)(Effective on December 07, 2026)

- System/category: `market-data`
- Updated/effective: 115.06.09
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/095_market-data_TPEx_IP_Feed_Network_Specifications_5.4p_Effective_on_December_07_2026.pdf`
- Searchable text: `assets/extracted-text/095_TPEx_IP_Feed_Network_Specifications_5.4p_Effective_on_December_07_2026.txt`
- Route: `protocols-and-market-data.md`

- Evidence L871: is fixed 0 (does not mean to delete).
- Evidence L4706: 2. Transmission of specific files (Fixed Filecode)
- Evidence L4708: Download Operation” using the fixed Filecode. (see Appendix 3 for specific file

## 096. TPEx IP Feed Network Specifications(5.4o)(Effective on June 15, 2026)

- System/category: `market-data`
- Updated/effective: 115.03.25
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/096_market-data_TPEx_IP_Feed_Network_Specifications_5.4o_Effective_on_June_15_2026.pdf`
- Searchable text: `assets/extracted-text/096_TPEx_IP_Feed_Network_Specifications_5.4o_Effective_on_June_15_2026.txt`
- Route: `protocols-and-market-data.md`

- Evidence L844: is fixed 0 (does not mean to delete).
- Evidence L4685: 2. Transmission of specific files (Fixed Filecode)
- Evidence L4687: Download Operation” using the fixed Filecode. (see Appendix 3 for specific file

## 097. 櫃檯買賣IP行情網路簡介

- System/category: `market-data`
- Updated/effective: 108.01.14
- Official entry: https://dsp.tpex.org.tw/web/system/trainsmit.php
- Original file: `assets/source-files/097_market-data_櫃檯買賣IP行情網路簡介.pdf`
- Searchable text: `assets/extracted-text/097_櫃檯買賣IP行情網路簡介.txt`
- Route: `protocols-and-market-data.md`

- Evidence L114: 註：L01、L02、Q01、F11 等訊息格式請參照本中心公告之櫃檯買賣 IP 行情網路規格書
- Evidence L155: 註：數字型態欄位一律右靠左補 0
- Evidence L187: 「88」:櫃檯買賣 IP 行情網路

## 098. 全天候交易測試申請及異動程序

- System/category: `integration`
- Updated/effective: 106.11.24
- Official entry: https://dsp.tpex.org.tw/web/system/integration.php
- Original file: `assets/source-files/098_integration_全天候交易測試申請及異動程序.docx`
- Searchable text: `assets/extracted-text/098_全天候交易測試申請及異動程序.txt`
- Route: `protocols-and-market-data.md`

- Evidence L220: 註二：平日下午測試環境開放時間為每一營業日下午3點至6點。
- Evidence L221: 註三：全天候測試環境開放時間為每日(含例假日)上午7點至下午11點。
- Evidence L226: (一)、Target ID：SM01-債券SM02-衍生性交易SM03-興櫃 (櫃買中心之FIX ID)

## 099. 交易暨行情傳輸網路線路申請及異動程序

- System/category: `integration`
- Updated/effective: 109.02.03
- Official entry: https://dsp.tpex.org.tw/web/system/integration.php
- Original file: `assets/source-files/099_integration_交易暨行情傳輸網路線路申請及異動程序.doc`
- Searchable text: `assets/extracted-text/099_交易暨行情傳輸網路線路申請及異動程序.txt`
- Route: `protocols-and-market-data.md`

- Evidence L46: 註一『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000001.docx" 證券期貨周邊單位資訊整合案－網路整合交易線路申請表單』
- Evidence L47: 『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000002.docx" 證券期貨周邊單位資訊整合案－網路整合行情資訊線路申請表單』
- Evidence L83: 註五『 HYPERLINK "http://www.tse.com.tw/zh/brokerService/downloads/download/brokerb002_000001.docx" 證券期貨周邊單位資訊整合案－網路整合交易線路申請表單』

## 100. 證券櫃檯買賣中心核心系統資訊架構標準

- System/category: `promotion`
- Updated/effective: 108.11.22
- Official entry: https://dsp.tpex.org.tw/web/system/promotion.php
- Original file: `assets/source-files/100_promotion_證券櫃檯買賣中心核心系統資訊架構標準.docx`
- Searchable text: `assets/extracted-text/100_證券櫃檯買賣中心核心系統資訊架構標準.txt`
- Route: `protocols-and-market-data.md`

- Evidence L71: FIX 4.4、TMP電文格式
- Evidence L74: FAST1.1、TMP電文格式
- Evidence L9: - SHA256: c651c9a20cf89a7ef7245ab3f3091c69268b79cb3302a58423350c05fa95f859
