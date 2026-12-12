# Fill Wave Report — Gemini 4 Neon (XHigh) — 2026-12-07

## Pilot (`gemini_fill_001` – `gemini_fill_003`, Prompt v3)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v3** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 3 isolated Antigravity subagents (`neon-seed-generator`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Splits & Length Regime:** `dev` (`gemini_fill_001`), `test` (`gemini_fill_002`), `test_ood` (`gemini_fill_003`); Short / Medium (`8` cards/batch; 11 short: `23–53` words, median `48`; 13 medium: `124–174` words, median `133`; both 10–25 word brief `sms_zalo` cards satisfied: `23` and `24` words)
- **Batch Range:** `gemini_fill_001` – `gemini_fill_003` (3 batches, 24 cards, 24 weight units)
- **First-Attempt JSON Validity:** `3 / 3` batches (`24 / 24` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `dataset/fill/assignments.json`, batch order, `persona: null`):** `24 / 24` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/fill/packs.json --assignments=dataset/fill/assignments.json --prompt_versions=dataset/seed/prompt_versions.json`):** `24 / 24` converted, `0` rejected (all carry `prompt_version: v3`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261207 1 3 --plan=dataset/fill` + manual V01 `record.schema.json` check):** `24 / 24` first-pass, `0` fatal errors, `0` V01 schema errors, `1` benign `W:V10`
- **Combined Rebuild & Cross-Corpus / Persona-Bank Collision Audit:** Merging the 3 raw pilot JSON files and converting once reproduced the 3 per-batch JSONLs byte-for-byte with `24 / 24` unique record IDs and `24 / 24` passing. Across all 1,017 records generated to date (`205` batch files: Seed A + Seed B + Seed C + Astra/Fable/Neon fill pilots), `1,017 / 1,017` pass with `0` `V15` lines on Neon fill pilot records; `0` unrelated collisions against `37,113` indexed structured values in `dataset/assets/personas.jsonl`.
- **Planted Name Collisions:** `1 / 1` kept (`An / An Giang` in `ac-fill-testood-000015` — kept via business trip to `An Giang` while preserving the pack's Bình Dương / TP. Hồ Chí Minh addresses)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `103` PII spans (`96` complete, `2` partial, `3` masked, `2` split, `0` obfuscated; `0` `owner=org`, `1` `disclosed=false`, `1` dual-label), `86` negative spans (`8` kinds), `18` secret spans (`6` kinds — all 6 secret kinds exercised), `7` PII-free records (`ac-fill-dev-000013`, `0021`; `ac-fill-test-000010`, `0013`, `0019`; `ac-fill-testood-000006`, `0022`), `21` unique PII labels.

### Per-Batch Results

| Batch | Split | Cards | Pass / Total | Retries | Spans | Negatives | Secrets | C05 / PACK Warnings | Validate Warnings | Status |
|---|---|---:|---|---:|---:|---:|---:|---|---|---|
| [`gemini_fill_001`](gemini_fill_001.json) · [JSONL](gemini_fill_001.jsonl) | `dev` | 8 | 8 / 8 | 0 | 26 | 29 | 9 | `0` | none | Pass |
| [`gemini_fill_002`](gemini_fill_002.json) · [JSONL](gemini_fill_002.jsonl) | `test` | 8 | 8 / 8 | 0 | 32 | 31 | 8 | `0` | none | Pass |
| [`gemini_fill_003`](gemini_fill_003.json) · [JSONL](gemini_fill_003.jsonl) | `test_ood` | 8 | 8 / 8 | 0 | 45 | 26 | 1 | `0` | `W:V10x1` | Pass |
| **Pilot Total** | **all 3** | **24** | **24 / 24** | **0** | **103** | **86** | **18** | **`0`** | **`W:V10x1`** | **Pass** |

### Pilot Checks (`WAVE_PLAN.md` §10.3)

| Check | Result |
|---|---|
| **Secrets** | `16 / 16` required secret values across 11 cards (`18` total tagged mentions; `ac-fill-test-000024` repeated and tagged both `otp` and `card_expiry` twice) matched their packs verbatim and exercised all 6 secret kinds (`otp` ×4, `pin` ×2, `cvv` ×1, `card_expiry` ×4, `password` ×3, `api_key` ×4). `0` `C06`, `0` `V22`, `0` secrets tagged as PII or `NEG:`. |
| **Identifier-shaped look-alikes** | `19 / 19` required confusables across 12 cards (`PHONE`, `NATIONAL_ID`, `OLD_NATIONAL_ID`, `CARD_NUMBER`, `PASSPORT` shapes) appeared bare and verbatim in the exact role specified by `how`, tagged with the intended `NEG:` kind (`ref_id` or `product_code`) and `confusable_with` shape. `C07` occurred on `0 / 12` applicable cards. |
| **Keyword-free context (`ctx_kw: none`)** | `V23` occurred on `0 / 7` cards requesting `ctx_kw: none` (`ac-fill-dev-000002`; `ac-fill-test-000004`, `0016`, `0022`; `ac-fill-testood-000002`, `0015`, `0018`). All `13 / 13` Tier B spans (and all `25 / 25` `ctx`-bearing spans) on those 7 cards carried `ctx: none`. Across the entire pilot, `14 / 27` Tier B spans (**51.9%**) carried `ctx: none` (`14` `none`, `13` `strong`). |
| **Dual roles** | `1 / 1` applicable pack (`ac-fill-testood-000009`, where `TAX_CODE` is the 12-digit citizen ID `001184950069`) tagged `MST: ⟦NATIONAL_ID+TAX_CODE|001 184 950 069⟧`, converting to `label: NATIONAL_ID`, `alt_labels: ["TAX_CODE"]`, `normalized: "001184950069"`. |

### Retry Log

None — all 3 batches (`24 / 24` records) passed on the first generation attempt with zero fatal errors, zero `C05`/`PACK` warnings, zero `C06`/`C07`/`V22`/`V23` findings, and `1 / 1` planted name collision retained.

### Warning Audit (`C05`, `PACK`, `V10`, `V20`, `V23`)

- **`C05` & `PACK` warnings:** `0` occurrences across all 24 records.
- **`C03`, `C07`, `V04-W`, `V11-W`, `V13`, `V15`, `V16`, `V17-W`, `V20`, `V23`:** `0` occurrences across all 24 records.
- **`V10` warnings (`1` total — benign validator form double-count):**

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_fill_003` | `ac-fill-testood-000026` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5** (`Hà Văn Bình`, `Võ Văn Toản`, `1334469490`, `toanpro011`, `113.253.216.163`); `_distinct_pii_pieces` double-counts `BANK_ACCOUNT` `1334469490` across its `complete` (`1334469490`) and `masked` (`1334***490`, `group: a`) forms. |

### Quality, Fidelity & Reviewer Notes

- **Pack value fidelity:** Audited all 24 raw and converted records against `dataset/fill/packs.json` and `dataset/fill/batches/gemini_fill_001.txt`–`003.txt` — `0` unauthorized pack discrepancies. Every `OTHER_PEOPLE` person used (`Trần Như Khuê` in `dev-000009`, `Phạm Thùy Thanh` in `test-000022`, `Phan Thị Hậu` in `testood-000015`, `Lê Mạnh Chính` in `testood-000018`, `Hà Văn Bình` in `testood-000026`) matches the pack verbatim. Where a scenario mentioned an identifier omitted from the pack (e.g. email in `dev-000029`, IMEI/email in `dev-000037`, second driver's identifiers in `testood-000002`), the model left it out or referred to it without a value per Rule 6.
- **Items noted for human review (non-validator):**
  - `ac-fill-testood-000029` (`gemini_fill_003`): Persona `Phạm Thị Xuyến` (`birth_year=1989`) had no `DATE_OF_BIRTH` in `packs.json`; the model invented `14/05/1989` (consistent with `birth_year=1989` and permitted by Rule 6; note that Neon frequently picks `14/05/YYYY` when inventing a DOB, also seen in Seed B Waves 8–9 — caused `0` `V15` collisions). It also invented inspecting officer `Nguyen Hoang Lam` (`PERSON`, pack had no `OTHER_PEOPLE`).
  - `ac-fill-testood-000002` (`gemini_fill_003`): Satisfies `disclosed_example: true` cleanly with `⟦DRIVER_LICENSE#a|790090012345⟧` (`disclosed: false`, `form: complete`, `normalized: null`) while keeping all real pack values `disclosed: true`.
  - `ac-fill-testood-000018` (`gemini_fill_003`): `casing=lower` lowercased persona passport `p6110395` while keeping confusable `TB5542223` uppercase verbatim per the pack's `CONFUSABLES` instruction.
- **Structural & axis spot-checks:** `3 / 3` `json` records (`dev-000025`, `test-000024`, `testood-000015`) parse cleanly; `3 / 3` `code` records (`testood-000006`, `0022`, `0026`, YAML configs) are structurally valid; `1 / 1` `density=single` record (`dev-000002`) has exactly 1 disclosed PII span; `7 / 7` `density=zero` records have `0` PII spans; `3 / 3` `density=overlapping` records (`dev-000017`, `test-000016`, `testood-000002`) contain back-to-back slash-separated identifiers; `1 / 1` `address_era=both` (`testood-000015`) and `1 / 1` `address_era=pre_2025` (`testood-000029`) match their packs verbatim; `24 / 24` records fit their length regimes.
- **Pilot decision:** All §10.3 pilot checks passed on the first attempt with zero defects. **Neon Fill is cleared for Wave N1 (`gemini_fill_004` – `gemini_fill_016`, 13 batches / 68 cards).**

---

## Wave N1 (`gemini_fill_004` – `gemini_fill_016`, Prompt v3)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v3** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 13 isolated Antigravity subagents (`neon-seed-generator`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Split & Length Regime:** `dev` (completes Neon fill `dev`: `76` cards with `gemini_fill_001`); 8 short/medium batches (`004`–`011`, `011` has 3 cards; 31 short: `20–54` words, median `47`; 28 medium: `107–180` words, median `157`; all `4 / 4` brief `10–25` word cards satisfied: `20`, `22`, `23`, `24` words) and 5 long batches (`012`–`016`, `016` has 1 card; 9 long: `448–536` words, median `482`)
- **Batch Range:** `gemini_fill_004` – `gemini_fill_016` (13 batches, 68 cards, 86 weight units; launched before Seed B Waves 10–11)
- **First-Attempt JSON Validity:** `13 / 13` batches (`68 / 68` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `dataset/fill/assignments.json`, batch order, `persona: null`):** `68 / 68` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/fill/packs.json --assignments=dataset/fill/assignments.json --prompt_versions=dataset/seed/prompt_versions.json`):** `68 / 68` converted, `0` rejected (all carry `prompt_version: v3`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261207 4 16 --plan=dataset/fill` + manual V01 `record.schema.json` check):** `68 / 68` first-pass, `0` fatal errors, `0` V01 schema errors, `9` total warnings (`3 × C05`, `4 × PACK`, `1 × V16`, `1 × V20` — all audited benign)
- **Combined Rebuild & Cross-Corpus / Persona-Bank Collision Audit:** Merging `gemini_fill_001` – `gemini_fill_016` (Pilot + N1, 92 raw records) and converting once reproduced the 16 per-batch JSONLs byte-for-byte with `92 / 92` unique record IDs and `92 / 92` passing (`0` `V15` within Neon Fill). Across all `1,151` records generated to date (`231` batch files: Seed A + Seed B + Seed C + Astra/Fable/Neon fill), `1,151 / 1,151` pass; all `6` cross-corpus `V15` lines touching Wave N1 records (`ac-fill-dev-000163`, `000167`, `000231`, `000287`, `000005`, `000247`) are pack-assigned values (`in_pack=True`, `4` from same-household relatives and `2` pack values from the frozen fill plan). `0` invented-value collisions across the corpus and `0` unrelated non-DOB structured collisions against `33,736` indexed `(label, value)` pairs in `dataset/assets/personas.jsonl`.
- **Planted Name Collisions:** `0 / 0` (no Wave N1 card has a planted name collision)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `350` PII spans (`323` complete, `12` masked, `10` split, `5` partial, `0` obfuscated; `0` `owner=org`, `0` `disclosed=false`, `5` dual-label spans across `3` cards), `284` negative spans (`8` kinds), `47` secret spans (`6` kinds — all 6 secret kinds exercised), `17` PII-free records, `27` unique PII labels.

