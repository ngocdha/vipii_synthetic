# Reviewer notes for astra_fill_008

| Card | Annotation to review |
|---|---|
| `ac-fill-dev-000032` | The driver’s JSON application has two 12-digit fields of interest. The contract number is a reference, and the citizen ID belongs to the applicant. The bank account is mentioned without a value. |
| `ac-fill-dev-000034` | The health message has zero PII spans. The sample customer number resembles an old ID, and the request number resembles a phone. Both are tagged as references. |
| `ac-fill-dev-000036` | The passport is the email’s single PII span. The booking reference and room price have negative tags, and the card expiry and CVV have secret tags. |
