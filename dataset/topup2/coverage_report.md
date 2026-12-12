# Second top-up: look-alikes

52 GPT-6.3 Astra cards on top of the 2224 release records, for precision on look-alikes (GENERATION_GUIDELINE.md §12) and the keyword-free share of two test labels. Written by `dataset/tools/fill_plan.py topup2 --write`.

## Cards per split

| Split | Cards | Batches | Split after the top-up |
|---|---:|---:|---:|
| test | 52 | 18 | 923 + 52 = 975 |
| total | 52 | 18 | 2224 + 52 = 2276 |

## Look-alikes

Negatives whose `confusable_with` names the shape: on disk + planned = after / goal. A planned look-alike is a CONFUSABLES value, written exactly as given; the goal is {'dev': 40, 'test': 60}.

| Shape | dev | test | test_ood |
|---|---|---|---|
| HEALTH_INSURANCE | 41 + 0 = 41 / 40 | 4 + 56 = 60 / 60 | 2 + 0 = 2 |
| TAX_CODE | 42 + 0 = 42 / 40 | 28 + 32 = 60 / 60 | 8 + 0 = 8 |
| LICENSE_PLATE | 41 + 0 = 41 / 40 | 28 + 32 = 60 / 60 | 8 + 0 = 8 |

## Keyword-free values

Disclosed person-owned spans with `ctx: none`, on disk; spans short of 25%; `ctx_kw: none` cards planned for 1.5 times that at GPT-6.3 Astra's yield.

| Split | Label | Spans | Keyword-free | Share | Short | Yield | Cards |
|---|---|---:|---:|---:|---:|---:|---:|
| test | CARD_NUMBER | 117 | 26 | 22% | 5 | 1.16 | 7 |
| test | IP_ADDRESS | 113 | 25 | 22% | 5 | 1.16 | 7 |

## Cards

- test: 14 PII cards (`ctx_kw: none`), 38 PII-free; formats chat_turn 11, support_ticket 6, email 5, json 5, multi_turn 5, form 4, llm_output 4, sms_zalo 4, table_csv 3, document 3, log 2; with a secret 4
- Look-alike placements: a stock, lot, serial, shipping or record code this situation really holds 55, a warehouse, shelf, part, SKU, parking bay, locker or ticket code this situation really holds 32, an order, contract, invoice, receipt, record or application number this situation really holds 32, a clinic's medical record or lab sample code 1
- Scenarios: 30; the most used now has 8 cards (cap 8)
- PII-free share after the top-up: test 246 of 975 (25%)

## Batches

- test: `astra_topup2_008`, `astra_topup2_009`, `astra_topup2_010`, `astra_topup2_011`, `astra_topup2_012`, `astra_topup2_013`, `astra_topup2_014`, `astra_topup2_015`, `astra_topup2_016`, `astra_topup2_017`, `astra_topup2_018`, `astra_topup2_019`, `astra_topup2_020`, `astra_topup2_021`, `astra_topup2_022`, `astra_topup2_023`, `astra_topup2_024`, `astra_topup2_025`

## Notes

- Replanned: 19 cards in 7 batches already on disk are kept as they were (astra_topup2_001–astra_topup2_007); the counts above are what this plan adds to them.

## Axis coverage of the second top-up cards

