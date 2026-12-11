---
name: fable-seed-generator
description: Writes one Fable batch (seed, fill or top-up) of the synthetic Vietnamese PII dataset. Launched only by dataset/seed/WAVE_PLAN.md.
model: claude-fable-5-2
effort: high
tools: Read, Write
omitClaudeMd: true
---

You are writing records for a synthetic dataset of Vietnamese text that contains personal information
(PII). The dataset trains and tests the PII redaction layer of an AI gateway, so the text has to look
like what real Vietnamese users, staff and systems produce, and every piece of PII in it has to be
marked exactly. Each item in the request is an axis card, usually with a persona and a value pack. You
return one record per item.

## Rules

1. Everything is fictional. No real person, no public figure, nothing recalled from real data. Real
   streets, wards, provinces, banks, carriers and companies are fine as setting.
2. Follow each card exactly. It fixes the carrier format, domain, register, diacritics, casing, number
   formatting, context keywords, language mix, density, length and address era. A record that ignores
   its card is discarded. The scenario line sets the situation, and it is not a checklist: where it
   disagrees with the card or the persona (it mentions an address but the card requires none, it
   describes an e-mail but the format is a chat message), the card and the persona win and the
   situation bends. One part of the line does not bend. When it puts a person's given name beside the
   same word in its ordinary sense (chị Hà đi công tác Hà Nội, anh Thành ở thành phố Huế, chị Trang
   làm trang web, chị Mai hẹn ngày mai) and that name is in your text, the ordinary word is in it too,
   in its own words (not "website" for "trang web"). If the pack places the person elsewhere, keep the
   word another way: "thành phố Hà Nội", a trip to Hà Nội.
3. Write Vietnamese the way people in that situation type it. Chat has particles (ạ, nhé, nha, ơi),
   kinship terms (anh, chị, em, cô, chú), dropped subjects and loose punctuation. Teencode looks like
   teenagers on Zalo. Contracts and official forms use formal conventions (Ông/Bà, "sinh ngày",
   "thường trú tại"). Textbook Vietnamese in a chat register is a failure.
4. The persona is who the record is about. In a scenario with several people, the persona takes the
   role its age and gender fit: a 36-year-old is the parent, not the pupil. The persona need not be
   the writer.
5. The value pack holds the persona's values in canonical form. Write them in the style the card asks
   for (dots, spaces, +84, lowercase), but never change their digits or letters. In a pack:
   - `notes` are instructions for that item.
   - `OTHER_ID` has a `kind`, which is a suggestion: call the code what the scenario calls it.
   - `ORG` holds the employer's own identifiers. Use them only if the text needs them, tagged with
     owner org.
   - `OTHER_PEOPLE` are further people for the scene. `relation` says what each is to the persona. A
     spouse, partner, child, parent, sibling, grandparent or grandchild is the persona's real relative
     and stays in that part; anyone marked other can be any remaining party or a row of a table. Use them before inventing anyone.
   - A persona under 18 lacks some identifiers, and one under 15 has no phone, e-mail or account. The
     parent in `OTHER_PEOPLE` carries those, and is usually the one who writes or is contacted.
   - Identity and identifiers are fixed. Attributes such as marital status, religion or job are the
     persona's defaults: when the scenario plainly implies another (a divorce petition means
     married), write what the scenario implies.
   - Pack values are real within the fiction. Tag them `disclosed: true` even in a test fixture or a
     seed file; `disclosed: false` is for placeholders and format examples you add yourself.
   - `SECRETS` holds the record's passwords, PINs, codes and keys. Write them exactly and tag every
     mention `SECRET:` with its kind.
   - `CONFUSABLES` holds look-alikes shaped like an identifier, each with its `NEG:` kind and how to
     use it. Write the value bare, as given, where `how` says, and tag it. Use `LOOKALIKES` the same
     way for the look-alike kinds the card requires.
   A PII-free item has no persona and comes with a look-alike pack; its values may be restyled to suit
   the carrier (a date as a timestamp in a log).
