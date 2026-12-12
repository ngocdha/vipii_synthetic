# Astra fill wave 4

All 18 dev records in batches 011–016 passed on the first attempt on 2026-12-08. Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh`. The session logs confirmed the rendered v3 prompt and assigned batch text in all six sessions. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_011](astra_fill_011.json) · [JSONL](astra_fill_011.jsonl) · [Notes](astra_fill_011.notes.md) | 3/3 | 89% → 80% | 12:54:26 → 12:54:26 | `01a25326-43ca-7b83-94e2-4ae198b236cd` |
| [astra_fill_012](astra_fill_012.json) · [JSONL](astra_fill_012.jsonl) · [Notes](astra_fill_012.notes.md) | 3/3 | 80% → 74% | 12:54:26 → 12:54:26 | `01a25327-660c-7fb2-8f3c-151a50a86ea0` |
| [astra_fill_013](astra_fill_013.json) · [JSONL](astra_fill_013.jsonl) · [Notes](astra_fill_013.notes.md) | 3/3 | 74% → 66% | 12:54:26 → 12:54:26 | `01a25328-1a55-7702-9b0d-a82f123f3ff9` |
| [astra_fill_014](astra_fill_014.json) · [JSONL](astra_fill_014.jsonl) · [Notes](astra_fill_014.notes.md) | 3/3 | 64% → 56% | 12:54:26 → 12:54:26 | `01a25329-b7df-77b0-89ee-5ecb23f93045` |
| [astra_fill_015](astra_fill_015.json) · [JSONL](astra_fill_015.jsonl) · [Notes](astra_fill_015.notes.md) | 3/3 | 56% → 50% | 12:54:26 → 12:54:26 | `01a2532b-0d3d-7500-9961-01d646c4ff2a` |
| [astra_fill_016](astra_fill_016.json) · [JSONL](astra_fill_016.jsonl) · [Notes](astra_fill_016.notes.md) | 3/3 | 50% → 42% | 12:54:26 → 12:54:26 | `01a2532b-ee15-7801-ab17-bec382192d6f` |

The shared balance opened at 89% and closed at 42%, 32 points above the 10% reserve. The largest drop within a batch was 9 points.

## Warning audit

The pack check flagged a date of birth and an IP address on `ac-fill-dev-000062`. Both belong to the second fictional customer in the SQL example. The first row uses the assigned persona’s values. Prompt v3 permits invented details for the additional customer, so the batch passed without a rewrite. The other five batches had zero warnings. [Batch 013 notes](astra_fill_013.notes.md)

## Coverage and corpus checks

| Check | Result |
|---|---|
| Secrets | All 13 required values appeared once each with the assigned secret kind. |
| Identifier-shaped look-alikes | All 10 values across seven cards matched the assigned text, negative kind and identifier shape. |
| Keyword-free context | All 10 tier B spans on the five cards requesting `ctx_kw: none` had no detected keyword. Across the wave, 14 of 24 tier B spans had no detected keyword. |
| Dual roles | Both 12-digit personal tax codes carried the national-ID and tax-code labels. |
| Planted name collisions | All three pairs appeared in context, including Long / Long An, Trang / “trang web” and Quý / “quý IV”. |

Rebuilding batches 001–016 from the raw JSON reproduced all 48 stored Astra fill records in order, with unique IDs. The combined corpus passed validation with zero cross-batch V15 warnings.

## Astra fill wave 5

All 18 dev records in batches 017–022 passed automated validation on 2026-12-08 with zero warnings. Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh`. Session logs confirmed the model, effort, rendered v3 prompt and assigned batch text. One record received a same-session annotation correction after the first pass. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_017](astra_fill_017.json) · [JSONL](astra_fill_017.jsonl) · [Notes](astra_fill_017.notes.md) | 3/3 | 91% → 84% | 18:46:56 → 18:46:56 | `01a25468-c91a-7f71-b742-2891e93a9f91` |
| [astra_fill_018](astra_fill_018.json) · [JSONL](astra_fill_018.jsonl) · [Notes](astra_fill_018.notes.md) | 3/3 | 84% → 78% | 18:46:56 → 18:46:56 | `01a25469-b8b1-7442-9331-45adc6f6fec0` |
| [astra_fill_019](astra_fill_019.json) · [JSONL](astra_fill_019.jsonl) · [Notes](astra_fill_019.notes.md) | 3/3 | 78% → 72% | 18:46:56 → 18:46:56 | `01a2546a-7671-7990-ac2c-ebec7db5ddba` |
| [astra_fill_020](astra_fill_020.json) · [JSONL](astra_fill_020.jsonl) · [Notes](astra_fill_020.notes.md) | 3/3 | 72% → 64% | 18:46:56 → 18:46:56 | `01a2546b-5a2b-7092-8113-4103147694cc` |
| [astra_fill_021](astra_fill_021.json) · [JSONL](astra_fill_021.jsonl) · [Notes](astra_fill_021.notes.md) | 3/3 | 64% → 54% | 18:46:56 → 18:46:56 | `01a2546d-00cb-78a0-a000-e7200b7ef71a` |
| [astra_fill_022](astra_fill_022.json) · [JSONL](astra_fill_022.jsonl) · [Notes](astra_fill_022.notes.md) | 3/3 | 54% → 46% | 18:46:56 → 18:46:56 | `01a2546d-e5d9-7521-92a3-9a76b6b8b3d3` |
| [020 correction](retries/astra_fill_020_r1.json) | 1/1 | 45% → 43% | 18:46:56 → 18:46:56 | `01a2546b-5a2b-7092-8113-4103147694cc` |

