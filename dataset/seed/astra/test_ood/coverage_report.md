# Astra seed coverage for test_ood

65 cards. Scenarios used: 36. Format fallbacks (scenario did not list the card's fmt): 11.

## Axis values (count, share, target share)

- **fmt**: chat_turn 9 (14%, target 22%), multi_turn 3 (5%, target 10%), support_ticket 3 (5%, target 10%), email 2 (3%, target 8%), sms_zalo 2 (3%, target 8%), json 3 (5%, target 8%), table_csv 1 (2%, target 5%), log 3 (5%, target 4%), form 2 (3%, target 6%), code 16 (25%, target 3%), ocr 17 (26%, target 3%), llm_output 2 (3%, target 8%), document 2 (3%, target 5%)
- **domain**: telecom 6 (9%, target 18%), banking 7 (11%, target 14%), ecommerce 9 (14%, target 14%), healthcare 3 (5%, target 8%), hr 3 (5%, target 8%), education 2 (3%, target 5%), gov 5 (8%, target 8%), realestate_utilities 2 (3%, target 5%), insurance 16 (25%, target 4%), legal 7 (11%, target 4%), general_llm 5 (8%, target 12%)
- **register**: formal 25 (38%, target 25%), neutral 21 (32%, target 30%), chat 14 (22%, target 30%), teencode_heavy 5 (8%, target 15%)
- **diacritics**: full 36 (55%, target 55%), none 16 (25%, target 25%), mixed 10 (15%, target 15%), telex_leftover 3 (5%, target 5%)
- **casing**: normal 39 (60%, target 60%), lower 16 (25%, target 25%), upper 5 (8%, target 8%), mixed 5 (8%, target 7%)
- **num_fmt**: plain 24 (37%, target 38%), dotted 10 (15%, target 15%), spaced 13 (20%, target 20%), dashed 5 (8%, target 8%), intl 8 (12%, target 12%), mixed 5 (8%, target 7%)
- **ctx_kw**: formal 19 (29%, target 30%), abbrev 19 (29%, target 30%), teencode 10 (15%, target 15%), english 7 (11%, target 10%), none 10 (15%, target 15%)
- **code_switch**: none 35 (54%, target 55%), light 16 (25%, target 25%), heavy 7 (11%, target 10%), english_carrier 7 (11%, target 10%)
- **density**: zero 16 (25%, target 25%), single 12 (18%, target 20%), medium 20 (31%, target 30%), dense 10 (15%, target 15%), overlapping 7 (11%, target 10%)
- **length**: short 26 (40%, target 40%), medium 22 (34%, target 35%), long 12 (18%, target 18%), xlong 5 (8%, target 7%)
- **address_era**: pre_2025 6 (43%, target 40%), post_2025 8 (57%, target 50%), both 0 (0%, target 10%)

## Forms

- complete 49, partial 4, masked 2, obfuscated 17, split 0

## Labels required

Cards requiring each label, and that label's share of all required labels against its share of the span quota. The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.

- PERSON: 38 cards (25.5% of required labels, quota share 16.5%)
- PHONE: 22 cards (14.8% of required labels, quota share 13.7%)
- ADDRESS: 14 cards (9.4% of required labels, quota share 8.2%)
- NATIONAL_ID: 11 cards (7.4% of required labels, quota share 6.9%)
- EMAIL: 11 cards (7.4% of required labels, quota share 6.9%)
- DATE_OF_BIRTH: 9 cards (6.0% of required labels, quota share 5.5%)
- BANK_ACCOUNT: 2 cards (1.3% of required labels, quota share 5.5%) LOW
- TAX_CODE: 0 cards (0.0% of required labels, quota share 3.3%) LOW
- OTHER_ID: 9 cards (6.0% of required labels, quota share 3.3%)
- LICENSE_PLATE: 2 cards (1.3% of required labels, quota share 2.2%)
- CARD_NUMBER: 4 cards (2.7% of required labels, quota share 2.2%)
- USERNAME: 3 cards (2.0% of required labels, quota share 2.2%)
- ORGANIZATION: 1 cards (0.7% of required labels, quota share 2.2%) LOW
- HEALTH: 1 cards (0.7% of required labels, quota share 1.6%) LOW
- FINANCIAL_INFO: 3 cards (2.0% of required labels, quota share 1.6%)
- AGE: 1 cards (0.7% of required labels, quota share 1.6%) LOW
- GENDER: 2 cards (1.3% of required labels, quota share 1.6%)
- JOB_TITLE: 4 cards (2.7% of required labels, quota share 1.6%)
- OLD_NATIONAL_ID: 2 cards (1.3% of required labels, quota share 1.4%)
- PASSPORT: 2 cards (1.3% of required labels, quota share 1.4%)
- SOCIAL_INSURANCE: 1 cards (0.7% of required labels, quota share 1.1%)
- HEALTH_INSURANCE: 1 cards (0.7% of required labels, quota share 1.1%)
- LOCATION: 1 cards (0.7% of required labels, quota share 1.1%)
- DRIVER_LICENSE: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- IP_ADDRESS: 1 cards (0.7% of required labels, quota share 0.8%)
- DEVICE_ID: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- ETHNICITY: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- RELIGION: 1 cards (0.7% of required labels, quota share 0.8%)
- NATIONALITY: 2 cards (1.3% of required labels, quota share 0.8%)
- MARITAL_STATUS: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- POLITICAL_VIEW: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- SEXUAL_ORIENTATION: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- CRIMINAL_RECORD: 1 cards (0.7% of required labels, quota share 0.4%)
- BIOMETRIC: 0 cards (0.0% of required labels, quota share 0.3%) LOW

## Pairwise coverage

954 of 1491 compatible value pairs appear at least once; the least covered pair appears 0 times.
- missing: fmt=chat_turn with domain=telecom
- missing: fmt=chat_turn with domain=banking
- missing: fmt=chat_turn with domain=healthcare
- missing: fmt=chat_turn with domain=hr
- missing: fmt=chat_turn with domain=education
- missing: fmt=chat_turn with domain=realestate_utilities
- missing: fmt=chat_turn with domain=legal
- missing: fmt=multi_turn with domain=telecom
- missing: fmt=multi_turn with domain=banking
- missing: fmt=multi_turn with domain=healthcare
- missing: fmt=multi_turn with domain=hr
- missing: fmt=multi_turn with domain=education
- missing: fmt=multi_turn with domain=gov
- missing: fmt=multi_turn with domain=realestate_utilities
- missing: fmt=multi_turn with domain=legal
- missing: fmt=multi_turn with domain=general_llm
- missing: fmt=support_ticket with domain=telecom
- missing: fmt=support_ticket with domain=banking
- missing: fmt=support_ticket with domain=healthcare
- missing: fmt=support_ticket with domain=hr
- missing: fmt=support_ticket with domain=education
- missing: fmt=support_ticket with domain=gov
- missing: fmt=support_ticket with domain=realestate_utilities
- missing: fmt=support_ticket with domain=legal
- missing: fmt=support_ticket with domain=general_llm
- missing: fmt=email with domain=telecom
- missing: fmt=email with domain=banking
- missing: fmt=email with domain=ecommerce
- missing: fmt=email with domain=healthcare
- missing: fmt=email with domain=education

## Other

- Cards with a planted name collision: 14
- PII-free cards: 16
- Distinct personas: 44
- Persona age: under 15 on 0 cards, 15 to 17 on 2, adult on 47
- Persona outside the age range its scenario asks for: 2 cards
- Cards with further people in the pack: 15
- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: 2 of 3
