# Axis cards, personas, value packs, and the user message

`tools/assets.py` produces everything described here. This file documents the shapes so that the
output can be read, checked and, where needed, written by hand. Field meanings are defined once, in
`label_guide.md` ("Axis card fields"). Sampling weights and constraints live in
`assets/sampling.json`, which is the source of truth; the tables below describe it.

## Card

```json
{
  "axis_card_id": "ac-seed-000017",
  "fmt": "chat_turn",
  "domain": "telecom",
  "register": "chat",
  "diacritics": "full",
  "casing": "lower",
  "num_fmt": "spaced",
  "ctx_kw": "abbrev",
  "code_switch": "none",
  "density": "medium",
  "length": "short",
  "address_era": "na",
  "form_targets": ["complete"],
  "labels_required": ["PERSON", "PHONE"],
  "negatives_required": ["amount"],
  "scenario": "Khách nhắn tổng đài vì nạp thẻ 100k chưa được cộng tiền, đọc họ tên và số thuê bao để tra soát"
}
```

| Field | Values |
|---|---|
| fmt | chat_turn, multi_turn, support_ticket, email, sms_zalo, json, table_csv, log, form, code, ocr, llm_output, document |
| domain | telecom, banking, ecommerce, healthcare, hr, education, gov, realestate_utilities, insurance, legal, general_llm |
| register | formal, neutral, chat, teencode_heavy |
| diacritics | full, none, mixed, telex_leftover |
| casing | normal, lower, upper, mixed |
| num_fmt | plain, dotted, spaced, dashed, intl, mixed |
| ctx_kw | formal, abbrev, teencode, english, none |
| code_switch | none, light, heavy, english_carrier |
| density | zero, single, medium, dense, overlapping |
| length | short, medium, long, xlong |
| address_era | pre_2025, post_2025, both, na |
| form_targets | any of complete, partial, masked, obfuscated, split |
| negatives_required | any of hotline, amount, ref_id, non_dob_date, product_code, provider_org, place_name, name_as_word, placeholder; `otp` only on cards planned before prompt v3, where it is written as a secret |
| secrets_required | fill and top-up cards only: any of otp, pin, cvv, card_expiry, password, api_key |
| confusables_required | fill and top-up cards only: regex labels whose shape a look-alike in the record must copy (NATIONAL_ID, OLD_NATIONAL_ID, PHONE, CARD_NUMBER, PASSPORT, LICENSE_PLATE, DATE_OF_BIRTH) |

## Scenario

The scenario line comes from `assets/scenarios.json`: 462 one-line situations, 42 per domain, of which
10 per domain contain no personal data. Each scenario lists the formats it suits, the labels that
naturally occur in it (most essential first), its look-alike kinds, and optionally a name collision:

```json
{
  "id": "sc-gov-027", "domain": "gov", "split": "train", "pii_free": false,
  "text": "Cô Hà ở Hà Nội đi công tác gấp nên nhắn cán bộ xin rút ngắn thời gian cấp hộ chiếu, cung cấp số hộ chiếu cũ, số căn cước và địa chỉ nhận kết quả",
  "fmts": ["chat_turn", "multi_turn", "email", "form"],
  "labels": ["PERSON", "PASSPORT", "NATIONAL_ID", "ADDRESS", "PHONE", "DATE_OF_BIRTH"],
  "negatives": ["amount", "place_name", "hotline"],
  "collision": {"given": "Hà", "word": "Hà Nội"},
  "role": {"persona": {"who": "the woman applying for a passport", "gender": "female", "age": [22, 60]},
           "others": []}
}
```

A card's `labels_required` are drawn from its scenario's labels, so a card never asks for something
its situation would not contain. A collision scenario is always paired with a persona whose given
name is the colliding name.

The `role` says who the scenario's people have to be. Every scenario with personal data has one.

- `persona` is the main data subject, who is not always the writer: the baby on a vaccination form,
  the employee on a payslip. `gender` is male, female or null. `age` is the plausible range in years.