### Per-Batch Results (Wave N1)

| Batch | Split / Regime | Cards | Pass / Total | Retries | Spans | Negatives | Secrets | C05 / PACK Warnings | Validate Warnings | Status |
|---|---|---:|---|---:|---:|---:|---:|---|---|---|
| [`gemini_fill_004`](gemini_fill_004.json) · [JSONL](gemini_fill_004.jsonl) | `dev` (4 short, 4 med) | 8 | 8 / 8 | 0 | 37 | 24 | 4 | `2 C05, 2 PACK` (extra person) | none | Pass |
| [`gemini_fill_005`](gemini_fill_005.json) · [JSONL](gemini_fill_005.jsonl) | `dev` (4 short, 4 med) | 8 | 8 / 8 | 0 | 34 | 26 | 7 | `0` | none | Pass |
| [`gemini_fill_006`](gemini_fill_006.json) · [JSONL](gemini_fill_006.jsonl) | `dev` (4 short, 4 med) | 8 | 8 / 8 | 0 | 49 | 22 | 7 | `0` | none | Pass |
| [`gemini_fill_007`](gemini_fill_007.json) · [JSONL](gemini_fill_007.jsonl) | `dev` (5 short, 3 med) | 8 | 8 / 8 | 0 | 21 | 21 | 4 | `1 PACK` (persona DOB) | `W:V16x1` | Pass |
| [`gemini_fill_008`](gemini_fill_008.json) · [JSONL](gemini_fill_008.jsonl) | `dev` (3 short, 5 med) | 8 | 8 / 8 | 0 | 32 | 31 | 5 | `0` | none | Pass |
| [`gemini_fill_009`](gemini_fill_009.json) · [JSONL](gemini_fill_009.jsonl) | `dev` (5 short, 3 med) | 8 | 8 / 8 | 0 | 52 | 23 | 3 | `0` | none | Pass |
| [`gemini_fill_010`](gemini_fill_010.json) · [JSONL](gemini_fill_010.jsonl) | `dev` (4 short, 4 med) | 8 | 8 / 8 | 0 | 25 | 28 | 2 | `1 PACK` (persona DOB) | none | Pass |
| [`gemini_fill_011`](gemini_fill_011.json) · [JSONL](gemini_fill_011.jsonl) | `dev` (2 short, 1 med) | 3 | 3 / 3 | 0 | 9 | 9 | 2 | `0` | `W:V20x1` | Pass |
| [`gemini_fill_012`](gemini_fill_012.json) · [JSONL](gemini_fill_012.jsonl) | `dev` (2 long) | 2 | 2 / 2 | 0 | 38 | 13 | 0 | `1 C05` (extra person) | none | Pass |
| [`gemini_fill_013`](gemini_fill_013.json) · [JSONL](gemini_fill_013.jsonl) | `dev` (2 long) | 2 | 2 / 2 | 0 | 10 | 28 | 8 | `0` | none | Pass |
| [`gemini_fill_014`](gemini_fill_014.json) · [JSONL](gemini_fill_014.jsonl) | `dev` (2 long) | 2 | 2 / 2 | 0 | 1 | 17 | 2 | `0` | none | Pass |
| [`gemini_fill_015`](gemini_fill_015.json) · [JSONL](gemini_fill_015.jsonl) | `dev` (2 long) | 2 | 2 / 2 | 0 | 35 | 32 | 3 | `0` | none | Pass |
| [`gemini_fill_016`](gemini_fill_016.json) · [JSONL](gemini_fill_016.jsonl) | `dev` (1 long) | 1 | 1 / 1 | 0 | 7 | 10 | 0 | `0` | none | Pass |
| **Wave N1 Total** | **`dev` (8 s/m, 5 long)** | **68** | **68 / 68** | **0** | **350** | **284** | **47** | **`3 C05, 4 PACK`** | **`W:V16x1, W:V20x1`** | **Pass** |

### Fill Quality Checks (`WAVE_PLAN.md` §10.3)

| Check | Result |
|---|---|
| **Secrets** | `40 / 40` required secret values matched their packs verbatim (`47` total tagged mentions across all 6 kinds: `api_key` ×10, `otp` ×9, `cvv` ×8, `password` ×8, `card_expiry` ×7, `pin` ×5). `0` `C06`, `0` `V22`, `0` secrets tagged as PII or `NEG:`, `0` untagged secret repeats (3-digit CVV substrings checked in `ac-fill-dev-000263` and `000129` were digits inside a card number and passport, while every actual CVV mention was tagged `SECRET:cvv`). |
| **Identifier-shaped look-alikes** | `50 / 50` required confusables across 33 cards appeared bare and verbatim with the exact intended `NEG:` kind and `confusable_with` shape (`0` `C07`, `0` tagged as PII). |
| **Keyword-free context (`ctx_kw: none`)** | `V23` occurred on `0 / 10` cards requesting `ctx_kw: none`. On those 10 cards, `16 / 16` (**100%**) of Tier B spans and `26 / 27` of all `ctx`-bearing spans carried `ctx: none` (the single `weak` span is Tier A `PHONE` `+84 842 091 226` after `"gọi hay nhắn liền cho mik qua"` in `ac-fill-dev-000113`). Across all Wave N1 records, `26 / 101` Tier B spans (**25.7%**) carried `ctx: none` (`26` `none`, `8` `weak`, `67` `strong`). |
| **Dual roles** | `3 / 3` applicable packs tagged with exact dual labels: `ac-fill-dev-000097` (`NATIONAL_ID+TAX_CODE` ×3: partial `0692` + two complete `027.198.910.692`), `ac-fill-dev-000141` (`NATIONAL_ID+SOCIAL_INSURANCE`: `001.201.473.507`), and `ac-fill-dev-000167` (`NATIONAL_ID+SOCIAL_INSURANCE`: `001 079 386 399`). |

### Retry Log (Wave N1)

None — all 13 batches (`68 / 68` records) passed on the first generation attempt with zero fatal errors and zero retries.

### Warning Audit (`C05`, `PACK`, `V16`, `V20`)

- **`C03`, `C06`, `C07`, `V04-W`, `V10`, `V11-W`, `V13`, `V15`, `V17-W`, `V22`, `V23`:** `0` occurrences across all 68 Wave N1 records.
- **`C05` warnings (`3` total — all benign extra people):**

