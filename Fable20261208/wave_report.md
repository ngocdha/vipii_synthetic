# Fable wave report — Fable20261208 (top-up waves)

## Wave T1 — `fable_topup_001`–`fable_topup_011` (2026-12-08)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 11 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261208 1 11 --plan=dataset/topup`.

**Result: 80 / 80 records pass** (78 on the first attempt, 2 after retry round 1). No record is `NEEDS_RERUN`.
`001`–`008` are dev (56 cards, 12 of them technical PII-free cards in `006`–`008`) and `009`–`011` are test (24 cards, all
rare-label cards). This is the first top-up wave: 80 / 205. Human review is pending.

| Batch | Split | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---:|---:|---:|---:|---|
| [fable_topup_001](fable_topup_001.json) · [JSONL](fable_topup_001.jsonl) · [Notes](fable_topup_001.notes.md) | dev | 8 | 7 | 8 | 1 | 1 × C05, 1 × PACK, 1 × V10 |
| [fable_topup_002](fable_topup_002.json) · [JSONL](fable_topup_002.jsonl) · [Notes](fable_topup_002.notes.md) | dev | 8 | 8 | 8 | 0 | 1 × PACK, 1 × V10, 1 × V16 |
| [fable_topup_003](fable_topup_003.json) · [JSONL](fable_topup_003.jsonl) · [Notes](fable_topup_003.notes.md) | dev | 8 | 8 | 8 | 0 | 2 × PACK |
| [fable_topup_004](fable_topup_004.json) · [JSONL](fable_topup_004.jsonl) · [Notes](fable_topup_004.notes.md) | dev | 8 | 8 | 8 | 0 | 1 × C05, 1 × PACK |
| [fable_topup_005](fable_topup_005.json) · [JSONL](fable_topup_005.jsonl) · [Notes](fable_topup_005.notes.md) | dev | 8 | 8 | 8 | 0 | — |
| [fable_topup_006](fable_topup_006.json) · [JSONL](fable_topup_006.jsonl) · [Notes](fable_topup_006.notes.md) | dev | 8 | 8 | 8 | 0 | — |
| [fable_topup_007](fable_topup_007.json) · [JSONL](fable_topup_007.jsonl) · [Notes](fable_topup_007.notes.md) | dev | 7 | 6 | 7 | 1 | — |
| [fable_topup_008](fable_topup_008.json) · [JSONL](fable_topup_008.jsonl) · [Notes](fable_topup_008.notes.md) | dev | 1 | 1 | 1 | 0 | — |
| [fable_topup_009](fable_topup_009.json) · [JSONL](fable_topup_009.jsonl) · [Notes](fable_topup_009.notes.md) | test | 8 | 8 | 8 | 0 | 2 × C05, 1 × PACK, 1 × V10 |
| [fable_topup_010](fable_topup_010.json) · [JSONL](fable_topup_010.jsonl) · [Notes](fable_topup_010.notes.md) | test | 8 | 8 | 8 | 0 | — |
| [fable_topup_011](fable_topup_011.json) · [JSONL](fable_topup_011.jsonl) · [Notes](fable_topup_011.notes.md) | test | 8 | 8 | 8 | 0 | 1 × PACK, 1 × V10 |
| **Total** | | **80** | **78** | **80** | **2** | **4 × C05, 7 × PACK, 4 × V10, 1 × V16** |

By length: 41 short, 39 medium. By density: 33 medium, 13 dense, 12 single, 12 zero, 10 overlapping.
The 80 records hold 395 PII spans, 339 look-alikes and 13 secret spans. 68 records have at least one span and all 68 have
`has_pii`; the other 12 are the technical zero-density cards and have no span at all. Span forms: 372 complete, 9 partial,
8 split, 6 masked.

