# Astra fill pilot

On 2026-12-07, all nine cards passed conversion and validation on the first attempt under prompt v3. Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh`. Human review is pending.

| Batch | Split | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---|---:|---|---|---|
| [astra_fill_001](astra_fill_001.json) · [JSONL](astra_fill_001.jsonl) · [Notes](astra_fill_001.notes.md) | dev | 3/3 | 90% → 77% | 15:27:10 → 15:27:10 | `01a24e8b-aa46-7ad2-99d3-2e90d6ebda80` |
| [astra_fill_002](astra_fill_002.json) · [JSONL](astra_fill_002.jsonl) · [Notes](astra_fill_002.notes.md) | test | 3/3 | 77% → 68% | 15:27:10 → 15:27:11 | `01a24e8c-fa17-79a3-bde5-6129cb540003` |
| [astra_fill_003](astra_fill_003.json) · [JSONL](astra_fill_003.jsonl) · [Notes](astra_fill_003.notes.md) | test_ood | 3/3 | 68% → 57% | 15:27:11 → 15:27:10 | `01a24e8d-ed7e-7a92-aae8-17e862bb037c` |

The session logs confirmed the model, effort, rendered seed prompt and assigned batch text. All raw and converted records passed their schemas. Card order, persona IDs and stored provenance matched the fill plan. Rebuilding the nine records together from raw JSON reproduced the individual batch records, with nine unique IDs and zero converter or validator warnings.

## Pilot checks

| Check | Result |
|---|---|
| Secrets | All four required values matched their packs and appeared once each with the correct secret kind. Dev exercised CVV and card expiry. Test exercised OTP and PIN. C06 and V22 both had zero findings. |
| Identifier-shaped look-alikes | Both requested values appeared verbatim with the intended negative kind and shape. The old ID’s issue date resembled a birth date, and an insurance product code resembled a passport. C07 warnings occurred on 0/2 applicable cards. |
| Keyword-free context | V23 warnings occurred on 0/3 cards requesting `ctx_kw: none`. All six tier B spans on those cards had `ctx: none`. Across the pilot, 6/14 tier B spans (43%) had `ctx: none`, counting both fragments of the split insurance number and including the dual-role span. |
| Dual roles | The one applicable pack used the citizen ID as a social insurance number. Its partial disclosure carried `NATIONAL_ID+SOCIAL_INSURANCE` and normalized to the full pack value. |

## Warning audit and review

The separate pack audit raised two `W PACK` warnings on `ac-fill-testood-000004`. The code sample assigns patient IDs `BN84275316` and `BN59268347` to the second and third patients. Their pack entries omit patient IDs. The first row uses the assigned persona’s supplied ID. Prompt v3 permits the two secondary IDs, so the batch required no retry.

The pilot contained one planted name collision. The single-PII OCR card `ac-fill-testood-000007` retained the place name Thái Bình and used the driver’s licence as its one required personal value. The person’s given name Thái was omitted, giving 0/1 complete name collisions.

The shared five-hour balance fell 33 percentage points and closed 27 points above the 30% reserve. The largest observed drop was 13 points, which became the allowance for the remaining pilot batches. These readings include other account activity.

## Dev batches 004–005

On 2026-12-07, all six dev records passed on the first attempt with zero warnings. Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh` with the rendered v3 prompt and its assigned batch text. The user authorized using the 30% reserve for these two batches.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_004](astra_fill_004.json) · [JSONL](astra_fill_004.jsonl) · [Notes](astra_fill_004.notes.md) | 3/3 | 32% → 21% | 15:27:10 → 15:27:11 | `01a24ec9-aeb9-74d0-a24e-a04f1de1b3d7` |
| [astra_fill_005](astra_fill_005.json) · [JSONL](astra_fill_005.jsonl) · [Notes](astra_fill_005.notes.md) | 3/3 | 19% → 11% | 15:27:10 → 15:27:10 | `01a24ecb-613e-74d3-a512-5ec3c348d855` |

Both secrets (the banking OTP and the login API key) matched their assigned values. The tax receipt's 12-digit transaction reference appeared verbatim with the requested negative tag and national-ID shape. The SQL example's four-digit national-ID suffix normalized to the full number in the same record.

Rebuilding batches 001–005 together from raw JSON reproduced all 15 stored records in order with unique IDs. All 15 passed schema and corpus validation, with zero cross-batch V15 warnings. Human review is pending.

## Astra fill wave 3

On 2026-12-07, all 15 dev records in batches 006–010 passed on the first attempt with zero warnings. Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh`. The session logs confirmed the rendered v3 prompt and assigned batch text for all five runs.

| Batch | Passed | Five-hour balance before → after | Generator session |
|---|---:|---|---|
| [astra_fill_006](astra_fill_006.json) · [JSONL](astra_fill_006.jsonl) · [Notes](astra_fill_006.notes.md) | 3/3 | 89% → 81% | `01a24fb2-f680-7392-94da-2ea7f6125b39` |
| [astra_fill_007](astra_fill_007.json) · [JSONL](astra_fill_007.jsonl) · [Notes](astra_fill_007.notes.md) | 3/3 | 81% → 72% | `01a24fb4-2f65-7af3-bae4-7b961284fbb1` |
| [astra_fill_008](astra_fill_008.json) · [JSONL](astra_fill_008.jsonl) · [Notes](astra_fill_008.notes.md) | 3/3 | 71% → 67% | `01a24fb5-5f0d-77c2-bbfd-396c1db8b072` |
| [astra_fill_009](astra_fill_009.json) · [JSONL](astra_fill_009.jsonl) · [Notes](astra_fill_009.notes.md) | 3/3 | 67% → 61% | `01a24fb6-6a4f-7f91-92ee-de751bb89c0d` |
| [astra_fill_010](astra_fill_010.json) · [JSONL](astra_fill_010.jsonl) · [Notes](astra_fill_010.notes.md) | 3/3 | 61% → 54% | `01a24fb7-2e32-7e72-85b2-1811f89eff36` |

Every opening and closing reading showed the same five-hour reset at 20:49:24 ICT. The shared balance closed 24 percentage points above the 30% reserve.

| Check | Wave 3 result |
|---|---|
| Secrets | All 15 required values appeared verbatim with their assigned secret kind. Each appeared once. |
| Identifier-shaped look-alikes | All 10 values across six cards matched the pack text, negative kind and intended identifier shape. |
| Keyword-free context | The three cards requesting `ctx_kw: none` had no V23 warnings. Of their eight tier B spans, five had no detected keyword and three had weak context. Across the wave, 7 of 17 tier B spans had no detected keyword. |
| Dual roles and name collisions | The masked tax code in batch 007 carried both the national-ID and tax-code labels and normalized to the full pack value. Both planted Trang / “trang web” collisions were retained. |

Rebuilding Astra fill batches 001–010 together from raw JSON reproduced all 30 stored records in order. They had unique IDs and passed corpus validation with zero cross-batch V15 warnings. Human review is pending.
