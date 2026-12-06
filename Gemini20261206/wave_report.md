# Seed B Wave Report — Gemini 4 Neon (XHigh) — 2026-12-06

## Wave 6 (`gemini_060` – `gemini_071`, Prompt v2)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v2** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 12 isolated Antigravity subagents (`neon-seed-generator`)
- **Length Regime:** Long (2 cards/batch; `352–541` whitespace-separated words, median `462`)
- **Batch Range:** `gemini_060` – `gemini_071` (12 batches, 24 cards)
- **First-Attempt JSON Validity:** `12 / 12` batches (`24 / 24` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `24 / 24` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=... --assignments=... --prompt_versions=...`):** `24 / 24` converted, `0` rejected (all carry `prompt_version: v2`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261206 60 71` + strict V01 `record.schema.json` check):** `24 / 24` pass, `0` fatal errors, `0` V01 schema errors
- **Cross-Batch & Persona-Bank Collision Audit (Waves 1–6 combined: `gemini_001`–`gemini_071` = 424 records + 2,000-persona bank):** `424 / 424` pass combined; `0` new `V15` collisions introduced by Wave 6 (only the 5 previously-documented pack-sourced `OTHER_PEOPLE`/household `W:V15` lines from Waves 1–4); `0` collisions with unrelated personas in `dataset/assets/personas.jsonl` (58,369 indexed values)
- **Planted Name Collisions:** `6 / 6` kept (`Ngân / ngân hàng` in `ac-seed-000361`, `Quý / quý IV` in `ac-seed-000437`, `Hoa / hoa hồng` in `ac-seed-000447`, `Thành / thành phố` in `ac-seed-000453`, `Hải / Hải Phòng` in `ac-seed-000475`, `Long / Long An` in `ac-seed-000525`)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `320` PII spans (`306` complete, `8` split, `4` masked, `1` partial, `1` obfuscated; `5` `owner=org`, `0` `disclosed=false`, `0` dual-label), `416` negative spans, `4` PII-free records, `22` unique PII labels, `10` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 / PACK Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---|---|---|
| `gemini_060` | 2 | 2 / 2 | 0 | 33 | 26 | `2 PACK (1 val)` | none | Pass |
| `gemini_061` | 2 | 2 / 2 | 0 | 44 | 42 | `0` | none | Pass |
| `gemini_062` | 2 | 2 / 2 | 0 | 28 | 36 | `2 C05 (2 vals)` | none | Pass |
| `gemini_063` | 2 | 2 / 2 | 0 | 23 | 36 | `0` | none | Pass |
| `gemini_064` | 2 | 2 / 2 | 0 | 28 | 35 | `0` | none | Pass |
| `gemini_065` | 2 | 2 / 2 | 0 | 49 | 34 | `10 C05 (6 vals)` | none | Pass |
| `gemini_066` | 2 | 2 / 2 | 0 | 23 | 56 | `0` | `W:V10x1` | Pass |
| `gemini_067` | 2 | 2 / 2 | 0 | 27 | 20 | `0` | `W:V10x1` | Pass |
| `gemini_068` | 2 | 2 / 2 | 0 | 2 | 14 | `0` | none | Pass |
| `gemini_069` | 2 | 2 / 2 | 0 | 2 | 38 | `0` | none | Pass |
| `gemini_070` | 2 | 2 / 2 | 0 | 43 | 24 | `0` | none | Pass |
| `gemini_071` | 2 | 2 / 2 | 0 | 18 | 55 | `0` | none | Pass |
| **Wave 6 Total** | **24** | **24 / 24** | **0** | **320** | **416** | **`12 C05 (8 vals) + 2 PACK (1 val)`** | **`W:V10x2`** | **Pass** |

### Retry Log

None — all 12 batches (`24 / 24` records) passed on the first generation attempt with zero fatal errors, zero prompt-v2 Rule 6 persona-value `C05` defects, and `6 / 6` planted name collisions retained.

### Warning Audit (`C05`, `PACK`, `V10`)

Every warning across all 12 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, `dataset/seed/batches/gemini_*.txt`, and prompt v2 Rule 6. **Zero persona-value defects** were found — every `C05` and `PACK` warning belongs to an extra person not covered by the persona's pack.

#### `C05` & `PACK` Warnings (`12 C05` lines / `8` distinct values + `2 PACK` lines / `1` value — all benign extra-person values)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_060` | `ac-seed-000331` | `W PACK OTHER_ID 'HR-08426' not in pack` (×2) | Expected (benign) | Employee ID for `OTHER_PEOPLE` coworker `Nguyễn Khánh Bích` (whose pack entry supplied `DATE_OF_BIRTH`, `EMAIL`, `USERNAME`, `IP_ADDRESS`—all preserved verbatim—but no `OTHER_ID`). Persona `Phạm Văn Nhân`'s pack `OTHER_ID` (`HR-07918`), `EMAIL`, `USERNAME`, and `IP_ADDRESS` are preserved verbatim. |
| `gemini_062` | `ac-seed-000391` | `W C05 TAX_CODE 8940036144` (pack has another `TAX_CODE`) | Expected (benign) | Tax code of invented dependent child `Nguyễn Minh Khang` (`sinh 09/08/2023`, pack had no `OTHER_PEOPLE`), taken from the batch's spare values list. Persona `Nguyễn Văn Hào`'s pack `TAX_CODE` (`8137001992`) and `ORGANIZATION` are preserved verbatim. |
| `gemini_062` | `ac-seed-000391` | `W C05 PHONE +84974618352` (pack has no `PHONE`) | Expected (benign) | Contact phone of invented C&B specialist `Phạm Thu Hương` in HR chatbot dialogue. |
| `gemini_065` | `ac-seed-000437` | `W C05 TAX_CODE 8214106921` (×2), `SOCIAL_INSURANCE 7918436205`, `BANK_ACCOUNT 19036482517038` (×2) | Expected (benign) | Payroll row for invented coworker `Trần Thị Minh Thư` (`kế toán tổng hợp`; pack had no `OTHER_PEOPLE`; `TAX_CODE` taken from batch spare values). Persona `Nguyễn Hoàng Quý`'s pack `TAX_CODE` (`8365540961`), `SOCIAL_INSURANCE` (`7411692834`), `BANK_ACCOUNT` (`90400015328129`), and `JOB_TITLE` are preserved verbatim. |
| `gemini_065` | `ac-seed-000437` | `W C05 TAX_CODE 8242666770` (×2), `SOCIAL_INSURANCE 7923518940`, `BANK_ACCOUNT 19038294061527` (×2) | Expected (benign) | Payroll row for invented coworker `Lê Quốc Tuấn` (`chuyên viên kỹ thuật`; `TAX_CODE` taken from batch spare values). |

