# Reviewer notes for astra_fill_020

| Card | Annotation to review |
|---|---|
| `ac-fill-dev-000104` | The shop owner’s name appears with and without diacritics. The tax registration extract gives one number both the national-ID and tax-code labels. The marketplace name is a provider negative. |
| `ac-fill-dev-000106` | The bank support log captures an expiry in the card-selection event and a PIN in the caller’s quoted words. Both are tagged as secrets. The service hotline and case reference are negatives. |
| `ac-fill-dev-000108` | The tenant’s tax code and bank account appear side by side. The payment instructions use the landlord’s separate account from the pack. The handover date is a negative. The original session added the provider tag on OCB in the corrected record. [Retry](retries/astra_fill_020_r1.json) |
