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
| 借券賣出、融券賣出 | TWSE or TPEx | Identify listed/OTC venue and account/business type | A sell-side flag does not by itself prove that borrowing, eligibility, or settlement has completed |
| 股票期貨、股票選擇權 | TAIFEX | `taifex-market-rules` | The underlying is a stock, but the traded product is a futures/options contract |
| 錯帳、更正帳號 | All three, with different procedures | Identify venue and pre/post-trade lifecycle | Do not treat it as an ordinary order amendment |
| 違約 | TWSE/TPEx investor or broker settlement; TAIFEX trader/member/clearing | Identify actor and lifecycle | Default waterfalls and responsible parties differ materially |
| API | Any of the three | Name actual interface | FIX/TMP sockets, files/SFTP, MTS WEB API, HTTP server APIs, and data feeds are not interchangeable |

## Comparison checklist

For cross-market answers, compare product eligibility, order/session behavior, account or position model, execution reporting, settlement/clearing, exceptional handling, protocol encoding, and the latest owning source. Mark shared infrastructure as an implementation fact, not evidence that rules are identical.

## Corpus routing

| Owner | Snapshot coverage | Primary indexes | Architecture references |
|---|---:|---|---|
| TWSE | 48 broker-operation manuals | `../twse-market-rules/references/manual-index.md`, `manual-domain-matrix.md` | `broker-exchange-integration.md`, `twse-broker-mind-map.md` |
| TPEx | 100 system documents | `../tpex-market-rules/references/manual-index.md`, `manual-domain-matrix.md` | `broker-exchange-integration.md`, `tpex-broker-mind-map.md` |
| TAIFEX | 180 technical/rule/form/CCP documents | `../taifex-market-rules/references/manual-index.md`, `manual-domain-matrix.md` | `broker-exchange-integration.md`, `taifex-system-mind-map.md` |

Counts describe the checked-in snapshot, not a guarantee that no later official publication exists. Re-run the owning skill's discovery pipeline when currency matters.
