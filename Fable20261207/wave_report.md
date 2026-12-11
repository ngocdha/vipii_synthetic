# Fable wave report — Fable20261207 (fill waves and Seed A Waves 8–11)

## Pilot — `fable_fill_001`–`fable_fill_003` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 3 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261207 1 3 --plan=dataset/fill`.

**Result: 24 / 24 records pass**, all on the first attempt. No retry round, no record is `NEEDS_RERUN`.
The §10.3 pilot checks pass, so Wave F1 may start. Human review is pending.

| Batch | Split | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---:|---:|---:|---:|---|
| [fable_fill_001](fable_fill_001.json) · [JSONL](fable_fill_001.jsonl) · [Notes](fable_fill_001.notes.md) | dev | 8 | 8 | 8 | 0 | — |
| [fable_fill_002](fable_fill_002.json) · [JSONL](fable_fill_002.jsonl) · [Notes](fable_fill_002.notes.md) | test | 8 | 8 | 8 | 0 | 1 × C05 |
| [fable_fill_003](fable_fill_003.json) · [JSONL](fable_fill_003.jsonl) · [Notes](fable_fill_003.notes.md) | test_ood | 8 | 8 | 8 | 0 | — |
| **Total** | | **24** | **24** | **24** | **0** | **1 × C05, no other warning code** |

The 24 records hold 120 PII spans (20 records have at least one), 89 look-alikes and 14 secret spans.
Span forms: 112 complete, 4 split, 2 obfuscated, 1 masked, 1 partial.

### Pilot checks (WAVE_PLAN §10.3)

