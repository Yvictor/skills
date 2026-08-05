# TPEx official source map

Use the market-system owner as the first routing key. The main portal may return HTTP 403 to automated clients, so retain both the portal and official announcement routes.

| Scope | Official source | Use |
|---|---|---|
| All computer-information systems | https://dsp.tpex.org.tw/web/system/mainboard.php | Canonical entry for documents and current downloads |
| TPEx public announcements | https://www.tpex.org.tw/ | Confirm amendments, effective dates, and attached manuals |
| Listed OTC stocks | Main portal → 上櫃股票交易系統 | Equivalent trading, odd lots, credit, lending, day trading, ETF, FIX, host connection, backup, and files |
| Emerging stocks | Main portal → 興櫃股票交易系統 | Emerging-market quotation, trading, account, report, and backup manuals |
| Bond systems | Main portal → 債券交易系統 | Dealer-negotiated bonds and bond-specific system documents |
| TPEx derivatives | Main portal → 衍生性商品交易系統 / 衍生性商品交易資訊儲存庫 | TPEx-operated derivatives and reporting; not TAIFEX contracts |
| Market data | Main portal → 行情傳輸系統 | Feed formats, transmission, recovery, and connectivity |
| Infrastructure | Main portal → 資訊整合主機 / 共置服務 | Integration, networking, and co-location |

## Common 上櫃-stock documents

Look for the current versions of 等價交易, 盤中及盤後零股, FIX 4.4, TPEx主機連線, 信用交易, 標借與補正借券, 當日沖銷, 錯帳與帳號更正, ETF, 定期定額, market-data files, backup, and execution-report documents.

## Provenance rules

- Record `exchange=TPEx`, system/category, title, version/update date, canonical page URL, attachment URL, retrieval date, and SHA-256 when files are bundled later.
- Use official TPEx domains only for authoritative claims. Search results may locate a blocked page but must not replace the official source.
- If the latest portal document and an older announcement differ, prefer the current portal version and mention the historical announcement only as change context.

## Inventory policy

`source-inventory.json` records every unique `/storage/` link from the eleven computer-information category pages. `selected=true` covers document formats and documentation archives. Executables, installers, live `.dat` feeds, and the site-wide privacy PDF remain visible with an exclusion reason but are not downloaded into the knowledge corpus.
