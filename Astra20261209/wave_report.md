# Astra fill wave 8

All 21 dev records in batches 037–043 passed automated validation on 2026-12-09. Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh`. Session logs confirmed the assigned batch and rendered v3 prompt in all seven sessions. One birth date was corrected during the cross-batch audit. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_037](astra_fill_037.json) · [JSONL](astra_fill_037.jsonl) · [Notes](astra_fill_037.notes.md) | 3/3 | 89% → 82% | 12:56:57 → 12:56:57 | `01a2584e-fb4d-7751-bcdb-d84260e77059` |
| [astra_fill_038](astra_fill_038.json) · [JSONL](astra_fill_038.jsonl) · [Notes](astra_fill_038.notes.md) | 3/3 | 82% → 74% | 12:56:57 → 12:56:58 | `01a25850-22a7-73c1-a15f-27a0b5505008` |
| [astra_fill_039](astra_fill_039.json) · [JSONL](astra_fill_039.jsonl) · [Notes](astra_fill_039.notes.md) | 3/3 | 74% → 67% | 12:56:58 → 12:56:57 | `01a25850-f0a5-7f80-a114-fd3f4da1e8cf` |
| [astra_fill_040](astra_fill_040.json) · [JSONL](astra_fill_040.jsonl) · [Notes](astra_fill_040.notes.md) | 3/3 | 65% → 58% | 12:56:57 → 12:56:57 | `01a25852-673a-7d50-a14e-075750b188e7` |
| [astra_fill_041](astra_fill_041.json) · [JSONL](astra_fill_041.jsonl) · [Notes](astra_fill_041.notes.md) | 3/3 | 58% → 52% | 12:56:57 → 12:56:57 | `01a25853-4869-7aa3-84eb-beca4d9f0db7` |
| [astra_fill_042](astra_fill_042.json) · [JSONL](astra_fill_042.jsonl) · [Notes](astra_fill_042.notes.md) | 3/3 | 49% → 44% | 12:56:57 → 12:56:57 | `01a25854-9041-7f01-912b-97a5fc3cd5ab` |
| [astra_fill_043](astra_fill_043.json) · [JSONL](astra_fill_043.jsonl) · [Notes](astra_fill_043.notes.md) | 3/3 | 43% → 40% | 12:56:57 → 12:56:57 | `01a25855-5b07-7032-ad33-a9bee5ae31dd` |
| [043 correction](retries/astra_fill_043_r1.json) | 1/1 | 34% → 33% | 12:56:57 → 12:56:57 | Same session as 043 |

The shared balance was 91% at preflight. Each launch cleared the 12-point allowance and 10% reserve. The largest drop within a batch was eight points.

## Warning audit and correction

- **Birth date, batch 039.** The pack check flagged the booking’s birth date for Nguyễn Thị Giang. The generated year matches her persona’s 1985 birth year. The full date cited by the checker belongs to a different person in the pack. [Batch 039 notes](astra_fill_039.notes.md)
- **Recipient name, batch 041.** V20 flagged Giao in the vehicle-sale message. The seller speaks in the first person and addresses Nguyễn Mai Giao, the buyer in the pack. The plate and both IDs match the seller. [Batch 041 notes](astra_fill_041.notes.md)
- **Shared passport, batches 037 and 043.** Combined validation raised V15 because two records with different primary personas contain the same passport. Nguyễn Kim Thắm holds it in both dev records, first as a representative and later as the traveller. Batch 043 supplied 24/09/2007 for her birth date where the frozen batch 037 pack gives 26/09/2007. The original 043 session corrected just the date. The passport warning remains because both records correctly identify the same holder. [Batch 037 notes](astra_fill_037.notes.md) · [Batch 043 correction](retries/astra_fill_043_r1.json)

## Annotation and corpus checks

All four required secrets matched their assigned kind and value. All 17 identifier-shaped look-alikes across 12 cards matched their assigned text, kind and shape. Both 12-digit personal tax codes carried the citizen-ID and tax-code labels. Both planted Hà / Hà Nội pairs survived. The booking JSON parsed, and both rows of the exchange-student CSV had seven fields.

On the four cards requesting keyword-free context, three of five tier B spans had no detected keyword. The two dual-role tax codes had weak context. Across the wave, eight of 29 tier B spans had no detected keyword.

Rebuilding batches 001–043 from raw JSON reproduced all 129 stored Astra fill records in manifest order, with unique IDs. All 129 passed validation. The combined validator reported the passport and recipient-name warnings above and the previously audited Telex warning from wave 7. [Wave 7 report](../Astra20261208/wave_report.md#astra-fill-wave-7)

The coverage projection meets every release floor. Seven split–label combinations fall short of the 15% margin. The sizing tool estimates that five more Fable dev cards and six test cards would close those gaps.

## Astra fill wave 9

All 21 dev records in batches 044–050 passed automated validation on 2026-12-09. Seven fresh sessions ran in batch order. Session logs confirmed that each used `gpt-6.2-astra` at `xhigh` with the rendered v3 prompt and its assigned input. The cross-batch audit led to one birth-date correction. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Generator session |
|---|---:|---|---|
| [astra_fill_044](astra_fill_044.json) · [JSONL](astra_fill_044.jsonl) · [Notes](astra_fill_044.notes.md) | 3/3 | 91% → 81% | `01a25988-ae3a-7662-8168-97230b0aab76` |
| [astra_fill_045](astra_fill_045.json) · [JSONL](astra_fill_045.jsonl) · [Notes](astra_fill_045.notes.md) | 3/3 | 79% → 73% | `01a2598a-11ec-7380-a20c-e77504a7d9aa` |
| [astra_fill_046](astra_fill_046.json) · [JSONL](astra_fill_046.jsonl) · [Notes](astra_fill_046.notes.md) | 3/3 | 72% → 65% | `01a2598b-2a5a-71b2-a0b2-b6e207e91973` |
| [astra_fill_047](astra_fill_047.json) · [JSONL](astra_fill_047.jsonl) · [Notes](astra_fill_047.notes.md) | 3/3 | 65% → 55% | `01a2598c-1b43-74d1-a7d5-b50f048c9334` |
| [astra_fill_048](astra_fill_048.json) · [JSONL](astra_fill_048.jsonl) · [Notes](astra_fill_048.notes.md) | 3/3 | 55% → 45% | `01a2598d-8259-7913-9641-ddc919f730e2` |
| [astra_fill_049](astra_fill_049.json) · [JSONL](astra_fill_049.jsonl) · [Notes](astra_fill_049.notes.md) | 3/3 | 45% → 37% | `01a2598f-2777-7f81-bfff-ca4b19723b1d` |
| [astra_fill_050](astra_fill_050.json) · [JSONL](astra_fill_050.jsonl) · [Notes](astra_fill_050.notes.md) | 3/3 | 37% → 29% | `01a25990-1737-7401-ae67-0179fed63e94` |
| [049 correction](retries/astra_fill_049_r1.json) | 1/1 | 28% → 26% | Same session as 049 |

The shared balance was 92% at preflight. Each batch and the correction cleared the 12-point allowance and 10% reserve. Every before-and-after reading showed the same reset time, 18:39:48 ICT. The largest drop within a batch was ten points.

### Warning audit and birth-date correction

- **Batch 044.** The pack check flagged Nguyễn Thị Hân’s birth date in the clinic dialogue. The generator supplied a day and month consistent with her persona’s 1975 birth year. The full date in the pack belongs to her daughter. [Batch 044 notes](astra_fill_044.notes.md)
- **Batch 049.** The court extract initially gave Tăng Khánh Thơ’s birth date as 19/04/1977. In the frozen pack for `ac-fill-dev-000205`, her name and nine-digit ID match and her birth date is 16/07/1977. The original session corrected the date. A comparison against the first response confirmed that this was the only change. [Batch 049 correction](retries/astra_fill_049_r1.json)
- **Batch 048.** The generator used web search for the dengue-prevention response and included a WHO fact-sheet link. The record contains no PII spans. [Batch 048 notes](astra_fill_048.notes.md)

### Annotation and corpus checks

All 24 assigned identifier-shaped look-alikes across 16 cards matched their text, kind and shape. The wallet ticket’s PIN matched its pack and was tagged as a secret. All eight zero-density records had no disclosed PII. The bank ticket distinguished the customer’s old ID from a format example marked `disclosed: false`. The Hà / Hà Nội name collision survived. Both JSON records parsed, and all three data rows in the CSV had the same ten fields as the header.

Eight of the nine tier B spans on the three cards requesting keyword-free context had no detected keyword. The masked licence number on the remaining span had weak context. Across the wave, eight of 27 tier B spans had no detected keyword. No card required a dual-role tax or insurance number.

Rebuilding batches 001–050 from raw JSON reproduced all 150 stored records in manifest order with unique IDs. All 150 passed. The combined validator repeated three warnings already audited in waves 7 and 8, covering a Telex spelling, a recipient’s name and a shared passport. [Wave 7 report](../Astra20261208/wave_report.md#astra-fill-wave-7) · [Wave 8 report](#astra-fill-wave-8)

The coverage projection meets every release floor. Seven split–label combinations remain below the 15% margin. The sizing tool estimates that six more Fable dev cards and six test cards would close those gaps.

## Astra fill wave 10

All 21 records in batches 051–057 passed automated validation on the first attempt on 2026-12-09. Batches 051–052 completed the Astra dev fill at 150/150. Batches 053–057 added 15 test records. Human review is pending.

| Batch | Split | Passed | Five-hour balance before → after | Generator session |
|---|---|---:|---|---|
| [astra_fill_051](astra_fill_051.json) · [JSONL](astra_fill_051.jsonl) · [Notes](astra_fill_051.notes.md) | dev | 3/3 | 89% → 80% | `01a25b14-4ad3-71f0-a322-7bb91196637b` |
| [astra_fill_052](astra_fill_052.json) · [JSONL](astra_fill_052.jsonl) · [Notes](astra_fill_052.notes.md) | dev | 3/3 | 80% → 74% | `01a25b15-4131-7972-ab35-cdafdc135c10` |
| [astra_fill_053](astra_fill_053.json) · [JSONL](astra_fill_053.jsonl) · [Notes](astra_fill_053.notes.md) | test | 3/3 | 74% → 68% | `01a25b16-32dc-7b11-9ff9-f5b190b272d4` |
| [astra_fill_054](astra_fill_054.json) · [JSONL](astra_fill_054.jsonl) · [Notes](astra_fill_054.notes.md) | test | 3/3 | 68% → 64% | `01a25b17-65d9-7341-8c56-1c4c5ad95465` |
| [astra_fill_055](astra_fill_055.json) · [JSONL](astra_fill_055.jsonl) · [Notes](astra_fill_055.notes.md) | test | 3/3 | 64% → 57% | `01a25b18-39cd-7390-8582-eca4da1ef2f7` |
| [astra_fill_056](astra_fill_056.json) · [JSONL](astra_fill_056.jsonl) · [Notes](astra_fill_056.notes.md) | test | 3/3 | 54% → 46% | `01a25b19-db59-7403-a703-2cb0b0ba0a85` |
| [astra_fill_057](astra_fill_057.json) · [JSONL](astra_fill_057.jsonl) · [Notes](astra_fill_057.notes.md) | test | 3/3 | 44% → 35% | `01a25b1b-821c-7f42-b397-37d3141f90c4` |

Each batch ran in a fresh session with web search disabled. Session logs confirmed the assigned batch, the rendered v3 prompt and `gpt-6.2-astra` at `xhigh` in all seven sessions. The shared five-hour balance was 91% at preflight and 35% after the last validation. Every before-and-after reading gave the same reset, 01:51:41 ICT on 2026-12-10. The largest batch drop was nine points. Every launch cleared the 12-point allowance and 10% reserve.

### Warning audit and cross-split phone reuse

- **Batch 055, tuition payment (V20).** The parent speaks in the first person and gives the child’s name, birth date and passport. All three match the child in the pack. The payment card and its four-digit suffix match the parent’s card. [Batch 055 notes](astra_fill_055.notes.md)
- **Batch 056, fraud report (C05).** The customer gives her own packed phone number, then a second number for the caller who posed as a bank employee. The warning concerns the fictional caller. [Batch 056 notes](astra_fill_056.notes.md)
- **Batch 053, test and test_ood.** A scan of the 2,017 release records on disk found one normalized structured value from this wave under a different primary persona. Phan Thị Hậu gives her phone in the Astra test email. In the earlier Gemini test_ood record, her spouse gives the same phone while asking about her insurance. Both frozen packs assign the number to her. This repeat is recorded for split review. [Batch 053 notes](astra_fill_053.notes.md) · [Gemini insurance record](../Gemini20261207/gemini_fill_003.json)

### Annotation and corpus checks

All 19 required secret values were tagged with their assigned kind. All 20 identifier-shaped look-alikes on 14 cards matched their assigned text, kind and shape. The six zero-density cards had zero disclosed PII spans. Both cards requesting a format example marked the example as `disclosed: false`. The payment JSON parsed, and all nine CSV data rows had the same three fields as the header.

Two of the 11 tier B spans in the wave had no detected keyword. Both were on the keyword-free tuition card. The other keyword-free card contained only negatives and secrets.

Rebuilding batches 001–057 from raw JSON reproduced all 171 stored Astra fill records in manifest order with unique IDs. All 171 passed validation. The combined validator repeated the previously audited Telex, recipient-name and shared-passport warnings, plus the parent/child name warning from batch 055. [Wave 7 report](../Astra20261208/wave_report.md#astra-fill-wave-7) · [Wave 8 report](#astra-fill-wave-8)

The coverage projection meets every release floor for regex labels. Seven split–label combinations remain below the 15% margin. The sizing tool estimates that six more Fable dev cards and six test cards would cover those gaps.
