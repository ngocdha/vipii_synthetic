# Astra fill wave 11

All 21 test records in batches 058–064 passed automated validation on the first attempt on 2026-12-10. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_058](astra_fill_058.json) · [JSONL](astra_fill_058.jsonl) · [Notes](astra_fill_058.notes.md) | 3/3 | 89% → 82% | 12:59:20 → 12:59:20 | `01a25d77-509f-7571-8876-712f1c403d44` |
| [astra_fill_059](astra_fill_059.json) · [JSONL](astra_fill_059.jsonl) · [Notes](astra_fill_059.notes.md) | 3/3 | 80% → 74% | 12:59:20 → 12:59:20 | `01a25d78-7901-76c3-9ea6-1b5f75ac7371` |
| [astra_fill_060](astra_fill_060.json) · [JSONL](astra_fill_060.jsonl) · [Notes](astra_fill_060.notes.md) | 3/3 | 74% → 68% | 12:59:20 → 12:59:20 | `01a25d79-7162-7782-a049-2c51d87ea21a` |
| [astra_fill_061](astra_fill_061.json) · [JSONL](astra_fill_061.jsonl) · [Notes](astra_fill_061.notes.md) | 3/3 | 68% → 60% | 12:59:21 → 12:59:21 | `01a25d7a-3b34-70a3-8858-91a1d37fcc64` |
| [astra_fill_062](astra_fill_062.json) · [JSONL](astra_fill_062.jsonl) · [Notes](astra_fill_062.notes.md) | 3/3 | 60% → 52% | 12:59:20 → 12:59:20 | `01a25d7b-386a-7ac2-b4ce-6de2934870ac` |
| [astra_fill_063](astra_fill_063.json) · [JSONL](astra_fill_063.jsonl) · [Notes](astra_fill_063.notes.md) | 3/3 | 52% → 44% | 12:59:20 → 12:59:20 | `01a25d7c-9c3d-7a31-8f86-8767c87aab4f` |
| [astra_fill_064](astra_fill_064.json) · [JSONL](astra_fill_064.jsonl) · [Notes](astra_fill_064.notes.md) | 3/3 | 44% → 37% | 12:59:20 → 12:59:20 | `01a25d7d-7d3f-79b3-9b93-43aec528ac6d` |

Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh` with web search disabled. Session logs confirmed the rendered v3 prompt and the assigned batch in all seven sessions. Preflight showed 91% of the shared balance available. Every launch cleared the 12-point allowance and 10% reserve. The largest drop within a batch was eight points.

## Warning audit

The pack checker flagged the birth date on the HR form in batch 058. Trần Thị Giao’s persona supplies the year 1993, and the generator supplied the day and month in 21/09/1993. The full date that triggered the warning belongs to Lê Văn Thành Hòa, the other worker in the pack. Giao’s passport and social insurance number matched her assigned values. [Batch 058 notes](astra_fill_058.notes.md)

## Annotation and corpus checks

All 11 required secrets matched their assigned values and kinds. All 12 identifier-shaped look-alikes across nine cards matched their assigned text, kind and shape. The three zero-density records contained zero disclosed PII spans. The wallet log tagged the sender’s account as both a bank account and a phone number. The property enquiry kept both the given name Phú and the place name Phú Quốc. Both JSON records parsed. The insurance CSV header and its data row each had eight fields.

On the seven cards requesting keyword-free context, 16 of 17 tier B spans had no detected keyword. The vehicle plate on the driver’s job application had weak context. Across the wave, 19 of 29 tier B spans had no detected keyword.

Rebuilding batches 001–064 from raw JSON reproduced all 192 stored records in manifest order with unique IDs. All 192 passed. The combined validator repeated four warnings from earlier waves concerning a Telex spelling, a shared passport and two names. [Wave 7 report](../Astra20261208/wave_report.md#astra-fill-wave-7) · [Wave 8 report](../Astra20261209/wave_report.md) · [Wave 10 report](../Astra20261209/wave_report.md#astra-fill-wave-10)

A scan of normalized, disclosed structured values in the 2,038 release records on disk found one value from this wave under other primary personas. The patient in batch 062 gives 1997 as her birth year, as do two people in earlier Fable records. [Batch 062 notes](astra_fill_062.notes.md)

The fill now has 792 of 959 records. Astra accounts for 150 dev, 39 test and three test_ood records. The coverage projection meets every regex label floor. Seven split–label combinations remain below the 15% margin, for which the sizing tool estimates six additional Fable dev cards and eight test cards.