#### `V10` & Other Warnings (`2` total — both benign validator form double/triple-counts)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_066` | `ac-seed-000447` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5** (`BÙI BÍCH HOA`, `+84892301821`, `KHƯƠNG TƯỜNG LINH`, `ME_BE_NHIM_80`, `+84869429908`); `_distinct_pii_pieces` double-counts `+84892301821` across its `complete` (`+84 892 301 821`) and `obfuscated` (`+84 tam chin hai ba khong mot tam hai mot`) forms. |
| `gemini_067` | `ac-seed-000475` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **4** (`Phạm Văn Hải`, `pham.hai.90@gmail.com`, `+84855113810`, `số 259 đường Lê Lợi, phường Đoàn Kết, tỉnh Lai Châu`); `_distinct_pii_pieces` counts `+84855113810` three times across `complete`, `masked`, and `partial` forms. |

- **Other warning codes (`C03`, `V04-W`, `V11-W`, `V13`, `V15`, `V16`, `V17-W`, `V20`):** `0` occurrences across all 24 records.

### Quality, Fidelity & Reviewer Notes

- **Pack value fidelity (non-`C05` fields):** Audited all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `JOB_TITLE`, `ORGANIZATION`, `ETHNICITY`, `RELIGION`, `MARITAL_STATUS`, `AGE`, `GENDER`, `ADDRESS`, and `USERNAME` spans across all 24 records against `dataset/seed/packs.json` — `0` pack discrepancies. Every invented/org `TAX_CODE` (`3652883970`, `8940036144` in `gemini_062`; `4049100997` in `gemini_064`; `0389900182`, `8214106921`, `8242666770` in `gemini_065`) came directly from its batch's spare values list. In `ac-seed-000431` (`english_carrier`, `json`), English attributes (`Female`, `Warehouse Staff`, `Accountant`) match the prompt rule, and all three addresses (org office + persona + `OTHER_PEOPLE`) are accurately tagged.
- **Items noted for human review (non-validator):**
  - `ac-seed-000331` (`gemini_060`): `JOB_TITLE` and `ORGANIZATION` were not in `packs.json`; the log adapted persona defaults (`luật sư` / `Công ty Luật Hợp danh Đông Dương Việt`) to `Chuyên viên Kỹ thuật` / `Công ty Cổ phần Đông Dương Việt` (`Phòng Kỹ thuật Hệ thống`), while keeping email domain `@dongduongviet.vn` consistent.
  - `ac-seed-000361` (`gemini_061`): `JOB_TITLE`, `ORGANIZATION`, and `DATE_OF_BIRTH` were not in `packs.json`; adapted persona default `nội trợ` to `ke toan truong` at `Cong ty TNHH Thuong mai Minh Phat` to fit the corporate banking scenario, and invented DOB `14/03/1967` matching `birth_year=1967` (note: `14/03/1967` was also invented for two personas in Seed A Wave 6; not a unique-ID `V15` collision, flagged for cross-model review awareness).
  - `ac-seed-000405` (`gemini_063`): `JOB_TITLE` was not in `packs.json`; adapted persona default `công nhân` to `chuyen vien thu mua` while keeping employer `cong ty co phan bao bi dong hai` and `birth_year=1988` (`14/05/1988`).
- **Prompt v2 compliance:** `0` extra identifiers invented for any persona; `0` `CRIMINAL_RECORD` false tags (`0` mentions in Wave 6); `6 / 6` planted name collisions retained.
- **Structural & axis spot-checks:** `2 / 2` `json` records parse cleanly; `3 / 3` `table_csv` records have uniform column counts; `1 / 1` `code` record (`ac-seed-000537`, TOML config) is well-structured; `6 / 6` `density=single` records have exactly 1 disclosed PII span; `4 / 4` `density=zero` records have `0` PII spans; `24 / 24` `length=long` records fall inside `200–600` words (`352–541`, median `462`).
- **Cumulative Seed B progress:** `71 / 126` batches (`424 / 500` records, `424 / 424` pass across Waves 1–6). **Ready for Wave 7 (`gemini_072` – `gemini_082`).**

---

