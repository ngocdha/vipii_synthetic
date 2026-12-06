# Seed A wave report — Fable20261205

## Wave 1 — `fable_001`–`fable_010` (pilot, 2026-12-05)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 10 concurrent subagents.
Checked with `python3 dataset/tools/wave_check.py check Fable20261205 1 10`.

**Result: 80 / 80 records pass** (79 on the first attempt, 1 after retry round 1). No record is `NEEDS_RERUN`.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_001` | 8 | 8 | 8 | 0 | 3 × C05 |
| `fable_002` | 8 | 8 | 8 | 0 | 3 × C05 (2 distinct values) |
| `fable_003` | 8 | 8 | 8 | 0 | — |
| `fable_004` | 8 | 7 | 8 | 1 | 4 × C05 |
| `fable_005` | 8 | 8 | 8 | 0 | — |
| `fable_006` | 8 | 8 | 8 | 0 | — |
| `fable_007` | 8 | 8 | 8 | 0 | — |
| `fable_008` | 8 | 8 | 8 | 0 | — |
| `fable_009` | 8 | 8 | 8 | 0 | 1 × C05 |
| `fable_010` | 8 | 8 | 8 | 0 | 2 × C05 |
| **Total** | **80** | **79** | **80** | **1** | **13 × C05, no other warning code** |

### Retry log

| Batch | Round | `axis_card_id` | Validator line sent back | Outcome |
|---|---|---|---|---|
| `fable_004` | r1 | `ac-seed-000068` | `F V11 ac-seed-000068: diacritics=full but text has none` | Rewritten by the same subagent into `retries/fable_004_r1.json`, merged with `wave_check.py merge Fable20261205 4 1`, passes. The other 7 records kept their values. |

The first version was an English-carrier CSV with no Vietnamese word in it. The rewrite adds a region
column and a settlement note in Vietnamese with full diacritics.

### C05 audit

No C05 is a pack value written with altered digits or letters. Every value the pack supplies appears
intact in its record. The nearest pack value to any flagged value is 6 or more character edits away.

**Invented value for a person the pack does not cover (expected):**

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_001` | `ac-seed-000016` | BANK_ACCOUNT `19072846315` | the scammer's receiving account |
| `fable_001` | `ac-seed-000016` | PHONE `+84564718392` | the scammer's number |
| `fable_004` | `ac-seed-000076` | PHONE `+84975316482` | the persona's husband (not in `OTHER_PEOPLE`) |
| `fable_010` | `ac-seed-000222` | PHONE `+84397415286` | the shipper |

**Invented value for the persona, of a label the pack does not supply (not a digit defect; for human review):**

| Batch | Card | Value | Note |
|---|---|---|---|
| `fable_001` | `ac-seed-000022` | EMAIL `viettam.tran01@gmail.com` | Not in `labels_required`. Added to give the name-inside-email overlap (density `overlapping`). |
| `fable_002` | `ac-seed-000038` | PHONE `+84386417592` | Not in `labels_required`. The subscriber number on a SIM-registration slip; appears complete and masked (warned twice). |
| `fable_002` | `ac-seed-000040` | NATIONAL_ID `079203584172` | Not in `labels_required`. Only the last 4 digits appear in the text; the full value exists only as `normalized`. |
| `fable_004` | `ac-seed-000078` | PHONE `+84367482512` | Not in `labels_required`. Appears only masked (`0367***512`). |
| `fable_004` | `ac-seed-000084` | NATIONAL_ID `001180274963` | Not in `labels_required`. Insurance application form field. |
| `fable_004` | `ac-seed-000084` | PHONE `+84983416275` | Not in `labels_required`. Same form. |
| `fable_009` | `ac-seed-000182` | NATIONAL_ID `079071318462` | Pack supplies only `OLD_NATIONAL_ID`; the scene is an old-to-new ID conversion list. |
| `fable_010` | `ac-seed-000216` | PHONE `+84558614382` | The persona's old (lost-SIM) number, shown masked. The pack PHONE `+84550487106` is used intact as the new number. Reviewer: decide whether the pack number was meant to be the lost one. |

Pattern to watch in Wave 2: 7 of the 12 distinct flagged values are extra identifiers the model gave
the persona beyond `labels_required`. They pass validation but add unplanned labels to those cards.

### Items for human review (not validator findings)

Reported by the subagents themselves; none raised a fatal or a warning.

- **`ac-seed-000200` (`fable_009`) — pack value replaced.** JOB_TITLE is written as "giám đốc", not
  the pack's "chuyên viên nhân sự", because the scenario makes the persona the company's legal
  representative. The validator does not check JOB_TITLE against the pack. Also in this record: the
  pack TAX_CODE `8522770164` is used as the persona's personal tax code and a second code
  `3187261274` as the company's (owner `org`).
- `ac-seed-000028` (`fable_002`): scenario says ethnic minority, pack fixes ETHNICITY "Kinh". Kept "Kinh" and added a Khmer mother.
- `ac-seed-000184` (`fable_009`): grade-10 detail dropped because the pack fixes the daughter's age at 17.
- `ac-seed-000010` (`fable_001`): scenario mentions a factory; the pack employer is a VietinBank branch, which was kept.
- `ac-seed-000050` (`fable_002`): pack product code restyled to lowercase (`km384n`) to follow `casing`.
- `ac-seed-000202` (`fable_009`): written as a Zalo chat about the fine notice rather than the notice itself, dated May 2025 to match the pre-2025 address.
- `ac-seed-000160` (`fable_008`): one employee over five monthly rows instead of a multi-employee payroll; `OTHER_PEOPLE` unused.
- Scenario details dropped to respect `density: single` or the medium 5-piece cap: `ac-seed-000024`, `000014` (`fable_001`); `000032`, `000040`, `000042` (`fable_002`); `000166`, `000168`, `000178`, `000180`, `000156` (`fable_008`); `000186`, `000198` (`fable_009`).
- Close to a length ceiling: `ac-seed-000006` (about 185 of 200 words), `ac-seed-000178` (about 55 of 60).
- Invented extra people without a C05 line (names only): `ac-seed-000182` (two task-force members), `000180`, `000156`.

### Pilot checks (WAVE_PLAN §6.3)

| Check | Result |
|---|---|
| Agent definition loaded | Yes. All 10 launches resolved `fable-seed-generator`; `preflight` reported the file current against the rendered prompt. |
| Pinned model resolved | Yes. Every request in all 10 subagent transcripts carries `"model":"claude-fable-5-2"` and `"effort":"high"`. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 10 files. The File I/O block needs no change. |
| Off-task content in records | None found (keyword scan of all 10 outputs for plugin, tool and session terms). |