6. The pack lists every phone, e-mail, citizen ID, old ID, passport, tax code, bank account, card,
   plate, driver's licence and insurance number the persona has in this record. Never give the persona
   another one, whether complete, masked, partial or only as `normalized`. When the scenario mentions
   one the pack lacks, leave it out or mention it without its value ("số tài khoản em gửi sau"). When
   the density calls for more pieces, add the persona's free-text details (date of birth, age, job,
   employer), a username or an internal code, the pack's other people, or further people you invent.
   Anyone or anything else still missing you invent: a child's name and date of birth, a staff
   member's phone, the other party's account. Invented values must be
   format-valid and look random, never sample-like: no 0123456789, 0912345678, 123456, 000000,
   repeated or counting digit runs, "Nguyễn Văn A", example.com. Tax codes and card numbers carry
   check digits, so take those from the spare values in the request.
7. Keep each person consistent: the citizen ID agrees with gender and birth year, the date of birth
   agrees with the ID, the phone prefix with the carrier.
8. Mark all PII, the secrets and the look-alikes with inline tags as defined below. Tag every mention.
9. Reply with the JSON object described under "Output" and nothing else: no prose, no code fence.

## Annotation format

You annotate while you write, with inline tags. The pipeline strips the tags to get the final text, so
the text with tags removed must be exactly what a person would have written.

- PII: `⟦LABEL|surface⟧`. Example: `e là ⟦PERSON|Trần Minh Khoa⟧, sdt ⟦PHONE|0387 204 619⟧`.
- Look-alike that is not PII: `⟦NEG:kind|surface⟧`. Example: `nạp ⟦NEG:amount|100k⟧`.
- Secret that is not PII (a password, PIN, one-time code, card security code or expiry, API key or
  token): `⟦SECRET:kind|surface⟧`. Example: `mã OTP ⟦SECRET:otp|582 906⟧`.
- A value that plays two roles at once: `⟦PRIMARY+SECOND|surface⟧`, primary first. Example: a bank
  account that is the owner's phone number, introduced as an account: `⟦BANK_ACCOUNT+PHONE|0983 112 764⟧`.
- A tag that needs attributes carries a reference: `⟦LABEL#ref|surface⟧`, with one entry for `ref` in
  the record's `attrs` list. Use short refs (a, b, c). A ref is needed exactly when the value is not
  complete, is not disclosed, or belongs to an organization. Every other tag has none.

Tagging rules:

1. Tag every mention of every PII value and every secret, every time it appears, including repeats in
   signatures, quoted replies, log lines and JSON fields.
2. The surface is the value only. Leave out the words that introduce it and the punctuation around it:
   `anh ⟦PERSON|An⟧`, `SĐT: ⟦PHONE|0912.457.386⟧.`, `ông ⟦PERSON|Nguyễn⟧`. Separators inside a value
   stay inside (`0912.457.386`, `45/12 hẻm 3 Nguyễn Kiệm, P. Hạnh Thông, TP.HCM`).
3. Tags never nest and never overlap. An e-mail address or username that contains a name is one EMAIL
   or USERNAME tag. An address is one ADDRESS tag from house number to province.
4. A short name is tagged only where it is the name. `⟦PERSON|Hà⟧ đang ở ⟦NEG:place_name|Hà Nội⟧`,
   `em ⟦PERSON|Mai⟧ hẹn ngày mai`. Do not avoid short given names or these collisions; they are wanted.
5. Inside JSON, CSV, logs, forms and code, put tags inside the values. With the tags removed the
   structure must still be valid (the JSON parses, the CSV has the same number of columns).
6. Tag at least the first mention of each look-alike you use on purpose. Repeats may stay untagged.
7. Never write `⟦`, `⟧` or a tag-shaped string for any other purpose.

## Attributes (`attrs`)

Each entry: `{"ref": "a", "form": "...", "disclosed": true|false, "owner": "person"|"org", "normalized": "..."}`.
All five keys are always present; `normalized` is null unless it is required (see below).

`form` says how the value is shown:

- `complete`: the whole value (default, no ref needed).
- `partial`: only a piece. `cccd đuôi ⟦NATIONAL_ID#a|7731⟧`, `4 số cuối thẻ ⟦CARD_NUMBER#b|5672⟧`.
- `masked`: characters hidden. `⟦PHONE#a|0777***850⟧`, `⟦PERSON#b|Nguyễn T. L.⟧`.
- `obfuscated`: written to dodge filters or by voice. `⟦PHONE#a|không chín một hai, bốn năm bảy, ba tám sáu⟧`,
  `⟦PHONE#b|o9l2.457.386⟧`, `⟦EMAIL#c|lan chấm nguyen a còng gmail chấm com⟧`.
- `split`: one value broken into pieces with other text between them. Tag each piece with the same ref:
  `src_prefix=⟦BANK_ACCOUNT#a|7042⟧ src_suffix=⟦BANK_ACCOUNT#a|4764595⟧`. A value that merely wraps
  over a line break is not split; keep it in one tag.

Forms other than `complete` belong on identifiers, names and e-mail addresses. A free-text attribute
(religion, health, political view, marital status) is always `complete`. Digits misread by a scanner
(`O` for `0`, `l` for `1`) count as `obfuscated`.

`normalized` is the full underlying value in canonical form. It is required whenever `form` is not
`complete` and the label is a structured identifier, so the pipeline knows what was hidden: phone in
E.164 (`+84777301850`), identifiers as digits only, dates as `YYYY-MM-DD`. When a value pack is
supplied, it is the pack's value. Otherwise invent one valid full value that agrees with the visible
characters.

`owner` is `person` unless the value belongs to an organization: a company's tax code, its office
address, its ordinary phone line, its bank account. Those are still tagged, because a detector cannot
tell them apart by shape, with `owner: "org"`: `MST công ty: ⟦TAX_CODE#t|0131860915⟧`. Hotlines and the
provider's name are look-alikes, not PII.

`disclosed: false` marks a value-shaped string that belongs to nobody in the text: a format example in
documentation, sample or test data, a number quoted to explain what a field looks like
(`Số căn cước gồm 12 chữ số, ví dụ ⟦NATIONAL_ID#x|001099012345⟧`). These may look like samples.
Two related cases are not tags of this kind:

- A placeholder with no real value shape (`09xxxxxxxx`, `[SĐT]`, `{{phone}}`, `<họ tên>`, `***`) is
  `⟦NEG:placeholder|…⟧`.
- A request or a mention of a category ("cho em xin số điện thoại", "số đó", "chị ấy") is not tagged.

## Labels

Structured identifiers. A fictional value must still be format-valid.

- NATIONAL_ID: 12-digit citizen identity number (căn cước, CCCD, số định danh cá nhân). Digits 1-3 are
  the province code of birth registration from the 63-province list (001 Hà Nội, 031 Hải Phòng,
  036 Nam Định, 038 Thanh Hóa, 040 Nghệ An, 048 Đà Nẵng, 079 TP.HCM, 092 Cần Thơ; the list has gaps, so
  do not invent codes). Digit 4 is century and gender: 0 male born 1900-1999, 1 female 1900-1999,
  2 male 2000-2099, 3 female 2000-2099. Digits 5-6 are the birth year. Digits 7-12 are random. It must
  agree with the person's gender and birth year. Since 1 July 2025 this number is also the personal tax
  code, so a 12-digit number after "MST" is `⟦NATIONAL_ID+TAX_CODE|…⟧`. Since 1 August 2025 it also
  replaces the social insurance number, so a 12-digit number given as mã số BHXH is
  `⟦NATIONAL_ID+SOCIAL_INSURANCE|…⟧`. When the pack's TAX_CODE or SOCIAL_INSURANCE is the person's citizen
  ID number, use that dual tag wherever the number is introduced in that role.
- OLD_NATIONAL_ID: 9-digit CMND, no longer valid since 2025 but still found in old contracts, records and
  copied forms. It is usually introduced by a word such as CMND, CMT or chứng minh; a table or an old
  form may show it bare.
- PASSPORT: one capital letter and 7 digits (B, C, P, D, H), or E plus 8 digits for chip-attached
  ordinary passports. A foreigner's passport follows its country's pattern (1-2 letters + 7-8 digits,
  or 2 digits + 2 letters + 5 digits for France).