- `others` lists up to two further people whose data would appear, with `relation` giving what each
  is to the persona: spouse, partner (a same-sex couple), child, parent, sibling, relative, or other
  for anyone who is not family
  (the other party to a contract, a recipient, a colleague). `gender` and `age` may be null.

  ```json
  "role": {"persona": {"who": "the wife who files for divorce", "gender": "female", "age": [22, 60]},
           "others": [{"relation": "spouse", "gender": "male", "age": [22, 65]}]}
  ```

A role's persona or other person may carry `nationality`: a country listed under `foreign` in
`assets/names.json`, or `foreign` for any. Such a role is filled by a foreign persona.

The picker applies the role in this order: nationality, collision name, gender, age range, then a
persona who has the relatives the role names. When the chosen persona fits the role, the pack tells
the model the persona's part in the scene in the role's own words. Teencode cards cap the age at 32. When the scenario still disagrees with
the card or the persona, the prompts tell the model that the card and the persona win.

## Persona

The bank, `assets/personas.jsonl`, holds 2,000 personas in about 960 households. Each has an identity,
a set of identifiers that fits their age and stays the same in every record, links to the relatives
they have in the bank, and, for employees of companies, the employer's identifiers.

```json
{
  "persona_id": "p-00008", "split": "train", "household": "h-00004",
  "relations": [{"persona_id": "p-00009", "relation": "spouse"}, {"persona_id": "p-00010", "relation": "child"}],
  "name": "Vũ Ngọc Long", "gender": "male", "birth_year": 1991, "nationality": "Việt Nam",
  "birth_province_code": "092", "carrier": "viettel", "bank": "TPBank", "intl_card": "visa",
  "occupation": "giáo viên", "employer": "Trường THPT Lê Quý Đôn", "employer_kind": "school",
  "ethnicity": "Kinh", "religion": "Không", "marital_status": "Đã kết hôn",
  "addr_pre": "275 hẻm 116 Trần Hưng Đạo, phường Xuân Khánh, quận Ninh Kiều, TP. Cần Thơ",
  "addr_post": "275 hẻm 116 Trần Hưng Đạo, phường Ninh Kiều, TP. Cần Thơ",
  "region": "south",
  "values": {"PHONE": "+84983886136", "NATIONAL_ID": "092091829401", "DATE_OF_BIRTH": "1991-05-20", "...": "..."},
  "org": null
}
```

What the generator sees is a cut-down view: id, name, gender, birth year, birth province code, carrier
and bank. Occupation and employer are shown only when the card requires JOB_TITLE or ORGANIZATION, so
that an unrelated job does not contradict the scenario.

Properties of the bank, checked by `assets.py selftest`:

- Every identifier passes the validator that will later judge the records, and none looks like a
  sample.
- Citizen ID agrees with gender, birth year and birth province; phone prefix belongs to the carrier;
  10-digit BHXH begins with a valid 2-digit GSO province code; 15-character BHYT carries a legal
  group/benefit-level pair under Decision 1351/QĐ-BHXH (`TE1`, `DN4`, `HC4`, `GD4`, `HS4`, `SV4`,
  `HT3`, `CA5`) and ends in the person's BHXH number; chip passports (`E`) carry 8 digits and non-chip
  (`B`/`C`/`P`) carry 7; 9-digit CMND prefixes fall in `01`–`38`; bank accounts and NAPAS BINs cover
  16 major Vietnamese banks. Every adult also has an international card number (`CARD_NUMBER_INTL`,
  scheme in `intl_card`) in a Visa, Mastercard or JCB issuer range.
- No phone, ID, account, tax code or card is shared by two personas.
- Family names follow the real distribution (Nguyễn about 30%), with southern spellings Huỳnh and Võ
  outside the north and no repeated syllables in any name. About 9 in 10 full names are unique.
- Every second household is built around a collision name (Hà, An, Long, Mai, Quý, Tài ...): one
  person of the gender and age a collision scenario calls for, until each such person exists in
  every split, twice in train.