**Context the subagents actually received** (for the dataset card's generation settings), read from
the transcript of `fable_003`:

- The definition body (seed system prompt plus File I/O block).
- An environment block (working directory, platform, scratchpad path), the model identity line, today's date (2026-12-05) and the git status snapshot.
- A hand-back reminder, and the tools `Read`, `Write`, `SubagentHandback` and `advisor` (only `Read` and `Write` were used, plus the hand-back).
- **An "MCP Server Instructions" system block of about 9,000 characters**, added from the second request on, with the instructions of the session's connected MCP servers (Claude Docs, certified queries, meetings, `claude-artifacts`, `easel`, `reddit-bridge`). WAVE_PLAN §6.3 did not anticipate this.
- Not received: user or project `CLAUDE.md` content, and the `research-superpowers` SessionStart hook text (0 matches in all 10 transcripts).

Subagent cost: 36k–50k tokens and 2.4–4.6 minutes per batch.

---

## Wave 2 — `fable_011`–`fable_022` (2026-12-05)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 12 concurrent subagents.
`wave_check.py preflight 11 22` passed before launch. Checked with
`python3 dataset/tools/wave_check.py check Fable20261205 11 22`.

**Result: 96 / 96 records pass** (94 on the first attempt, 2 after retry round 1). No record is `NEEDS_RERUN`.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_011` | 8 | 7 | 8 | 1 | 2 × C05 (1 distinct value) |
| `fable_012` | 8 | 8 | 8 | 0 | — |
| `fable_013` | 8 | 7 | 8 | 1 | 3 × C05 (2 distinct values) |
| `fable_014` | 8 | 8 | 8 | 0 | 4 × C05 (3 distinct values), 1 × V20 |
| `fable_015` | 8 | 8 | 8 | 0 | — |
| `fable_016` | 8 | 8 | 8 | 0 | — |
| `fable_017` | 8 | 8 | 8 | 0 | 1 × C05 |
| `fable_018` | 8 | 8 | 8 | 0 | — |
| `fable_019` | 8 | 8 | 8 | 0 | — |
| `fable_020` | 8 | 8 | 8 | 0 | — |
| `fable_021` | 8 | 8 | 8 | 0 | — |
| `fable_022` | 8 | 8 | 8 | 0 | — |
| **Total** | **96** | **94** | **96** | **2** | **10 × C05 (7 distinct values), 1 × V20** |

### Retry log

| Batch | Round | `axis_card_id` | Validator line sent back | Outcome |
|---|---|---|---|---|
| `fable_011` | r1 | `ac-seed-000244` | `F V11 ac-seed-000244: diacritics=full but text has none` | Rewritten by the same subagent into `retries/fable_011_r1.json`, merged with `wave_check.py merge Fable20261205 11 1`, passes. The other 7 records compared equal before and after the merge. |
| `fable_013` | r1 | `ac-seed-000266` | `F V11 ac-seed-000266: diacritics=full but text has none` | Rewritten by the same subagent into `retries/fable_013_r1.json`, merged with `wave_check.py merge Fable20261205 13 1`, passes. The other 7 records compared equal before and after the merge. |

Both first versions were English-carrier texts with no Vietnamese word in them (a JSON rent invoice and
a short shop chat), the same cause as the Wave 1 retry (`ac-seed-000068`). The rewrites keep the
English carrier and add Vietnamese with full diacritics: `000244` adds Vietnamese glosses, a `note`
field and a tagged `NEG:place_name` (Đà Lạt); `000266` adds Vietnamese words to the chat. That is
3 V11 failures of this kind in 176 records so far, all on cards that combine an English carrier with
`diacritics=full`.

### C05 audit

No C05 is a pack value written with altered digits or letters. Every pack value used in the six
flagged records appears intact. The nearest pack value to any flagged value is 8 or more character
edits away.

**Invented value for a person the pack does not cover (expected):**

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_013` | `ac-seed-000270` | PHONE `+84936471852` | the technician who wrote the survey report |
| `fable_014` | `ac-seed-000286` | PHONE `+84868531274` | the scammer's number, shown masked (`0868***274`) |
| `fable_014` | `ac-seed-000300` | PHONE `+84913684127` | a second waiting customer, shown as the last 4 digits only |

**Invented value for the persona, of a label the pack does not supply (not a digit defect; for human review):**

| Batch | Card | Value | Note |
|---|---|---|---|
| `fable_011` | `ac-seed-000240` | BANK_ACCOUNT `21510007386152` | Not in `labels_required` (`PERSON`, `TAX_CODE`). The scenario asks for the account that receives payment. Appears once spaced and once as the last 4 digits (warned twice). |
| `fable_013` | `ac-seed-000270` | NATIONAL_ID `001073418659` | Not in `labels_required`. Appears only split across a form-template fragment; the full value exists only as `normalized` (warned twice). |
| `fable_014` | `ac-seed-000288` | EMAIL `theunguyen.qn68@gmail.com` | Not in `labels_required`. Added with an invented date of birth to reach density `dense`; appears twice (original and form-ready block). |
| `fable_017` | `ac-seed-000372` | EMAIL `haoran.wang99@outlook.com` | Not in `labels_required`. Gives the name-inside-email overlap for density `overlapping`, as `ac-seed-000022` did in Wave 1. |

The Wave 1 pattern continues at a lower rate: 4 of the 7 distinct flagged values are extra
identifiers given to the persona beyond `labels_required` (Wave 1 reported 7 of 12).

### V20

- `fable_014` `ac-seed-000286`: `no PHONE has a wintel prefix, the persona's carrier (found ['viettel'])`.
  Benign. The only PHONE in the record is the scammer's masked number; the persona's own phone is
  not in `labels_required` and does not appear.

### Items for human review (not validator findings)

Reported by the subagents themselves; none raised a fatal or a warning. Eight of the twelve
subagents (`011`, `012`, `013`, `016`, `017`, `019`, `020`, `021`) reported nothing beyond the
confirmation line.

- **`fable_020` confirmation line said 7 records.** The file holds all 8 assigned records in item
  order and all 8 pass; the count in the reply was wrong, not the output.
- `ac-seed-000288` (`fable_014`): the scenario asks for an English translation; `code_switch` is none, so the record stays in Vietnamese with an unaccented form-ready block. Date of birth and e-mail are invented.
- `ac-seed-000290` (`fable_014`): "khong co an tich" is tagged CRIMINAL_RECORD. Reviewer: confirm a no-record statement should carry that label.
- `ac-seed-000396` (`fable_018`): the pack date 27/02/2026 cannot be Quốc khánh, so it is the date the holiday schedule was announced.
- `ac-seed-000394` (`fable_018`): the obfuscated phone (`+84 793.5o9.o28`) belongs to the pack's other person, Vũ Xuân Long; the Facebook nick is dropped to stay within 5 pieces and 60 words.
- `ac-seed-000328` (`fable_015`): invented employee code `NV04172` (OTHER_ID) and illness "sốt siêu vi" (HEALTH); neither raised C05.
- `ac-seed-000324` (`fable_015`): apartment code `B-1207` is tagged `NEG:other`, not ADDRESS.
- `ac-seed-000454` (`fable_022`): the pack date is restyled as log timestamps, each tagged as one `non_dob_date` including the time.
- `ac-seed-000462` (`fable_022`): the citizen ID appears once complete in spaced form and once split in plain form for `num_fmt: mixed`; the judicial record is reported as "matched" with no content, to avoid a CRIMINAL_RECORD piece; the pack's second person is unused.
- `ac-seed-000460` (`fable_022`): the relative's phone appears as the last three digits only.
- `ac-seed-000472` (`fable_022`): the carrier is a CSV table, not the SQL script the scenario describes.
- `ac-seed-000474` (`fable_022`): written as a teencode chat message, not a guidance document, following the card's format.
- Pack codes restyled to lowercase to follow `casing`: `ac-seed-000308` (`fable_015`), `000292`, `000304` (`fable_014`).
- Scenario details dropped to respect `density: single` or the medium 5-piece cap: `ac-seed-000286`, `000300`, `000306` (`fable_014`); `000312`, `000316`, `000324`, `000330` (`fable_015`); `000382`, `000388` (`fable_018`); `000456`, `000468`, `000472` (`fable_022`). In `000468` this removes the "Thành / thành phố" name collision the scenario was built around.
- `ac-seed-000380` (`fable_018`): the e-mail has no sender name or address, to stay PII-free.
- Close to a length ceiling: `ac-seed-000328` (about 57 of 60 words).

### Run checks

| Check | Result |
|---|---|
| Agent definition loaded | Yes. All 12 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. Every request in all 12 subagent transcripts carries `"model":"claude-fable-5-2"` and `"effort":"high"`, including the two retry rounds. No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 12 files and both retry patches. |
| Off-task content in records | None found (keyword scan of all 12 outputs for plugin, tool and session terms). |

The subagent context was not re-read this wave; the Wave 1 note on the MCP-instructions block still
applies to this session's setup.

Subagent cost: 34k–48k tokens and 2.2–4.1 minutes per batch.

---

## Re-check after the tool changes (2026-12-05, WAVE_PLAN §8)

`python3 dataset/tools/wave_check.py check Fable20261205 1 22` with the changed validator and converter:
**176 / 176 records pass**, the same records as before. No generated text was changed.

- The `.jsonl` files of both waves were converted again. Every record now carries
  `provenance.value_pack_id`, `batch_id`, `effort: high` and `prompt_version: v1`.
- No `C05` is within two characters of a pack value, so the new fatal case does not fire. The 19
  distinct values split into 8 where the pack has another value of that label and 11 where it has
  none.
- Planted name collisions, reported for the first time: **24 of 44 kept**. In 8 records the name is
  in the text and the ordinary word is not (`ac-seed-000052`, `000082`, `000104`, `000240`, `000258`,
  `000270`, `000342`, `000422`; Wave 1 and 2 ran before prompt rule 2 required it). In 12 the name is
  not in the text, which comes from the card.
- The two Wave 2 records retried for V11 pass in their first version under the new rule. Their
  rewritten text was kept.
- **Tag fix needed in review, `ac-seed-000290` (`fable_014`):** it tags "khong co an tich" as
  CRIMINAL_RECORD. The label guide now says a clean result is not tagged (decided 2026-12-05, prompt
  v2). The text is fine; the reviewer removes that one tag. It is the only CRIMINAL_RECORD span on a
  clean result in the 352 records of both halves so far; the other five state a conviction.

---

## Wave 3 — `fable_023`–`fable_034` (2026-12-05, first wave on prompt v2)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 12 concurrent subagents.
`wave_check.py preflight 23 34` passed before launch. Checked with
`python3 dataset/tools/wave_check.py check Fable20261205 23 34`.

**Result: 96 / 96 records pass** (94 on the first attempt, 2 after retry round 1). No record is `NEEDS_RERUN`.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_023` | 8 | 8 | 8 | 0 | 1 × C05 |
| `fable_024` | 8 | 8 | 8 | 0 | 2 × C05, 1 × V20, 1 × PACK |
| `fable_025` | 8 | 8 | 8 | 0 | 2 × V10 |
| `fable_026` | 8 | 8 | 8 | 0 | 1 × V10 |
| `fable_027` | 8 | 7 | 8 | 1 | 1 × V10 |
| `fable_028` | 8 | 8 | 8 | 0 | — |
| `fable_029` | 8 | 8 | 8 | 0 | 3 × C05, 1 × V10 |
| `fable_030` | 8 | 7 | 8 | 1 | 2 × C05 (one number under two labels), 1 × PACK, 2 × V10 |
| `fable_031` | 8 | 8 | 8 | 0 | 1 × C05, 1 × V10 |
| `fable_032` | 8 | 8 | 8 | 0 | 2 × V10 |
| `fable_033` | 8 | 8 | 8 | 0 | — |
| `fable_034` | 8 | 8 | 8 | 0 | 1 × V10 |
| **Total** | **96** | **94** | **96** | **2** | **9 × C05, 1 × V20, 2 × PACK, 11 × V10** |

### Retry log

| Batch | Round | `axis_card_id` | Line sent back | Outcome |
|---|---|---|---|---|
| `fable_027` | r1 | `ac-seed-000578` | `INTEGRITY axis_card_id set/order mismatch: got [7 ids], want [8 ids]` (the full line, with the request to write only the missing record) | The first output held 7 of the 8 items and its reply said "7 records". The same subagent wrote the missing record into `retries/fable_027_r1.json`; merged with `wave_check.py merge Fable20261205 27 1`. The other 7 records compared equal before and after the merge. |
| `fable_030` | r1 | `ac-seed-000630` | `F V18 ac-seed-000630: PHONE masked '84706***017' is not consistent with +84706489017`, plus one sentence saying the check reads a masked phone in its 0-leading form or with a written +84 | Rewritten by the same subagent into `retries/fable_030_r1.json`; merged with `wave_check.py merge Fable20261205 30 1`. The only change is the plus sign (`+84706***017`). The other 7 records compared equal before and after the merge. |

**The V18 failure is a validator gap, not a wrong value.** `84706***017` agrees digit for digit with
`+84706489017` (84706 · 489 · 017). `vipii.py` turns a leading `+84` of a masked or partial phone
into `0` before comparing, but only when the plus sign is written, so a bare `84…` mask is compared
against `0706489017` and fails. A bank SMS system showing `84706***017` is a realistic surface. The
first version of the record differs from the stored one by that one character.

**Fixed after the wave (2026-12-05, WAVE_PLAN §8).** V18 now reads a masked or partial phone against
both the `0` form and the `84` form of its number, so `84706***017` passes and a mask with a wrong
digit (`84706***018`, `84707***017`) still fails. The first version of `ac-seed-000630` passes under
the changed check; the stored record keeps its rewritten text (`+84706***017`). All existing batches
were validated again with the change: Seed A 374 / 374 (`fable_001`–`fable_047`) and Seed B 376 / 376
(`gemini_001`–`gemini_047`), the same results as before.

**The omission in `fable_027`** is the first in 272 Seed A records. `ac-seed-000578` is the batch's
only zero-density item of medium length (about 170 words, a maintenance notice). The subagent's count
in its reply was accurate, so the reply line is a usable early signal: a count below the batch size
means a missing item.

### C05 audit (prompt v2: an extra identifier for the persona is a defect)

**No defect.** All 9 lines are values of people the pack does not cover, and no record gives the
persona an identifier beyond its pack. None of the six packs has `OTHER_PEOPLE`, so nobody was
invented ahead of a pack person. No value is within two characters of a pack value (that case is now
fatal in `convert`, and none fired). Waves 1–2 on prompt v1: 11 of 19 distinct values were extra
identifiers for the persona.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_023` | `ac-seed-000482` | BANK_ACCOUNT `680427719356` | the invented recipient of a rent transfer in the statement |
| `fable_024` | `ac-seed-000508` | BANK_ACCOUNT `682041957308` | the account the scam caller told the persona to pay into |
| `fable_024` | `ac-seed-000508` | PHONE `+84586203947` | the scam caller's number |
| `fable_029` | `ac-seed-000612` | BANK_ACCOUNT `045827196630` | invented payroll row 2 |
| `fable_029` | `ac-seed-000612` | BANK_ACCOUNT `19036274518307` | invented payroll row 4; only the last 4 digits are in the text, the full value exists only as `normalized` |
| `fable_029` | `ac-seed-000622` | EMAIL `thaovy.dang93@gmail.com` | the invented sister the persona forwards the bill to |
| `fable_030` | `ac-seed-000628` | PHONE `+84347915268` and BANK_ACCOUNT `0347915268` | the invented second row of the COD table; one number used as phone and account, as the pack note prescribes for the persona's own row |
| `fable_031` | `ac-seed-000636` | PHONE `+84868317492` | the invented friend the shop may call |

### V20, PACK and V10

- **V20** `ac-seed-000508` (`fable_024`): `no PHONE has a viettel prefix, the persona's carrier (found ['vietnamobile'])`. Benign. The only PHONE is the scam caller's; the pack gives the persona no phone and none is stated.
- **PACK** `ac-seed-000498` (`fable_024`): IP_ADDRESS `10.24.136.57` is the invented officer's workstation; the pack IP `123.208.177.50` is used intact as the citizen's.
- **PACK** `ac-seed-000648` (`fable_030`): OTHER_ID `BN61607934` is an invented patient code for the pack's other person La Thị Nga, whose pack entry has no code.
- **V10** `density=medium expects 2-5 distinct PII pieces`: 11 records. Found 6: `ac-seed-000518`, `000584`, `000616`, `000640`, `000642`, `000682`, `000684`, `000726`. Found 7: `000534`, `000552`, `000656`. In seven of them (`000518`, `000534`, `000584`, `000642`, `000656`, `000682`, `000684`) the subagent's notes say it held the record to 5 pieces, so the model and the validator count differently, most likely on a second form of one value (partial tail, masked repeat) or a second person. Waves 1–2 had 11 such lines in 176 records; this is 11 in 96. The earlier sections of this report did not list V10.

### Planted name collisions

**17 of 18 kept; none lost its word.** `ac-seed-000528` (`fable_025`, Mai / ngày mai) has no name in the
text: its card is `density: single` with a label other than PERSON, so this comes from the card. Under
prompt v1, 8 of the 32 records that named the person dropped the ordinary word. `ac-seed-000634`
(`fable_030`) keeps "ngay mai" in Vietnamese inside an English-carrier text for this rule.

### Items for human review (not validator findings)

From the subagents' notes files (`fable_023.notes.md`–`fable_034.notes.md`, and the two under
`retries/`). All 12 wrote one line for every record; `wave_check.py check` prints them in full. The
lines a reviewer most needs:

- **Pack attribute replaced or restyled.** `ac-seed-000672` (`fable_031`): marital status written "độc thân" instead of the pack's "Đã kết hôn" because the scenario is a pre-marriage certificate, and the pack spouse appears as fiancé (rule 5 allows the attribute change). `ac-seed-000510` (`fable_024`): pack JOB_TITLE "kế toán" written in English as "accountant", and a second JOB_TITLE "freelance web designer" taken from the scenario. `ac-seed-000700` (`fable_033`): scenario says "đạo Thiên Chúa", pack value "Công giáo" used. `ac-seed-000554` (`fable_026`): pack amount "533.000đ" written "533.000 VND". `ac-seed-000620` (`fable_029`): the pack amount is used as a total, not a per-card fee.
- **Details invented for the persona that rule 6 allows** (free-text details, a username, an internal code): dates of birth in `ac-seed-000552` and `000636`; usernames in `000530`, `000564`, `000566`, `000674`; OTHER_ID in `000486` (student code) and `000724` (party card number); IMEI and IP in `000616`; HEALTH in `000526`, `000656`, `000658`; ethnicity "Kinh" in `000698`, `000706`. None raised C05.
- **Tagging calls the subagent marked as arguable.** "nợ nhóm 3" tagged FINANCIAL_INFO in `ac-seed-000594` and `000630`. `000602`: only the sentence is CRIMINAL_RECORD; "xoa an tich" and the probation phrase are untagged. `000566`: BIOMETRIC surface is "khuôn mặt khớp 0.9731". `000482`, `000544`: total spending and monthly rent tagged `NEG:amount`, not FINANCIAL_INFO. `000622`: the amount owed tagged FINANCIAL_INFO. `000476`: Viettel tagged `NEG:provider_org` although it is the invented staff's employer. `000600`: "qua đời" / "tử vong" untagged. `000704`: "Tây Ninh" tagged `NEG:place_name`, not ADDRESS. `000722`: "bình thường" tagged `NEG:name_as_word`, not HEALTH. `000636`: "ngày mai" tagged `NEG:name_as_word`.
- **`ac-seed-000612` (`fable_029`):** payroll row 3 (an invented person) deliberately repeats the persona's own account number as the "duplicate" case and is tagged as a complete BANK_ACCOUNT under the other name.
- **Scenario bent to the card's format.** SQL seed file to JSON or CSV: `ac-seed-000538`, `000650`, `000584`. Sample code to a chat message: `000540`, `000558`. E-mail to chat or Zalo: `000640`, `000664`, `000670`. Official letter or system e-mail to a relayed or forwarded e-mail in chat register: `000476`, `000622`. OCR scan to a clean form: `000674`. Translation request to a carrier log: `000690`. Online form to a chat message: `000614`.
- **Above the density range and said so in the notes** (overlapping density, not flagged by V10): `ac-seed-000602` (7 pieces), `000672` (9), `000714` (6). In each the required labels alone exceed 5.
- **Scenario details dropped for `density: single` or the 5-piece cap:** `ac-seed-000484`, `000486`, `000488` (`fable_023`); `000502` (`fable_024`); `000518`, `000522`, `000528`, `000532` (`fable_025`); `000538` (`fable_026`); `000564`, `000572`, `000584` (`fable_027`); `000588`, `000592`, `000598`, `000600` (`fable_028`); `000630`, `000642`, `000644`, `000648` (`fable_030`); `000650`, `000652`, `000656`, `000668` (`fable_031`); `000658`, `000682`, `000684`, `000690` (`fable_032`); `000696`, `000698`, `000700`, `000702`, `000706`, `000712` (`fable_033`); `000716`, `000722`, `000724` (`fable_034`). `000696` leaves out the scenario's explicit statement of sexual orientation because the card's one label is RELIGION.
- **Close to the short ceiling of 60 words:** `ac-seed-000506`, `000720` (about 56); `000604` (55); `000502`, `000540`, `000554`, `000592`, `000616`, `000634`, `000644`, `000728` (54); `000526`, `000696`, `000706` (53).

### Run checks

| Check | Result |
|---|---|
| Agent definition loaded | Yes. All 12 launches resolved `fable-seed-generator`, from a session opened after the v2 rebuild of the agent file. |
| Pinned model resolved | Yes. Every request in all 12 subagent transcripts carries `"model":"claude-fable-5-2"` and `"effort":"high"`, including the two retry rounds. No per-launch model override was passed. |
| Prompt version | `provenance.prompt_version` is `v2` in all 96 records (`prompt_versions.json`: `current: v2`). |
| JSON parses on the first attempt | Yes, all 12 files and both retry patches. |
| Notes files | 12 of 12, plus one for each retry. |
| Off-task content in records | None found (keyword scan of all 12 outputs for plugin, tool and session terms). |
| MCP-instructions block | Still present: "MCP Server Instructions" occurs in all 12 transcripts. The wave was launched from a session with its connectors on, as Waves 1–2 were. The `research-superpowers` hook text occurs in none. |

Subagent cost: 38k–52k tokens and 2.6–4.4 minutes per batch; the retries took 9 and 30 seconds.

While this wave was being checked, another session wrote `fable_035`–`fable_047` (the Wave 4 range)
into this folder. Those files are not covered by this section.

---

## Wave 4 — `fable_035`–`fable_047` (2026-12-05)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 13 concurrent subagents,
prompt v2. `wave_check.py preflight 35 47` passed before launch. Checked with
`python3 dataset/tools/wave_check.py check Fable20261205 35 47`.

Wave 4 was launched while Wave 3 (`fable_023`–`fable_034`) was still running in another session, and
the two waves were checked separately. After both finished, a combined pass over `fable_001`–`fable_047`
(merged, converted and validated as in WAVE_PLAN §6.5, on a scratch copy outside the repo) gave
**374 / 374 pass** with no fatal line. It shows 4 × V15 and 2 × V16 that the per-batch runs do not;
none is in a Wave 4 batch:

- V15 (a value also used by another persona): `ac-seed-000386` and `000394` (`fable_018`),
  `000556` (`fable_026`), `000664` (`fable_031`). Not audited here.
- V16 (English carrier with a high Vietnamese share): `ac-seed-000244` (`fable_011`) and `000266`
  (`fable_013`), the two Wave 2 records rewritten for V11.

**Result: 102 / 102 records pass**, all on the first attempt. No retry round, no `NEEDS_RERUN`.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_035` | 8 | 8 | 8 | 0 | 1 × C05, 1 × V10 |
| `fable_036` | 8 | 8 | 8 | 0 | 2 × C05, 2 × PACK, 2 × V10 |
| `fable_037` | 8 | 8 | 8 | 0 | — |
| `fable_038` | 8 | 8 | 8 | 0 | 4 × V10 |
| `fable_039` | 8 | 8 | 8 | 0 | — |
| `fable_040` | 8 | 8 | 8 | 0 | 1 × V10 |
| `fable_041` | 8 | 8 | 8 | 0 | 1 × V10 |
| `fable_042` | 8 | 8 | 8 | 0 | — |
| `fable_043` | 8 | 8 | 8 | 0 | — |
| `fable_044` | 8 | 8 | 8 | 0 | — |
| `fable_045` | 8 | 8 | 8 | 0 | 1 × PACK |
| `fable_046` | 8 | 8 | 8 | 0 | 1 × V10 |
| `fable_047` | 6 | 6 | 6 | 0 | 2 × C05 (1 distinct value) |
| **Total** | **102** | **102** | **102** | **0** | **5 × C05 (4 distinct values), 10 × V10, 3 × PACK; no V20** |

### C05 audit

No C05 is a defect. `convert` rejected nothing, so no value is within two characters of a pack value.
All four flagged values belong to people the pack does not cover; **none is an extra identifier for
the persona**, the case prompt v2 rule 6 forbids (Waves 1–2 had 11 such values).

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_035` | `ac-seed-000746` | EMAIL `lehanh.hr@kimphatfood.vn` | the invented recruiter, chị Hạnh (written obfuscated). The pack has no EMAIL; the persona's own contact is a placeholder |
| `fable_036` | `ac-seed-000764` | EMAIL `nhung.lo@luatdongtam.vn` | the invented law-office assistant who writes the e-mail. The persona's pack EMAIL is used intact |
| `fable_036` | `ac-seed-000764` | EMAIL `quan.td@luatdongtam.vn` | the invented lawyer who receives it |
| `fable_047` | `ac-seed-000998` | BANK_ACCOUNT `19035827416019` | the unnamed landlord's receiving account (the persona is the tenant); appears twice |

### PACK warnings

