# Seed B Wave Report — Gemini 4 Neon (XHigh) — 2026-12-05

## Wave 1 (Calibration Pilot: `gemini_001` – `gemini_010`)

- **Model / Effort:** `gemini-4-neon` (`xhigh`), isolated Antigravity subagents (`neon-seed-gen`, verbatim `dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override)
- **Length Regime:** Short / Medium (8 cards/batch)
- **Batch Range:** `gemini_001` – `gemini_010` (10 batches, 80 cards)
- **First-Attempt JSON Validity:** `10 / 10` batches (`80 / 80` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `80 / 80` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon`):** `80 / 80` converted, `0` rejected
- **Official Validation (`vipii.py validate` + V01 `record.schema.json` check):** `80 / 80` pass, `0` fatal errors
- **Cross-Batch & Persona-Bank Collision Audit (all 80 records combined + 2,000-persona bank):** `0` `V15` collisions, `0` collisions with unrelated personas in `dataset/assets/personas.jsonl`
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `254` PII spans (`223` complete, `14` split, `10` partial, `5` masked, `2` obfuscated; `4` `owner=org`), `280` negative spans, `21` PII-free records, `28` unique PII labels, `10` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---:|---|---|
| `gemini_001` | 8 | 8 / 8 | 0 | 33 | 23 | 0 | none | Pass |
| `gemini_002` | 8 | 8 / 8 | 0 | 22 | 38 | 1 | `W:V20x1` | Pass |
| `gemini_003` | 8 | 8 / 8 | 0 | 21 | 22 | 0 | none | Pass |
| `gemini_004` | 8 | 8 / 8 | 0 | 27 | 14 | 2 | none | Pass |
| `gemini_005` | 8 | 8 / 8 | 0 | 23 | 32 | 1 | none | Pass |
| `gemini_006` | 8 | 8 / 8 | 0 | 26 | 24 | 0 | none | Pass |
| `gemini_007` | 8 | 8 / 8 | 0 | 16 | 34 | 0 | none | Pass |
| `gemini_008` | 8 | 8 / 8 | 0 | 17 | 34 | 1 | none | Pass |
| `gemini_009` | 8 | 8 / 8 | 0 | 29 | 28 | 1 | none | Pass |
| `gemini_010` | 8 | 8 / 8 | 0 | 40 | 31 | 4 | none | Pass |
| **Wave 1 Total** | **80** | **80 / 80** | **0** | **254** | **280** | **10** | **`W:V20x1`** | **Pass** |

### Retry Log

None — all 10 batches (`80 / 80` records) passed on the first generation attempt with zero fatal errors and zero persona-value defects.

### Warning Audit (`C05` and `V20`)

Every warning across all 10 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, and `dataset/GENERATION_GUIDELINE.md` §7.3. **Zero persona-value defects** were found.

#### `C05` Warnings (10 total — all benign / expected)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_002` | `ac-seed-000021` | `BANK_ACCOUNT 04285917302` | Expected (benign) | Pack lacked `BANK_ACCOUNT`; scenario explicitly asks for "số tài khoản nhận tiền" on a maternity claim form. Invented 11-digit account matches persona's bank (`TPBank`). |
| `gemini_004` | `ac-seed-000061` | `PHONE +84904827163` | Expected (benign) | Pack lacked `PHONE`; added as contact phone on a dense formal judicial record form. Prefix `090` matches persona's carrier (`mobifone`). |
| `gemini_004` | `ac-seed-000069` | `PHONE +84774619283` | Expected (benign) | Pack lacked `PHONE`; scenario mentions "số điện thoại trên đơn". Prefix `077` matches persona's carrier (`mobifone`). |
| `gemini_005` | `ac-seed-000093` | `NATIONAL_ID 038200518294` | Expected (benign) | Pack lacked `NATIONAL_ID`; card required `form_targets: ["complete", "partial"]`. Invented value agrees with persona (`038` Thanh Hóa, male 2000s `2`, year `00`), surfaced as partial `8294`. |
| `gemini_008` | `ac-seed-000149` | `PHONE +84974826319` | Expected (benign) | Pack lacked `PHONE`; natural contact phone in parcel pickup chat. Prefix `097` matches persona's carrier (`viettel`). |
| `gemini_009` | `ac-seed-000171` | `PHONE +84986415273` | Expected (benign) | Pack lacked `PHONE`; contact phone in dense broadband support ticket. Prefix `098` matches persona's carrier (`viettel`). |
| `gemini_010` | `ac-seed-000185` | `NATIONAL_ID 001088616318` | Expected (benign) | Pack lacked `NATIONAL_ID`; card required `form_targets: ["complete", "partial"]`. Invented value agrees with persona (`001` Hà Nội, male 1900s `0`, year `88`), surfaced as partial `6318`. Persona's pack `PHONE` (`+84591563448`) preserved verbatim. |
| `gemini_010` | `ac-seed-000193` | `NATIONAL_ID 046302418952` | Expected (benign) | Pack lacked `NATIONAL_ID`; card required `num_fmt: mixed` (`PHONE` from pack kept verbatim dotted `0772.263.179`, invented CCCD spaced `0463 0241 8952` matching `046` Huế, female 2000s `3`, year `02`). |
| `gemini_010` | `ac-seed-000195` | `PHONE +84984715329` | Expected (benign) | Extra person not in pack (landlord Đỗ Minh Tuấn). Persona's own pack `PHONE` (`+84919422804`) and `NATIONAL_ID` (`001308938216`) preserved verbatim. |
| `gemini_010` | `ac-seed-000201` | `PHONE +84914628537` | Expected (benign) | Pack lacked `PHONE`; contact phone on dense formal judicial record form. Prefix `091` matches persona's carrier (`vinaphone`). |