| Batch | `axis_card_id` | Label / Value | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_fill_004` | `ac-fill-dev-000069` | `EMAIL` `quangdung.tran89@outlook.com` | Benign | Invented second SQL customer row `Trần Quang Dũng` for `density=dense` ("vài dòng khách hàng mẫu"); persona `Nguyễn Thị Thu` keeps all 4 pack values verbatim. |
| `gemini_fill_004` | `ac-fill-dev-000069` | `NATIONAL_ID` `031089472915` | Benign | Same invented SQL row `Trần Quang Dũng` (`031` Hải Phòng, male, `1989`, consistent with `1989-11-24`). |
| `gemini_fill_012` | `ac-fill-dev-000033` | `EMAIL` `huyen.pham@dhnn.edu.vn` | Benign | Invented International Office staff sender `pham khanh huyen`; persona `Lê Gia Mai` (`mai.le75@gmail.com`) and `OTHER_PEOPLE` student `Nguyễn Khánh Cẩm Thương` (`kcthuong.nguyen@gmail.com`) both keep their pack emails verbatim. |

- **`PACK` warnings (`4` total — all benign):**

| Batch | `axis_card_id` | Label / Value | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_fill_004` | `ac-fill-dev-000069` | `DATE_OF_BIRTH` `1989-11-24` | Benign | Same invented SQL row `Trần Quang Dũng`. |
| `gemini_fill_004` | `ac-fill-dev-000069` | `IP_ADDRESS` `113.190.84.217` | Benign | Same invented SQL row `Trần Quang Dũng`. |
| `gemini_fill_007` | `ac-fill-dev-000155` | `DATE_OF_BIRTH` `1954-08-14` | Benign | Persona `Lâm Quỳnh Yến` (`birth_year=1954`) had no `DATE_OF_BIRTH` in pack (only `OTHER_PEOPLE` child `Bùi Hoài Chi` had `1979-02-19`); invented DOB matches `birth_year=1954` per Rule 6. |
| `gemini_fill_010` | `ac-fill-dev-000271` | `DATE_OF_BIRTH` `2020-03-14` | Benign | Persona `Lê Quỳnh Phượng` (`birth_year=2020`, age 6) had no `DATE_OF_BIRTH` in pack (only `OTHER_PEOPLE` parent `Lê Duy Dũng` had `1986-08-17`); invented DOB matches `birth_year=2020` per Rule 6. |