| Batch | Card | Line | Reading |
|---|---|---|---|
| `fable_036` | `ac-seed-000744` | `DATE_OF_BIRTH 1967-03-14 not in pack` | The persona's own date of birth, invented in full. The pack lists dates of birth only for its two other people. Rule 6 allows a date of birth as a free-text detail |
| `fable_036` | `ac-seed-000772` | `DATE_OF_BIRTH 1961 not in pack` | The persona's birth year ("sinh năm 1961"); agrees with the pack ID `079061…` and username `tainguyen_61` |
| `fable_045` | `ac-seed-000966` | `OTHER_ID 'NV-30572' not in pack` | Staff ID of the invented call handler, Đỗ Minh Khang |

Invented persona dates of birth that raised no line: `ac-seed-000966` (14/09/1982), `000764` (2008),
`000748` ("sn 1991").

### V10 (medium density, more than 5 pieces)

Ten records, all `density: medium`. Recounted with the complete and the masked, partial or obfuscated
form of one value taken as one piece:

| Batch | Card | Validator count | One value, one piece | What is counted twice |
|---|---|---:|---:|---|
| `fable_035` | `ac-seed-000754` | 6 | 5 | plate, partial `865.10` and complete |
| `fable_036` | `ac-seed-000744` | 7 | **6** | old ID, OCR misread and corrected value |
| `fable_036` | `ac-seed-000770` | 6 | 5 | bank account, spaced and masked |
| `fable_038` | `ac-seed-000806` | 7 | 5 | licence (last 4) and e-mail (masked) |
| `fable_038` | `ac-seed-000810` | 6 | 4 | two card numbers, each also as last 4 |
| `fable_038` | `ac-seed-000812` | 6 | 5 | card number, last 4 |
| `fable_038` | `ac-seed-000816` | 6 | 5 | card number, last 4 |
| `fable_040` | `ac-seed-000848` | 6 | 4 | phone (last 4) and e-mail (`[at]`) |
| `fable_041` | `ac-seed-000870` | 7 | 5 | phone, as tail, complete and spelled out |
| `fable_046` | `ac-seed-000988` | 7 | 5 | phone (masked) and patient code (last 4) |

- Nine of the ten are within the 2–5 limit once a value is counted once. `_distinct_pii_pieces` in
  `vipii.py` keys a span that carries a ref by the ref, so a second form of a value already written
  complete counts as a new piece. In `000754` the two forms also differ in `normalized`
  (`49-P2 865.10` on the partial, `49P286510` on the complete). The validator was not changed.
- **`ac-seed-000744` is over the limit by any count (6):** name, date of birth, old ID and three
  CRIMINAL_RECORD spans for one conviction (the expunged status, the offence, the sentence).
  `ac-seed-000870` reaches 5 only because its two ADDRESS spans (pre- and post-2025 wording of one
  address) are two pieces. Reviewer: accept or send back.

### Planted name collisions

**12 of 15 kept.** No record has the name in the text without the ordinary word, the case rule 2 of
prompt v2 addresses (8 such records in Waves 1–2). The three lost ones have no name in the text,
which comes from the card (`density: single`, PERSON not required):

- `ac-seed-000836` (`fable_039`), Thái / Thái Bình
- `ac-seed-000922` (`fable_043`), Tài / tài khoản
- `ac-seed-000926` (`fable_043`), Hải / Hải Phòng. The text still has "hai san" tagged
  `NEG:name_as_word` and "Hai Phong" tagged `NEG:place_name`, with no PERSON beside them.

### Items for human review (not validator findings)

From the subagents' notes files. All 13 wrote one, and none is the single word `none`; the full text
is in `fable_NNN.notes.md`. `fable_036` added two lines to its confirmation reply (the notes path and
that it ran no validator); the other twelve replied with the confirmation line only.

- **CRIMINAL_RECORD on an expunged conviction.** `ac-seed-000744` and `000748` (`fable_036`) and
  `000738` (`fable_035`) tag "đã được xóa án tích" as CRIMINAL_RECORD, and `000752` (`fable_035`)
  includes it in the conviction span. The v2 label guide covers a clean result ("không có án tích",
  left untagged in `000738`) but not an expunged one. Reviewer: decide, as for `ac-seed-000290`.