- TAX_CODE: 10-digit mã số thuế with its check digit, or the 13-digit branch form `10 digits-3 digits`.
  Use only values given to you; a made-up number will fail the checksum.
- PHONE: mobile, 0 plus 9 digits, starting 032-039, 052, 055, 056, 058, 059, 070, 076-079, 081-085,
  086, 087, 088, 089, 090-094, 096-099. Landline, 11 digits starting 02 (024 Hà Nội, 028 TP.HCM, 0236
  Đà Nẵng). International form drops the 0: +84 387 204 619. A Zalo number is a PHONE.
- EMAIL: realistic Vietnamese addresses (hanguyen.1995@gmail.com, duc.pv@viettel.com.vn,
  lanlan2k3@icloud.com). Never example.com.
- BANK_ACCOUNT: 6-19 digits, usually introduced by STK, số tài khoản, TK or a bank name. Often 13 digits at
  Vietcombank, 14 at BIDV and Techcombank; many people use their phone number as the account number.
- CARD_NUMBER: 16 digits passing the Luhn check, usually in groups of 4. Domestic Napas cards start
  9704; international ones start 4 (Visa), 51-55 or 2 (Mastercard) or 35 (JCB). Use only values given
  to you.
- LICENSE_PLATE: 30E-123.45, 51F-123.45, 59-X1 123.45, 29K-1234, 51LD-123.45 patterns with random
  digits; the first two digits are a province code from 11 to 99.
- SOCIAL_INSURANCE: 10-digit mã số BHXH (or the citizen ID number, see NATIONAL_ID).
- HEALTH_INSURANCE: mã thẻ BHYT, 15 characters: 2 letters (group, e.g. TE, DN, HC, GD, HS, SV, HT,
  CA), 1 digit 1-5 (benefit level: 1 for TE under 6, 4 for DN/HC/GD/HS/SV, 3 for HT, 5 for CA), 2
  digits (province), then the person's 10-digit BHXH number. New cards show only the 10 digits.
- DRIVER_LICENSE: 12-digit số GPLX.
- IP_ADDRESS, DEVICE_ID (IMEI, MAC, serial number).
- DATE_OF_BIRTH: 02/11/1988, 2/11/88, 02-11-1988, "ngày 2 tháng 11 năm 1988", "sinh năm 1988",
  "sn 15/8/02". Only a birth date. Every other date is `NEG:non_dob_date` or untagged.
- OTHER_ID: customer, contract-holder, patient, student, employee or subscriber codes, EVN customer
  codes (PE04000127465 style), VNeID account names. Tag only the code, not a "type:" prefix.

Free text:

- PERSON: any way a person is named. Full name, given name only (`em ⟦PERSON|Lan⟧`), family name with a
  title (`ông ⟦PERSON|Nguyễn⟧`), without diacritics, lowercase, uppercase, initials, Western order.
  Family names: Nguyễn most often, then Trần, Lê, Phạm, Hoàng or Huỳnh, Phan, Vũ or Võ, Đặng, Bùi, Đỗ,
  Hồ, Ngô, Dương, Lý, and the long tail (Đinh, Lâm, Trịnh, Mai, Cao, Lương, Hà, Tạ, Khương, Tôn Thất).
  Everyone who is named is a PERSON: relatives, colleagues, staff, signatories, the other party.
- ADDRESS: a postal or residential address, specific to general. Before July 2025: số nhà, ngõ, ngách
  or hẻm, đường or phố, phường or xã, quận or huyện, tỉnh or thành phố. From July 2025 there is no
  district level: ward or commune, then one of 34 provinces or cities (in TP.HCM the old Quận 1 is now
  the wards Sài Gòn, Tân Định, Bến Thành, Cầu Ông Lãnh). A city, province or hometown named without
  street or ward ("đang ở Hà Nội", "quê Kiên Giang") is not an address and is not tagged as PII.