| Check | Result |
|---|---|
| Secrets | 9 cards require 12 secret values (`api_key`, `password` × 3, `otp` × 3, `card_expiry` × 3, `cvv`, `pin`). Every one is in the text with the pack's value and its kind. No `C06`, no `V22`. No secret value is inside a PII span or a `NEG:` span, and none stands untagged: the one repeated secret (the PPPoE password of `ac-fill-test-000017`, on three log rows) is tagged all three times. |
| Identifier-shaped look-alikes | 13 cards ask for 17 look-alikes (6 shaped like CARD_NUMBER, 4 DATE_OF_BIRTH, 3 PHONE, 2 NATIONAL_ID, 2 OLD_NATIONAL_ID; four cards ask for two). All 17 pack values are in the text verbatim, with the pack's `NEG:` kind and the asked shape in `confusable_with`. None is tagged as PII. `C07` on 0 of 13 cards, so nothing was sent back. |
| `ctx_kw: none` | `V23` on 0 of 3 cards (`ac-fill-dev-000001`, `ac-fill-dev-000019`, `ac-fill-test-000026`). On those cards 5 of 6 structured spans have `ctx: none`; the sixth is a PHONE with `ctx: weak`. Only `ac-fill-dev-000019` has tier B labels, and both of its tier B spans (driver's licence, plate) have `ctx: none`. Across the pilot, 2 of 28 disclosed tier B spans (7%) have `ctx: none`; 23 are `strong`, 3 `weak`. The share is low because 1 of the 10 pilot cards that require a tier B label has `ctx_kw: none`. |
| Dual roles | 2 packs use the citizen ID as another number, in 3 roles. All 3 are tagged where the role is introduced: `ac-fill-testood-000008` `NATIONAL_ID+SOCIAL_INSURANCE` ("Ma so BHXH: 092.205.845.033"); `ac-fill-testood-000017` `NATIONAL_ID+TAX_CODE` ("mã số thuế cá nhân 066200241892") and `NATIONAL_ID+SOCIAL_INSURANCE` ("mã số bảo hiểm xã hội 0662 0024 1892"). Each normalizes to the pack value. The other person's 10-digit number in `000008` is plain `SOCIAL_INSURANCE`. |

### C05 audit

One line. It is another person's value, not the persona's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_fill_002` | `ac-fill-test-000014` | PHONE `0903718264` | the invented lawyer Đặng Quốc Thịnh, who writes the complaint for the persona. The pack has no PHONE and the text gives the persona none |

### PACK warnings, V10, V20

None.

Invented values of the persona that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as for the invented dates of birth of Seed A Waves 4, 6 and 7.

| Card | Value | Note |
|---|---|---|
| `ac-fill-test-000001` | USERNAME `hoaithu.le96` | written to meet `density: overlapping` (name inside the login name) |
| `ac-fill-test-000014` | DATE_OF_BIRTH `07/09/1993` | |
| `ac-fill-test-000017` | DEVICE_ID `C4:6E:1F:8A:3B:D2` | the modem's MAC, on three rows |
| `ac-fill-test-000020` | DATE_OF_BIRTH `21/6/1998` | |
| `ac-fill-test-000023` | DATE_OF_BIRTH `14/03/1985`, OTHER_ID `KH-5820417` | the fourth Fable birth date on 14/03, after `ac-seed-000020`, `000744` and `000424` |
| `ac-fill-testood-000020` | USERNAME `sytu.nguyen92`, LOCATION `21.03418,105.81262` | the username is the overlap feature |

All six cards are in test or test_ood; the dev batch has no invented identifier.

### Planted name collisions

**1 of 1 kept:** `ac-fill-dev-000027` (Long / Long An: "anh Long" and "mua lại tại Long An").

Collisions the model added itself: `ac-fill-test-000029` ("truc tuyen" beside the given name Truc,
tagged `NEG:name_as_word`); `ac-fill-testood-000023` (an invented doctor named only Khoa beside
"khoa Ngoại tổng hợp", tagged `NEG:name_as_word`).

### Items for human review (not validator findings)

From the subagents' notes files. All 3 wrote one, with a line for every record; the full text is in
`fable_fill_NNN.notes.md`. All 3 replied with the confirmation line only.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-fill-dev-000001`: the debt 18.450.000đ as FINANCIAL_INFO, the late fee 441k as `NEG:amount`; VPBank as `NEG:provider_org`.
  - `ac-fill-test-000014`: "Luật sư" as JOB_TITLE both times; "Công an tỉnh Cà Mau" untagged; "Cà Mau" in the dateline as `NEG:place_name`.
  - `ac-fill-test-000023`: "Soc Trang" in "cho Soc Trang" as `NEG:place_name`, not LOCATION; "12 trieu" as FINANCIAL_INFO.
  - `ac-fill-testood-000014`: the sample number `012345678` in a comment tagged OLD_NATIONAL_ID with `disclosed: false`. It is the only undisclosed span of the pilot.
  - `ac-fill-testood-000017`: the pack amount 17.800.000 VND as the value of a handed-over laptop (`NEG:amount`), the salary mentioned without a figure; "đảng viên" as POLITICAL_VIEW; the company as ORGANIZATION without a ref.
  - `ac-fill-testood-000011`, `000023`: bank, insurer and hospital names as `NEG:provider_org` though the cards do not ask for it.
  - Log timestamps: tagged `NEG:non_dob_date` in `ac-fill-dev-000011`, `ac-fill-test-000011` and `000017`, left untagged in `ac-fill-dev-000031` and `ac-fill-testood-000020`.
- **Scenario bent to the card:** `ac-fill-dev-000001` (the letter and the log entry are only mentioned inside the Zalo messages); `ac-fill-test-000001` (the customer quotes the SMS details to the bank); `ac-fill-test-000011` (look-alikes on a licence-check line of the timekeeping log); `ac-fill-test-000026` (the scenario asks for a masked card number and an e-mail; the card asks for a complete form and `density: single`, so the card number is whole and there is no name or e-mail); `ac-fill-testood-000001` (an appointment slip for collecting the birth certificate, with the mother's name only).
- **Scenario details dropped to respect the density or the 60-word limit:** `ac-fill-dev-000019` (one JSON row; date of birth and expiry date left out); `000023` (device ID mentioned without a value); `000035` (customer's name, address, serial, MAC and username left out); `ac-fill-test-000017`, `ac-fill-testood-000011`, `000014`, `000020` (OTHER_PEOPLE or the persona's second identifier unused).
- **Pack values restyled to follow `num_fmt` or `casing`:** driver's licences dotted (`ac-fill-test-000029`) and spaced 4-4-4 (`ac-fill-dev-000027`); citizen ID spaced 3-3-3-3 (`000027`); social insurance numbers dotted (`ac-fill-testood-000008`); plate, product code and reference lowercased (`ac-fill-dev-000019`, `000023`); hotline "1900 5085" (`ac-fill-testood-000025`); amounts with "d" where diacritics is none.
- **Values in a split or obfuscated form:** `ac-fill-dev-000031` (card number as two 8-digit pieces under one ref); `ac-fill-testood-000020` (phone split across two fields; IP defanged as `123[.]131[.]250[.]233`); `ac-fill-testood-000008` (passport `E562378O3` with the letter O for a zero, normalized `E56237803`, explained in the text as keyed in from a scan).
- **Invented people:** `ac-fill-dev-000001` (staff member Diệp); `000027` (receiving officer Phạm Thị Ngân); `ac-fill-test-000014` (lawyer Đặng Quốc Thịnh, with the C05 phone); `000023` (agent Khanh); `ac-fill-testood-000023` (doctor Khoa). Only the lawyer carries an identifier.
- **Free-text details written by the model:** `ac-fill-testood-000011` (HEALTH: "đột quỵ" as cause of death); `000023` (HEALTH: diagnosis and procedure); `000017` (POLITICAL_VIEW); `ac-fill-dev-000027` (GENDER "Nam").
- **Close to a length edge:** none by the validator (no V13). Short records near the 60-word limit: `ac-fill-test-000001` (53), `ac-fill-testood-000001` (52), `ac-fill-dev-000011` and `ac-fill-test-000026` (51). The shortest is `ac-fill-testood-000020` (24 words, three log lines).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 1 3 Fable20261207 --plan=dataset/fill` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 3 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 3 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 3 files. |
| Notes files | 3 of 3 written. |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 24 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, the assigned `persona_id` and a unique id. `persona` is `null` in all 24 raw records. |
| Off-task content in records | None found. A keyword scan of the 24 record texts for plugin, tool, session and connector terms had no hit, and all 24 texts were read. |

**MCP connectors were on.** WAVE_PLAN §10.1 step 3 asks for a session with the connectors turned off.
This wave was launched, by decision, from a session with them on, as Seed A Waves 1–7 were. The
"MCP Server Instructions" block is in all 3 transcripts, naming Claude Docs, the certified-queries
connector, Meetings, `claude-artifacts`, `easel` and `reddit-bridge`. The `research-superpowers`
SessionStart text and the user `CLAUDE.md` text are in none. The subagents used `Read`, `Write` and the
hand-back tool only.

Subagent cost: 48k–53k tokens and 3.5–4.1 minutes per batch.

## Wave F1 — `fable_fill_004`–`fable_fill_016` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 13 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261207 4 16 --plan=dataset/fill`.

**Result: 66 / 66 records pass**, all on the first attempt. No retry round, no record is `NEEDS_RERUN`.
This completes the Fable dev fill (74 dev cards with `fable_fill_001`). Human review is pending.

| Batch | Regime | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---:|---:|---:|---:|---|
| [fable_fill_004](fable_fill_004.json) · [JSONL](fable_fill_004.jsonl) · [Notes](fable_fill_004.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_005](fable_fill_005.json) · [JSONL](fable_fill_005.jsonl) · [Notes](fable_fill_005.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_006](fable_fill_006.json) · [JSONL](fable_fill_006.jsonl) · [Notes](fable_fill_006.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × PACK |
| [fable_fill_007](fable_fill_007.json) · [JSONL](fable_fill_007.jsonl) · [Notes](fable_fill_007.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_008](fable_fill_008.json) · [JSONL](fable_fill_008.jsonl) · [Notes](fable_fill_008.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × V16 |
| [fable_fill_009](fable_fill_009.json) · [JSONL](fable_fill_009.jsonl) · [Notes](fable_fill_009.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × V16 |
| [fable_fill_010](fable_fill_010.json) · [JSONL](fable_fill_010.jsonl) · [Notes](fable_fill_010.notes.md) | short/medium | 8 | 8 | 8 | 0 | 2 × C05, 1 × V10 |
| [fable_fill_011](fable_fill_011.json) · [JSONL](fable_fill_011.jsonl) · [Notes](fable_fill_011.notes.md) | short/medium | 1 | 1 | 1 | 0 | — |
| [fable_fill_012](fable_fill_012.json) · [JSONL](fable_fill_012.jsonl) · [Notes](fable_fill_012.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_013](fable_fill_013.json) · [JSONL](fable_fill_013.jsonl) · [Notes](fable_fill_013.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_014](fable_fill_014.json) · [JSONL](fable_fill_014.jsonl) · [Notes](fable_fill_014.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_015](fable_fill_015.json) · [JSONL](fable_fill_015.jsonl) · [Notes](fable_fill_015.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_016](fable_fill_016.json) · [JSONL](fable_fill_016.jsonl) · [Notes](fable_fill_016.notes.md) | long | 1 | 1 | 1 | 0 | — |
| **Total** | | **66** | **66** | **66** | **0** | **2 × C05, 1 × PACK, 2 × V16, 1 × V10** |

All 13 batches are dev. By length: 29 short, 28 medium, 9 long. By density: 24 medium, 16 zero, 11 dense, 8 overlapping, 7 single.
The 66 records hold 293 PII spans (50 records have at least one), 274 look-alikes and 36 secret spans.
Span forms: 271 complete, 10 partial, 8 masked, 4 split.

**Combined pass over `fable_fill_001`–`fable_fill_016`: 90 / 90**, no `V15` (no value shared by two personas) and no repeated id.
The combined file was built in a scratch folder and is not kept.

### The §10.3 checks, repeated for this wave

| Check | Result |
|---|---|
| Secrets | 22 cards require 35 secret values (`cvv` × 10, `card_expiry` × 9, `pin` × 5, `otp` × 4, `api_key` × 4, `password` × 3). Every one is in the text with the pack's value and its kind. No `C06`, no `V22`. No secret value is inside a PII span or a `NEG:` span, and none stands untagged: the one repeated secret (the API key of `ac-fill-dev-000237`, handed over and then repeated back) is tagged both times. |
| Identifier-shaped look-alikes | 37 cards ask for 53 look-alikes (15 shaped like NATIONAL_ID, 9 PHONE, 7 OLD_NATIONAL_ID, 6 PASSPORT, 6 LICENSE_PLATE, 5 DATE_OF_BIRTH, 5 CARD_NUMBER; 16 cards ask for two). All 53 pack values are in the text with the pack's `NEG:` kind and the asked shape in `confusable_with`; none is tagged as PII. 52 are verbatim. One is lowercased: `MX5811271` appears twice as `mx5811271` in `ac-fill-dev-000181`, a `casing: lower` card. `C07` on 0 of 37 cards, so nothing was sent back. |
| `ctx_kw: none` | `V23` on 0 of 15 cards. On those cards 50 of 53 structured spans have `ctx: none`; the other three are `weak`: a PHONE after "goi chi" (`ac-fill-dev-000075`), a PHONE in `ac-fill-dev-000261`, and a LICENSE_PLATE after "xe" (`ac-fill-dev-000165`). Across the wave, 46 of 95 disclosed tier B spans (48%) have `ctx: none`; 40 are `strong`, 9 `weak`. 15 of the 41 cards that require a tier B label have `ctx_kw: none` (37%). |
| Dual roles | No pack in this wave uses the citizen ID as a tax code or social insurance number, and no span carries a `+` label. |

Two spans have `disclosed: false`, both on cards that ask for it (`disclosed_example`): the format example `001 090 012 345`
(NATIONAL_ID, `ac-fill-dev-000189`) and `0123.456.789` (SOCIAL_INSURANCE, `ac-fill-dev-000181`).

### C05 audit

Two lines, one record. Both are other people's values, not the persona's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_fill_010` | `ac-fill-dev-000273` | EMAIL `duyen.mt@vantaitruongphat.vn` | the invented sender Duyên, who mails the driver table. The persona is the driver Khổng Văn Khôi, whose own e-mail is the pack's |
| `fable_fill_010` | `ac-fill-dev-000273` | EMAIL `oanh.dtk@vantaitruongphat.vn` | the invented recipient Oanh |

### PACK, V16, V10

| Batch | Card | Line | Audit |
|---|---|---|---|
| `fable_fill_006` | `ac-fill-dev-000127` | PACK: DATE_OF_BIRTH `1969-08-12` not in pack (`2004-03-09`) | An invented date of birth for the persona (the mother). The pack gives her none; `2004-03-09` is her daughter's, which the text does not use. The scenario asks for the mother's date of birth, and the year agrees with the persona. Not sent back, as for the invented dates of birth of Seed A Waves 4, 6 and 7. |
| `fable_fill_008` | `ac-fill-dev-000197` | V16: `code_switch=none` but high English share (en=14, vi=25) | Benign. The text is Vietnamese without diacritics ("Nhat ky nhac no the tin dung qua han") and has no English carrier words; the counter reads unaccented words as English. |
| `fable_fill_009` | `ac-fill-dev-000233` | V16: `code_switch=heavy` but few English carrier words (en=0, vi=7) | For the reviewer. A short JSON record: the English is in five keys (`office`, `name`, `doc`, `nationality`, `note`) and four words of the note ("abroad", "sign", "original", "office"). Whether that is `heavy` is a judgement. |
| `fable_fill_010` | `ac-fill-dev-000265` | V10: `density=medium` expects 2–5 pieces, found 6 | Benign. Five pieces, with the phone counted in two forms (complete, and its last four digits). |

No `V20`, no `V13`.

Invented values of the persona that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as in the pilot. Every date agrees with the persona's birth year.

| Card | Value | Note |
|---|---|---|
| `ac-fill-dev-000047` | DATE_OF_BIRTH `1999` | year only ("sn 1999") |
| `ac-fill-dev-000115` | DATE_OF_BIRTH `14/03/2003` | the fifth Fable birth date on 14/03, after `ac-seed-000020`, `000744`, `000424` and `ac-fill-test-000023` |
| `ac-fill-dev-000123` | DATE_OF_BIRTH `12/04/1999` | |
| `ac-fill-dev-000139` | DATE_OF_BIRTH `25/03/2005` | |
| `ac-fill-dev-000157` | DATE_OF_BIRTH `1994` | year only |
| `ac-fill-dev-000225` | DATE_OF_BIRTH `23/08/1981` | |
| `ac-fill-dev-000297` | DATE_OF_BIRTH `14/09/2002`, USERNAME `giadao.vo02` | written to reach `density: dense` |
| `ac-fill-dev-000039` | DATE_OF_BIRTH `23/09/1959` | |

Unlike the pilot, all of these are dev records.

### Planted name collisions

**2 of 2 kept:** `ac-fill-dev-000189` (Quý / "quý IV": "Tổng lương quý IV của anh quý") and `ac-fill-dev-000233`
(Hà / Hà Nội: "ba ha" beside "ha noi").

Collisions the model added itself, each tagged `NEG:name_as_word`: `ac-fill-dev-000213` ("chủ nhật" beside the given name Nhật);
`ac-fill-dev-000091` ("lĩnh lương" beside Lĩnh); `ac-fill-dev-000181` ("yên tâm"); `ac-fill-dev-000237` (sentence-initial
"Khoa", meaning key, twice. The technician Khoa is not named in this `density: single` record, so the tag has no name beside it;
the subagent flags it as one that could have been left untagged).

### Items for human review (not validator findings)

From the subagents' notes files. All 13 wrote one; `ac-fill-dev-000143` is the only record with `none`. The full text is in
`fable_fill_NNN.notes.md`. All 13 replied with the confirmation line only.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-fill-dev-000151`: "bản án sơ thẩm" and "án tích đã được xóa hay chưa" left untagged, not CRIMINAL_RECORD (nothing is stated about an offence or sentence).
  - `ac-fill-dev-000185`: offence and sentence as two CRIMINAL_RECORD tags, not one.
  - `ac-fill-dev-000189`: the format example as NATIONAL_ID, not `NATIONAL_ID+TAX_CODE`, though it illustrates the 12-digit personal tax code.
  - `ac-fill-dev-000115`: "thẻ đuôi 9645" as partial HEALTH_INSURANCE; the tail is shared with the social insurance number.
  - `ac-fill-dev-000213`: Be as `NEG:provider_org`, not ORGANIZATION (the platform the driver applies to).
  - `ac-fill-dev-000277`: "chu ho kd" as JOB_TITLE. `ac-fill-dev-000229`: "bác sĩ" before a name left untagged.
  - `ac-fill-dev-000285`: "hồ sơ vay tiêu dùng" and "nợ xấu" untagged (no amount, nobody's stated debt); CIC tagged on the full name only.
  - `ac-fill-dev-000181`: "nghỉ ốm dài ngày" untagged as a leave type; only the diagnosis and surgery are HEALTH.
  - `ac-fill-dev-000139`, `000039`, `000119`: an invented passport expiry tagged `NEG:non_dob_date`, not `card_expiry`.
  - Log and ticket timestamps: only the first is tagged `NEG:non_dob_date` in `ac-fill-dev-000043` and `000067`; all are tagged in `000197` and `000237`.
  - Employer names as ORGANIZATION without a ref: `ac-fill-dev-000147`, `000189`, `000197`.
- **Scenario bent to the card:** `ac-fill-dev-000173` (an AI-chat paste became an e-mail to the registration office); `000193` (the collected sheet only, not the e-mail around it); `000229` (a phone call became one chat message); `000241` and `000237` (an e-mail became a chat message and a support ticket); `000103` (the invoice is issued to the persona herself, who is a warehouse employee and not the accountant); `000047` (the pack's organization is a law firm, so the shop name is a placeholder); `000099` (the teller's chat message to a reviewer); `000127` (the booklet page itself, with the daughter in a closing note); `000257` (the pack date is not a Saturday, so it became a deadline).
- **Scenario details dropped** because the pack has no value, or to respect the density or the 60-word limit: citizen ID (`ac-fill-dev-000075`, `000091`, `000147`, `000213`); e-mail address (`000043`, `000095`, `000039`, `000091`, `000119`, `000139`); card expiry, said to be entered later (`000297`, `000293`); phone (`000115`); names, addresses and device details on `density: single` cards (`000087`, `000107`, `000151`, `000173`, `000177`, `000237`, `000261`); a date-of-birth column (`000193`, `000245`).
- **Pack values restyled to follow `num_fmt` or `casing`:** dotted citizen ID, old ID and tax code (`ac-fill-dev-000047`); dotted or dashed driver's licences (`000165`, `000213`, `000245`), left plain in `000273` against `num_fmt: dotted`; dotted, dashed or spaced insurance numbers (`000107`, `000115`, `000181`, `000091`); lowercased insurance codes, passports, plates and reference codes on `casing: lower` cards (`000067`, `000071`, `000099`, `000157`, `000169`, `000181`, `000205`, `000217`, `000233`, `000261`, `000273`); plate without separators (`000123`); hotline "1900 3747" (`000257`); amounts with "d" where diacritics is none (`000119`, `000139`, `000197`, `000293`) and "835.000 đồng" for 835k (`000281`).
- **Values in a split, masked or partial form:** split across columns under one ref (`ac-fill-dev-000147` driver's licence, `000193` health insurance code); masked (`000157` old ID, `000205` health insurance code, `000213` driver's licence, `000233` passport, `000273` e-mail, `000115` and `000181` social insurance number, `000241` e-mail); partial, a tail except the leading part in `000063` (`000063`, `000131`, `000169`, `000197`, `000205`, `000261`, `000265`, `000273`, `000039`).
- **Invented people:** teller "hằng" (`ac-fill-dev-000099`); officer Lương Quốc Tuấn and his unit (`000123`); doctor Trần Quốc Vinh (`000229`); collection officer Đinh Thị Hoài (`000197`); sender Duyên and recipient Oanh, with the two C05 e-mails (`000273`); HR recipient Thảo (`000091`); support agent Ngân (`000293`). Only Duyên and Oanh carry an identifier.
- **Free-text details written by the model:** HEALTH (`ac-fill-dev-000063` "mổ ruột thừa", `000229` "viêm loét dạ dày", `000181` diagnosis and surgery); CRIMINAL_RECORD (`000185`); FINANCIAL_INFO (`000147` income, `000189` salary, `000197` debt and limit, `000253` taxable income); GENDER (`000059`); AGE 75 by calendar year, 74 by birthday (`000099`).
- **Unusual but fixed by the pack:** a motorbike-style plate on a rental car (`ac-fill-dev-000075`); a domestic Napas card at an overseas hotel (`000083`).
- **Close to a length edge:** none by the validator (no V13). Short records the subagents flag near the 60-word limit: `ac-fill-dev-000185`, `000277`, `000289` (55); `000071`, `000111` (54); `000051`, `000063`, `000161`, `000205`, `000225` (53). The shortest are `000107` (22 words) and `000165`, `000261` (24).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 4 16 Fable20261207 --plan=dataset/fill` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 13 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 13 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 13 files. |
| Notes files | 13 of 13 written. |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 66 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, their batch and a unique id. `persona` is `null` in all 66 raw records. |
| Off-task content in records | None found by a keyword scan of the 66 record texts for plugin, tool, subagent, connector and vendor terms. The texts were not all read; the five warned records were. |

**MCP connectors were on**, as in the pilot (WAVE_PLAN §10.1 step 3 not met). The "MCP Server Instructions" block is in all 13
transcripts, naming Claude Docs, the certified-queries connector, Meetings, `claude-artifacts`, `easel` and `reddit-bridge`.
The `research-superpowers` SessionStart text and the user `CLAUDE.md` text are in none. The subagents used `Read`, `Write` and
the hand-back tool only.

**Order.** WAVE_PLAN §10.4 puts Seed A Waves 8–11 (`fable_081`–`fable_128`) before the Fable fill waves. They are still
pending; F1 was started first on request.

Subagent cost: 23k–51k tokens and 0.7–3.9 minutes per batch (the two one-card batches are the low end).

## Wave F2 — `fable_fill_017`–`fable_fill_029` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 13 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261207 17 29 --plan=dataset/fill`.

**Result: 104 / 104 records pass**, all on the first attempt. No retry round, no record is `NEEDS_RERUN`.
All 13 batches are test, short/medium. Human review is pending.

| Batch | Regime | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---:|---:|---:|---:|---|
| [fable_fill_017](fable_fill_017.json) · [JSONL](fable_fill_017.jsonl) · [Notes](fable_fill_017.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × V23 |
| [fable_fill_018](fable_fill_018.json) · [JSONL](fable_fill_018.jsonl) · [Notes](fable_fill_018.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × PACK |
| [fable_fill_019](fable_fill_019.json) · [JSONL](fable_fill_019.jsonl) · [Notes](fable_fill_019.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × V23 |
| [fable_fill_020](fable_fill_020.json) · [JSONL](fable_fill_020.jsonl) · [Notes](fable_fill_020.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × PACK |
| [fable_fill_021](fable_fill_021.json) · [JSONL](fable_fill_021.jsonl) · [Notes](fable_fill_021.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × PACK |
| [fable_fill_022](fable_fill_022.json) · [JSONL](fable_fill_022.jsonl) · [Notes](fable_fill_022.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_023](fable_fill_023.json) · [JSONL](fable_fill_023.jsonl) · [Notes](fable_fill_023.notes.md) | short/medium | 8 | 8 | 8 | 0 | 5 × PACK (one value on five rows) |
| [fable_fill_024](fable_fill_024.json) · [JSONL](fable_fill_024.jsonl) · [Notes](fable_fill_024.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_025](fable_fill_025.json) · [JSONL](fable_fill_025.jsonl) · [Notes](fable_fill_025.notes.md) | short/medium | 8 | 8 | 8 | 0 | 2 × C05, 2 × PACK |
| [fable_fill_026](fable_fill_026.json) · [JSONL](fable_fill_026.jsonl) · [Notes](fable_fill_026.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_027](fable_fill_027.json) · [JSONL](fable_fill_027.jsonl) · [Notes](fable_fill_027.notes.md) | short/medium | 8 | 8 | 8 | 0 | 3 × C05, 2 × PACK |
| [fable_fill_028](fable_fill_028.json) · [JSONL](fable_fill_028.jsonl) · [Notes](fable_fill_028.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × PACK, 1 × V10 |
| [fable_fill_029](fable_fill_029.json) · [JSONL](fable_fill_029.jsonl) · [Notes](fable_fill_029.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| **Total** | | **104** | **104** | **104** | **0** | **5 × C05, 13 × PACK, 2 × V23, 1 × V10** |

By length: 53 short, 51 medium. By density: 38 medium, 28 zero, 15 dense, 12 overlapping, 11 single.
The 104 records hold 447 PII spans (77 records have at least one; in `ac-fill-test-000192` the only one is an undisclosed
format example, so 76 have `has_pii`), 396 look-alikes and 45 secret spans.
Span forms: 422 complete, 13 partial, 6 masked, 6 split.

**Combined pass over `fable_fill_001`–`fable_fill_029`: 194 / 194**, no repeated id, and **2 new cross-batch `V15`**, both
invented dates of birth (see below). The combined file was built in a scratch folder and is not kept.

### The §10.3 checks, repeated for this wave

| Check | Result |
|---|---|
| Secrets | 32 cards require 44 secret values (`card_expiry` × 9, `password` × 8, `otp` × 7, `pin` × 7, `api_key` × 7, `cvv` × 6). Every one is in the text with the pack's value and its kind. No `C06`, no `V22`. No secret value is inside a PII span or a `NEG:` span, none stands untagged, and no record has a secret of a kind its card does not ask for. The one repeated secret (the card expiry of `ac-fill-test-000008`) is tagged both times. |
| Identifier-shaped look-alikes | 61 cards ask for 89 look-alikes (22 shaped like NATIONAL_ID, 18 PHONE, 14 CARD_NUMBER, 14 DATE_OF_BIRTH, 8 OLD_NATIONAL_ID, 7 PASSPORT, 6 LICENSE_PLATE; 28 cards ask for two). All 89 pack values are in the text verbatim, with the pack's `NEG:` kind and the asked shape in `confusable_with`; none is tagged as PII. Two stay in capitals on `casing: lower` cards (`23C48588` in `ac-fill-test-000069`, `HH78959367` in `000248`). `C07` on 0 of 61 cards, so nothing was sent back. |
| `ctx_kw: none` | **`V23` on 2 of 18 cards**, the first in the Fable fill (0 of 3 in the pilot, 0 of 15 in F1). Both are a PHONE under a contact label: "Lien he lai qua: 0962 604 634" (`ac-fill-test-000046`) and "Liên hệ: 0379.649.249" (`ac-fill-test-000102`). Both subagents chose the label as one that does not name the identifier type; the validator reads it as a strong keyword. `V23` is a warning, so neither was sent back; they are for the reviewer. On the 18 cards, 35 of 45 structured spans have `ctx: none`, 8 are `weak` and these 2 are `strong`. Across the wave, 60 of 145 disclosed tier B spans (41%) have `ctx: none`; 68 are `strong`, 17 `weak`. 17 of the 61 cards that require a tier B label have `ctx_kw: none` (28%). |
| Dual roles | 2 of 2 tagged: the packs of `ac-fill-test-000099` and `ac-fill-test-000137` say the social insurance number is the citizen ID number, and both records tag it `NATIONAL_ID+SOCIAL_INSURANCE`. No other span carries a `+` label. |

Three spans have `disclosed: false`, all on cards that ask for it (`disclosed_example`): the sample account `0001234567890`
(BANK_ACCOUNT, `ac-fill-test-000055`), the invented customer-code example `PD07000318452` (OTHER_ID, `ac-fill-test-000192`)
and the format example `HS4010123456789` (HEALTH_INSURANCE, `ac-fill-test-000365`).

### C05 audit

Five lines, four values, two records. All are other people's values, not the persona's. Both records are tour-group lists on
`density: dense` cards whose pack holds the persona alone, so the subagent invented the other members.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_fill_025` | `ac-fill-test-000272` | PASSPORT `C6283047` | the invented tour member Trinh Quoc Bao. The persona is Ngô Ánh Loan, whose passport is the pack's |
| `fable_fill_025` | `ac-fill-test-000272` | PASSPORT `E41907356` | the invented tour member Duong Thi Kim Yen |
| `fable_fill_027` | `ac-fill-test-000309` | PASSPORT `C8306417` | the invented tour member Pham Quoc Thinh. The persona is Nguyễn Ánh Diệu, whose passport is the pack's |
| `fable_fill_027` | `ac-fill-test-000309` | PASSPORT `B6194372` (× 2) | the invented tour member Le Thi Kim Oanh. The text never shows this value: it has the partial "B6194" twice (a smudged scan), each a `partial` span with its own ref, normalized to an invented full number. For the reviewer: a partial whose full value exists nowhere |

### PACK, V10

| Batch | Card | Line | Audit |
|---|---|---|---|
| `fable_fill_018` | `ac-fill-test-000060` | PACK: DATE_OF_BIRTH `2007-09-14` not in pack (`1993-02-22`) | An invented day and month for the persona (bé Khuê, born 2007). The pack date is her relative's, who is not named. |
| `fable_fill_020` | `ac-fill-test-000096` | PACK: DATE_OF_BIRTH `1999-03-17` not in pack (`2001-08-25`) | An invented date for the persona (born 1999). The pack date is his brother's, the writer. |
| `fable_fill_021` | `ac-fill-test-000137` | PACK: OTHER_ID `HR-28417` not in pack | An invented employee code for the pack's other person Nguyễn Trọng Thành, who has none. The persona's own code `HR-28363` is the pack's. |
| `fable_fill_023` | `ac-fill-test-000213` | PACK: DATE_OF_BIRTH `1977-03-14` not in pack (`1962-08-25`, `1993-02-22`) × 5 | One invented date for the persona (born 1977), on the five rows of her lab order. The pack dates belong to two other people the record does not use. |
| `fable_fill_025` | `ac-fill-test-000272` | PACK: DATE_OF_BIRTH `1982-11-03`, `1994-08-27` not in pack | The two invented tour members of the C05 audit. |
| `fable_fill_027` | `ac-fill-test-000309` | PACK: DATE_OF_BIRTH `1979-01-15`, `1988-09-23` not in pack | The two invented tour members of the C05 audit. |
| `fable_fill_028` | `ac-fill-test-000342` | PACK: DATE_OF_BIRTH `1988-09-23` not in pack (`1958-12-07`) | An invented date for the persona (born 1988). The pack date is the emergency contact's, not written. |
| `fable_fill_028` | `ac-fill-test-000327` | V10: `density=medium` expects 2–5 pieces, found 6 | Benign. Five pieces (name, date of birth, driver's licence, plate, phone), with the licence counted in two forms (complete, and its last four digits). |

No `V20`, no `V13`, no `V16`. No PACK line is a pack value of the persona written differently, and none was sent back, as for
the invented dates of birth of the pilot and F1.

**Cross-batch `V15`, from the combined pass.** Two invented dates of birth are each used for two people:

| Value | Cards | Note |
|---|---|---|
| `14/03/1979` | `ac-fill-test-000108` (`fable_fill_019`, Lê Văn Thành) and `ac-fill-test-000324` (`fable_fill_028`, Trần Minh Thành) | invented for two personas born in 1979 |
| `23/09/1988` | `ac-fill-test-000309` (`fable_fill_027`, the invented member Pham Quoc Thinh) and `ac-fill-test-000342` (`fable_fill_028`, the persona Đặng Văn Trọng) | |

Neither was sent back (`V15` is logged for review, as the repeated `14/03/1967` of Seed A Wave 6 was). The subagents cannot see
each other's batches, and their invented dates cluster: 14/03 is now on eight Fable birth dates (`ac-fill-test-000108`,
`000213` and `000324` in this wave). In the fill, 23/09 is on four (`000181`, `000309`, `000342`, and `ac-fill-dev-000039`)
and 14/09 on three (`000060`, `000125`, and `ac-fill-dev-000297`); over all Fable seed and fill records they are on five and
seven, a count that does not separate invented dates from pack dates.

Invented values of the persona that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as in the pilot. Every date agrees with the persona's birth year.

| Card | Value | Note |
|---|---|---|
| `ac-fill-test-000031` | DATE_OF_BIRTH `20/06/1985` | |
| `ac-fill-test-000069` | DATE_OF_BIRTH `18/06/1972` | |
| `ac-fill-test-000099` | OTHER_ID `GV20714` | an employee code |
| `ac-fill-test-000108` | DATE_OF_BIRTH `14/03/1979` | one of the two `V15` values |
| `ac-fill-test-000125` | DATE_OF_BIRTH `1963-09-14` | |
| `ac-fill-test-000181` | DATE_OF_BIRTH `23/09/2002` | |
| `ac-fill-test-000204` | DATE_OF_BIRTH `1983` | year only ("sn 1983") |
| `ac-fill-test-000260` | DATE_OF_BIRTH `07/03/1979` | |
| `ac-fill-test-000274` | DATE_OF_BIRTH `17/09/1996` | |
| `ac-fill-test-000324` | DATE_OF_BIRTH `14/03/1979` | the other `V15` value |
| `ac-fill-test-000327` | DATE_OF_BIRTH `17/04/1986` | |

With the four PACK lines above (`000060`, `000096`, `000213`, `000342`), 14 personas of this wave have an invented date of
birth. All are test records.

### Planted name collisions

**2 of 2 kept:** `ac-fill-test-000210` (Trang / "trang web": "e trang nè, nhập sai otp trên trang web") and
`ac-fill-test-000356` (Phú / Phú Quốc: the name "phú" beside "căn villa ở phú quốc").

Collisions the model added itself, each tagged `NEG:name_as_word`: `ac-fill-test-000113` ("ở trang đầu" beside the given name
Trang); `ac-fill-test-000198` ("Trân trọng" above the signature Nguyễn Thị Trân; the subagent flags it as optional);
`ac-fill-test-000204` ("tuyến chính" beside Chính); `ac-fill-test-000286` ("tài khoản" beside the landlord Tài);
`ac-fill-test-000093` ("hoa hồng", commission, on a zero-density card with no name beside it).

### Items for human review (not validator findings)

From the subagents' notes files. All 13 wrote one, with a line for each of the 104 records; none is `none`. The full text is in
`fable_fill_NNN.notes.md`.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-fill-test-000043`, `000113`: the 12-digit number as NATIONAL_ID alone, not `NATIONAL_ID+TAX_CODE`; it is introduced as the card number, and neither pack has a dual-role note.
  - `ac-fill-test-000137`: the dual `NATIONAL_ID+SOCIAL_INSURANCE` tag stands on a log line with no introducing word beside it.
  - `ac-fill-test-000309`: the partial passport, as in the C05 audit. `ac-fill-test-000351`: the social insurance tail as a partial, though its digits are visible inside the complete health insurance code.
  - `ac-fill-test-000046`, `000257`: the hospital of initial registration as `NEG:provider_org`, not ORGANIZATION.
  - JOB_TITLE: "pho giao su" tagged (`ac-fill-test-000090`), "tài xế" tagged (`000245`); "Người xử lý" (`000163`), "ứng tuyển lái xe khách" (`000327`) and the key "kỹ_thuật_viên" (`000348`) left untagged.
  - `ac-fill-test-000295`: "anh chup khuon mat" as BIOMETRIC. `ac-fill-test-000049`: "da ket hon" as one MARITAL_STATUS for both spouses.
  - `ac-fill-test-000365`: height, weight, BMI and "No known drug allergy" untagged; asthma, the inhaler and myopia are HEALTH.
  - VNeID and VssID as `NEG:provider_org` in `ac-fill-test-000099`, `000108` and `000306`, untagged in `000075`.
  - Log timestamps untagged in `ac-fill-test-000137`, `000163`, `000248`, `000280`, `000348`; tagged `NEG:non_dob_date` in `000052`, `000221`, `000239`, `000295`.
  - A masked field tagged `NEG:placeholder` where the pack has no value: the card number in `ac-fill-test-000154`, the printer PIN "****" in `000330` (not `SECRET:pin`; the card does not require one).
  - Employer, shop or school as ORGANIZATION without a ref: `ac-fill-test-000075`, `000102` (pack), `000043`, `000289`, `000365` (invented).
  - Only the first of several repeats tagged: the blanks of `ac-fill-test-000142`, the SPxxx codes of `000333`. The wifi SSID of `000301` is untagged.
- **Scenario bent to the card:** the card's format wins over the scenario's in `ac-fill-test-000116` and `000266` (CSV to JSON), `000137` (CSV to log lines), `000151` and `000195` (log to chat message), `000154` and `000251` (e-mail and error log to a form), `000166` and `000201` (e-mail to chat and Zalo), `000184` (a fee schedule became a support ticket), `000286` (a lease became a short e-mail about it), `000289` (log to a ticket quoting it). A different writer or addressee in `000093` (the candidate's question, not the assistant's answer), `000230` (the client texts her lawyer), `000233` (the owner texts family, not the police notice), `000245` (HR forwards the driver's file), `000263` (an e-mail on the persona's own row, not the list). `000040` uses the child's passport; `000154` and `000166` write the pack passport as the payer's own, not the student's. `000348` calls the IMEI-shaped device id a modem serial, not the scenario's MAC.
- **Scenario details dropped** because the pack has no value, or to respect the density or the length: citizen ID (`ac-fill-test-000031`, `000034`, `000072`, `000075`, `000148`, `000169`, `000274`, `000312`, `000351`, `000359`); phone (`000081`, `000134`, `000245`, `000283`, `000295`); e-mail addresses (`000040`, `000075`, `000163`, `000198`, `000327`); bank account (`000139`, `000266`, `000312`, `000356`); an OTP mentioned without a value (`000242`, `000321`); date of birth (`000245`, `000292`, `000368`); a plate (`000096`, `000128`); names and other details on `density: single` cards (`000008`, `000057`, `000116`, `000166`, `000248`, `000283`, `000339`); pack people left out to stay within `density: medium` (`000049`, `000052`, `000084`, `000090`, `000128`, `000213`, `000263`).
- **Pack values restyled to follow `num_fmt` or `casing`:** dotted, dashed or spaced tax codes, citizen IDs, old IDs and insurance numbers (`ac-fill-test-000034`, `000084`, `000113`, `000169`, `000263`, `000286`, `000292`, `000295`, `000312`, `000342`); spaced or dashed driver's licences (`000075`, `000230`, `000359`); the health insurance code as "gd 4 31 3156412320" (`000096`); lowercased passports, plates and codes on `casing: lower` cards (`000031`, `000052`, `000108`, `000125`, `000166`, `000187`, `000190`, `000204`, `000230`, `000248`, `000266`, `000283`, `000330`, `000368`); plates without separators (`000057`, `000233`); phones (`000102`, `000260`, `000354`); amounts as "d", "dong" or "vnd" (`000046`, `000145`, `000192`). Plates kept in the pack's style whatever `num_fmt` says: `000060`, `000072`, `000230`, `000283`.
- **Values in a split, masked or partial form:** split under one ref (`ac-fill-test-000128` and `000354` plate, `000172` citizen ID); masked (`000072` driver's licence, `000084` social insurance number, `000122` and `000163` card, `000137` bank account, `000263` passport); partial (`000063` phone; `000084` and `000128` citizen ID; `000122`, `000210` and `000321` card; `000169` and `000351` social insurance number; `000286` tax code; `000309` passport; `000327` and `000359` driver's licence).
- **Invented people:** accountant "hạnh" (`ac-fill-test-000043`); sales staff "duy" (`000069`); HR staff "Thao" (`000099`) and "Ngân" (`000324`); referrer "anh Quân" (`000175`); lawyer "khoa" (`000230`); agent "Ngân" (`000242`); school nurse Dinh Thi Kim Oanh (`000365`); the four tour members of `000272` and `000309`. Only the tour members carry an identifier.
- **Free-text details written by the model:** HEALTH (`ac-fill-test-000063` injuries, `000213` one abnormal lab value, `000257` "đau thượng vị", `000365`); FINANCIAL_INFO (`000043` revenue, `000055` balance, `000137` two net salaries, `000266` net pay); AGE (`000175`, `000230`); GENDER and NATIONALITY added (`000172`, `000272`).
- **Unusual but fixed by the pack or the card:** a chip-era passport said to be issued in 2016 (`ac-fill-test-000274`); a motorbike-pattern plate on a coach (`000327`); a licence issue date at which the persona was 15 (`000359`); teencode from a 54-year-old (`000166`).
- **Close to a length edge:** none by the validator (no V13). Short records the subagents flag near the 60-word limit: `ac-fill-test-000145` (56); `000148`, `000286` (55); `000184`, `000198`, `000254`, `000277`, `000303` (54). `000192` is about 179 words against the medium limit of 200. `000330` has 25 words on a 10–25 note.

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 17 29 Fable20261207 --plan=dataset/fill` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 13 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 13 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 13 files. |
| Notes files | 13 of 13 written. |
| Files touched | Each subagent read its own batch file only, and wrote its `.json` and `.notes.md`. `fable_fill_021` wrote both files twice before handing back. |
| Reply | 11 of 13 replied with the confirmation line only. `fable_fill_020` and `fable_fill_026` added remarks after it (that no validator was run, and which records they thought might trip one); none did. |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 104 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, their batch and a unique id. `persona` is `null` in all 104 raw records. |
| Off-task content in records | None found by a keyword scan of the 104 record texts for plugin, tool, subagent, connector, session and vendor terms. The texts were not all read; `ac-fill-test-000309` and `000327` were, and the context of every warned span. |

**MCP connectors were on**, as in the pilot and F1 (WAVE_PLAN §10.1 step 3 not met). The "MCP Server Instructions" block is in
all 13 transcripts. The `research-superpowers` SessionStart text and the user `CLAUDE.md` text are in none. The subagents used
`Read`, `Write` and the hand-back tool only.

**Order.** Seed A Waves 8–11 (`fable_081`–`fable_128`) are still pending; F2 was started first on request, as F1 was.

Subagent cost: 44k–54k tokens and 2.9–4.5 minutes per batch.

## Wave F3 — `fable_fill_030`–`fable_fill_042` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 13 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261207 30 42 --plan=dataset/fill`.

**Result: 50 / 50 records pass**, all on the first attempt. No retry round, no record is `NEEDS_RERUN`.
All 13 batches are test: 5 short/medium (`034` has 2 cards) and 8 long. Human review is pending.

| Batch | Regime | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---:|---:|---:|---:|---|
| [fable_fill_030](fable_fill_030.json) · [JSONL](fable_fill_030.jsonl) · [Notes](fable_fill_030.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_031](fable_fill_031.json) · [JSONL](fable_fill_031.jsonl) · [Notes](fable_fill_031.notes.md) | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_032](fable_fill_032.json) · [JSONL](fable_fill_032.jsonl) · [Notes](fable_fill_032.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × V10 |
| [fable_fill_033](fable_fill_033.json) · [JSONL](fable_fill_033.jsonl) · [Notes](fable_fill_033.notes.md) | short/medium | 8 | 8 | 8 | 0 | 1 × V16 |
| [fable_fill_034](fable_fill_034.json) · [JSONL](fable_fill_034.jsonl) · [Notes](fable_fill_034.notes.md) | medium | 2 | 2 | 2 | 0 | — |
| [fable_fill_035](fable_fill_035.json) · [JSONL](fable_fill_035.jsonl) · [Notes](fable_fill_035.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_036](fable_fill_036.json) · [JSONL](fable_fill_036.jsonl) · [Notes](fable_fill_036.notes.md) | long | 2 | 2 | 2 | 0 | 1 × V10 |
| [fable_fill_037](fable_fill_037.json) · [JSONL](fable_fill_037.jsonl) · [Notes](fable_fill_037.notes.md) | long | 2 | 2 | 2 | 0 | 1 × V10 |
| [fable_fill_038](fable_fill_038.json) · [JSONL](fable_fill_038.jsonl) · [Notes](fable_fill_038.notes.md) | long | 2 | 2 | 2 | 0 | 3 × C05, 1 × V23 |
| [fable_fill_039](fable_fill_039.json) · [JSONL](fable_fill_039.jsonl) · [Notes](fable_fill_039.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_040](fable_fill_040.json) · [JSONL](fable_fill_040.jsonl) · [Notes](fable_fill_040.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_041](fable_fill_041.json) · [JSONL](fable_fill_041.jsonl) · [Notes](fable_fill_041.notes.md) | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_042](fable_fill_042.json) · [JSONL](fable_fill_042.jsonl) · [Notes](fable_fill_042.notes.md) | long | 2 | 2 | 2 | 0 | 1 × C05 |
| **Total** | | **50** | **50** | **50** | **0** | **4 × C05, 3 × V10, 1 × V16, 1 × V23** |

By length: 17 short, 17 medium, 16 long. By density: 17 medium, 11 zero, 8 single, 7 dense, 7 overlapping.
The 50 records hold 283 PII spans (39 records have at least one, and the same 39 have `has_pii`), 242 look-alikes and
15 secret spans. Span forms: 272 complete, 5 partial, 4 masked, 2 split.

**Combined pass over `fable_fill_001`–`fable_fill_042`: 244 / 244**, no repeated id, and **no new cross-batch `V15`** (the
two lines it prints are F2's). The combined file was built in a scratch folder and is not kept.

### The §10.3 checks, repeated for this wave

| Check | Result |
|---|---|
| Secrets | 8 cards require 13 secret values (`otp` × 4, `cvv` × 3, `password` × 3, `card_expiry` × 2, `pin` × 1). Every one is in the text with the pack's value and its kind. No `C06`, no `V22`. One is restyled: the OTP `17117804` of `ac-fill-test-000382` is written "1711 7804", which the prompt allows ("an OTP may be grouped with a space"). No secret value is inside a PII span or a `NEG:` span, none stands untagged, and no record has a secret of a kind its card does not ask for. The two repeated secrets (the OTP of `ac-fill-test-000391`, the PIN of `000227`) are tagged both times. |
| Identifier-shaped look-alikes | 26 cards ask for 37 look-alikes (11 shaped like NATIONAL_ID, 8 PHONE, 6 OLD_NATIONAL_ID, 5 CARD_NUMBER, 5 DATE_OF_BIRTH, 2 LICENSE_PLATE; 11 cards ask for two). All 37 pack values are in the text verbatim, with the pack's `NEG:` kind and the asked shape in `confusable_with`; none is tagged as PII. `C07` on 0 of 26 cards, so nothing was sent back. |
| `ctx_kw: none` | **`V23` on 1 of 11 cards**: "Vướng mắc liên hệ chị Diệu, 0367.418.925" in `ac-fill-test-000178`, a PHONE under the same contact word as the two F2 lines. Here the phone is an invented HR officer's (see the C05 audit); every pack value of the record stands bare. `V23` is a warning, so it was not sent back; it is for the reviewer. On the 11 cards, 33 of 44 structured spans have `ctx: none`, 10 are `weak` and this 1 is `strong`. Across the wave, 41 of 125 disclosed tier B spans (33%) have `ctx: none`; 69 are `strong`, 15 `weak`. 11 of the 37 cards that require a tier B label have `ctx_kw: none` (30%). |
| Dual roles | 3 of 3 tagged: the packs of `ac-fill-test-000380` and `ac-fill-test-000436` say the social insurance number is the citizen ID number, and the pack of `ac-fill-test-000400` says the personal tax code is; the records tag them `NATIONAL_ID+SOCIAL_INSURANCE` (× 2) and `NATIONAL_ID+TAX_CODE`. No other span carries a `+` label. `ac-fill-test-000178` has a separate 10-digit social insurance code in its pack and, rightly, no dual tag. |

No span has `disclosed: false`, and no card of the wave asks for one (`disclosed_example`).

### C05 audit

Four lines, four values, three records. All are invented values of invented people, not the persona's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_fill_038` | `ac-fill-test-000157` | EMAIL `ngan.ltk@vpbank.com.vn` | the invented bank teller Ngân, who writes the e-mail. The persona is the customer Vivek Rao, whose e-mail is the pack's |
| `fable_fill_038` | `ac-fill-test-000157` | EMAIL `hanh.dtm@vpbank.com.vn` | the invented back-office colleague Hạnh, the addressee |
| `fable_fill_038` | `ac-fill-test-000178` | PHONE `+84367418925` | the invented HR officer Lương Thị Ngọc Diệu, who drew up the report. The persona is Đàm Hồng Thư; the pack's only phone is her employer's, which the record does not use |
| `fable_fill_042` | `ac-fill-test-000377` | EMAIL `vinhlq.ccv@gmail.com` | the invented notary Lê Quang Vĩnh, who writes the e-mail. The persona is the deceased account holder Nguyễn Thị Trúc, whose e-mail is the pack's |

For the reviewer: the two staff addresses of `ac-fill-test-000157` are invented mailboxes on a real bank's domain
(`vpbank.com.vn`). The subagent's note says the bank is not named in the body, but the two headers name it.

### V10, V16

| Batch | Card | Line | Audit |
|---|---|---|---|
| `fable_fill_032` | `ac-fill-test-000438` | V10: `density=medium` expects 2–5 pieces, found 6 | Benign. Four pieces (name, student ID, date of birth, health insurance code), with the name and the student ID each counted in two forms (masked in the ticket header, complete in the body). |
| `fable_fill_036` | `ac-fill-test-000066` | V10: found 6 | Benign. Five pieces (name, date of birth, phone, driver's licence, plate), with the name counted twice: unaccented capitals in box A1, accented capitals in the signature. |
| `fable_fill_037` | `ac-fill-test-000087` | V10: found 6 | Benign. Four pieces (the patient Lê Thị Lan, her son Phát, her health insurance code, her date of birth), with her name counted in several spellings ("lê thị lan", "Lê Thị Lan", "Lan"). |
| `fable_fill_033` | `ac-fill-test-000470` | V16: `code_switch=heavy` but very few English carrier words (en=2, vi=8) | For the reviewer. A short two-row CSV whose only carrier text is the header and the NOTE column: "old scan only CMND 9 số - pending map sang CCCD", "đã verify - waiting khách confirm CCCD". The mix is heavy where there is prose; there is little prose. |

No `PACK` line in this wave, and no `V13` or `V20`.

Invented values of the persona that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as in the pilot. Each date agrees with the persona's birth year.

| Card | Value | Note |
|---|---|---|
| `ac-fill-test-000066` | DATE_OF_BIRTH `17/09/2001` | |
| `ac-fill-test-000436` | DATE_OF_BIRTH `1999` | year only |
| `ac-fill-test-000436` | OTHER_ID `KT-02718` | an employee code |
| `ac-fill-test-000438` | DATE_OF_BIRTH `17/09/2005` | |

Three personas of this wave have an invented date of birth, against 14 in F2. The invented dates still cluster: 17/09 is now
on three Fable fill birth dates (`ac-fill-test-000274` in F2, and the two above). They are different years, so `V15` does
not see them.

### Planted name collisions

**2 of 3 kept:** `ac-fill-test-000391` (Trang / "trang web": "Chị Trang tải lại trang web", tagged at both mentions) and
`ac-fill-test-000400` (Trang / "trang web": "thiết kế trang web").

**1 lost to its card, not to the model:** `ac-fill-test-000388` (Phú / Phú Quốc). The card is `density: single` with
TAX_CODE as its one label, so the persona is not named; "phú quốc" is in the text as `NEG:place_name`.

A collision the model added itself, tagged `NEG:name_as_word`: `ac-fill-test-000418` ("ngày mai" beside the given name Mai).

### Items for human review (not validator findings)

From the subagents' notes files. All 13 wrote one, with a line for each of the 50 records; none is `none`. The full text is in
`fable_fill_NNN.notes.md`.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-fill-test-000380`: the dual `NATIONAL_ID+SOCIAL_INSURANCE` tag stands on a bare number; only "chot so bao hiem" earlier in the message gives the role.
  - `ac-fill-test-000430`: the requester block lists the persona's own health insurance code, not her late mother's.
  - `ac-fill-test-000438`, `000087`: a partial and a masked health insurance code normalized to the pack value with its letters.
  - `ac-fill-test-000488`: "GVCN" tagged JOB_TITLE, "hs" left untagged; the masked classmate "Kh***" is a PERSON with no normalized value.
  - `ac-fill-test-000269`: "bác sĩ" before the name Lâm tagged JOB_TITLE at both mentions; two vaguer complaints left untagged as HEALTH.
  - `ac-fill-test-000397`: "vượt đèn đỏ" not tagged CRIMINAL_RECORD (an administrative traffic violation).
  - `ac-fill-test-000482` (an unpaid utility bill) and `000436` (a returned advance) as `NEG:amount`, not FINANCIAL_INFO; "nhà đất" in the estate of `000377` untagged.
  - `ac-fill-test-000157`: "rao vivek", the reversed order on the contract, tagged PERSON as a variant of the persona's name.
  - JOB_TITLE left untagged: the vacancy "Lái xe khách" (`ac-fill-test-000066`), "trưởng ban" and "kỹ thuật viên" with no named person (`000207`), "nguoi dai dien theo phap luat" (`000385`), "guest lecture contract" (`000406`).
  - Employer or school as ORGANIZATION without a ref: `ac-fill-test-000385`, `000157`, `000178`, `000488`.
  - The hospital of initial registration as `NEG:provider_org` (`ac-fill-test-000087`, `000269`). Left untagged: VssID (`000087`), "Bo Cong an" (`000131`), hdbank (`000459`), "Cổng Dịch vụ công" (`000236`).
  - Log timestamps: only the date part tagged `NEG:non_dob_date` in `ac-fill-test-000427`, `000450` (all six) and `000485`.
  - `ac-fill-test-000227`: the printer logins "ketoan", "kinhdoanh" and the wifi SSID untagged (department names, not a person's handle).
  - `ac-fill-test-000345`: every fee tagged `NEG:amount`, the thresholds and percentages untagged; the internal service codes are invented and tagged `NEG:product_code`.
  - `ac-fill-test-000298`: "Mr./Ms." not GENDER. `ac-fill-test-000315`: "tiếng Hàn" not NATIONALITY.
- **Scenario bent to the card:** the card's format wins over the scenario's in `ac-fill-test-000380` and `000436` (e-mail to chat), `000388` (e-mail to ticket), `000430` (e-mail to a request letter), `000476` (a mail became a user message with the draft pasted in), `000485` (log to one JSON event). Shortened to fit the length: `000433` (a price table became one fee line), `000456` (a schedule and price notice became a one-line reply). `000315` is the assistant's confirmation before translating, not the translation. `000157` is written by a teller about the persona, not by him. `000450` logs an OTP although the scenario says no user data, because the card requires one. `000409` gives the persona the scenario's job, not the pack's default. `000236` makes the pack amount the price of a lot of 30 units.
- **Scenario details dropped** because the pack has no value, or to respect the density: citizen ID (`ac-fill-test-000412`, `000441`, `000470`, `000131`); bank account (`000380`, `000388`, `000406`, `000441`, `000459`, `000473`); an OTP, expiry date or PIN mentioned without a value (`000424`, `000462`); a device code (`000005`); balances (`000298`); names and other details on `density: single` cards (`000380`, `000388`, `000406`, `000427`, `000444`, `000473`, `000131`, `000315`); pack people or values left out to stay within the density (`000397`, `000430`, `000476`, `000066`, `000078`, `000298`).
- **Density above the card's:** `ac-fill-test-000377` is `overlapping` and has about ten pieces by the subagent's count (two citizen IDs, an old ID, three e-mails, three people, a balance); the five required labels, the recipient and the writer did not fit in five. No V10 line.
- **Pack values restyled to follow `num_fmt` or `casing`:** dotted, dashed or spaced citizen IDs, old IDs, tax codes, insurance numbers and accounts (`ac-fill-test-000380`, `000400`, `000403`, `000409`, `000436`, `000441`, `000453`, `000470`, `000178`, `000298`); spaced health insurance codes (`000430`, `000269`); a grouped driver's licence (`000397`); phones (`000418`, `000005`, `000066`, `000269`); lowercased passports, codes and look-alikes on `casing: lower` cards (`000403`, `000427`, `000438`, `000453`, `000459`, `000485`, `000005`, `000078`, `000157`, `000227`, `000345`). The password of `000005` keeps its capital on a `casing: lower` card, since secrets are exact. The plate of `000397` stays in the pack's style.
- **Values in a split, masked or partial form:** split (`ac-fill-test-000403` card number, 6 leading and 10 trailing digits); masked (`000438` name and student ID, `000488` a classmate's name, `000087` health insurance code); partial (`000382` card, `000438` and `000087` health insurance code, `000453` citizen ID, `000066` driver's licence).
- **Invented people:** HR staff "Thảo" (`ac-fill-test-000436`); the teacher "co Hanh" and the classmate "Kh***" (`000488`); the tellers Ngân and Hạnh and the HR contact "diep" (`000157`); the HR officer Lương Thị Ngọc Diệu and the approver Tạ Quốc Vinh (`000178`); the receptionist Ngân and the doctor Lâm (`000269`); the notary Lê Quang Vĩnh (`000377`). Only the four values of the C05 audit are identifiers.
- **Free-text details written by the model:** HEALTH (`ac-fill-test-000476` "lo âu kéo dài", `000269` symptoms); SEXUAL_ORIENTATION (`000476`, `000488`); FINANCIAL_INFO (`000400` "186 triệu", `000157` a salary, `000377` a savings balance); AGE (`000269`, `000488`); invented job titles (`000436`, `000476`, `000157`, `000178`, `000269`).
- **Unusual but fixed by the pack or the card:** an SV-prefixed (student) health insurance code on a household scenario (`ac-fill-test-000438`); a class D licence for someone born in 2001 (`000066`); a dotted citizen ID (`000436`).
- **Close to a length edge:** none by the validator (no V13). **`ac-fill-test-000037` has 637 words, over the long limit of 600** and inside the validator's 15% tolerance (690); for the reviewer. `000345` has 522. Short records the subagents flag near the 60-word limit: `ac-fill-test-000421` (56); `000424` (54); `000382`, `000438`, `000453`, `000470`, `000482` (53); `000388`, `000441` (52); `000462` (51). Medium records near 200: `000473` (183), `000397` (176), `000488` (173). On a 10–25 word note: `000374` (25), `000456` (24), `000433` (21).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 30 42 Fable20261207 --plan=dataset/fill` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 13 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 13 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 13 files. |
| Notes files | 13 of 13 written. |
| Files touched | Each subagent read its own batch file only, and wrote its `.json` and `.notes.md` once each. |
| Reply | 13 of 13 replied with the confirmation line only. |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 50 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, their batch and a unique id. `persona` is `null` in all 50 raw records. |
| Off-task content in records | None found by a keyword scan of the 50 record texts for plugin, tool, subagent, connector, session and vendor terms; the one hit is an ordinary word ("from last session", `ac-fill-test-000406`). The texts were not all read; `ac-fill-test-000382` and `000470` were, and the context of every warned span. |

**MCP connectors were on**, as in the pilot, F1 and F2 (WAVE_PLAN §10.1 step 3 not met). The "MCP Server Instructions" block
is in all 13 transcripts. The `research-superpowers` SessionStart text and the user `CLAUDE.md` text are in none. The subagents
used `Read`, `Write` and the hand-back tool only.

**Order.** Seed A Waves 8–11 (`fable_081`–`fable_128`) are still pending; F3 was started first on request, as F1 and F2 were.

Subagent cost: 28k–52k tokens and 1.4–4.2 minutes per batch.

## Wave F4 — `fable_fill_043`–`fable_fill_055` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 13 concurrent subagents, prompt v3.
Checked with `python3 dataset/tools/wave_check.py check Fable20261207 43 55 --plan=dataset/fill`.

**Result: 56 / 56 records pass**, all on the first attempt. No retry round, no record is `NEEDS_RERUN`.
`043`–`045` are test (long, 5 cards) and `046`–`055` are test_ood (6 short/medium batches, 4 long; 51 cards). This wave
completes the Fable fill: 300 / 300 over `fable_fill_001`–`055` (dev 74, test 167, test_ood 59). Human review is pending.

| Batch | Split | Regime | Cards | First pass | Final | Retry rounds | Warnings |
|---|---|---|---:|---:|---:|---:|---|
| [fable_fill_043](fable_fill_043.json) · [JSONL](fable_fill_043.jsonl) · [Notes](fable_fill_043.notes.md) | test | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_044](fable_fill_044.json) · [JSONL](fable_fill_044.jsonl) · [Notes](fable_fill_044.notes.md) | test | long | 2 | 2 | 2 | 0 | — |
| [fable_fill_045](fable_fill_045.json) · [JSONL](fable_fill_045.jsonl) · [Notes](fable_fill_045.notes.md) | test | long | 1 | 1 | 1 | 0 | 1 × V10 |
| [fable_fill_046](fable_fill_046.json) · [JSONL](fable_fill_046.jsonl) · [Notes](fable_fill_046.notes.md) | test_ood | short/medium | 8 | 8 | 8 | 0 | — |
| [fable_fill_047](fable_fill_047.json) · [JSONL](fable_fill_047.jsonl) · [Notes](fable_fill_047.notes.md) | test_ood | short/medium | 8 | 8 | 8 | 0 | 1 × C05, 1 × V20 |
| [fable_fill_048](fable_fill_048.json) · [JSONL](fable_fill_048.jsonl) · [Notes](fable_fill_048.notes.md) | test_ood | short/medium | 8 | 8 | 8 | 0 | 2 × PACK |
| [fable_fill_049](fable_fill_049.json) · [JSONL](fable_fill_049.jsonl) · [Notes](fable_fill_049.notes.md) | test_ood | short/medium | 8 | 8 | 8 | 0 | 1 × C05 |
| [fable_fill_050](fable_fill_050.json) · [JSONL](fable_fill_050.jsonl) · [Notes](fable_fill_050.notes.md) | test_ood | short/medium | 8 | 8 | 8 | 0 | 1 × V10 |
| [fable_fill_051](fable_fill_051.json) · [JSONL](fable_fill_051.jsonl) · [Notes](fable_fill_051.notes.md) | test_ood | short/medium | 4 | 4 | 4 | 0 | 1 × PACK, 1 × V10 |
| [fable_fill_052](fable_fill_052.json) · [JSONL](fable_fill_052.jsonl) · [Notes](fable_fill_052.notes.md) | test_ood | long | 2 | 2 | 2 | 0 | 1 × V10 |
| [fable_fill_053](fable_fill_053.json) · [JSONL](fable_fill_053.jsonl) · [Notes](fable_fill_053.notes.md) | test_ood | long | 2 | 2 | 2 | 0 | 1 × PACK |
| [fable_fill_054](fable_fill_054.json) · [JSONL](fable_fill_054.jsonl) · [Notes](fable_fill_054.notes.md) | test_ood | long | 2 | 2 | 2 | 0 | 1 × V10 |
| [fable_fill_055](fable_fill_055.json) · [JSONL](fable_fill_055.jsonl) · [Notes](fable_fill_055.notes.md) | test_ood | long | 1 | 1 | 1 | 0 | — |
| **Total** | | | **56** | **56** | **56** | **0** | **2 × C05, 4 × PACK, 5 × V10, 1 × V20** |

By length: 23 short, 21 medium, 12 long. By density: 20 medium, 16 zero, 8 dense, 6 overlapping, 6 single.
The 56 records hold 320 PII spans, 298 look-alikes and 11 secret spans. 44 records have at least one span and 40 have
`has_pii`; the other 4 (`ac-fill-test-000415`, `ac-fill-testood-000063`, `000126`, `000134`) are zero-density cards whose
only spans are `disclosed: false` format examples. Span forms: 299 complete, 13 obfuscated, 3 masked, 3 partial, 2 split.

**Combined pass over `fable_fill_001`–`fable_fill_055`: 300 / 300**, no repeated id, and **1 new cross-batch `V15`**, by
plan: the phone `+84367106257` belongs to Phan Thịnh (`p-00700`), who is the persona of `ac-fill-test-000269` (F3,
`fable_fill_040`) and a table row in `ac-fill-testood-000091` (`fable_fill_048`), where he comes from that card's pack
(`OTHER_PEOPLE`) with his own phone. One person in two cards, not an invented value; one card is test and the other
test_ood. The other two `V15` lines are F2's. The combined pass prints 10 V10, 3 V15, 3 V16, 1 V20 and 3 V23 in all. The
combined file was built in a scratch folder and is not kept.

### The §10.3 checks, repeated for this wave

| Check | Result |
|---|---|
| Secrets | 8 cards require 10 secret values (`otp` × 8, `cvv` × 1, `card_expiry` × 1). Every one is in the text with the pack's value and its kind, none restyled. No `C06`, no `V22`. No secret value is inside a PII span or a `NEG:` span, none stands untagged, and no record has a secret of a kind its card does not ask for. The one repeated secret (the OTP of `ac-fill-testood-000100`) is tagged both times. |
| Identifier-shaped look-alikes | 30 cards ask for 46 look-alikes (13 shaped like NATIONAL_ID, 8 DATE_OF_BIRTH, 8 PHONE, 7 PASSPORT, 5 CARD_NUMBER, 4 OLD_NATIONAL_ID, 1 LICENSE_PLATE; 16 cards ask for two). All 46 pack values are in the text verbatim, with the pack's `NEG:` kind and the asked shape in `confusable_with`; none is tagged as PII. `C07` on 0 of 30 cards, so nothing was sent back. Four PASSPORT-shaped codes keep their capitals on `casing: lower` cards (`ac-fill-testood-000043`, `000063`, `000094`, `000106`), since the pack asks for the exact value. |
| `ctx_kw: none` | **`V23` on 0 of 10 cards.** On the 10 cards, 31 of 41 structured spans have `ctx: none` and 10 are `weak` (soft introducers such as "giấy 9 số", "giay to cu cua bo em", "số cũ ghi tại thẻ", "Shipper đến cứ gọi"); none is `strong`. Across the wave, 47 of 122 disclosed tier B spans (39%) have `ctx: none`; 53 are `strong`, 22 `weak`. 9 of the 34 cards that require a tier B label have `ctx_kw: none` (26%). |
| Dual roles | 1 of 1 tagged: the pack of `ac-fill-testood-000028` says the personal tax code is the citizen ID number, and the record tags the number `NATIONAL_ID+TAX_CODE`. Its second mention, the same number as misread by a scan ("O42l74702869", form obfuscated), carries NATIONAL_ID only; for the reviewer. No other span carries a `+` label. |
| `disclosed: false` | 8 cards ask for a format example (`disclosed_example`), the first in a Fable fill wave. All 8 records have one: 10 spans (6 PHONE, 2 OTHER_ID, 1 DEVICE_ID, 1 PERSON "Nguyễn Văn A"). No record has one without its card asking. The sample phones repeat: `0912.345.678` or `0912 345 678` in `ac-fill-test-000415`, `ac-fill-testood-000126` and `000134`. |

### C05 audit

Two lines, two values, two records. Both are invented phones of other people, not the persona's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_fill_047` | `ac-fill-testood-000060` | PHONE `+84886472915` | the invented handling officer Trần Quốc Huy, named on the traffic notice ("lien he cb Tran Quoc Huy, alo so nay 0886.472.915"). The persona is the driver Phạm Thu Như; her pack has no phone |
| `fable_fill_049` | `ac-fill-testood-000108` | PHONE `+84968214735` | the persona's mother, under "Contact phone (mother)". She is in the pack (Vũ Thị Thư, unnamed in the text) without a phone. The card asks for an obfuscated form and the pack has no identifier to carry it, so the subagent invented this one and wrote it "o9682l4735" |

### PACK, V10, V20

| Batch | Card | Line | Audit |
|---|---|---|---|
| `fable_fill_048` | `ac-fill-testood-000088` | PACK: DATE_OF_BIRTH `1945-02-14` not in pack (`1971-06-08`) | An invented date of birth of the persona, Trần Phát; it agrees with his birth year. The pack's date is his son's, and the record uses it for the son. For the reviewer, as in the pilot. |
| `fable_fill_048` | `ac-fill-testood-000094` | PACK: OTHER_ID `bn95820467` not in pack | An invented patient code on the row of Ngô Thị Hà, another person from the pack, which gives her a health insurance code but no patient code. Not the persona's. |
| `fable_fill_051` | `ac-fill-testood-000163` | PACK: DATE_OF_BIRTH `1990-09-14` not in pack (`1970-01-03`) | An invented date of birth of the persona, Lê Thị Nga; it agrees with her birth year. The pack's date is Dương Đức Hải's, and the record does not use it. For the reviewer. |
| `fable_fill_053` | `ac-fill-testood-000051` | PACK: DATE_OF_BIRTH `1997` not in pack (`1985-10-09`) | The persona's birth year alone ("sn 1997"), Vũ Xuân Khánh. The pack's date is the other driver's, written "9/10/85" for him. |
| `fable_fill_045` | `ac-fill-test-000479` | V10: `density=medium` expects 2–5 pieces, found 6 | Benign. Four pieces (name, phone, address, Facebook nick), with the phone counted in two forms (complete, masked) and the address in two spellings (the raw row and the normalized row). |
| `fable_fill_050` | `ac-fill-testood-000137` | V10: found 6 | Benign. Five pieces (name, date of birth, ethnicity, marital status, political view), with the name counted twice: complete, and masked on the signature line. |
| `fable_fill_051` | `ac-fill-testood-000169` | V10: found 6 | Benign. Five pieces (the persona, his date of birth, his old ID, his son, the son's citizen ID), with the son's ID counted in two forms (complete, last four digits). |
| `fable_fill_052` | `ac-fill-testood-000031` | V10: found 6 | Benign. Five pieces (name, phone, driver's licence, plate, GPS position), with the plate counted in two forms: split across two form lines, and complete. The two forms also get different normalized values (`76-Z5 327.12` on the split spans, `76Z532712` on the complete one), which is the converter's doing. |
| `fable_fill_054` | `ac-fill-testood-000100` | V10: found 7 | Benign. Five pieces (the persona, the invented staff member Thảo, phone, citizen ID, "video khuôn mặt"), with the phone counted in two forms (complete, spelled out in words) and the ID in two (last four digits, complete). |
| `fable_fill_047` | `ac-fill-testood-000060` | V20: no PHONE has a viettel prefix, the persona's carrier | Benign. The only phone is the invented officer's (the C05 line above); the persona's pack has no phone. |

No `V13`, `V16` or `V23` line in this wave.

Invented values of the persona that raised no line, because the pack has no value of that label.
Reviewer: accept or ask for a rerun, as in the pilot.

| Card | Value | Note |
|---|---|---|
| `ac-fill-test-000467` | USERNAME `chebacvinh_phutho` | a shop handle that contains the persona's name |
| `ac-fill-test-000467` | AGE `68` | from the birth year 1958 |
| `ac-fill-test-000479` | USERNAME `hoatruong.hue65` | a Facebook nick that contains the persona's name |
| `ac-fill-testood-000060` | AGE `29` | from the birth year 1997 |
| `ac-fill-testood-000166` | DEVICE_ID `2104718365` | an electricity meter serial |
| `ac-fill-testood-000031` | LOCATION `20.4512, 106.3378` | GPS position of the accident |

The pack tells the model to write the BIOMETRIC of `ac-fill-testood-000086` (a face-template code, `fv-7c19e4a2b6d0`) and
the two LOCATION values of `000051` itself.

Two personas of this wave have an invented full date of birth (14/02/1945, 14/09/1990), against 3 in F3. Day 14 is on at
least four invented Fable dates now (14/03/1967 in Seed A, 14/03/1979 in F2, and these two). The years differ, so `V15` does
not see them.

### Planted name collisions

**8 of 8 kept**, none lost its word:

- `ac-fill-test-000479` (Hoa / "hoa hồng": the table column "Hoa hong CTV", tagged `NEG:name_as_word` at all five mentions)
- `ac-fill-testood-000043` (Hòa / Khánh Hòa: "a o khanh hoa ne")
- `ac-fill-testood-000111` (Bảo / "bảo hiểm": "chú đang tham gia bảo hiểm nhân thọ", tagged `NEG:name_as_word`)
- `ac-fill-testood-000157` (Hải / Hải Phòng: "em Hải thuê nhà bên Hải Phòng")
- `ac-fill-testood-000163` and `000131` (Nga / "nước Nga": only "nga" is tagged `NEG:place_name`)
- `ac-fill-testood-000031` (Thái / Thái Bình: "anh Thai" in an office note beside "Thai Binh")
- `ac-fill-testood-000083` (An / An Giang: "tôi là Mai Văn An ở An Giang")

### Items for human review (not validator findings)

From the subagents' notes files. All 13 wrote one, with a line for each of the 56 records; none is `none`. The full text is in
`fable_fill_NNN.notes.md`.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-fill-testood-000040`: the conviction and "đã được xóa án tích" are two CRIMINAL_RECORD spans; the second states that the record is expunged. `ac-fill-testood-000108`: the sentence is tagged, "committed no further offence" and the petition title are not.
  - `ac-fill-testood-000028` and `000100`: "video khuôn mặt" tagged BIOMETRIC (a step of the identity check, not a stored template).
  - `ac-fill-test-000479`: the masked phone in the assistant's advice ("ghi 0558 *** 900") is tagged `disclosed: true`, though it reads like a format example; the raw row's regrouped phone and abbreviated address are both tagged complete.
  - `ac-fill-testood-000060`: the officer's phone has owner person, not org. `ac-fill-testood-000068`: the class "11A6" untagged, the school as ORGANIZATION, the dodge spelling "0anh" as an obfuscated PERSON.
  - `ac-fill-test-000467`: the old and the new address are two complete ADDRESS spans. `ac-fill-test-000447`: "Tay Ho Tay" and "Ha Noi" are two `NEG:place_name` spans; the building name is untagged.
  - Amounts as `NEG:amount`, not FINANCIAL_INFO: the one-off insurance payout of `ac-fill-testood-000088` (the card requires the look-alike), the electricity bill of `000166`, a single transfer in `000100`, the commission in `ac-fill-test-000479`.
  - HEALTH: "tray tay" tagged (`ac-fill-testood-000043`); giving birth not tagged (`000045`); "nam vien 4 ngay" and a clean "khong bi thuong" not tagged (`000051`, `000031`).
  - MARITAL_STATUS: "da ket hon" for both spouses while the divorce is pending (`ac-fill-testood-000077`); "vo" as a relation word, untagged (`000151`). "Tôn giáo: Không" untagged (`000137`).
  - `ac-fill-testood-000031`: the GPS coordinates are LOCATION; "tren QL10, doan qua Thai Binh" is left as a general place.
  - `ac-fill-testood-000097`: the blank dotted fields are untagged, where `000057` and `000005` tag theirs `NEG:placeholder`.
  - Seed or test data tagged `disclosed: true` because the values are the pack's: `ac-fill-testood-000120`, `000146`.
  - Left untagged: "Visa" and "My Viettel" (`ac-fill-test-000394`), invented procedure type codes (`ac-fill-testood-000106`), the timezone string (`000154`), the form number "02/HDTN" (`000005`).
  - JOB_TITLE "Giám đốc" from the scenario's role, not the pack's default occupation: `ac-fill-testood-000048`, `000103`.
- **Scenario bent to the card:** the card's format wins over the scenario's in `ac-fill-testood-000080` (e-mail to four Zalo lines), `000123` (a signed report became a chat message about it), `000094` and `000063` (a log became a code snippet), `000114` (JSON became a Python dict), `000060` (a pasted notice retyped in teencode). `ac-fill-testood-000086` writes the pack DEVICE_ID as the resident's phone IMEI, not the camera's code. `ac-fill-test-000415` makes the pack amount the price of a carton of ten. `ac-fill-testood-000045` uses the child's date of birth, not the mother's. `000146` replaces the apartment code with a service plan code.
- **Scenario details dropped** because the pack has no value, or to respect the density: citizen ID or passport (`ac-fill-testood-000048`, `000088`, `000091`, `000120`, `000140`, `000163`); bank account (`000028`, `000066`); plate or licence (`000037`, `000123`); e-mail (`000091`, `000131`, `000163`; a placeholder in `000146`); address (`000048`, `000074`); names and other details on `density: single` cards (`000037`, `000097`, `000111`, `000120`, `000151`, `000083`); pack people or values left out to stay within the density (`000045`, `000074`, `000077`, `000123`, `000166`, `000169`, `000131`).
- **Pack values restyled to follow `num_fmt` or `casing`:** dotted tax codes, IDs, accounts and cards (`ac-fill-testood-000048`, `000077`, `000103`, `000117`); spaced or dashed IDs, insurance numbers and accounts (`000088`, `000120`, `000146`, `000151`, `000169`); a dotted and a dashed driver's licence (`000031`, `000043`); compact plates (`000051`); phones (`ac-fill-test-000394`, `000467`, `ac-fill-testood-000146`, `000131`); lowercased codes and look-alikes on `casing: lower` cards (`ac-fill-testood-000034`, `000043`, `000063`, `000066`, `000094`, `000106`, `000114`, `000146`, `000154`). Look-alike amounts and dates rewritten: "400.000 dong" (`ac-fill-test-000447`), "840.000d" (`000479`), "530.000d" (`ac-fill-testood-000066`), `2026-12-08` for 08/12/2026 (`000134`), and **"679k" written "679.000 đồng"** in the contract template of `ac-fill-testood-000005`.
- **Values in an obfuscated, masked, partial or split form:** obfuscated by a scan or a typo, O for 0 and l for 1 (`ac-fill-testood-000028` citizen ID, `000060` licence, `000080` account, `000088` insurance number, `000108` phone); e-mails spelled out with "a còng", "(at)" or "[dot]" (`000040`, `000045`, `000077`, `000140`); phones spelled out in words (`000157`, `000100`); the name "0anh" (`000068`). Masked: `ac-fill-test-000479` phone, `ac-fill-testood-000137` name, `000051` licence. Partial: `000066` old ID ("489"), `000169` and `000100` citizen ID (last four digits). Split: the plate of `000031`.
- **Invented people:** the support agent Thảo (`ac-fill-test-000467`); the officer Trần Quốc Huy (`ac-fill-testood-000060`); the landlord Thu and the wife Đỗ Thị Ngân (`000157`); the claims officer "diep" (`000051`); the staff member Thảo (`000100`). Only the officer's phone is an identifier.
- **Free-text details written by the model:** CRIMINAL_RECORD (`ac-fill-testood-000040`, `000108`); HEALTH (`000066` a cause of death, `000114` an HbA1c value, `000051` injuries); SEXUAL_ORIENTATION (`000068`); FINANCIAL_INFO (`000077` four amounts, `000117` a savings balance); RELIGION (`000097`); ETHNICITY, MARITAL_STATUS and POLITICAL_VIEW (`000137`); invented employer and job (`000157`, `000060`).
- **Real company names** as `NEG:provider_org` beside a persona: Shopee and Techcombank (`ac-fill-testood-000028`), VIB (`ac-fill-test-000394`), MSB and SHB (`ac-fill-testood-000045`, `000080`, `000088`), PVI (`000071`), MoMo (`000100`).
- **`diacritics` with nothing to govern:** `ac-fill-testood-000160` and `000134` are English-only texts with no Vietnamese name.
- **Close to a length edge:** none by the validator (no V13), and no record is over its limit. Short records near the 60-word limit: `ac-fill-testood-000080` (56); `000043`, `000137`, `000143`, `000151` (54); `000034` (53); `000048`, `000094` (52); `000057`, `000086`, `000166` (51). Medium records near 200: `000040` (188), `000068` (176), `000088` (171). The longest long records have 512 (`000005`) and 507 words (`ac-fill-test-000447`). On a 10–25 word note: `000071` (23).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 43 55 Fable20261207 --plan=dataset/fill` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 13 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 13 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 13 files. |
| Notes files | 13 of 13 written. |
| Files touched | Each subagent read its own batch file only, and wrote its `.json` and `.notes.md` once each. |
| Reply | 12 of 13 replied with the confirmation line only. `fable_fill_047` added two lines after it (the notes file's path, and that no validator was run). |
| Item order and provenance | Records follow the `### Item` order of each batch file. All 56 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`, their batch and a unique id. `persona` is `null` in all 56 raw records. |
| Off-task content in records | None found by a keyword scan of the 56 record texts for plugin, tool, subagent, connector, session and vendor terms (no hit). The texts were not all read; `ac-fill-testood-000028`, `000060`, `000094` and `000108` were, and the context of every warned span. |

**MCP connectors were on**, as in the pilot and F1–F3 (WAVE_PLAN §10.1 step 3 not met). The "MCP Server Instructions" block
is in all 13 transcripts. The `research-superpowers` SessionStart text and the user `CLAUDE.md` text are in none. The subagents
used `Read`, `Write` and the hand-back tool only.

**Order.** Seed A Waves 8–11 (`fable_081`–`fable_128`) are still pending; F4 was started first on request, as F1–F3 were.

Subagent cost: 25k–58k tokens and 1.0–4.9 minutes per batch.

## Seed A Wave 8 — `fable_081`–`fable_091` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 11 concurrent subagents,
**prompt v3** (the first Seed A wave under v3; WAVE_PLAN §10.1). `wave_check.py preflight 81 91 Fable20261207`
passed before launch. Checked with `python3 dataset/tools/wave_check.py check Fable20261207 81 91`.

**Result: 22 / 22 records pass, all on the first attempt, 0 retries.** No `NEEDS_RERUN`. All 22 records
are long (332–574 whitespace words; the band is 200–600, no V13). Ten are PII-free (`ac-seed-000862`, `000878`, `000894`, `000898`, `000906`, `000914`, `000918`,
`000936`, `000956`, `000980`). This wave completes the 43 long Seed A batches plus mixed `048`.

A combined pass over `fable_001`–`fable_091` (merged, converted and validated as in WAVE_PLAN §6.5, on
a scratch copy outside the repo) gave **463 / 463 pass** with no fatal line. It shows 6 × V15 and
2 × V16, the same lines as after Wave 7. **Wave 8 adds no cross-batch V15 within Seed A.**

A value check of the wave's 34 structured values against every other generated track (Fable, Neon and
Astra fill; Seed B; Seed C) found three shared values:

- `ac-seed-000760`: plate `55-U8 394.44` and driver's licence `790168746903` of `p-00795`, also in
  `gemini`'s `ac-seed-000333` with the same persona. One person in both seed halves by design (WAVE_PLAN §7).
- `ac-seed-000780`: the invented persona date of birth **14/03/1979** (`p-01574`) is also the invented
  date of birth of `p-00278` (`ac-fill-test-000108`) and `p-00615` (`ac-fill-test-000324`), the V15 pair
  of Fill Wave F2. Fable now uses this date for three personas. Benign under V15 rules (a date of birth
  is not a unique identifier), but a reviewer may want one of them changed.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_081` | 2 | 2 | 2 | 0 | — |
| `fable_082` | 2 | 2 | 2 | 0 | 1 × C05 |
| `fable_083` | 2 | 2 | 2 | 0 | — |
| `fable_084` | 2 | 2 | 2 | 0 | — |
| `fable_085` | 2 | 2 | 2 | 0 | — |
| `fable_086` | 2 | 2 | 2 | 0 | — |
| `fable_087` | 2 | 2 | 2 | 0 | 4 × C05 (2 values, each counted twice), 1 × V23 |
| `fable_088` | 2 | 2 | 2 | 0 | — |
| `fable_089` | 2 | 2 | 2 | 0 | — |
| `fable_090` | 2 | 2 | 2 | 0 | — |
| `fable_091` | 2 | 2 | 2 | 0 | — |
| **Total** | **22** | **22** | **22** | **0** | **5 × C05 (3 distinct values), 1 × V23; no PACK, V10, V16 or V20** |

### C05 audit

No C05 is a defect. `convert` rejected nothing. All three values belong to invented staff; **none is an
extra identifier for the persona**.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_082` | `ac-seed-000774` | PHONE `0978.316.542` | the invented receiving officer đỗ minh quân. The pack has no PHONE for the persona, and the form says "không cung cấp" |
| `fable_087` | `ac-seed-000902` | EMAIL `nhan.vothanh@viettel.com.vn` | the invented counter clerk Vo Thanh Nhan (From header and signature). **An invented mailbox on a real carrier's domain**, as in F3. For the reviewer |
| `fable_087` | `ac-seed-000902` | PHONE `+84 968 407 152` | the same clerk ("reach me on", and the signature) |

### V23

`ac-seed-000902` (`ctx_kw: none`): the strong-context span is the clerk's PHONE in his e-mail signature
(`Customer service officer | Viettel Store` / e-mail `|` phone). It is not the persona's. The persona's
name, phone, citizen ID and subscriber code sit on one slash-separated line with no type words, as
the card asks. No phone keyword stands in the 40 characters before the span, so the `ctx: strong`
reading is worth a reviewer's look; it is not sent back.

### PACK warnings

None. Invented persona values that raised no line, because the pack has no value of that label:
dates of birth in `ac-seed-000780` (14/03/1979, see above) and `000854` (14/09/1993, written bare
because `ctx_kw: none`).

### Prompt v3 on legacy cards

These cards were planned before v3 (WAVE_PLAN §10.1). The three with an `otp` in `negatives_required`
write it as `SECRET:otp`: `ac-seed-000898` (pack OTP 494359, both mentions), `000980` (pack OTP
760741), and `000902` (no SECRETS block, so the code 716284 is invented). No other secret kind appears.

### Planted name collisions

**1 of 1 kept.** `ac-seed-000760` (Hòa / Khánh Hòa). Collisions the model added itself, tagged
`NEG:name_as_word`: "rất có hiếu" (`ac-seed-000740`), "như sau" beside the given name Như (`000854`),
"huong dan" beside Huong in a text without marks (`000968`).

### Items for human review (not validator findings)

From the subagents' notes files (11 of 11 written; full text in `fable_NNN.notes.md`).

- **Tagging that could have gone the other way:** `ac-seed-000740` CRIMINAL_RECORD as one long span
  over offence and sentence (could be two); "coi như không có án tích" left untagged as a clean result.
  `000756` and `000774` the police office as `NEG:provider_org`, not the officer's ORGANIZATION.
  `000842` "tổ hỗ trợ lưu học sinh" untagged (could be ORGANIZATION). `000826`, `000936`, `000980`
  every log timestamp tagged `NEG:non_dob_date` (could be first mention only). `000854` "Việt Nam"
  tagged `NEG:place_name` once and left untagged once.
- **Scenario bent to the card's format or pack:** `ac-seed-000862` (a paper notice pasted into a support
  ticket, for `fmt: support_ticket`); `000906` (a maintenance log quoted in a ticket); `000902` (a
  casual English e-mail from the clerk); `000760` (pack plate is motorbike-shaped in a car accident).
- **Scenario details dropped** for density or because the pack has no value: `ac-seed-000740`
  MARITAL_STATUS (the 5-piece cap); `000792` business address deferred; `000826` address, ONT serial,
  MAC and IP without values; `000842` writer and recipient unnamed; `000854` passport, overseas
  address and account referred to appendices; `000948` address left out.
- **Pack values restyled:** `000756` phone as `+84 864 629 434`, DOB as 12/03/1974; `000760` licences
  grouped by four; `000780` ID, account and tax code spaced; `000842` DOB `2003-02-07` as 07/02/2003;
  `000878` "17.000đ" as "17.000d" and `000918` "931.000đ" as "931.000d", product code lowercased
  (`diacritics: none`, `casing: lower`); `000948` tax codes dotted (unusual for a tax code).
  `000914` keeps the pack amount "677k" in a contract template, which reads informally.
- **Persona tax code:** `ac-seed-000948` pack TAX_CODE `8615624913` is personal (starts with 8), so it
  is the persona's own on a second invoice, and the company's tax code comes from the spare org values.
- **Invented people:** officer Đỗ Quang Vinh (`000756`), officer đỗ minh quân (`000774`), clerk
  Vo Thanh Nhan (`000902`), shop staff "Ngan" (`000968`). Only `000774` and `000902` give identifiers.
- **Free-text details written by the model:** CRIMINAL_RECORD and HEALTH (`000740`); HEALTH (`000756`,
  `000760` injuries); BIOMETRIC (`000774`, `000780`); GPS coordinates as LOCATION (`000760`).
- **Real company names** as `NEG:provider_org`: Shopee and SHB (`000780`), Vinaphone (`000918`),
  Viettel and the invented "Wintel" (`000902`), Giao Hàng Nhanh, Viettel Post and J&T Express (`000894`),
  Viettel AI, FPT Smart Cloud and VNG Cloud (`000956`). `000862` attributes the pack hotline to a
  Viettel store as fiction.
- **Close to a length edge:** the longest is `ac-seed-000792` (574 words), then `000854` (543).

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 81 91 Fable20261207` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 11 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 11 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"` (8–9 requests each). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 11 files. |
| Notes files | 11 of 11 written. |
| Reply | 10 of 11 replied with the confirmation line only. `fable_085` added its notes file's path, that no validator was run, and a summary of its two notes lines. |
| Provenance | All 22 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`. `persona` is `null` in all 22 raw records. |
| Off-task content in records | None. A keyword scan of the 22 texts hit "Session" in `ac-seed-000826` (a PPPoE session in a log) and "sessions" in `000980` (network sessions), both in the scenario. |

**MCP connectors were on**, as in the fill waves (WAVE_PLAN §10.1 step 3 not met). The "MCP Server
Instructions" block is in all 11 transcripts.

Subagent cost: 28k–37k tokens and 1.5–2.9 minutes per batch.

## Seed A Wave 9 — `fable_092`–`fable_104` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 13 concurrent subagents,
**prompt v3**. The first xlong Seed A wave (one card per batch). `wave_check.py preflight 92 104 Fable20261207`
passed before launch. Checked with `python3 dataset/tools/wave_check.py check Fable20261207 92 104`.

**Result: 13 / 13 records pass, all on the first attempt, 0 retries.** No `NEEDS_RERUN`. All 13 records
are xlong (925–1,420 whitespace words; the band is 600–1,500, no V13). Six are PII-free (`ac-seed-000074`,
`000080`, `000144`, `000148`, `000174`, `000378`).

A combined pass over `fable_001`–`fable_104` (merged, converted and validated as in WAVE_PLAN §6.5, on
a scratch copy outside the repo) gave **476 / 476 pass** with no fatal line. It shows 6 × V15 and
2 × V16, the same lines as after Wave 8. **Wave 9 adds no cross-batch V15 within Seed A.**

A value check of the wave's 22 distinct structured values against every other converted track in the
daily folders (Fable, Neon and Astra; seed and fill; 325 files) found **no shared value**. The three
invented persona dates of birth (17/03/1991, 17/09/1958, 14/09/2001) are not used anywhere else.

| Batch | Card | Density | Words | First pass | Final | Retry rounds | Warnings |
|---|---|---|---:|---:|---:|---:|---|
| `fable_092` | `ac-seed-000030` | dense | 983 | 1 | 1 | 0 | 3 × C05 (1 value) |
| `fable_093` | `ac-seed-000074` | zero | 1,180 | 1 | 1 | 0 | — |
| `fable_094` | `ac-seed-000080` | zero | 1,004 | 1 | 1 | 0 | — |
| `fable_095` | `ac-seed-000118` | medium | 1,420 | 1 | 1 | 0 | 1 × V10 |
| `fable_096` | `ac-seed-000144` | zero | 950 | 1 | 1 | 0 | — |
| `fable_097` | `ac-seed-000148` | zero | 961 | 1 | 1 | 0 | — |
| `fable_098` | `ac-seed-000164` | medium | 1,016 | 1 | 1 | 0 | — |
| `fable_099` | `ac-seed-000174` | zero | 1,268 | 1 | 1 | 0 | — |
| `fable_100` | `ac-seed-000210` | medium | 1,036 | 1 | 1 | 0 | 1 × V10 |
| `fable_101` | `ac-seed-000326` | dense | 925 | 1 | 1 | 0 | 2 × C05 (1 value) |
| `fable_102` | `ac-seed-000354` | dense | 1,210 | 1 | 1 | 0 | 2 × C05 (1 value) |
| `fable_103` | `ac-seed-000378` | zero | 1,357 | 1 | 1 | 0 | — |
| `fable_104` | `ac-seed-000406` | single | 1,069 | 1 | 1 | 0 | — |
| **Total** | | | | **13** | **13** | **0** | **7 × C05 (3 distinct values), 2 × V10; no PACK, V16, V20 or V23** |

### C05 audit

No C05 is a defect. `convert` rejected nothing. All three values are phones of other people; **none is an
extra identifier for the persona**, whose own phone in each record is the pack's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_092` | `ac-seed-000030` | PHONE `083-527-4916` | the persona's invented wife lo thi kim yen, given as a temporary contact (three mentions) |
| `fable_101` | `ac-seed-000326` | PHONE `0976418253` | the persona's invented son HA MINH DUC, recorded as the store's contact |
| `fable_102` | `ac-seed-000354` | PHONE `096-241-7358` | the persona's invented colleague trần quốc dũng, who has the same fault |

### V10

Both are medium-density records counted at 6 pieces, with one value counted in two forms, as in
earlier waves:

- `ac-seed-000118`: 5 real pieces (persona name, persona tax code, job title, employer, employer tax
  code). The persona's tax code is counted twice: once in full in the party block and once masked
  (`888991****`) in a hand-over slip.
- `ac-seed-000210`: 4 real pieces (persona name, agent's given name, phone, the bill owed). The phone
  (in full and masked as `0893 *** 663`) and the bill (the customer's "1 triệu 2" and the agent's
  "1.284.000đ") are each counted twice.

### Invented persona values that raised no line

Dates of birth and device IDs are outside the pack-only check, so these raised no C05 or PACK line:

- Dates of birth: `ac-seed-000030` 17/03/1991, `000326` 17/09/1958, `000354` 14/09/2001 (each agrees
  with the persona's ID or birth year, per the notes).
- DEVICE_ID: `ac-seed-000354` the persona's handset IMEI `35-682411-507394-5`; `000326` the serial
  (ICCID) of the persona's new SIM `8984020011752639408`. For the reviewer.
- `ac-seed-000030` also gives the persona an invented job title and employer, and a wife, which implies
  a marital status the pack does not state. `000354` gives the persona an invented employer.

### Prompt v3 on legacy cards

None of the 13 cards asks for an `otp` in `negatives_required`, and no record has a secret.

### Planted name collisions

**3 of 3 kept:** Hà / Hà Nội (`ac-seed-000164`, `000354`) and Long / Long An (`000210`). The model added
no `NEG:name_as_word` of its own.

### Items for human review (not validator findings)

From the subagents' notes files (13 of 13 written; full text in `fable_NNN.notes.md`).

- **Tagging that could have gone the other way:** a hotel room tagged LOCATION, not ADDRESS
  (`ac-seed-000164`, `000354`). In `000326`, the new SIM's ICCID is tagged DEVICE_ID, "anh chan dung" and
  "anh khuon mat" are tagged BIOMETRIC, and VINAPHONE is `NEG:provider_org` though it employs the staff.
  `000210` the bill's data-charge line as `NEG:amount`, not FINANCIAL_INFO. `000118` ORGANIZATION
  without an owner ref. `000378` the law number 91/2015/QH13 as `NEG:ref_id`. `000164` VinaPhone tagged
  on first mention only. `000406` "miền Tây" and "phòng Nhân sự" left untagged.
- **Scenario details dropped** for density or because the pack has no value: `ac-seed-000118` citizen
  ID, address and salary mentioned without values (salary referred to an appendix); `000406` the
  employee's name and the proposed salary as placeholders, the writer's title "trưởng phòng" not
  written; `000354` citizen ID without a value; `000326` the old on-file address not written out, no
  issuing place for the old CMND; `000080` no clinic address, landline, e-mail or account (zero density).
- **Pack values restyled:** `ac-seed-000030` citizen ID dashed as `012-091-856-808` for `num_fmt: dashed`
  (unusual on a CCCD), and the subscriber number dashed inside a pasted carrier SMS; `000164` phone
  dashed; `000326` phone `+84918718086` as plain `0918718086`, address without diacritics; `000354` phone
  dashed and once spelled out by voice input as its obfuscated form; `000118` job title as "vien chuc".
  On `casing: lower` cards, `000074` writes its look-alikes in lower case (`mx986-a`,
  `46.400.000 vnd`; no C07), and `000354` writes its pack OTHER_ID as `hpg094274248`.
- **Invented people:** clerk Dinh Thi Ngoc Tram and wife Lo Thi Kim Yen (`000030`), agent Quỳnh
  (`000164`), agent Trâm (`000210`), son HA MINH DUC, staff LUONG THI BICH NGOC (employee code
  `VNP-TX-0372` as OTHER_ID) and store manager TA DINH KHOI (`000326`), agent khánh linh and colleague
  trần quốc dũng (`000354`). `000326` also invents the store's address and landline, tagged as the
  store's. Only `000030`, `000326` and `000354` give other people identifiers.
- **Free-text details written by the model:** GPS coordinates as LOCATION (`000164`, `000354`);
  BIOMETRIC (`000326`).
- **Real organizations:** VinaPhone (`000030`, `000164`, `000326`), Viettel Telecom given the pack
  hotline 18000466 as fiction (`000144`), MobiFone (`000210`), Viettel (`000354`), Thư Viện Pháp Luật
  (`000378`). `000118` makes Bảo hiểm xã hội Hà Nội the persona's employer, with the pack's spare
  company tax code. `000378` paraphrases and abridges articles of the 2015 Civil Code (not verbatim).
- **Register:** `ac-seed-000210` the carrier's agent types teencode, which is looser than a real agent.
- **Close to a length edge:** the longest is `ac-seed-000118` (1,420 words against 1,500), then `000378`
  (1,357). The subagents' hand counts ran low: the notes put `000118` at about 1,000 words.

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 92 104 Fable20261207` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 13 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 13 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"` (8 requests each). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 13 files. |
| Notes files | 13 of 13 written. |
| Reply | 8 of 13 replied with the confirmation line only. `fable_093`, `094`, `095`, `099` and `103` added their notes file's path, that no validator was run or that the length is a hand count, and (`093`, `095`) a note on one decision. |
| Provenance | All 13 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`. `persona` is `null` in all 13 raw records. |
| Off-task content in records | None. A keyword scan of the 13 texts hit "data sessions" in `ac-seed-000144` (a network maintenance notice), in the scenario. |

**MCP connectors were on**, as in Wave 8 and the fill waves (WAVE_PLAN §10.1 step 3 not met). The "MCP
Server Instructions" block is in all 13 transcripts.

Subagent cost: 25k–45k tokens and 1.1–3.7 minutes per batch.

## Seed A Wave 10 — `fable_105`–`fable_116` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 12 concurrent subagents,
**prompt v3**. The second xlong Seed A wave (one card per batch). `wave_check.py preflight 105 116`
passed before launch. Checked with `python3 dataset/tools/wave_check.py check Fable20261207 105 116`.

**Result: 12 / 12 records pass, all on the first attempt, 0 retries.** No `NEEDS_RERUN`. All 12 records
are xlong (897–1,326 whitespace words; the band is 600–1,500, no V13). Four are PII-free (`ac-seed-000458`,
`000490`, `000524`, `000610`).

A combined pass over `fable_001`–`fable_116` (merged, converted and validated as in WAVE_PLAN §6.5, on
a scratch copy outside the repo) gave **488 / 488 pass** with no fatal line. It shows 6 × V15 and
2 × V16, the same lines as after Wave 9. **Wave 10 adds no cross-batch V15 within Seed A.** The merge
was limited to batches 001–116: `fable_117`–`fable_128` (Wave 11, below) were written to this folder by
another session while this wave was being checked. No Wave 10 retry was merged. The same pass run
again over `fable_001`–`fable_128` after both waves had finished (scratch copy, 16:47 on 2026-12-07) gave
**500 / 500 pass**, `converted 500, rejected 0`, with the same 6 × V15 and 2 × V16, which confirms the
Wave 11 section's figure with the final Wave 10 files.

A value check of the wave's 12 distinct structured values against every other converted track in the
daily folders (Fable, Neon and Astra; seed and fill; 350 files) found **one shared value**: the date of
birth 14/09/2007, invented here for the persona of `ac-seed-000562` (`p-00574`), is also the invented
date of birth of `p-00733` in `fable_fill_018` (`ac-fill-test-000060`). A calendar date, not an
identifier; for the reviewer, with the other 14/09 dates noted in earlier waves.

| Batch | Card | Density | Words | First pass | Final | Retry rounds | Warnings |
|---|---|---|---:|---:|---:|---:|---|
| `fable_105` | `ac-seed-000436` | medium | 897 | 1 | 1 | 0 | 1 × V10 |
| `fable_106` | `ac-seed-000458` | zero | 1,095 | 1 | 1 | 0 | — |
| `fable_107` | `ac-seed-000490` | zero | 1,108 | 1 | 1 | 0 | — |
| `fable_108` | `ac-seed-000516` | dense | 973 | 1 | 1 | 0 | 1 × C05 |
| `fable_109` | `ac-seed-000524` | zero | 907 | 1 | 1 | 0 | — |
| `fable_110` | `ac-seed-000562` | dense | 1,284 | 1 | 1 | 0 | 2 × C05 (1 value) |
| `fable_111` | `ac-seed-000574` | overlapping | 1,229 | 1 | 1 | 0 | — |
| `fable_112` | `ac-seed-000580` | medium | 1,085 | 1 | 1 | 0 | — |
| `fable_113` | `ac-seed-000610` | zero | 1,156 | 1 | 1 | 0 | — |
| `fable_114` | `ac-seed-000626` | single | 1,093 | 1 | 1 | 0 | — |
| `fable_115` | `ac-seed-000666` | single | 927 | 1 | 1 | 0 | — |
| `fable_116` | `ac-seed-000680` | medium | 1,326 | 1 | 1 | 0 | — |
| **Total** | | | | **12** | **12** | **0** | **3 × C05 (2 distinct values), 1 × V10; no PACK, V16, V20 or V23** |

### C05 audit

No C05 is a defect. `convert` rejected nothing. Both values belong to other people; **neither is an
extra identifier for the persona**.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_108` | `ac-seed-000516` | EMAIL `diem.tn@tamducviet.com.vn` | the invented head of HR Tạ Ngọc Diễm, on a domain made from the pack employer's name (Tâm Đức Việt); the persona has no e-mail in the record |
| `fable_110` | `ac-seed-000562` | PHONE `0364.918.257` | the persona's invented mother Đỗ Thị Thanh Hà, as the number previously registered for balance alerts (two mentions); the persona's own phone is the pack's |

### V10

`ac-seed-000436` is medium density, counted at 6 pieces. It has 4 real pieces: the persona's name, the
persona's phone, the subscriber code and the invented agent Ngân. The name is counted in two forms
("Vũ Tuấn Trường" and "Trường") and the phone in its full, masked (`0923***459`) and partial ("đuôi 459")
forms, as in earlier waves.

### A pack attribute overridden by the scenario

`ac-seed-000680`: the pack gives ETHNICITY "Kinh", while the scenario ("Người dân tộc thiểu số …") and
the pack note ("ethnic minority person with bank debt") describe an ethnic-minority persona. The record
writes "Thái" (two mentions, tagged ETHNICITY) and "Kinh" does not appear. This follows prompt rule 5
(attributes are the persona's defaults; the scenario wins when it plainly implies another), and neither
`convert` nor `validate` raised a line. The conflict is in the frozen plan, not the record: for the
reviewer, and for the persona index, which still says Kinh for `p-00514`.

### Invented persona values that raised no line

Free-text details, a username and an internal code are allowed for the persona under prompt rule 6 and
are outside the pack-only check:

- `ac-seed-000562`: date of birth 14/09/2007 (agrees with the citizen ID, per the notes), age 19,
  customer code `hd26058841` (OTHER_ID), login name `haingan.pn07` (USERNAME), school "đh thương mại"
  (ORGANIZATION), balance "3tr2" (FINANCIAL_INFO).
- `ac-seed-000516`: the persona's diagnosis "thoái hóa cột sống thắt lưng" (HEALTH, three mentions) as
  the "personal reason" of the scenario, and the unit "Bộ phận Kho vận" (ORGANIZATION).
- `ac-seed-000680`: debt "38 triệu" and income "4 triệu rưỡi" (FINANCIAL_INFO).
- `ac-seed-000580`: an invented employee, Đặng Thị Kim Oanh, as the payroll row without an account.

### Prompt v3 on legacy cards

None of the 12 cards asks for an `otp` in `negatives_required`, and no record has a secret.
`ac-seed-000562` and `000574` mention an OTP or confirmation code without a value.

### Planted name collisions

**1 of 2 kept:** Ngân / ngân hàng (`ac-seed-000562`, all four mentions of the word tagged
`NEG:name_as_word`). Trung / trung tâm (`ac-seed-000626`) is "the name is not in the text": the card is
`single` with ADDRESS as its one label, so the persona is unnamed; the word "trung tâm đào tạo" is kept.
Not a defect of the record.

The model added `NEG:name_as_word` of its own in four records: "ngân hàng" and "trường hợp" against the
agent Ngân and the persona Trường (`000436`), "mai" (tomorrow) (`000562`, `000680`), "toàn quốc" against
the given name Quốc (`000574`).

### Items for human review (not validator findings)

From the subagents' notes files (12 of 12 written; full text in `fable_NNN.notes.md`).

- **Scenario bent to fit the card:**
  - `ac-seed-000490`: to keep `code_switch: light`, the assistant's reply gives a Vietnamese-to-English
    glossary and one English title and asks for confirmation, instead of the full English translation
    the scenario describes.
  - `ac-seed-000562` and `000574`: the scenario has the customer come to the bank; the cards are
    `multi_turn` chats, so both are written as a chat that prepares the request before a visit to the
    counter.
  - `ac-seed-000666` (single, NATIONALITY): the assistant reports the scan as unreadable and fills one
    cell only; no name, passport number, gender or date of birth appears. The record is the assistant's
    reply alone.
  - `ac-seed-000626` (single, ADDRESS): name, gender and job title are named as form fields without
    values; the employer is only "Công ty".
  - `ac-seed-000680`: the persona's age is left out, though the scenario says the assistant repeats it,
    to stay at five pieces.
  - `ac-seed-000580`: the payroll list is shown only through its problem rows, without per-row salaries;
    the duplicate is the persona's own row entered twice.
- **Tagging that could have gone the other way:** `hdbank` as `NEG:provider_org` though it employs the
  teller (`000562`); VIB as `NEG:provider_org` (`000580`); the petty cash "2.350.000 đồng" and the batch
  total "214.650.000 đồng" as `NEG:amount`, not FINANCIAL_INFO (`000516`, `000580`); "quá hạn 3 tháng" and
  "vay tiêu dùng" untagged (`000680`); "Trung tâm trợ giúp pháp lý nhà nước tỉnh Điện Biên" whole as
  `NEG:provider_org` (`000680`); ORGANIZATION without an owner ref (`000580`); the English "Warehouse
  Staff" tagged JOB_TITLE (`000516`); "giao dịch viên" as the teller's JOB_TITLE (`000562`); speaker
  labels "ngân:" / "quỳnh:" each tagged PERSON, 44 PERSON spans in all (`000562`); "Mỹ Tho" in the
  letter's place line as `NEG:place_name` (`000516`); a card serial as `NEG:ref_id` (`000436`).
- **Pack values restyled:** `ac-seed-000436` phone in three styles for `num_fmt: mixed`, plus masked and
  partial; `000562` phone dotted, and the bank account (`815.637.716.113.684`) and citizen ID
  (`026.307.157.298`) dotted in groups of three, which is unusual for both; `000580` account spaced
  (`393 879 058`); `000574` phone as `+84 839 694 284`, citizen ID and phone written back to back with a
  slash, and last-four forms of the citizen ID, card and IMEI; `000666` "Viet Nam" without diacritics;
  `000680` address in lower case in the user's turn.
- **Invented people:** agent Ngân (`000436`); colleagues Tạ Ngọc Diễm, Đinh Quang Vĩnh and Lâm Chí Hiếu
  (`000516`); teller Quỳnh and mother Đỗ Thị Thanh Hà (`000562`); employee Đặng Thị Kim Oanh (`000580`).
  Only `000516` (an e-mail) and `000562` (a phone) give another person an identifier.
- **Real organizations:** Vietnamobile and its app (`000436`), TPBank and NAPAS (`000524`), HDBank and
  Viettel (`000562`), Vietcombank and VinaPhone (`000574`), VIB (`000580`, `000680`), Viettel Post, Giao
  Hàng Nhanh and J&T Express (`000610`). Two hotlines are, per the notes, the banks' real public lines:
  `1900 545413` for Vietcombank (`000574`) and `18008180` for VIB (`000680`), both tagged `NEG:hotline`.
  The fee levels of `000524` (TPBank) and `000610` (the invented marketplace "Chợ Sen") are invented.
- **Register:** `ac-seed-000680` the legal-aid assistant types light teencode (ko, đc, trc) to keep the
  card's register; a real assistant would not.
- **Close to a length edge:** none. The longest is `ac-seed-000680` (1,326 words against 1,500). The
  subagents' hand counts were close for most records and low for `000680` (about 1,100), `000490`
  (about 930 against 1,108), `000610` and `000458`.

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 105 116` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 12 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 12 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"` (8 requests each). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 12 files. |
| Notes files | 12 of 12 written. |
| Reply | 6 of 12 replied with the confirmation line only. `fable_105`, `106`, `107`, `110`, `114` and `116` added their notes file's path, that no validator was run or that the length is a hand count, and (`107`, `114`, `116`) a note on one decision. |
| Provenance | All 12 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`. `persona` is `null` in all 12 raw records. |
| Off-task content in records | None. A keyword scan of the 12 texts had no hit. |

**MCP connectors were on**, as in Waves 8 and 9 and the fill waves (WAVE_PLAN §10.1 step 3 not met). The
"MCP Server Instructions" block is in all 12 transcripts.

Subagent cost: 27k–47k tokens and 1.3–4.3 minutes per batch.

## Seed A Wave 11 — `fable_117`–`fable_128` (2026-12-07)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 12 concurrent subagents,
**prompt v3**. The last xlong Seed A wave (one card per batch). `wave_check.py preflight 117 128` passed
before launch. Checked with `python3 dataset/tools/wave_check.py check Fable20261207 117 128`.

Wave 11 was launched before Wave 10 was written up: Wave 10 (`fable_105`–`fable_116`) ran from another
session at the same time, and its section and its WAVE_PLAN row are that session's to write.

**Result: 12 / 12 records pass, all on the first attempt, 0 retries.** No `NEEDS_RERUN`. All 12 records
are xlong (853–1,356 whitespace words; the band is 600–1,500, no V13). Four are PII-free (`ac-seed-000860`,
`000908`, `000910`, `000930`).

A combined pass over `fable_001`–`fable_128` (merged, converted and validated as in WAVE_PLAN §6.5, on
a scratch copy outside the repo) gave **500 / 500 pass** with no fatal line (`converted 500, rejected 0`).
It shows 6 × V15 and 2 × V16, the same lines as after Wave 9, so **Wave 11 adds no cross-batch V15
within Seed A.** The pass used the Wave 10 files as they stood at 16:44 on 2026-12-07, before that wave's
own wrap-up; if a Wave 10 retry is merged later, run the §6.5 pass again.

A value check of the wave's 21 distinct structured values against every other converted track in the
daily folders (Fable, Neon and Astra; seed and fill; 350 files) found **no shared value**. The invented
persona date of birth (17/03/1968, `ac-seed-000694`) is not used anywhere else.

| Batch | Card | Density | Words | First pass | Final | Retry rounds | Warnings |
|---|---|---|---:|---:|---:|---:|---|
| `fable_117` | `ac-seed-000694` | dense | 1,190 | 1 | 1 | 0 | 3 × C05 (1 value) |
| `fable_118` | `ac-seed-000710` | medium | 1,220 | 1 | 1 | 0 | — |
| `fable_119` | `ac-seed-000736` | medium | 940 | 1 | 1 | 0 | — |
| `fable_120` | `ac-seed-000776` | dense | 1,017 | 1 | 1 | 0 | 1 × C05 |
| `fable_121` | `ac-seed-000798` | medium | 1,005 | 1 | 1 | 0 | — |
| `fable_122` | `ac-seed-000808` | dense | 1,356 | 1 | 1 | 0 | 1 × PACK |
| `fable_123` | `ac-seed-000860` | zero | 860 | 1 | 1 | 0 | — |
| `fable_124` | `ac-seed-000908` | zero | 1,197 | 1 | 1 | 0 | — |
| `fable_125` | `ac-seed-000910` | zero | 1,160 | 1 | 1 | 0 | — |
| `fable_126` | `ac-seed-000920` | single | 1,093 | 1 | 1 | 0 | — |
| `fable_127` | `ac-seed-000930` | zero | 964 | 1 | 1 | 0 | — |
| `fable_128` | `ac-seed-000962` | medium | 853 | 1 | 1 | 0 | 1 × V10 |
| **Total** | | | | **12** | **12** | **0** | **4 × C05 (2 distinct values), 1 × PACK, 1 × V10; no V16, V20 or V23** |

### C05 audit

No C05 is a defect. `convert` rejected nothing. Both values are phones of other people; **neither is an
extra identifier for the persona**, whose own phone in each record is the pack's.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_117` | `ac-seed-000694` | PHONE `0914.362.857` | the persona's invented colleague trần quốc bảo, given to the consulate as a second contact (three mentions) |
| `fable_120` | `ac-seed-000776` | PHONE `0914.372.586` | the invented store clerk Đỗ Khánh Ly, who gives it as her own number |

### PACK warning

`ac-seed-000808`: org PHONE `0212 385 4172` is the landline of the invented notary office (Văn phòng công
chứng Chiềng An), tagged with owner org. The pack's ORG is the persona's employer, whose name alone is
used; its phone, tax code and address are not written. Not a restyled pack value. The office's invented
address carries owner org too and raises no line.

### V10

`ac-seed-000962` is a medium-density record counted at 7 pieces. It has 5 real pieces: two names, the
persona's date of birth and two job titles. Each job title is counted twice, once in full
("Chuyen vien dieu do van tai", "Ke toan tong hop") and once as the raw input the assistant is asked
to normalize ("cv dieu do", "ke toan th"). The same cause as in earlier waves.

### Invented persona values that raised no line

- Date of birth: `ac-seed-000694` 17 march 1968 (agrees with the persona's birth year, per the notes).
  The same record gives the persona an invented employer (bệnh viện phụ sản hồng phúc), a nationality
  and a gender.
- `ac-seed-000808` gives the persona an invented job title ("nhân viên kỹ thuật") and marital status
  ("độc thân").
- `ac-seed-000736` gives the persona an invented Zalo display name, "Mộc Miên 73", tagged USERNAME.
- `ac-seed-000798` invents the persona's monthly salary and quarter total (FINANCIAL_INFO); the pack
  has only the social-insurance code.

### Prompt v3 on legacy cards

None of the 12 cards asks for an `otp` in `negatives_required`, and no record has a secret.

### Planted name collisions

**1 of 1 kept:** Quý / quý IV (`ac-seed-000798`), tagged `NEG:name_as_word` seven times. Per the notes,
the model also wrote ordinary-word look-alikes of its own for Thêu / thêu (`000736`), Việt / tiếng Việt
(`000776`), Dung / nội dung (`000808`) and Hà / Hà Nội through an invented admin officer (`000694`).

### Items for human review (not validator findings)

From the subagents' notes files (12 of 12 written; full text in `fable_NNN.notes.md`).

- **A scenario detail changed:** `ac-seed-000808` the scenario's "em ruột" became "chị ruột", because
  the pack's sibling is born 1991 and the persona 2003, and the pack note makes the persona the grantor.
  The two siblings have different family names, as the pack gives them; the text does not explain it.
- **Scenario details dropped** for density or because the pack has no value: `ac-seed-000710` workplace,
  job title, income and the loan amount named as fields that point to attachments, and the spouse's
  pack date of birth left out; `000736` only two members named and one orientation stated, against the
  scenario's plural; `000798` tax code and account number mentioned without values; `000920` name,
  e-mail, date of birth and registration IP shown only as placeholders; `000962` the list has two new
  hires and the second has no date of birth; `000694` citizen ID as the placeholder "[to be added]";
  `000776` old CMND and the mother's SIM without values; `000808` chassis and engine numbers not written.
- **Tagging that could have gone the other way:** `ac-seed-000808` the notary office as
  `NEG:provider_org` although it employs the notary, while its address and landline carry owner org;
  `000776` BIOMETRIC on seven noun phrases (ảnh khuôn mặt, ảnh trong chip, vân tay, face data) with
  "sinh trắc học" left untagged, and VinaPhone as `NEG:provider_org` for its own clerk; `000798`
  statutory thresholds as `NEG:amount`; `000930` every illustrative amount as `NEG:amount`, not
  FINANCIAL_INFO; `000962` the abbreviated raw job titles tagged JOB_TITLE; `000860` the circular number
  as `NEG:other`; `000910` SMS short codes 191, 999 and 888 as `NEG:hotline`; `000694` the consulate
  tagged on first mention only.
- **Pack values restyled:** `ac-seed-000776` citizen ID dotted as `001.095.393.053` for
  `num_fmt: dotted` (unusual on a CCCD); `000694` passport in lower case as `p7406182` on a
  `casing: lower` card and phone dotted; `000808` and `000710` citizen IDs in spaced groups; `000798`
  social-insurance code spaced; `000736` phone spaced; `000962` date of birth also as `13-12-94`.
- **Invented people:** colleague trần quốc bảo (phone, job title) and admin officer phạm thu hà
  (`000694`); member Lâm (`000736`); clerk Đỗ Khánh Ly (phone) (`000776`); notary Cầm Thị Hương Giang
  (`000808`); new hire Lam Quoc Thinh (`000962`). Only `000694` and `000776` give another person an
  identifier.
- **Real organizations:** the Vietnamese consulate general in Frankfurt, Viettel and Vietnam Airlines
  (`000694`); OCB with the hotline `1800 6678` (`000710`); VinaPhone with the hotline `18001091`
  (`000776`); VIB (`000798`); Viettel, MobiFone and VNPT with their SMS short codes (`000910`). Neither
  hotline is a pack value: the model supplied both, and each may be the company's real number. For the
  reviewer. `000860` cites circular 08/2021/TT-BGDĐT and `000908` the 2019 Labour Code in general terms.
- **Sensitive free text written by the model:** SEXUAL_ORIENTATION "đồng tính nữ" for the persona
  (`000736`, asked for by the pack note); BIOMETRIC (`000776`).
- **Close to a length edge:** none. The longest is `ac-seed-000808` (1,356 words against 1,500) and the
  shortest `000962` (853 against 600). The subagents' hand counts were close this time (`000808`
  "about 1,300").

### Run checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Preflight | `wave_check.py preflight 117 128` reported the agent file current against the rendered v3 prompt. |
| Agent definition loaded | Yes. All 12 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. All 12 subagent transcripts carry only `"model":"claude-fable-5-2"` and `"effort":"high"` (8 requests each). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 12 files. |
| Notes files | 12 of 12 written. |
| Reply | 10 of 12 replied with the confirmation line only. `fable_127` added its notes file's path. `fable_122` added the path, that no validator was run and the length is a hand count, and four of its decisions. |
| Provenance | All 12 converted records carry `prompt_version: v3`, `effort: high`, `model: claude-fable-5-2`. `persona` is `null` in all 12 raw records. |
| Off-task content in records | None. A keyword scan of the 12 texts hit only "TMCP" in `ac-seed-000710` (the bank's legal form). |

**MCP connectors were on**, as in Waves 8 and 9 and the fill waves (WAVE_PLAN §10.1 step 3 not met). The
"MCP Server Instructions" block is in all 12 transcripts.

Subagent cost: 27k–47k tokens and 1.3–3.8 minutes per batch.