- Households are single adults (38%), couples (13%), same-sex partners (2%), families with one to
  three children (28%), families with a grandparent at home (5%), single parents (7%) and an adult
  with one or both elderly parents (7%), set in `assets/sampling.json`. `relations` are mutual and
  say what the other person is to this one: spouse, partner, child, parent, sibling, grandparent or
  grandchild. Relatives share a household id and a split. Spouses are of opposite gender, both
  married, at one address. Partners are of the same gender and single on paper. A parent is at
  least 18 years older than the child, a minor lives with the parents, and a child carries the
  father's family name.
- Identifiers follow age. Under 18: no driver's licence, tax code, plate or card. Under 15: also no
  phone, e-mail, bank account, and only some have a passport. Under 10: no username or device
  either. Under 6 the health-insurance card is `TE1`. Every minor has a parent in the bank. Only
  people born by 2000 have an old 9-digit ID.
- A pupil's school matches the age: primary to 10, lower secondary to 14, upper secondary above.
- 40 personas are foreigners, one of each of eight nationalities in every split and two in train.
  They have `nationality`, a name and verified country passport number, an urban Vietnamese address,
  a Vietnamese phone and bank account, an international e-mail domain and card, and none of the
  citizen documents (citizen ID, insurance numbers, driver's licence, plate; foreign students also
  omit `TAX_CODE`).
- Named universities and city-specific hospitals (`Bệnh viện Đa khoa khu vực Thủ Đức`) match the
  persona's province or region.
- Ethnic groups are limited to the regions where they live (Khmer in the south, Tày and H'Mông in
  the north), and Cao Đài and Hòa Hảo to the south.
- All post-2025 ward names and province mergers in `assets/gazetteer.json` are verified against
  Resolution 202/2025/QH15 and the June 16, 2025 UBTVQH resolutions; `addr_pre` and `addr_post` align
  via verified `ward_merges` on 46 of 60 areas. Every one of the 34 provinces has at least one area.
- `split` is set per household: 80/5/10/5 into train, dev, test and test_ood for ordinary households,
  and an even deal for collision households, which gives about 66/10/13/11 over the whole bank.

## Value pack

Built per card from the persona: only what the card requires, in canonical form.

```json
{
  "value_pack_id": "vp-seed-000231",
  "PHONE": "+84983886136",
  "BANK_ACCOUNT": "0983886136",
  "ADDRESS": {"pre_2025": "275 hẻm 116 Trần Hưng Đạo, phường Xuân Khánh, quận Ninh Kiều, TP. Cần Thơ",
              "post_2025": "275 hẻm 116 Trần Hưng Đạo, phường Ninh Kiều, TP. Cần Thơ"},
  "OTHER_ID": {"kind": "mã khách hàng", "value": "KH40718352"},
  "ORG": {"name": "Công ty CP Nhựa Hưng Thịnh Phú", "TAX_CODE": "0283913600", "PHONE": "+842438571926", "ADDRESS": "..."},
  "OTHER_PEOPLE": [{"relation": "spouse", "name": "Đỗ Thị Thanh Tâm", "gender": "female",
                    "DATE_OF_BIRTH": "1993-03-08", "PHONE": "+84349151820"}],
  "notes": ["BANK_ACCOUNT is the person's phone number used as the account number: tag it BANK_ACCOUNT+PHONE where it is introduced as an account.",
            "Write these yourself, fitting the scenario: FINANCIAL_INFO."]
}
```

- `ADDRESS` is one string for a single era and a pair for `address_era: both`.
- MARITAL_STATUS and RELIGION are the persona's own unless the scenario implies a value (`SOFT` in
  `tools/assets.py`): a divorce means married, a pagoda means Buddhist.
- `OTHER_ID` carries a `kind`, chosen to match the scenario's wording where it names one. The model
  may still rename it.
- `ORG` appears for document-like formats in domains where an employer's details are natural.
- `OTHER_PEOPLE` holds the people the scenario's role names, and extra rows for row formats: two more
  people for `table_csv` and `code`, one for `json` and `log`. Each entry is a persona of the same
  split, cut down to name, gender, date of birth and the identifiers the card requires. `relation` is
  what the person is to the persona. A spouse, partner, child, parent or sibling is taken from the
  persona's household, and a `relative` becomes a grandparent or grandchild where there is one; when
  the persona has no such relative, an unrelated person of fitting gender and age
  stands in, never one with the persona's given name. An address is given only when it differs from
  the persona's. Extra rows for a pupil are other pupils of about the same age. In bulk these are the only
  other people who may carry identifiers.
