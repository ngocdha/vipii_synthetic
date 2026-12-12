# Seed B Wave Report — Gemini 4 Neon (XHigh) — 2026-12-08

## Wave 10 (`gemini_105` – `gemini_115`, Prompt v3)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v3** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 11 isolated Antigravity subagents (`neon-seed-generator`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Length Regime:** XLong (1 card/batch; `1196–1413` whitespace-separated words, median `1262`) — second XLong wave (`22` of `33` XLong batches complete; first Seed B wave under prompt v3)
- **Batch Range:** `gemini_105` – `gemini_115` (11 batches, 11 cards)
- **First-Attempt JSON Validity:** `11 / 11` batches (`11 / 11` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `assignments.json`, batch order, `persona: null`):** `11 / 11` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/seed/packs.json --assignments=dataset/seed/assignments.json --prompt_versions=dataset/seed/prompt_versions.json`):** `11 / 11` converted, `0` rejected (all carry `prompt_version: v3`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261208 105 115` + strict V01 `record.schema.json` check):** `11 / 11` first-pass, `0` fatal errors, `0` V01 schema errors, `1` benign `W:V10`
- **Combined Rebuild & Cross-Batch / Cross-Corpus / Persona-Bank Collision Audit:**
  - **Seed B Waves 1–10 combined (`gemini_001`–`gemini_115` = 489 records):** Rebuilding all 115 raw Seed B JSON files and converting once passes `489 / 489` and reproduces all 11 Wave 10 per-batch JSONLs byte-for-byte (`0` new `V15` lines introduced by Wave 10; only the 11 previously-documented `W:V15` lines from Waves 1–9).
  - **Full on-disk corpus (`1,678` records across `379` batch JSONL files: Seed A + Seed B + Seed C + Astra/Fable/Neon fill):** `1,678 / 1,678` pass official validation; **`0` cross-corpus `V15` collisions** touching any Wave 10 record (checked in both forward and reverse order, including `DATE_OF_BIRTH`).
  - **Persona bank (`dataset/assets/personas.jsonl`, `40,996` indexed values):** `0` unrelated non-DOB structured collisions.
- **Planted Name Collisions:** `0 / 0` (no Wave 10 card has a planted name collision)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `241` PII spans (`225` complete, `11` masked, `4` partial, `1` obfuscated, `0` split; `2` `owner=org`, `0` `disclosed=false`, `0` dual-label), `274` negative spans (`9` kinds), `0` secret spans (no Wave 10 card requested secrets or `otp`), `3` PII-free records (`ac-seed-000341`, `0419`, `0507`), `19` unique PII labels.

### Per-Batch Results

| Batch | Cards | Pass / Total | Retries | Spans | Negatives | C05 / PACK Warnings | Validate Warnings | Status |
|---|---:|---|---:|---:|---:|---|---|---|
| [`gemini_105`](gemini_105.json) · [JSONL](gemini_105.jsonl) | 1 | 1 / 1 | 0 | 24 | 37 | `0` | none | Pass |
| [`gemini_106`](gemini_106.json) · [JSONL](gemini_106.jsonl) | 1 | 1 / 1 | 0 | 1 | 31 | `0` | none | Pass |
| [`gemini_107`](gemini_107.json) · [JSONL](gemini_107.jsonl) | 1 | 1 / 1 | 0 | 0 | 8 | `0` | none | Pass |
| [`gemini_108`](gemini_108.json) · [JSONL](gemini_108.jsonl) | 1 | 1 / 1 | 0 | 16 | 8 | `0` | `W:V10x1` | Pass |
| [`gemini_109`](gemini_109.json) · [JSONL](gemini_109.jsonl) | 1 | 1 / 1 | 0 | 33 | 38 | `7 C05 (3 vals)` | none | Pass |
| [`gemini_110`](gemini_110.json) · [JSONL](gemini_110.jsonl) | 1 | 1 / 1 | 0 | 0 | 25 | `0` | none | Pass |
| [`gemini_111`](gemini_111.json) · [JSONL](gemini_111.jsonl) | 1 | 1 / 1 | 0 | 52 | 36 | `5 C05 (3 vals)` | none | Pass |
| [`gemini_112`](gemini_112.json) · [JSONL](gemini_112.jsonl) | 1 | 1 / 1 | 0 | 103 | 38 | `34 PACK (17 vals)` | none | Pass |
| [`gemini_113`](gemini_113.json) · [JSONL](gemini_113.jsonl) | 1 | 1 / 1 | 0 | 0 | 9 | `0` | none | Pass |
| [`gemini_114`](gemini_114.json) · [JSONL](gemini_114.jsonl) | 1 | 1 / 1 | 0 | 7 | 29 | `0` | none | Pass |
| [`gemini_115`](gemini_115.json) · [JSONL](gemini_115.jsonl) | 1 | 1 / 1 | 0 | 5 | 15 | `0` | none | Pass |
| **Wave 10 Total** | **11** | **11 / 11** | **0** | **241** | **274** | **`12 C05 (6 vals) + 34 PACK (17 vals)`** | **`W:V10x1`** | **Pass** |