- **Tagging that could have gone the other way** (as flagged by the subagents):
  - FINANCIAL_INFO against `NEG:amount`: `ac-seed-000816` (statement totals as amounts), `000846` (overdue premium as debt), `000976` (commission as earnings), `000998` (rent as the room's price), `000804` (hospital debt against co-payments).
  - `ac-seed-000770`: "face match 0.93" tagged BIOMETRIC beside "face video".
  - `ac-seed-000966`: JOB_TITLE "trưởng ca" on a writer who is not named.
  - `ac-seed-000746`, `000748`, `000986`: the position applied for is left untagged, the current role is tagged.
  - `ac-seed-000784`: "2 vk ck e" left untagged, not MARITAL_STATUS.
  - `ac-seed-000782`, `000892`: the carrier is tagged `NEG:provider_org` although it is also the writer's employer.
  - `ac-seed-000864`: blurred form fields written as "[chữ mờ, chưa đọc được]" and tagged `NEG:placeholder`.
  - `ac-seed-000868`: the sale name "6.6" tagged `NEG:non_dob_date`. `ac-seed-000990`: cell-site codes tagged `NEG:other`.
  - `ac-seed-000796`: the health-insurance code carries one HEALTH_INSURANCE tag, not a dual tag with SOCIAL_INSURANCE.
- **Scenario bent to the card's format or register:** `ac-seed-000758`, `000766` (owner's Zalo message, not the fine notice); `000738` (CSV register extract, not a scan); `000754`, `000806` (e-mail about the accident report); `000790` (carrier's intake receipt, not the son's e-mail); `000848`, `000830` (Python snippet, not CSV or JSON); `000892`, `000900`, `000874`, `000938` (police request, paper notice or log relayed inside a ticket or internal e-mail); `000904`, `000838`, `000872` (policy or notice retold as a chat message); `000952` (log lines only); `000976`, `000988` (one message, not an exchange).
- `ac-seed-000944` (`fable_044`): heavy code-switching done by alternating Vietnamese and English sentences in a police letter, which the subagent calls unusual.
- `ac-seed-000982` (`fable_046`): the scam caller's number and account are mentioned without values, against the scenario line, to keep `density: single`.
- `ac-seed-000990` (`fable_047`): IMEIs left plain although `num_fmt` is dotted; the persona appears in two rows, so four of her values are tagged twice.
- `ac-seed-000004` (`fable_047`): English text with no Vietnamese word, so `diacritics` has nothing to act on (no V11 finding under the v2 rule).
- `ac-seed-000810` (`fable_038`): pack cards in a test-data file are tagged `disclosed: true`, as rule 5 says; account, e-mail and citizen ID are placeholders.
- Pack code renamed to fit the scene: `ac-seed-000840` ("Mã PH" for a student code), `000976` ("mã đại lý" for a subscriber code), `000940` (IMEI-shaped DEVICE_ID as a TV serial).
- Pack values restyled to follow `casing` or `num_fmt`: `ac-seed-000758`, `000766`, `000806` (lowercase plates); `000752`, `000932` (dashed citizen IDs); `000796`, `000764`, `000804` (dotted or spaced insurance codes); `000942` (lowercase ticket code).
- Pack date that is not a holiday reused as another date: `ac-seed-000868`, `000874`, `000900`, `000996`.
- Invented people with names only or with free-text details: `ac-seed-000754` (Quyên), `000802` (Thảo), `000820` (Lê Quốc Dũng), `000850` (Dr. Lê Thị Hồng Vân), `000892` (Quyên, Hải Yến), `000748` (Diệp).
- Scenario details dropped to respect `density: single` or the medium 5-piece limit: `ac-seed-000730`, `000742`, `000750` (`fable_035`); `000762`, `000778` (`fable_036`); `000768`, `000784`, `000786`, `000790` (`fable_037`); `000818`, `000822`, `000824`, `000828`, `000836` (`fable_039`); `000850`, `000852` (`fable_040`); `000856`, `000858`, `000866` (`fable_041`); `000888` (`fable_042`); `000922`, `000926` (`fable_043`); `000932`, `000944`, `000946` (`fable_044`); `000952`, `000958`, `000970` (`fable_045`); `000974`, `000982` (`fable_046`); `000994` (`fable_047`).
- Close to a length ceiling (subagents' own estimates, about 50–56 of 60 words): `ac-seed-000746`, `000750`, `000752`, `000788`, `000794`, `000800`, `000820`, `000838`, `000844`, `000868`, `000872`, `000880`, `000900`, `000912`, `000938`, `000946`, `000960`, `000986`, `000994`. Of 200 words: `000944` (about 180), `000816` (175), `000892` (174), `000764` (170).

### Run checks

| Check | Result |
|---|---|
| Agent definition loaded | Yes. All 13 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. Every request in all 13 subagent transcripts carries `"model":"claude-fable-5-2"` and `"effort":"high"` (8–9 requests each). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 13 files. |
| Notes files | 13 of 13 written. |
| Provenance | All 102 converted records carry `prompt_version: v2`, `effort: high`, `model: claude-fable-5-2`. |
| Off-task content in records | None found. A keyword scan of the 13 outputs for plugin, tool and session terms hit twice, both in-scene ("TMCP" in a bank's name, "sessions" in a log message). |

The session that launched this wave had its MCP connectors on, so the "MCP Server Instructions" block
noted under Wave 1 is in all 13 transcripts. The `research-superpowers` SessionStart text is in none.

Subagent cost: 36k–55k tokens and 2.4–4.8 minutes per batch.

---

## Wave 5 — `fable_048`–`fable_058` (2026-12-05, first long wave)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 11 concurrent subagents,
prompt v2. `wave_check.py preflight 48 58` passed before launch. Checked with
`python3 dataset/tools/wave_check.py check Fable20261205 48 58`.

**Result: 23 / 23 records pass** (22 on the first attempt, 1 after retry round 1). No record is
`NEEDS_RERUN`. 22 records are long (257–545 whitespace words) and one is short (`ac-seed-001000`,
56 words, the short item of mixed batch `fable_048`).

A combined pass over `fable_001`–`fable_058` (merged, converted and validated as in WAVE_PLAN §6.5, on
a scratch copy outside the repo) gave **397 / 397 pass** with no fatal line. Its cross-batch lines are
the ones the Wave 4 section lists (4 × V15, 2 × V16); none is in a Wave 5 batch.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_048` | 3 | 3 | 3 | 0 | — |
| `fable_049` | 2 | 2 | 2 | 0 | 1 × V10 |
| `fable_050` | 2 | 2 | 2 | 0 | 3 × C05 (2 distinct values) |
| `fable_051` | 2 | 2 | 2 | 0 | 1 × V10 |
| `fable_052` | 2 | 1 | 2 | 1 | 2 × V10 |
| `fable_053` | 2 | 2 | 2 | 0 | 1 × V10 |
| `fable_054` | 2 | 2 | 2 | 0 | 8 × C05, 40 × PACK |
| `fable_055` | 2 | 2 | 2 | 0 | 1 × C05, 1 × PACK |
| `fable_056` | 2 | 2 | 2 | 0 | — |
| `fable_057` | 2 | 2 | 2 | 0 | — |
| `fable_058` | 2 | 2 | 2 | 0 | 1 × V10 (overlapping pattern) |
| **Total** | **23** | **22** | **23** | **1** | **12 × C05 (11 distinct values), 41 × PACK, 6 × V10; no V20** |

### Retry log

| Batch | Round | `axis_card_id` | Lines sent back | Outcome |
|---|---|---|---|---|
| `fable_052` | r1 | `ac-seed-000106` | `F V18 ac-seed-000106: split group #a: fragments ['84', '852434150', … six times] do not rebuild +84852434150` and `F V18 ac-seed-000106: split group #b: fragments ['84', '566539207', '84', '566539207'] do not rebuild +84566539207` (both full lines), plus one sentence saying the check joins the digits of every piece under one ref and compares them with the phone's 0-leading form | Rewritten by the same subagent into `retries/fable_052_r1.json`; merged with `wave_check.py merge Fable20261205 52 1`. `ac-seed-000114` compared equal before and after the merge. |

The first version was a line-item CSV export with the phone in two columns, `phone_cc` (`+84`) and
`phone_number` (`852434150`), and one ref reused on every row of the same person. It failed on two
counts:

- **One ref over several occurrences.** The validator joins all pieces that share a ref, so six rows
  under `#a` gave twelve fragments. The prompt's split rule ("tag each piece with the same ref") does
  not say that a second occurrence of the value needs a new ref. Seed B met the same rule from the
  other side (`gemini_029`, `ac-seed-000601`: one ref per row).
- **Country-code split.** V18 rebuilds a split PHONE only in its `0` form, so `+84` + `852434150`
  fails with every digit right. This is the split-form counterpart of the masked-phone gap fixed
  after Wave 3 (WAVE_PLAN §8), and the same failure as Seed B's `gemini_024` (`ac-seed-000489`,
  `+84388` / `442566`). A country-code column next to a subscriber-number column is a realistic
  export layout.

**The country-code split was fixed after the wave (2026-12-05, WAVE_PLAN §8).** V18 now rebuilds a
split PHONE against both the `0` form and the `84` form of its number. One ref over several
occurrences still fails, and so does a wrong digit: the first version of `ac-seed-000106` fails as
before with its one ref per person, passes when each row gets its own ref, and fails again with one
digit of a subscriber piece changed (checked on scratch copies). The stored record keeps its
rewritten text. All batches were converted and validated again with the change, into a scratch
folder: Seed A 397 / 397 and Seed B 376 / 376 (`gemini_001`–`gemini_047`), with validator output
identical to the run before the change.

The rewrite has three phone columns: `phone_e164` (complete, `+84852434150`) and `phone_prefix` /
`phone_subscriber` (`0852` + `434150`), with one ref per row (`#a`–`#f` for the persona's six rows,
`#g`–`#h` for Hồ Văn Quý's two). The subagent's note calls the layout "slightly redundant". The
pre-retry text of the record is not kept in the batch file.

### C05 audit

No C05 is a defect. `convert` rejected nothing, so no value is within two characters of a pack value.
All eleven flagged values belong to people the pack does not cover; **none is an extra identifier for
the persona**. In all four records every pack value of the persona is in the text intact.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_050` | `ac-seed-000044` | EMAIL `tuan.dq@lumipay.vn` | the invented ticket requester, Đặng Quốc Tuấn (Android developer). The persona is the app user in the log; his pack EMAIL is used intact |
| `fable_050` | `ac-seed-000044` | PHONE `+84943718256` | the same requester; appears twice. The pack has no PHONE |
| `fable_054` | `ac-seed-000136` | PHONE `+84978354106` | the invented technician, Đỗ Minh Tiến, who gives his own number in the chat. The persona's pack PHONE is used intact |
| `fable_054` | `ac-seed-000150` | EMAIL × 7 (`kimoanh.tran04@gmail.com`, `baopq.2004@outlook.com`, `thanhtruc2310@yahoo.com`, `myduyen.nt04@gmail.com`, `thuha.trinh03@gmail.com`, `locdv2004@gmail.com`, `phongtd.2601@gmail.com`) | seven of the 19 invented student rows of the CSV test file (rows 4–22). Rows 1–3 are the persona and the pack's two other people, with their pack e-mails |
| `fable_055` | `ac-seed-000158` | EMAIL `hang.trinhthu88@gmail.com` | the invented insurance agent, Trịnh Thu Hằng, in the `Đến:` header. The persona's pack EMAIL is the `Từ:` address |

**C05 misses a value that has no digit.** `ac-seed-000150` has 19 invented e-mail addresses and C05
lists seven, the seven that contain a digit. The check passes a span when its digit string is among
the pack's digit strings (`vipii.py`, `card_issues`: `{n, n.lower(), digits(n)} & allowed`), and both
sides contain the empty string as soon as one pack value has no digit (here `nhan.le@gmail.com` and
the two names). So a digit-free value is never compared with the pack: it gets neither the warning
nor the fatal "differs from the pack value in N character(s)" line. Measured read-only over
everything generated so far, with the empty string taken out of the comparison:

- Seed A: 14 values would get a C05 warning that do not get one now, all EMAIL, none within two
  characters of a pack value. Twelve are the other invented students of `ac-seed-000150`
  (`yenvy.nh@icloud.com`, `triet.dangminh@gmail.com`, `giahuy.bui@gmail.com`, `hanlam.ngoc@gmail.com`,
  `kietdt.it@gmail.com`, `synguyen.ho@gmail.com`, `khoa.phananh@outlook.com`, `baongoc.ly@icloud.com`,
  `hongnhung.cao@gmail.com`, `nghia.nguyentrong@gmail.com`, `camtu.luong@gmail.com`,
  `truongmx.cntt@gmail.com`). Two are in Wave 3: `quyen.lt@viettel.com.vn` and
  `hanh.dtm@viettel.com.vn`, the `Từ:` and `Đến:` addresses of `ac-seed-000476` (`fable_023`).
- Seed B (`gemini_001`–`gemini_047`): none.

No result changes: no record would fail. The wave was checked with the gap in place, so the table
above shows the 12 lines printed then; the 12 unflagged addresses were audited by hand and are, like
the seven, invented student rows.

**Fixed after the wave (2026-12-05, WAVE_PLAN §8).** The digit comparison was wider than the empty
string: any e-mail, passport, health-insurance code or plate that shared its digits with a pack value
passed without a look at its letters (`thao63@gmail.com` beside a pack `phuc.nguyen63@outlook.com`; a
plate with one letter changed). C05 now compares by digits only the labels whose value is a number
(PHONE and the digit-only identifiers) and compares EMAIL, PASSPORT, HEALTH_INSURANCE and
LICENSE_PLATE by letters and digits. A pack e-mail with one letter changed is now the fatal
"differs from the pack value" line; restyled pack values (upper or lower case, dots, spaces, an
obfuscated e-mail with its `normalized`) still pass. All batches were converted and validated again
with the change, into a scratch folder: Seed A 397 / 397 (`fable_001`–`fable_058`) and Seed B
376 / 376 (`gemini_001`–`gemini_047`), no fatal line, and every stored `.jsonl` compares equal to its
re-converted copy. The only new lines are the 14 C05 warnings listed above, so `wave_check.py check`
now prints 20 C05 for `fable_054` (24 lines and 23 values for this wave) and 3 for `fable_023`.

### PACK warnings

| Batch | Card | Lines | Reading |
|---|---|---|---|
| `fable_054` | `ac-seed-000150` | 19 × `DATE_OF_BIRTH … not in pack` | Dates of birth of the 19 invented student rows |
| `fable_054` | `ac-seed-000150` | 21 × `OTHER_ID … not in pack` | Student codes: 19 for the invented rows, and `22934187` and `20917346` for the pack's two other people (Huỳnh Như Nhàn, Ngô Viết Đức), whose pack entries have no code. The persona's own code `22934130` is the pack value |
| `fable_055` | `ac-seed-000158` | `DATE_OF_BIRTH 1968-08-17 not in pack` | The invented wife and beneficiary, Hoàng Thị Nhàn. The persona's pack date of birth is used intact |

`ac-seed-000150` carries 88 PII spans in 270 words: 22 rows of name, student code, date of birth and
e-mail, 19 of them invented. Its card is `density: dense` and its scenario is a CSV test file, so the
rows are the content. Reviewer: accept, or ask for fewer invented rows.

### V10

Five `density: medium` records, recounted with every form of one value taken as one piece:

| Batch | Card | Validator count | One value, one piece | What is counted more than once |
|---|---|---:|---:|---|
| `fable_049` | `ac-seed-000026` | 6 | 5 | citizen ID, complete and "đuôi 6296" |
| `fable_051` | `ac-seed-000072` | 6 | 5 | passport, complete and spelled out in words |
| `fable_052` | `ac-seed-000106` | 13 | 5 | two phones, complete and split under one ref per row (8 refs); a result of the retry |
| `fable_052` | `ac-seed-000114` | 6 | 5 | citizen ID, complete and "đuôi 1603" |
| `fable_053` | `ac-seed-000122` | 6 | 5 | citizen ID, complete and split into two partition-key fields |

All five are within the 2–5 limit once a value is counted once; the cause is the one given under
Wave 4 (`_distinct_pii_pieces` counts a span with a ref as a new piece).

The sixth line is a different check: `ac-seed-000212` (`fable_058`), `density=overlapping but no
dual-role, adjacent-ID, name-in-handle, or PII-next-to-lookalike pattern found`. The subagent's note
names two overlap features, the phone "directly beside" the hotline and the given name ĐÔNG beside
"Bệnh viện Đa khoa Hà Đông". In the text the phone and the hotline are about 40 characters apart
("… qua số điện thoại +84 586 960 507, thay vì chỉ hướng dẫn tôi gọi lại tổng đài 1900 545458") and
the name and the hospital about 14 ("ông ĐÔNG nhập viện tại Bệnh viện Đa khoa Hà Đông"). Reviewer:
accept as overlapping, or send back.

### Planted name collisions

**1 of 3 kept** (`ac-seed-000158`, Bảo / bảo hiểm, tagged `NEG:name_as_word` in the subject and the
body). No record has the name in the text without the ordinary word. The two lost ones have no name
in the text, which comes from the card (`density: single`, `labels_required: BANK_ACCOUNT`):

- `ac-seed-001000` (`fable_048`), Bình / bình thường. The text keeps "bình thường" tagged
  `NEG:name_as_word`, with no PERSON beside it.
- `ac-seed-000192` (`fable_057`), Phú / Phú Yên. The text keeps "phú yên" tagged `NEG:place_name`.

Two records add a collision of their own around an invented or pack name: `ac-seed-000072`
("Sáng mai" beside Mai) and `ac-seed-000136` ("ngày mai" beside the invented wife Mai).

### Items for human review (not validator findings)

From the subagents' notes files. All 11 wrote one, with a line for every record, and the retry wrote
`retries/fable_052_r1.notes.md`; the full text is in `fable_NNN.notes.md`. `fable_049` added the
notes path, a remark that it ran no validator, and three reviewer points to its confirmation reply
(all three are in its notes file); the other ten replied with the confirmation line only.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-seed-000046`: "người đại diện theo pháp luật" / "Legal representative" left untagged, not JOB_TITLE.
  - `ac-seed-000136`: the speaker labels "Tổng đài viên" / "Kỹ thuật viên" tagged JOB_TITLE.
  - `ac-seed-000122`: the officer's workstation IP tagged with owner person, not org.
  - `ac-seed-000170`: a clean ultrasound finding ("chưa phát hiện bất thường hình thái") tagged HEALTH; each measurement phrase is its own HEALTH tag.
  - `ac-seed-000212`: "viêm đại tràng mạn tính", the pre-existing condition the insurer alleges and the persona disputes, tagged HEALTH.
  - `ac-seed-000176`: HEALTH is one span (the recommended PrEP medication); the tests ordered without a result are untagged.
  - `ac-seed-000026`: the 12-digit number under "mst" dual-tagged NATIONAL_ID+TAX_CODE.
  - FINANCIAL_INFO against `NEG:amount`: `ac-seed-000158` (hospital bill and yearly premium as amounts), `000212` (claimed amount as an amount), `000192` (the statement screenshot untagged, top-ups as amounts), `000026` (one yearly income total as FINANCIAL_INFO).
  - Employer tagged `NEG:provider_org`, not ORGANIZATION: `ac-seed-000170` (the doctor's hospital), `000176` (the clinic), `000212` (the hospital).
  - `ac-seed-000126`: form code `HS02-VC/BNV` tagged `NEG:product_code`. `ac-seed-000150`: course code `INT1340` tagged `NEG:product_code`, class codes untagged. `ac-seed-000196`: scratch-card serial tagged `NEG:other`.
  - `ac-seed-000158`: the scenario's "số hợp đồng" written as "Mã số khách hàng (in trên hợp đồng)" and tagged OTHER_ID.
- **Above the density range and said so in the notes:** `ac-seed-000126` (`fable_053`, overlapping): `labels_required` lists six labels, and the record has exactly those six pieces.
- **Scenario bent to the card's format or register:** `ac-seed-000072` (casual reply e-mail, not a chat with the officer); `000212` (the complaint letter that quotes the insurer's e-mail, not the pasted e-mail); `000150` (the CSV test file itself; the lecturer's script is only alluded to); `000026` (pure CSV, the request to the assistant carried in rows 15–17); `000106` (two recipients, one a store pickup with an empty address column, against "every line has an address"); `ac-seed-001000` (the pack account is the tenant's, so the landlord's receiving account became the account a refund goes to).
- **Pack value moved to another role:** `ac-seed-000206` (the device ID is the persona's own phone, not the stranger's device); `000012` (the pack's look-alike values: `HD2026565599` used as an on-call ticket number, `KM814K` as a quota plan SKU, the date 26/07/2026 restyled as ISO timestamps); `000188` (the pack amount 25.900.000 VND written as the wholesale price of a carton of ten).
- **Pack values restyled to follow `num_fmt`:** `ac-seed-001000` (account dotted in groups of three); `000036` (citizen ID dotted, `048.186.523.810`); `000150` (pack dates as DD/MM/YYYY).
- **Values that never appear complete:** `ac-seed-000026` (bank account only split over two rows); `000106` before the retry (phone only split).
- **Invented people:** `ac-seed-000044` (Đặng Quốc Tuấn, with phone and e-mail); `000072` (officer Trần Quốc Vinh, name only); `000136` (agent Võ Thị Thu Hằng, technician Đỗ Minh Tiến with phone, wife Mai); `000150` (19 student rows); `000158` (agent Trịnh Thu Hằng with e-mail, wife Hoàng Thị Nhàn with date of birth, son Lê Quốc Trung); `000170` (Dr. Phạm Quốc Vinh). `ac-seed-000122` uses the pack's Huỳnh Như Nhàn and invents her username and workstation IP, which raised no line.
- **Free-text details written by the model:** `ac-seed-000126` (POLITICAL_VIEW, party membership); `000158` (HEALTH "mổ thoát vị đĩa đệm", AGE 61); `000212` (three HEALTH values); `000136` (LOCATION as GPS coordinates, as the pack note asks).
- **Scenario details dropped to respect `density: single` or the medium 5-piece limit:** `ac-seed-001000`, `000008` (`fable_048`); `000026` (`fable_049`); `000036` (`fable_050`); `000046` (`fable_051`); `000106`, `000114` (`fable_052`); `000122` (`fable_053`); `000176` (`fable_056`); `000192`, `000196` (`fable_057`); `000206`, `000212` (`fable_058`). In `000206` the persona's name appears only inside the EMAIL and USERNAME tags.
- **English carrier with nothing Vietnamese:** `ac-seed-000036` (`fable_050`), so `diacritics` has nothing to act on (no V11 finding under the v2 rule).
- **Telex slips written on purpose:** `ac-seed-000192` and `000206` ("khoong", "dduowcj").
- **Close to a length ceiling:** `ac-seed-001000` (56 of 60 words). No long record is near its limits by the subagents' estimates.

### Run checks

| Check | Result |
|---|---|
| Agent definition loaded | Yes. All 11 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. Every request in all 11 subagent transcripts carries `"model":"claude-fable-5-2"` and `"effort":"high"` (8–9 requests each; 13 for `fable_052` with its retry). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 11 files and the retry patch. |
| Notes files | 11 of 11 written, plus one for the retry. |
| Provenance | All 23 converted records carry `prompt_version: v2`, `effort: high`, `model: claude-fable-5-2`. |
| Off-task content in records | None found. A keyword scan of the 11 outputs for plugin, tool and session terms hit once, in-scene ("copy nguyên văn từ tool" in a support note of `ac-seed-000044`). |

The session that launched this wave had its MCP connectors on, so the "MCP Server Instructions" block
noted under Wave 1 is in all 11 transcripts. The `research-superpowers` SessionStart text is in none.

Subagent cost: 28k–41k tokens and 1.7–3.4 minutes per batch; the retry took 83 seconds.

## Wave 6 — `fable_059`–`fable_069` (2026-12-05)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 11 concurrent subagents,
prompt v2. `wave_check.py preflight 59 69` passed before launch. Checked with
`python3 dataset/tools/wave_check.py check Fable20261205 59 69`.

**Result: 22 / 22 records pass**, all on the first attempt. No retry round, no `NEEDS_RERUN`. All 22
records are long (280–525 whitespace words). Two are PII-free (`ac-seed-000230`, `ac-seed-000302`).

A combined pass over `fable_001`–`fable_069` (merged, converted and validated as in WAVE_PLAN §6.5, on
a scratch copy outside the repo) gave **419 / 419 pass** with no fatal line. It shows 6 × V15 and
2 × V16. Four V15 and both V16 are the lines the Wave 4 section lists; the two new V15 lines are in
Wave 6 batches:

- `+84339518351` in `ac-seed-000294` (`fable_062`, persona `p-01609`, Hà Thị Hiền), "also used by
  p-00147". It is her own pack phone. The other use is `ac-seed-000460` (`fable_022`), whose pack
  lists Hà Thị Hiền as a relative of its persona `p-00147` with this phone, written there as the
  tail "351". One person in two cards, as the plan made it; not an invented value.
- `1967-03-14` in `ac-seed-000424` (`fable_069`, persona `p-00320`), "also used by p-00918". Both
  are dates of birth the model invented in full for a persona born in 1967: this one, and
  `ac-seed-000744` in Wave 4 (`fable_036`). Two people may share a birthday, so nothing fails, but
  the model picked the same day twice. `ac-seed-000276` also uses 14/03 (intake date 14/03/2025).
  Reviewer: accept, or ask for another day in one of the two records.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_059` | 2 | 2 | 2 | 0 | 1 × V10 |
| `fable_060` | 2 | 2 | 2 | 0 | 2 × C05, 3 × PACK (2 distinct values) |
| `fable_061` | 2 | 2 | 2 | 0 | — |
| `fable_062` | 2 | 2 | 2 | 0 | — |
| `fable_063` | 2 | 2 | 2 | 0 | — |
| `fable_064` | 2 | 2 | 2 | 0 | — |
| `fable_065` | 2 | 2 | 2 | 0 | 1 × C05, 1 × V10 |
| `fable_066` | 2 | 2 | 2 | 0 | 1 × V10 |
| `fable_067` | 2 | 2 | 2 | 0 | — |
| `fable_068` | 2 | 2 | 2 | 0 | 2 × V10 |
| `fable_069` | 2 | 2 | 2 | 0 | — |
| **Total** | **22** | **22** | **22** | **0** | **3 × C05 (3 distinct values), 3 × PACK, 5 × V10; no V20** |

### C05 audit

No C05 is a defect. `convert` rejected nothing, so no value is within two characters of a pack value.
All three flagged values belong to people the pack does not cover; **none is an extra identifier for
the persona**. In both records every pack value of the persona is in the text intact.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_060` | `ac-seed-000256` | BANK_ACCOUNT `65110283947156` | the invented employee Lương Thị Hồng Nhung, row 36 of the payroll log (BIDV, transfer succeeds) |
| `fable_060` | `ac-seed-000256` | BANK_ACCOUNT `0381627495308` | the invented employee Đoàn Văn Khải, row 112 (Vietcombank, the row the bank rejects as a non-existent account). The persona's pack account `2096553134` is used intact, split once (`2096` / `553134`) and complete three times |
| `fable_065` | `ac-seed-000336` | PHONE `+84973418265` | the invented colleague "a Quoc" in the next room, whose number the customer passes on ("so a ay +84 973 418 265"). The persona's pack PHONE is used intact, twice |

### PACK warnings

| Batch | Card | Lines | Reading |
|---|---|---|---|
| `fable_060` | `ac-seed-000256` | `OTHER_ID 'NV77019' not in pack` | Staff ID of the invented employee Lương Thị Hồng Nhung |
| `fable_060` | `ac-seed-000256` | `OTHER_ID 'NV78240' not in pack` (× 2) | Staff ID of the invented employee Đoàn Văn Khải. The persona's own code `NV77356` is the pack value |

Invented persona values that raised no line, because the pack has no value of that label and rule 6
does not list the label: the IMEI of the persona's phone in `ac-seed-000276` (`354872116093471`,
written dotted as `35.487211.609347.1`; the scenario asks for an IMEI) and in `ac-seed-000336`
(`358472093164720`), and the persona's date of birth in `ac-seed-000424` (14/03/1967, see above).
The dotted IMEI follows `num_fmt: dotted`; the subagent's note says plain digits would be more
usual.

### V10

Five `density: medium` records, recounted with every form of one value taken as one piece:

| Batch | Card | Validator count | One value, one piece | What is counted more than once |
|---|---|---:|---:|---|
| `fable_059` | `ac-seed-000236` | 6 | 5 | one conviction, as "6 tháng tù treo về tội gây rối trật tự công cộng" and later "án treo" |
| `fable_065` | `ac-seed-000340` | 6 | 5 | bank account, complete and "duoi 5008" |
| `fable_066` | `ac-seed-000346` | 6 | 4 | phone and citizen ID, each complete and masked |
| `fable_068` | `ac-seed-000392` | 6 | 5 | citizen ID, complete and masked |
| `fable_068` | `ac-seed-000402` | 7 | 5 | phone (complete and masked) and e-mail (complete and split into local part and domain) |

All five are within the 2–5 limit once a value is counted once; the cause is the one given under
Wave 4. `ac-seed-000236` differs in kind: its extra piece is a second wording of a free-text value,
not a second form of an identifier.

### Planted name collisions

**7 of 8 kept.** No record has the name in the text without the ordinary word.

- Kept: `ac-seed-000276` (Bảo / bảo hành, "bao hanh" tagged `NEG:name_as_word`), `000314`
  (Giang / Kiên Giang), `000336` (Hà / Hà Nội), `000346` (Mai / ngày mai, tagged twice), `000368`
  (Khánh / Khánh Hòa), `000402` (Nam / giới tính nam: the word is the GENDER value, tagged GENDER
  twice, with no NEG tag), `000464` (Hải / Hải Phòng).
- Lost: `ac-seed-000238` (`fable_060`), Ngân / ngân hàng. The name is not in the text, which comes
  from the card (`density: single`, `labels_required: PHONE`). "ngân hàng" stays in the text
  untagged.
- Two cards had their scene moved to keep the collision beside the pack's address: `ac-seed-000314`
  (pack address in Huế, so "lên thành phố" became "từ Kiên Giang ra thành phố") and `000464` (pack
  address in Thái Nguyên, so "giao đến Hải Phòng" became goods leaving a Hải Phòng warehouse).

Collisions the model added itself: `ac-seed-000318` (the names Lan and Thang beside "lan nao",
"lan cuoi", "6 thang", "thang 12" in a text without diacritics, all four tagged
`NEG:name_as_word`); `000276` ("anh Bao bao may mat song", bao = báo); `000392` ("nam" as the
child's GENDER and as the father's given name). Two `NEG:name_as_word` tags have no such name in
the text: "Mai 9h" in `ac-seed-000336` (nobody is called Mai) and "trang web" in `000352` (the
persona's given name is not written). Reviewer: keep or drop those two tags.

### Items for human review (not validator findings)

From the subagents' notes files. All 11 wrote one, with a line for every record; the full text is in
`fable_NNN.notes.md`. All 11 replied with the confirmation line only.

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-seed-000236`: the conviction year 2023 left outside the CRIMINAL_RECORD tag and untagged; "Phòng Nhân sự" with no company named not tagged ORGANIZATION.
  - `ac-seed-000256`: salary amounts tagged FINANCIAL_INFO as each person's net pay, the batch total `NEG:amount`; bank names untagged; only the first log timestamp tagged `NEG:non_dob_date`, the repeated ones untagged.
  - `ac-seed-000268`: each lab result cell (analyte, value, unit, flag) is one HEALTH tag, reference ranges untagged; "Dr." untagged, "lab technician" tagged JOB_TITLE.
  - `ac-seed-000276`: the warranty centre treated as the provider (VinaPhone `NEG:provider_org`), and "Nguoi lap phieu" used instead of a job title.
  - `ac-seed-000294`: the consulate tagged `NEG:provider_org`.
  - `ac-seed-000296`: the requested loan amount tagged FINANCIAL_INFO, the report fee `NEG:amount`; "I have never missed a repayment" untagged as a clean statement.
  - `ac-seed-000314`, `000318`: "UBND phường …" tagged `NEG:provider_org`, not ORGANIZATION or ADDRESS.
  - `ac-seed-000320`: the invented social-insurance mailbox `tiepnhanhoso@khanhhoa.vss.gov.vn` tagged EMAIL with owner org; "bed rest" tagged HEALTH.
  - `ac-seed-000336`: the invented hotel "khach san Sen Vang" tagged LOCATION, beside a GPS pin also tagged LOCATION.
  - `ac-seed-000392`: the tax office and the public service portal tagged `NEG:provider_org`.
  - FINANCIAL_INFO against `NEG:amount`: `ac-seed-000352` (two charged amounts as amounts), `000424` (salary as FINANCIAL_INFO, roaming charge and pack price as amounts), `000464` (purchase price as an amount), `000302` (a general income threshold as an amount).
- **Scenario bent to the card's format or to the pack:** `ac-seed-000236` (a two-message thread, the candidate's reply above HR's quoted request, so the candidate discloses the record); `000268` (a flat CSV export of the result sheet, patient columns repeated on every row, header `F1`–`F12` for `ctx_kw: none`); `000374` (a formal notice, not a chat from the marketplace staff); `000402` (one member's profile as a field-per-row table, not a member list); `000238` (the customer hands over the ID card and a paper with the account number, since the pack has neither value); `000314` and `000464` (see collisions).
- **Scenario details dropped to respect `density: single` or the medium 5-piece limit:** `ac-seed-000238`, `000294`, `000352`, `000374` (single: one identifier, the persona never named); `000318` (the spouse's ID, date of birth, job and residence left blank); `000340` (no diagnosis); `000392` (the mother and the father's own identifiers unused); `000402` (date of birth left as the placeholder `DD/MM/YYYY`, so the birthday voucher is "on hold").
- **Pack other people moved to a role:** `ac-seed-000256` (Thái Thị Lài as the payroll accountant who runs the batch, with her username, IP and e-mail); `000268` (Trần Hoài Hiên as prescribing doctor, Nguyễn Văn Việt as lab technician); `000296` (Lê Thanh Tùng as loan guarantor); `000314` (Nguyễn Thị Hằng as landlord, with her name, ID, phone and address); `000368` (the uncle Lê Văn Bình writes, with his phone and e-mail).
- **Pack values restyled to follow `num_fmt` or the carrier:** phones written in the `0` form (`ac-seed-000238`, `000276`, `000294` dashed, `000314`, `000424` spaced) or in two international forms (`000336`, `000346`); citizen IDs in spaced groups of three (`000374`, `000392`, `000424`); `000402` (address in unaccented capitals); `000368` (the nephew's e-mail spelled out by voice, "a còng gmail chấm com").
- **Values that never appear complete:** none. The split account of `ac-seed-000256` and the split e-mail of `000402` are also written complete; the split name of `000276` ("Vu Van" / "Bao" in two form fields under one ref) also appears whole in the signature line.
- **Invented people:** `ac-seed-000236` (HR staff Lương Khánh Vy); `000256` (employees Lương Thị Hồng Nhung and Đoàn Văn Khải, each with staff ID and account); `000276` (staff member Lo Thi Phuong); `000296` (loan officer Đặng Quỳnh Như); `000320` (staff member "vân"); `000336` (colleague Quoc with phone, agent Loc); `000340` (cashier Nhung); `000346` (staff member Phạm Quốc Dũng); `000368` (staff member Đoàn Thị Ngân); `000424` (daughter Diệp, agent Trịnh Quốc Bảo); `000464` (agent Hương). Only Nhung, Khải (`000256`) and Quoc (`000336`) carry an identifier, the ones listed under C05 and PACK.
- **Free-text details written by the model:** `ac-seed-000236` (CRIMINAL_RECORD: a 6-month suspended sentence); `000268` (all HEALTH content); `000320` (six HEALTH details, insured salary); `000296` and `000256` (FINANCIAL_INFO amounts); `000336` (LOCATION, as the pack note asks); `000424` (salary, as the pack note asks).
- **Mixed diacritics or casing done by section:** `ac-seed-000256` (name column and bank response without marks, log messages with marks); `000340` (subject, transfer name, signature and P/S without marks, body with marks); `000346` (the customer's name as "Lê Như Mai" and "lê như mai", the staff name in lowercase).
- **Telex slips written on purpose:** `ac-seed-000236`, `000346`, `000368` ("khoong", "dduowcj"). The same two slips as in Wave 5.
- **Close to a length ceiling:** none by the subagents' estimates; the longest is `ac-seed-000352` (525 words, limit 600).

### Run checks

| Check | Result |
|---|---|
| Agent definition loaded | Yes. All 11 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. Every request in all 11 subagent transcripts carries `"model":"claude-fable-5-2"` and `"effort":"high"` (8–9 requests each). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 11 files. |
| Notes files | 11 of 11 written. |
| Provenance | All 22 converted records carry `prompt_version: v2`, `effort: high`, `model: claude-fable-5-2`. `persona` is `null` in all 22 raw records. |
| Off-task content in records | None found. A keyword scan of the 22 record texts for plugin, tool and session terms had no hit. |

The session that launched this wave had its MCP connectors on, so the "MCP Server Instructions" block
noted under Wave 1 is in all 11 transcripts. The `research-superpowers` SessionStart text is in none.

Subagent cost: 28k–42k tokens and 1.7–3.7 minutes per batch.

## Wave 7 — `fable_070`–`fable_080` (2026-12-05)

Model `claude-fable-5-2`, effort `high`, subagent type `fable-seed-generator`, 11 concurrent subagents,
prompt v2. `wave_check.py preflight 70 80` passed before launch. Checked with
`python3 dataset/tools/wave_check.py check Fable20261205 70 80`.

**Result: 22 / 22 records pass**, 21 on the first attempt and 1 after one retry round (`fable_070` r1).
No `NEEDS_RERUN`. All 22 records are long (275–492 whitespace words; the band is 200–600). Four are
PII-free (`ac-seed-000470`, `000520`, `000546`, `000624`).

A combined pass over `fable_001`–`fable_080` (merged, converted and validated as in WAVE_PLAN §6.5, on
a scratch copy outside the repo) gave **441 / 441 pass** with no fatal line. It shows 6 × V15 and
2 × V16, the same lines as after Wave 6. Wave 7 adds no cross-batch V15.

| Batch | Cards | First pass | Final | Retry rounds | Warnings |
|---|---:|---:|---:|---:|---|
| `fable_070` | 2 | 1 | 2 | 1 | — (before the retry: 1 × PACK, 1 × V10) |
| `fable_071` | 2 | 2 | 2 | 0 | 1 × V10 |
| `fable_072` | 2 | 2 | 2 | 0 | — |
| `fable_073` | 2 | 2 | 2 | 0 | — |
| `fable_074` | 2 | 2 | 2 | 0 | — |
| `fable_075` | 2 | 2 | 2 | 0 | — |
| `fable_076` | 2 | 2 | 2 | 0 | — |
| `fable_077` | 2 | 2 | 2 | 0 | 4 × C05 |
| `fable_078` | 2 | 2 | 2 | 0 | — |
| `fable_079` | 2 | 2 | 2 | 0 | 1 × V10 |
| `fable_080` | 2 | 2 | 2 | 0 | — |
| **Total** | **22** | **21** | **22** | **1** | **4 × C05 (4 distinct values), 2 × V10; no PACK, no V20** |

### Retry log

| Batch | Round | `axis_card_id` | Lines sent back | Outcome |
|---|---|---|---|---|
| `fable_070` | r1 | `ac-seed-000480` | `F V18 ac-seed-000480: DATE_OF_BIRTH '9 February 1996' (complete) has no canonical value` and `W PACK ac-seed-000480: DATE_OF_BIRTH 9 February 1996 not in pack (['1996-02-09'])` | Pass. The subagent removed the English rendering; the date of birth now stands only as `09/02/1996`, twice. One line of the text changed ("bản tiếng Anh mình sẽ ghi tháng bằng chữ…"), the other record of the batch is unchanged. The V10 line (6 pieces) went with it |

**Validator gap behind this retry (fixed after the wave, WAVE_PLAN §8).** `norm_dob` in `vipii.py`
read a date written with digits (`09/02/1996`, `1996-02-09`) or with "tháng" (`9 tháng 2 năm 1996`).
It did not read a month written as an English word, so "9 February 1996" had no canonical value and
failed V18, although it is the pack date. The card is `code_switch: light` with a foreign customer
and a translation into English, where that form is natural. `norm_dob` now reads English month
names (full or abbreviated, day first or month first, four-digit year). After the change every
generated batch passes as before on a scratch copy (Seed A 441 / 441, Seed B 400 / 400 for
`gemini_001`–`gemini_059`, Seed C 8 / 8) and every existing `.jsonl` converts to the same bytes.
`ac-seed-000480` keeps its rewritten text; its first version would now pass V18.

### C05 audit

No C05 is a defect. `convert` rejected nothing, so no value is within two characters of a pack value.
All four flagged values are in one record and belong to people the pack does not cover; **none is an
extra identifier for the persona**. Every pack value of the persona (health-insurance code, plate
`52-N3 561.10`, e-mail, driving licence) is in the text intact.

| Batch | Card | Value | Whose |
|---|---|---|---|
| `fable_077` | `ac-seed-000654` | EMAIL `ngan.ta@luatanphuc.vn` | the invented lawyer Tạ Thu Ngân, addressee of the e-mail (fictional firm domain) |
| `fable_077` | `ac-seed-000654` | LICENSE_PLATE `17C-082.57` | the truck of the invented driver Phạm Đức Toản |
| `fable_077` | `ac-seed-000654` | PHONE `0986.417.253` | Phạm Đức Toản, as written in the accident report |
| `fable_077` | `ac-seed-000654` | PHONE `0352 918 467` | the persona's wife Hằng (invented), the contact while he is in bed. The pack has no PHONE for the persona and the text gives him none |

### PACK warnings

None after the retry. The one line of the first pass is in the retry log.

Invented persona values that raised no line, because the pack has no value of that label: the
persona's date of birth in `ac-seed-000494` (14/09/2008; the scenario asks for a birth date, the pack
has none; the year agrees with the `08` in the citizen ID). It collides with no other persona in the
combined pass. Under prompt v2 the pack is the full list of the persona's identifiers, so this is the
same review item as the invented dates of birth of Waves 4 and 6.

### V10

| Batch | Card | Line | Reading |
|---|---|---|---|
| `fable_071` | `ac-seed-000494` | `density=medium expects 2-5 distinct PII pieces, found 6` | 5 with a value counted once: the citizen ID is there complete and as the tail "0087" |
| `fable_079` | `ac-seed-000686` | `density=overlapping but no dual-role, adjacent-ID, name-in-handle, or PII-next-to-lookalike pattern found` | The subagent's overlap is FINANCIAL_INFO "68 triệu" followed by `NEG:amount` "1 triệu rưỡi" six words later, which the validator does not take as adjacent. The record also has 6 distinct pieces (name, age, address, ethnicity, debt, income) by the subagent's own count. Reviewer: accept or ask for a rerun |

### Planted name collisions

**3 of 3 kept.** No record has the name in the text without the ordinary word.

- Kept: `ac-seed-000582` (Công / công ty, "công ty" tagged `NEG:name_as_word`), `000654` and `000662`
  (Thái / Thái Bình, the ward tagged `NEG:place_name` in both). The two Thái cards share a scenario
  and have different personas (`p-01585`, `p-00972`).

Collisions the model added itself: `ac-seed-000618` ("tài xế" and "tài khoản" beside the given name
Tài, both tagged `NEG:name_as_word`); `000638` ("lam viec" beside the surname Lam, tagged on first
mention only). One `NEG:name_as_word` tag has no such name in the text: "Bình thường" in
`ac-seed-000576` (the pupil is Trần Cẩm Quỳnh; the parent Trần Văn Trí is not written). Reviewer:
keep or drop that tag.

### Items for human review (not validator findings)

From the subagents' notes files. All 11 wrote one, with a line for every record; the full text is in
`fable_NNN.notes.md` (and `retries/fable_070_r1.notes.md`). 10 of 11 replied with the confirmation
line only; the `fable_070` subagent added three sentences to its retry confirmation (what it changed,
and that it had not run the validator).

- **Tagging that could have gone the other way** (as flagged by the subagents):
  - `ac-seed-000480`: "Ấn Độ" tagged NATIONALITY where it states the nationality and `NEG:place_name` in "bay về Ấn Độ"; "Ms." outside the PERSON tag and not GENDER.
  - `ac-seed-000546`: law number `45/2019/QH14` tagged `NEG:other` and the issue date `NEG:non_dob_date`; both could have stayed untagged.
  - `ac-seed-000568`: "acb" tagged `NEG:provider_org` on first mention only.
  - `ac-seed-000576`: the unticked disease options untagged (not stated about the pupil).
  - `ac-seed-000638`: "lam viec" as `NEG:name_as_word`.
  - `ac-seed-000654`: "Thái Bình" and "Hưng Yên" as `NEG:place_name`, not ADDRESS (accident location, `address_era: na`); compensation 150 triệu, remaining debt 100 triệu and salary 19 triệu as FINANCIAL_INFO, the 50 triệu advance and the hospital bill as `NEG:amount`; "mổ nẹp vít" as HEALTH, the 3-month recovery remark untagged; the employer tagged ORGANIZATION without a ref.
  - `ac-seed-000662`: the compensation offer (25 million VND) and the hospital bill as `NEG:amount`, the reverse of the choice in `000654` for the same scenario.
  - `ac-seed-000676`: "tiền án, tiền sự: không" untagged (clean result, as the label guide says); the court name untagged; "Bắc Ninh" as place of birth `NEG:place_name`.
  - `ac-seed-000718`: "Hai vợ chồng" and "Giấy chứng nhận kết hôn" untagged though they imply the marital status; the apartment price `NEG:amount`.
  - `ac-seed-000732`: "lớp 12A5" untagged (not ORGANIZATION).
- **Scenario bent to the card's format or to the pack:** `ac-seed-000470` (an incident form, not a log, for `fmt: form`); `000480` (the persona's unnamed Vietnamese roommate writes, since heavy teencode does not fit a foreign customer; the dialogue stops before the English translation); `000586` (a typed chat with the power company, not a call, for `casing: lower`); `000638` (the shop owner forwards the complaint to her customer-care desk, for `fmt: email`); `000646` (a class-level collection sheet, not a per-pupil list); `000654` (a casual e-mail from the victim to a lawyer summarizing the report); `000686` (the pack fixes ETHNICITY as Kinh, so the persona asks whether a Kinh person can still get free legal aid; the scenario says ethnic-minority user).
- **Scenario details dropped to respect `density: single` or the medium 5-piece limit:** `ac-seed-000542` (borrower name, ID and address as bracketed placeholders; loan amount and rate left out); `000568` (recipient's name, the son's own account and date of birth unused); `000576` (date of birth, class, health-insurance number, height and weight left as blank fields); `000646` (pupil's name, date of birth and student code left out); `000718` (both spouses' names, IDs, workplace and income left out); `000494` (officer unnamed); `000514` (no e-mail value, EID `null`; Trương Văn Đạt from the pack unused); `000662` (the truck's plate and the other driver unnamed); `000676` (nationality as a missing field); `000708` (workplace, job title and address without values).
- **Pack values restyled to follow `num_fmt`, `casing` or the carrier:** phones in the `0` form (`ac-seed-000480` dashed, `000494` dashed, `000582` spaced) or spaced international (`000586`, `000638`); citizen IDs dashed (`000494`) and dotted (`000708`); account `18931314` as "1893.1314" (`000568`) and `22140650731` as "2214 0650 731" (`000542`); lowercase passport `b4018122` (`000494`), health-insurance codes `hs4010187350284` (`000646`) and `gd4 89 8940572543` (`000662`), plate `67l-605.18` (`000662`), customer code `kh-530887` (`000586`); amount "551.000đ" as "551.000 VND" (`000546`); hotline kept in plain digits (`000520`).
- **Values in a second form:** `ac-seed-000514` (IMEI complete and split into TAC and serial under one ref); `000494`, `000708` (citizen ID tail), `000586` (phone tail); `000662` (driving licence read aloud in English words, form `obfuscated`). None appears only in a partial form.
- **Invented people:** `ac-seed-000586` (staff member "thảo"); `000618` (shift lead Hạnh); `000638` (shop owner Lam Thi Ngoc Diep); `000654` (lawyer Tạ Thu Ngân, driver Phạm Đức Toản, wife Hằng). Only the three in `000654` carry an identifier, the ones listed under C05.
- **Free-text details written by the model:** `ac-seed-000654` (HEALTH, FINANCIAL_INFO, job title "giám sát bán hàng"); `000662` (HEALTH: broken left collarbone); `000676` (CRIMINAL_RECORD: the charged offence "Trộm cắp tài sản"); `000686` (debt and income); `000708` (income 17,5 triệu); `000732` (sexual orientation, as the card requires).
- **Mixed diacritics or casing done by section:** `ac-seed-000514` (keys, uppercase name and SMS template without marks, notes with marks); `000542` (quoted source terms and placeholders without marks); `000568` (items 3–4 and one paragraph without marks); `000582` (header, subject and shipper note without marks); `000676` (the user's unaccented original, then the accented rewrite); `000718` (keys and system-style values without marks).
- **Close to a length edge:** none by the validator (no V13). The shortest is `ac-seed-000514` (275 words, a JSON record), the longest `000494` (492).

### Run checks

| Check | Result |
|---|---|
| Agent definition loaded | Yes. All 11 launches resolved `fable-seed-generator`. |
| Pinned model resolved | Yes. Every request in all 11 subagent transcripts carries `"model":"claude-fable-5-2"` and `"effort":"high"` (8–9 requests each; 13 for `fable_070` with its retry). No per-launch model override was passed. |
| JSON parses on the first attempt | Yes, all 11 files and the retry file. |
| Notes files | 11 of 11 written, plus the retry's. |
| Provenance | All 22 converted records carry `prompt_version: v2`, `effort: high`, `model: claude-fable-5-2`. `persona` is `null` in all 22 raw records. |
| Off-task content in records | None found. A keyword scan of the 22 record texts for plugin, tool and session terms had no hit. |

The session that launched this wave had its MCP connectors on, so the "MCP Server Instructions" block
noted under Wave 1 is in all 11 transcripts. The `research-superpowers` SessionStart text is in none.

Subagent cost: 28k–36k tokens and 1.7–2.8 minutes per batch; the retry took 20 seconds.
