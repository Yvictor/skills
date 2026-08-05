# TAIFEX Rule Model

Model each answer as:

`product/contract × actor/account × trading session × order/execution state × position × margin × clearing/settlement × interface × version/effective date`

## Non-negotiable boundaries

1. An order/execution is not a position; a position is not a margin or clearing state.
2. Futures margin is not securities margin purchase, and futures positions do not use securities-borrowing semantics.
3. TMP, FIX, file transfer, market-data feeds, MTS WEB API, and OTC portal/SFTP are different interfaces.
4. Contract rules own product-specific multipliers, months, expiry, settlement and sessions; general trading rules own cross-product procedures.
5. Current and announced future versions must be kept separate by effective date.
6. Public specifications document interfaces but do not grant production/test access.

## Evidence ladder

Use official list/detail pages for currency, attachments plus SHA-256 for snapshots, extracted text for search, and synthesized guides for routing only. Recheck current TAIFEX publication before production or compliance decisions.
