# Seed plan coverage

1000 cards. Scenarios used: 396. Format fallbacks (scenario did not list the card's fmt): 13.

## Axis values (count, share, target share)

- **fmt**: chat_turn 219 (22%, target 22%), multi_turn 100 (10%, target 10%), support_ticket 100 (10%, target 10%), email 80 (8%, target 8%), sms_zalo 80 (8%, target 8%), json 80 (8%, target 8%), table_csv 50 (5%, target 5%), log 40 (4%, target 4%), form 60 (6%, target 6%), code 30 (3%, target 3%), ocr 32 (3%, target 3%), llm_output 79 (8%, target 8%), document 50 (5%, target 5%)
- **domain**: telecom 175 (18%, target 18%), banking 135 (14%, target 14%), ecommerce 134 (13%, target 14%), healthcare 78 (8%, target 8%), hr 79 (8%, target 8%), education 49 (5%, target 5%), gov 89 (9%, target 8%), realestate_utilities 47 (5%, target 5%), insurance 39 (4%, target 4%), legal 58 (6%, target 4%), general_llm 117 (12%, target 12%)
- **register**: formal 250 (25%, target 25%), neutral 301 (30%, target 30%), chat 300 (30%, target 30%), teencode_heavy 149 (15%, target 15%)
- **diacritics**: full 550 (55%, target 55%), none 250 (25%, target 25%), mixed 150 (15%, target 15%), telex_leftover 50 (5%, target 5%)
- **casing**: normal 600 (60%, target 60%), lower 250 (25%, target 25%), upper 80 (8%, target 8%), mixed 70 (7%, target 7%)
- **num_fmt**: plain 381 (38%, target 38%), dotted 150 (15%, target 15%), spaced 199 (20%, target 20%), dashed 80 (8%, target 8%), intl 120 (12%, target 12%), mixed 70 (7%, target 7%)
- **ctx_kw**: formal 300 (30%, target 30%), abbrev 301 (30%, target 30%), teencode 149 (15%, target 15%), english 100 (10%, target 10%), none 150 (15%, target 15%)
- **code_switch**: none 550 (55%, target 55%), light 250 (25%, target 25%), heavy 100 (10%, target 10%), english_carrier 100 (10%, target 10%)
- **density**: zero 248 (25%, target 25%), single 199 (20%, target 20%), medium 296 (30%, target 30%), dense 150 (15%, target 15%), overlapping 107 (11%, target 10%)
- **length**: short 400 (40%, target 40%), medium 350 (35%, target 35%), long 180 (18%, target 18%), xlong 70 (7%, target 7%)
- **address_era**: pre_2025 63 (39%, target 40%), post_2025 90 (56%, target 50%), both 9 (6%, target 10%)

## Forms

- complete 752, partial 144, masked 115, obfuscated 59, split 37

## Labels required

Cards requiring each label, and that label's share of all required labels against its share of the span quota. The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.

- PERSON: 545 cards (23.0% of required labels, quota share 16.5%)
- PHONE: 310 cards (13.1% of required labels, quota share 13.7%)
- ADDRESS: 162 cards (6.8% of required labels, quota share 8.2%)
- NATIONAL_ID: 139 cards (5.9% of required labels, quota share 6.9%)
- EMAIL: 152 cards (6.4% of required labels, quota share 6.9%)
- DATE_OF_BIRTH: 104 cards (4.4% of required labels, quota share 5.5%)
- BANK_ACCOUNT: 88 cards (3.7% of required labels, quota share 5.5%)
- TAX_CODE: 30 cards (1.3% of required labels, quota share 3.3%) LOW
- OTHER_ID: 96 cards (4.1% of required labels, quota share 3.3%)
- LICENSE_PLATE: 25 cards (1.1% of required labels, quota share 2.2%) LOW
- CARD_NUMBER: 26 cards (1.1% of required labels, quota share 2.2%) LOW
- USERNAME: 47 cards (2.0% of required labels, quota share 2.2%)
- ORGANIZATION: 43 cards (1.8% of required labels, quota share 2.2%)
- HEALTH: 34 cards (1.4% of required labels, quota share 1.6%)
- FINANCIAL_INFO: 55 cards (2.3% of required labels, quota share 1.6%)
- AGE: 31 cards (1.3% of required labels, quota share 1.6%)
- GENDER: 25 cards (1.1% of required labels, quota share 1.6%)
- JOB_TITLE: 33 cards (1.4% of required labels, quota share 1.6%)
- OLD_NATIONAL_ID: 26 cards (1.1% of required labels, quota share 1.4%)
- PASSPORT: 26 cards (1.1% of required labels, quota share 1.4%)
- SOCIAL_INSURANCE: 25 cards (1.1% of required labels, quota share 1.1%)
- HEALTH_INSURANCE: 28 cards (1.2% of required labels, quota share 1.1%)
- LOCATION: 32 cards (1.4% of required labels, quota share 1.1%)
- DRIVER_LICENSE: 26 cards (1.1% of required labels, quota share 0.8%)
- IP_ADDRESS: 27 cards (1.1% of required labels, quota share 0.8%)
- DEVICE_ID: 31 cards (1.3% of required labels, quota share 0.8%)
- ETHNICITY: 25 cards (1.1% of required labels, quota share 0.8%)
- RELIGION: 25 cards (1.1% of required labels, quota share 0.8%)
- NATIONALITY: 26 cards (1.1% of required labels, quota share 0.8%)
- MARITAL_STATUS: 26 cards (1.1% of required labels, quota share 0.8%)
- POLITICAL_VIEW: 25 cards (1.1% of required labels, quota share 0.4%)
- SEXUAL_ORIENTATION: 25 cards (1.1% of required labels, quota share 0.4%)
- CRIMINAL_RECORD: 25 cards (1.1% of required labels, quota share 0.4%)
- BIOMETRIC: 26 cards (1.1% of required labels, quota share 0.3%)

## Pairwise coverage

1492 of 1492 compatible value pairs appear at least once; the least covered pair appears 1 times.

## Other

- Cards with a planted name collision: 199
- PII-free cards: 248
- Distinct personas: 713
- Persona age: under 15 on 15 cards, 15 to 17 on 17, adult on 720
- Persona outside the age range its scenario asks for: 5 cards
- Cards with further people in the pack: 249
- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: 92 of 96