The shared balance went from 91% at the start of batch 017 to 43% after the correction. The largest measured drop within a batch was 10 points.

### Annotation and coverage checks

- The original session for batch 020 added the missing `NEG:provider_org` tag on OCB in `ac-fill-dev-000108`. Comparing both versions confirmed that the tag was the only change. [Correction](retries/astra_fill_020_r1.json)
- All 17 required secrets appeared once each with the assigned kind and value. All 14 required identifier-shaped look-alikes across nine cards matched the assigned value, kind and shape.
- On the four cards requesting keyword-free context, four of five tier B spans had no detected keyword. The detector assigned weak context to the plate following “Xe chuyển nhượng” in `ac-fill-dev-000088`. Across the wave, eight of 17 tier B spans had no detected keyword.
- The 12-digit personal tax code in batch 020 carried both national-ID and tax-code labels. Batch 021 kept the planted name collision between the applicant Long and the place Long An.

Rebuilding Astra fill batches 001–022 from their raw JSON reproduced all 66 stored records in manifest order with unique IDs. The combined corpus passed validation with zero issues, including zero cross-batch V15 warnings.

## Astra fill wave 6

All 21 dev records in batches 023–029 passed on the first attempt on 2026-12-08. Session logs confirmed a fresh `gpt-6.2-astra` session at `xhigh` for each batch, with the rendered v3 prompt and the assigned batch text. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT, Dec 9) | Generator session |
|---|---:|---|---|---|
| [astra_fill_023](astra_fill_023.json) · [JSONL](astra_fill_023.jsonl) · [Notes](astra_fill_023.notes.md) | 3/3 | 89% → 81% | 01:27:41 → 01:27:41 | `01a255d7-ba4e-7c60-a929-5e641bbe8cbe` |
| [astra_fill_024](astra_fill_024.json) · [JSONL](astra_fill_024.jsonl) · [Notes](astra_fill_024.notes.md) | 3/3 | 81% → 75% | 01:27:41 → 01:27:41 | `01a255d9-0a15-7551-a8e4-f051bd944568` |
| [astra_fill_025](astra_fill_025.json) · [JSONL](astra_fill_025.jsonl) · [Notes](astra_fill_025.notes.md) | 3/3 | 74% → 68% | 01:27:41 → 01:27:41 | `01a255da-7c24-7792-a67c-e7bf7cde7f03` |
| [astra_fill_026](astra_fill_026.json) · [JSONL](astra_fill_026.jsonl) · [Notes](astra_fill_026.notes.md) | 3/3 | 68% → 63% | 01:27:41 → 01:27:41 | `01a255db-35f7-7a11-9f3d-a6aee8eebffe` |
| [astra_fill_027](astra_fill_027.json) · [JSONL](astra_fill_027.jsonl) · [Notes](astra_fill_027.notes.md) | 3/3 | 62% → 56% | 01:27:41 → 01:27:41 | `01a255dc-7a3f-7120-a999-b431c70d0f4c` |
| [astra_fill_028](astra_fill_028.json) · [JSONL](astra_fill_028.jsonl) · [Notes](astra_fill_028.notes.md) | 3/3 | 56% → 49% | 01:27:41 → 01:27:41 | `01a255dd-9e65-77e2-9ece-652cafd2b066` |
| [astra_fill_029](astra_fill_029.json) · [JSONL](astra_fill_029.jsonl) · [Notes](astra_fill_029.notes.md) | 3/3 | 49% → 42% | 01:27:41 → 01:27:41 | `01a255de-b725-7881-bbef-cf5bdfeaef9a` |

The balance was 91% at preflight and 89% when batch 023 started, below the 94% estimate for a full wave. Generation proceeded in stretches, checking the 12-point allowance and 10% reserve before each batch. The largest measured drop within a batch was 8 points. The balance after batch 029 was 42%.

### Warning audit

Three pack warnings compared a generated date of birth with a date belonging to another person in the same pack. In each case, the generated year matched the assigned persona and the pack supplied no full birth date for that persona. Prompt v3 permits generating this detail. All three records were retained for human review.

| Card | Person in the record | Generated birth date | Owner of the pack date |
|---|---|---|---|
| `ac-fill-dev-000130` | Driver | 19/08/1980 | Another driver, born 14/07/1988 |
| `ac-fill-dev-000142` | Pupil | 09/06/2016 | The pupil's parent, born 17/08/1986 |
| `ac-fill-dev-000160` | Exchange student | 18/09/2007 | Another person in the pack, born 28/09/2006 |

### Annotation and corpus checks

