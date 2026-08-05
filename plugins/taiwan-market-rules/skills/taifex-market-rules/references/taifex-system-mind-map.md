# TAIFEX Trading and Clearing Mind Map

```mermaid
flowchart TD
  T["TAIFEX official corpus: 180 attachments"]
  T --> C["Contracts and trading rules"]
  T --> O["Orders / TMP / FIX / execution"]
  T --> P["Positions / limits / margin"]
  T --> CL["Clearing / settlement / default"]
  T --> M["Aggregate / tick / customized feeds"]
  T --> X["Testing / change / backup"]
  T --> OTC["OTC CCP / portal / SFTP"]
  O --> POS["Execution creates or offsets position"]
  POS --> P
  P --> CL
  M --> REC["Independent sequencing and recovery"]
```

## Corpus counts

| Category | Documents |
| --- | ---: |
| change-briefing | 12 |
| clearing-form | 34 |
| clearing-rule | 23 |
| information-rule | 8 |
| otc-clearing | 16 |
| technical | 22 |
| trading-rule | 65 |

## Ambiguity map

| Term | Required split |
| --- | --- |
| 保證金 | customer, FCM, or clearing-member level; initial/maintenance/clearing/collateral |
| 回報 | order ack/reject, execution report, file delivery, regulatory report, or clearing response |
| API | TMP/FIX socket, MTS WEB API, portal, SFTP, or public web data |
| 結算 | daily clearing/P&L, expiry settlement, exercise/assignment, collateral, or default |
| 股票期貨 | TAIFEX derivative contract; not a TWSE/TPEx cash-equity order |
