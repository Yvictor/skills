# TPEx Broker and Market-System Mind Map

```mermaid
flowchart TD
  TPEx["TPEx official corpus: 100 attachments"]
  TPEx --> REG["上櫃股票 / regular-stock"]
  TPEx --> EMG["興櫃 / emerging"]
  TPEx --> BOND["債券 / bond"]
  TPEx --> DER["衍生品與 TR"]
  TPEx --> RFQ["ETF RFQ"]
  TPEx --> DATA["行情、網路、整合"]
  REG --> ORDER["等價、零股、盤後、鉅額、定期定額"]
  REG --> RISK["信用、借券、標借/標購、違約、改帳"]
  REG --> PROTO["FIX、主機連線、回報、檔案"]
  DER --> REPORT["申報格式、機構代號、Web/API、操作手冊"]
  DATA --> VERSION["現行版與未來生效版分流"]
```

## Corpus counts

| Category | Documents |
| --- | ---: |
| bond | 2 |
| derivatives | 4 |
| emerging-account-change | 5 |
| emerging-stock | 5 |
| etf-rfq | 3 |
| integration | 2 |
| market-data | 9 |
| promotion | 1 |
| regular-stock | 44 |
| trade-repository | 25 |

## Ambiguity map

| Term | Required first split |
| --- | --- |
| 借券 | credit/short sale, SBL, tender borrow/purchase, or settlement-shortfall repair |
| 回報 | order acknowledgement, execution report, secondary channel, file/report, or regulatory filing |
| 行情 | broker reference file or real-time IP feed; then select version/effective date |
| 改帳/違約 | account correction, emerging-account change, delayed settlement, or default |
| 衍生品 | TPEx OTC/reporting system versus TAIFEX exchange-traded derivatives |
