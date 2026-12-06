# Astra seed coverage for train

375 cards. Scenarios used: 214. Format fallbacks (scenario did not list the card's fmt): 0.

## Axis values (count, share, target share)

- **fmt**: chat_turn 81 (22%, target 22%), multi_turn 44 (12%, target 10%), support_ticket 38 (10%, target 10%), email 31 (8%, target 8%), sms_zalo 31 (8%, target 8%), json 31 (8%, target 8%), table_csv 23 (6%, target 5%), log 18 (5%, target 4%), form 26 (7%, target 6%), code 0 (0%, target 3%), ocr 0 (0%, target 3%), llm_output 30 (8%, target 8%), document 22 (6%, target 5%)
- **domain**: telecom 67 (18%, target 18%), banking 52 (14%, target 14%), ecommerce 56 (15%, target 14%), healthcare 31 (8%, target 8%), hr 31 (8%, target 8%), education 22 (6%, target 5%), gov 30 (8%, target 8%), realestate_utilities 22 (6%, target 5%), insurance 0 (0%, target 4%), legal 20 (5%, target 4%), general_llm 44 (12%, target 12%)
- **register**: formal 97 (26%, target 25%), neutral 114 (30%, target 30%), chat 111 (30%, target 30%), teencode_heavy 53 (14%, target 15%)
- **diacritics**: full 205 (55%, target 55%), none 93 (25%, target 25%), mixed 57 (15%, target 15%), telex_leftover 20 (5%, target 5%)
- **casing**: normal 224 (60%, target 60%), lower 94 (25%, target 25%), upper 29 (8%, target 8%), mixed 28 (7%, target 7%)
- **num_fmt**: plain 141 (38%, target 38%), dotted 55 (15%, target 15%), spaced 74 (20%, target 20%), dashed 31 (8%, target 8%), intl 47 (13%, target 12%), mixed 27 (7%, target 7%)
- **ctx_kw**: formal 111 (30%, target 30%), abbrev 111 (30%, target 30%), teencode 57 (15%, target 15%), english 38 (10%, target 10%), none 58 (15%, target 15%)
- **code_switch**: none 207 (55%, target 55%), light 94 (25%, target 25%), heavy 37 (10%, target 10%), english_carrier 37 (10%, target 10%)
- **density**: zero 93 (25%, target 25%), single 74 (20%, target 20%), medium 113 (30%, target 30%), dense 58 (15%, target 15%), overlapping 37 (10%, target 10%)
- **length**: short 150 (40%, target 40%), medium 133 (35%, target 35%), long 66 (18%, target 18%), xlong 26 (7%, target 7%)
- **address_era**: pre_2025 28 (42%, target 40%), post_2025 28 (42%, target 50%), both 10 (15%, target 10%)

## Forms

- complete 282, partial 21, masked 21, obfuscated 0, split 4

## Labels required

Cards requiring each label, and that label's share of all required labels against its share of the span quota. The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.

- PERSON: 217 cards (25.2% of required labels, quota share 16.5%)
- PHONE: 134 cards (15.6% of required labels, quota share 13.7%)
- ADDRESS: 66 cards (7.7% of required labels, quota share 8.2%)
- NATIONAL_ID: 52 cards (6.0% of required labels, quota share 6.9%)
- EMAIL: 66 cards (7.7% of required labels, quota share 6.9%)
- DATE_OF_BIRTH: 46 cards (5.3% of required labels, quota share 5.5%)
- BANK_ACCOUNT: 41 cards (4.8% of required labels, quota share 5.5%)
- TAX_CODE: 20 cards (2.3% of required labels, quota share 3.3%)
- OTHER_ID: 42 cards (4.9% of required labels, quota share 3.3%)
- LICENSE_PLATE: 4 cards (0.5% of required labels, quota share 2.2%) LOW
- CARD_NUMBER: 4 cards (0.5% of required labels, quota share 2.2%) LOW
- USERNAME: 21 cards (2.4% of required labels, quota share 2.2%)
- ORGANIZATION: 24 cards (2.8% of required labels, quota share 2.2%)
- HEALTH: 11 cards (1.3% of required labels, quota share 1.6%)
- FINANCIAL_INFO: 20 cards (2.3% of required labels, quota share 1.6%)
- AGE: 12 cards (1.4% of required labels, quota share 1.6%)
- GENDER: 6 cards (0.7% of required labels, quota share 1.6%) LOW
- JOB_TITLE: 17 cards (2.0% of required labels, quota share 1.6%)
- OLD_NATIONAL_ID: 3 cards (0.3% of required labels, quota share 1.4%) LOW
- PASSPORT: 5 cards (0.6% of required labels, quota share 1.4%) LOW
- SOCIAL_INSURANCE: 3 cards (0.3% of required labels, quota share 1.1%) LOW
- HEALTH_INSURANCE: 2 cards (0.2% of required labels, quota share 1.1%) LOW
- LOCATION: 4 cards (0.5% of required labels, quota share 1.1%) LOW
- DRIVER_LICENSE: 2 cards (0.2% of required labels, quota share 0.8%) LOW
- IP_ADDRESS: 8 cards (0.9% of required labels, quota share 0.8%)
- DEVICE_ID: 8 cards (0.9% of required labels, quota share 0.8%)
- ETHNICITY: 3 cards (0.3% of required labels, quota share 0.8%) LOW
- RELIGION: 2 cards (0.2% of required labels, quota share 0.8%) LOW
- NATIONALITY: 2 cards (0.2% of required labels, quota share 0.8%) LOW
- MARITAL_STATUS: 4 cards (0.5% of required labels, quota share 0.8%) LOW
- POLITICAL_VIEW: 1 cards (0.1% of required labels, quota share 0.4%) LOW
- SEXUAL_ORIENTATION: 5 cards (0.6% of required labels, quota share 0.4%)
- CRIMINAL_RECORD: 2 cards (0.2% of required labels, quota share 0.4%) LOW
- BIOMETRIC: 3 cards (0.3% of required labels, quota share 0.3%)

## Pairwise coverage

1349 of 1362 compatible value pairs appear at least once; the least covered pair appears 0 times.
- missing: domain=hr with diacritics=mixed
- missing: domain=hr with diacritics=telex_leftover
- missing: domain=realestate_utilities with diacritics=telex_leftover
- missing: domain=gov with casing=mixed
- missing: domain=legal with casing=mixed
- missing: domain=healthcare with num_fmt=mixed
- missing: domain=hr with num_fmt=intl
- missing: domain=realestate_utilities with num_fmt=dashed
- missing: domain=realestate_utilities with length=xlong
- missing: register=formal with diacritics=telex_leftover
- missing: diacritics=telex_leftover with num_fmt=dashed
- missing: diacritics=telex_leftover with num_fmt=mixed
- missing: diacritics=telex_leftover with ctx_kw=english

## Other

- Cards with a planted name collision: 67
- PII-free cards: 93
- Distinct personas: 274
- Persona age: under 15 on 5 cards, 15 to 17 on 5, adult on 272
- Persona outside the age range its scenario asks for: 0 cards
- Cards with further people in the pack: 72
- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: 22 of 23
