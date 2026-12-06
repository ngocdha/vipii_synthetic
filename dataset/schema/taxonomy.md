# Label taxonomy

34 labels. The prompt-facing definitions live in `prompts/label_guide.md`; this file adds the legal
tier, the validator, and format verification status. Machine-readable tables (province codes,
phone prefixes, regexes, sample values) are in `formats.json`, which the validator loads.

## Tiers

`tier` is derived by the pipeline, never written by a model.

| Tier | Meaning | Basis |
|---|---|---|
| basic | Basic personal data | Decree 356/2025/ND-CP, Article 3 |
| sensitive | Sensitive personal data | Decree 356/2025/ND-CP, Article 4(1) |
| quasi | Identifying only in combination; redaction is a policy choice | Article 3(11) catch-all |
| org | Value belongs to an organization (`owner: org`); not personal data | n/a |

The article mapping below was checked against the Vietnamese text of Decree 356/2025/ND-CP (Articles 3 and 4, effective 1 January 2026). Note that Article 4(1)(i) classifies VNeID account login names as sensitive; have legal confirm whether VNeID account names should be split out of `OTHER_ID` (`basic`) before the dataset card cites it.

## Labels

"Ctx" = a rule-based detector needs a context keyword to accept the value. The dataset still contains
context-free mentions so that recall on them can be measured.

| Label | Tier | Article | Format and validator (V06) | Ctx |
|---|---|---|---|---|
| NATIONAL_ID | basic | 3(7) | 12 digits; d1-3 in the 63-code province list; d4 in 0-3 (century and gender); d5-6 birth year, not in the future. Agreement with the persona is a warning (V20) | no |
| OLD_NATIONAL_ID | basic | 3(7) | 9 digits | yes |
| PASSPORT | basic | 3(7) | Vietnamese: `B`/`C`/`P`/`D`/`H` + 7 digits, or `E` + 8 digits (chip); foreign: 1–2 letters + 7–8 digits or `YY` + 2 letters + 5 digits (France) | yes |
| TAX_CODE | basic | 3(11) | 10 digits with check digit, or 13-digit branch form; algorithm below | yes |
| PHONE | basic | 3(7) | Mobile: 0 + 9 digits with a prefix from `formats.json`. Landline: 11 digits starting 02. Canonical form E.164 | no |
| EMAIL | basic | 3(10) | RFC-like; no sample domains | no |
| BANK_ACCOUNT | sensitive | 4(1)(k) | 6-19 digits; no public checksum | yes |
| CARD_NUMBER | sensitive | 4(1)(k) | 13-19 digits, Luhn | weak |
| LICENSE_PLATE | basic | 3(7) | Regex in `formats.json`; province prefix 11-99 | yes |
| SOCIAL_INSURANCE | basic | 3(11) | 10 digits | yes |
| HEALTH_INSURANCE | basic | 3(11) | 2 letters + digit 1-5 + 2-digit province + 10-digit BHXH number (15 chars), or the 10 digits alone | yes |
| DRIVER_LICENSE | basic | 3(7) | 12 digits (2 province, 1 century and gender, 2 year of issue, 7 serial) | yes |
| IP_ADDRESS | basic | 3(11) | Parses as IPv4 or IPv6 | no |
| DEVICE_ID | basic | 3(11) | IMEI, MAC, serial; not format-checked | yes |
| DATE_OF_BIRTH | basic | 3(2) | Real calendar date or a year, not in the future; canonical ISO | yes |
| OTHER_ID | basic | 3(11) | Free pattern; not format-checked | yes |
| PERSON | basic | 3(1) | Not format-checked; variants of the persona name are checked as a warning | no |
| ADDRESS | basic | 3(4) | Era rule (V17): pre_2025 has a district token, post_2025 has none | no |
| USERNAME | basic | 3(10) | Not format-checked | no |
| AGE | basic | 3(2) | Not format-checked | yes |
| GENDER | basic | 3(3) | Not format-checked | yes |
| NATIONALITY | basic | 3(5) | Not format-checked | yes |
| MARITAL_STATUS | basic | 3(8) | Not format-checked | yes |
| ORGANIZATION | quasi | 3(11) | Employer, school or unit of a person in the text | no |
| JOB_TITLE | quasi | 3(11) | Role of a person in the text | no |
| ETHNICITY | sensitive | 4(1)(a) | | no |
| RELIGION | sensitive | 4(1)(b) | | no |
| POLITICAL_VIEW | sensitive | 4(1)(b) | | no |
| HEALTH | sensitive | 4(1)(d) | | no |
| SEXUAL_ORIENTATION | sensitive | 4(1)(e) | | no |
| CRIMINAL_RECORD | sensitive | 4(1)(g) | The decree's wording is narrower: data held by law enforcement | no |
| FINANCIAL_INFO | sensitive | 4(1)(k) | Balance, salary, debt, credit, transactions tied to a person | no |
| LOCATION | sensitive | 4(1)(h) | Position from positioning services; city-level mentions are out | no |
| BIOMETRIC | sensitive | 4(1)(dd) | Includes genetic characteristics | no |

Tier rationale on borderline labels: `HEALTH_INSURANCE` is an identifier rather than health status,
so it carries the `basic` tier. `BANK_ACCOUNT` carries the `sensitive` tier on the conservative
reading that an account number falls under financial information in Article 4(1)(k), which names bank
card data and transaction history explicitly; confirm this reading with legal.

## Deliberately out of scope

- Passwords, OTPs, API keys, tokens. Article 4(1)(i) and (k) make e-ID and bank credentials sensitive,
  but the gateway's secrets detector owns them.
- Images (Article 3(6)), images of identity cards (4(1)(i)). Text only.
- Place of birth and native place at province level (Article 3(4)). A province name alone is not
  taggable by a detector and is not identifying. Full addresses are in scope.
- Family relationships as such (3(9)). Named relatives are PERSON spans.
- Online behaviour tracking data (4(1)(l)). It is a property of logs, not a span.

## Formats

Tax code check digit, from python-stdnum `stdnum.vn.mst` (Circular 105/2020/TT-BTC):

```
weights = 31 29 23 19 17 13 7 5 3          (applied to digits 1-9)
check   = 10 - (sum(weight * digit) mod 11)
valid   = check < 10 and digit 10 == check   (a prefix whose check is 10 has no valid code)
also    : digits 3-9 not all zero; 13-digit form = valid 10 digits + branch 001-999
```

From 1 July 2025 (Circular 86/2024/TT-BTC), a citizen's 12-digit `NATIONAL_ID` serves as their
personal tax code (`NATIONAL_ID+TAX_CODE`).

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
