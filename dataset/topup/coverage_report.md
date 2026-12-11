# Fable top-up coverage

205 Fable cards on top of the 2000 cards of the seed and fill plans, for the regex labels the fill leaves under the floors of GENERATION_GUIDELINE.md §12. Written by `dataset/tools/fill_plan.py topup --write`; the target is the floor times 1.15.

Records on disk when it was written: 1678; cards not yet generated: gemini-4-neon dev 5, gemini-4-neon test 4, gemini-4-neon test_ood 2, gpt-6.2-astra dev 108, gpt-6.2-astra test 146, gpt-6.2-astra test_ood 57. Those count at their model's yield on its fill records, and the top-up cards at Fable's.

## Cards per split

| Split | Cards | Batches | Fable records after the top-up | Split after the top-up |
|---|---:|---:|---:|---:|
| dev | 56 | 8 | 360 + 56 = 416 | 900 + 56 = 956 |
| test | 123 | 17 | 320 + 123 = 443 | 800 + 123 = 923 |
| test_ood | 26 | 5 | 120 + 26 = 146 | 300 + 26 = 326 |
| total | 205 | 30 | 1005 | 2205 |

Cards per split: dev 44 (packing estimate 35, seed 0); test 87 (packing estimate 76, seed 2); test_ood 14 (packing estimate 11, seed 1).

## Regex labels

Disclosed person-owned spans: on disk + estimate for the pending cards = projected; then + top-up cards requiring the label (slots asked) × Fable's yield → estimate / target. Scenarios: distinct scenarios of the top-up cards with the label.

| Label | Fable yield | dev | test | test_ood |
|---|---:|---|---|---|
| NATIONAL_ID | 1.52 | 162 + 10 (0) → 177 / 69 (7) | 220 + 18 (0) → 248 / 115 (11) | 71 + 2 (0) → 74 / 23 (2) |
| PHONE | 1.46 | 420 + 12 (0) → 437 / 69 (8) | 404 + 27 (0) → 443 / 115 (14) | 187 + 4 (0) → 192 / 23 (3) |
| EMAIL | 1.63 | 259 + 8 (0) → 272 / 69 (8) | 193 + 20 (0) → 226 / 115 (18) | 100 + 3 (0) → 104 / 23 (3) |
| CARD_NUMBER | 1.36 | 66 + 3 (3) → 70 / 69 (3) | 97 + 14 (14) → 116 / 115 (3) | 21 + 2 (2) → 24 / 23 (1) |
| IP_ADDRESS | 1.35 | 53 + 12 (12) → 70 / 69 (6) | 85 + 23 (23) → 116 / 115 (13) | 19 + 4 (4) → 24 / 23 (4) |
| BANK_ACCOUNT | 1.53 | 122 / 69 | 91 + 5 (1) → 99 / 92 (3) | 54 + 2 (0) → 57 / 23 (2) |
| DATE_OF_BIRTH | 1.29 | 219 + 7 (0) → 228 / 69 (7) | 179 + 11 (0) → 193 / 92 (8) | 62 + 4 (0) → 67 / 23 (2) |
| PASSPORT | 1.41 | 64 + 4 (4) → 69 / 69 (3) | 83 + 7 (7) → 93 / 92 (3) | 23 / 23 |
| DRIVER_LICENSE | 1.29 | 66 + 6 (3) → 74 / 69 (3) | 77 + 13 (12) → 94 / 92 (4) | 25 / 23 |
| LICENSE_PLATE | 1.31 | 55 + 11 (11) → 70 / 69 (5) | 76 + 12 (12) → 92 / 92 (6) | 27 / 23 |
| TAX_CODE | 1.12 | 64 + 5 (5) → 70 / 69 (4) | 79 + 12 (12) → 93 / 92 (7) | 19 + 4 (4) → 24 / 23 (4) |
| SOCIAL_INSURANCE | 1.31 | 57 + 10 (10) → 70 / 69 (7) | 67 + 20 (20) → 93 / 92 (6) | 17 + 5 (5) → 24 / 23 (2) |
| HEALTH_INSURANCE | 1.50 | 61 + 6 (6) → 70 / 69 (4) | 83 + 6 (6) → 92 / 92 (4) | 24 / 23 |
| OLD_NATIONAL_ID | 1.34 | 63 + 5 (5) → 70 / 69 (3) | 91 + 1 (1) → 93 / 92 (1) | 26 / 23 |

