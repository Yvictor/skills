# TAIFEX System Design Checklists

## Trading gateway

- Product, contract month/series, session, account and position effect are explicit.
- Session logon, sequence, resend/replay, duplicate handling, COD, mass cancel and kill switch follow the selected TMP/FIX version.
- Order acknowledgement, reject, execution, correction and reconciliation states are separate.

## Position, margin and clearing

- Position creation/offset, combination, transfer, exercise/assignment and settlement are modeled explicitly.
- Initial/maintenance/clearing margin, collateral, realized P&L and default resources are not conflated.
- Clearing-member and FCM responsibilities are distinct.

## Market data and files

- Aggregate, tick-by-tick and customized-product feeds are separately versioned.
- Sequence gap, duplicate, out-of-order, snapshot/recovery, failover and cutover are tested.
- SFTP/file schemas, encoding, delivery schedule and reconciliation are pinned.

## Provenance/access

- Record detail-page ID, attachment URL, update/effective date, retrieval date and SHA-256.
- Public documentation is not production entitlement; retain credentials and network approvals outside the corpus.
