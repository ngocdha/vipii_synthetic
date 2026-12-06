# Label taxonomy

34 labels, plus six secret kinds that are not personal data. The prompt-facing definitions live in
`prompts/label_guide.md`; this file adds the legal tier, the Layer 1 scope, the validator, and format
verification status. Machine-readable tables (province codes, phone prefixes, regexes, sample values,
context keywords, secret formats) are in `formats.json`, which the validator loads.

## Tiers

`tier` is derived by the pipeline, never written by a model.

| Tier | Meaning | Basis |
|---|---|---|
| basic | Basic personal data | Decree 356/2025/ND-CP, Article 3 |
| sensitive | Sensitive personal data | Decree 356/2025/ND-CP, Article 4(1) |
| quasi | Identifying only in combination; redaction is a policy choice | Article 3(11) catch-all |
| org | Value belongs to an organization (`owner: org`); not personal data | n/a |

The article mapping below was checked against the Vietnamese text of Decree 356/2025/ND-CP (Articles 3 and 4, effective 1 January 2026). Note that Article 4(1)(i) classifies VNeID account login names as sensitive; have legal confirm whether VNeID account names should be split out of `OTHER_ID` (`basic`) before the dataset card cites it.

## Layer 1 scope

The gateway's first layer is rule-based. `Layer 1` says what a regex detector is expected to catch and
how it is scored; everything else is annotated all the same and left to a later classifier.

| Layer 1 | Meaning | Labels |
|---|---|---|
| A | Format alone decides: a checksum, a numbering plan or a parse | NATIONAL_ID, PHONE, EMAIL, CARD_NUMBER, IP_ADDRESS |
| B | Format plus a nearby keyword; the shape alone is ambiguous | BANK_ACCOUNT, DATE_OF_BIRTH, PASSPORT, DRIVER_LICENSE, LICENSE_PLATE, TAX_CODE, SOCIAL_INSURANCE, HEALTH_INSURANCE, OLD_NATIONAL_ID |
| secret | Not personal data; a keyword plus a value shape (`⟦SECRET:kind|…⟧`, `secret_formats` in `formats.json`) | otp, pin, cvv, card_expiry, password, api_key |
| classifier | Needs a model; annotated so that rule precision can be scored and a classifier trained later | PERSON, ADDRESS, OTHER_ID, USERNAME, DEVICE_ID, the quasi labels, the Article 4 free-text labels |

Each span carries `ctx` (strong, weak or none): whether a keyword for its label stands within the
window set in `formats.json` (`ctx_keywords`). Tier B recall is reported separately for `ctx: none`.
Look-alikes shaped like a regex label carry `confusable_with`, which is where Layer 1 precision is
measured.

## Labels

"Ctx" = a rule-based detector needs a context keyword to accept the value. The dataset still contains
context-free mentions so that recall on them can be measured.