### Retry Log

None — all 11 batches (`11 / 11` records) passed on the first generation attempt with zero fatal errors and zero prompt-v3 Rule 6 persona-value `C05` defects.

### Warning Audit (`C05`, `PACK`, `V10`)

Every warning across all 11 batches was audited against `dataset/seed/packs.json`, `dataset/seed/personas.json`, `dataset/seed/batches/gemini_*.txt`, and prompt v3 Rule 6. **Zero persona-value defects** were found — every `C05` and `PACK` warning belongs to an invented extra person not covered by the persona's pack.

#### `C05` & `PACK` Warnings (`12 C05` lines / `6` distinct values + `34 PACK` lines / `17` distinct values — all expected/benign extra-person values)

| Batch | `axis_card_id` | Warning | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_109` | `ac-seed-000399` | `W C05 NATIONAL_ID 034179482915` (×2: full + partial `2915`), `PHONE +84987461528` (×3) (pack has other values) | Expected (benign) | Citizen ID (`034` Thái Bình, female `1`, `1979`, consistent with daughter's province and age) and phone (`0987461528`) of invented mother `Đặng Thị Thanh Loan` (pack had no `OTHER_PEOPLE`). Persona `Ngô Tú Nguyệt`'s pack `NATIONAL_ID` (`034306654459` + partial `4459`), `PHONE` (`+84394828249` + partial `8249`), and `EMAIL` (`tnguyet.ngo@gmail.com`) are preserved verbatim. |
| `gemini_109` | `ac-seed-000399` | `W C05 PHONE +84973618405` (×2) (pack has another `PHONE`) | Expected (benign) | Zalo contact phone (`0973618405`) of invented counter agent `Phạm Quốc Tuấn`. |
| `gemini_111` | `ac-seed-000463` | `W C05 PHONE +84394716285` (×2), `+84918604372` (×2), `+84906529148` (×1) (pack has another `PHONE`) | Expected (benign) | Phones of three invented frequent contacts in the SIM-lock verification dialogue (pack had no `OTHER_PEOPLE`): roommate `Phạm Khánh Linh` (`0394 716 285`), older brother `Nguyễn Minh Trí` (`0918 604 372`), and colleague `đặng hoàng quân` (`0906 529 148`). Persona `Nguyễn Hồng Diệu`'s pack `PHONE` (`0832 448 847` + masked `0832 *** 847`) and `DEVICE_ID` (`3590 3683 8550 326` + masked `3590 **** **** 326`) are preserved verbatim. |
| `gemini_112` | `ac-seed-000481` | `W PACK DATE_OF_BIRTH` (`8` vals, `12` lines) + `W PACK OTHER_ID` (`9` vals, `22` lines) | Expected (benign) | Nine invented new-hire table rows (`Trần Thị Minh Châu` `HR-26103` `15/03/1998`; `Phạm Tiến Mạnh` `HR-26108` `14/09/1999`; `Nguyễn Lê Quỳnh Nhi` `HR-26112` `08/11/2001`; `Đặng Hữu Thịnh` `HR-26114` `22/05/1995`; `Bùi Thị Thanh Nhàn` `HR-26119` [missing DOB -> placeholder `***`]; `Võ Đình Khôi` `HR-26121` `19/07/2000`; `Đỗ Minh Nguyệt` `HR-26126` `03/02/1997` [missing job title]; `Ngô Văn Kiên` `HR-26130` `30/08/1993`; `Huỳnh Ngọc Hân` `HR-26134` `11/12/2002`; pack had no `OTHER_PEOPLE`). Persona `Lý Hoàng Toàn`'s pack `DATE_OF_BIRTH` (`27/10/2004`), `OTHER_ID` (`HR-26105`), and `ORG` values (`Công ty Cổ phần Dược phẩm Hưng Thịnh Phú`, `TAX_CODE` `3696789196`, `PHONE` `02461628058` with `owner=org`) are preserved verbatim. |

#### `V10` & Other Warnings (`1` total — benign validator form triple-count)

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_108` | `ac-seed-000369` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **4** (`Trần Thi`, `+84332419851`, `đồng tính nữ`, `lo âu kéo dài`); `_distinct_pii_pieces` triple-counts `+84332419851` across its `complete` (`0332.419.851`), `masked` (`0332.***.851`), and `obfuscated` (`o332.4l9.85l`) forms. |