- A persona under 18 always brings a parent when the card requires an identifier the minor lacks,
  and a persona under 15 always does. The parent's entry carries those identifiers.
- `notes` carry per-item instructions: the persona's part in the scene, dual-role values on
  `overlapping` cards, the card scheme when the number is an international one, and the free-text
  labels the model has to write itself (HEALTH, FINANCIAL_INFO, LOCATION, CRIMINAL_RECORD,
  POLITICAL_VIEW, SEXUAL_ORIENTATION, BIOMETRIC).
- `LOOKALIKES` holds a value for each look-alike kind the card requires that a generator could get
  wrong (hotline, amount, ref_id, non_dob_date, product_code).

Fill packs (`tools/fill_plan.py`) add two blocks and one dual role:

```json
{
  "SECRETS": {"card_expiry": "09/28", "cvv": "417", "otp": "582906"},
  "CONFUSABLES": [{"shape": "NATIONAL_ID", "kind": "ref_id", "value": "001087415203",
                   "how": "as a transaction number on a receipt or bank notice (mã giao dịch), written bare, never as anyone's own identifier"}]
}
```

- `SECRETS` holds one fresh value for each kind in `secrets_required`, in the formats of
  `secret_formats` in `schema/formats.json`. API keys get an invented prefix, never one listed in
  `denied_api_key_prefixes`. One-time codes, passwords and API keys never repeat; a PIN, CVV or
  expiry date may, as in life.
- `CONFUSABLES` holds one look-alike for each label in `confusables_required`: a value with that
  label's shape that is not that label here (a 12-digit transaction number that passes the citizen ID
  check, a 16-digit order number that fails Luhn, a 10-digit number with a mobile prefix, a 9-digit
  member number, a product code shaped like a passport or a plate, a date beside "sinh viên" or
  "sinh hoạt", an ID's issue date), the `NEG:` kind to tag it with, and where it goes, in English. No
  look-alike repeats a value of the persona bank or of another pack. The converter's C07 warns when
  no look-alike of that shape is in the record.
- About 30% of the fill cards that require `TAX_CODE` or `SOCIAL_INSURANCE` for an adult citizen
  carry the persona's citizen ID number as that value, as it has been since 1 July 2025 (tax code)
  and 1 August 2025 (social insurance), with a note to tag it `NATIONAL_ID+TAX_CODE` or
  `NATIONAL_ID+SOCIAL_INSURANCE`; all of them where the scenario says the number "là số định danh",
  none on a card that requires `OLD_NATIONAL_ID` (an old record keeps the old numbers), and the
  social insurance number only when the card does not also require `HEALTH_INSURANCE`.

A PII-free card has no persona and gets a look-alike pack:

```json
{"hotline": "1900263350", "amount": "72.000đ", "ref_id": "HD2026418205"}
```

## User message layout

Seed, fill and bulk messages share one layout. Seed and fill messages add a line of spare values for
other people in the scene; bulk messages end with exemplars.

```
Write one record per item below, in order.

Spare values, for other people or companies in a record (do not invent these kinds): TAX_CODE,
personal: ... TAX_CODE, company: ... CARD_NUMBER: ...          <- seed, fill and top-up

### Item ac-seed-000017
Card:
{ ...card JSON... }
Persona (use it exactly):
{ ...persona view... }
Value pack:
{ ...pack JSON... }

### Item ac-seed-000018
Card:
{ ...card JSON... }
PII-free item. Persona: none (persona_id null).
Look-alike pack: { ... }

### Exemplars (tone and tagging reference only)                 <- bulk stage only
[ ...three seed records in generation-output form, matched to the items' formats... ]
```

Requests are packed to a weight budget of 8 (`short`/`medium` weight 1, `long` weight 3, `xlong`
weight 8 — up to 8 short/medium cards, 2 long cards, or 1 xlong card). A scenario appears at most
once in a request.