**Combined pass over `fable_topup_001`–`fable_topup_011`: 80 / 80**, no repeated id, and **1 cross-batch `V15`**, by
plan: the date of birth 17/07/1989 belongs to Callum Mitchell, who is in the pack of two cards, `ac-topup-dev-000044`
(`fable_topup_006`, dev, the persona's fiancé) and `ac-topup-test-000020` (`fable_topup_011`, test, a hotel guest). Both
records also write his passport `PA2452946`. One person in two cards, not an invented value, but **one card is dev and
the other test**; see "Values shared with other cards" below. The combined pass prints 4 V10, 1 V15 and 1 V16. The
combined file was built in a scratch folder and is not kept.

### Retry log

One round, two records, both passed.

| Batch | Round | Card | Lines sent | Result |
|---|---|---|---|---|
| `fable_topup_001` | r1 | `ac-topup-dev-000007` | `F V18 ac-topup-dev-000007: split group #a: fragments ['163', '52818', '163', '52818'] do not rebuild 16-E3 528.18` and `F V18 ac-topup-dev-000007: split group #b: fragments ['648', '61521', '648', '61521'] do not rebuild 64-Z8 615.21` (both full lines), plus one sentence saying the check joins the digits of every piece under one ref, so one ref holds the pieces of one split occurrence only | Rewritten by the same subagent into `retries/fable_topup_001_r1.json`; merged with `wave_check.py merge Fable20261208 1 1 --plan=dataset/topup`. The text is unchanged; only the refs changed (rows 3 and 4 of the visitor table now use `#c` and `#d`). The other 7 records compared equal before and after the merge. The same cause as `fable_052` r1 in Seed A Wave 5 (a split value under one ref on every row). |
| `fable_topup_007` | r1 | `ac-topup-dev-000050` | `F V12 ac-topup-dev-000050: fmt=table_csv has inconsistent or too few rows: widths=[1, 2, 5]` (the full line), plus one sentence saying the check reads the whole text as comma-delimited CSV and needs at least two rows of equal width | Rewritten by the same subagent into `retries/fable_topup_007_r1.json`; merged with `wave_check.py merge Fable20261208 7 1 --plan=dataset/topup`. The first text was a paragraph to the assistant followed by a semicolon-delimited table; the rewrite is a comma-delimited table of 11 columns and 4 rows, with the user's request moved into a `ghi_chu` column. The other 6 records compared equal before and after the merge. |

`merge` re-serializes the batch file, so the pre-retry text of the two records is not kept in it.

### The §10.3 checks, repeated for this wave

| Check | Result |
|---|---|
| Secrets | 11 cards require 13 secret values (`otp` × 5, `cvv` × 3, `api_key` × 3, `card_expiry` × 2). Every one is in the text with the pack's value and its kind; the OTP of `ac-topup-dev-000023` is grouped with a space ("307 521"), as the prompt allows. No `C06`, no `V22`. No record has a secret of a kind its card does not ask for, and no pack secret stands untagged. Two are test OTPs in technical JSON cards (`ac-topup-dev-000046`, `000052`). |
| Identifier-shaped look-alikes | 42 cards ask for 66 look-alikes (17 shaped like CARD_NUMBER, 12 NATIONAL_ID, 11 PHONE, 11 SOCIAL_INSURANCE, 7 DATE_OF_BIRTH, 5 IP_ADDRESS, 1 each PASSPORT, LICENSE_PLATE and OLD_NATIONAL_ID; the 12 technical cards ask for three each). All 66 pack values are in the text verbatim, with the pack's `NEG:` kind and the asked shape in `confusable_with`; none is inside a PII span. `C07` on 0 of 42 cards, so nothing was sent back. |
| `ctx_kw: none` | **`V23` on 0 of 19 cards.** On the 19 cards, 49 of 61 spans that carry a context level have `ctx: none` and 12 are `weak` (soft introducers such as "xe của anh:", "có j a cứ alo e", "Liên hệ:", "Tru coc vao cai duoi"); none is `strong`. Across the wave, 77 of 208 disclosed person-owned spans with a context level (37%) have `ctx: none`; 107 are `strong`, 24 `weak`. 19 of the 68 PII cards have `ctx_kw: none` (28%). |
| Dual roles | 8 of 8 tagged. Five packs say the personal tax code is the citizen ID number (`ac-topup-dev-000016`, `000023`, `000034`, `ac-topup-test-000010`, `000012`) and three say the social insurance number is (`ac-topup-dev-000001`, `ac-topup-test-000003`, `000013`); each record tags the number `NATIONAL_ID+TAX_CODE` or `NATIONAL_ID+SOCIAL_INSURANCE`. The two partial mentions (last four digits, `ac-topup-dev-000034` and `ac-topup-test-000013`) carry the dual label too. No other span carries a `+` label. |
| `disclosed: false` | 4 cards ask for a format example (`disclosed_example`). All 4 records have one: 7 spans (NATIONAL_ID `001185004321`; PHONE `0901234567`; PASSPORT `B1234567`; PHONE `+84 900 000 001` and IP_ADDRESS `10.0.0.15`, each twice, in `ac-topup-test-000019`). No record has one without its card asking. |

### Technical PII-free cards (WAVE_PLAN §10.6)

The first 12 technical cards: `ac-topup-dev-000045`–`000056` (4 log, 4 JSON, 4 CSV; `fable_topup_006`–`008`). All 12 were
read.

- **None is tagged as PII.** The 12 records have no PII span. All 36 look-alikes and all 12 `ref_id` values (UUIDs, a
  40-hex commit hash, 32-hex IDs, `req_…` IDs) are `NEG:` spans, and none stands untagged at any mention. The repeated
  ones are tagged every time (four rows in `000050`, six in `000056`).
- **Shapes.** The converter gives every look-alike its asked shape: Unix seconds SOCIAL_INSURANCE (three also
  TAX_CODE), Unix milliseconds CARD_NUMBER (one also TAX_CODE), four-part versions IP_ADDRESS (four of five also
  DATE_OF_BIRTH), 12-digit job IDs NATIONAL_ID (all also DRIVER_LICENSE).
- **They read as machine output.** The values sit in machine fields: `ts=`, `created_at=`, `ts_ms=`, `last_sync_ms=`,
  `exp=`, `"created_at":`, `"ts_ms":`, `"tao_luc":`, `"cap_nhat_ms":` for the Unix times; `version=`, `"app_version":`,
  `"phien_ban":` and a `PHIÊN BẢN APP` column for the versions; `batch_id=`, `job_id=`, `"job_id":`, `"ma_tac_vu":`,
  `MÃ LÔ` for the job IDs. In JSON the Unix times are bare numbers and the job IDs are strings (a leading zero is not a
  valid JSON number).
- For the reviewer:
  - `ac-topup-dev-000047` is a field/value table of a return form whose rows are labelled in prose ("Thời điểm tạo
    (Unix giây)", "Số yêu cầu"), not a machine export; `000053` is the same layout with machine field names.
  - `ac-topup-dev-000051` writes the 12-digit ID as "mã lô" inside a Vietnamese log sentence.
  - `ac-topup-dev-000050`, after its retry, carries the user's request to the assistant in a `ghi_chu` column.
  - Log-line timestamps are tagged `NEG:non_dob_date` in `000045` and left untagged in `000051` and `000054`.
  - The Unix times do not always agree with the wall-clock dates beside them; the subagents gave them other roles
    (previous sync, config update, template creation) in `000048`, `000054` and `000055`. `000045` derives its log
    time from the Unix seconds value.
  - Pack look-alikes restyled: "320k" as "320.000 VND" (`000056`), `GOI476N` and "8.700.000 VND" lowercased on a
    `casing: lower` card (`000049`).

### C05 audit

Four lines, four values, three records. All are invented values of other people, none the persona's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_topup_001` | `ac-topup-dev-000003` | EMAIL `vinh.pq@hungthinhphu.com.vn` | the invented manager Phạm Quốc Vinh, addressee of the maternity-leave e-mail. The domain is formed from the pack's (fictional) employer. The persona, Lê Như Uyên, writes from her pack e-mail |
| `fable_topup_004` | `ac-topup-dev-000028` | NATIONAL_ID `001092418657` | Phạm Đức Khôi, an invented second sample row in the SQL answer ("Dòng còn lại … thuộc đơn khác"). The persona's row has her pack ID |
| `fable_topup_009` | `ac-topup-test-000003` | EMAIL `tuyet.lam@dongaphat.com.vn` | the invented HR officer Lâm Thị Ánh Tuyết, sender of the e-mail; domain formed from the pack's employer |
| `fable_topup_009` | `ac-topup-test-000003` | EMAIL `thoa.dinh@dongaphat.com.vn` | the invented recipient "chị Thoa". The persona and the other worker are in Cc with their pack e-mails |

### PACK, V10, V16

| Batch | Card | Line | Audit |
|---|---|---|---|
| `fable_topup_001` | `ac-topup-dev-000002` | PACK: DATE_OF_BIRTH `2019-06-23` not in pack (`1986-04-17`) | An invented date of birth of the persona, a pupil; the pack's date is the parent's and is not used. For the reviewer, as in the fill. |
| `fable_topup_002` | `ac-topup-dev-000006` | PACK: DATE_OF_BIRTH `2015-04-09` not in pack (`1981-08-21`) | The same: an invented date of birth of the pupil; the pack's date is the father's. For the reviewer. |
| `fable_topup_003` | `ac-topup-dev-000013` | PACK: DATE_OF_BIRTH `2018-09-14` not in pack (`1982-05-27`) | The same: an invented date of birth of the pupil. For the reviewer. |
| `fable_topup_003` | `ac-topup-dev-000020` | PACK: DATE_OF_BIRTH `1971` not in pack (`1978-04-27`) | The persona's birth year alone ("sinh nam 1971"). The pack's date is the buyer's and is not used. |
| `fable_topup_004` | `ac-topup-dev-000028` | PACK: IP_ADDRESS `14.241.87.203` not in pack | The invented IP of Phạm Đức Khôi, the second row of the C05 line above. Not the persona's. |
| `fable_topup_009` | `ac-topup-test-000007` | PACK: DATE_OF_BIRTH `1964` not in pack (`1967-10-09`) | The persona's birth year alone ("sinh năm 1964"). The pack's date is the scammer's and is not used. |
| `fable_topup_011` | `ac-topup-test-000025` | PACK: DATE_OF_BIRTH `2016-03-17` not in pack | An invented date of birth of the persona, a pupil in a health-record row. For the reviewer. |
| `fable_topup_001` | `ac-topup-dev-000007` | V10: `density=medium` expects 2–5 pieces, found 7 | Benign, and a result of the retry. Five pieces (two visitors, one phone, two plates); each plate is split over two columns on two rows, now under one ref per row, so it is counted twice. |
| `fable_topup_002` | `ac-topup-dev-000016` | V10: found 6 | Benign. Five pieces (name, job title, salary, tax code, social insurance number), with the insurance number counted in two forms (complete, last four digits). |
| `fable_topup_009` | `ac-topup-test-000005` | V10: found 6 | Benign. Five pieces (the invented engineer, the username, the IP, the persona, her citizen ID), with the ID counted in two forms (complete, last four digits). |
| `fable_topup_011` | `ac-topup-test-000025` | V10: found 6 | Benign. Five pieces (name, date of birth, gender, chronic illness, health insurance card), with the card counted in two forms (complete, last five digits). |
| `fable_topup_002` | `ac-topup-dev-000012` | V16: `code_switch=heavy` but few English carrier words (en=2, vi=17) | For the reviewer. A two-line audit log; the English is in phrases ("opened case file", "access flagged as sensitive", "device model") between Vietnamese field words. |

No `V13`, `V20` or `V23` line in this wave.

Invented values of the persona that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as in the fill.

| Card | Value | Note |
|---|---|---|
| `ac-topup-dev-000010` | DEVICE_ID `4c9e17a2b85f30d6` | a device code the scenario asks for |
| `ac-topup-dev-000026` | DEVICE_ID `7C:D3:0A:5E:91:B4` | a MAC address, for the scenario's "mã thiết bị" |
| `ac-topup-dev-000023` | DATE_OF_BIRTH `19/03/1968` | added to reach `dense` |
| `ac-topup-test-000013` | DATE_OF_BIRTH `14/09/2002` | agrees with the citizen ID (female, 2002) |
| `ac-topup-dev-000004`, `000016`, `000029`, `000034`, `000035`, `ac-topup-test-000007` | FINANCIAL_INFO | an overdue balance, salaries, income and tax withheld, a pension, savings and a debt |

Six personas of this wave have an invented full date of birth (the four PACK lines and the two in this table); two more
records write the persona's birth year alone. **Two of the six full dates are 14/09** (14/09/2018, 14/09/2002), the day and month of 14/09/2007 in Seed A Wave 10 and 14/09/1990 in F4. The
years differ, so `V15` does not see them.

### Values shared with other cards

Beyond the validator's one `V15`, the structured values of the 80 records were compared with every converted record of
the other tracks on disk (1,678 records in the Fable, Neon and Astra folders). 14 values of 10 records are also in
another track. **None is invented**: each is a pack value of the same planned person, who is in two plans.

| T1 card | Split | Person | Other record | Split |
|---|---|---|---|---|
| `ac-topup-dev-000016` | dev | Trần Thị Yên, persona (citizen ID / tax code) | `ac-fill-testood-000146` (`fable_fill_050`), a pack row | **test_ood** |
| `ac-topup-dev-000033` | dev | Trần Văn Công, persona (phone) | `ac-seed-000040` (`fable_002`), a relative in the pack | **test** |
| `ac-topup-dev-000044` | dev | Callum Mitchell, pack (date of birth, passport) | `ac-topup-test-000020` (`fable_topup_011`), pack | **test** |
| `ac-topup-dev-000023` | dev | Nguyễn Xuân Trang, persona (username, e-mail, phone) | `ac-seed-000104` (`fable_005`), persona | dev |
| `ac-topup-dev-000028` | dev | Nguyễn Thị Minh, persona (e-mail) | `ac-seed-000010` (`fable_001`), a pack row | dev |
| `ac-topup-dev-000030` | dev | Vũ Ánh Hà, persona (passport) | `ac-seed-000217` (`gemini_100`), persona | dev |
| `ac-topup-dev-000031` | dev | Đặng Minh Hà, persona (passport) | `ac-fill-dev-000233` (`fable_fill_009`), persona | dev |
| `ac-topup-dev-000033` | dev | Lê Mạnh Hiển, pack (citizen ID) | `ac-seed-000789` (`gemini_038`), persona | dev |
| `ac-topup-dev-000043` | dev | Phạm Bảo Huyền, persona (old ID) | `ac-fill-dev-000028` (`astra_fill_007`), persona | dev |
| `ac-topup-test-000002` | test | Trương Chí Hoàn, persona (driver's licence) | `ac-fill-test-000053` (`gemini_fill_018`), a pack row | test |
| `ac-topup-test-000007` | test | Thái Thị Lài, pack (username, IP) | `ac-seed-000256` (`fable_060`), a pack row | test |
| `ac-topup-test-000018` | test | Nguyễn Gia Mai Hân, persona (health insurance card) | `ac-fill-test-000438` (`fable_fill_032`), persona | test |

The first three pairs put one person's identifiers on both sides of the dev / held line. The release is isolated by
scenario only (guideline §9), so this is the plan's doing and not a defect of the records; it is listed for whoever
decides whether an identifier may repeat across splits. The comparison covers complete structured values in records
converted so far, not the cards still to be generated.

### Planted name collisions

**2 of 3 kept**, none lost its word:

- `ac-topup-dev-000023` (Trang / "trang web": "khai thuế trên trang web thuế điện tử", tagged `NEG:name_as_word`)
- `ac-topup-dev-000030` (Hà / Hà Nội: "a ơi e hà nè, e ở hà nội", "hà nội" tagged `NEG:place_name`)
- Not kept: `ac-topup-dev-000031` (Hà / Hà Nội) is a `single` card whose one label is PASSPORT, so the name is not in
  the text; "Hà Nội" is. The card's doing, not a defect of the record.

Three records add a collision their card did not plant: "công an" beside the given name Công (`ac-topup-dev-000033`),
"to tung" beside Tung (`000032`) and "mai" (tomorrow) beside Mai (`ac-topup-test-000001`), each tagged
`NEG:name_as_word`.

### Items for human review (not validator findings)

From the subagents' notes files. All 11 wrote one, with a line for each of the 80 records; none is `none`. The two
retries wrote `retries/fable_topup_001_r1.notes.md` and `retries/fable_topup_007_r1.notes.md`. The full text is in
`fable_topup_NNN.notes.md`.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-topup-dev-000036`: "face match 0.93" tagged BIOMETRIC.
  - `ac-topup-dev-000032`: the pack's customer code used as a case-file code and tagged OTHER_ID, not `ref_id`.
  - `ac-topup-test-000012`: the child's number tagged NATIONAL_ID only, though a dependant's tax code is the ID.
  - Amounts as `NEG:amount`, not FINANCIAL_INFO: the insurance payout of `ac-topup-test-000011`, the company-wide
    limit of `000010`, the health-check fee of `ac-topup-dev-000016`. `ac-topup-dev-000034` tags the tax already
    withheld as FINANCIAL_INFO.
  - The job applied for ("lái xe tải", "LÁI XE TẢI") left untagged: `ac-topup-test-000013`, `000016`,
    `ac-topup-dev-000039`.
  - Seed or sample data tagged `disclosed: true` because the values are the pack's: `ac-topup-test-000008`, `000015`.
  - Organizations: the issuing authority as `NEG:provider_org` (`ac-topup-dev-000044`, `000014`); bank names left
    untagged in `ac-topup-test-000007` and tagged `NEG:provider_org` in `000024`; the employer as ORGANIZATION without
    a ref (`ac-topup-dev-000015`, `ac-topup-test-000003`).
  - `ac-topup-test-000019`: "47000" in an assert left untagged beside the look-alike "47k". `ac-topup-test-000006`:
    the same amount tagged in code and in prose.
  - `ac-topup-dev-000044`: MARITAL_STATUS written "chua dang ky ket hon voi ai" where the pack says "Đã kết hôn",
    because the scenario is a certificate for someone about to marry (prompt rule 5; no validator line).
- **Scenario bent to the card:** the card's format wins over the scenario's in `ac-topup-dev-000008` (a chat message
  became a form sheet), `000042` (a pasted contract became a short e-mail), `ac-topup-test-000008` (a SQL script
  became its run log), `000015` (SQL became JSON seed data), `ac-topup-dev-000026` (the e-mail itself, with no line
  to the assistant). `ac-topup-dev-000014` has the persona quote her own passport, not the fiancé's.
  `ac-topup-test-000005` shows the citizen's own account making the lookup, not an officer's. `ac-topup-test-000014`
  labels the pack's IMEI-shaped device ID a modem ID, not a MAC. `ac-topup-dev-000012` and `000032` write a device
  model in place of a device ID.
- **Scenario details dropped** because the pack has no value, or to respect the density: e-mail (`ac-topup-dev-000010`,
  `000026`, `000041`, `ac-topup-test-000004`); phone (`ac-topup-dev-000011`, `000040`, `ac-topup-test-000001`,
  `000013`, `000016`); citizen ID or account (`ac-topup-dev-000021`, `000027`, `000040`, `ac-topup-test-000008`,
  `000011`, `000015`, `000021`); address (`ac-topup-dev-000017`, `000022`, `000030`); the Party date
  (`ac-topup-dev-000001`); the child's date of birth (`ac-topup-test-000012`); names and other details on
  `density: single` cards (`ac-topup-dev-000005`, `000009`, `000014`, `000024`, `000031`, `000037`, `000038`,
  `000042`, `ac-topup-test-000004`, `000010`, `000018`); pack people or values left out to stay within the density
  (`ac-topup-dev-000007`, `000025`, `000027`, `ac-topup-test-000008`, `000022`, `000024`).
- **Pack values restyled to follow `num_fmt` or `casing`:** dotted, dashed or spaced insurance numbers, tax codes,
  IDs, licences and accounts (`ac-topup-dev-000002`, `000003`, `000006`, `000015`, `000016`, `000018`, `000019`,
  `000039`, `000040`, `000043`, `ac-topup-test-000007`, `000008`, `000011`, `000015`, `000016`, `000021`); a 12-digit
  citizen ID or licence dotted, which is unusual (`ac-topup-dev-000019`, `ac-topup-test-000021`); a plate without its
  dot (`ac-topup-test-000001`); lowercased plates, codes and look-alikes on `casing: lower` cards
  (`ac-topup-dev-000002`, `000005`, `000011`, `000018`, `000021`, `000027`, `000042`, `ac-topup-test-000004`, `000015`,
  `000018`, `000022`). "158.000đ" written "158.000d" on a `diacritics: none` card (`ac-topup-dev-000020`).
- **Values in a masked, partial or split form:** masked as an app or a receipt shows them (`ac-topup-dev-000006`
  health insurance code, `000017` tax code, `000022` card, `ac-topup-test-000007` account, `000020` e-mail, `000021`
  citizen ID); partial, the last digits (`ac-topup-dev-000016`, `000034`, `ac-topup-test-000005`, `000009`, `000013`,
  `000021`, `000024`, `000025`); split over two columns (`ac-topup-dev-000007`, where no plate is ever written whole).
- **Invented people:** the manager Phạm Quốc Vinh (`ac-topup-dev-000003`), Phạm Đức Khôi (`000028`), the billing
  officer Dang Thi Ngoc Tram (`000035`), Lâm Thị Ánh Tuyết and Thoa (`ac-topup-test-000003`), the engineer Do Quang
  Vinh (`000005`), the technician Quân (`000014`). The identifiers among them are the four C05 values and one IP.
- **Free-text details written by the model:** HEALTH (`ac-topup-dev-000003` a pregnancy, `000035` COPD,
  `ac-topup-test-000025` asthma); job titles (`ac-topup-dev-000001`, `000029`, `000032`); the FINANCIAL_INFO values
  listed above.
- **Real company names** as `NEG:provider_org` beside a persona or in a technical record: Sacombank
  (`ac-topup-dev-000004`, `000056`), Garena (`000010`, `000041`), Giao Hàng Nhanh and Viettel (`000026`, `000047`,
  `000048`), Viettel Post (`000039`, `000053`, `ac-topup-test-000013`), VNPost (`ac-topup-dev-000044`), Vietcombank
  (`000049`), Napas (`000056`). TPBank and VietinBank stand untagged in `ac-topup-test-000007`.
- **A pack value that looks wrong for its use:** the plate `26F-793.19` on a motorbike sale (`ac-topup-dev-000008`);
  an old-ID issue date before the persona's 14th birthday (`000017`). Both are used as given.
- **Close to a length edge:** none by the validator (no V13), and no record is over its limit. Medium records near
  200: `ac-topup-dev-000001` (181), `ac-topup-test-000007` (178), `ac-topup-dev-000026` (176), `000003` (172). Short
  records near 60: `ac-topup-dev-000034` (57), `ac-topup-test-000010` (55), `ac-topup-dev-000030` and
  `ac-topup-test-000002` (54). Medium records well under 100: `ac-topup-dev-000050` (83), `000054` (87). The shortest
  record is the two-row table of `ac-topup-dev-000025` (12 words by the validator's count).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 1 11 Fable20261208 --plan=dataset/topup` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 11 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 11 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`, the two retry rounds included. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 11 files and both retry patches. |
| Notes files | 11 of 11 written, plus one for each retry. |
| Files touched | Each subagent read its own batch file only and wrote its own `.json` and `.notes.md`; the two retried subagents also wrote their `_r1` patch and notes. |
| Reply | All 11 replied with the confirmation line only, and so did both retries. |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 80 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, their batch and a unique id. `persona` is `null` in all 80 raw records. |
| Off-task content in records | None found by a keyword scan of the 80 record texts for plugin, tool, subagent, connector, session and vendor terms (one hit, a PPPoE "session" in `ac-topup-test-000014`, on topic). The texts were not all read; the 12 technical records were, and the records behind every warning line. |

**MCP connectors were on**, as in every Fable wave since the pilot (WAVE_PLAN §10.1 step 3 not met). The "MCP Server
Instructions" block is in all 11 transcripts. The user `CLAUDE.md` text and the `research-superpowers` SessionStart text
are in none. The subagents used `Read`, `Write` and the hand-back tool only.

**No pilot** was run, as WAVE_PLAN §10.6 allows: the cards are fill cards under prompt v3.

Subagent cost: 26k–56k tokens and 1.1–4.4 minutes per batch; the retries took 14 and 28 seconds.

---

## Wave T2 — `fable_topup_012`–`fable_topup_022` (2026-12-08)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 11 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261208 12 22 --plan=dataset/topup`.

**Result: 88 / 88 records pass, all on the first attempt.** No retry round, no record is `NEEDS_RERUN`.
All 11 batches are test: 63 rare-label cards (`012`–`018`, six in `019`, one in `020`) and 25 technical PII-free cards
(two in `019`, seven in `020`, all of `021` and `022`). This wave completes the top-up's 87 rare-label test cards and
writes 25 of its 36 technical test cards. Top-up so far: 168 / 205. Human review is pending.

| Batch | Split | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---:|---:|---:|---:|---|
| [fable_topup_012](fable_topup_012.json) · [JSONL](fable_topup_012.jsonl) · [Notes](fable_topup_012.notes.md) | test | 8 | 8 | 8 | 0 | 1 × V10 |
| [fable_topup_013](fable_topup_013.json) · [JSONL](fable_topup_013.jsonl) · [Notes](fable_topup_013.notes.md) | test | 8 | 8 | 8 | 0 | 1 × PACK |
| [fable_topup_014](fable_topup_014.json) · [JSONL](fable_topup_014.jsonl) · [Notes](fable_topup_014.notes.md) | test | 8 | 8 | 8 | 0 | — |
| [fable_topup_015](fable_topup_015.json) · [JSONL](fable_topup_015.jsonl) · [Notes](fable_topup_015.notes.md) | test | 8 | 8 | 8 | 0 | 1 × V10 |
| [fable_topup_016](fable_topup_016.json) · [JSONL](fable_topup_016.jsonl) · [Notes](fable_topup_016.notes.md) | test | 8 | 8 | 8 | 0 | 2 × PACK, 1 × V20 |
| [fable_topup_017](fable_topup_017.json) · [JSONL](fable_topup_017.jsonl) · [Notes](fable_topup_017.notes.md) | test | 8 | 8 | 8 | 0 | — |
| [fable_topup_018](fable_topup_018.json) · [JSONL](fable_topup_018.jsonl) · [Notes](fable_topup_018.notes.md) | test | 8 | 8 | 8 | 0 | 1 × V10, 1 × V16 |
| [fable_topup_019](fable_topup_019.json) · [JSONL](fable_topup_019.jsonl) · [Notes](fable_topup_019.notes.md) | test | 8 | 8 | 8 | 0 | 1 × C05, 1 × V10 |
| [fable_topup_020](fable_topup_020.json) · [JSONL](fable_topup_020.jsonl) · [Notes](fable_topup_020.notes.md) | test | 8 | 8 | 8 | 0 | — |
| [fable_topup_021](fable_topup_021.json) · [JSONL](fable_topup_021.jsonl) · [Notes](fable_topup_021.notes.md) | test | 8 | 8 | 8 | 0 | — |
| [fable_topup_022](fable_topup_022.json) · [JSONL](fable_topup_022.jsonl) · [Notes](fable_topup_022.notes.md) | test | 8 | 8 | 8 | 0 | — |
| **Total** | | **88** | **88** | **88** | **0** | **1 × C05, 3 × PACK, 4 × V10, 1 × V16, 1 × V20** |

By length: 44 short, 44 medium. By density: 30 medium, 25 zero, 15 dense, 10 single, 8 overlapping.
The 88 records hold 359 PII spans, 569 look-alikes and 21 secret spans. 63 records have at least one span and all 63 have
`has_pii`; the other 25 are the technical zero-density cards and have no span at all. Span forms: 342 complete, 7 partial,
6 split, 4 masked.

**Combined pass over `fable_topup_001`–`fable_topup_022`: 168 / 168**, no repeated id, and **2 cross-batch `V15`**, both
by plan. One is Wave T1's (Callum Mitchell). The new one is the citizen ID `001188533894` of Châu Lan Huế, who is the
persona of `ac-topup-test-000010` (`fable_topup_010`, Wave T1) and the lessor in the pack of `ac-topup-test-000038`
(`fable_topup_013`). Both cards are test. One person in two cards, not an invented value. For the reviewer: T1 tags the
number `NATIONAL_ID+TAX_CODE` as that pack asks, while the pack of `000038` also gives her a 10-digit tax code
(`8315128801`), which the record uses. The combined pass prints 8 V10, 2 V15, 2 V16 and 1 V20. The combined file was
built in a scratch folder and is not kept.

### Retry log

None. All 88 records converted and validated on the first attempt, and the warning audit below found no defect to send
back.

### The §10.3 checks, repeated for this wave

| Check | Result |
|---|---|
| Secrets | 16 cards require 20 secret values (`card_expiry` × 7, `otp` × 5, `api_key` × 4, `cvv` × 2, `password` × 1, `pin` × 1). Every one is in the text with the pack's value, verbatim, and its kind; no OTP is grouped. 21 secret spans: the OTP of `ac-topup-test-000052` is tagged at both mentions. No `C06`, no `V22`. No record has a secret of a kind its card does not ask for. Three are API keys in technical log cards (`000088`, `000097`, `000100`), kept in their exact casing on `casing: lower` cards. `000098` writes the scenario's leaked key as `"api_key": "***"`, tagged `NEG:placeholder`, because its card asks for no secret. |
| Identifier-shaped look-alikes | 50 cards ask for 100 look-alikes (29 shaped like NATIONAL_ID, 21 IP_ADDRESS, 19 SOCIAL_INSURANCE, 15 CARD_NUMBER, 4 each OLD_NATIONAL_ID, PHONE and LICENSE_PLATE, 3 DATE_OF_BIRTH, 1 PASSPORT; the 25 technical cards ask for three each, the other 25 for one). All 100 pack values are in the text with the pack's `NEG:` kind and the asked shape in `confusable_with`; none is inside a PII span. 97 are verbatim; 3 are lowercased on `casing: lower` cards (`sp08272049` in `000031`, `89n45600` in `000050`, `74b83393` in `000070`). `C07` on 0 of 50 cards, so nothing was sent back. |
| `ctx_kw: none` | **`V23` on 0 of 23 cards.** On the 23 cards, 41 of 49 disclosed person-owned spans that carry a context level have `ctx: none` and 8 are `weak` (soft introducers such as "from my Agribank", "to SHB", "gọi từ máy đuôi", "ba số cuối:", "chi gui luon:", or a phone written after a slash behind another identifier); none is `strong`. Across the wave, 63 of 188 disclosed person-owned spans with a context level (34%) have `ctx: none`; 109 are `strong`, 16 `weak`. 23 of the 63 PII cards have `ctx_kw: none` (37%). |
| Dual roles | 10 of 10 tagged. Four packs say the personal tax code is the citizen ID number (`ac-topup-test-000054`, `000055`, `000061`, `000074`) and six say the social insurance number is (`000030`, `000035`, `000037`, `000068`, `000079`, `000083`); each record tags the number `NATIONAL_ID+TAX_CODE` or `NATIONAL_ID+SOCIAL_INSURANCE`. The partial mention of `000055` (last three digits) and the masked one of `000061` carry the dual label too. `000079` writes the persona's number in two columns and tags the second `NATIONAL_ID` alone, as a cross-check column; for the reviewer. No other span carries a `+` label. |
| `disclosed: false` | 1 card asks for a format example (`disclosed_example`), `ac-topup-test-000071`, and its record has one: NATIONAL_ID `001099012345`. That is the example number printed in the system prompt's own attribute section; for the reviewer. No record has one without its card asking. |

### Technical PII-free cards (WAVE_PLAN §10.6)

25 technical cards, all test: `ac-topup-test-000088`–`000108`, `000110` and `000113`–`000115` (9 JSON, 8 log, 8 CSV;
`fable_topup_019`–`022`). All 25 were read.

- **None is tagged as PII.** The 25 records have no PII span. All 75 look-alikes and the `ref_id` of each card (UUIDs,
  40-hex commit hashes, 32-hex IDs, `req_…` IDs) are `NEG:` spans, and none stands untagged at any mention. The repeated
  ones are tagged every time (two to six rows in the eight CSV records).
- **Shapes.** The converter gives every look-alike its asked shape: 21 twelve-digit job IDs NATIONAL_ID (all also
  DRIVER_LICENSE), 21 four-part versions IP_ADDRESS (ten also DATE_OF_BIRTH, three also OLD_NATIONAL_ID), 19 Unix seconds
  SOCIAL_INSURANCE (three also TAX_CODE), 14 Unix milliseconds CARD_NUMBER (three also TAX_CODE).
- **Most read as machine output.** The values sit in machine fields: `ts=`, `ts_ms=`, `exp=`, `eventTime=`,
  `created_at=`, `"template_created_at":`, `"exported_at":`, `"last_sync_ms":`, `"build_time_ms":`, `"tao_luc":`,
  `"cap_nhat_ms":`, `"catalog_ts":` and columns such as `job_created_at`, `event_time_ms`, `EXPORTED_AT`, `TG XUẤT` for
  the Unix times; `version=`, `ver=`, `"app_version":`, `"phien_ban":` and `build`, `APP_VERSION`, `PHIÊN BẢN` columns
  for the versions; `job_id=`, `job=`, `batch=`, `batch_id=`, `"batch_id":`, `"ma_lo":` and `MÃ LÔ`, `BATCH_ID` columns
  for the job IDs. In JSON the Unix times are bare numbers and the job IDs are strings (a leading zero is not a valid
  JSON number).
- For the reviewer:
  - Two log records write the look-alikes inside Vietnamese sentences, not fields, because their cards have
    `code_switch: none`: `000094` ("ma lo 064305062273", "ban build 15.15.17.160") and `000100` ("dịch vụ tồn kho bản
    7.27.18.208", with the levels as `[lỗi]` and `[gỡ lỗi]`). `000094` keeps `ts_ms=` and `000100` keeps `ts_ms=` and
    `exp=`.
  - Four records carry a person's request to an assistant: a lead-in and a closing question around the log in `000103`
    and `000115`, a `ghi_chu` field in `000095`, a `note` field in `000104`.
  - Every log-line timestamp is tagged `NEG:non_dob_date`, the date alone in `000088` and `000097`, date and time as one
    surface in the other six log records.
  - The Unix times do not agree with the wall-clock dates beside them; the subagents gave them other roles (template
    creation, last sync, key expiry, config update) in `000088`, `000090`, `000091`, `000094`, `000097`, `000103`,
    `000113` and `000115`.
  - Ward and commune names are tagged `NEG:place_name` without their "Phường" / "Xã" prefix in `000089`, `000092` and
    `000107` and with it in `000113`. They are real post-2025 units of Thanh Hóa, Nghệ An, Bắc Ninh and Đắk Lắk.
  - Two 10-digit hotlines of the packs (`1900181834` in `000099`, `1900680866` in `000102`) are `NEG:hotline` and get
    the shape SOCIAL_INSURANCE from the converter. They stand beside real providers (VNPT, FPT Telecom).
  - Invented and untagged or differently tagged versions: `"version": "v5.14.2"` untagged in `000095`; `v4.12.3`
    tagged `NEG:product_code` in `000115`.
  - Pack look-alikes restyled: "đ" as "d" on `diacritics: none` cards or stretches (`000096`, `000101`, `000105`);
    lowercased codes and currency on `casing: lower` cards (`goi008-a` in `000093`, `st111-a` in `000104`, `goi394-a`
    in `000110`, "9.100.000 vnd" in `000114`); a pack date as an ISO log date (`000090`, `000091`, `000097`).
  - A pack amount too large or too small for its natural place was moved: 40.100.000 VND as a promotion budget
    (`000102`), 550k and 54.000đ as meal allowances beside salary bands (`000093`, `000108`).
  - Short by the whitespace count because CSV rows have few spaces: `000105` (15 words), `000090` (19).

### C05 audit

One line. It is an invented value of another person, not the persona's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_topup_019` | `ac-topup-test-000078` | PASSPORT `C7284615` | Trịnh Quốc Vượng, an invented travel companion ("thang ban") on the tour booking. The persona, Phan Công Tiến Nam, gives his pack passport `B5509989` |

### PACK, V10, V16, V20

| Batch | Card | Line | Audit |
|---|---|---|---|
| `fable_topup_013` | `ac-topup-test-000034` | PACK: OTHER_ID `bn94713058` not in pack | An invented patient code of Trần Thị Thu, the second rejected visit in the JSON; the pack gives her none. The persona's row has his pack code. Not the persona's. |
| `fable_topup_016` | `ac-topup-test-000062` | PACK: OTHER_ID `68533907214` not in pack | An invented resident code of Đặng Văn Công, row 2 of the parking table. Not the persona's. |
| `fable_topup_016` | `ac-topup-test-000062` | PACK: OTHER_ID `68534126058` not in pack | The same, for Kiều Thu Hoài, row 3. Row 1 has the persona's pack code. |
| `fable_topup_012` | `ac-topup-test-000026` | V10: `density=overlapping` but no dual-role, adjacent-ID, name-in-handle or PII-next-to-lookalike pattern found | For the reviewer. Five pieces. The subagent's overlap is the date of birth and the form date on one line ("Ngày, tháng, năm sinh: 03/10/2016 - Ngày lập phiếu: 24/06/2026"), which the check does not count as adjacent. The same kind of line as `ac-seed-000212` and `ac-seed-000686` in Seed A. |
| `fable_topup_015` | `ac-topup-test-000055` | V10: `density=medium` expects 2–5 pieces, found 6 | Benign. Five pieces (the persona, his citizen ID / tax code, his e-mail, the child, her citizen ID), with his ID counted in two forms (complete, last three digits). |
| `fable_topup_018` | `ac-topup-test-000081` | V10: found 6 | Benign. Five pieces (two workers, two social insurance numbers, one passport), with the passport counted in two forms (complete, last four characters). |
| `fable_topup_019` | `ac-topup-test-000087` | V10: found 6 | Benign. Five pieces (the citizen, her citizen ID, IP and e-mail, the officer's account), with the ID counted in two forms (complete, last four digits). |
| `fable_topup_018` | `ac-topup-test-000075` | V16: `code_switch=heavy` but few English carrier words (en=2, vi=3) | For the reviewer. A 25-word chat message that alternates clauses ("Book giúp e tour …, passport e nè …, deposit just charge thẻ …, any issue call me …"); the pack asks for 10–25 words. |
| `fable_topup_016` | `ac-topup-test-000061` | V20: no PERSON span is a variant of the persona name 'Nguyễn Phúc Bách' | Benign. The card does not require PERSON. The employee writes without naming himself; the one name is his child, Nguyễn Mai Hạnh, from the pack. |

No `V13` or `V23` line in this wave.

Invented values that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as in the fill.

| Card | Value | Note |
|---|---|---|
| `ac-topup-test-000028` | DATE_OF_BIRTH `14/08/1976` | the persona's, agrees with his birth year |
| `ac-topup-test-000043` | DATE_OF_BIRTH `09/03/2002` | the persona's, agrees with her birth year |
| `ac-topup-test-000078` | DATE_OF_BIRTH `14/3/2004` | the persona's, added to reach `dense` |
| `ac-topup-test-000072` | DATE_OF_BIRTH `1973` | the persona's birth year alone, added to reach `dense` |
| `ac-topup-test-000084` | DEVICE_ID `7C:B5:9B:3E:A4:12` | a modem MAC address the scenario asks for |
| `ac-topup-test-000059` | OTHER_ID `NV-06284` | an employee code of the persona in an attendance log |
| `ac-topup-test-000087` | USERNAME `cb_trungnq` | the account of an invented officer, not the persona's |
| `ac-topup-test-000069` | FINANCIAL_INFO `286.400.000 đồng` | a revenue figure |

Three personas of this wave have an invented full date of birth. None of the three dates is on disk for anyone else.
**Two of the three are on the 14th** (14/08/1976, 14/3/2004), as were 14/09/2018 and 14/09/2002 in Wave T1 and the
14/03 and 14/09 dates of Seed A and the fill; `ac-topup-test-000073` also invents a violation date of 14/11/2026.

### Values shared with other cards

Beyond the validator's `V15`, the structured values of the 88 records were compared with every other converted record
on disk (1,758 records in the Fable, Neon and Astra folders, Wave T1 included). 13 values of 11 records are also in
another card. **None is invented**: each is a pack value of the same planned person, who is in two plans.

| T2 card | Split | Person | Other record | Split |
|---|---|---|---|---|
| `ac-topup-test-000049` | test | Thái Ngọc Thanh Trường, persona (card number) | `ac-seed-000810` (`fable_038`), a pack row | **dev** |
| `ac-topup-test-000043` | test | Nguyễn Hà Diệp, persona (e-mail) | `ac-seed-000070` (`fable_004`), a pack row | test_ood |
| `ac-topup-test-000043` | test | Nguyễn Hà Diệp, persona (e-mail) | `ac-fill-test-000289` (`fable_fill_026`), persona | test |
| `ac-topup-test-000038` | test | Châu Lan Huế, pack (citizen ID) | `ac-topup-test-000010` (`fable_topup_010`), persona | test |
| `ac-topup-test-000052` | test | Huỳnh Văn Duy, pack (username, IMEI, IP) | `ac-seed-000171` (`gemini_009`), persona | test |
| `ac-topup-test-000060` | test | Nguyễn Lan Quỳnh, persona (social insurance number) | `ac-seed-000320` (`fable_064`), persona | test |
| `ac-topup-test-000061` | test | Nguyễn Phúc Bách, persona (citizen ID / tax code) | `ac-seed-000140` (`fable_007`), persona | test |
| `ac-topup-test-000067` | test | Khương Thúy Hải Đan, pack (IP) | `ac-seed-000815` (`gemini_039`), persona | test |
| `ac-topup-test-000069` | test | Nguyễn Thị Trang, persona (tax code) | `ac-fill-test-000113` (`fable_fill_020`), persona | test |
| `ac-topup-test-000075` | test | Nguyễn Hà Lan, persona (phone) | `ac-seed-000485` (`gemini_023`), persona | test |
| `ac-topup-test-000078` | test | Phan Công Tiến Nam, persona (phone) | `ac-seed-000293` (`gemini_014`), persona | test |
| `ac-topup-test-000083` | test | Nguyễn Thanh Hoa, persona (citizen ID / social insurance number) | `ac-fill-test-000128` (`fable_fill_020`), a pack row | test |

The first pair puts one person's card number on both sides of the dev / held line, as three pairs did in Wave T1. The
release is isolated by scenario only (guideline §9), so this is the plan's doing and not a defect of the records; it is
listed for whoever decides whether an identifier may repeat across splits. The comparison covers complete structured
values in records converted so far, not the cards still to be generated.

### Planted name collisions

**1 of 1 kept:**

- `ac-topup-test-000069` (Trang / "trang web"), with "trang web" tagged `NEG:name_as_word`

One record adds a collision its card did not plant: "thang dau" (tháng đầu) beside the given name Thắng, written
"thang" on a `diacritics: none` card (`ac-topup-test-000023`), tagged `NEG:name_as_word`.

### Items for human review (not validator findings)

From the subagents' notes files. All 11 wrote one, with a line for each of the 88 records; none is `none`. The full text
is in `fable_topup_NNN.notes.md`. Ids below are `ac-topup-test-…`.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - BIOMETRIC: two spans in `000059` ("mẫu khuôn mặt FT-8841-QY" and "điểm tương đồng khuôn mặt 0.9731"); "video
    khuôn mặt" in `000071`.
  - HEALTH: height, weight and a normal BMI left untagged beside the diagnosis (`000026`); "thai sản" and "sinh con"
    left untagged as a benefit name and a past event (`000060`).
  - Amounts as `NEG:amount`, not FINANCIAL_INFO: a single transfer of 85 triệu đồng (`000064`), a fridge price in
    place of an insurance payout (`000031`), a general deduction rate (`000055`), salary bands tied to no person
    (`000093`, `000108`).
  - The job applied for left untagged ("tài xế xe tải" in `000028`, "lái xe khách giường nằm" in `000047`) and the
    company applied to tagged `NEG:provider_org`, while a former employer is ORGANIZATION (`000037`, `000047`,
    `000048`, `000058`, `000072`).
  - `000029`: JOB_TITLE "Giám đốc" where the persona's default is a marketing employee, because the scenario makes her
    the legal representative (prompt rule 5; no validator line).
  - `000074`: the 12-digit number under the uninformative key `f3` tagged `NATIONAL_ID+TAX_CODE`, as the pack note asks.
  - Place names: Seoul, Busan, Nami and Myeongdong left untagged in `000032` and `000085` and tagged `NEG:place_name`
    in `000078`; "Hàn" left untagged in `000049`.
  - Timestamps left untagged in `000080`; only the first one tagged in `000059`.
  - Placeholders: the "+84 hoặc 84" prefix mention left untagged in `000041`; template placeholders all
    `NEG:placeholder` in `000041` and `000053`.
- **Scenario bent to the card or the pack:** the son writes to the father, not the reverse (`000039`); the mother
  writes for the 14-year-old persona (`000051`); the invoice is issued in the persona's own name so that her personal
  tax code is the one used (`000054`); the pack's card code is a student's, so "hộ gia đình" is dropped (`000043`); a
  pack person is cast as the scammer (`000064`), the staff member (`000070`) or the outgoing legal representative
  (`000074`); the pack e-mail and IP are the citizen's, not an officer's (`000087`); the password and OTP are temporary
  reset credentials (`000067`). JSON keys are informal Vietnamese for `ctx_kw: teencode` (`000046`) or full Vietnamese
  words with diacritics (`000034`, `000067`). `000053` keeps the phone spaced inside SQL, as its card asks.
- **Scenario details dropped** because the pack has no value, or to respect the density: phone (`000028`, `000065`);
  citizen ID or account (`000029`, `000031`, `000038`, `000039`, `000060`, `000071`); driver's licence (`000035`,
  `000077`, `000082`); passport (`000049`); address (`000038`, `000051`, `000068`, `000086`); chassis, frame or engine
  number (`000045`, `000066`, `000076`, `000086`); a date of birth (`000033`, `000055`, `000061`, `000081`); names and
  other details on `density: single` cards (`000027`, `000030`, `000031`, `000035`, `000036`, `000050`, `000063`,
  `000082`, `000083`); pack people or values left out to stay within the density (`000023`, `000033`, `000038`,
  `000039`, `000045`, `000054`, `000059`, `000060`, `000062`, `000069`, `000070`, `000079`, `000080`, `000081`).
- **Pack values restyled to follow `num_fmt`, `casing` or `diacritics`:** dotted, dashed or spaced insurance numbers,
  tax codes, IDs, licences, cards and accounts (`000027`, `000028`, `000030`, `000032`, `000035`, `000037`, `000040`,
  `000042`, `000047`, `000048`, `000051`, `000054`, `000055`, `000061`, `000069`, `000073`, `000083`); a 12-digit
  citizen ID or licence dotted in threes or fours, which is unusual (`000035`, `000037`, `000055`, `000061`, `000073`,
  `000083`); a plate without its
  separators (`77H179603` in `000036`); lowercased plates, codes and look-alikes on `casing: lower` cards (`000023`,
  `000031`, `000034`, `000042`, `000045`, `000050`, `000054`, `000057`, `000065`, `000070`, `000074`, `000080`);
  "580.000đ" and "898.000đ" written with "d" on `diacritics: none` cards (`000043`, `000073`).
- **Values in a masked, partial or split form:** masked as an app, an SMS or a web page shows them (`000051` phone,
  `000052` phone, `000061` tax code, `000078` card); partial, the last digits (`000037`, `000055`, `000057`, `000066`,
  `000080`, `000081`, `000087`); split over two columns or fields (`000045` and `000086`, where the plate is never
  written whole, and the IMEI of `000052`).
- **Invented people:** HR staff "Ngân" (`000037`) and "Thao" (`000058`), the travel agent "chị Thu" and the companion
  Trịnh Quốc Vượng (`000078`), the officer behind `cb_trungnq` (`000087`). The identifiers among them are the C05
  passport and the username. Invented employers and companies: Công ty TNHH Vận tải Bắc Hưng Thịnh (`000037`), Công ty
  TNHH Vận tải Tân Sơn Phát and Nhà xe Hải Vân Limousine (`000047`), Công ty TNHH Bao bì Tân Vĩnh Lộc (`000048`), Cong
  ty TNHH Van tai Duc Thinh (`000058`), Cong ty TNHH Co khi Thanh Dat (`000072`), Công ty Vận tải Tân Đạt (`000028`).
  "Hải Vân" is close to the name of a real coach operator; for the reviewer.
- **Free-text details written by the model:** HEALTH (`000026` mild asthma, `000033` a fasting glucose result);
  BIOMETRIC (`000059`, `000071`); AGE 35, worked out from the pack's date of birth (`000058`); job titles (`000029`,
  `000037`, `000047`, `000048`, `000072`); a speeding offence and its date (`000073`); the FINANCIAL_INFO value listed
  above.
- **Real company names** as `NEG:provider_org` beside a persona: Viettel Post (`000035`, `000058`), Vietcombank
  (`000081`), ACB (`000069`), MB and Shopee (`000071`), Zalo (`000027`), VssID and BHXH Việt Nam (`000028`, `000037`).
  Agribank and SHB stand untagged in `000064`, Mastercard in `000044`. In technical records: VNPT (`000096`, `000099`),
  FPT Telecom (`000102`), "viettel ai" and "fpt ai" (`000110`).
- **A pack value that looks wrong for its use:** a car-style plate series on a motorbike registration (`000045`); a
  motorbike-style plate for a coach driver's vehicle (`000047`) and for a car, so the text says "xe" (`000076`). All
  are used as given.
- **Close to a length edge:** none by the validator (no V13), and no record is over its limit. Medium records near
  200: `000026` (176), `000023` (175), `000064` (171), `000041` (168). Short records near 60: `000060` (56), `000056`,
  `000063` and `000070` (55), `000031`, `000050`, `000084` and `000086` (54). Medium records well under 100: `000062`
  (76), `000096` (77), `000045` (89), `000095` (92). The shortest records are tables: `000105` (15 words by the
  validator's count), `000079` (18), `000090` (19).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 12 22 Fable20261208 --plan=dataset/topup` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 11 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 11 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 11 files. |
| Notes files | 11 of 11 written. |
| Files touched | Each subagent made one `Read` of its own batch file and two `Write` calls, its own `.json` and `.notes.md`. No tool call failed. |
| Reply | All 11 replied with the confirmation line only. |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 88 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, their batch and a unique id. `persona` is `null` in all 88 raw records. |
| Off-task content in records | None found by a keyword scan of the 88 record texts for plugin, tool, subagent, connector, session, MCP and vendor terms (one hit, a "session started" line of a lab-system log in `ac-topup-test-000033`, on topic). The texts were not all read; the 25 technical records were, and the nine records behind the warning lines. |

**MCP connectors were on**, as in every Fable wave since the pilot (WAVE_PLAN §10.1 step 3 not met). The "MCP Server
Instructions" block is in all 11 transcripts. The user `CLAUDE.md` text and the `research-superpowers` SessionStart text
are in none. The subagents used `Read`, `Write` and the hand-back tool only.

Subagent cost: 45k–60k tokens and 3.1–5.3 minutes per batch.

## Wave T3 — `fable_topup_023`–`fable_topup_030` (2026-12-08)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 8 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261208 23 30 --plan=dataset/topup`.

**Result: 37 / 37 records pass, all on the first attempt.** No retry round, no record is `NEEDS_RERUN`.
`023`–`025` are test and hold the last 11 technical PII-free test cards. `026`–`030` are test_ood: 14 rare-label cards
(all of `026`, four in `027`, one each in `028` and `029`) and 12 technical cards. This wave completes the top-up's 36
technical test cards and its 26 test_ood cards, and with them the top-up: **205 / 205**. Human review is pending.

Ids `000109`–`000123` below are `ac-topup-test-…`; ids `000001`–`000026` are `ac-topup-testood-…`.

| Batch | Split | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---:|---:|---:|---:|---|
| [fable_topup_023](fable_topup_023.json) · [JSONL](fable_topup_023.jsonl) · [Notes](fable_topup_023.notes.md) | test | 6 | 6 | 6 | 0 | — |
| [fable_topup_024](fable_topup_024.json) · [JSONL](fable_topup_024.jsonl) · [Notes](fable_topup_024.notes.md) | test | 3 | 3 | 3 | 0 | — |
| [fable_topup_025](fable_topup_025.json) · [JSONL](fable_topup_025.jsonl) · [Notes](fable_topup_025.notes.md) | test | 2 | 2 | 2 | 0 | — |
| [fable_topup_026](fable_topup_026.json) · [JSONL](fable_topup_026.jsonl) · [Notes](fable_topup_026.notes.md) | test_ood | 8 | 8 | 8 | 0 | 1 × V10 |
| [fable_topup_027](fable_topup_027.json) · [JSONL](fable_topup_027.jsonl) · [Notes](fable_topup_027.notes.md) | test_ood | 8 | 8 | 8 | 0 | — |
| [fable_topup_028](fable_topup_028.json) · [JSONL](fable_topup_028.jsonl) · [Notes](fable_topup_028.notes.md) | test_ood | 6 | 6 | 6 | 0 | — |
| [fable_topup_029](fable_topup_029.json) · [JSONL](fable_topup_029.jsonl) · [Notes](fable_topup_029.notes.md) | test_ood | 3 | 3 | 3 | 0 | — |
| [fable_topup_030](fable_topup_030.json) · [JSONL](fable_topup_030.jsonl) · [Notes](fable_topup_030.notes.md) | test_ood | 1 | 1 | 1 | 0 | — |
| **Total** | | **37** | **37** | **37** | **0** | **1 × V10** |

By length: 21 medium, 16 short. By density: 23 zero, 5 medium, 4 dense, 3 overlapping, 2 single. By format: 9 code, 7
log, 6 CSV, 5 JSON, 4 OCR, 3 chat, 1 each form, e-mail and document.
The 37 records hold 106 PII spans, 391 look-alikes and 5 secret spans. The 14 rare-label records all have `has_pii`. Of
the 23 technical records, 19 have no span at all and 4 have only `disclosed: false` format examples (5 spans), so
`has_pii` is false on all 23. Span forms: 100 complete, 4 obfuscated, 1 masked, 1 partial. 6 spans are
`disclosed: false` and 3 are `owner: org`.

**Combined pass over `fable_topup_001`–`fable_topup_030`: 205 / 205**, no repeated id, and **3 cross-batch `V15`**, all
by plan. Two are Wave T1's and Wave T2's (Callum Mitchell, Châu Lan Huế). The new one is the IP address `116.83.163.48`
of Phạm Minh Vỹ, who is the persona of `ac-topup-test-000052` (`fable_topup_015`, Wave T2) and a table row in the pack
of `ac-topup-testood-000006` (`fable_topup_026`). One card is test and the other test_ood, both held. One person in two
cards, not an invented value. The combined pass prints 9 V10, 3 V15, 2 V16 and 1 V20. The combined file was built in a
scratch folder and is not kept.

### Retry log

None. All 37 records converted and validated on the first attempt, and the warning audit below found no defect to send
back.

### The §10.3 checks, repeated for this wave

| Check | Result |
|---|---|
| Secrets | 4 cards require 4 secret values (`api_key` × 2, `password` × 2): `000002`, `000006`, `000010` and `000017`. Every one is in the text with the pack's value, verbatim, and its kind. No `C06`, no `V22`. **5 secret spans: one record has a secret its card does not ask for.** `000021` (`fable_topup_028`) writes an invented API key, `tkho_test_7fq2mx9bl4vr8ct1zw6y`, tagged `SECRET:api_key`; its card has no `secrets_required` and its pack no `SECRETS`, but its scenario has a test key printed to a log. The subagent flagged it in its notes and its reply. The validator accepts it (invented prefix, 30 characters). `000025`, on the same scenario, masks the key instead (`X-Api-Key=********`, `NEG:placeholder`), as `ac-topup-test-000098` did in Wave T2. For the reviewer: accept, or ask for a rerun with a placeholder. The card forms `000004` and `000014` write no expiry or CVV (`**/**` and `***` as `NEG:placeholder`; a sentence that the code is not recorded). |
| Identifier-shaped look-alikes | 28 cards ask for 74 look-alikes (21 shaped like NATIONAL_ID, 19 SOCIAL_INSURANCE, 16 CARD_NUMBER, 16 IP_ADDRESS, 2 DATE_OF_BIRTH; the 23 technical cards ask for three each, the other 5 for one). All 74 pack values are in the text verbatim, with the pack's `NEG:` kind and the asked shape in `confusable_with`; none is inside a PII span, and every mention is tagged. `C07` on 0 of 28 cards, so nothing was sent back. |
| `ctx_kw: none` | **`V23` on 0 of 4 PII cards** (`000001`, `000005`, `000009`, `000014`). Three technical cards also have `ctx_kw: none`, where it governs nothing (`000122`, `000017`, `000021`). On the 4 cards, 9 of 13 disclosed person-owned spans that carry a context level have `ctx: none` and 4 are `weak`; none is `strong`. The weak ones: the e-mail after "xin gửi về" and the last four digits after "bốn số cuối" in `000005`, and both TAX_CODE spans of `000001`. Those two stand on party lines written without marks ("Ben cho thue (Ben A): …", "Ben thue (Ben B): …"), where "thuê" (to rent) folds to the weak keyword `thue` (thuế); for the reviewer, the keyword list and not the record. Across the wave, 14 of 48 disclosed person-owned spans with a context level (29%) have `ctx: none`; 26 are `strong`, 8 `weak`. 4 of the 14 PII cards have `ctx_kw: none` (29%). |
| Dual roles | 3 of 3 tagged. Two packs say the personal tax code is the citizen ID number (`000005`, `000012`) and one says the social insurance number is (`000013`). `000005` tags the number and its last four digits `NATIONAL_ID+TAX_CODE`. `000012` writes it in two log fields and tags it `NATIONAL_ID` under "so can cuoc cong dan" and `NATIONAL_ID+TAX_CODE` under "ma so thue", as the prompt asks. `000013` tags it `NATIONAL_ID+SOCIAL_INSURANCE` ("mã bh của e"). No other span carries a `+` label. |
| `disclosed: false` | 5 cards ask for a format example (`disclosed_example`): `000002`, `000015`, `000017`, `000023`, `000025`. All 5 have one, 6 spans in all: NATIONAL_ID `001.099.012.345` (`000002`) and `001099012345` (`000015`), PHONE `0901.234.567` (`000015`), `0903 555 012` (`000017`), `0912 345 678` (`000023`) and `090-555-0199` (`000025`). The citizen ID is again the example number printed in the system prompt's own attribute section (also in `ac-topup-test-000071` and `ac-fill-test-000174`); `0901.234.567` and `0912 345 678` are format examples in four and three other records. For the reviewer. No record has one without its card asking. |

### Technical PII-free cards (WAVE_PLAN §10.6)

23 technical cards: 11 test (`000109`, `000111`, `000112`, `000116`–`000123`; `fable_topup_023`–`025`) and 12 test_ood
(`000015`–`000026`; `fable_topup_027`–`030`). 6 log, 6 CSV, 6 code, 5 JSON; the six code records are all test_ood. All
23 were read.

- **No look-alike is tagged as PII.** 19 of the 23 records have no PII span. The other four (`000015`, `000017`,
  `000023`, `000025`, all code) have only the `disclosed: false` format examples their cards ask for, listed above. All
  69 look-alikes and the `ref_id` of each card (UUIDs, 40-hex commit hashes, 32-hex IDs, `req_…` IDs) are `NEG:` spans,
  and none stands untagged at any mention. The repeated ones are tagged every time (three to five rows in the six CSV
  records).
- **Shapes.** The converter gives every look-alike its asked shape: 18 twelve-digit job IDs NATIONAL_ID (all also
  DRIVER_LICENSE), 16 four-part versions IP_ADDRESS (seven also DATE_OF_BIRTH), 19 Unix seconds SOCIAL_INSURANCE (two
  also TAX_CODE), 16 Unix milliseconds CARD_NUMBER (one also TAX_CODE).
- **Most read as machine output.** The values sit in machine fields: `ts=`, `ts_ms=`, `exp=`, `eventTime=`,
  `deployed_at=`, `next_run_ts_ms=`, `thoi_diem_ms=`, `het_han=`, `"ts":`, `"ts_ms":`, `"created_at":`, `"deploy_ts":`,
  `"tao_luc":`, `"bat_dau_ms":`, `updated_ts_ms:`, `created_ts_ms:`, `updated_at:` and columns such as `build_ts`,
  `ts_dm`, `UPDATE_TS`, `published_ts_ms`, `thời điểm xuất` for the Unix times; `version=`, `build=`, `"version":`,
  `"build":`, `"phiên_bản":`, `app_version:`, `phien_ban =`, `phiên bản ứng dụng=` and `build`, `version`,
  `APP_VERSION`, `Version HIS`, `phiên bản` columns for the versions; `batch_id=`, `job_id=`, `"job_id":`,
  `"batch_id":`, `"ma_lo":`, `"mã_lô_xuất":`, `"ma_tac_vu":`, `last_sync_batch_id:`, `sync_batch_id:` and `job_id`,
  `BATCH_ID`, `Mã lô sync`, `mã lô xuất` columns for the job IDs. In JSON, YAML and Python the Unix times are bare
  numbers and the job IDs are strings (a leading zero is not a valid number).
- For the reviewer:
  - Look-alikes in a phrase, not a field. `000111`, a CSV of log rows with `code_switch: heavy`, writes both Unix times
    inside the message column ("có eventTime 1724325738452 nằm ngoài cửa sổ tính cước", "với exp 1748382840"): after
    the field's name, but in a sentence. `000016` ("ma yeu cau 092136748545") and `000022` ("phiếu nội bộ số
    072314714294") give the job ID in Vietnamese words on `code_switch: none` cards; `000022` also writes its log levels
    as `[THÔNG TIN]` and `[CẢNH BÁO]`. `000023` and `000025` put the version in a code comment ("service ver
    4.39.15.168", "inventory-service build 15.17.5.132"), and `000121` repeats its version in a closing comment.
  - The card's format won over the scenario's: log rows as a CSV (`000111`) or as one JSON entry (`000116`), a CSV as a
    JSON object (`000119`), a pasted log as a short script with the error in comments (`000017`, `000021`, `000023`,
    `000025`), a ticket as log lines (`000022`).
  - Seven records carry a person's words around the machine text: a three-sentence request to an assistant before the
    log in `000118`, a `"question"` field in `000122`, `#` comment lines from the hospital IT team in `000109` and
    `000121`, a `"ghi_chu"` field in `000116` and `000024`, a `"Mô tả"` field in `000018`.
  - Log-line timestamps are tagged `NEG:non_dob_date` as one surface, date and time, on every line of `000109`,
    `000111`, `000112`, `000118`, `000120` and `000121`; the date alone on every line of `000022`; the first line only
    in `000016`.
  - The Unix times do not agree with the wall-clock dates beside them; the subagents gave them other roles (last sync,
    catalogue version, token expiry, deploy time, index rebuild, next run) in `000109`, `000111`, `000112`, `000116`,
    `000117`, `000118`, `000121`, `000122`, `000019`, `000022`, `000023` and `000025`.
  - Invented machine values. Three-part versions tagged `NEG:product_code`, with no identifier shape: `4.12.3`
    (`000109`), `3.8.1` (`000118`), `3.18.2` (`000122`). Batch codes tagged `NEG:ref_id` on the two cards that have no
    job ID look-alike: `LO-CDR-004471` (`000111`), `LO-20260115-0417` (`000112`). `000122` adds two request IDs and two
    `ts_ms` values, `1745589212096` and `1745589214770`, and the converter gives those two the shape CARD_NUMBER as
    well.
  - Invented codes tagged `NEG:product_code`, which could have stayed untagged: the major codes `7480201`, `7340101`
    and `7220201` of `000119` (the real national codes of those three majors), procedure codes `tthc-…` (`000015`,
    `000019`), catalogue and plan codes beside the pack's (`000120`, `000020`, `000024`, `000026`), SKUs `AO-KHOAC-L`
    (`000021`) and `AT-0417` (`000025`).
  - Place names: "phường tam kỳ", "xã núi thành" and "phường hội an" are tagged `NEG:place_name` with the prefix
    (`000117`); the data-centre sites "Hoa Lac" and "Binh Duong" are tagged (`000112`), the site codes `DC-HN01` and
    `dc-hcm-02` are not (`000111`, `000116`).
  - Real insurers as `NEG:provider_org`: Bảo Việt (`000020`, `000026`), PVI (`000024`). The premiums in those three
    tables are invented around the pack's amount and are not the statutory tariff.
  - Pack look-alikes restyled: lowercased on `casing: lower` cards (`sp320` in `000116`, `km253-a` in `000015`, `sp589`
    in `000019`, `sp126k` in `000024`, "26.700.000 vnd" in `000117`); a pack date as an ISO log date (`000109`,
    `000112`, `000116`, `000121`).
  - A pack amount moved to where it fits: 46k as a daily meal allowance beside salary bands (`000123`), 280k as the
    premium of a three-wheeled motorbike (`000024`).
  - `000025` tags "nguyen van" (nguyên văn, verbatim) in an unaccented comment as `NEG:name_as_word`.
  - English keys on `code_switch: none` cards: the JSON keys of `000122`, the YAML keys of `000019`.
  - Short by the whitespace count because CSV rows have few spaces: `000026` (15 words), `000120` and `000020` (23),
    `000117` (30).

### C05 audit

No `C05` line in this wave. Every disclosed phone, e-mail, citizen ID, tax code, account, card, IP and insurance number
in the 14 rare-label records is a pack value.

### V10

| Batch | Card | Line | Audit |
|---|---|---|---|
| `fable_topup_026` | `ac-topup-testood-000004` | V10: `density=medium` expects 2–5 pieces, found 7 | Benign. Five pieces (the patient, her date of birth, phone and card, the procedure), with the phone counted in two forms (complete, read aloud) and the card in two (complete, masked on the receipt line), as its `form_targets` ask. |

No `PACK`, `V13`, `V16`, `V20` or `V23` line in this wave.

Invented values that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as in the fill.

| Card | Value | Note |
|---|---|---|
| `ac-topup-testood-000007` | DATE_OF_BIRTH `14/09/1987` | the persona's, agrees with her birth year |
| `ac-topup-testood-000002` | USERNAME `viet.hn` | the account of the officer who ran the lookup; the notes tie it to the pack's Hoàng Ngọc Việt, who is not named |
| `ac-topup-testood-000004` | HEALTH "phẫu thuật thay khớp gối phải" | the procedure on a card authorisation form |
| `ac-topup-testood-000014` | HEALTH "phau thuat noi soi cat tui mat" | the same, on the second card of that scenario |

One persona of this wave has an invented full date of birth, and **it is again on the 14th of September** (14/09/1987),
after 14/09/2018 and 14/09/2002 in Wave T1 and the 14/03 and 14/09 dates of Seed A, the fill and Wave T2. It is on disk
for no one else.

### Values shared with other cards

Beyond the validator's `V15`, the structured values of the 37 records were compared with every other converted record
on disk (1,864 records in the Fable, Neon and Astra folders, Waves T1 and T2 included). 9 values of 5 records are also
in another card. **None is invented**: each is a pack value of the same planned person, who is in two plans.

| T3 card | Split | Person | Other record | Split |
|---|---|---|---|---|
| `ac-topup-testood-000012` | test_ood | Trần Văn Toản, persona (phone, e-mail) | `ac-seed-000249` (`gemini_057`), a pack row | **dev** |
| `ac-topup-testood-000014` | test_ood | Lâm Bá Lợi, persona (phone) | `ac-seed-000990` (`fable_047`), a pack row | **dev** |
| `ac-topup-testood-000006` | test_ood | Phạm Minh Vỹ, pack (username, IP, IMEI) | `ac-topup-test-000052` (`fable_topup_015`), persona | test |
| `ac-topup-testood-000010` | test_ood | Nguyễn Hà Diệp, persona (IP) | `ac-fill-test-000289` (`fable_fill_026`), persona | test |
| `ac-topup-testood-000012` | test_ood | Đặng Thị Thu, pack (phone) | `ac-seed-000517` (`gemini_025`), persona | test |
| `ac-topup-testood-000013` | test_ood | Phạm Hoài Diệu, persona (citizen ID / social insurance number) | `ac-seed-000584` (`fable_027`), a pack row | test |

The first two pairs put one person's phone on both sides of the dev / held line, as four pairs did in Waves T1 and T2.
The release is isolated by scenario only (guideline §9), so this is the plan's doing and not a defect of the records;
it is listed for whoever decides whether an identifier may repeat across splits. The comparison covers complete
structured values in records converted so far, not the cards still to be generated.

### Planted name collisions

None of the 37 cards has a scenario with a planted collision. One record adds one of its own: "nguyen van" (nguyên
văn) in `000025`, noted above.

### Items for human review (not validator findings)

From the subagents' notes files. All 8 wrote one, with a line for each of the 37 records; none is `none`. The full text
is in `fable_topup_NNN.notes.md`. Ids below are `ac-topup-testood-…`; the technical records are covered above.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - HEALTH: "thai sản" left untagged as the name of a benefit or procedure, not a statement about the person, in all
    four maternity-benefit records (`000003`, `000007`, `000011`, `000013`).
  - Amounts as `NEG:amount`, not FINANCIAL_INFO: the rent and deposit of a lease (`000001`), a hospital deposit
    (`000004`, `000014`), a practice-materials budget (`000009`, where the lecturer's own fee has no amount).
  - ORGANIZATION and providers: the school left unnamed as "Nhà trường" (`000009`); the hospital tagged
    `NEG:provider_org` in `000004` and left untagged in `000014`; the employer of `000011` tagged twice, with and
    without diacritics.
  - `000005`: the company's tax code, address and landline carry `owner: org`, its name is ORGANIZATION without a ref;
    JOB_TITLE "kế toán" where the persona's default is a tour guide, because the scenario makes her the accountant
    (prompt rule 5; no validator line).
  - `000012`: the first log date tagged `NEG:non_dob_date`, the repeats untagged; the log levels are Vietnamese module
    names because the card has `code_switch: none`.
  - `000014`: GENDER tagged twice on one bilingual line ("Nam" / "Male").
  - Placeholders as `NEG:placeholder`: `<PASSWORD>` (`000006`, with the f-string braces left untagged), `******` after
    "mat khau=" (`000012`), `**/**` and `***` (`000004`).
- **Scenario bent to the card or the pack:** an e-mail to HR written as one chat message (`000013`); a SQL script as an
  application log (`000012`); a `single` card that keeps only the IP address and drops the username, student code and
  device (`000010`, a YAML fixture with quoted Vietnamese keys); "IMEI modem" in place of the scenario's MAC, because
  the pack's device ID is an IMEI (`000006`); an e-mail with a subject line and a signature but no address headers,
  because the pack has no e-mail (`000007`); a dotted citizen ID justified in code by a `.replace(".", "")` call
  (`000002`).
- **Scenario details dropped** because the pack has no value, or to respect the density: the address, citizen ID and
  rent account (`000001`); citizen ID, address and phone (`000008`); name, date of birth, workplace and account on a
  `single` card (`000003`); the account, mentioned without a value (`000007`, `000013`); the workplace (`000007`); card
  expiry and CVV (`000004`, `000014`); the child's date of birth and an HR e-mail address (`000011`); the academic
  title (`000009`); the landlord's phone and date of birth, to stay at five pieces (`000001`).
- **Pack values restyled to follow `num_fmt`, `casing` or `diacritics`:** spaced or dashed insurance numbers (`000003`,
  `000007`, `000008`, `000013`); a dotted tax code and account (`000009`); a 12-digit citizen ID dotted in threes,
  which is unusual (`000002`); the tenant's phone once spaced and once dotted for `num_fmt: mixed` (`000001`);
  international phones (`000012`, `000014`); "581k" kept in a formal document (`000011`); the persona's name written
  "nguyễn văn Tân" on a `casing: mixed` card (`000002`).
- **Values in a masked, partial or obfuscated form:** the card masked on a receipt line (`000004`); a phone read aloud
  (`000004`, `000012`); the last four digits of a citizen ID (`000005`); an insurance number mistyped with the letter
  "o" for zero (`000008`); a card number with scanner misreads, "O" and "l" (`000014`). No value is split in this wave.
- **Invented people:** HR staff "hằng" (`000007`), the receiving clerk Do Thi Kim Ngan (`000014`), the officer behind
  `viet.hn` (`000002`). Invented employers: Công ty TNHH Dệt May Tân Phú Hưng (`000011`), "cty may hoàng thịnh"
  (`000013`). Hospital names written by the model: "Bệnh viện Quốc tế Nam Sài Gòn" (`000004`) and "Benh vien Da khoa
  Quoc te An Phuoc" (`000014`). The first is close to the name of a real hospital in TP.HCM, and the second may be
  close to one too; for the reviewer.
- **Free-text details written by the model:** HEALTH (the two procedures above), GENDER (`000014`), JOB_TITLE "kế
  toán" (`000005`).
- **Real company names** as `NEG:provider_org` beside a persona: Vietcombank (`000009`), MSB (`000011`), MB
  (`000013`), BHXH Việt Nam (`000003`).
- **A pack value that looks wrong for its use:** the persona of `000001` was born in 2008 and is a pupil, and the lease
  makes her the lessee, addressed as "Bà", with the personal tax code and phone her pack gives her. Used as given.
- **Close to a length edge:** none by the validator (no V13), and no record is over its limit. Short records near 60:
  `000002` and `000013` (54), `000007` (53), `000003` (52), `000021` (51), `000010` (50). The longest medium records
  have 172 words (`000009`, `000121`). The shortest records are tables: `000026` (15 words by the validator's count),
  `000120` and `000020` (23).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 23 30 Fable20261208 --plan=dataset/topup` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 8 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 8 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 8 files. |
| Notes files | 8 of 8 written. |
| Files touched | Each subagent made one `Read` of its own batch file and two `Write` calls, its own `.json` and `.notes.md`. No tool call failed. |
| Reply | 7 of 8 replied with the confirmation line only. `fable_topup_028` added the path of its notes file and a paragraph on the invented API key of `ac-topup-testood-000021`. |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 37 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, their batch and a unique id. `persona` is `null` in all 37 raw records. |
| Off-task content in records | None. All 37 record texts were read. A keyword scan for plugin, tool, subagent, connector, session, MCP and vendor terms hits only the "session PPPoE" lines of `ac-topup-testood-000006`, on topic. |

**MCP connectors were on**, as in every Fable wave since the pilot (WAVE_PLAN §10.1 step 3 not met). The "MCP Server
Instructions" block is in all 8 transcripts. The user `CLAUDE.md` text and the `research-superpowers` SessionStart text
are in none. The subagents used `Read`, `Write` and the hand-back tool only.

Subagent cost: 22k–58k tokens and 0.5–4.8 minutes per batch.

### Top-up complete: the shortfall estimate, run again

With all 205 top-up records on disk, `python3 dataset/tools/fill_plan.py topup` (no `--write`) counts 1,901 of the
2,205 release cards as generated; 304 are pending (293 Astra, 11 Neon). **Every split–label cell is projected at or
above its guideline §12 floor.** Twelve cells are projected 0.2 to 2.9 spans under the target of the floor times 1.15,
and the command sizes that as a second top-up of 14 Fable cards (7 dev, 7 test, none for test_ood):

| Split | Label | On disk | Pending estimate | Projected | Floor | Target |
|---|---|---:|---:|---:|---:|---:|
| dev | IP_ADDRESS | 65 | 1.1 | 66 | 60 | 69 |
| dev | PASSPORT | 58 | 10.0 | 68 | 60 | 69 |
| dev | SOCIAL_INSURANCE | 55 | 13.3 | 68 | 60 | 69 |
| dev | HEALTH_INSURANCE | 53 | 14.4 | 67 | 60 | 69 |
| dev | OLD_NATIONAL_ID | 49 | 18.8 | 68 | 60 | 69 |
| test | CARD_NUMBER | 91 | 22.6 | 114 | 100 | 115 |
| test | IP_ADDRESS | 101 | 12.2 | 113 | 100 | 115 |
| test | DRIVER_LICENSE | 72 | 18.8 | 91 | 80 | 92 |
| test | LICENSE_PLATE | 73 | 18.8 | 92 | 80 | 92 |
| test | SOCIAL_INSURANCE | 78 | 12.2 | 90 | 80 | 92 |
| test | HEALTH_INSURANCE | 75 | 15.5 | 91 | 80 | 92 |
| test | OLD_NATIONAL_ID | 74 | 17.7 | 92 | 80 | 92 |

The pending estimates rest on Astra's yield of 1.11 spans per required label, pooled over few cards, so they will move
as the Astra waves land. No second top-up was planned here (WAVE_PLAN §10.6: plan one if a cell falls short). Every
secret kind is at or above its target in dev and test.

## Seed B Wave 11 on Fable — `gemini_116`–`gemini_126` (2026-12-08)

Seed B Wave 11 moved from Neon to Fable because Neon's quota ran out (WAVE_PLAN §6.6). The batch files are the Seed B
ones, unchanged; the outputs are named after them (`gemini_NNN.json` in this folder). Model `claude-fable-5-2`, effort
`high`, subagent type `fable-seed-generator`, 11 concurrent subagents, prompt v3 (none of these batches is listed in
`prompt_versions.json`). Launched from a working session in this workspace after
`wave_check.py preflight 116 126 Fable20261208 --batches=gemini` confirmed the agent file, with the MCP connectors on
(§10.1 step 3 not met, as in every Fable wave). Checked with
`python3 dataset/tools/wave_check.py check Fable20261208 116 126 --batches=gemini`.

**Result: 11 / 11 records pass, all on the first attempt.** No retry round, no record is `NEEDS_RERUN`. This completes
Seed B's 500 cards: 489 by Neon, 11 by Fable. The records are ids `vipii-seed-claude-fable-5-2-seed-<card>` with
`provenance.batch_id` `gemini_NNN`. Human review is pending; Neon reviews them (guideline §11).

| Batch | Card | Split | Format | Density | Words | First pass | Warnings |
|---|---|---|---|---|---:|---|---|
| [gemini_116](gemini_116.json) · [JSONL](gemini_116.jsonl) · [Notes](gemini_116.notes.md) | `ac-seed-000663` | test | llm_output | dense | 990 | yes | — |
| [gemini_117](gemini_117.json) · [JSONL](gemini_117.jsonl) · [Notes](gemini_117.notes.md) | `ac-seed-000725` | dev | multi_turn | dense | 1,236 | yes | 2 × C05, 1 × V20 |
| [gemini_118](gemini_118.json) · [JSONL](gemini_118.jsonl) · [Notes](gemini_118.notes.md) | `ac-seed-000753` | dev | multi_turn | medium | 1,069 | yes | 1 × V10 |
| [gemini_119](gemini_119.json) · [JSONL](gemini_119.jsonl) · [Notes](gemini_119.notes.md) | `ac-seed-000761` | test_ood | llm_output | medium | 969 | yes | 1 × V10 |
| [gemini_120](gemini_120.json) · [JSONL](gemini_120.jsonl) · [Notes](gemini_120.notes.md) | `ac-seed-000817` | test | multi_turn | dense | 971 | yes | 3 × C05 |
| [gemini_121](gemini_121.json) · [JSONL](gemini_121.jsonl) · [Notes](gemini_121.notes.md) | `ac-seed-000835` | test_ood | multi_turn | single | 1,090 | yes | — |
| [gemini_122](gemini_122.json) · [JSONL](gemini_122.jsonl) · [Notes](gemini_122.notes.md) | `ac-seed-000841` | test | multi_turn | single | 1,206 | yes | — |
| [gemini_123](gemini_123.json) · [JSONL](gemini_123.jsonl) · [Notes](gemini_123.notes.md) | `ac-seed-000861` | test | llm_output | single | 1,034 | yes | — |
| [gemini_124](gemini_124.json) · [JSONL](gemini_124.jsonl) · [Notes](gemini_124.notes.md) | `ac-seed-000945` | dev | llm_output | zero | 1,043 | yes | — |
| [gemini_125](gemini_125.json) · [JSONL](gemini_125.jsonl) · [Notes](gemini_125.notes.md) | `ac-seed-000989` | dev | llm_output | dense | 883 | yes | — |
| [gemini_126](gemini_126.json) · [JSONL](gemini_126.jsonl) · [Notes](gemini_126.notes.md) | `ac-seed-000999` | dev | document | single | 946 | yes | — |
| **Total** | | dev 5, test 4, test_ood 2 | | | | **11 / 11** | **5 × C05, 2 × V10, 1 × V20** |

Words are whitespace-separated tokens, 883–1,236 (xlong). One record is PII-free (`000945`). The 11 records hold 204
PII spans (192 complete, 10 partial, 2 masked; none `disclosed: false` or `owner: org`), 202 look-alikes and 1 secret
(`otp`). Of 40 disclosed person-owned spans with a context level, 6 have `ctx: none`, 5 `weak`, 29 `strong`; the one
`ctx_kw: none` card (`000989`) raises no `V23`.

**Combined pass over the 11 outputs: 11 / 11**, no repeated id, 2 V10 and 1 V20 (convert: 5 C05). **Joint Seed A + B
check (§7)**, Neon `gemini_001`–`115` with these 11 and Fable `fable_001`–`128`: **1,000 / 1,000**, with 39 V15 lines; the
two new ones are one value, the date of birth below, printed once per mention. The combined files were built in a scratch folder and are not kept.

### Retry log

None. The warning audit below found no defect to send back.

### C05 audit

5 lines, 5 values, two records, all other people's, none the persona's:

- `000725` (`gemini_117`): the phone `0914 638 207` and the e-mail `dqvinh.tvpl@gmail.com` of the invented union lawyer
  Đặng Quốc Vinh. The pack has no phone or e-mail.
- `000817` (`gemini_120`): three bank accounts in the pasted statement, the invented landlord's (`1037-468-295-218`,
  VCB), the persona's invented brother's (`7260-4158-3902`, MB) and an invented sender's (`1903-648-275-1064`). The
  persona's own account is the pack's, `0829-388-153-0173`, in complete and partial form.

### V10, V20

- `000753` (`gemini_118`), V10 "found 6": 5 real pieces (name, age, marital status, criminal record, health). The name
  counts twice ("nguyễn văn luân", "luân") and the one conviction has two surfaces ("theft of property", "9 months'
  imprisonment").
- `000761` (`gemini_119`), V10 "found 7": 5 real pieces (name, driver's licence, plate, address, GPS location). The name
  counts twice, and the plate twice because its partial mention `000.75` is normalized to the pack string
  `39-M7 000.75` while the complete mentions are normalized to `39M700075`. For the reviewer: the inconsistent
  `normalized`.
- `000725` (`gemini_117`), V20: the persona's carrier is Viettel, but the record's only phone is the lawyer's
  (VinaPhone). The persona has no phone in the pack. Benign.

### Values shared with other cards

Checked against all 1,912 release records on disk (`fill_plan.release_units`). Four values of these records occur in
other cards:

- By plan, the same fictional person:
  - `+84359198771`, the phone of persona `p-00721`, in `000835` (`gemini_121`) and in Neon's `ac-seed-000125`; both
    test_ood.
  - `39-M7 000.75`, the plate of persona `p-00734`, in `000761` (`gemini_119`, test_ood) and in the pack of
    `ac-topup-test-000062` (test, Fable), where he is another person. Both held.
  - `+84878466927`, the phone of the pack person Vương Như Đan in `000989` (`gemini_125`, **dev**), who is the persona
    `p-01978` of `ac-fill-test-000122` (**test**, Fable). For whoever decides whether an identifier may repeat across
    splits (guideline §9 allows a person's values in two splits).
- Invented: the persona's date of birth in `000725` (`gemini_117`, dev), `14/9/1995`, is not in the pack (birth year
  only). Neon invented the same date for `p-01499` (`ac-seed-000315`, test) and `p-01941` (`ac-fill-test-000392`,
  test). The joint check prints it as the one new V15. For the reviewer.

### Planted name collisions

0 of 2 kept, neither lost its word: `000835` (Bảo / bảo hiểm) and `000841` (Khánh / Khánh Hòa) are `single` cards whose
one label is PHONE, so the name is not in the text. Not a defect of the record.

### Items for human review (not validator findings)

- `000663` (`gemini_116`): the citizen ID is written spaced (`096 046 865 625`) everywhere, inside the JSON values too,
  for `num_fmt: spaced`, and the reply tells the user to remove the spaces. The card holder's name stays in title case
  although a card prints capitals. Place of origin, phone and e-mail are placeholders. Invented dossier number and
  card issue date are `NEG:` spans.
- `000725` (`gemini_117`): the invented date of birth above; `POLITICAL_VIEW` on "dang vien" (three mentions), with
  union membership ("doan vien cong doan") untagged, which could go the other way. Speaker labels "uyen" and "vinh"
  are tagged PERSON on every turn. Four invented people.
- `000753` (`gemini_118`): the prior conviction and the diagnosis are invented; "his wife" after the tagged "married"
  is left untagged.
- `000761` (`gemini_119`): to stay medium, the second driver is unnamed, so the pack's other person Lê Văn Bình and the
  pack's ORG are unused.
- `000817` (`gemini_120`): an invented EVN customer code `PP01000652847` is tagged OTHER_ID as the persona's; the pack
  has no OTHER_ID, and no line is raised. The FINANCIAL_INFO / `NEG:amount` line (balances, salary, debt, instalment
  and monthly totals as FINANCIAL_INFO; single transactions and subtotals as `NEG:amount`) could go either way. A
  "Vé tàu Đà Nẵng - Huế" row was added so the given name Huế also appears as a place.
- `000841` (`gemini_122`): the card, planned before v3, lists `otp` under `negatives_required` and the pack has no OTP
  value, so the OTP `730 418` is invented and tagged `SECRET:otp`, as §10.1 says. The hotline `18001091` is VinaPhone's
  real customer line (`NEG:hotline`).
- `000861` (`gemini_123`): "Block B" and "Thang máy số 2" are untagged building parts.
- `000945` (`gemini_124`, PII-free): the pack amount is used as a scam-SMS prize; SMS short codes `191`, `999`, `888`
  are `NEG:hotline`; the carrier names are `NEG:provider_org`; the SMS syntaxes are written from the model's memory.
- `000989` (`gemini_125`): a real primary school, Trường Tiểu học Tân Quy, is named as the child's school and tagged
  ORGANIZATION; its place on the route is fictional. All GPS coordinates are invented.
- `000999` (`gemini_126`): single density, so the form's phone, address and account fields stay empty; the only PII is
  the name "DO VAN".
- Lengths: every subagent estimated its length by hand; all 11 are inside xlong by the whitespace count.

### Run checks (WAVE_PLAN §6.6)

```bash
python3 dataset/tools/wave_check.py preflight 116 126 Fable20261208 --batches=gemini
```

```bash
python3 dataset/tools/wave_check.py check Fable20261208 116 126 --batches=gemini
```