## Secrets

On disk + pending cards requiring the kind + top-up cards requiring it = estimate / target.

| Kind | dev | test | test_ood |
|---|---|---|---|
| otp | 56 + 5 + 5 = 66 / 29 | 53 + 11 + 5 = 69 / 29 | 27 + 2 + 0 = 29 / 0 |
| pin | 18 + 11 + 0 = 29 / 29 | 25 + 8 + 1 = 34 / 29 | 1 + 0 + 0 = 1 / 0 |
| cvv | 25 + 5 + 2 = 32 / 29 | 19 + 11 + 3 = 33 / 29 | 1 + 1 + 0 = 2 / 0 |
| card_expiry | 28 + 4 + 1 = 33 / 29 | 29 + 13 + 8 = 50 / 29 | 2 + 0 + 0 = 2 / 0 |
| password | 23 + 10 + 0 = 33 / 29 | 21 + 10 + 1 = 32 / 29 | 1 + 0 + 2 = 3 / 0 |
| api_key | 21 + 10 + 2 = 33 / 29 | 19 + 12 + 5 = 36 / 29 | 0 + 0 + 2 = 2 / 0 |

## Cards

- dev: rare labels per card {0: 12, 1: 26, 2: 18}; `ctx_kw: none` on 10 of 31 cards with a tier B label (target 30%); confusables on 35; lengths {'medium': 28, 'short': 28}
- test: rare labels per card {0: 36, 1: 66, 2: 21}; `ctx_kw: none` on 24 of 67 cards with a tier B label (target 35%); confusables on 68; lengths {'medium': 62, 'short': 61}
- test_ood: rare labels per card {0: 12, 1: 13, 2: 1}; `ctx_kw: none` on 4 of 11 cards with a tier B label (target 30%); confusables on 17; lengths {'medium': 14, 'short': 12}
- Extra forms: partial 17, masked 11, obfuscated 4, split 4
- Packs whose TAX_CODE or SOCIAL_INSURANCE is the citizen ID number (dual role): 20
- test_ood cards by held-out value: fmt=ocr 4, fmt=code 9, domain=insurance 10, form=obfuscated 4

## Technical look-alikes

60 PII-free cards in technical formats, each with three machine-made look-alikes shaped like a regex label and a machine-made ref_id: dev 12, test 36, test_ood 12.

- Formats: log 18, json 18, table_csv 18, code 6
- Look-alikes: a Unix time in seconds (SOCIAL_INSURANCE) 49, a numeric job, batch, request or message ID in a log line, JSON field or table column (NATIONAL_ID) 48, a four-part software, firmware or app version or build number (IP_ADDRESS) 42, a Unix time in milliseconds (CARD_NUMBER) 41
- ref_id: trace ID 19, UUID 17, commit hash 14, request ID 10
- With a secret: 6
- PII-free share after the top-up: dev 278 of 956 (29%), test 208 of 923 (23%), test_ood 73 of 326 (22%)

## Scenarios

- The top-up uses 94 scenarios, 8 of them added for it (sc-fill-075, sc-fill-076, sc-fill-077, sc-fill-078, sc-fill-079, sc-fill-080, sc-fill-081, sc-fill-082); the most used now has 8 cards (cap 8); over the cap: none

## Personas

- 144 personas, 127 never used before; 0 cards use a persona already used on the other side

## Batches

