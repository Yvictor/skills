# Taiwan Cross-Market System Map

```mermaid
flowchart TD
  Q["Taiwan market question"] --> P{"What is being traded?"}
  P -->|"上市/集中市場 security"| TWSE["TWSE: 48 broker manuals"]
  P -->|"上櫃/興櫃/bond/TPEx system"| TPEX["TPEx: 100 system documents"]
  P -->|"futures/options contract"| TAIFEX["TAIFEX: 180 technical, rule, form, CCP documents"]
  TWSE --> SEC["Account → order → execution → securities settlement/repair"]
  TPEX --> SEC
  TAIFEX --> DER["Contract → order/execution → position → margin → clearing/settlement"]
  SEC --> PROTO["FIX/host/file/feed are encoding and transport layers"]
  DER --> PROTO
  PROTO --> VERIFY["Pin owner, document, version/effective date, and official URL"]
```

## High-risk terminology boundaries

- **借券/融券**: securities borrowing, short sale, tender borrow/purchase, and settlement-shortfall repair are different workflows. TAIFEX futures positions do not inherit these semantics.
- **保證金**: securities credit collateral and derivatives margin are different domain models.
- **回報**: order acknowledgement, execution report, file delivery, regulatory filing, and clearing response are different channels and states.
- **行情**: owner, product/feed family, transport, version, sequencing, and recovery must all be identified.
- **FIX/API**: a shared protocol name does not make tags, sessions, business eligibility, or operational controls identical.
- **股票期貨**: route by the traded derivative contract to TAIFEX, not by the stock underlying to TWSE/TPEx.

## Comparison procedure

1. Split the question into product/venue, actor/account, lifecycle, and interface.
2. Read every relevant exchange-specific `SKILL.md` and its domain matrix.
3. Select exact source attachments by version/effective date.
4. Compare concepts, encodings, exceptional procedures, and engineering effects separately.
5. Cite each conclusion to its owner; label cross-source conclusions as inference.