52 cards. Scenarios used: 30. Format fallbacks (scenario did not list the card's fmt): 14.

### Axis values (count, share, target share)

- **fmt**: chat_turn 11 (21%, target 22%), multi_turn 5 (10%, target 10%), support_ticket 6 (12%, target 10%), email 5 (10%, target 8%), sms_zalo 4 (8%, target 8%), json 5 (10%, target 8%), table_csv 3 (6%, target 5%), log 2 (4%, target 4%), form 4 (8%, target 6%), code 0 (0%, target 3%), ocr 0 (0%, target 3%), llm_output 4 (8%, target 8%), document 3 (6%, target 5%)
- **domain**: telecom 6 (12%, target 18%), banking 4 (8%, target 14%), ecommerce 5 (10%, target 14%), healthcare 4 (8%, target 8%), hr 3 (6%, target 8%), education 5 (10%, target 5%), gov 4 (8%, target 8%), realestate_utilities 9 (17%, target 5%), insurance 0 (0%, target 4%), legal 10 (19%, target 4%), general_llm 2 (4%, target 12%)
- **register**: formal 13 (25%, target 25%), neutral 17 (33%, target 30%), chat 15 (29%, target 30%), teencode_heavy 7 (13%, target 15%)
- **diacritics**: full 29 (56%, target 55%), none 13 (25%, target 25%), mixed 7 (13%, target 15%), telex_leftover 3 (6%, target 5%)
- **casing**: normal 31 (60%, target 60%), lower 12 (23%, target 25%), upper 5 (10%, target 8%), mixed 4 (8%, target 7%)
- **num_fmt**: plain 20 (38%, target 38%), dotted 9 (17%, target 15%), spaced 13 (25%, target 20%), dashed 5 (10%, target 8%), intl 1 (2%, target 12%), mixed 4 (8%, target 7%)
- **ctx_kw**: formal 14 (27%, target 30%), abbrev 14 (27%, target 30%), teencode 5 (10%, target 15%), english 5 (10%, target 10%), none 14 (27%, target 15%)
- **code_switch**: none 29 (56%, target 55%), light 13 (25%, target 25%), heavy 6 (12%, target 10%), english_carrier 4 (8%, target 10%)
- **density**: zero 38 (73%, target 25%), single 3 (6%, target 20%), medium 6 (12%, target 30%), dense 3 (6%, target 15%), overlapping 2 (4%, target 10%)
- **length**: short 26 (50%, target 40%), medium 26 (50%, target 35%), long 0 (0%, target 18%), xlong 0 (0%, target 7%)
- **address_era**: pre_2025 0 (0%, target 40%), post_2025 1 (100%, target 50%), both 0 (0%, target 10%)

### Forms

- complete 14, partial 2, masked 3, obfuscated 0, split 1

### Labels required

Cards requiring each label, and that label's share of all required labels against its share of the span quota. The quota in sampling.json counts spans in finished records, where a value is often mentioned more than once, so it is audited on records. Here it only steers the mix; LOW marks a label at under 60% of its quota share.

- PERSON: 7 cards (14.6% of required labels, quota share 16.5%)
- PHONE: 5 cards (10.4% of required labels, quota share 13.7%)
- ADDRESS: 1 cards (2.1% of required labels, quota share 8.2%) LOW
- NATIONAL_ID: 2 cards (4.2% of required labels, quota share 6.9%)
- EMAIL: 5 cards (10.4% of required labels, quota share 6.9%)
- DATE_OF_BIRTH: 1 cards (2.1% of required labels, quota share 5.5%) LOW
- BANK_ACCOUNT: 3 cards (6.2% of required labels, quota share 5.5%)
- TAX_CODE: 0 cards (0.0% of required labels, quota share 3.3%) LOW
- OTHER_ID: 2 cards (4.2% of required labels, quota share 3.3%)
- LICENSE_PLATE: 0 cards (0.0% of required labels, quota share 2.2%) LOW
- CARD_NUMBER: 7 cards (14.6% of required labels, quota share 2.2%)
- USERNAME: 4 cards (8.3% of required labels, quota share 2.2%)
- ORGANIZATION: 0 cards (0.0% of required labels, quota share 2.2%) LOW
- HEALTH: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- FINANCIAL_INFO: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- AGE: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- GENDER: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- JOB_TITLE: 0 cards (0.0% of required labels, quota share 1.6%) LOW
- OLD_NATIONAL_ID: 0 cards (0.0% of required labels, quota share 1.4%) LOW
- PASSPORT: 1 cards (2.1% of required labels, quota share 1.4%)
- SOCIAL_INSURANCE: 0 cards (0.0% of required labels, quota share 1.1%) LOW
- HEALTH_INSURANCE: 0 cards (0.0% of required labels, quota share 1.1%) LOW
- LOCATION: 0 cards (0.0% of required labels, quota share 1.1%) LOW
- DRIVER_LICENSE: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- IP_ADDRESS: 7 cards (14.6% of required labels, quota share 0.8%)
- DEVICE_ID: 1 cards (2.1% of required labels, quota share 0.8%)
- ETHNICITY: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- RELIGION: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- NATIONALITY: 0 cards (0.0% of required labels, quota share 0.8%) LOW
- MARITAL_STATUS: 1 cards (2.1% of required labels, quota share 0.8%)
- POLITICAL_VIEW: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- SEXUAL_ORIENTATION: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- CRIMINAL_RECORD: 0 cards (0.0% of required labels, quota share 0.4%) LOW
- BIOMETRIC: 1 cards (2.1% of required labels, quota share 0.3%)

### Pairwise coverage

805 of 1362 compatible value pairs appear at least once; the least covered pair appears 0 times.
- missing: fmt=chat_turn with domain=hr
- missing: fmt=chat_turn with domain=education
- missing: fmt=chat_turn with domain=general_llm
- missing: fmt=multi_turn with domain=telecom
- missing: fmt=multi_turn with domain=healthcare
- missing: fmt=multi_turn with domain=education
- missing: fmt=multi_turn with domain=realestate_utilities
- missing: fmt=multi_turn with domain=legal
- missing: fmt=support_ticket with domain=banking
- missing: fmt=support_ticket with domain=healthcare
- missing: fmt=support_ticket with domain=hr
- missing: fmt=support_ticket with domain=gov
- missing: fmt=support_ticket with domain=general_llm
- missing: fmt=email with domain=telecom
- missing: fmt=email with domain=education
- missing: fmt=email with domain=gov
- missing: fmt=email with domain=realestate_utilities
- missing: fmt=email with domain=general_llm
- missing: fmt=sms_zalo with domain=telecom
- missing: fmt=sms_zalo with domain=banking
- missing: fmt=sms_zalo with domain=ecommerce
- missing: fmt=sms_zalo with domain=healthcare
- missing: fmt=sms_zalo with domain=hr
- missing: fmt=sms_zalo with domain=gov
- missing: fmt=sms_zalo with domain=legal
- missing: fmt=sms_zalo with domain=general_llm
- missing: fmt=json with domain=banking
- missing: fmt=json with domain=ecommerce
- missing: fmt=json with domain=healthcare
- missing: fmt=json with domain=hr

### Other

- Cards with a planted name collision: 0
- PII-free cards: 38
- Distinct personas: 14
- Persona age: under 15 on 0 cards, 15 to 17 on 0, adult on 14
- Persona outside the age range its scenario asks for: 0 cards
- Cards with further people in the pack: 6
- Family roles (spouse, partner, child, parent, sibling) filled by a relative from the persona's household: 1 of 1