| Label | Tier | Layer 1 | Article | Format and validator (V06) | Ctx |
|---|---|---|---|---|---|
| NATIONAL_ID | basic | A | 3(7) | 12 digits; d1-3 in the 63-code province list; d4 in 0-3 (century and gender); d5-6 birth year, not in the future. Agreement with the persona is a warning (V20). Also the personal tax code and the social insurance number since 2025 | no |
| OLD_NATIONAL_ID | basic | B | 3(7) | 9 digits; invalid since 1 January 2025 but still in old documents | yes |
| PASSPORT | basic | B | 3(7) | Vietnamese: `B`/`C`/`P`/`D`/`H` + 7 digits, or `E` + 8 digits (chip); foreign: 1–2 letters + 7–8 digits or `YY` + 2 letters + 5 digits (France) | yes |
| TAX_CODE | basic | B | 3(11) | 10 digits with check digit, or 13-digit branch form; algorithm below | yes |
| PHONE | basic | A | 3(7) | Mobile: 0 + 9 digits with a prefix from `formats.json`. Landline: 11 digits starting 02. Canonical form E.164 | no |
| EMAIL | basic | A | 3(10) | RFC-like; no sample domains | no |
| BANK_ACCOUNT | sensitive | B | 4(1)(k) | 6-19 digits; no public checksum | yes |
| CARD_NUMBER | sensitive | A | 4(1)(k) | 13-19 digits, Luhn | weak |
| LICENSE_PLATE | basic | B | 3(7) | Regex in `formats.json`; province prefix 11-99 | yes |
| SOCIAL_INSURANCE | basic | B | 3(11) | 10 digits, or the citizen ID number since 1 August 2025 (`NATIONAL_ID+SOCIAL_INSURANCE`) | yes |
| HEALTH_INSURANCE | basic | B | 3(11) | 2 letters + digit 1-5 + 2-digit province + 10-digit BHXH number (15 chars), or the 10 digits alone | yes |
| DRIVER_LICENSE | basic | B | 3(7) | 12 digits (2 province, 1 century and gender, 2 year of issue, 7 serial) | yes |
| IP_ADDRESS | basic | A | 3(11) | Parses as IPv4 or IPv6 | no |
| DEVICE_ID | basic | classifier | 3(11) | IMEI, MAC, serial; not format-checked | yes |
| DATE_OF_BIRTH | basic | B | 3(2) | Real calendar date or a year, not in the future; canonical ISO | yes |
| OTHER_ID | basic | classifier | 3(11) | Free pattern; not format-checked | yes |
| PERSON | basic | classifier | 3(1) | Not format-checked; variants of the persona name are checked as a warning | no |
| ADDRESS | basic | classifier | 3(4) | Era rule (V17): pre_2025 has a district token, post_2025 has none | no |
| USERNAME | basic | classifier | 3(10) | Not format-checked | no |
| AGE | basic | classifier | 3(2) | Not format-checked | yes |
| GENDER | basic | classifier | 3(3) | Not format-checked | yes |
| NATIONALITY | basic | classifier | 3(5) | Not format-checked | yes |
| MARITAL_STATUS | basic | classifier | 3(8) | Not format-checked | yes |
| ORGANIZATION | quasi | classifier | 3(11) | Employer, school or unit of a person in the text | no |
| JOB_TITLE | quasi | classifier | 3(11) | Role of a person in the text | no |
| ETHNICITY | sensitive | classifier | 4(1)(a) | | no |
| RELIGION | sensitive | classifier | 4(1)(b) | | no |
| POLITICAL_VIEW | sensitive | classifier | 4(1)(b) | | no |
| HEALTH | sensitive | classifier | 4(1)(d) | | no |
| SEXUAL_ORIENTATION | sensitive | classifier | 4(1)(e) | | no |
| CRIMINAL_RECORD | sensitive | classifier | 4(1)(g) | The decree's wording is narrower: data held by law enforcement | no |
| FINANCIAL_INFO | sensitive | classifier | 4(1)(k) | Balance, salary, debt, credit, transactions tied to a person | no |
| LOCATION | sensitive | classifier | 4(1)(h) | Position from positioning services; city-level mentions are out | no |
| BIOMETRIC | sensitive | classifier | 4(1)(dd) | Includes genetic characteristics | no |

Tier rationale on borderline labels: `HEALTH_INSURANCE` is an identifier rather than health status,
so it carries the `basic` tier. `BANK_ACCOUNT` carries the `sensitive` tier on the conservative
reading that an account number falls under financial information in Article 4(1)(k), which names bank
card data and transaction history explicitly; confirm this reading with legal.

## Deliberately out of scope