- All 12 required secrets appeared once each with the assigned kind and value. All 15 required identifier-shaped look-alikes across ten cards matched their expected text, negative kind and shape.
- On the six cards requesting keyword-free context, 15 of 16 tier B spans had no detected keyword. The detector assigned weak context to the plate after “Xe ban giao” in `ac-fill-dev-000153`. Across the wave, 20 of 32 tier B spans had no detected keyword.
- The payout account in batch 026 also carries the phone label. The 12-digit social insurance number in batch 028 also carries the national ID label. Batch 025 kept the distinction between the given name Quý and “quý IV”. The sick-leave ticket in batch 023 marks the sample email address as undisclosed.
- Both JSON records parsed, and both CSV records had the same field count in the header and data row.

Rebuilding batches 001–029 in manifest order from their raw JSON reproduced all 87 stored Astra fill records exactly. Their IDs were unique, and the combined validator reported zero issues, including zero cross-batch V15 warnings.

The updated coverage projection places every split and label at or above its release floor. Nine split–label combinations fall below the 15% margin. The sizing tool estimates another 15 Fable cards would cover those gaps.

## Astra fill wave 7

All 21 dev records in batches 030–036 passed on the first attempt on 2026-12-08. The seven generator session logs each confirmed the assigned batch text, rendered v3 prompt, model `gpt-6.2-astra` and effort `xhigh`. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT, Dec 9) | Generator session |
|---|---:|---|---|---|
| [astra_fill_030](astra_fill_030.json) · [JSONL](astra_fill_030.jsonl) · [Notes](astra_fill_030.notes.md) | 3/3 | 90% → 82% | 01:39:34 → 01:39:34 | `01a255e2-94f9-7922-9716-815eb684ed9b` |
| [astra_fill_031](astra_fill_031.json) · [JSONL](astra_fill_031.jsonl) · [Notes](astra_fill_031.notes.md) | 3/3 | 82% → 75% | 01:39:34 → 01:39:34 | `01a255e3-ae34-7f31-94bc-493358bf8d15` |
| [astra_fill_032](astra_fill_032.json) · [JSONL](astra_fill_032.jsonl) · [Notes](astra_fill_032.notes.md) | 3/3 | 75% → 69% | 01:39:34 → 01:39:34 | `01a255e4-8ef4-7540-a909-58ec45c86c1f` |
| [astra_fill_033](astra_fill_033.json) · [JSONL](astra_fill_033.jsonl) · [Notes](astra_fill_033.notes.md) | 3/3 | 69% → 61% | 01:39:34 → 01:39:34 | `01a255e5-8a70-7051-8fa4-7620e317648a` |
| [astra_fill_034](astra_fill_034.json) · [JSONL](astra_fill_034.jsonl) · [Notes](astra_fill_034.notes.md) | 3/3 | 58% → 52% | 01:39:34 → 01:39:33 | `01a255e7-1bea-74d1-b409-b9159b56e022` |
| [astra_fill_035](astra_fill_035.json) · [JSONL](astra_fill_035.jsonl) · [Notes](astra_fill_035.notes.md) | 3/3 | 52% → 44% | 01:39:34 → 01:39:34 | `01a255e7-cac7-7622-ad70-79b035c1fb40` |
| [astra_fill_036](astra_fill_036.json) · [JSONL](astra_fill_036.jsonl) · [Notes](astra_fill_036.notes.md) | 3/3 | 44% → 37% | 01:39:34 → 01:39:34 | `01a255e9-2e07-79b3-a5b0-40a1eeb11599` |

The shared balance was 92% at preflight and 90% when batch 030 started. Each batch met the 12-point allowance and 10% reserve before launch. The largest measured drop within a batch was 8 points. The wave closed at 37%.

### Warning audit

Both warnings concerned the school insurance message in `ac-fill-dev-000184`. The pupil’s generated birth date, 17/09/2016, agrees with the persona’s birth year. The pack date of 05/07/1980 belongs to the parent. The Telex detector missed “rooif”, the unconverted keystrokes for “rồi”. The record was retained as generated. [Batch 033 notes](astra_fill_033.notes.md)

### Annotation and corpus checks

- All six required secrets appeared once with the assigned kind and value. One OTP used the digit grouping permitted by prompt v3. All 19 identifier-shaped look-alikes across 13 cards matched their assigned text, kind and shape.
- On the five cards requesting keyword-free context, 10 of 11 tier B spans had no detected keyword. The detector assigned weak context to the driving licence in the rental JSON. Across the wave, 11 of 29 tier B spans had no detected keyword.
- The 12-digit social insurance number in batch 031 also carried the citizen ID label. Batch 030 preserved the given name Hà alongside the place name Hà Nội. Both JSON-format records parsed.

Rebuilding batches 001–036 from the raw JSON reproduced all 108 stored Astra fill records in manifest order with unique IDs. All 108 passed combined validation. The only combined warning was the Telex warning above. There were zero cross-batch V15 warnings.

The updated coverage projection meets every release floor. Nine split–label combinations fall below the 15% margin. The sizing tool estimates 13 additional Fable cards would cover those gaps.