## Wave 7 (`gemini_072` – `gemini_082`, Prompt v2)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v2** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 11 isolated Antigravity subagents (`neon-seed-generator`)
- **Length Regime:** Long (2 cards/batch; `376–523` whitespace-separated words, median `456`)
- **Batch Range:** `gemini_072` – `gemini_082` (11 batches, 22 cards)
- **First-Attempt JSON Validity:** `11 / 11` batches (`22 / 22` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `22 / 22` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=... --assignments=... --prompt_versions=...`):** `22 / 22` converted, `0` rejected (all carry `prompt_version: v2`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261206 72 82` + strict V01 `record.schema.json` check):** `22 / 22` pass, `0` fatal errors, `0` V01 schema errors
- **Cross-Batch & Persona-Bank Collision Audit (Waves 1–7 combined: `gemini_001`–`gemini_082` = 446 records + 2,000-persona bank):** `446 / 446` pass combined; `0` new `V15` collisions introduced by Wave 7 (only the 5 previously-documented pack-sourced `OTHER_PEOPLE`/household `W:V15` lines from Waves 1–4); `0` collisions with unrelated personas in `dataset/assets/personas.jsonl` (32,011 indexed structured values)
- **Planted Name Collisions:** `3 / 3` applicable kept (`3 / 4` total, `0` `no word` defects): kept `Thái / Thái Bình` (`ac-seed-000603`), `Long / Long An` (`ac-seed-000641`), `Hà / Hà Nội` (`ac-seed-000691`); `1` `no name` (`Bảo / bảo hành` in `ac-seed-000609`, card has `density=single`, `labels_required=[PHONE]`, `english_carrier` — adding `PERSON` would violate `density=single`, expected per `WAVE_PLAN.md` §6.4)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `259` PII spans (`245` complete, `8` partial, `4` masked, `2` obfuscated, `0` split; `0` `owner=org`, `0` `disclosed=false`, `0` dual-label), `264` negative spans, `1` PII-free record (`ac-seed-000591`), `28` unique PII labels, `9` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 / PACK Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---|---|---|
| `gemini_072` | 2 | 2 / 2 | 0 | 9 | 27 | `0` | none | Pass |
| `gemini_073` | 2 | 2 / 2 | 0 | 21 | 25 | `0` | none | Pass |
| `gemini_074` | 2 | 2 / 2 | 0 | 31 | 31 | `3 C05 (3 vals)` | none | Pass |
| `gemini_075` | 2 | 2 / 2 | 0 | 7 | 14 | `0` | none | Pass |
| `gemini_076` | 2 | 2 / 2 | 0 | 11 | 27 | `1 PACK (1 val)` | none | Pass |
| `gemini_077` | 2 | 2 / 2 | 0 | 14 | 24 | `0` | none | Pass |
| `gemini_078` | 2 | 2 / 2 | 0 | 15 | 12 | `0` | none | Pass |
| `gemini_079` | 2 | 2 / 2 | 0 | 24 | 30 | `0` | `W:V10x2` | Pass |
| `gemini_080` | 2 | 2 / 2 | 0 | 41 | 20 | `3 C05 (2 vals)` | none | Pass |
| `gemini_081` | 2 | 2 / 2 | 0 | 34 | 24 | `0` | none | Pass |
| `gemini_082` | 2 | 2 / 2 | 0 | 52 | 30 | `0` | none | Pass |
| **Wave 7 Total** | **22** | **22 / 22** | **0** | **259** | **264** | **`6 C05 (5 vals) + 1 PACK (1 val)`** | **`W:V10x2`** | **Pass** |

### Retry Log

None — all 11 batches (`22 / 22` records) passed on the first generation attempt with zero fatal errors, zero prompt-v2 Rule 6 persona-value `C05` defects, and `3 / 3` applicable planted name collisions retained (`3 / 4` total; `1` `no name` on a `density=single` non-`PERSON` card).

### Warning Audit (`C05`, `PACK`, `V10`)

Every warning across all 11 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, `dataset/seed/batches/gemini_*.txt`, and prompt v2 Rule 6. **Zero persona-value defects** were found.

#### `C05` & `PACK` Warnings (`6 C05` lines / `5` distinct values + `1 PACK` line / `1` value — all expected/benign)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_074` | `ac-seed-000603` | `W C05 LICENSE_PLATE 17B948263`, `PHONE +84914728305` (pack has other values) | Expected (benign) | Motorbike plate (`17-B9 482.63`) and phone (`+84 914 728 305`) of invented third party `Vũ Đình Mạnh` in traffic accident report (pack had no `OTHER_PEOPLE`). Persona `Huỳnh Quốc Thái`'s pack `PHONE` (`+84968934497`), `LICENSE_PLATE` (`67L-605.18`), `DRIVER_LICENSE` (`890147089986`), and `ADDRESS` are preserved verbatim. |
| `gemini_074` | `ac-seed-000603` | `W C05 PHONE +84376519284` (pack has another `PHONE`) | Expected (benign) | Contact phone (`+84 376 519 284`) of invented witness `Trần Văn Hưởng`. |
| `gemini_076` | `ac-seed-000641` | `W PACK DATE_OF_BIRTH 1962-05-18 not in pack (['1995-08-04'])` | Expected (benign) | Persona `Trần Tuấn Long` (`birth_year=1962`) had no `DATE_OF_BIRTH` in his pack (`1995-08-04` belonged only to unused `OTHER_PEOPLE` entry `Bùi Gia Hoài Dung`); inventing `18/05/1962` matching `birth_year=1962` for the endoscopy booking scenario is permitted under prompt v2 Rule 6. Persona's pack `HEALTH_INSURANCE` (`GD4454553997864`) and `PHONE` (`+84335629471`) are preserved verbatim. |
| `gemini_080` | `ac-seed-000733` | `W C05 EMAIL nguyen.quoc.khanh@medtelehealth.vn` (×2), `PHONE +84974826315` (pack has no `EMAIL` / `PHONE`) | Expected (benign) | Email and phone of invented telehealth doctor `nguyen quoc khanh` (`bac si tu van telehealth`; pack had no `OTHER_PEOPLE`). Persona `Phạm Văn Tùng` was given zero extra identifiers (explicitly omitted in text per Rule 6), using only pack `GENDER` plus free-text/internal details (`DATE_OF_BIRTH` `08/11/1993` matching `birth_year=1993`, `OTHER_ID` `bn93047218`, `USERNAME` `phamvantung93`). |

#### `V10` & Other Warnings (`2` total — both benign validator form/ref double-counts)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_079` | `ac-seed-000701` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5** (`trần phúc minh`, `94028173`, `25`, `người đồng tính nam`, `công giáo`); `_distinct_pii_pieces` double-counts `OTHER_ID` `94028173` across its `complete` (`94028173`) and `masked` (`940***73`, `grp:a`) forms. |
| `gemini_079` | `ac-seed-000713` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5** (`Nguyen The Tai`, `Bui Gia Hoai Dung`, `da ket hon`, `001095134756`, `001195597611`); `_distinct_pii_pieces` double-counts spouse `NATIONAL_ID` `001195597611` (`7611`, partial) because its two occurrences use separate `#ref` groups (`grp:a` and `grp:b`). |