- Passwords, OTPs, PINs, card security codes and expiry dates, API keys and tokens as personal data.
  Article 4(1)(i) and (k) make e-ID and bank credentials sensitive, but they identify no one. They
  are tagged as secrets (`⟦SECRET:kind|…⟧`, stored in a record's `secrets`) so that the gateway's
  secret rules can be scored on the same records; they never count as PII spans.
- Images (Article 3(6)), images of identity cards (4(1)(i)). Text only.
- Place of birth and native place at province level (Article 3(4)). A province name alone is not
  taggable by a detector and is not identifying. Full addresses are in scope.
- Family relationships as such (3(9)). Named relatives are PERSON spans.
- Online behaviour tracking data (4(1)(l)). It is a property of logs, not a span.

## Changes in 2025 that the data reflects

- From 1 July 2025 (Circular 86/2024/TT-BTC), a citizen's 12-digit `NATIONAL_ID` serves as their
  personal tax code (`NATIONAL_ID+TAX_CODE`). Older 10-digit personal codes still appear in old
  documents and are `TAX_CODE` alone.
- From 1 August 2025 (Official Letter 1804/BHXH-QLT), the citizen ID number replaces the social
  insurance number (`NATIONAL_ID+SOCIAL_INSURANCE`). The 10-digit BHXH code still appears, and is the
  tail of the 15-character health insurance card code.
- 9-digit CMND cards lost validity after 31 December 2024 (Law on Identification 2023, Article 46).
  `OLD_NATIONAL_ID` stays because old contracts, records and copied forms still carry it.
- Licence plates follow Circular 79/2024/TT-BCA from 1 January 2025, and the police have issued
  driver's licences since 1 March 2025 (Circular 12/2025/TT-BCA). Neither changes the formats above.
- The Law on Personal Data Protection (91/2025/QH15) and Decree 356/2025/ND-CP take effect on
  1 January 2026. The article numbers in the tables are the decree's.

The fill plan gives about 30% of personal `TAX_CODE` and `SOCIAL_INSURANCE` values as the citizen ID
number, with the dual tag.

## Formats

Tax code check digit, from python-stdnum `stdnum.vn.mst` (Circular 105/2020/TT-BTC):

```
weights = 31 29 23 19 17 13 7 5 3          (applied to digits 1-9)
check   = 10 - (sum(weight * digit) mod 11)
valid   = check < 10 and digit 10 == check   (a prefix whose check is 10 has no valid code)
also    : digits 3-9 not all zero; 13-digit form = valid 10 digits + branch 001-999
```

Citizen ID: the 63 province codes (`001`–`096`, with gaps) follow Circular 59/2021/TT-BCA. The July
2025 merger to 34 provinces did not renumber them; Decision 19/2025/QD-TTg defines separate
two-digit administrative codes not used in the ID number.

Phone prefixes (MIC Vietnam numbering plan): Viettel `032`–`039`, `086`, `096`–`098`; Vinaphone
`081`–`085`, `088`, `091`, `094`; MobiFone `070`, `076`–`079`, `089`, `090`, `093`; Vietnamobile
`052`, `056`, `058`, `092`; Gmobile `059`, `099`; iTel `087`; Wintel `055`. `095` (legacy S-Fone)
is excluded from generation. Landlines are 11 digits including the leading `0`. `1800`/`1900`
hotlines are 8 or 10 digits. Number portability means a prefix suggests, but does not prove, the
carrier, so carrier agreement is only a warning.

License plates accepted by the regex: `30E-123.45`, `51F-12345`, `59-X1 123.45`, `59X1-123.45`,
`29K-1234`, `51LD-123.45`.

## Verification status

| Item | Status |
|---|---|
| Passport number | Verified: Vietnamese non-chip passports use 1 letter (`P`/`C`/`B`/`D`/`H`) + 7 digits (8 chars, Circular 31/2023/TT-BCA) and chip-attached ordinary passports use `E` + 8 digits (9 chars). Foreign personas follow verified country patterns (KR `M`+8d, JP `T`/`M`+L+7d, CN `E`+8d, US `A`+8d, FR `YY`+2L+5d, LA `P`+7d, IN L+7d, AU `P`/`R`+L+7d). Validator regex accepts all of these |
| Driver licence number | Verified against Circular 12/2017/TT-BGTVT & Circular 35/2024/TT-BGTVT: 2-digit province + 1-digit century/gender + 2-digit year of passing/issue + 7 serial digits |
| Health & social insurance | Verified: BHYT 15-char structure and group-to-benefit-level rules (`TE` → level 1 for under-6, `DN`/`HC`/`HS`/`SV`/`GD` → level 4, `HT` → 3, `CA` → 5) follow Decision 1351/QĐ-BHXH; 10-digit BHXH starts with the 2-digit GSO province code of first registration (Decision 595/QĐ-BHXH) |
| Bank account lengths | Community-reported typical lengths across 16 major Vietnamese banks (NAPAS BINs officially verified); treat lengths as typical, not strict rules |
| Decree 356 lists | Verified against official Vietnamese text of Decree 356/2025/ND-CP (Articles 3 and 4(1), clauses `a, b, c, d, đ, e, g, h, i, k, l, m`); confirm legal policy on `BANK_ACCOUNT` (4(1)(k)) and VNeID login name (4(1)(i)) |
| CCCD province list | Verified 63/63 codes (`001`–`096`) against Circular 59/2021/TT-BCA |