- **Validate warnings (`2` total — both benign):**

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_fill_007` | `ac-fill-dev-000171` | `W V16` | `code_switch=heavy but very few English carrier words found (en=2, vi=9)` | Benign | Brief `10–25` word `sms_zalo` card (`23` words total); genuinely alternates Vietnamese and English clauses (`common room pin mới là 9237 nha, weekly cleaning on 08/11/2026. / mã khách hàng 313046669 ký từ 28/09/2023, call 18006131 if needed nhé` — 9 English words total, only 2 in `V16`'s stopword list). |
| `gemini_fill_011` | `ac-fill-dev-000299` | `W V20` | `no PERSON span is a variant of persona name 'Nguyễn Nam': ['Thuong']` | Benign | Brief `24`-word Zalo message where grandfather `Nguyễn Nam` texts granddaughter `Nguyễn Thị Thương` (`OTHER_PEOPLE`), naturally referring to himself as `"ong"` and addressing `"Thuong"`; `PERSON` not required. |

### Quality, Fidelity & Reviewer Notes (Wave N1)

- **Invented persona dates of birth / internal codes (unflagged by `C05`/`PACK` because pack lacked the field — noted for human review):**
  - `ac-fill-dev-000101` (`gemini_fill_005`): `DATE_OF_BIRTH` `14/08/1970` (matches `Trần Thị Quỳnh`, `birth_year=1970`), `OTHER_ID` `88KT0418` (alumni student ID).
  - `ac-fill-dev-000167` (`gemini_fill_007`): `DATE_OF_BIRTH` `14/06/1979` (matches `Nguyễn Văn Việt`, `birth_year=1979`).
  - `ac-fill-dev-000255` (`gemini_fill_010`): `DATE_OF_BIRTH` `18/05/2001` (matches `Nguyễn Đức Đạt`, `birth_year=2001`).
  - `ac-fill-dev-000259` (`gemini_fill_011`): `DATE_OF_BIRTH` `14/08/1987` (matches `Ngô Văn Tuấn`, `birth_year=1987`).
  - `ac-fill-dev-000129` (`gemini_fill_013`): `DATE_OF_BIRTH` `14/05/1993` (matches `Viên Quỳnh Dung`, `birth_year=1993`).
  - *(Pattern note for reviewers: 6 of 7 invented persona DOBs in Wave N1 fall on day `14` — `14/03`, `14/05`, `14/06`, `14/08` — matching the day-14 preference noted in Pilot and Seed B Waves 8–9; caused `0` `V15` collisions.)*
- **Structural & axis spot-checks:** `6 / 6` `json` and `4 / 4` `table_csv` records parse cleanly; `8 / 8` `density=single` records have exactly `1` PII span; `17 / 17` `density=zero` records have `0` PII spans; `17 / 17` special `form_targets` (`masked`, `split`, `partial`) satisfied; `6 / 6` address cards (`3` `pre_2025`, `3` `post_2025`) match their packs verbatim; `2 / 2` underage persona cards (`ac-fill-dev-000271` age 6, `ac-fill-dev-000005` age 14) use the parent's `PHONE` from `OTHER_PEOPLE`; `68 / 68` records fit their length regimes.
- **Wave N1 status:** Completes Neon Fill `dev` (`76 / 76` dev cards across Pilot `001` + Wave N1 `004`–`016`). Ready for **Wave N2 (`gemini_fill_017` – `gemini_fill_029`, 13 batches / 104 `test` cards)** or Seed B Waves 10–11.


---

## Wave N2 (`gemini_fill_017` – `gemini_fill_029`, Prompt v3)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v3** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 13 isolated Antigravity subagents (`neon-seed-generator`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Split & Length Regime:** `test`, Short / Medium (`8` cards/batch; 53 short: `22–54` words, median `48`; 51 medium: `89–184` words, median `153`; all `5 / 5` brief `10–25` word cards satisfied: `24`, `24`, `22`, `24`, `24` words)
- **Batch Range:** `gemini_fill_017` – `gemini_fill_029` (13 batches, 104 cards, 104 weight units; launched before Seed B Waves 10–11)
- **First-Attempt JSON Validity:** `13 / 13` batches (`104 / 104` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `dataset/fill/assignments.json`, batch order, `persona: null`):** `104 / 104` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/fill/packs.json --assignments=dataset/fill/assignments.json --prompt_versions=dataset/seed/prompt_versions.json`):** `104 / 104` converted, `0` rejected (all carry `prompt_version: v3`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261207 17 29 --plan=dataset/fill` + manual V01 `record.schema.json` check):** `104 / 104` first-pass, `0` fatal errors, `0` V01 schema errors, `11` total warnings (`1 × C05`, `3 × PACK`, `4 × V10`, `1 × V20`, `2 × V23` — all audited benign)
- **Combined Rebuild & Cross-Corpus / Persona-Bank Collision Audit:** Merging `gemini_fill_001` – `gemini_fill_029` (Pilot + N1 + N2, `196` raw records) and converting once reproduced the `29` per-batch JSONLs byte-for-byte (`477,886` bytes) with `196 / 196` unique record IDs and `196 / 196` passing (`1` `V15` within Neon Fill: `ac-fill-test-000259` `p-00981` and `ac-fill-test-000022` `p-00295` sharing pack-assigned `+84393993306`, where `p-00981` is in `ac-fill-test-000022`'s `OTHER_PEOPLE`). Across all `1,486` records generated to date (`290` batch files: Seed A + Seed B + Seed C + Astra/Fable/Neon fill), `1,486 / 1,486` pass; `7` cross-corpus `V15` lines touch Wave N2 records: `6` are pack-assigned values (`in_pack=True`, where the Wave N2 persona legitimately appeared in `OTHER_PEOPLE` of an earlier record's pack: `000030`/`ac-seed-000349`, `000203`/`ac-seed-000858`, `000259`/`ac-fill-test-000022`, `000296`/`ac-seed-000790`, `000325`/`ac-seed-000713`, `000347`/`ac-seed-000743`) and `1` is a benign coincidental invented calendar DOB (`2005-09-14` in `ac-fill-test-000231` vs `ac-seed-000636`). `0` invented unique-ID collisions across the corpus and `0` unrelated non-DOB structured collisions against `31,308` indexed `(label, value)` pairs in `dataset/assets/personas.jsonl`.
- **Planted Name Collisions:** `3 / 3` kept (`Thái / Thái Bình` in `ac-fill-test-000165`, `Phú / Phú Quốc` in `ac-fill-test-000188`, `Trang / trang web` in `ac-fill-test-000282`)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `404` PII spans (`368` complete, `18` partial, `12` split, `6` masked, `0` obfuscated; `6` `owner=org`, `5` `disclosed=false`, `11` dual-label spans across `9` cards), `351` negative spans (`9` kinds), `48` secret spans (`6` kinds — all 6 secret kinds exercised), `24` PII-free records, `27` unique PII labels.

### Per-Batch Results (Wave N2)

| Batch | Split / Regime | Cards | Pass / Total | Retries | Spans | Negatives | Secrets | C05 / PACK Warnings | Validate Warnings | Status |
|---|---|---:|---|---:|---:|---:|---:|---|---|---|
| [`gemini_fill_017`](gemini_fill_017.json) · [JSONL](gemini_fill_017.jsonl) | `test` (4 short, 4 med) | 8 | 8 / 8 | 0 | 48 | 29 | 4 | `0` | `W:V10x1, W:V20x1` | Pass |
| [`gemini_fill_018`](gemini_fill_018.json) · [JSONL](gemini_fill_018.jsonl) | `test` (3 short, 5 med) | 8 | 8 / 8 | 0 | 38 | 27 | 9 | `0` | none | Pass |
| [`gemini_fill_019`](gemini_fill_019.json) · [JSONL](gemini_fill_019.jsonl) | `test` (5 short, 3 med) | 8 | 8 / 8 | 0 | 28 | 22 | 6 | `0` | `W:V10x1` | Pass |
| [`gemini_fill_020`](gemini_fill_020.json) · [JSONL](gemini_fill_020.jsonl) | `test` (3 short, 5 med) | 8 | 8 / 8 | 0 | 27 | 29 | 7 | `0` | `W:V23x1` | Pass |
| [`gemini_fill_021`](gemini_fill_021.json) · [JSONL](gemini_fill_021.jsonl) | `test` (5 short, 3 med) | 8 | 8 / 8 | 0 | 34 | 23 | 5 | `1 C05, 1 PACK` (extra person / internal IP) | none | Pass |
| [`gemini_fill_022`](gemini_fill_022.json) · [JSONL](gemini_fill_022.jsonl) | `test` (5 short, 3 med) | 8 | 8 / 8 | 0 | 26 | 26 | 5 | `0` | none | Pass |
| [`gemini_fill_023`](gemini_fill_023.json) · [JSONL](gemini_fill_023.jsonl) | `test` (4 short, 4 med) | 8 | 8 / 8 | 0 | 34 | 35 | 5 | `0` | none | Pass |
| [`gemini_fill_024`](gemini_fill_024.json) · [JSONL](gemini_fill_024.jsonl) | `test` (3 short, 5 med) | 8 | 8 / 8 | 0 | 41 | 36 | 3 | `1 PACK` (persona DOB) | `W:V10x1` | Pass |
| [`gemini_fill_025`](gemini_fill_025.json) · [JSONL](gemini_fill_025.jsonl) | `test` (5 short, 3 med) | 8 | 8 / 8 | 0 | 27 | 22 | 0 | `0` | `W:V10x1` | Pass |
| [`gemini_fill_026`](gemini_fill_026.json) · [JSONL](gemini_fill_026.jsonl) | `test` (4 short, 4 med) | 8 | 8 / 8 | 0 | 16 | 31 | 2 | `0` | none | Pass |
| [`gemini_fill_027`](gemini_fill_027.json) · [JSONL](gemini_fill_027.jsonl) | `test` (4 short, 4 med) | 8 | 8 / 8 | 0 | 17 | 36 | 2 | `1 PACK` (persona DOB) | none | Pass |
| [`gemini_fill_028`](gemini_fill_028.json) · [JSONL](gemini_fill_028.jsonl) | `test` (3 short, 5 med) | 8 | 8 / 8 | 0 | 41 | 16 | 0 | `0` | none | Pass |
| [`gemini_fill_029`](gemini_fill_029.json) · [JSONL](gemini_fill_029.jsonl) | `test` (5 short, 3 med) | 8 | 8 / 8 | 0 | 27 | 19 | 0 | `0` | `W:V23x1` | Pass |
| **Wave N2 Total** | **`test` (13 s/m)** | **104** | **104 / 104** | **0** | **404** | **351** | **48** | **`1 C05, 3 PACK`** | **`W:V10x4, W:V20x1, W:V23x2`** | **Pass** |

### Fill Quality Checks (`WAVE_PLAN.md` §10.3)

| Check | Result |
|---|---|
| **Secrets** | `46 / 46` required secret values across `31` cards matched their packs verbatim (`48` total tagged mentions across all 6 kinds: `api_key` ×10, `card_expiry` ×9, `otp` ×8, `pin` ×8, `cvv` ×7, `password` ×6; `ac-fill-test-000109` and `000149` each repeated and tagged `api_key` twice). `0` `C06`, `0` `V22`, `0` secrets tagged as PII or `NEG:`, `0` untagged secret repeats. |
| **Identifier-shaped look-alikes** | `80 / 80` required confusables across `56` cards appeared bare with the exact intended `NEG:` kind and `confusable_with` shape (`79` exact-case verbatim; `1` lowercased `mx9080609` from `MX9080609` on `casing=lower` card `ac-fill-test-000059`, `confusable_with: ["PASSPORT"]`). `C07` occurred on `0 / 56` applicable cards, `0` tagged as PII. |
| **Keyword-free context (`ctx_kw: none`)** | `V23` occurred on `2 / 23` cards requesting `ctx_kw: none` (`ac-fill-test-000126`, `ac-fill-test-000358` — both Tier A `PHONE` after the verb `"liên hệ"` with no type-naming word). On those 23 cards, `33 / 34` Tier B spans (**97.1%**) carried `ctx: none` (`0 / 34` `strong`; the single `weak` Tier B span is `DRIVER_LICENSE` `7912.4230.6567` in `ac-fill-test-000338`) and `51 / 56` of all `ctx`-bearing spans carried `ctx: none` (`51` `none`, `3` `weak`, `2` `strong`). Across all Wave N2 records, `42 / 122` Tier B spans (**34.4%**) carried `ctx: none` (`42` `none`, `6` `weak`, `74` `strong`). |
| **Dual roles** | `9 / 9` applicable packs tagged with exact dual labels (`11` spans total): `NATIONAL_ID+TAX_CODE` on `7` cards (`ac-fill-test-000027`, `000064`, `000138`, `000237` ×2 complete+partial, `000246`, `000250` ×2 split, `000253`) and `NATIONAL_ID+SOCIAL_INSURANCE` on `2` cards (`ac-fill-test-000325`, `000352`). |

### Retry Log (Wave N2)

None — all 13 batches (`104 / 104` records) passed on the first generation attempt with zero fatal errors and zero retries.

### Warning Audit (`C05`, `PACK`, `V10`, `V20`, `V23`)

- **`C03`, `C06`, `C07`, `V04-W`, `V11-W`, `V13`, `V15` (within-batch), `V16`, `V17-W`, `V22`:** `0` occurrences across all 104 Wave N2 records.
- **`C05` warnings (`1` total — benign extra person):**

| Batch | `axis_card_id` | Label / Value | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_fill_021` | `ac-fill-test-000152` | `PHONE` `+84918432607` | Benign | Invented phone of reporting officer `Trần Quốc Bảo` (`người phản ánh`, pack had no `OTHER_PEOPLE`); persona `Bùi Mạnh Tiến` keeps all 4 pack values verbatim (`NATIONAL_ID`, `EMAIL`, `USERNAME`, `IP_ADDRESS`). |

- **`PACK` warnings (`3` total — all benign):**

| Batch | `axis_card_id` | Label / Value | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_fill_021` | `ac-fill-test-000152` | `IP_ADDRESS` `10.14.82.37` | Benign | Internal officer/server IP (`dia chi ip noi bo`, RFC1918) requested by scenario alongside officer account `cb.tqbao`; persona's access IP `116.218.148.11` is kept verbatim (reviewer may verify `owner: person` vs `org`). |
| `gemini_fill_024` | `ac-fill-test-000231` | `DATE_OF_BIRTH` `2005-09-14` | Benign | Persona `Ngô Kim Thư` (`birth_year=2005`) had no `DATE_OF_BIRTH` in pack (only `OTHER_PEOPLE` `Nguyễn Đình Quang Cường` had `1997-05-28`, used verbatim); invented DOB matches `birth_year=2005` per Rule 6. |
| `gemini_fill_027` | `ac-fill-test-000310` | `DATE_OF_BIRTH` `1957-08-14` | Benign | Persona `Đặng Văn Bảo` (`birth_year=1957`) had no `DATE_OF_BIRTH` in pack (only `OTHER_PEOPLE` `Võ Thanh Phú` had `1979-12-14`); invented DOB matches `birth_year=1957` per Rule 6. |

- **Validate warnings (`7` total — all benign):**

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_fill_017` | `ac-fill-test-000047` | `W V20` | `no PERSON span is a variant of persona name 'Nguyễn Mai Vân': ['cao xuân minh']` | Benign | First-person parent (`"mk"`) paying tuition for child `Cao Xuân Minh` (`OTHER_PEOPLE`); `PERSON` is not in `labels_required`. |
| `gemini_fill_017` | `ac-fill-test-000036` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5**; validator double-counts `PASSPORT` `P9663441` across `complete` (`p9663441`) and `partial` (`3441`, `group: a`). |
| `gemini_fill_019` | `ac-fill-test-000092` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5**; validator double-counts `OLD_NATIONAL_ID` `071844359` across `partial` (`4359`, `group: a`) and `complete` (`071844359`). |
| `gemini_fill_020` | `ac-fill-test-000126` | `W V23` | `ctx_kw=none but a keyword introduces PHONE` | Benign | Tier A `PHONE` `0988706772` follows `"lien he gap voi mk qua"` (no identifier-type noun like SĐT); `EMAIL` and `IP_ADDRESS` carry `ctx: none`. Flagged for human review. |
| `gemini_fill_024` | `ac-fill-test-000217` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5**; validator double-counts parent's `OLD_NATIONAL_ID` `032435913` across `partial` (`5913`, `group: a`) and `complete` (`032435913`). |
| `gemini_fill_025` | `ac-fill-test-000247` | `W V10` | `density=medium expects 2-5 distinct PII pieces, found 6` | Benign | True distinct count is **5**; validator double-counts `PHONE` `+84969284195` across `complete` (`0969.284.195`) and `partial` (`4195`, `group: b`). |
| `gemini_fill_029` | `ac-fill-test-000358` | `W V23` | `ctx_kw=none but a keyword introduces PHONE` | Benign | All 4 victim identifiers (`DATE_OF_BIRTH`, `HEALTH_INSURANCE`, `PHONE`, `LICENSE_PLATE`) are bare (`ctx: none`); only relative's callback `PHONE` `+84 902 326 108` follows `"xin liên hệ"` (no type-naming noun). Flagged for human review. |

### Quality, Fidelity & Reviewer Notes (Wave N2)

- **Invented persona dates of birth / internal codes (noted for human review):**
  - `ac-fill-test-000036` (`gemini_fill_017`): `DATE_OF_BIRTH` `14/06/1991` (matches `Tống Hải Ngọc Giao`, `birth_year=1991`).
  - `ac-fill-test-000086` (`gemini_fill_019`): `DATE_OF_BIRTH` `14/05/1994` (matches `Trần Kiều Mai`, `birth_year=1994`); `ac-fill-test-000082`: `OTHER_ID` `BN739204` (patient ID).
  - `ac-fill-test-000152` (`gemini_fill_021`): `DATE_OF_BIRTH` `14/05/1979` (matches `Bùi Mạnh Tiến`, `birth_year=1979`).
  - `ac-fill-test-000231` (`gemini_fill_024`): `DATE_OF_BIRTH` `14/09/2005` (matches `Ngô Kim Thư`, `birth_year=2005`; benign shared calendar DOB with `ac-seed-000636` in full-corpus check).
  - `ac-fill-test-000310` (`gemini_fill_027`): `DATE_OF_BIRTH` `14/08/1957` (matches `Đặng Văn Bảo`, `birth_year=1957`).
  - `ac-fill-test-000322` (`gemini_fill_028`): `DATE_OF_BIRTH` `14/04/1985` (matches `Phan Thị Giang`, `birth_year=1985`); `ac-fill-test-000325`: `OTHER_ID` `NV84729`; `ac-fill-test-000341`: `OTHER_ID` `GV72491`.
  - *(Pattern note for reviewers: all 6 invented persona DOBs in Wave N2 fall on day `14` — `14/04`, `14/05`, `14/06`, `14/08`, `14/09` — continuing Neon's day-14 preference noted in Pilot, Wave N1, and Seed B Waves 8–9.)*
- **Non-pack org tax code & `disclosed=false` checks:**
  - `ac-fill-test-000250` (`gemini_fill_025`): `owner=org` `TAX_CODE` `0295499342` taken verbatim from the batch's `Spare values` (`TAX_CODE, company`) per Rule 6. All other `5` `owner=org` spans (`ac-fill-test-000044` ×3, `ac-fill-test-000228` ×2) match pack `ORG` verbatim.
  - `3 / 3` `disclosed_example` cards (`ac-fill-test-000174` ×2, `000341` ×2, `000352` ×1) include `5` `disclosed: false` format-example spans while keeping all real pack values `disclosed: true`.
- **Structural & axis spot-checks:** `10 / 10` `json` and `6 / 6` `table_csv` records parse cleanly; `13 / 13` `density=single` records have exactly `1` disclosed PII span; `24 / 24` `density=zero` records have `0` PII spans; `30 / 30` special `form_targets` (`masked`, `split`, `partial`) satisfied; `10 / 10` address cards (`5` `pre_2025`, `5` `post_2025`) match their packs verbatim; `2 / 2` underage persona cards (`ac-fill-test-000217` age 15 using parent's `OLD_NATIONAL_ID` from `OTHER_PEOPLE`, `ac-fill-test-000293` age 8 school health CSV with only `HEALTH_INSURANCE`) obey age rules; `104 / 104` records fit their length regimes.
- **Wave N2 status:** First `test` fill wave complete (`112` Neon fill `test` cards done with Pilot `002`; `196 / 300` Neon fill cards done overall). Ready for **Wave N3 (`gemini_fill_030` – `gemini_fill_042`, 13 batches / 56 `test` cards)** or Seed B Waves 10–11.

---

## Wave N3 (`gemini_fill_030` – `gemini_fill_042`, Prompt v3)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v3** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 13 isolated Antigravity subagents (`neon-seed-generator`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Split & Length Regime:** `test`; 5 short/medium batches (`030`–`034`, `8` cards/batch; 20 short: `22–57` words, median `48.5`; 20 medium: `114–186` words, median `157.5`; both `2 / 2` brief `10–25` word cards satisfied: `24` and `24` words) and 8 long batches (`035`–`042`, `2` cards/batch; 16 long: `370–534` words, median `495.5`)
- **Batch Range:** `gemini_fill_030` – `gemini_fill_042` (13 batches, 56 cards, 88 weight units; launched before Seed B Waves 10–11)
- **First-Attempt JSON Validity:** `13 / 13` batches (`56 / 56` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `dataset/fill/assignments.json`, batch order, `persona: null`):** `56 / 56` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/fill/packs.json --assignments=dataset/fill/assignments.json --prompt_versions=dataset/seed/prompt_versions.json`):** `56 / 56` converted, `0` rejected (all carry `prompt_version: v3`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261207 30 42 --plan=dataset/fill` + manual V01 `record.schema.json` check):** `56 / 56` first-pass, `0` fatal errors, `0` V01 schema errors, `13` total warnings (`8 × C05`, `1 × PACK`, `1 × V15`, `3 × V20` — all audited benign)
- **Combined Rebuild & Cross-Corpus / Persona-Bank Collision Audit:** Merging `gemini_fill_001` – `gemini_fill_042` (Pilot + N1 + N2 + N3, `252` raw records) and converting once reproduced the `42` per-batch JSONLs byte-for-byte (`662,136` bytes) with `252 / 252` unique record IDs and `252 / 252` passing (`4` `V15` lines within `001`–`042`, all `4` pack-assigned by the frozen fill plan: `ac-fill-test-000259` from N2; `ac-fill-test-000471` and `000118` sharing persona `p-00002`'s pack `PASSPORT` `M83914549` also in `ac-fill-test-000335`'s `OTHER_PEOPLE`; `ac-fill-test-000115` using `001203779137` of `p-01927` from `OTHER_PEOPLE`, who is the persona of `ac-fill-test-000106`). Across all `1,612` records generated to date (`325` batch files: Seed A + Seed B + Seed C + Astra/Fable/Neon fill), `1,612 / 1,612` pass; `8` cross-corpus `V15` lines touch Wave N3 records: `7` are pack-assigned (`in_pack=True`: `000361`/`000006`, `000367`/`000430`, `000471`/`000335`, `000118`/`000335`, `000480`/`ac-seed-000990`, `000115`/`000106`, `000197`/`000178`) and `1` is a benign coincidental invented calendar DOB (`1995-09-14` in `ac-fill-test-000392` vs `ac-seed-000315` `p-01499`). `0` invented unique-ID collisions across the corpus and `0` unrelated non-DOB structured collisions against `28,496` indexed `(label, value)` pairs in `dataset/assets/personas.jsonl`.
- **Planted Name Collisions:** `4 / 4` kept (`Thu / mùa thu` in `ac-fill-test-000477`, `Hải / Hải Phòng` in `ac-fill-test-000483`, `Thành / thành phố` in `ac-fill-test-000489`, `Phú / Phú Quốc` in `ac-fill-test-000168`)
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `312` PII spans (`298` complete, `8` split, `4` partial, `2` masked, `0` obfuscated; `10` `owner=org`, `2` `disclosed=false`, `5` dual-label spans across `5` cards), `292` negative spans (`9` kinds), `17` secret spans (`4` kinds: `otp`, `pin`, `card_expiry`, `cvv` — all 4 requested kinds covered), `15` PII-free (`density=zero`) records, `27` unique PII labels.

### Per-Batch Results (Wave N3)

| Batch | Split / Regime | Cards | Pass / Total | Retries | Spans | Negatives | Secrets | C05 / PACK Warnings | Validate Warnings | Status |
|---|---|---:|---|---:|---:|---:|---:|---|---|---|
| [`gemini_fill_030`](gemini_fill_030.json) · [JSONL](gemini_fill_030.jsonl) | `test` (5 short, 3 med) | 8 | 8 / 8 | 0 | 25 | 27 | 0 | `0` | none | Pass |
| [`gemini_fill_031`](gemini_fill_031.json) · [JSONL](gemini_fill_031.jsonl) | `test` (3 short, 5 med) | 8 | 8 / 8 | 0 | 37 | 22 | 0 | `0` | `W:V20x1` | Pass |
| [`gemini_fill_032`](gemini_fill_032.json) · [JSONL](gemini_fill_032.jsonl) | `test` (4 short, 4 med) | 8 | 8 / 8 | 0 | 24 | 35 | 1 | `3 C05` (extra people) | `W:V20x1` | Pass |
| [`gemini_fill_033`](gemini_fill_033.json) · [JSONL](gemini_fill_033.jsonl) | `test` (5 short, 3 med) | 8 | 8 / 8 | 0 | 34 | 25 | 4 | `0` | none | Pass |
| [`gemini_fill_034`](gemini_fill_034.json) · [JSONL](gemini_fill_034.jsonl) | `test` (3 short, 5 med) | 8 | 8 / 8 | 0 | 30 | 40 | 0 | `0` | none | Pass |
| [`gemini_fill_035`](gemini_fill_035.json) · [JSONL](gemini_fill_035.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 1 | 9 | 2 | `0` | none | Pass |
| [`gemini_fill_036`](gemini_fill_036.json) · [JSONL](gemini_fill_036.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 14 | 28 | 2 | `0` | none | Pass |
| [`gemini_fill_037`](gemini_fill_037.json) · [JSONL](gemini_fill_037.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 51 | 33 | 6 | `1 C05` (extra person) | `W:V15x1, W:V20x1` | Pass |
| [`gemini_fill_038`](gemini_fill_038.json) · [JSONL](gemini_fill_038.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 10 | 8 | 0 | `0` | none | Pass |
| [`gemini_fill_039`](gemini_fill_039.json) · [JSONL](gemini_fill_039.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 9 | 8 | 0 | `0` | none | Pass |
| [`gemini_fill_040`](gemini_fill_040.json) · [JSONL](gemini_fill_040.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 24 | 23 | 0 | `0` | none | Pass |
| [`gemini_fill_041`](gemini_fill_041.json) · [JSONL](gemini_fill_041.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 47 | 13 | 2 | `4 C05` (extra people) | none | Pass |
| [`gemini_fill_042`](gemini_fill_042.json) · [JSONL](gemini_fill_042.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 6 | 21 | 0 | `1 PACK` (persona DOB) | none | Pass |
| **Wave N3 Total** | **`test` (5 s/m, 8 long)** | **56** | **56 / 56** | **0** | **312** | **292** | **17** | **`8 C05, 1 PACK`** | **`W:V15x1, W:V20x3`** | **Pass** |

### Fill Quality Checks (`WAVE_PLAN.md` §10.3)

| Check | Result |
|---|---|
| **Secrets** | `11 / 11` required secret values across `7` cards matched their packs verbatim (`17` total tagged mentions across the 4 requested kinds: `otp` ×6, `pin` ×6, `card_expiry` ×3, `cvv` ×2; `ac-fill-test-000115` repeated and tagged `otp` ×3 and `pin` ×2, `ac-fill-test-000449` tagged `otp` ×2, and `ac-fill-test-000062` tagged `pin` ×2). `0` `C06`, `0` `V22`, `0` secrets tagged as PII or `NEG:`, `0` untagged secret repeats. |
| **Identifier-shaped look-alikes** | `46 / 46` required confusables across `31` cards appeared bare and exact-case verbatim with the exact intended `NEG:` kind and `confusable_with` shape. `C07` occurred on `0 / 31` applicable cards, `0` tagged as PII. |
| **Keyword-free context (`ctx_kw: none`)** | `V23` occurred on `0 / 8` cards requesting `ctx_kw: none`. On those `8` cards, `10 / 15` Tier B spans (**66.7%**, `0 / 15` `strong`; the `5` `weak` spans come from incidental window words like `"hồ sơ"`, `"chữ số"`, or `"Vietcombank"` in `ac-fill-test-000367` and `000168`) and `17 / 22` of all `ctx`-bearing spans carried `ctx: none` (`17` `none`, `5` `weak`, `0` `strong`). Across all Wave N3 records, `15 / 64` Tier B spans (**23.4%**) carried `ctx: none` (`15` `none`, `8` `weak`, `41` `strong`). |
| **Dual roles** | `5 / 5` applicable packs tagged with exact dual labels (`5` spans total): `NATIONAL_ID+TAX_CODE` on `3` cards (`ac-fill-test-000361`, `000401`, `000106`), `NATIONAL_ID+SOCIAL_INSURANCE` on `1` card (`ac-fill-test-000414`), and `BANK_ACCOUNT+PHONE` on `1` card (`ac-fill-test-000168`). |

### Retry Log (Wave N3)

None — all 13 batches (`56 / 56` records) passed on the first generation attempt with zero fatal errors and zero retries.

### Warning Audit (`C05`, `PACK`, `V15`, `V20`)

- **`C03`, `C06`, `C07`, `V04-W`, `V10`, `V11-W`, `V13`, `V16`, `V17-W`, `V22`, `V23`:** `0` occurrences across all 56 Wave N3 records.
- **`C05` warnings (`8` total — all benign extra people):**

| Batch | `axis_card_id` | Label / Value | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_fill_032` | `ac-fill-test-000426` | `EMAIL` `bao.lq@sangiadung.vn` | Benign | Invented CS staff sender `lê quốc bảo` (`tu: bao.lq@sangiadung.vn`); persona `Mai Thị Thắm` keeps all pack values (`EMAIL`, `CARD_NUMBER`, `card_expiry`) verbatim. |
| `gemini_fill_032` | `ac-fill-test-000426` | `EMAIL` `nhung.pt@sangiadung.vn` | Benign | Invented internal recipient colleague `nhung` (`den: nhung.pt@sangiadung.vn`). |
| `gemini_fill_032` | `ac-fill-test-000426` | `PHONE` `+84938614275` | Benign | Invented CS staff sender `lê quốc bảo`'s callback phone (`cứ gọi sđt 0938 614 275 của em ạ`); persona had no `PHONE` in pack and was given none. |
| `gemini_fill_037` | `ac-fill-test-000106` | `PHONE` `+84916482735` | Benign | Invented delivery recipient `LÊ THỊ KIM OANH`'s mobile phone (`Nhân viên hành chính văn phòng`); persona `TRẦN VĂN BÁ VIỆT` keeps all pack and `ORG` values verbatim and receives no unbacked personal phone. |
| `gemini_fill_041` | `ac-fill-test-000299` | `PHONE` `+84908427315` | Benign | Invented phone of persona's mother `đặng ngọc hạnh` (proxy delivery recipient); persona `Tôn Kim Linh` keeps all 4 pack values verbatim. |
| `gemini_fill_041` | `ac-fill-test-000299` | `PHONE` `+84936184275` | Benign | Invented Zalo phone of passport officer `Trần Minh Thảo`. |
| `gemini_fill_041` | `ac-fill-test-000308` | `PHONE` `+84865419283` | Benign | Invented caller phone of scammer `Trần Hoàng Nam`; persona `Nguyễn Tuyết Thúy` keeps all pack values (`CARD_NUMBER`, `PHONE`, `EMAIL`, `cvv`, `card_expiry`) verbatim. |
| `gemini_fill_041` | `ac-fill-test-000308` | `PHONE` `+84984316742` | Benign | Invented backup phone of persona's husband `Lê Văn Hưng`. |

- **`PACK` warnings (`1` total — benign):**

| Batch | `axis_card_id` | Label / Value | Verdict | Audit Notes |
|---|---|---|---|---|
| `gemini_fill_042` | `ac-fill-test-000328` | `DATE_OF_BIRTH` `1964-05-14` | Benign | Persona `Nguyễn Thị Hương` (`birth_year=1964`, the mother) had no `DATE_OF_BIRTH` in pack (only `OTHER_PEOPLE` child `Nguyễn Anh Hoàng` had `2002-12-25`); invented DOB matches `birth_year=1964` per Rule 6. |

- **Validate warnings (`4` total — all benign):**

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_fill_031` | `ac-fill-test-000401` | `W V20` | `no PERSON span is a variant of persona name 'Bùi Văn Quý': ['Bùi Thị Hường']` | Benign | First-person employee (`"mình"`) sending HR his dual-role `NATIONAL_ID+TAX_CODE` (`0140.8105.9853`) and `DATE_OF_BIRTH` alongside dependant child `Bùi Thị Hường` (`OTHER_PEOPLE`); `PERSON` is not in `labels_required`. |
| `gemini_fill_032` | `ac-fill-test-000426` | `W V20` | `no PHONE has a viettel prefix, the persona's carrier (found ['mobifone'])` | Benign | Persona `Mai Thị Thắm` had no `PHONE` in pack (obeyed Rule 6); the only phone in the email is CS staff sender `lê quốc bảo`'s invented phone `0938 614 275` (`mobifone`). |
| `gemini_fill_037` | `ac-fill-test-000106` | `W V20` | `no PHONE has a viettel prefix, the persona's carrier (found ['vinaphone'])` | Benign | Persona `TRẦN VĂN BÁ VIỆT` had no personal `PHONE` in pack; org landline `024 3105 4294` is `owner=org` and the only personal mobile phone belongs to invented recipient `LÊ THỊ KIM OANH` (`0916 482 735`, `vinaphone`). |
| `gemini_fill_037` | `ac-fill-test-000115` | `W V15` | `value 001203779137 also used by p-01927` | Benign | Pack-assigned by the frozen fill plan: `p-01927` (`Trần Văn Bá Việt`) is the persona of `ac-fill-test-000106` and is placed verbatim in `OTHER_PEOPLE` of `ac-fill-test-000115` (`p-00046`, same batch). |

### Quality, Fidelity & Reviewer Notes (Wave N3)

- **Invented persona dates of birth / internal codes (noted for human review):**
  - `ac-fill-test-000392` (`gemini_fill_031`): `DATE_OF_BIRTH` `14/09/1995` (matches `Hoàng Bảo Nguyệt`, `birth_year=1995`; benign shared calendar DOB with `ac-seed-000315` in full-corpus check).
  - `ac-fill-test-000426` (`gemini_fill_032`): birth year `1968` (matches `Mai Thị Thắm`, `birth_year=1968`).
  - `ac-fill-test-000440` (`gemini_fill_032`): `DATE_OF_BIRTH` `14/05/2003` (matches `Ngô Minh Dung`, `birth_year=2003`).
  - `ac-fill-test-000079` (`gemini_fill_036`): `DATE_OF_BIRTH` `18/07/1995` (matches `Vũ Xuyến`, `birth_year=1995`) and `OTHER_ID` `KH749205`.
  - `ac-fill-test-000285` (`gemini_fill_040`): `DATE_OF_BIRTH` `14/05/1991` (matches `Nguyễn Quang Quý`, `birth_year=1991`).
  - `ac-fill-test-000308` (`gemini_fill_041`): birth year `1976` (matches `Nguyễn Tuyết Thúy`, `birth_year=1976`) and `OTHER_ID` `CIF84920317`.
  - `ac-fill-test-000328` (`gemini_fill_042`, also in `PACK` table): `DATE_OF_BIRTH` `14/05/1964` (matches `Nguyễn Thị Hương`, `birth_year=1964`).
  - *(Pattern note for reviewers: 4 of 5 full invented persona DOBs in Wave N3 fall on day `14` — `14/05` ×3, `14/09` ×1 — continuing Neon's day-14 preference noted in Pilot, Waves N1–N2, and Seed B Waves 8–9.)*
- **`owner=org` & `disclosed=false` checks:**
  - `10` `owner=org` spans across `3` cards: `ac-fill-test-000460` (`TAX_CODE` `3104 383 881` verbatim from pack `ORG`, plus employer HR mailbox `hr@cokhiminhlong.vn`), `ac-fill-test-000106` (`TAX_CODE` ×2, `ADDRESS`, `PHONE` ×2 — all pack `ORG` verbatim), and `ac-fill-test-000285` (`TAX_CODE`, `PHONE`, `ADDRESS` — all pack `ORG` verbatim).
  - `1 / 1` `disclosed_example` card (`ac-fill-test-000417`, `gemini_fill_032`) includes `2` `disclosed: false` format-example spans (`NATIONAL_ID` `001095482913`, `PHONE` `0914826359`) with `0` disclosed PII (`has_pii: false`).
- **Structural & axis spot-checks:** `5 / 5` `json` and `4 / 4` `table_csv` records parse cleanly; `8 / 8` `density=single` records have exactly `1` disclosed PII span; `15 / 15` `density=zero` records have `0` disclosed PII spans (`14` with `0` spans + `ac-fill-test-000417` with `2` `disclosed: false` spans); `9 / 9` special `form_targets` (`masked`, `split`, `partial`) satisfied; `9 / 9` address cards (`3` `pre_2025`, `4` `post_2025`, `2` `both`) match their packs verbatim; `56 / 56` records fit their length regimes.
- **Wave N3 status:** Completes all short/medium `test` fill batches and 8 of 11 long `test` fill batches (`168` Neon fill `test` cards with Pilot `002` + N2; `252` across Pilot + N1–N3, and `300 / 300` Neon fill cards complete together with Wave N4 below).


---

## Wave N4 (`gemini_fill_043` – `gemini_fill_053`, Prompt v3)

- **Model / Effort / Prompt:** `gemini-4-neon` (`xhigh`), prompt **v3** (`dataset/prompts/rendered/seed_system_prompt.txt` + File I/O Override), 11 isolated Antigravity subagents (`neon-seed-generator`, `EnableMCPTools: false`, `EnableSubagentTools: false`)
- **Splits & Length Regime:** `test` (`gemini_fill_043`–`045`: 3 long batches, `5` cards; `045` has 1 card) and `test_ood` (`gemini_fill_046`–`053`: 5 short/medium batches, `37` cards — `050` has 5 cards — plus 3 long batches, `6` cards). Length breakdown: `19` short (`24–55` words, median `48`; both `2 / 2` brief `10–25` word cards satisfied: `24` and `24` words), `18` medium (`100–176` words, median `152`), `11` long (`449–526` words, median `495`).
- **Batch Range:** `gemini_fill_043` – `gemini_fill_053` (11 batches, 48 cards, 70 weight units; launched before Seed B Waves 10–11)
- **First-Attempt JSON Validity:** `11 / 11` batches (`48 / 48` records, 100%)
- **Schema & Batch Integrity (`generation_output.schema.json`, `dataset/fill/assignments.json`, batch order, `persona: null`):** `48 / 48` pass
- **Official Conversion (`vipii.py convert --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/fill/packs.json --assignments=dataset/fill/assignments.json --prompt_versions=dataset/seed/prompt_versions.json`):** `48 / 48` converted, `0` rejected (all carry `prompt_version: v3`, `effort: xhigh`, exact `batch_id`, exact `value_pack_id`)
- **Official Validation (`wave_check.py check Gemini20261207 43 53 --plan=dataset/fill` + manual V01 `record.schema.json` check):** `48 / 48` first-pass, `0` fatal errors, `0` V01 schema errors, `3` total warnings (`2 × V16`, `1 × V20` — all audited benign)
- **Combined Rebuild & Cross-Corpus / Persona-Bank Collision Audit:** Merging `gemini_fill_043` – `gemini_fill_053` (`48` raw records) and converting once reproduced the `11` per-batch JSONLs byte-for-byte (`144,658` bytes) with `48 / 48` unique record IDs and `48 / 48` passing (`0` `V15` within Wave N4). Rebuilding all `53` Neon Fill raw files on disk (`gemini_fill_001` – `gemini_fill_053`, `300` records) reproduced all `53` per-batch JSONLs byte-for-byte (`806,794` bytes) with `300 / 300` unique record IDs and `300 / 300` passing (`0` `V15` touching Wave N4). Across all `1,612` records on disk (`325` batch files: Seed A + Seed B + Seed C + Astra/Fable/Neon fill), `1,612 / 1,612` pass; all `5` cross-corpus `V15` lines touching Wave N4 records (`ac-fill-test-000454` ×2 for `OTHER_PEOPLE` `+84393616760`, `ac-fill-testood-000042` for `OTHER_PEOPLE` `+84811707183`, `ac-fill-testood-000065` for pack `BANK_ACCOUNT` `490841970469`, `ac-fill-testood-000075` for pack `TAX_CODE` `038173008108`) are pack-assigned values (`in_pack=True`). `0` invented-value collisions across the corpus and `0` unrelated non-DOB structured collisions against `29,902` indexed `(label, value)` pairs in `dataset/assets/personas.jsonl`.
- **Planted Name Collisions:** `3 / 3` applicable kept (`Bảo / bảo hiểm` in `ac-fill-testood-000095`, `Thành / thành phố` in `ac-fill-testood-000112`, `An / An Giang` in `ac-fill-testood-000115`); `3 / 4` total, with `1` benign `no name` on `density=single` card `ac-fill-testood-000062` (`Nga / nước Nga`, which requires only `PASSPORT` and keeps `"nuoc nga"` in the text).
- **Retries Needed:** `0` rounds (`0` `NEEDS_RERUN`)
- **Corpus Snapshot:** `227` PII spans (`204` complete, `11` obfuscated, `4` masked, `4` partial, `4` split; `5` `owner=org`, `1` `disclosed=false`, `3` dual-label spans across `3` cards), `271` negative spans (`9` kinds), `6` secret spans (`5` kinds — all required kinds in Wave N4 exercised; no card required `api_key`), `12` PII-free records, `26` unique PII labels.

### Per-Batch Results (Wave N4)

| Batch | Split / Regime | Cards | Pass / Total | Retries | Spans | Negatives | Secrets | C05 / PACK Warnings | Validate Warnings | Status |
|---|---|---:|---|---:|---:|---:|---:|---|---|---|
| [`gemini_fill_043`](gemini_fill_043.json) · [JSONL](gemini_fill_043.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 4 | 25 | 0 | `0` | none | Pass |
| [`gemini_fill_044`](gemini_fill_044.json) · [JSONL](gemini_fill_044.jsonl) | `test` (2 long) | 2 | 2 / 2 | 0 | 29 | 14 | 0 | `0` | none | Pass |
| [`gemini_fill_045`](gemini_fill_045.json) · [JSONL](gemini_fill_045.jsonl) | `test` (1 long) | 1 | 1 / 1 | 0 | 5 | 4 | 0 | `0` | none | Pass |
| [`gemini_fill_046`](gemini_fill_046.json) · [JSONL](gemini_fill_046.jsonl) | `test_ood` (5 short, 3 med) | 8 | 8 / 8 | 0 | 31 | 21 | 1 | `0` | `W:V16x1` | Pass |
| [`gemini_fill_047`](gemini_fill_047.json) · [JSONL](gemini_fill_047.jsonl) | `test_ood` (4 short, 4 med) | 8 | 8 / 8 | 0 | 37 | 35 | 2 | `0` | none | Pass |
| [`gemini_fill_048`](gemini_fill_048.json) · [JSONL](gemini_fill_048.jsonl) | `test_ood` (4 short, 4 med) | 8 | 8 / 8 | 0 | 40 | 33 | 1 | `0` | `W:V16x1` | Pass |
| [`gemini_fill_049`](gemini_fill_049.json) · [JSONL](gemini_fill_049.jsonl) | `test_ood` (4 short, 4 med) | 8 | 8 / 8 | 0 | 22 | 40 | 0 | `0` | `W:V20x1` | Pass |
| [`gemini_fill_050`](gemini_fill_050.json) · [JSONL](gemini_fill_050.jsonl) | `test_ood` (2 short, 3 med) | 5 | 5 / 5 | 0 | 34 | 11 | 2 | `0` | none | Pass |
| [`gemini_fill_051`](gemini_fill_051.json) · [JSONL](gemini_fill_051.jsonl) | `test_ood` (2 long) | 2 | 2 / 2 | 0 | 0 | 48 | 0 | `0` | none | Pass |
| [`gemini_fill_052`](gemini_fill_052.json) · [JSONL](gemini_fill_052.jsonl) | `test_ood` (2 long) | 2 | 2 / 2 | 0 | 24 | 17 | 0 | `0` | none | Pass |
| [`gemini_fill_053`](gemini_fill_053.json) · [JSONL](gemini_fill_053.jsonl) | `test_ood` (2 long) | 2 | 2 / 2 | 0 | 1 | 23 | 0 | `0` | none | Pass |
| **Wave N4 Total** | **`test` (3 long) + `test_ood` (5 s/m, 3 long)** | **48** | **48 / 48** | **0** | **227** | **271** | **6** | **`0`** | **`W:V16x2, W:V20x1`** | **Pass** |

### Fill Quality Checks (`WAVE_PLAN.md` §10.3)

| Check | Result |
|---|---|
| **Secrets** | `6 / 6` required secret values across `4` cards (`ac-fill-testood-000058`, `000089`, `000122`, `000162`) matched their packs verbatim (`6` total tagged mentions across all `5` required kinds: `card_expiry` ×2, `cvv` ×1, `otp` ×1, `pin` ×1, `password` ×1; no Wave N4 card required `api_key`). `0` `C06`, `0` `V22`, `0` secrets tagged as PII or `NEG:`, `0` untagged secret repeats. |
| **Identifier-shaped look-alikes** | `35 / 35` required confusables across `23` cards appeared bare and exact-case verbatim with the exact intended `NEG:` kind and `confusable_with` shape (`PHONE`, `NATIONAL_ID`, `OLD_NATIONAL_ID`, `CARD_NUMBER`, `PASSPORT`, `LICENSE_PLATE`, `DATE_OF_BIRTH` shapes). `C07` occurred on `0 / 23` applicable cards, `0` tagged as PII. |
| **Keyword-free context (`ctx_kw: none`)** | `V23` occurred on `0 / 7` cards requesting `ctx_kw: none`. On those 7 cards, `6 / 6` (**100%**) of Tier B spans and `11 / 11` (**100%**) of all `ctx`-bearing spans carried `ctx: none`. Across all Wave N4 records, `10 / 45` Tier B spans (**22.2%**) carried `ctx: none` (`10` `none`, `4` `weak`, `31` `strong`). |
| **Dual roles** | `3 / 3` applicable packs tagged with exact dual labels: `ac-fill-testood-000058` (`NATIONAL_ID+TAX_CODE`: `089071902074`), `ac-fill-testood-000075` (`NATIONAL_ID+TAX_CODE`: `038173008108`), and `ac-fill-testood-000102` (`NATIONAL_ID+SOCIAL_INSURANCE`: `001.198.951.281`, normalized `001198951281`). |

### Retry Log (Wave N4)

None — all 11 batches (`48 / 48` records) passed on the first generation attempt with zero fatal errors and zero retries.

### Warning Audit (`C05`, `PACK`, `V16`, `V20`)

- **`C05` & `PACK` warnings:** `0` occurrences across all 48 Wave N4 records.
- **`C03`, `C06`, `C07`, `V04-W`, `V10`, `V11-W`, `V13`, `V15` (within-batch & within-Neon-Fill), `V17-W`, `V22`, `V23`:** `0` occurrences across all 48 Wave N4 records.
- **Validate warnings (`3` total — all benign):**

| Batch | `axis_card_id` | Code | Warning | Verdict | Audit Notes |
|---|---|---|---|---|---|
| `gemini_fill_046` | `ac-fill-testood-000042` | `W V16` | `code_switch=heavy but very few English carrier words found (en=2, vi=25)` | Benign | Short `55`-word JavaScript snippet (`fmt=code`, `register=formal`, `ctx_kw=formal`); both comment lines alternate Vietnamese and English clauses (`// Xuất hồ sơ thân chủ; please verify before archiving.`, `// Lưu bản sao; strict confidentiality applies.`) alongside `const caseExport`, while formal Vietnamese JSON keys satisfy `ctx_kw=formal` (only 2 English words in `V16`'s stopword list). Noted for human review. |
| `gemini_fill_048` | `ac-fill-testood-000102` | `W V16` | `code_switch=heavy but very few English carrier words found (en=2, vi=10)` | Benign | Brief `24`-word `chat_turn` card (`10–25` word note satisfied); genuinely alternates Vietnamese and English clauses (`send maternity pay to OCB ...`, `payment ref ...` — 6 English words total, 2 in `V16`'s stopword list). |
| `gemini_fill_049` | `ac-fill-testood-000136` | `W V20` | `no PERSON span is a variant of persona name 'Nguyễn Văn Hùng': ['Vũ Thị Hoài']` | Benign | Internal audit JSON log (`PERSON` not required) where customer `Nguyễn Văn Hùng`'s name is redacted as `"<đã ẩn>"` (`NEG:placeholder`) while all three of his pack identifiers (`hungpro508`, `973 462 240`, obfuscated `hungg70 a còng gmail chấm com`) are present, and `OTHER_PEOPLE` staff member `Vũ Thị Hoài` (`hoai6713`) is the employee who accessed the record. |

### Quality, Fidelity & Reviewer Notes (Wave N4)

- **Invented persona dates of birth / internal codes (unflagged by `C05`/`PACK` because pack lacked the field — noted for human review):**
  - `ac-fill-testood-000058` (`gemini_fill_046`): `DATE_OF_BIRTH` `14/03/1971` (matches `Lê Khắc Khánh`, `birth_year=1971`).
  - `ac-fill-testood-000089` (`gemini_fill_047`): `DATE_OF_BIRTH` `18/05/1975` (matches `Hà Thị Phượng`, `birth_year=1975`).
  - `ac-fill-testood-000095` (`gemini_fill_048`): `DATE_OF_BIRTH` `14/08/2000` (matches `Trần Thế Bảo`, `birth_year=2000`).
  - `ac-fill-testood-000162` (`gemini_fill_050`): `DATE_OF_BIRTH` `14/05/2005` (matches `Trần Thanh Thạch`, `birth_year=2005`), `OTHER_ID` `nv26048` (employee ID).
  - *(Pattern note for reviewers: 3 of 4 invented persona DOBs in Wave N4 fall on day `14` — `14/03`, `14/05`, `14/08` — continuing Neon's day-14 preference noted in earlier waves; caused `0` `V15` collisions.)*
- **`owner=org` & `disclosed_example` checks:**
  - All `5` `owner=org` spans (`ac-fill-testood-000038`: `TAX_CODE` `4073815354`; `ac-fill-testood-000099`: `TAX_CODE` `3125293332` ×2, `PHONE` `02831160725` ×2) match pack `ORG` verbatim.
  - `1 / 1` `disclosed_example` card (`ac-fill-testood-000142`, `gemini_fill_049`) includes `1` `disclosed: false` format-example span (`PHONE` `+84 901 234 567`, `normalized: "+84901234567"`) while keeping all real pack values (`Nguyễn Khánh Trúc`, `+84 332 393 702`, address) `disclosed: true`.
- **Structural & axis spot-checks:** `2 / 2` `json` (`000136`, `000145`) and `2 / 2` `table_csv` (`000075` 4×8, `000139` 2×5) records parse cleanly; `5 / 5` `code` records (`000038`, `000042`, `000082`, `000122`, `000142`) are structurally valid; `5 / 5` `density=single` records have exactly `1` disclosed PII span; `12 / 12` `density=zero` records have `0` PII spans; `6 / 6` `density=overlapping` records pass `V10`; `20 / 20` special `form_targets` (`masked`, `split`, `partial`, `obfuscated` — `23` non-complete spans including `11` obfuscated spans) satisfied; `8 / 8` address cards (`4` `pre_2025`, `3` `post_2025`, `1` `both` on `ac-fill-testood-000112`, plus `OTHER_PEOPLE` address in `ac-fill-test-000454`) match their packs verbatim; `48 / 48` records fit their length regimes.
- **Wave N4 status:** Completes Neon Fill `test_ood` (`51 / 51` `test_ood` cards with Pilot `003`) and the final 5 long `test` cards (`043`–`045`). Together with Pilot + Waves N1–N3, all `53 / 53` Neon Fill batches (`300 / 300` cards) are on disk and pass validation (`0` Wave N4 retries).