## Sampling

Target shares, in percent (`assets/sampling.json`, `marginals`):

| Axis | Distribution |
|---|---|
| fmt | chat_turn 22, multi_turn 10, support_ticket 10, email 8, sms_zalo 8, json 8, table_csv 5, log 4, form 6, code 3, ocr 3, llm_output 8, document 5 |
| domain | telecom 18, banking 14, ecommerce 14, healthcare 8, hr 8, education 5, gov 8, realestate_utilities 5, insurance 4, legal 4, general_llm 12 |
| register | formal 25, neutral 30, chat 30, teencode_heavy 15 |
| diacritics | full 55, none 25, mixed 15, telex_leftover 5 |
| casing | normal 60, lower 25, upper 8, mixed 7 |
| num_fmt | plain 38, dotted 15, spaced 20, dashed 8, intl 12, mixed 7 |
| ctx_kw | formal 30, abbrev 30, teencode 15, english 10, none 15 |
| code_switch | none 55, light 25, heavy 10, english_carrier 10 |
| density | zero 25, single 20, medium 30, dense 15, overlapping 10 |
| length | short 40, medium 35, long 18, xlong 7 |
| address_era, when an address is required | pre_2025 40, post_2025 50, both 10 |
| extra form per eligible card | partial 15, masked 10, obfuscated 8, split 5 |

These are coverage weights, not measured gateway traffic. Replace the `fmt`, `domain` and `register`
rows once traffic statistics exist.

The sampler steers toward these shares while respecting constraints, then spends its remaining budget
on value pairs that have not appeared. Constraints it enforces:

- Register by format: chat formats take neutral, chat or teencode; tickets and e-mail take formal,
  neutral or chat; structured, scanned, document and assistant formats take formal or neutral.
- Length by format: single chat messages and SMS are short or medium; documents and assistant replies
  are medium to xlong; xlong also occurs in dialogues.
- `casing: upper` only in document, form, ocr and table_csv, and then PERSON is required.
  `casing: lower` not in document, ocr or llm_output.
- `diacritics: telex_leftover` only in typed formats (chat, SMS, ticket, e-mail).
- `ctx_kw: teencode` only in chat formats and tickets, with register chat or teencode.
  `ctx_kw: english` needs some English (`code_switch` not none) or a structured format.
- `register: teencode_heavy` excludes formal and English keywords, English-carrier text and upper case.
- `code_switch: english_carrier` takes English or no keywords, and full or no diacritics.
- `density: dense` is never short. `density: zero` has no labels or forms and is never `num_fmt: intl`.
- A short e-mail or support ticket is never `overlapping` and gets at most two labels from the
  sampler, since the format's own lines use up most of 60 words.
- `num_fmt: intl` requires PHONE. Any `num_fmt` other than plain requires, among the labels, an
  identifier people write in digit groups (phone, IDs, tax code, account, card, social-insurance
  number, licence), except on PII-free cards, where the look-alike numbers carry it. `address_era` is `na`
  exactly when ADDRESS is not required.
- A `split` form needs a numeric identifier and a format where splitting happens: log, table_csv,
  form, ocr, json.
- Labels per card: 1 for single, 2 to 4 for medium (2 to 3 when short), 6 to 8 for dense, 3 to 5 for
  overlapping, never more than the scenario offers.

Held-out values (`holdouts` in the config): formats `ocr` and `code`, domain `insurance`, form
`obfuscated`. They never appear in train, dev or test cards, and every test_ood card contains at
least one. These are defaults. Change them before bulk generation, never after.

The label quotas in the config count spans in finished records, where a value is often mentioned more
than once. On cards they only steer which labels get picked; the per-label span counts are audited on
the records at release.

## Seed plan