- dev: `fable_topup_001`, `fable_topup_002`, `fable_topup_003`, `fable_topup_004`, `fable_topup_005`, `fable_topup_006`, `fable_topup_007`, `fable_topup_008`
- test: `fable_topup_009`, `fable_topup_010`, `fable_topup_011`, `fable_topup_012`, `fable_topup_013`, `fable_topup_014`, `fable_topup_015`, `fable_topup_016`, `fable_topup_017`, `fable_topup_018`, `fable_topup_019`, `fable_topup_020`, `fable_topup_021`, `fable_topup_022`, `fable_topup_023`, `fable_topup_024`, `fable_topup_025`
- test_ood: `fable_topup_026`, `fable_topup_027`, `fable_topup_028`, `fable_topup_029`, `fable_topup_030`

## Axis coverage of the top-up cards

205 cards. Scenarios used: 94. Format fallbacks (scenario did not list the card's fmt): 1.

### Axis values (count, share, target share)

- **fmt**: chat_turn 33 (16%, target 22%), multi_turn 13 (6%, target 10%), support_ticket 14 (7%, target 10%), email 12 (6%, target 8%), sms_zalo 10 (5%, target 8%), json 29 (14%, target 8%), table_csv 26 (13%, target 5%), log 25 (12%, target 4%), form 10 (5%, target 6%), code 9 (4%, target 3%), ocr 4 (2%, target 3%), llm_output 11 (5%, target 8%), document 9 (4%, target 5%)
- **domain**: telecom 13 (6%, target 18%), banking 14 (7%, target 14%), ecommerce 35 (17%, target 14%), healthcare 13 (6%, target 8%), hr 25 (12%, target 8%), education 12 (6%, target 5%), gov 32 (16%, target 8%), realestate_utilities 15 (7%, target 5%), insurance 10 (5%, target 4%), legal 25 (12%, target 4%), general_llm 11 (5%, target 12%)
- **register**: formal 68 (33%, target 25%), neutral 76 (37%, target 30%), chat 41 (20%, target 30%), teencode_heavy 20 (10%, target 15%)
- **diacritics**: full 113 (55%, target 55%), none 52 (25%, target 25%), mixed 31 (15%, target 15%), telex_leftover 9 (4%, target 5%)
- **casing**: normal 123 (60%, target 60%), lower 51 (25%, target 25%), upper 15 (7%, target 8%), mixed 16 (8%, target 7%)
- **num_fmt**: plain 85 (41%, target 38%), dotted 31 (15%, target 15%), spaced 43 (21%, target 20%), dashed 17 (8%, target 8%), intl 14 (7%, target 12%), mixed 15 (7%, target 7%)
- **ctx_kw**: formal 60 (29%, target 30%), abbrev 59 (29%, target 30%), teencode 17 (8%, target 15%), english 20 (10%, target 10%), none 49 (24%, target 15%)
- **code_switch**: none 114 (56%, target 55%), light 54 (26%, target 25%), heavy 23 (11%, target 10%), english_carrier 14 (7%, target 10%)
- **density**: zero 60 (29%, target 25%), single 24 (12%, target 20%), medium 68 (33%, target 30%), dense 32 (16%, target 15%), overlapping 21 (10%, target 10%)
- **length**: short 101 (49%, target 40%), medium 104 (51%, target 35%), long 0 (0%, target 18%), xlong 0 (0%, target 7%)
- **address_era**: pre_2025 8 (57%, target 40%), post_2025 6 (43%, target 50%), both 0 (0%, target 10%)

### Forms

- complete 145, partial 17, masked 11, obfuscated 4, split 4

### Labels required

Cards requiring each label, and that label's share of all required labels against its share of the span quota. The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.

- PERSON: 81 cards (17.4% of required labels, quota share 16.5%)
- PHONE: 43 cards (9.2% of required labels, quota share 13.7%)
- ADDRESS: 14 cards (3.0% of required labels, quota share 8.2%) LOW
- NATIONAL_ID: 30 cards (6.5% of required labels, quota share 6.9%)
- EMAIL: 31 cards (6.7% of required labels, quota share 6.9%)
- DATE_OF_BIRTH: 22 cards (4.7% of required labels, quota share 5.5%)
- BANK_ACCOUNT: 7 cards (1.5% of required labels, quota share 5.5%) LOW
- TAX_CODE: 21 cards (4.5% of required labels, quota share 3.3%)
- OTHER_ID: 8 cards (1.7% of required labels, quota share 3.3%) LOW
- LICENSE_PLATE: 23 cards (4.9% of required labels, quota share 2.2%)
- CARD_NUMBER: 19 cards (4.1% of required labels, quota share 2.2%)
- USERNAME: 21 cards (4.5% of required labels, quota share 2.2%)
- ORGANIZATION: 5 cards (1.1% of required labels, quota share 2.2%) LOW
- HEALTH: 1 cards (0.2% of required labels, quota share 1.6%) LOW
- FINANCIAL_INFO: 3 cards (0.6% of required labels, quota share 1.6%) LOW
- AGE: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- GENDER: 1 cards (0.2% of required labels, quota share 1.6%) LOW
- JOB_TITLE: 3 cards (0.6% of required labels, quota share 1.6%) LOW
- OLD_NATIONAL_ID: 6 cards (1.3% of required labels, quota share 1.4%)
- PASSPORT: 11 cards (2.4% of required labels, quota share 1.4%)
- SOCIAL_INSURANCE: 35 cards (7.5% of required labels, quota share 1.1%)
- HEALTH_INSURANCE: 12 cards (2.6% of required labels, quota share 1.1%)
- LOCATION: 0 cards (0.0% of required labels, quota share 1.1%) LOW
- DRIVER_LICENSE: 19 cards (4.1% of required labels, quota share 0.8%)
- IP_ADDRESS: 39 cards (8.4% of required labels, quota share 0.8%)
- DEVICE_ID: 5 cards (1.1% of required labels, quota share 0.8%)
- ETHNICITY: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- RELIGION: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- NATIONALITY: 2 cards (0.4% of required labels, quota share 0.8%) LOW
- MARITAL_STATUS: 2 cards (0.4% of required labels, quota share 0.8%) LOW
- POLITICAL_VIEW: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- SEXUAL_ORIENTATION: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- CRIMINAL_RECORD: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- BIOMETRIC: 1 cards (0.2% of required labels, quota share 0.3%)

### Pairwise coverage

1209 of 1491 compatible value pairs appear at least once; the least covered pair appears 0 times.
- missing: fmt=chat_turn with domain=telecom
- missing: fmt=chat_turn with domain=banking
- missing: fmt=chat_turn with domain=healthcare
- missing: fmt=multi_turn with domain=telecom
- missing: fmt=multi_turn with domain=banking
- missing: fmt=multi_turn with domain=hr
- missing: fmt=multi_turn with domain=insurance
- missing: fmt=multi_turn with domain=legal
- missing: fmt=multi_turn with domain=general_llm
- missing: fmt=support_ticket with domain=banking
- missing: fmt=support_ticket with domain=healthcare
- missing: fmt=support_ticket with domain=hr
- missing: fmt=support_ticket with domain=realestate_utilities
- missing: fmt=support_ticket with domain=insurance
- missing: fmt=support_ticket with domain=general_llm
- missing: fmt=email with domain=telecom
- missing: fmt=email with domain=realestate_utilities
- missing: fmt=email with domain=legal
- missing: fmt=sms_zalo with domain=telecom
- missing: fmt=sms_zalo with domain=banking
- missing: fmt=sms_zalo with domain=healthcare
- missing: fmt=sms_zalo with domain=hr
- missing: fmt=sms_zalo with domain=realestate_utilities
- missing: fmt=sms_zalo with domain=insurance
- missing: fmt=sms_zalo with domain=general_llm
- missing: fmt=json with domain=realestate_utilities
- missing: fmt=log with domain=education
- missing: fmt=log with domain=gov
- missing: fmt=log with domain=general_llm
- missing: fmt=form with domain=telecom

### Other

- Cards with a planted name collision: 4
- PII-free cards: 60
- Distinct personas: 144
- Persona age: under 15 on 6 cards, 15 to 17 on 3, adult on 136
- Persona outside the age range its scenario asks for: 0 cards
- Cards with further people in the pack: 51
- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: 13 of 14
