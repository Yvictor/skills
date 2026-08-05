# Taiwan market routing matrix

| Clue | Owner | Specialized skill | Common ambiguity |
|---|---|---|---|
| 上市、集中市場、TWSE、O-xxx | TWSE | `twse-market-rules` | Similar TPEx stock workflows may use different manuals or codes |
| 上櫃、興櫃、櫃買、TPEx | TPEx | `tpex-market-rules` | “店頭” can mean a TPEx market or OTC derivatives context |
| 期貨、選擇權、期交所、TAIFEX、TMP | TAIFEX | `taifex-market-rules` | Stock futures still belong to TAIFEX, not the stock venue |
| 融資、融券、借券、當沖 | Usually TWSE or TPEx | Ask venue or compare both | Never infer the venue from the concept alone |
| FIX | Any of the three | Identify endpoint and market | FIX versions, tags, session behavior, and business rules differ |
| 行情、逐筆、行情格式 | Any of the three | Identify product/feed owner | Network vocabulary does not identify the exchange |
| 債券 | Often TPEx | Confirm product/system | Futures on rates or other derivatives may belong to TAIFEX |
| 保證金、部位、SPAN、結算會員 | TAIFEX | `taifex-market-rules` | Securities credit trading is not futures margining |

## Comparison checklist

For cross-market answers, compare product eligibility, order/session behavior, account or position model, execution reporting, settlement/clearing, exceptional handling, protocol encoding, and the latest owning source. Mark shared infrastructure as an implementation fact, not evidence that rules are identical.