#### `V20` & Other Warnings (1 total — benign / expected)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_002` | `ac-seed-000021` | `W V20` | `no DATE_OF_BIRTH fits the persona: birth year 2025 != persona 2005` | Expected (benign) | `01/01/2025` is the exact `DATE_OF_BIRTH` of the persona's newborn child (`Bạch Xuân Hiên`) from `OTHER_PEOPLE` in the value pack; the maternity benefit claim states only the child's birth date. |

- **Other warning codes (`C03`, `V04-W`, `V11-W`, `V13`, `V15`, `V17-W`):** `0` occurrences across all 80 records.

### Pilot Calibration Checks

- **JSON formatting & File I/O Override:** 10/10 batches wrote clean, parseable UTF-8 JSON with zero markdown fences or trailing prose on the first attempt. No override tightening needed before Wave 2.
- **Pack value fidelity (non-`C05` fields):** Spot-checked `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, and `ORG` fields across all 80 records — `0` discrepancies against `dataset/seed/packs.json`.
- **Structural & axis spot-checks:** All 4 `table_csv` records have uniform column counts across rows; all `density=single` records have exactly 1 disclosed PII span; all 4 `telex_leftover` records contain realistic Vietnamese Telex typing slips (`giusp`, `khoong`, `dduowcj`, `nhaanj`, `hieeur`, `tieenf`).
- **Ready for Wave 2 (`gemini_011` – `gemini_022`).**

---

## Wave 2 (`gemini_011` – `gemini_022`)

- **Model / Effort:** `gemini-4-neon` (`xhigh`), isolated Antigravity subagents (`neon-seed-generator`, verbatim `dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override)
- **Length Regime:** Short / Medium (8 cards/batch)
- **Batch Range:** `gemini_011` – `gemini_022` (12 batches, 96 cards)
- **First-Attempt JSON Validity:** `12 / 12` batches (`96 / 96` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `96 / 96` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon`):** `96 / 96` converted, `0` rejected
- **Official Validation (`vipii.py validate` + V01 `record.schema.json` check):** `96 / 96` pass, `0` fatal errors
- **Cross-Batch & Persona-Bank Collision Audit (all 176 Wave 1+2 records combined + 2,000-persona bank):** `0` `V15` collisions (`176 / 176` pass combined), `0` collisions with unrelated personas in `dataset/assets/personas.jsonl`
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `345` PII spans (`302` complete, `16` partial, `12` masked, `12` split, `3` obfuscated; `1` `owner=org`, `1` dual-label `BANK_ACCOUNT+PHONE`), `340` negative spans, `22` PII-free records, `33` unique PII labels, `10` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---:|---|---|
| `gemini_011` | 8 | 8 / 8 | 0 | 11 | 31 | 1 | none | Pass |
| `gemini_012` | 8 | 8 / 8 | 0 | 28 | 20 | 0 | none | Pass |
| `gemini_013` | 8 | 8 / 8 | 0 | 32 | 36 | 1 | none | Pass |
| `gemini_014` | 8 | 8 / 8 | 0 | 36 | 45 | 4 | `W:V20x1` | Pass |
| `gemini_015` | 8 | 8 / 8 | 0 | 33 | 22 | 0 | none | Pass |
| `gemini_016` | 8 | 8 / 8 | 0 | 23 | 20 | 0 | none | Pass |
| `gemini_017` | 8 | 8 / 8 | 0 | 45 | 24 | 1 | none | Pass |
| `gemini_018` | 8 | 8 / 8 | 0 | 28 | 36 | 0 | `W:V20x1` | Pass |
| `gemini_019` | 8 | 8 / 8 | 0 | 30 | 34 | 0 | none | Pass |
| `gemini_020` | 8 | 8 / 8 | 0 | 30 | 23 | 0 | none | Pass |
| `gemini_021` | 8 | 8 / 8 | 0 | 17 | 31 | 0 | none | Pass |
| `gemini_022` | 8 | 8 / 8 | 0 | 32 | 18 | 0 | none | Pass |
| **Wave 2 Total** | **96** | **96 / 96** | **0** | **345** | **340** | **7** | **`W:V20x2`** | **Pass** |

### Retry Log

None — all 12 batches (`96 / 96` records) passed on the first generation attempt with zero fatal errors and zero persona-value defects.

### Warning Audit (`C05` and `V20`)

Every warning across all 12 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, and `dataset/GENERATION_GUIDELINE.md` §7.3. **Zero persona-value defects** were found.

#### `C05` Warnings (7 lines / 6 distinct values — all benign / expected)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_011` | `ac-seed-000225` | `EMAIL tainc25140839@st.neu.edu.vn` | Expected (benign) | Pack lacked `EMAIL` (only supplied `USERNAME: tainguyen_07`, preserved verbatim); card required `form_targets: ["complete", "masked"]` and scenario asked for student ID + school email. Surfaced masked (`tai***39@st.neu.edu.vn`). |
| `gemini_013` | `ac-seed-000255` | `NATIONAL_ID 038074819263` | Expected (benign) | Pack lacked `NATIONAL_ID`; card required `density: overlapping` and `num_fmt: dotted`. Invented CCCD agrees with persona (`038` Thanh Hóa, male 1900s `0`, year `74`), paired back-to-back with obfuscated pack `PHONE` (`o982.ol3.o42/038.074.819.263`). Pack `PHONE` and `ADDRESS` preserved verbatim. |
| `gemini_014` | `ac-seed-000273` | `EMAIL giangnguyen08@gmail.com` | Expected (benign) | Pack lacked `EMAIL`; card required `density: overlapping` and scenario mentioned CV with email. Paired back-to-back with pack `PHONE` (`0386061886/giangnguyen08@gmail.com`) and embeds persona's name + birth year `08`. Pack `PHONE`, `ADDRESS`, `GENDER` preserved verbatim. |
| `gemini_014` | `ac-seed-000283` | `PHONE +84876392419` (×2: complete + masked) | Expected (benign) | Pack lacked `PHONE`; card required `form_targets: ["complete", "masked"]` and scenario asked for phone + DOB + address. Prefix `087` matches persona's carrier (`itel`); surfaced complete (`0876392419`) and masked (`0876***419`). Pack `ADDRESS` preserved verbatim. |
| `gemini_014` | `ac-seed-000291` | `NATIONAL_ID 019194583417` | Expected (benign) | Pack lacked `NATIONAL_ID`; card required `form_targets: ["complete", "partial", "masked"]` and scenario asked for citizen ID. Invented CCCD agrees with persona (`019` Thái Nguyên, female 1900s `1`, year `94`), surfaced as partial `3417`. Pack `PHONE` (`+84562082941`) and `ADDRESS` preserved verbatim. |
| `gemini_017` | `ac-seed-000337` | `NATIONAL_ID 084302471928` | Expected (benign) | Pack lacked `NATIONAL_ID`; scenario asked for citizen ID alongside tax code. Invented CCCD agrees with persona (`084` Trà Vinh, female 2000s `3`, year `02`). Pack `TAX_CODE` (`8225471820`) preserved verbatim. |

#### `V20` & Other Warnings (2 total — both benign / expected)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_014` | `ac-seed-000275` | `W V20` | `no DATE_OF_BIRTH fits the persona: birth year 1978 != persona 2004` | Expected (benign) | `27/02/1978` is the exact `DATE_OF_BIRTH` of the persona's relative (`Nguyễn Ngọc Xuân`, aunt receiving remittance on his behalf) from `OTHER_PEOPLE` in the pack. Persona's own pack `PHONE`, `ADDRESS`, and partial `BANK_ACCOUNT` are preserved verbatim. |
| `gemini_018` | `ac-seed-000353` | `W V20` | `no DATE_OF_BIRTH fits the persona: birth year 2023 != persona 2003` | Expected (benign) | `27/03/2023` is the exact `DATE_OF_BIRTH` of the persona's child (`Trịnh Thị Minh`) from `OTHER_PEOPLE` in the pack, explicitly requested by the divorce-petition scenario ("ngày sinh con"). |

- **Other warning codes (`C03`, `V04-W`, `V11-W`, `V13`, `V15`, `V17-W`):** `0` occurrences across all 96 records.

### Quality & Fidelity Checks

- **Pack value fidelity (non-`C05` fields):** Checked all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `JOB_TITLE`, `ORGANIZATION`, `ETHNICITY`, `RELIGION`, and `MARITAL_STATUS` spans across all 96 records against `dataset/seed/packs.json` — `0` discrepancies (including `ac-seed-000301`, which uses both the shipper's `OTHER_PEOPLE` IP `27.4.92.24` and the persona's IP `14.213.75.26` verbatim).
- **Structural & axis spot-checks:** All `6 / 6` `json` records parse cleanly; all `4 / 4` `table_csv` records have uniform column counts; all `22 / 22` `density=single` records have exactly 1 disclosed PII span; all `4 / 4` `telex_leftover` records contain realistic Vietnamese Telex typing slips (`dduowcj`, `khoong`, `cuoois`).
- **Cumulative Seed B progress:** `22 / 126` batches (`176 / 500` records, `176 / 176` pass, `0` retries). **Ready for Wave 3 (`gemini_023` – `gemini_034`).**

---

## Wave 3 (`gemini_023` – `gemini_034`, Prompt v2)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), **prompt `v2`** (first Seed B wave on v2 per `WAVE_PLAN.md §8`), isolated Antigravity subagents (`neon-seed-generator`, verbatim updated `dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override)
- **Length Regime:** Short / Medium (8 cards/batch)
- **Batch Range:** `gemini_023` – `gemini_034` (12 batches, 96 cards)
- **First-Attempt JSON Validity:** `12 / 12` batches (`96 / 96` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `96 / 96` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh` + `--packs` / `--assignments` / `--prompt_versions`):** `96 / 96` converted (`0` rejected); all 96 records verified to carry `prompt_version: v2`, `effort: xhigh`, `batch_id`, and matching `value_pack_id`
- **Official Validation (`vipii.py validate --packs` + manual V01 `record.schema.json` check):** `95 / 96` first pass (`1` fatal `V18` on `ac-seed-000489`), **`96 / 96` final pass** after Round 1 retries (`0` fatal errors, `0` V01 schema errors)
- **Cross-Batch & Persona-Bank Collision Audit (all 272 Wave 1–3 records combined + 2,000-persona bank):** `272 / 272` pass combined; `0` invented-value `V15` collisions (`2` pack-sourced `W:V15` lines where a Wave 3 persona appeared in `OTHER_PEOPLE` of a Wave 1/2 pack: `p-01281` `+84336771551` in `ac-seed-000117` & `ac-seed-000613`, and `p-00898` `HC4565626240390` in `ac-seed-000413` & `ac-seed-000661`), `0` collisions with unrelated personas in `dataset/assets/personas.jsonl`
- **Retries Needed:** `2` Round 1 same-subagent retries (`gemini_024` `ac-seed-000489` for fatal `V18`, `gemini_028` `ac-seed-000575` for prompt v2 Rule 6 `C05` persona-value defect); `0` `NEEDS_RERUN`
- **Planted Name Collisions:** `17 / 22` kept; all `5` unkept (`ac-seed-000517`, `000557`, `000631`, `000645`, `000649`) are `density=single` cards whose sole `labels_required` is not `PERSON` (`0` model drops where the name appeared without the ordinary word)
- **Corpus Snapshot:** `388` PII spans (`347` complete, `13` partial, `13` masked, `8` split, `7` obfuscated; `1` `owner=org`, `0` `disclosed=false`, `0` dual-label), `333` negative spans, `19` PII-free records, `32` unique PII labels, `10` unique negative kinds.

### Per-Batch Results

| Batch | Cards | First Pass | Final | Retries | Spans | Negatives | C05 Warnings | Other Warnings | Status |
|---|---:|---:|---|---:|---:|---:|---:|---|---|
| `gemini_023` | 8 | 8 | 8 / 8 | 0 | 28 | 35 | 0 | none | Pass |
| `gemini_024` | 8 | 7 | 8 / 8 | 1 | 40 | 25 | 1 | none | Pass |
| `gemini_025` | 8 | 8 | 8 / 8 | 0 | 22 | 45 | 1 | `W:V20x1` | Pass |
| `gemini_026` | 8 | 8 | 8 / 8 | 0 | 22 | 27 | 0 | `W:V16x1` | Pass |
| `gemini_027` | 8 | 8 | 8 / 8 | 0 | 46 | 40 | 3 (2 vals) | `W:V10x1` | Pass |
| `gemini_028` | 8 | 8* | 8 / 8 | 1 | 41 | 27 | 2 | `W:V20x1`, `W:PACKx1` | Pass |
| `gemini_029` | 8 | 8 | 8 / 8 | 0 | 41 | 28 | 2 | `W:V10x1`, `W:PACKx2` | Pass |
| `gemini_030` | 8 | 8 | 8 / 8 | 0 | 23 | 24 | 0 | none | Pass |
| `gemini_031` | 8 | 8 | 8 / 8 | 0 | 17 | 20 | 0 | none | Pass |
| `gemini_032` | 8 | 8 | 8 / 8 | 0 | 28 | 15 | 0 | none | Pass |
| `gemini_033` | 8 | 8 | 8 / 8 | 0 | 48 | 32 | 0 | none | Pass |
| `gemini_034` | 8 | 8 | 8 / 8 | 0 | 32 | 15 | 1 | none | Pass |
| **Wave 3 Total** | **96** | **95** | **96 / 96** | **2** | **388** | **333** | **10 (9 vals)** | **`W:V20x2`, `W:V10x2`, `W:V16x1`, `W:PACKx3`** | **Pass** |

*\*`gemini_028` passed validators on the first attempt (`8/8`), but `ac-seed-000575` was sent for Round 1 retry during warning audit due to a prompt v2 Rule 6 `C05` persona-value defect.*

### Retry Log

| Batch | Round | `axis_card_id` | Reason / Line Sent Back | Outcome |
|---|---|---|---|---|
| `gemini_024` | r1 | `ac-seed-000489` | `F V18 ac-seed-000489: split group #a: fragments ['84388', '442566'] do not rebuild +84388442566` | Rewritten by same subagent into `retries/gemini_024_r1.json` (split fragments changed from `+84388` / `442566` to `0388` / `442566` while complete phones stay `+84...`), merged via `wave_check.py merge Gemini20261205 24 1`. Verified 7 passing records unchanged; passes with 0 warnings. |
| `gemini_028` | r1 | `ac-seed-000575` | `W C05 ac-seed-000575: PHONE +84916382409 is not in the value pack (the pack has another PHONE)` — prompt v2 Rule 6 defect (extra phone given to persona Lê Hồng Hà) | Rewritten by same subagent into `retries/gemini_028_r1.json` using only the pack phone (`0942***598`, `0942.453.598`, `+84 942 453 598` for `num_fmt=mixed`), preserving the `Hà / Hà Nội` collision. Merged via `wave_check.py merge Gemini20261205 28 1`; verified 7 passing records unchanged; passes with 0 warnings on this record. |

### Warning Audit (`C05`, `V20`, `V10`, `V16`, `PACK`)

Every warning across all 12 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, and prompt v2 Rule 6. After Round 1 retries, **zero persona-value defects** remain.

#### `C05` Warnings (10 lines / 9 distinct values — all benign extra-person values)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_024` | `ac-seed-000501` | `PHONE +84936528194` (pack has another PHONE) | Expected (benign) | Extra person not in pack (opposing contract party `Đỗ Minh Quân`). Persona's own pack `PHONE` (`+84347946179`) preserved intact. |
| `gemini_025` | `ac-seed-000523` | `PHONE +84914736285` (pack has another PHONE) | Expected (benign) | Extra person not in pack (co-signing neighbor `Bùi Kim Liên`). Persona's own pack `PHONE` (`+84818010359`) preserved intact. |
| `gemini_027` | `ac-seed-000561` | `PHONE +84864739219` (×2; pack has another PHONE) | Expected (benign) | Extra person not in pack (scammer's calling number, explicitly required by scenario). Persona's own pack `PHONE` (`+84901829770`, masked `0901***770`) preserved intact. |
| `gemini_027` | `ac-seed-000571` | `PHONE +84358421967` (pack has another PHONE) | Expected (benign) | Extra person not in pack (shipper `Trần Mạnh Hùng`). Persona's own pack `PHONE` (`+84969558336`) preserved intact. |
| `gemini_028` | `ac-seed-000579` | `PHONE +84984716253` (pack has no PHONE) | Expected (benign) | Extra person not in pack (ticket-filing technician `Đỗ Minh Quân`). Persona `Huỳnh Văn Thắng` is the factory employee whose pack `EMAIL`, `ORGANIZATION`, `OTHER_ID` are preserved intact. |
| `gemini_028` | `ac-seed-000585` | `PHONE +84974518632` (pack has another PHONE) | Expected (benign) | Extra person not in pack (call-center agent `Phạm Gia Huy`). Persona's own pack `PHONE` (`+84328009255`) and `OTHER_ID` (`HNI012644276`) preserved intact. |
| `gemini_029` | `ac-seed-000597` | `PHONE +84829514738` & `PHONE +84914728365` (pack has another PHONE) | Expected (benign) | Two extra waiting customers (`Nguyen Quoc Bao`, `Pham Thu Huong`) in a 3-customer shift handover (pack had no `OTHER_PEOPLE`). Persona's own pack `PHONE` (`+84855860641`) and `OTHER_ID` (`CTO116493858`) preserved intact. |
| `gemini_034` | `ac-seed-000707` | `NATIONAL_ID 022058384927` (pack has another NATIONAL_ID) | Expected (benign) | Partial last-4 digits (`4927`) explicitly attributed to the unnamed temple representative (`nguoi dai dien`, requested by scenario; no `OTHER_PEOPLE` in pack). Persona's own pack `NATIONAL_ID` (`022066712881`) preserved intact. |

#### Other Warnings (`V20`, `V10`, `V16`, `PACK` — 8 total, all benign)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_025` | `ac-seed-000519` | `W V20` | `no PERSON span is a variant of persona name 'Lê Thành Đạt': ['l3 th4nh d4t']` | Expected (benign) | Card required `form_targets: ["complete", "obfuscated"]` with only `PERSON`, `AGE`, `SEXUAL_ORIENTATION`; leetspeak `l3 th4nh d4t` is a valid obfuscation of `Lê Thành Đạt` that V20's literal matcher cannot match. |
| `gemini_026` | `ac-seed-000533` | `W V16` | `code_switch=heavy but very few English carrier words found (en=2, vi=4)` | Expected (benign) | False-positive stopword heuristic: the short log alternates full English clauses (`Seed script initialized for citizen table`, `Sample citizen row loaded`, `remaining test columns pending verification`) with Vietnamese clauses. |
| `gemini_027` | `ac-seed-000569` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Expected (benign) | Counting artifact: the persona's name appears complete (`NGUYỄN VIẾT VIỆT`) and OCR-obfuscated (`NGUYỄN V1ẾT V1ỆT`), counted as 2 pieces instead of 1; semantically 5 distinct PII pieces. |
| `gemini_028` | `ac-seed-000579` | `W V20` | `no PHONE has a mobifone prefix, the persona's carrier (found ['viettel'])` | Expected (benign) | The only `PHONE` in the ticket belongs to the technician (`Đỗ Minh Quân`), not the persona (`Huỳnh Văn Thắng`, whose pack has no `PHONE`). |
| `gemini_028` | `ac-seed-000585` | `W PACK` | `OTHER_ID 'CSKH-4182' not in pack` | Expected (benign) | Employee ID of the invented call-center agent `Phạm Gia Huy` (extra person); persona's pack `OTHER_ID` (`HNI012644276`) preserved intact. |
| `gemini_029` | `ac-seed-000597` | `W PACK` | `OTHER_ID 'HNI402875193'` & `'SGN739162045'` not in pack | Expected (benign) | Subscriber IDs of the two invented waiting customers in the 3-customer handover; persona's pack `OTHER_ID` (`CTO116493858`) preserved intact. |
| `gemini_029` | `ac-seed-000601` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Expected (benign) | Counting artifact: persona's split phone (`+84383130999`) appears in two CSV rows under `#a` and `#b`, counted separately; semantically 5 distinct PII pieces (`PHAN PHÚ`, `+84383130999`, `phuu78@gmail.com`, broker `TRẦN VĂN TRỌNG`, `+84347274558`). |

- **Other warning codes (`C03`, `V04-W`, `V11-W`, `V13`, `V17-W`):** `0` occurrences across all 96 records.

### Quality, Fidelity & Reviewer Notes

- **Pack value fidelity (non-`C05` fields):** Audited all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `ORGANIZATION`, `JOB_TITLE`, `ETHNICITY`, `RELIGION`, `MARITAL_STATUS`, `AGE`, `GENDER`, `ADDRESS`, and `USERNAME` spans across all 96 records against `dataset/seed/packs.json` — `0` discrepancies (the two English-translated pack attributes, `chief accountant` in `ac-seed-000597` and `Protestant` in `ac-seed-000683`, are in `english_carrier` texts as permitted by the prompt).
- **`CRIMINAL_RECORD` audit (prompt v2 rule):** Both `CRIMINAL_RECORD` spans in Wave 3 (`ac-seed-000521` and `ac-seed-000637`) describe actual convictions (`án tích tội gây rối trật tự công cộng, phạt tù treo 12 tháng`; `án treo 18 tháng về tội đánh bạc`); `0` clean-result mis-tags.
- **Items flagged for human review (non-validator):**
  - `ac-seed-000519` (`gemini_025`): `JOB_TITLE` was not in `packs.json`, so the text wrote `ke toan vien`, whereas the persona metadata lists `occupation: "chuyên viên nhân sự"`.
  - `ac-seed-000707` (`gemini_034`): partial ID `4927` (`normalized: 022058384927`) belongs to the unnamed facility representative (`nguoi dai dien`).
- **Structural & axis spot-checks:** All `6 / 6` `json` records parse cleanly; all `7 / 7` `table_csv` records have uniform column counts; all `20 / 20` `density=single` records have exactly 1 disclosed PII span; all `7 / 7` `telex_leftover` records contain realistic Vietnamese Telex typing slips (`thoong`, `kieenj`, `theem`, `dduowcj`, `khoong`, `truowngf`, `chuyeenr`, `nhaanj`).
- **Wave 3 & Combined Short/Medium Progress:** Wave 3 adds `96 / 96` passing records (`2` retries). Combined across Waves 1–4 (`gemini_001` – `gemini_047`, all 47 short/medium batches): **`376 / 376` records pass** with `0` invented-value `V15` collisions (only the 5 pack-sourced `OTHER_PEOPLE` / household references noted across Waves 3 & 4). **Ready for Wave 5 (`gemini_048` – `gemini_059`).**


---

## Wave 4 (`gemini_035` – `gemini_047`)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v2** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 13 isolated Antigravity subagents (`neon-seed-generator`)
- **Length Regime:** Short / Medium (8 cards/batch)
- **Batch Range:** `gemini_035` – `gemini_047` (13 batches, 104 cards)
- **First-Attempt JSON Validity:** `13 / 13` batches (`104 / 104` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `104 / 104` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=... --assignments=... --prompt_versions=...`):** `104 / 104` converted, `0` rejected (all carry `prompt_version: v2`, `effort: xhigh`, `batch_id`, `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261205 35 47` + V01 `record.schema.json` check):** `104 / 104` pass, `0` fatal errors
- **Cross-Batch & Persona-Bank Collision Audit (Waves 1+2+4 combined = 280 records + 2,000-persona bank):** `0` collisions with unrelated personas in `dataset/assets/personas.jsonl`; `0` spurious `V15` collisions (`3` expected household parent–child `V15` references: `ac-seed-000805` `p-00809`/`p-00811` in `h-00358`, `ac-seed-000869` `p-01344`/`p-01345` in `h-00615`)
- **Planted Name Collisions:** `9 / 12` kept; `0` lost where the name appears in the text (`3` absent because the card has `density=single` with a non-`PERSON` label: `ac-seed-000895` `PHONE`, `ac-seed-000979` `PHONE`, `ac-seed-000987` `DATE_OF_BIRTH`)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `331` PII spans (`297` complete, `11` partial, `11` obfuscated, `10` masked, `2` split; `1` `owner=org`), `371` negative spans, `37` PII-free records, `29` unique PII labels, `10` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 / PACK Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---|---|---|
| `gemini_035` | 8 | 8 / 8 | 0 | 35 | 12 | 0 | none | Pass |
| `gemini_036` | 8 | 8 / 8 | 0 | 36 | 28 | 0 | none | Pass |
| `gemini_037` | 8 | 8 / 8 | 0 | 38 | 16 | 0 | none | Pass |
| `gemini_038` | 8 | 8 / 8 | 0 | 37 | 20 | 0 | `W:V10x1` | Pass |
| `gemini_039` | 8 | 8 / 8 | 0 | 26 | 27 | 0 | `W:V10x1` | Pass |
| `gemini_040` | 8 | 8 / 8 | 0 | 35 | 41 | 3 `C05` + 2 `PACK` | none | Pass |
| `gemini_041` | 8 | 8 / 8 | 0 | 10 | 41 | 0 | none | Pass |
| `gemini_042` | 8 | 8 / 8 | 0 | 12 | 39 | 0 | none | Pass |
| `gemini_043` | 8 | 8 / 8 | 0 | 24 | 38 | 2 `C05` | none | Pass |
| `gemini_044` | 8 | 8 / 8 | 0 | 2 | 29 | 0 | none | Pass |
| `gemini_045` | 8 | 8 / 8 | 0 | 30 | 22 | 0 | none | Pass |
| `gemini_046` | 8 | 8 / 8 | 0 | 35 | 31 | 2 `C05` | none | Pass |
| `gemini_047` | 8 | 8 / 8 | 0 | 11 | 27 | 0 | none | Pass |
| **Wave 4 Total** | **104** | **104 / 104** | **0** | **331** | **371** | **7 `C05` + 2 `PACK`** | **`W:V10x2`** | **Pass** |

### Retry Log

None — all 13 batches (`104 / 104` records) passed on the first generation attempt with zero fatal errors, zero prompt-v2 persona-value `C05` defects, and zero lost name-collision words.

### Warning Audit (`C05`, `PACK`, `V10`)

Every warning across all 13 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, and `dataset/GENERATION_GUIDELINE.md` §7.3. **Zero prompt-v2 persona-value defects** were found — every single `C05`/`PACK` warning belongs to an extra person not covered by the value pack.

#### `C05` & `PACK` Warnings (7 `C05` + 2 `PACK` — all benign / extra people)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_040` | `ac-seed-000843` | `C05 BANK_ACCOUNT 19034827651014`, `EMAIL ngoclan.pham89@gmail.com`; `PACK OTHER_ID 'BH084589147'` | Expected (benign) | Multi-customer weekly payout table (pack has no `OTHER_PEOPLE`). Belongs to extra recipient `pham thi ngoc lan`; persona `Trần Đình Bình`'s pack `BANK_ACCOUNT`, obfuscated `EMAIL`, and `OTHER_ID` are preserved verbatim. |
| `gemini_040` | `ac-seed-000843` | `C05 BANK_ACCOUNT 21564839710428`; `PACK OTHER_ID 'BH084589462'` | Expected (benign) | Same payout table; belongs to extra recipient `Hoang van Tuan`. |
| `gemini_043` | `ac-seed-000909` | `C05 PHONE +84984716259` | Expected (benign) | Shift-handover email for 3 waiting customers (pack has no `OTHER_PEOPLE`). Belongs to customer 2 (`bùi thị thanh thảo`); persona `Vương Thanh Khải`'s pack `PHONE`, `EMAIL`, `JOB_TITLE`, and `OTHER_ID` are preserved verbatim. |
| `gemini_043` | `ac-seed-000909` | `C05 PHONE +84917328419` | Expected (benign) | Same handover email; belongs to customer 3 (`đỗ minh quân`, surfaced partial `8419`). |
| `gemini_046` | `ac-seed-000963` | `C05 PHONE +84914682357` | Expected (benign) | Extra person not in pack (persona's husband `pham van duy`, consistent with persona `marital_status: Đã kết hôn` and empty `OTHER_PEOPLE`). Persona's own pack `PHONE` (complete + masked) and both `ADDRESS` forms are preserved verbatim. |
| `gemini_046` | `ac-seed-000969` | `C05 PHONE +84984726153` | Expected (benign) | Extra person not in pack (fellow courier `phạm tiến đạt`). Persona `Ngô Hoàng Hoàn`'s pack `PHONE` (complete + partial), `ADDRESS`, and `DEVICE_ID` (complete + partial) are preserved verbatim. |

#### `V10` & Other Warnings (2 total — both benign validator double-counts)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_038` | `ac-seed-000797` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5** (`PERSON`, `JOB_TITLE`, `ORGANIZATION`, `POLITICAL_VIEW`, `SOCIAL_INSURANCE`); `_distinct_pii_pieces` double-counts the same `SOCIAL_INSURANCE` (`7932350089`) because it appears both `partial` (`#a` `0089`) and `complete` (`793 235 0089`). |
| `gemini_039` | `ac-seed-000821` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5** (`FINANCIAL_INFO`, `CARD_NUMBER`, `PERSON`, `PHONE`, `EMAIL`); `_distinct_pii_pieces` double-counts the same `CARD_NUMBER` (`9704183373224835`) because it appears both `masked` (`#a`) and `partial` (`#b`). |

- **Other warning codes (`C03`, `V04-W`, `V11-W`, `V13`, `V17-W`, `V20`):** `0` occurrences across all 104 records.

### Quality & Fidelity Checks

- **Pack value fidelity (non-`C05` fields):** Checked all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `JOB_TITLE`, `ORGANIZATION`, `ETHNICITY`, `RELIGION`, and `MARITAL_STATUS` spans against `dataset/seed/packs.json` — `0` persona discrepancies. (For human review: in `ac-seed-000797`, persona default occupation `giáo viên` / `Trường THCS Chu Văn An`—not supplied in the pack—was adapted to `tổ trưởng` / `Công ty TNHH Tân An` to fit the union dismissal scenario per prompt rule 5.)
- **Prompt v2 compliance:** `0` extra identifiers invented for any persona; `0` clean-result `CRIMINAL_RECORD` false tags (all `5 / 5` `CRIMINAL_RECORD` spans describe actual convictions/sentences); `9 / 9` planted name collisions with the name in text retained the ordinary word.
- **Structural & axis spot-checks:** `10 / 10` `json` records parse cleanly; `1 / 1` `table_csv` record has uniform columns; `19 / 19` `density=single` records have exactly 1 disclosed PII span; `3 / 3` `telex_leftover` records contain realistic Vietnamese Telex slips (`phofng`, `dduowcj`/`chuyeenr`, `coong`).

---

## Wave 5 (`gemini_048` – `gemini_059`)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v2** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 12 isolated Antigravity subagents (`neon-seed-generator`); raw JSON generated `2026-12-05` (`22:35–22:39`), validated and finalized `2026-12-06`
- **Length Regime:** Long (2 cards/batch, first long wave)
- **Batch Range:** `gemini_048` – `gemini_059` (12 batches, 24 cards)
- **First-Attempt JSON Validity:** `12 / 12` batches (`24 / 24` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `24 / 24` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=... --assignments=... --prompt_versions=...`):** `24 / 24` converted, `0` rejected (all carry `prompt_version: v2`, `effort: xhigh`, `batch_id`, `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261205 48 59` + V01 `record.schema.json` check):** `24 / 24` pass, `0` fatal errors, `0` V01 schema errors
- **Cross-Batch & Persona-Bank Collision Audit (Waves 1–5 combined = 400 records + 2,000-persona bank):** `400 / 400` pass combined; `0` new `V15` collisions (only the 5 pack-sourced `OTHER_PEOPLE` / household references noted in Waves 3–4); `0` collisions with unrelated personas in `dataset/assets/personas.jsonl`
- **Planted Name Collisions:** `3 / 3` kept (`ac-seed-000059` `Hoa / hoa hồng`, `ac-seed-000075` `Phú / Phú Yên`, `ac-seed-000095` `Hải / Hải Phòng`)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `245` PII spans (`232` complete, `5` partial, `5` masked, `2` split, `1` obfuscated; `2` `owner=org`, `0` `disclosed=false`, `0` dual-label), `395` negative spans, `6` PII-free records, `17` unique PII labels, `10` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 / PACK Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---|---|---|
| `gemini_048` | 2 | 2 / 2 | 0 | 0 | 54 | 0 | none | Pass |
| `gemini_049` | 2 | 2 / 2 | 0 | 38 | 31 | 4 `C05` (2 vals) | none | Pass |
| `gemini_050` | 2 | 2 / 2 | 0 | 10 | 28 | 0 | none | Pass |
| `gemini_051` | 2 | 2 / 2 | 0 | 23 | 37 | 0 | none | Pass |
| `gemini_052` | 2 | 2 / 2 | 0 | 2 | 21 | 0 | none | Pass |
| `gemini_053` | 2 | 2 / 2 | 0 | 32 | 15 | 4 `C05` (3 vals) | `W:V20x1` | Pass |
| `gemini_054` | 2 | 2 / 2 | 0 | 6 | 26 | 0 | `W:V10x1` | Pass |
| `gemini_055` | 2 | 2 / 2 | 0 | 22 | 38 | 0 | `W:V10x1` | Pass |
| `gemini_056` | 2 | 2 / 2 | 0 | 30 | 26 | 0 | none | Pass |
| `gemini_057` | 2 | 2 / 2 | 0 | 49 | 59 | 6 `C05` (6 vals) | none | Pass |
| `gemini_058` | 2 | 2 / 2 | 0 | 33 | 39 | 0 | none | Pass |
| `gemini_059` | 2 | 2 / 2 | 0 | 0 | 21 | 0 | none | Pass |
| **Wave 5 Total** | **24** | **24 / 24** | **0** | **245** | **395** | **14 `C05` (11 vals), 0 `PACK`** | **`W:V20x1`, `W:V10x2`** | **Pass** |

### Retry Log

None — all 12 batches (`24 / 24` records) passed on the first generation attempt with zero fatal errors, zero prompt-v2 persona-value `C05` defects, and `3 / 3` planted name collisions kept.

### Warning Audit (`C05`, `V20`, `V10`)

Every warning across all 12 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, and `dataset/GENERATION_GUIDELINE.md` §7.3. **Zero prompt-v2 persona-value defects** were found — every `C05` warning belongs to an extra person not covered by the value pack.

#### `C05` Warnings (14 lines / 11 distinct values — all benign / extra people)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_049` | `ac-seed-000059` | `EMAIL dungptk.ketoan@thanhdattin.vn` (×2), `PHONE +84983417265` (×2) | Expected (benign) | Extra person not in pack (payroll accountant `Phạm Thị Kim Dung` replying to the persona). Persona `Trần Thị Hoa`'s pack `EMAIL`, `OTHER_ID`, `JOB_TITLE`, and `ORG` (`TAX_CODE`, `PHONE`) are preserved verbatim. |
| `gemini_053` | `ac-seed-000131` | `PHONE +84896472813` (×2) | Expected (benign) | Second customer row in telecom SQL test-data fixture (pack has no `OTHER_PEOPLE`). Persona `Lê Thị Hậu`'s pack `PHONE` (`+84898531006`) and `IP_ADDRESS` (`27.67.164.117`) are preserved verbatim. |
| `gemini_053` | `ac-seed-000141` | `PHONE +84914826359`, `EMAIL dung.lq@viettinthanh.vn` | Expected (benign) | Extra person not in pack (evaluating manager `Lê Quang Dũng` signing the probation review). Persona `Huỳnh Văn Quý`'s pack has no `PHONE` or `EMAIL`, and his pack `JOB_TITLE` and `ORGANIZATION` are preserved verbatim. |
| `gemini_057` | `ac-seed-000249` | `PHONE +84918462735`, `EMAIL ngocpham.bich89@gmail.com`, `BANK_ACCOUNT 65193048271934` | Expected (benign) | Extra COD recipient row 4 (`PHAM THI BICH NGOC`) in reconciliation CSV beyond the 3 pack people. Persona `Hoàng Nhật Kỳ` and both `OTHER_PEOPLE` (`Nguyễn Diệu Giang`, `Trần Văn Toản`) preserve all pack values verbatim. |
| `gemini_057` | `ac-seed-000249` | `PHONE +84984715269`, `EMAIL quochung.do85@gmail.com`, `BANK_ACCOUNT 284917365` | Expected (benign) | Same reconciliation CSV; extra COD recipient row 5 (`DO QUOC HUNG`). |

#### `V20` & `V10` Warnings (3 total — all benign)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_053` | `ac-seed-000141` | `W V20` | `no PHONE has a viettel prefix, the persona's carrier (found ['vinaphone'])` | Expected (benign) | The only `PHONE` in the probation evaluation (`0914826359`) belongs to the evaluating manager `Lê Quang Dũng`, not the persona (`Huỳnh Văn Quý`, whose pack has no `PHONE`). |
| `gemini_054` | `ac-seed-000151` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5** (`PERSON`, `EMAIL`, `NATIONAL_ID`, `DATE_OF_BIRTH`, `IP_ADDRESS`); `_distinct_pii_pieces` double-counts the persona's `NATIONAL_ID` (`020063363782`) because it appears both `partial` (`#b` `3782`) and `complete` (`020-063-363-782`). |
| `gemini_055` | `ac-seed-000205` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 7` | Benign | True distinct count is **5** (`Nguyễn Văn Phú`: `PERSON`, `USERNAME`, `BANK_ACCOUNT`; `Bùi Thị Sen`: `PERSON`, `BANK_ACCOUNT`); `_distinct_pii_pieces` double-counts both bank accounts (`1821684230997` obfuscated + complete; `19673051525883` complete + partial). |

- **Other warning codes (`C03`, `PACK`, `V04-W`, `V11-W`, `V13`, `V16`, `V17-W`):** `0` occurrences across all 24 records.

### Quality & Fidelity Checks

- **Pack value fidelity (non-`C05` fields):** Audited all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `JOB_TITLE`, `ORGANIZATION`, `MARITAL_STATUS`, `ADDRESS`, and `USERNAME` spans across all 24 records against `dataset/seed/packs.json` — `0` discrepancies. (For human review: on `ac-seed-000141`, where the pack omitted `DATE_OF_BIRTH` and `OTHER_ID`, the model added `DATE_OF_BIRTH` `14/05/1966` — matching persona `birth_year: 1966` — and internal employee code `VTT260418` for `density=dense`, both explicitly permitted by prompt v2 Rule 6.)
- **Prompt v2 compliance:** `0` extra identifiers invented for any persona; `0` `CRIMINAL_RECORD` spans; `3 / 3` planted name collisions kept.
- **Structural & axis spot-checks:** `5 / 5` `json` records parse cleanly; `1 / 1` `table_csv` record has uniform column counts across all rows; `4 / 4` `density=single` records have exactly 1 disclosed PII span; all `24 / 24` records sit cleanly inside the `long` word-count band (`343–524` words, target `200–600`).
- **Cumulative Seed B progress:** `59 / 126` batches (`400 / 500` records, `400 / 400` pass, `2` retries total). **Ready for Wave 6 (`gemini_060` – `gemini_071`) in `Gemini20261206/`.**
