# Reviewer notes for astra_fill_066

| Card | Annotation to review |
|---|---|
| `ac-fill-test-000140` | The SMS gateway message contains an API key and no PII. The twelve-digit case number and sixteen-digit payment reference are both negatives. |
| `ac-fill-test-000143` | The IP address is the student’s only PII. The ticket reference is a negative, and the password is a separate secret. |
| `ac-fill-test-000147` | The residence lookup uses the assigned citizen ID and IP address. The officer’s login is a separate username. The second citizen ID is a documentation example marked `disclosed: false`. |