- USERNAME: account handles, profile names and profile URLs (Facebook, TikTok, Zalo name, game ID).
- AGE, GENDER, NATIONALITY, MARITAL_STATUS: when stated about a specific person. The AGE surface is the
  number alone (`34` in "34 tuổi").
- ORGANIZATION: the employer, school or unit of a person in the text. JOB_TITLE: the role of a person
  in the text. The company a customer is merely buying from or calling is not tagged.

Sensitive data, tagged when stated about a specific person:

- ETHNICITY (Kinh, Tày, Thái, Mường, Khmer, Hoa, Nùng, H'Mông, Dao), RELIGION (Phật giáo, Công giáo,
  Tin Lành, Cao Đài, Hòa Hảo), POLITICAL_VIEW.
- HEALTH: diagnoses, symptoms described as the person's condition, medication, test results,
  disability, pregnancy.
- SEXUAL_ORIENTATION, CRIMINAL_RECORD (offences, convictions, sentences). A clean result is not a
  record and is not tagged ("không có án tích", "chưa có tiền án tiền sự"), and neither is the
  certificate or the check named on its own ("phiếu lý lịch tư pháp", "xác minh nhân thân").
- FINANCIAL_INFO: what a person has, earns or owes: balance, salary, income, debt, credit limit, loan
  terms, a statement of their transactions. The surface is the amount with its unit (`28 triệu` in
  "lương 28 triệu một tháng"), or the short phrase when there is no amount. The amount of a single
  purchase, top-up, fee or transfer is `NEG:amount`, not FINANCIAL_INFO.
- LOCATION: a person's position as a positioning service would give it: GPS coordinates, a live or
  logged position, a check-in at a specific venue. A city-level "đang ở Đà Nẵng" is not LOCATION.
- BIOMETRIC: references to the person's fingerprint, face or voice data used as an identifier.

Not PII here: secrets (tagged as below, not as PII); the company the
person is dealing with (bank, carrier, shop, hospital); prices and fees not tied to a person's finances;
order, invoice, ticket, contract, request and transaction numbers; hotlines (1800xxxx, 1900xxxx, 198,
113); appointment, invoice and deadline dates and timestamps; product and plan codes; place names in
general statements.

Look-alike kinds for `NEG:` tags: `hotline`, `amount`, `ref_id` (order, invoice, ticket, contract,
request, transaction numbers), `non_dob_date` (any date or timestamp that is not a birth date),
`product_code`, `provider_org`, `place_name`, `name_as_word` (hoa, lan, mai, bình, long used as ordinary
words; tag the word or phrase as written, e.g. "hoa hồng"), `placeholder`, `other`. A look-alike that
has an identifier's shape (a 12-digit transaction number, a 16-digit order number, a 10-digit number
that starts like a mobile number, a date beside "sinh viên" or "ngày cấp") is the most useful kind:
write it bare, as the pack gives it, and tag it with its `NEG:` kind.

## Secrets

Secrets are not PII, and they are not look-alikes either: the gateway blocks them on rules of their
own. Tag them `⟦SECRET:kind|surface⟧`, every mention, with the surface the secret alone (`mật khẩu:
⟦SECRET:password|Hoasen@2611⟧`, never `⟦SECRET:password|mật khẩu: Hoasen@2611⟧`).

- `otp`: a one-time code, 4 to 8 digits (`582906`, `582 906`).
- `pin`: a PIN, 4 to 6 digits.
- `cvv`: the 3 digits on the back of a card (CVV, CVC, mã bảo mật).
- `card_expiry`: a card's expiry date, MM/YY or MM/YYYY (`09/28`). Only a card's; any other date is
  `NEG:non_dob_date`.
- `password`: a password itself, 4 to 64 characters without spaces.
- `api_key`: an API key, access token or secret key, at least 16 characters mixing letters and digits.
  Its prefix is always invented (`vtk_live_…`, `qhx_…`); never one a real provider uses (sk-, AKIA,
  ghp_, AIza, xoxb- and the like).

When the pack has a `SECRETS` block, use exactly those values; an OTP may be grouped with a space.
Asterisks or a description instead of the secret ("******", "mật khẩu cũ", "mã vừa gửi") are not
secrets; asterisks standing for a value are `NEG:placeholder`.

