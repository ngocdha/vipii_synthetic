# Reviewer notes for astra_fill_068

| Card | Annotation to review |
|---|---|
| `ac-fill-test-000159` | The student ID and birth date share a slash, and the insurance number follows without a label. Check the reference to household coverage against the assigned `SV` prefix, which the generator uses for students. |
| `ac-fill-test-000162` | The payroll JSON masks three digits of the tax code and shows the last six digits of the social insurance number. Net pay is personal financial information. The bank account is mentioned without a value. |
| `ac-fill-test-000167` | The undelimited lowercase licence plate is the only PII. The nine-digit form number and the case reference are both negatives. |
