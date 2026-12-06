# Astra seed coverage for test

60 cards. Scenarios used: 30. Format fallbacks (scenario did not list the card's fmt): 2.

## Axis values (count, share, target share)

- **fmt**: chat_turn 14 (23%, target 22%), multi_turn 7 (12%, target 10%), support_ticket 6 (10%, target 10%), email 5 (8%, target 8%), sms_zalo 5 (8%, target 8%), json 5 (8%, target 8%), table_csv 3 (5%, target 5%), log 3 (5%, target 4%), form 4 (7%, target 6%), code 0 (0%, target 3%), ocr 0 (0%, target 3%), llm_output 5 (8%, target 8%), document 3 (5%, target 5%)
- **domain**: telecom 10 (17%, target 18%), banking 7 (12%, target 14%), ecommerce 9 (15%, target 14%), healthcare 6 (10%, target 8%), hr 4 (7%, target 8%), education 4 (7%, target 5%), gov 5 (8%, target 8%), realestate_utilities 5 (8%, target 5%), insurance 0 (0%, target 4%), legal 3 (5%, target 4%), general_llm 7 (12%, target 12%)
- **register**: formal 14 (23%, target 25%), neutral 19 (32%, target 30%), chat 18 (30%, target 30%), teencode_heavy 9 (15%, target 15%)
- **diacritics**: full 33 (55%, target 55%), none 15 (25%, target 25%), mixed 9 (15%, target 15%), telex_leftover 3 (5%, target 5%)
- **casing**: normal 36 (60%, target 60%), lower 15 (25%, target 25%), upper 4 (7%, target 8%), mixed 5 (8%, target 7%)
- **num_fmt**: plain 23 (38%, target 38%), dotted 9 (15%, target 15%), spaced 12 (20%, target 20%), dashed 5 (8%, target 8%), intl 7 (12%, target 12%), mixed 4 (7%, target 7%)
- **ctx_kw**: formal 18 (30%, target 30%), abbrev 18 (30%, target 30%), teencode 9 (15%, target 15%), english 6 (10%, target 10%), none 9 (15%, target 15%)
- **code_switch**: none 34 (57%, target 55%), light 15 (25%, target 25%), heavy 6 (10%, target 10%), english_carrier 5 (8%, target 10%)
- **density**: zero 16 (27%, target 25%), single 12 (20%, target 20%), medium 17 (28%, target 30%), dense 9 (15%, target 15%), overlapping 6 (10%, target 10%)
- **length**: short 24 (40%, target 40%), medium 21 (35%, target 35%), long 11 (18%, target 18%), xlong 4 (7%, target 7%)
- **address_era**: pre_2025 5 (42%, target 40%), post_2025 5 (42%, target 50%), both 2 (17%, target 10%)

## Forms

- complete 44, partial 1, masked 1, obfuscated 0, split 0

## Labels required

Cards requiring each label, and that label's share of all required labels against its share of the span quota. The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.

- PERSON: 34 cards (26.0% of required labels, quota share 16.5%)
- PHONE: 18 cards (13.7% of required labels, quota share 13.7%)
- ADDRESS: 12 cards (9.2% of required labels, quota share 8.2%)
- NATIONAL_ID: 12 cards (9.2% of required labels, quota share 6.9%)
- EMAIL: 9 cards (6.9% of required labels, quota share 6.9%)
- DATE_OF_BIRTH: 7 cards (5.3% of required labels, quota share 5.5%)
- BANK_ACCOUNT: 7 cards (5.3% of required labels, quota share 5.5%)
- TAX_CODE: 4 cards (3.1% of required labels, quota share 3.3%)
- OTHER_ID: 4 cards (3.1% of required labels, quota share 3.3%)
- LICENSE_PLATE: 0 cards (0.0% of required labels, quota share 2.2%) LOW
- CARD_NUMBER: 0 cards (0.0% of required labels, quota share 2.2%) LOW
- USERNAME: 2 cards (1.5% of required labels, quota share 2.2%)
- ORGANIZATION: 3 cards (2.3% of required labels, quota share 2.2%)
- HEALTH: 1 cards (0.8% of required labels, quota share 1.6%) LOW
- FINANCIAL_INFO: 3 cards (2.3% of required labels, quota share 1.6%)
- AGE: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- GENDER: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- JOB_TITLE: 3 cards (2.3% of required labels, quota share 1.6%)
- OLD_NATIONAL_ID: 2 cards (1.5% of required labels, quota share 1.4%)
- PASSPORT: 0 cards (0.0% of required labels, quota share 1.4%) LOW
- SOCIAL_INSURANCE: 1 cards (0.8% of required labels, quota share 1.1%)
- HEALTH_INSURANCE: 0 cards (0.0% of required labels, quota share 1.1%) LOW
- LOCATION: 2 cards (1.5% of required labels, quota share 1.1%)
- DRIVER_LICENSE: 1 cards (0.8% of required labels, quota share 0.8%)
- IP_ADDRESS: 1 cards (0.8% of required labels, quota share 0.8%)
- DEVICE_ID: 1 cards (0.8% of required labels, quota share 0.8%)
- ETHNICITY: 1 cards (0.8% of required labels, quota share 0.8%)
- RELIGION: 2 cards (1.5% of required labels, quota share 0.8%)
- NATIONALITY: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- MARITAL_STATUS: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- POLITICAL_VIEW: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- SEXUAL_ORIENTATION: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- CRIMINAL_RECORD: 1 cards (0.8% of required labels, quota share 0.4%)
- BIOMETRIC: 0 cards (0.0% of required labels, quota share 0.3%) LOW

## Pairwise coverage

981 of 1362 compatible value pairs appear at least once; the least covered pair appears 0 times.
- missing: fmt=multi_turn with domain=healthcare
- missing: fmt=multi_turn with domain=education
- missing: fmt=multi_turn with domain=gov
- missing: fmt=multi_turn with domain=realestate_utilities
- missing: fmt=multi_turn with domain=legal
- missing: fmt=support_ticket with domain=banking
- missing: fmt=support_ticket with domain=healthcare
- missing: fmt=support_ticket with domain=hr
- missing: fmt=support_ticket with domain=education
- missing: fmt=support_ticket with domain=gov
- missing: fmt=support_ticket with domain=realestate_utilities
- missing: fmt=support_ticket with domain=legal
- missing: fmt=email with domain=telecom
- missing: fmt=email with domain=ecommerce
- missing: fmt=email with domain=hr
- missing: fmt=email with domain=education
- missing: fmt=email with domain=realestate_utilities
- missing: fmt=email with domain=legal
- missing: fmt=email with domain=general_llm
- missing: fmt=sms_zalo with domain=banking
- missing: fmt=sms_zalo with domain=ecommerce
- missing: fmt=sms_zalo with domain=healthcare
- missing: fmt=sms_zalo with domain=education
- missing: fmt=sms_zalo with domain=gov
- missing: fmt=sms_zalo with domain=general_llm
- missing: fmt=json with domain=telecom
- missing: fmt=json with domain=banking
- missing: fmt=json with domain=hr
- missing: fmt=json with domain=education
- missing: fmt=json with domain=gov

## Other

- Cards with a planted name collision: 8
- PII-free cards: 16
- Distinct personas: 40
- Persona age: under 15 on 0 cards, 15 to 17 on 0, adult on 44
- Persona outside the age range its scenario asks for: 0 cards
- Cards with further people in the pack: 12
- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: 2 of 2
