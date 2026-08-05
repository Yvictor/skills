# TPEx System Design Checklists

## Trading/order integration

- Board/system and product are explicit.
- Account/actor eligibility is checked outside protocol serialization.
- Order, acknowledgement, execution report, cancel/change, replay, and reconciliation states are modeled separately.
- Idempotency and sequence-gap recovery are tested.

## Lending, credit, and settlement

- Distinguish margin short sale, securities borrowing/lending, tender borrow/purchase, and shortfall repair.
- Model inventory/availability, sale marking, collateral, settlement, return, recall, fees, and exceptions independently where applicable.
- Do not infer business permission from one message flag.

## Protocol and market data

- Separate FIX/session semantics, host connectivity, file transfer, and market-data feed transport.
- Pin message/file/feed version and effective date.
- Preserve raw messages/files for audit and replay.
- Test duplicate, out-of-order, gap, disconnect, failover, and future-version activation.

## Source control

- Record source page, attachment URL, published/effective date, download time, and SHA-256.
- Recheck current official sources before production rollout or compliance sign-off.