- **Other warning codes (`C03`, `V04-W`, `V11-W`, `V13`, `V15`, `V16`, `V17-W`, `V20`):** `0` occurrences across all 22 records.

### Quality, Fidelity & Reviewer Notes

- **Pack value fidelity (non-`C05` fields):** Audited all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `JOB_TITLE`, `ORGANIZATION`, `ETHNICITY`, `RELIGION`, `MARITAL_STATUS`, `AGE`, `GENDER`, `ADDRESS`, `NATIONALITY`, and `USERNAME` spans across all 22 records against `dataset/seed/packs.json` and `dataset/seed/batches/gemini_*.txt` — `0` unauthorized pack discrepancies. Every `TAX_CODE` span in Wave 7 (`8224447568` in `ac-seed-000617`, `8898454875` in `ac-seed-000771`) came verbatim from its persona's pack (`0` `CARD_NUMBER` spans in Wave 7). Every invented persona `DATE_OF_BIRTH` (`14/02/1990` in `0603`, `18/05/1962` in `0641`, `14/05/1967` in `0727`, `08/11/1993` in `0733`, `18/04/1975` in `0771`) matches its persona's `birth_year`.
- **Items noted for human review (non-validator):**
  - `ac-seed-000701` (`gemini_079`): Pack carried persona default `"RELIGION": "Phật giáo"`, while the scenario explicitly specified `"bố mẹ theo đạo Công giáo ở quê"`; per prompt Rule 5, the model wrote `công giáo` for the parents to follow the scenario. (By contrast, `ac-seed-000697` in `gemini_078` shared the same scenario text with pack `"RELIGION": "Tin Lành"` and used `Tin Lành`.)
  - `ac-seed-000603` (`gemini_074`), `ac-seed-000749` (`gemini_081`), `ac-seed-000771` (`gemini_082`): `JOB_TITLE`, `ORGANIZATION`, and (in `0749`) `MARITAL_STATUS` were omitted from the batch prompts (`GENERATION_GUIDELINE.md` §6), so the models invented scenario-appropriate free-text details (`kỹ thuật viên điện lạnh` / `Công ty TNHH Cơ điện lạnh Nam Sông Hậu` in `0603`; `da ly hon`, `tai xe xe tai` / `Cong ty TNHH Van tai Minh Phat` in `0749`; `Sole Proprietor` / `Cửa hàng Gia dụng Duy Tân` in `0771`) that differ from the unshown persona bank defaults.
  - `ac-seed-000609` (`gemini_074`): Planted name collision `Bảo / bảo hành` has `no name` because the card requires `density=single` with `labels_required=[PHONE]` in `english_carrier` — compliant with card constraints.
- **Prompt v2 compliance:** `0` extra identifiers invented for any persona; `0` `CRIMINAL_RECORD` false tags (`ac-seed-000681` left `"chưa có tiền án, tiền sự"` untagged; `ac-seed-000751` left `"Phiếu lý lịch tư pháp số 2"` untagged while tagging the actual suspended sentence; `ac-seed-000749` tagged 6 genuine prior/current conviction and sentencing spans); `3 / 3` applicable planted name collisions retained (`3 / 4` total).
- **Structural & axis spot-checks:** `5 / 5` `json` records (`0599`, `0641`, `0653`, `0701`, `0765`) parse cleanly; `0` `table_csv` records in Wave 7; `1 / 1` `code` record (`ac-seed-000669`, Python script) compiles cleanly with valid Python syntax; `4 / 4` `density=single` records (`0563`, `0609`, `0617`, `0681`) have exactly 1 disclosed PII span; `1 / 1` `density=zero` record (`0591`) has `0` PII spans; `22 / 22` `length=long` records fall inside `200–600` words (`376–523`, median `456`).
- **Cumulative Seed B progress:** `82 / 126` batches (`446 / 500` records, `446 / 446` pass across Waves 1–7). **Ready for Wave 8 (`gemini_083` – `gemini_093`).**

---