`assets.py seed-plan` wrote the 1,000 cards in `seed/`, split evenly between the two seed models
(floors in `sampling.json` `seed_plan`). Beyond the bulk sampling it guarantees: every axis value at
least 20 times, every label in at least 25 cards, every non-complete form at least 35 times, at least
one PII-free card for every format, and at least 100 planted name collisions (199 were reached). A
quarter of the cards go to the seed-test pools, with at least 100 that use no held-out value; release
v0.1 ignores the pools (guideline §7). `seed/coverage_report.md` shows what was reached. Meeting the
label floors costs some PII-free share and a few value pairs, which the report lists. The plan is
frozen: do not rerun `seed-plan`.

## Fill plan

`tools/fill_plan.py plan dataset/fill/` plans the 959 cards that take the release to 2,000 records
(`GENERATION_GUIDELINE.md` §2). It reuses the sampler, the persona picker and the pack builder, and
differs from the seed plan as follows:

- Every scenario belongs to one side (dev, or the held side of test and test_ood), fixed in
  `dataset/fill/partition.json` from the scenarios the generated and kept records already use. A
  scenario serves at most 8 cards in all, earlier ones included. The 74 new scenarios (32 dev, 42
  held, 10 of them PII-free) are in `assets/scenarios_fill.json`, each bound to a side. Its `overlay`
  adds rare labels to 16 scenarios of the frozen `assets/scenarios.json` and secret kinds to 21; the
  frozen file is not changed. The deal of the frozen scenarios ignores the new scenarios and the
  overlay labels, so an edit to `scenarios_fill.json` does not move it. Eight more scenarios, marked
  `topup` (`sc-fill-075`–`082`), serve only `fill_plan.py topup`, which wrote the 205 Fable cards in
  `dataset/topup/` under the same rules.
- Labels are dealt by shortfall against the support floors (§12 of the guideline), not by
  `label_quota_per_10k`, so the nine rare regex labels are upsampled. In dev and test every PII card
  takes one while any is short, and a scenario that lists two still-needed rare labels is much likelier,
  from another domain if need be (at half weight). The result is about 1.3 rare labels per PII card, at
  most 2 (3 on long cards), always in a scenario that lists them. Single-label cards are 12% of the
  fill instead of 20%, and they leave the two-label scenarios to other cards.
- About 35% of test cards and 30% of dev and OOD cards with a format-plus-keyword label get
  `ctx_kw: none`. The extra forms are partial 18%, masked 12%, obfuscated 8% (test_ood only), and
  split on 25% of the cards that can hold it (a split format and a numeric label), about 5% of the
  multi-label PII cards.
- Cards get `secrets_required` and `confusables_required` with the `SECRETS` and `CONFUSABLES`
  blocks above: a confusable on 40% of PII cards and two on every PII-free card. PII-free scenarios
  that carry secrets (a building's door PIN, a café's wifi password, a pasted config file) take about
  half the secret kinds, so that secrets do not crowd the rare labels off the PII cards; test_ood gets
  secrets only where its scenario has them.
- Astra cards are short or medium. Fable and Neon add 12% long cards; extra-long inputs come from the
  kept Seed A and B cards.
- New cards prefer personas never used before and avoid personas already used on the other side.
- Each split is sampled with up to 12 seeds, and the first whose cards meet every target is kept.

Batches are `fable_fill_NNN` (55) and `gemini_fill_NNN` (53), with a weight budget of 8 (eight short
or medium cards, or two long ones), and `astra_fill_NNN` (120, three short or medium cards).
`_fill_001`, `_fill_002` and `_fill_003` of each model are its dev, test and test_ood pilots, all
short or medium. `dataset/fill/coverage_report.md` shows what was reached. The plan is the same under
any `PYTHONHASHSEED`.

## Checks

`assets.py selftest` rebuilds a bank, samples 840 cards across train, test and test_ood, and fails on:
an invalid or shared identifier, identifiers that do not match a person's age, a minor without a
parent, a relation that is not mutual or crosses splits, implausible spouses or parents, a collision
name missing from a split, an incompatible card, a held-out value outside test_ood, a persona or
scenario from the wrong split, a collision scenario without its name, a number format without a
number, a pack that lacks a required identifier, a child persona without a parent in the pack, an
invalid value for a second person, a persona of the wrong gender for its scenario, more than 5% of
personas outside the scenario's age range, or a plan that differs between two processes given the same seed.
