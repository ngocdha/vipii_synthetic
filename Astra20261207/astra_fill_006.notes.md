# Reviewer notes for astra_fill_006

| Card | Annotation to review |
|---|---|
| `ac-fill-dev-000020` | CSV rows B1 and B2 hold the two halves of one driver’s licence number. Both spans share a reference and normalize to the full pack value. The 12-digit payment reference in row D2 has a negative tag. |
| `ac-fill-dev-000022` | The authentication log contains a password and an API key. The request and payment references resemble a phone and a card number. Both have negative tags, and the log has zero PII spans. |
| `ac-fill-dev-000024` | The caller gives a card number and phone number on either side of a slash. The expiry and PIN have separate secret tags. |
