# TPEx Rule Model

Model every answer as a scoped tuple:

`market/system × product × actor/account × lifecycle × business action × protocol/file × version/effective date`

## Required distinctions

1. **Market/system**: 上櫃等價、興櫃、債券、衍生性商品、TR、ETF RFQ and market data are separate systems.
2. **Lifecycle**: account eligibility, order entry, acknowledgement, execution, post-trade correction, settlement, and default repair are not interchangeable.
3. **Business versus encoding**: an AP-CODE, FIX tag, file field, or message value encodes a workflow but does not alone establish legal eligibility.
4. **Version time**: the corpus can contain current and future-effective specifications. State the effective date and do not silently merge versions.
5. **Cross-market ownership**: TPEx terminology can resemble TWSE or TAIFEX terminology. Preserve the owning institution and verify both sources before comparing.

## Evidence ladder

Use the official source page for currency, the attachment and SHA-256 snapshot for exact content, extracted text for search, and synthesized guides only for routing. For production or compliance decisions, re-open the current official publication.