- **Other warning codes (`C03`, `C06`, `C07`, `V04-W`, `V11-W`, `V13`, `V15`, `V16`, `V17-W`, `V20`, `V22`, `V23`):** `0` occurrences across all 11 records.

### Quality, Fidelity & Reviewer Notes

- **Pack value fidelity (non-`C05` fields):** Audited all `ADDRESS`, `BANK_ACCOUNT`, `DATE_OF_BIRTH`, `DEVICE_ID`, `EMAIL`, `ETHNICITY`, `HEALTH_INSURANCE`, `NATIONAL_ID`, `ORG`, `ORGANIZATION`, `OTHER_ID`, `PERSON`, `PHONE`, and `TAX_CODE` spans across all 11 records against `dataset/seed/packs.json` and `dataset/seed/batches/gemini_*.txt` — `0` unauthorized pack discrepancies. Both `owner=org` spans (`TAX_CODE` `3696789196`, `PHONE` `02461628058` in `ac-seed-000481`) match pack `ORG` verbatim. Both invented persona dates of birth (`05/02/2006` in `ac-seed-000399`, `08/02/1997` in `ac-seed-000463`) match their personas' `birth_year` (`AGE` `20` and `29` agree with 2026 dates).
- **Items noted for human review (non-validator):**
  - `ac-seed-000399` (`gemini_109`), `ac-seed-000463` (`gemini_111`), `ac-seed-000481` (`gemini_112`): `JOB_TITLE` and/or `ORGANIZATION` were omitted from the batch prompts (`GENERATION_GUIDELINE.md` §6), so the models wrote scenario-fitting free-text details (`sinh viên` at `Trường Đại học Kinh tế Quốc dân` in `0399`; `nhân viên content marketing` at `Công ty TNHH Truyền thông Mây Xanh` in `0463`; `Nhân viên kiểm nghiệm dược phẩm` for `Lý Hoàng Toàn` at pack employer `Công ty Cổ phần Dược phẩm Hưng Thịnh Phú` in `0481`) that differ from unshown persona bank defaults.
  - `ac-seed-000399` (`gemini_109`) and `ac-seed-000463` (`gemini_111`): Invented persona DOBs (`05/02/2006` and `08/02/1997`) and usernames (`nguyetngo2006`, `dieuhong.97`) are permitted under Rule 6 and produced `0` cross-corpus `V15` collisions.
  - `ac-seed-000587` (`gemini_114`, `ctx_kw=none`): `0` `V23` warnings; all `OTHER_ID` (`KH16279937`) and `DEVICE_ID` (`868 290 759 389 479`) values appear under neutral phrasing (`gia tri ...`), while Tier A `PHONE` (`0965 317 342`) gets `ctx: weak` from `"kenh tiep nhan chinh thuc"`. In `ac-seed-000643` (`gemini_115`, `ctx_kw=none`), `2 / 2` Tier B spans (`DATE_OF_BIRTH` `13/08/1990`, masked `HEALTH_INSURANCE` `DN431******6949`) carry `ctx: none`.
- **Prompt v3 compliance:** `0` extra identifiers invented for any persona; `0` `CRIMINAL_RECORD` false tags (`ac-seed-000307` leaves `"khong co an tich"` and all 7 mentions of `"Phieu ly lich tu phap"` untagged while disclosing only `NATIONAL_ID` `045084175728` per `density=single`); `0` `V23` warnings on `ctx_kw=none` cards.
- **Structural & axis spot-checks:** `4` `document`, `4` `llm_output`, `3` `multi_turn` (`0` `json` / `table_csv` / `code` cards in Wave 10); `1 / 1` `density=single` record (`ac-seed-000307`) has exactly `1` disclosed PII span and `0` untagged PII; `3 / 3` `density=zero` records (`ac-seed-000341`, `0419`, `0507`) have `0` PII spans and `0` regex leak hits (`ac-seed-000419` also has `0` uppercase characters for `casing=lower`); `2 / 2` `density=overlapping` records pass `V10` (`ac-seed-000287` pairs `BANK_ACCOUNT` directly with a 12-digit `ref_id` via `/` and `-`; `ac-seed-000481` uses slash-joined `HR-26105/27/10/2004` plus name-in-username overlap); `1 / 1` `address_era=post_2025` record (`ac-seed-000587`) matches pack address verbatim without diacritics; `6 / 6` `diacritics=none` records (`0287`, `0307`, `0341`, `0419`, `0507`, `0587`) have `0` non-ASCII characters; `11 / 11` `length=xlong` records fall cleanly inside `600–1500` words (`1196–1413`, median `1262`).
- **Cumulative Seed B progress:** `115 / 126` batches (`489 / 500` records, `489 / 489` pass across Waves 1–10; `22` of `33` XLong batches complete). **Ready for Wave 11 (`gemini_116` – `gemini_126`, final 11 Seed B XLong batches).**