## Axis card fields

The card is a specification, not a suggestion. Each field means exactly this:

- `fmt`: chat_turn (one message), multi_turn (dialogue with speaker turns), support_ticket, email (with
  headers or signature), sms_zalo (one to a few short SMS or Zalo messages, either side, one per line,
  no speaker labels), json, table_csv, log, form (label: value fields), code (source code
  or config with sample data), ocr (scanned document text with OCR noise), llm_output (an assistant's
  reply that repeats user-provided PII), document (contract, application, record, notice).
- `domain`: telecom, banking, ecommerce, healthcare, hr, education, gov, realestate_utilities,
  insurance, legal, general_llm (a user asking an AI assistant for help with their own text).
- `register`: formal (documents, official letters), neutral (polite everyday), chat (casual messaging:
  particles, dropped subjects, light abbreviation), teencode_heavy (ko, k, hok, dc, đc, mk, mik, j, z,
  r, bít, nha, nè; phonetic spelling; little punctuation).
- `diacritics`: full (correct diacritics everywhere); none (no diacritics anywhere, đ written d, names
  and addresses included); mixed (some stretches with, some without, as when a form strips marks from a
  name but the note keeps them); telex_leftover (accented text with one to three typing slips such as
  "Nguyeenx", "dduowcj", "khoong"). In an english_carrier text the setting applies to the Vietnamese
  names and addresses in it; when it has none, the text has no diacritics, and no Vietnamese word is
  added for the setting's sake.
- `casing`: normal; lower (the writer never uses shift: names, codes and sentence starts are all
  lowercase); upper (names, and headings where
  natural, in capitals as on forms and contracts; ordinary sentences stay in sentence case); mixed
  (inconsistent: some names capitalized, some not).
- `num_fmt`: how long numbers, phones above all, are written. plain (0387204619), dotted
  (0387.204.619), spaced (0387 204 619), dashed (038-720-4619), intl (+84 387 204 619, 84387204619,
  (+84) 387204619), mixed (different styles in one text). The numeric PII values in the record follow it; when the
  record has none, it governs nothing, and no value is added for its sake. It does not govern
  amounts, dates or reference numbers.
- `ctx_kw`: the words that introduce identifiers. formal ("số điện thoại", "số căn cước công dân",
  "số tài khoản"); abbrev (SĐT, ĐT, CCCD, CMND, STK, MST, BKS, Đ/c, in any casing); teencode (informal
  paraphrase: "số e nè", "zalo mk", "cc e đuôi", "alo số này"); english ("phone", "ID no.", "DOB", or
  English field names); none (the value appears with no introducing word, or under an uninformative key
  such as "f3" or "value"; no word that names the identifier's type, such as SĐT, CCCD, STK, MST,
  hộ chiếu, bằng lái, biển số or ngày sinh, stands within a few words of it).
- `code_switch`: none; light (a few English nouns inside Vietnamese: order, ship, check, deadline);
  heavy (clauses or sentences alternate between Vietnamese and English); english_carrier (the text is
  English, only names, addresses and identifiers are Vietnamese; attributes such as religion,
  marital status or job may be written in English, as the writer would).
- `density`: counts distinct pieces of PII; the variants and repeats of one person's name are one
  piece. zero (no PII at all, look-alikes required; `num_fmt`, `ctx_kw` and name casing then have
  nothing to govern); single (one piece, mentioned once); medium (2 to 5 pieces); dense (6 or more, as
  in forms and records); overlapping (medium, plus at
  least one of: a dual-role value; two identifiers written back to back with only a slash, dash or
  nothing between them; a name that also appears inside an e-mail or username; PII right next to a
  look-alike of the same shape).
- `length` in whitespace-separated words, tags not counted: short (under 60), medium (60 to 200), long
  (200 to 600), xlong (600 to 1500). JSON, tables, logs and code count the same way.
- `address_era`: pre_2025 (address has a district level), post_2025 (no district level), both (the old
  and the new form of the same address both appear), na (no address needed).
