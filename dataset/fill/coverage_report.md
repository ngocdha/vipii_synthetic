# Fill plan coverage

959 new cards for release v0.1, on top of 1041 generated records and kept cards. Written by `dataset/tools/fill_plan.py plan`; the split of every scenario and earlier record is in `partition.json`.

## Records per model and split

Existing (generated and kept) + new = cell.

| Model | dev | test | test_ood | Total |
|---|---|---|---|---|
| claude-fable-5-2 | 286 + 74 = 360 | 153 + 167 = 320 | 61 + 59 = 120 | 800 |
| gemini-4-neon | 284 + 76 = 360 | 147 + 173 = 320 | 69 + 51 = 120 | 800 |
| gpt-6.2-astra | 30 + 150 = 180 | 11 + 149 = 160 | 0 + 60 = 60 | 400 |
| total | 900 | 800 | 300 | 2000 |

Each split is sampled with up to 12 seeds and the first whose cards meet every target is kept: dev seed 1, test seed 0, test_ood seed 0.

## Regex labels

Disclosed, person-owned spans: those in the generated records (kept cards estimated at the label's spans per card), plus the new cards requiring the label times its spans per card. Target is the floor of GENERATION_GUIDELINE.md §12 plus 15%. Scenarios: distinct scenarios carrying the label in the split (at least 6 wanted).

| Label | spans/card | dev: have + cards → est. / target (scenarios) | test | test_ood |
|---|---|---|---|---|
| NATIONAL_ID | 1.59 | 105 + 35 → 161 / 69 (47) | 101 + 67 → 208 / 115 (52) | 32 + 22 → 67 / 23 (33) |
| PHONE | 1.89 | 307 + 73 → 445 / 69 (95) | 235 + 108 → 440 / 115 (78) | 113 + 43 → 194 / 23 (66) |
| EMAIL | 2.12 | 187 + 49 → 291 / 69 (87) | 109 + 57 → 230 / 115 (76) | 50 + 33 → 120 / 23 (53) |
| CARD_NUMBER | 1.71 | 16 + 36 → 77 / 69 (9) | 17 + 58 → 116 / 115 (12) | 12 + 7 → 24 / 23 (8) |
| IP_ADDRESS | 2.17 | 21 + 24 → 73 / 69 (14) | 35 + 37 → 115 / 115 (19) | 12 + 6 → 25 / 23 (8) |
| BANK_ACCOUNT | 2.04 | 100 + 12 → 125 / 69 (29) | 65 + 23 → 112 / 92 (20) | 32 + 16 → 65 / 23 (21) |
| DATE_OF_BIRTH | 1.47 | 131 + 36 → 184 / 69 (72) | 67 + 52 → 144 / 92 (56) | 24 + 20 → 54 / 23 (38) |
| PASSPORT | 1.54 | 17 + 35 → 70 / 69 (9) | 16 + 50 → 93 / 92 (14) | 8 + 10 → 23 / 23 (9) |
| DRIVER_LICENSE | 1.43 | 10 + 41 → 69 / 69 (9) | 16 + 53 → 92 / 92 (10) | 11 + 10 → 25 / 23 (8) |
| LICENSE_PLATE | 1.45 | 9 + 41 → 69 / 69 (9) | 14 + 54 → 93 / 92 (12) | 13 + 9 → 26 / 23 (10) |
| TAX_CODE | 1.43 | 36 + 23 → 69 / 69 (17) | 9 + 58 → 92 / 92 (15) | 4 + 14 → 24 / 23 (9) |
| SOCIAL_INSURANCE | 1.87 | 26 + 27 → 76 / 69 (10) | 17 + 41 → 94 / 92 (10) | 4 + 11 → 25 / 23 (8) |
| HEALTH_INSURANCE | 1.48 | 13 + 38 → 69 / 69 (10) | 16 + 51 → 92 / 92 (12) | 12 + 8 → 24 / 23 (10) |
| OLD_NATIONAL_ID | 1.38 | 10 + 44 → 70 / 69 (15) | 16 + 57 → 94 / 92 (16) | 10 + 11 → 25 / 23 (11) |

## Secrets

Secret spans in the generated records plus new cards requiring the kind. Target: floor 25 plus 15% in dev and test; test_ood has no floor.

| Kind | dev | test | test_ood |
|---|---|---|---|
| otp | 39 + 19 = 58 / 29 | 22 + 37 = 59 / 29 | 17 + 11 = 28 / 0 |
| pin | 0 + 29 = 29 / 29 | 0 + 29 = 29 / 29 | 0 + 1 = 1 / 0 |
| cvv | 0 + 29 = 29 / 29 | 0 + 30 = 30 / 29 | 0 + 2 = 2 / 0 |
| card_expiry | 0 + 31 = 31 / 29 | 0 + 40 = 40 / 29 | 0 + 2 = 2 / 0 |
| password | 0 + 31 = 31 / 29 | 0 + 29 = 29 / 29 | 0 + 1 = 1 / 0 |
| api_key | 0 + 29 = 29 / 29 | 0 + 29 = 29 / 29 | 0 + 0 = 0 / 0 |

## Rare labels per PII card

Rare labels: CARD_NUMBER, IP_ADDRESS, PASSPORT, DRIVER_LICENSE, LICENSE_PLATE, TAX_CODE, SOCIAL_INSURANCE, HEALTH_INSURANCE, OLD_NATIONAL_ID. At most 2 on a short or medium card, 3 on a long one.

- dev: mean 1.37, max 2, distribution {0: 11, 1: 119, 2: 95}; by model: fable 1.46 (82 on 56 cards); gemini 1.32 (75 on 57 cards); astra 1.36 (152 on 112 cards)
- test: mean 1.25, max 2, distribution {0: 14, 1: 247, 2: 106}; by model: fable 1.29 (161 on 125 cards); gemini 1.19 (155 on 130 cards); astra 1.28 (143 on 112 cards)
- test_ood: mean 0.68, max 2, distribution {0: 54, 1: 60, 2: 13}; by model: fable 0.70 (31 on 44 cards); gemini 0.71 (27 on 38 cards); astra 0.62 (28 on 45 cards)

## Keyword-free cards

- dev: `ctx_kw: none` on 54 of 180 new cards with a Tier B label (30%, target 30%)
- test: `ctx_kw: none` on 99 of 282 new cards with a Tier B label (35%, target 35%)
- test_ood: `ctx_kw: none` on 23 of 76 new cards with a Tier B label (30%, target 30%)

## Confusables, forms and dual roles

- PII cards with a confusable: 283 of 719; PII-free cards with two: 240 of 240
- Confusable shapes: NATIONAL_ID 199, PHONE 156, CARD_NUMBER 112, DATE_OF_BIRTH 100, OLD_NATIONAL_ID 83, PASSPORT 61, LICENSE_PLATE 52
- Extra forms on new cards: partial 99, masked 72, obfuscated 43, split 37
- Packs whose TAX_CODE or SOCIAL_INSURANCE is the citizen ID number (dual role): 42
- test_ood cards by held-out value: fmt=ocr 44, fmt=code 43, domain=insurance 42, form=obfuscated 43

## Scenarios

- New cards use 288 scenarios (70 of them new); the most used scenario now has 8 cards (cap 8); over the cap: none
- Scenarios whose cards fall on the wrong side: none

## Personas

- New cards use 703 personas, 685 of them never used before
- Personas used on both sides (dev and held), earlier records included: 21; among them used by a new card: 0
- Personas outside their scenario's role, of 719 PII cards: age 2 (at most 5% wanted)

## Batches

- fable: 55 (`fable_fill_001`-`fable_fill_055`), gemini: 53 (`gemini_fill_001`-`gemini_fill_053`), astra: 120 (`astra_fill_001`-`astra_fill_120`)
- Pilots: `_fill_001` dev, `_fill_002` test, `_fill_003` test_ood for each model, all short or medium.

## Axis coverage of the new cards

959 cards. Scenarios used: 288. Format fallbacks (scenario did not list the card's fmt): 0.

### Axis values (count, share, target share)

- **fmt**: chat_turn 194 (20%, target 22%), multi_turn 90 (9%, target 10%), support_ticket 96 (10%, target 10%), email 79 (8%, target 8%), sms_zalo 71 (7%, target 8%), json 73 (8%, target 8%), table_csv 50 (5%, target 5%), log 38 (4%, target 4%), form 55 (6%, target 6%), code 43 (4%, target 3%), ocr 44 (5%, target 3%), llm_output 77 (8%, target 8%), document 49 (5%, target 5%)
- **domain**: telecom 44 (5%, target 18%), banking 99 (10%, target 14%), ecommerce 125 (13%, target 14%), healthcare 81 (8%, target 8%), hr 103 (11%, target 8%), education 58 (6%, target 5%), gov 133 (14%, target 8%), realestate_utilities 89 (9%, target 5%), insurance 42 (4%, target 4%), legal 96 (10%, target 4%), general_llm 89 (9%, target 12%)
- **register**: formal 261 (27%, target 25%), neutral 299 (31%, target 30%), chat 271 (28%, target 30%), teencode_heavy 128 (13%, target 15%)
- **diacritics**: full 524 (55%, target 55%), none 241 (25%, target 25%), mixed 144 (15%, target 15%), telex_leftover 50 (5%, target 5%)
- **casing**: normal 572 (60%, target 60%), lower 241 (25%, target 25%), upper 75 (8%, target 8%), mixed 71 (7%, target 7%)
- **num_fmt**: plain 370 (39%, target 38%), dotted 145 (15%, target 15%), spaced 192 (20%, target 20%), dashed 78 (8%, target 8%), intl 104 (11%, target 12%), mixed 70 (7%, target 7%)
- **ctx_kw**: formal 273 (28%, target 30%), abbrev 280 (29%, target 30%), teencode 123 (13%, target 15%), english 92 (10%, target 10%), none 191 (20%, target 15%)
- **code_switch**: none 536 (56%, target 55%), light 247 (26%, target 25%), heavy 103 (11%, target 10%), english_carrier 73 (8%, target 10%)
- **density**: zero 240 (25%, target 25%), single 113 (12%, target 20%), medium 344 (36%, target 30%), dense 145 (15%, target 15%), overlapping 117 (12%, target 10%)
- **length**: short 458 (48%, target 40%), medium 428 (45%, target 35%), long 73 (8%, target 18%), xlong 0 (0%, target 7%)
- **address_era**: pre_2025 39 (41%, target 40%), post_2025 47 (49%, target 50%), both 10 (10%, target 10%)

### Forms

- complete 719, partial 99, masked 72, obfuscated 43, split 37

### Labels required

Cards requiring each label, and that label's share of all required labels against its share of the span quota. The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.

- PERSON: 470 cards (20.5% of required labels, quota share 16.5%)
- PHONE: 224 cards (9.8% of required labels, quota share 13.7%)
- ADDRESS: 96 cards (4.2% of required labels, quota share 8.2%) LOW
- NATIONAL_ID: 124 cards (5.4% of required labels, quota share 6.9%)
- EMAIL: 139 cards (6.1% of required labels, quota share 6.9%)
- DATE_OF_BIRTH: 108 cards (4.7% of required labels, quota share 5.5%)
- BANK_ACCOUNT: 51 cards (2.2% of required labels, quota share 5.5%) LOW
- TAX_CODE: 95 cards (4.1% of required labels, quota share 3.3%)
- OTHER_ID: 42 cards (1.8% of required labels, quota share 3.3%) LOW
- LICENSE_PLATE: 104 cards (4.5% of required labels, quota share 2.2%)
- CARD_NUMBER: 101 cards (4.4% of required labels, quota share 2.2%)
- USERNAME: 54 cards (2.4% of required labels, quota share 2.2%)
- ORGANIZATION: 26 cards (1.1% of required labels, quota share 2.2%) LOW
- HEALTH: 13 cards (0.6% of required labels, quota share 1.6%) LOW
- FINANCIAL_INFO: 24 cards (1.0% of required labels, quota share 1.6%)
- AGE: 6 cards (0.3% of required labels, quota share 1.6%) LOW
- GENDER: 7 cards (0.3% of required labels, quota share 1.6%) LOW
- JOB_TITLE: 11 cards (0.5% of required labels, quota share 1.6%) LOW
- OLD_NATIONAL_ID: 112 cards (4.9% of required labels, quota share 1.4%)
- PASSPORT: 95 cards (4.1% of required labels, quota share 1.4%)
- SOCIAL_INSURANCE: 79 cards (3.4% of required labels, quota share 1.1%)
- HEALTH_INSURANCE: 97 cards (4.2% of required labels, quota share 1.1%)
- LOCATION: 4 cards (0.2% of required labels, quota share 1.1%) LOW
- DRIVER_LICENSE: 104 cards (4.5% of required labels, quota share 0.8%)
- IP_ADDRESS: 67 cards (2.9% of required labels, quota share 0.8%)
- DEVICE_ID: 11 cards (0.5% of required labels, quota share 0.8%) LOW
- ETHNICITY: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- RELIGION: 2 cards (0.1% of required labels, quota share 0.8%) LOW
- NATIONALITY: 16 cards (0.7% of required labels, quota share 0.8%)
- MARITAL_STATUS: 3 cards (0.1% of required labels, quota share 0.8%) LOW
- POLITICAL_VIEW: 1 cards (0.0% of required labels, quota share 0.4%) LOW
- SEXUAL_ORIENTATION: 2 cards (0.1% of required labels, quota share 0.4%) LOW
- CRIMINAL_RECORD: 1 cards (0.0% of required labels, quota share 0.4%) LOW
- BIOMETRIC: 3 cards (0.1% of required labels, quota share 0.3%) LOW

### Pairwise coverage

1436 of 1491 compatible value pairs appear at least once; the least covered pair appears 0 times.
- missing: fmt=email with domain=telecom
- missing: fmt=sms_zalo with domain=telecom
- missing: fmt=sms_zalo with domain=general_llm
- missing: fmt=table_csv with domain=general_llm
- missing: fmt=log with domain=education
- missing: fmt=code with domain=education
- missing: fmt=code with domain=insurance
- missing: fmt=llm_output with domain=hr
- missing: fmt=multi_turn with length=xlong
- missing: fmt=llm_output with length=xlong
- missing: fmt=document with length=xlong
- missing: domain=telecom with num_fmt=dashed
- missing: domain=telecom with length=xlong
- missing: domain=banking with length=xlong
- missing: domain=ecommerce with length=xlong
- missing: domain=healthcare with length=xlong
- missing: domain=hr with length=xlong
- missing: domain=education with length=xlong
- missing: domain=gov with length=xlong
- missing: domain=realestate_utilities with length=xlong
- missing: domain=insurance with length=xlong
- missing: domain=legal with length=xlong
- missing: domain=general_llm with length=xlong
- missing: register=formal with length=xlong
- missing: register=neutral with length=xlong
- missing: register=chat with length=xlong
- missing: register=teencode_heavy with length=xlong
- missing: diacritics=full with length=xlong
- missing: diacritics=none with length=xlong
- missing: diacritics=mixed with length=xlong

### Other

- Cards with a planted name collision: 48
- PII-free cards: 240
- Distinct personas: 703
- Persona age: under 15 on 9 cards, 15 to 17 on 5, adult on 705
- Persona outside the age range its scenario asks for: 2 cards
- Cards with further people in the pack: 270
- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: 70 of 74
