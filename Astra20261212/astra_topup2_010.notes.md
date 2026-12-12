# Reviewer notes for astra_topup2_010

| Card | Annotation to review |
|---|---|
| `ac-topup2-test-000005` | Danh’s name (twice), email and card number 4064-0610-0436-8129 are tagged; the card number stands on its own line after Tien coc chi tru giup em vao day, with no card word. The W V12 is benign: the sender line writes tran bao Danh, which mixes casing within the name, but the check counts it as title case like Danh. The travel visa is written thi thuc. |
| `ac-topup2-test-000008` | Yến’s name, split phone, national ID, email, username (twice), IP 222.66.204.77, address and water account are tagged in a seed-data SQL log, disclosed under the writers’ rule for pack values in test data; the IP has no keyword. 16B84394 (plate shape) is the locker code assigned to the flat, which fits. MX702K and HD-T8-6274 are negatives. |
| `ac-topup2-test-000009` | Quang’s masked phone, IMEI tail 780380, IP 222.153.188.155 and email are tagged under neutral keys f1–f4, so none has a keyword. OTP 223267 is a secret; the request code is a negative. |