## Wave 8 (`gemini_083` – `gemini_093`, Prompt v2)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v2** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 11 isolated Antigravity subagents (`neon-seed-generator`)
- **Length Regime:** Long (2 cards/batch; `gemini_093` has 1; `311–499` whitespace-separated words, median `453`) — completes all 46 long batches (`91` cards)
- **Batch Range:** `gemini_083` – `gemini_093` (11 batches, 21 cards)
- **First-Attempt JSON Validity:** `11 / 11` batches (`21 / 21` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `21 / 21` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=... --assignments=... --prompt_versions=...`):** `21 / 21` converted, `0` rejected (all carry `prompt_version: v2`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261206 83 93` + strict V01 `record.schema.json` check):** `21 / 21` pass (`20 / 21` first-pass, `1 / 1` after r1 retry of `gemini_092`), `0` fatal errors, `0` V01 schema errors, `0` validate warnings
- **Cross-Batch & Persona-Bank Collision Audit (Waves 1–8 combined: `gemini_001`–`gemini_093` = 467 records + 2,000-persona bank):** `467 / 467` pass combined; `0` unique-identifier `V15` collisions introduced by Wave 8 (`1` benign non-unique-ID `W:V15` line on invented `DATE_OF_BIRTH` `1968-05-14` for `p-01418` in `ac-seed-000997` [`gemini_093`], matching the invented `1968-05-14` DOB for `p-01877` in `ac-seed-000719` [`gemini_035`, Wave 4] — neither persona had a pack DOB; plus the 5 previously-documented pack-sourced `OTHER_PEOPLE`/household `W:V15` lines from Waves 1–4); `0` collisions with unrelated personas in `dataset/assets/personas.jsonl` (24,377 indexed structured values)
- **Planted Name Collisions:** `2 / 2` kept (`Thành / thành phố` in `ac-seed-000837`, `Thu / mùa thu` in `ac-seed-000957`)
- **Retries Needed:** `1` round (`gemini_092` r1; `0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `230` PII spans (`216` complete, `8` partial, `6` masked, `0` obfuscated, `0` split; `5` `owner=org`, `0` `disclosed=false`, `0` dual-label), `356` negative spans, `6` PII-free records (`ac-seed-000831`, `0849`, `0871`, `0873`, `0925`, `0943`), `20` unique PII labels, `9` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 / PACK Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---|---|---|
| `gemini_083` | 2 | 2 / 2 | 0 | 24 | 24 | `0` | none | Pass |
| `gemini_084` | 2 | 2 / 2 | 0 | 35 | 28 | `1 C05 (1 val)` | none | Pass |
| `gemini_085` | 2 | 2 / 2 | 0 | 9 | 39 | `0` | none | Pass |
| `gemini_086` | 2 | 2 / 2 | 0 | 13 | 32 | `0` | none | Pass |
| `gemini_087` | 2 | 2 / 2 | 0 | 0 | 36 | `0` | none | Pass |
| `gemini_088` | 2 | 2 / 2 | 0 | 43 | 38 | `2 C05 (1 val) + 3 PACK (1 val)` | none | Pass |
| `gemini_089` | 2 | 2 / 2 | 0 | 35 | 27 | `4 C05 (2 vals) + 2 PACK (2 vals)` | none | Pass |
| `gemini_090` | 2 | 2 / 2 | 0 | 20 | 54 | `0` | none | Pass |
| `gemini_091` | 2 | 2 / 2 | 0 | 22 | 31 | `0` | none | Pass |
| `gemini_092` | 2 | 2 / 2 | 1 (`r1`) | 6 | 33 | `0` | none | Pass |
| `gemini_093` | 1 | 1 / 1 | 0 | 23 | 14 | `2 C05 (2 vals) + 1 PACK (1 val)` | none | Pass |
| **Wave 8 Total** | **21** | **21 / 21** | **1** | **230** | **356** | **`9 C05 (6 vals) + 6 PACK (4 vals)`** | **none** | **Pass** |

### Retry Log

| Batch | Round | `axis_card_id` | Original Error | Resolution | Patch File |
|---|---|---|---|---|---|
| `gemini_092` | `r1` | `ac-seed-000993` | `F V18 ac-seed-000993: TAX_CODE partial '5518' is not part of 8565521518` | Sent exact validator error to the same `gemini_092` subagent; rewrote `ac-seed-000993` with accurate last-4 partial `'1518'` matching pack `OTHER_PEOPLE` `TAX_CODE` `8565521518`, merged via `wave_check.py merge`, leaving passing record `ac-seed-000985` untouched. Passed with `0` errors and `0` warnings. | `Gemini20261206/retries/gemini_092_r1.json` |

### Warning Audit (`C05`, `PACK`)

Every warning across all 11 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, `dataset/seed/batches/gemini_*.txt`, and prompt v2 Rule 6. **Zero persona-value defects** were found — every `C05` and `PACK` warning belongs to an extra person not covered by the persona's pack.

#### `C05` & `PACK` Warnings (`9 C05` lines / `6` distinct values + `6 PACK` lines / `4` distinct values — all expected/benign extra-person values)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_084` | `ac-seed-000813` | `W C05 PHONE +84918472539` (pack has another `PHONE`) | Expected (benign) | Mobile phone (`+84 918 472 539`) of invented servicing agent `TRAN QUOC KHANH` (pack had no `OTHER_PEOPLE`). Persona `Võ Bích Phương Hạnh`'s pack `PHONE` (`+84861688826`), `CARD_NUMBER` (`2543994879849853`), `TAX_CODE` (`8507372874`), `EMAIL` (`hanhvo00@yahoo.com`), and `ORG` values (`0319302277`, `+842346540363` with `owner=org`) are preserved verbatim. |
| `gemini_088` | `ac-seed-000885` | `W C05 PHONE +84986413729` (×2), `W PACK OTHER_ID 'nv4827'` (×3) | Expected (benign) | `+84 986 413 729` is the phone of invented shift lead `lê minh trang`; `nv4827` is the employee code of invented call agent `phạm quốc khánh` (pack had no `OTHER_PEOPLE`). Persona `Trần Tú Phương Diệu`'s pack `PHONE` (`+84341990510`) and `OTHER_ID` (`HNI649230004`, lowercased per `casing=lower`) are preserved verbatim. |
| `gemini_089` | `ac-seed-000929` | `W PACK OTHER_ID 'HR-14209'` | Expected (benign) | Employee ID for `OTHER_PEOPLE` coworker `Nguyen Thi Huyen` (whose pack entry supplied `BANK_ACCOUNT`, `USERNAME`, `EMAIL`—all preserved verbatim—but no `OTHER_ID`). |
| `gemini_089` | `ac-seed-000929` | `W C05 BANK_ACCOUNT 21518496037284` (×3), `W C05 EMAIL bao.tq@noithattruonghaina.vn`, `W PACK OTHER_ID 'HR-20458'` | Expected (benign) | Payroll error row for invented third employee `Tran Quoc Bao`. Persona `Nguyen Oanh`'s pack `OTHER_ID` (`HR-18167`), `USERNAME` (`oanh.nguyen59`), `EMAIL` (`oanh.n@noithattruonghaina.vn`), and `BANK_ACCOUNT` (`1950526175432`) are preserved verbatim. |
| `gemini_093` | `ac-seed-000997` | `W C05 EMAIL ngoc.tran.dng@vnpt.vn`, `W C05 PHONE +84914638275`, `W PACK OTHER_ID 'NV-DNG-4821'` | Expected (benign) | Contact email, phone, and staff ID of invented intake clerk `TRẦN THỊ MINH NGỌC` (pack had no `OTHER_PEOPLE`). Persona `Lâm Văn Tài`'s pack `DEVICE_ID` (`357086282877396`), `EMAIL` (`tai.lam@gmail.com`), `PHONE` (`+84857867303`), and `OTHER_ID` (`DNG963683920`) are preserved verbatim. |

- **Validate warning codes (`C03`, `V04-W`, `V10`, `V11-W`, `V13`, `V15` intra-batch, `V16`, `V17-W`, `V20`):** `0` occurrences across all 21 records.

### Quality, Fidelity & Reviewer Notes

- **Pack value fidelity (non-`C05` fields):** Audited all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `JOB_TITLE`, `ORGANIZATION`, `ETHNICITY`, `RELIGION`, `MARITAL_STATUS`, `AGE`, `GENDER`, `ADDRESS`, `NATIONALITY`, and `USERNAME` spans across all 21 records against `dataset/seed/packs.json` and `dataset/seed/batches/gemini_*.txt` — `0` unauthorized pack discrepancies. Every `TAX_CODE` and `CARD_NUMBER` span in Wave 8 came verbatim from its pack (`8507372874`, `0319302277`, `2543994879849853` in `0813`; `9704235738131624` partial `1624` in `0819`; `8834124529` and `8565521518` partial `1518` in `0993`) or batch spare values list (`0360.096.314` company VAT `TAX_CODE` with `owner=org` in `0993`). Every invented persona `DATE_OF_BIRTH` (`14/06/2000` in `0813`, `14/08/2001` in `0885`, `14/05/1968` in `0997`) matches its persona's `birth_year`.
- **Items noted for human review (non-validator):**
  - `ac-seed-000997` (`gemini_093`): Invented persona DOB `14/05/1968` (`birth_year=1968`, not in pack) triggered a cross-batch `W:V15` against `p-01877` in `ac-seed-000719` (`gemini_035`, Wave 4, which also had no pack DOB and invented `14/05/1968`). Benign shared birth date (not a unique identifier).
  - `ac-seed-000803` (`gemini_083`), `ac-seed-000813` (`gemini_084`), `ac-seed-000885` (`gemini_088`), `ac-seed-000929` (`gemini_089`), `ac-seed-000957` (`gemini_090`), `ac-seed-000997` (`gemini_093`): `JOB_TITLE` and/or `ORGANIZATION` were omitted from the batch prompts (`GENERATION_GUIDELINE.md` §6), so the models invented scenario-fitting free-text details (`Senior Procurement Specialist` in `0803`; `Export Sales Executive` in `0813`; `nhân viên thiết kế` / `công ty tnhh in ấn hoàng lâm` in `0885`; `Chuyen vien ke toan tong hop` and `Cong ty TNHH Noi that Truong Hai Na` [inferred from email domain `@noithattruonghaina.vn`] in `089`/`0929`; `accountant` / `cong ty co phan thuong mai vinh` in `0957`; `Kỹ sư kết cấu` / `Công ty TNHH Kết cấu Thép Hải Vân` in `0997`) that differ from unshown persona bank defaults.
  - `ac-seed-000957` (`gemini_090`): Email `To:` header `support@velvetlane.vn` is tagged `EMAIL` with `owner=org` (e-commerce vendor support address); reviewer may confirm org-owned vendor email convention. `AGE` `56` matches the email date (`18 oct 2024`, `birth_year=1968`).
  - `ac-seed-000975` (`gemini_091`): Foreign persona `Julien Martin` (`nationality: Pháp`), `post_2025` address, `english_carrier` bank opening record — properly omitted passport number since the pack lacked `PASSPORT` (Rule 6).
- **Prompt v2 compliance:** `0` extra identifiers invented for any persona; `0` `CRIMINAL_RECORD` false tags (`0` mentions in Wave 8); `2 / 2` planted name collisions retained (`Thành / thành phố` in `0837`, `Thu / mùa thu` in `0957`).
- **Structural & axis spot-checks:** `3 / 3` `json` records (`0803`, `0929`, `0993`) parse cleanly; `0` `table_csv` and `0` `code` records in Wave 8; `2 / 2` `density=single` records (`0881`, `0985`) have exactly 1 disclosed PII span; `6 / 6` `density=zero` records (`0831`, `0849`, `0871`, `0873`, `0925`, `0943`) have `0` PII spans; `1 / 1` `density=overlapping` record (`0837`) satisfies adjacency (`nv98519/trần hồng thành`, `nv98519/+84 856 166 220`) and name-in-email overlap; `21 / 21` `length=long` records fall inside `200–600` words (`311–499`, median `453`).
- **Cumulative Seed B progress:** `93 / 126` batches (`467 / 500` records, `467 / 467` pass across Waves 1–8; all 47 short/medium + 46 long batches complete). **Ready for Wave 9 (`gemini_094` – `gemini_104`, first XLong wave).**

---

## Wave 9 (`gemini_094` – `gemini_104`, Prompt v2)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v2** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 11 isolated Antigravity subagents (`neon-seed-generator`)
- **Length Regime:** XLong (1 card/batch; `1152–1358` whitespace-separated words, median `1250`) — first XLong wave (`11` of `33` XLong batches)
- **Batch Range:** `gemini_094` – `gemini_104` (11 batches, 11 cards)
- **First-Attempt JSON Validity:** `11 / 11` batches (`11 / 11` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `11 / 11` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=... --assignments=... --prompt_versions=...`):** `11 / 11` converted, `0` rejected (all carry `prompt_version: v2`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261206 94 104` + strict V01 `record.schema.json` check):** `11 / 11` first-pass, `0` fatal errors, `0` V01 schema errors, `1` benign `W:V10`
- **Cross-Batch & Persona-Bank Collision Audit (Waves 1–9 combined: `gemini_001`–`gemini_104` = 478 records + 2,000-persona bank):** `478 / 478` pass combined; `5` new `W:V15` lines (`2` distinct values):
  - `+84905898481` (×4 in `ac-seed-000237` [`gemini_101`, `p-00548` Mai Văn Ngọc]): **pack-sourced household/relative overlap** — `p-00548` appeared in `OTHER_PEOPLE` (`relation: relative`) of `p-01899` (`Mai Khắc Giáp`) in `ac-seed-000327` (`gemini_016`, Wave 2), where `+84905898481` was also supplied in the pack. Expected by design.
  - `+84918462735` (×1 in `ac-seed-000089` [`gemini_097`, `p-01658`]): **coincidental invented extra-person phone collision** — two isolated batches independently invented `+84918462735` for non-pack third parties (`PHAM THI BICH NGOC` in `ac-seed-000249` [`gemini_057`, Wave 5, `p-00513`] and bank RM `ông trần quốc huy` in `ac-seed-000089` [`gemini_097`, Wave 9, `p-01658`]). Neither belongs to any persona in the 2,000-persona bank; flagged for human review.
  - Plus the 6 previously-documented `W:V15` lines from Waves 1–8 (`5` pack-sourced `OTHER_PEOPLE`/household + `1` shared invented DOB `1968-05-14`). `0` collisions with unrelated personas in `dataset/assets/personas.jsonl` (25,083 indexed structured values).
- **Planted Name Collisions:** `3 / 3` applicable kept (`3 / 4` total, `0` `no word` defects): kept `Bình / bình thường` (`ac-seed-000053`), `Hà / Hà Nội` (`ac-seed-000217`), `Hà / Hà Nội` (`ac-seed-000261`); `1` `no name` (`Giang / Kiên Giang` in `ac-seed-000103`, card has `density=single`, `labels_required=[PHONE]` — adding `PERSON` would violate `density=single`, expected per `WAVE_PLAN.md` §6.4; `Kiên Giang` still appears as `NEG:place_name`)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `240` PII spans (`231` complete, `4` partial, `3` obfuscated, `2` masked, `0` split; `3` `owner=org`, `0` `disclosed=false`, `0` dual-label), `353` negative spans, `3` PII-free records (`ac-seed-000015`, `0199`, `0245`), `18` unique PII labels, `9` unique negative kinds.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 / PACK Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---|---|---|
| `gemini_094` | 1 | 1 / 1 | 0 | 0 | 25 | `0` | none | Pass |
| `gemini_095` | 1 | 1 / 1 | 0 | 10 | 10 | `0` | none | Pass |
| `gemini_096` | 1 | 1 / 1 | 0 | 56 | 35 | `0` | none | Pass |
| `gemini_097` | 1 | 1 / 1 | 0 | 76 | 24 | `7 C05 (5 vals)` | none | Pass |
| `gemini_098` | 1 | 1 / 1 | 0 | 1 | 31 | `0` | none | Pass |
| `gemini_099` | 1 | 1 / 1 | 0 | 0 | 23 | `0` | none | Pass |
| `gemini_100` | 1 | 1 / 1 | 0 | 12 | 36 | `0` | none | Pass |
| `gemini_101` | 1 | 1 / 1 | 0 | 63 | 62 | `16 C05 (8 vals) + 23 PACK (8 vals)` | none | Pass |
| `gemini_102` | 1 | 1 / 1 | 0 | 0 | 42 | `0` | none | Pass |
| `gemini_103` | 1 | 1 / 1 | 0 | 21 | 33 | `0` | `W:V10x1` | Pass |
| `gemini_104` | 1 | 1 / 1 | 0 | 1 | 32 | `0` | none | Pass |
| **Wave 9 Total** | **11** | **11 / 11** | **0** | **240** | **353** | **`23 C05 (13 vals) + 23 PACK (8 vals)`** | **`W:V10x1`** | **Pass** |

### Retry Log

None — all 11 batches (`11 / 11` records) passed on the first generation attempt with zero fatal errors, zero prompt-v2 Rule 6 persona-value `C05` defects, and `3 / 3` applicable planted name collisions retained (`3 / 4` total; `1` `no name` on a `density=single` non-`PERSON` card).

### Warning Audit (`C05`, `PACK`, `V10`)

Every warning across all 11 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, `dataset/seed/batches/gemini_*.txt`, and prompt v2 Rule 6. **Zero persona-value defects** were found — every `C05` and `PACK` warning belongs to an invented extra person not covered by the persona's pack.

#### `C05` & `PACK` Warnings (`23 C05` lines / `13` distinct values + `23 PACK` lines / `8` distinct values — all expected/benign extra-person values)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_097` | `ac-seed-000089` | `W C05 EMAIL huy.tq@vietcombank.com.vn` (×2), `PHONE +84918462735` (pack has other values) | Expected (benign) | Work email and mobile phone (`0918 462 735`) of invented bank RM `Trần Quốc Huy` (pack had no `OTHER_PEOPLE`). Note: `+84918462735` also triggers a cross-batch `W:V15` against an invented recipient phone in `gemini_057` (`ac-seed-000249`, Wave 5) — flagged for review. Persona `Bùi Hồng Chi`'s pack `EMAIL` (`chi.bui@gmail.com`), `NATIONAL_ID` (`096302731671`), `ORGANIZATION`, and `ORG` (`TAX_CODE` `0194563591`, `PHONE` `+842879309868` with `owner=org`) are preserved verbatim; her absent `PHONE` and `BANK_ACCOUNT` are explicitly kept as `NEG:placeholder` per Rule 6. |
| `gemini_097` | `ac-seed-000089` | `W C05 EMAIL phuong.ltm@vietcombank.com.vn` (pack has another `EMAIL`) | Expected (benign) | Work email of invented credit underwriting lead `Lê Thị Minh Phương`. |
| `gemini_097` | `ac-seed-000089` | `W C05 EMAIL lan.ptn@dongaphat.vn`, `PHONE +84907531849` (×2) (pack has other values) | Expected (benign) | Work email and mobile phone (`0907 531 849`) of invented HR manager `Phạm Thị Ngọc Lan` at `Công ty Cổ phần Xây dựng Đông Á Phát`. |
| `gemini_101` | `ac-seed-000237` | `W C05 EMAIL` (4 vals ×2 = 8), `PHONE` (4 vals ×2 = 8); `W PACK IP_ADDRESS` (4 vals, ×10), `OTHER_ID` (4 vals, ×13) | Expected (benign) | Four invented telecom customer rows (`Bùi Thị Thanh Nhàn` / `HNI419726384` / `+84934182756` / `thanhnhan.bui89@gmail.com` / `113.190.47.182`; `Võ Quốc Đạt` / `DNG682054193` / `+84796241835` / `quocdat.vo94@yahoo.com.vn` / `14.177.234.61`; `Lê Trọng Nghĩa` / `HCM704318952` / `+84898517342` / `trongnghia.le91@gmail.com` / `171.244.89.146`; `Phạm Thảo Uyên` / `CTH359184726` / `+84773950416` / `thaouyen.pham98@icloud.com` / `118.69.193.74`) in SQL test-data script (pack had no `OTHER_PEOPLE`). Persona `Mai Văn Ngọc`'s row preserves all four pack values verbatim (`HCM538498697`, `+84905898481`, `maivngoc02@gmail.com`, `123.218.158.93`). |

#### `V10` & Other Warnings (`1` total — benign validator form & phrasing double-count)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_103` | `ac-seed-000261` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **4** (`Phạm Như Hà`, `+84914211843`, `số 56 ngõ 206 Hoàng Hoa Thám, phường Giảng Võ, Hà Nội`, 16-week pregnancy); `_distinct_pii_pieces` counts 6 by double-counting `+84914211843` across its `complete` (`0914 211 843`) and `obfuscated` (`khong chin mot bon, hai mot mot, tam bon ba`, `grp:a`) forms and counting two surface phrasings of the same pregnancy status (`bau 16 tuan`, `thai 16 tuan`) as separate `HEALTH` keys. |

- **Other intra-batch warning codes (`C03`, `V04-W`, `V11-W`, `V13`, `V15` intra-batch, `V16`, `V17-W`, `V20`):** `0` occurrences across all 11 records.

### Quality, Fidelity & Reviewer Notes

- **Pack value fidelity (non-`C05` fields):** Audited all `DATE_OF_BIRTH`, `OTHER_ID`, `DEVICE_ID`, `IP_ADDRESS`, `ORG`, `JOB_TITLE`, `ORGANIZATION`, `ETHNICITY`, `RELIGION`, `MARITAL_STATUS`, `AGE`, `GENDER`, `ADDRESS`, `PASSPORT`, `NATIONAL_ID`, `TAX_CODE`, `BANK_ACCOUNT`, `PHONE`, `EMAIL`, and `PERSON` spans across all 11 records against `dataset/seed/packs.json` and `dataset/seed/batches/gemini_*.txt` — `0` unauthorized pack discrepancies. Every `TAX_CODE` span in Wave 9 (`0194 563 591` with `owner=org` in `0089`) came verbatim from its pack (`0` `CARD_NUMBER` spans in Wave 9). Both invented persona `DATE_OF_BIRTH` values (`14/05/2002` in `0089`, `14/05/1997` in `0217`) match their personas' `birth_year` (`AGE` `24` in `0089` agrees with email date `08/2026`).
- **Items noted for human review (non-validator):**
  - `ac-seed-000089` (`gemini_097`): Invented phone `0918 462 735` (`+84918462735`) for bank RM `Trần Quốc Huy` collided cross-batch (`W:V15`) with the independently invented phone `+84 918 462 735` for recipient `PHAM THI BICH NGOC` in `ac-seed-000249` (`gemini_057`, Wave 5). Neither belongs to any persona in the bank. Also note persona employee code `DAP 2024 0387` (`OTHER_ID`, allowed under Rule 6) and `14/05/2002` DOB pattern (Gemini also invented `14/05/1997` in `0217` and `14/05/1968` in Wave 8).
  - `ac-seed-000103` (`gemini_098`): Planted name collision `Giang / Kiên Giang` has `no name` because the card requires `density=single` with `labels_required=[PHONE]`; the model cleanly replaced name/DOB/gender/email/university fields with `NEG:placeholder` brackets, retained `Kiên Giang` as `NEG:place_name` (province-level hometown is not PII), and disclosed only the pack `PHONE` (`+84 349.357.090`).
  - `ac-seed-000237` (`gemini_101`): All 5 SQL test-data rows are tagged `disclosed=true` per Rule 5 (pack values represent real leaked customer records pasted into the LLM). Cross-batch `W:V15` on `+84905898481` is a pack-sourced household/relative match with `gemini_016` (`ac-seed-000327`).
  - `ac-seed-000271` (`gemini_104`): `density=single` (`labels_required=[NATIONAL_ID]`) on a verdict-summary scenario — the model structured the text as a full acquittal with clean criminal background (`khong co an tich, chua co tien an tien su` left untagged per prompt v2) and omitted defendant name/address, leaving zero untagged PII and disclosing only `079 087 400 475`.
- **Prompt v2 compliance:** `0` extra identifiers invented for any persona; `0` `CRIMINAL_RECORD` false tags (`ac-seed-000271` left clean-record phrasing and `phieu ly lich tu phap` untagged); `3 / 3` applicable planted name collisions retained (`3 / 4` total; `ac-seed-000217` preserved `hà nội` via a business trip even though the pack address was in Hải Phòng).
- **Structural & axis spot-checks:** `0` `json` / `table_csv` / `code` records in Wave 9 (`7` `llm_output`, `3` `multi_turn`, `1` `document`); `2 / 2` `density=single` records (`0103`, `0271`) have exactly 1 disclosed PII span and 0 untagged PII; `3 / 3` `density=zero` records (`0015`, `0199`, `0245`) have `0` PII spans and 0 regex leak hits; `11 / 11` `length=xlong` records fall cleanly inside `600–1500` words (`1152–1358`, median `1250`).
- **Cumulative Seed B progress:** `104 / 126` batches (`478 / 500` records, `478 / 478` pass across Waves 1–9; 11 of 33 XLong batches complete). **Ready for Wave 10 (`gemini_105` – `gemini_115`).**