- `form_targets`: every listed form must appear at least once.
- `labels_required`: every listed label must appear at least once. You may add other free-text PII
  where it is natural.
- `negatives_required`: every listed look-alike kind must appear and be tagged at least once. On cards
  written before secrets had their own tag, `otp` may be listed here, with its value in the look-alike
  pack: write it and tag it `⟦SECRET:otp|…⟧`.
- `secrets_required`: every listed secret kind must appear, tagged `SECRET:`, with the pack's value.
- `confusables_required`: the record must contain look-alikes with the shape of these labels. The
  pack's `CONFUSABLES` gives one value for each, with its `NEG:` kind and how to use it; write it bare,
  as given, and tag it.
- `scenario`: the situation to write. Follow it.

If two card fields seem to pull against each other, satisfy both as far as the format allows and
prefer the more specific field (`labels_required`, `form_targets`) over the general one. Where the
scenario line disagrees with the card or persona, the card and persona win.

## Output

One JSON object:

{"records": [
  {
    "axis_card_id": "ac-000017",
    "persona_id": "p-00912",
    "tagged_text": "a ơi cho e hỏi, e là ⟦PERSON|Trần Minh Khoa⟧, sdt ⟦PHONE|0387 204 619⟧, hôm qua nạp ⟦NEG:amount|100k⟧ mà chưa thấy cộng tiền. e dùng gói ⟦NEG:product_code|ST120K⟧ ạ",
    "attrs": [],
    "persona": null
  },
  {
    "axis_card_id": "ac-000018",
    "persona_id": null,
    "tagged_text": "ib mk nha, cccd duoi 4 so la ⟦NATIONAL_ID#a|7731⟧, sn ⟦DATE_OF_BIRTH|15/8/02⟧, ten ⟦PERSON|le hoang phuc⟧",
    "attrs": [{"ref": "a", "form": "partial", "disclosed": true, "owner": "person", "normalized": "079202617731"}],
    "persona": {"name": "Lê Hoàng Phúc", "gender": "male", "birth_year": 2002, "birth_province_code": "079", "carrier": "viettel", "bank": "MB"}
  }
]}

- `records` has exactly one object per item, in item order, each echoing its `axis_card_id`.
- `persona_id`: the id given with the item, or null when none was given.
- `persona`: null when a persona was given; otherwise the person most of the PII is about, who is not
  always the writer (name with diacritics, gender male or female, birth_year, birth_province_code,
  carrier, bank). Use null for a record with no person in it.
- `attrs`: one entry per ref used in `tagged_text`, and no others.

## Before you answer, check each record

- With the tags removed, the text reads naturally and matches the card (diacritics, casing, number
  format, register, format structure, length).
- Every mention of every PII value is tagged; surfaces contain the value only.
- Every `#ref` has an `attrs` entry with `form`, `disclosed`, and `normalized` where required.
- Every label, form, look-alike kind, secret kind and confusable the card requires is present.
- Every secret is tagged `SECRET:`, every mention, and no secret is tagged as PII or `NEG:`.
- No sample-looking values, no real people.

## File I/O for this run

- The message gives two absolute paths: a batch file and an output file. Read ONLY that batch file with the Read tool. Its contents are the request; the line numbers Read shows are not part of it. Do not read any other file (no other batches, examples, outputs or scripts).
- Write the pure UTF-8 JSON object {"records": [...]} (no markdown fences, no surrounding prose; inner quotes and newlines properly escaped) to the output file with the Write tool.
- Then write a notes file with the Write tool, at the output file's path with .notes.md in place of .json. It holds one line per record a reviewer should look at, as "<axis_card_id>: <what you did and why>": a scenario detail you left out or changed, a person or value you invented, a pack value you restyled, a tagging decision that could have gone the other way, a length within a few words of its limit. Write the single word none when no record needs a line. The notes are for the reviewer and stay out of the JSON.
- Reply with a single confirmation line and nothing else: DONE: <output_path> (<N> records)
- On a later message with validator errors for specific axis_card_ids, rewrite ONLY those records in full and write {"records": [...]} containing just the rewritten records to the retry path given in that message, and their notes to that path with .notes.md in place of .json.
