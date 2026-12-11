# Astra fill wave 12

All 21 test records in batches 065–071 passed automated validation on 2026-12-11. Twenty passed on the first attempt. One passed after a retry in its original session. The final wave check found no warnings. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_065](astra_fill_065.json) · [JSONL](astra_fill_065.jsonl) · [Notes](astra_fill_065.notes.md) | 3/3 | 89% → 79% | 12:53:31 → 12:53:31 | `01a26298-a043-74e3-be85-0c9d4ae22247` |
| [astra_fill_066](astra_fill_066.json) · [JSONL](astra_fill_066.jsonl) · [Notes](astra_fill_066.notes.md) | 3/3 | 79% → 73% | 12:53:31 → 12:53:31 | `01a26299-ec7d-7f93-9093-fbbe97d34c86` |
| [astra_fill_067](astra_fill_067.json) · [JSONL](astra_fill_067.jsonl) · [Notes](astra_fill_067.notes.md) | 2/3 initially | 73% → 63% | 12:53:31 → 12:53:31 | `01a2629a-8b03-7cb3-906e-89e78d49667f` |
| [astra_fill_067_r1](retries/astra_fill_067_r1.json) · [Notes](retries/astra_fill_067_r1.notes.md) | 1/1 | 61% → 60% | 12:53:31 → 12:53:31 | `01a2629a-8b03-7cb3-906e-89e78d49667f` |
| [astra_fill_068](astra_fill_068.json) · [JSONL](astra_fill_068.jsonl) · [Notes](astra_fill_068.notes.md) | 3/3 | 59% → 50% | 12:53:31 → 12:53:31 | `01a2629c-c405-72c2-afa9-458b3850de50` |
| [astra_fill_069](astra_fill_069.json) · [JSONL](astra_fill_069.jsonl) · [Notes](astra_fill_069.notes.md) | 3/3 | 50% → 41% | 12:53:31 → 12:53:31 | `01a2629d-88be-74e3-8c3f-86a90af59a68` |
| [astra_fill_070](astra_fill_070.json) · [JSONL](astra_fill_070.jsonl) · [Notes](astra_fill_070.notes.md) | 3/3 | 41% → 34% | 12:53:31 → 12:53:31 | `01a2629e-a6c2-7b40-a5bd-1be7511fc07d` |
| [astra_fill_071](astra_fill_071.json) · [JSONL](astra_fill_071.jsonl) · [Notes](astra_fill_071.notes.md) | 3/3 | 34% → 26% | 12:53:31 → 12:53:31 | `01a2629f-7318-7601-a209-549410db55e9` |

Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh` with web search disabled. Session logs confirmed the rendered v3 prompt and the assigned input for all seven batches. The shared five-hour balance was 96% at preflight and 89% at the first launch. Each launch, including the retry, left room for the 12-point allowance and 10% reserve. The largest drop during a single attempt was ten points.

## Retry and review

- **Batch 067** — V11 rejected `ac-fill-test-000150` because the supplied amount ended in `đ` on an unaccented card. The [retry](retries/astra_fill_067_r1.json) changed only that suffix to `d`. The other two records retained their original bytes. The merged batch passed 3/3.
- **Batch 068** — In `ac-fill-test-000159`, the student describes household health coverage. The assigned insurance code uses the `SV` prefix that the [value generator](../dataset/tools/assets.py) assigns to students. The text preserves the supplied code. A reviewer should check the fit between the scenario and the code. [Batch notes](astra_fill_068.notes.md)

## Annotation checks

All 11 required secrets matched their assigned values and kinds. The two SMS log lines in batch 070 repeated one API key, bringing the total to 12 tagged mentions. All 22 identifier-shaped look-alikes across 15 cards matched their assigned text, kind and shape. The seven zero-density records contained no disclosed PII. The residence ticket in batch 066 marked its example citizen ID as undisclosed.

Three of the four tier B spans on the two cards requesting keyword-free context had no detected keyword. The old identity number in `ac-fill-test-000156` had weak context. Across all 21 records, five of 19 tier B spans had no detected keyword. The payroll JSON parsed, and the CSV header and both data rows each had eight fields. All annotation offsets matched their text.

## Corpus checks

Rebuilding Astra fill batches 001–071 from raw JSON reproduced all 213 stored records in order with unique IDs. All passed validation. The converter repeated one earlier phone warning and the validator repeated four earlier warnings about a Telex spelling, two names and a shared passport. The warnings were unchanged from [wave 11](../Astra20261210/wave_report.md).

Across 2,059 release records on disk, the only normalized structured value shared by this wave and a different primary persona was the birth year 1961. Both `ac-fill-test-000136` and Fable’s `ac-seed-000772` give the year alone. No new V15 collision appeared.

The fill now has 813 of 959 records. Astra accounts for 150 dev, 60 test and three test_ood records. The coverage projection meets every regex label floor. Seven split–label combinations fall short of the 15% margin. The sizing tool estimates six additional Fable dev cards and seven test cards to reach that margin.

## Astra fill wave 13

All 21 test records in batches 072–078 passed automated validation on the first attempt on 2026-12-11. No retries were needed and the final wave check found no warnings. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_072](astra_fill_072.json) · [JSONL](astra_fill_072.jsonl) · [Notes](astra_fill_072.notes.md) | 3/3 | 93% → 88% | 18:40:48 → 18:40:48 | `01a263d5-dd57-72b2-9e67-b818dc8b7f2d` |
| [astra_fill_073](astra_fill_073.json) · [JSONL](astra_fill_073.jsonl) · [Notes](astra_fill_073.notes.md) | 3/3 | 88% → 83% | 18:40:48 → 18:40:48 | `01a263d7-00b8-7813-8b79-49cf46708248` |
| [astra_fill_074](astra_fill_074.json) · [JSONL](astra_fill_074.jsonl) · [Notes](astra_fill_074.notes.md) | 3/3 | 83% → 80% | 18:40:48 → 18:40:48 | `01a263d7-cbcd-7a62-b63f-5b8d0d40a7c1` |
| [astra_fill_075](astra_fill_075.json) · [JSONL](astra_fill_075.jsonl) · [Notes](astra_fill_075.notes.md) | 3/3 | 79% → 75% | 18:40:48 → 18:40:48 | `01a263d8-72a1-7c81-a048-7685eb508761` |
| [astra_fill_076](astra_fill_076.json) · [JSONL](astra_fill_076.jsonl) · [Notes](astra_fill_076.notes.md) | 3/3 | 75% → 71% | 18:40:48 → 18:40:48 | `01a263d9-3b24-7a61-a4d7-d1e10a15fab6` |
| [astra_fill_077](astra_fill_077.json) · [JSONL](astra_fill_077.jsonl) · [Notes](astra_fill_077.notes.md) | 3/3 | 71% → 66% | 18:40:48 → 18:40:48 | `01a263d9-d4cb-7050-bdbc-1f155c551a69` |
| [astra_fill_078](astra_fill_078.json) · [JSONL](astra_fill_078.jsonl) · [Notes](astra_fill_078.notes.md) | 3/3 | 66% → 61% | 18:40:48 → 18:40:48 | `01a263da-b2f0-7c00-93b9-4701ce52bf5a` |

Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh` with web search disabled. The session logs confirmed the rendered v3 prompt, assigned input, model and effort for all seven batches. The five-hour balance was 93% at preflight and first launch, and 61% at close. The largest drop in one batch was five points.

### Retry and review

- In [batch 072](astra_fill_072.notes.md), check the hospital tax code added to `ac-fill-test-000199` and the omission of the headquarters address from the claim. The pack supplies the representative’s tax code only.
- In [batch 072](astra_fill_072.notes.md), `ac-fill-test-000205` adds a day and month to the patient’s supplied birth year. Check the full date.
- In [batch 077](astra_fill_077.notes.md), check the customer ID and username in `ac-fill-test-000255`. Neither appeared in the assigned values.

### Annotation checks

The audit found no problems. All 13 required secrets matched in 13 tagged mentions, and all 20 look-alikes appeared on the 13 assigned cards. The mortgage record tagged one national ID in both its identity and tax roles. Seven records had no disclosed PII and two contained explicitly undisclosed examples.

All 15 tier B spans on the seven keyword-free cards had no detected keyword. Across the wave, 15 tier B spans had no keyword, seven had strong context and two had weak context. All three JSON records parsed. The CSV header and its one data row each had eight fields.

### Corpus checks

Rebuilding Astra fill batches 001–078 from raw JSON reproduced all 234 stored records exactly. All passed. The five conversion and validation warnings were unchanged since batch 071. Across 2,080 release records on disk, the only structured value this wave shared with another persona was the birth year 1991 in `ac-fill-test-000255` and Fable’s `ac-seed-000748`, both in test.

The fill now has 834 of 959 records. Astra accounts for 150 dev, 81 test and three test_ood records. All projected regex label counts meet their floors. Seven fall below the 15% margin, covering IP address and health insurance in dev and test, plus driver’s licence, licence plate and social insurance in test. The estimate to reach the margin is 15 additional Fable cards, six in dev and nine in test.

## Astra fill wave 14

All 21 test records in batches 079–085 passed automated validation on the first attempt on 2026-12-11. No retries were needed. The final wave check found no warnings. Human review is pending.

| Batch | Passed | Five-hour balance before → after | Reset before → after (ICT) | Generator session |
|---|---:|---|---|---|
| [astra_fill_079](astra_fill_079.json) · [JSONL](astra_fill_079.jsonl) · [Notes](astra_fill_079.notes.md) | 3/3 | 50% → 47% | 18:40:48 → 18:40:48 | `01a263ff-441c-75b1-a708-50e3d94ff0e3` |
| [astra_fill_080](astra_fill_080.json) · [JSONL](astra_fill_080.jsonl) · [Notes](astra_fill_080.notes.md) | 3/3 | 47% → 44% | 18:40:48 → 18:40:48 | `01a26400-53c3-7db1-8ac9-e2e9efbc150f` |
| [astra_fill_081](astra_fill_081.json) · [JSONL](astra_fill_081.jsonl) · [Notes](astra_fill_081.notes.md) | 3/3 | 44% → 41% | 18:40:48 → 18:40:48 | `01a26401-1499-7801-a3bc-dd70a2d07ece` |
| [astra_fill_082](astra_fill_082.json) · [JSONL](astra_fill_082.jsonl) · [Notes](astra_fill_082.notes.md) | 3/3 | 41% → 38% | 18:40:48 → 18:40:48 | `01a26402-5522-78b0-aa38-fa5f1ee1ad52` |
| [astra_fill_083](astra_fill_083.json) · [JSONL](astra_fill_083.jsonl) · [Notes](astra_fill_083.notes.md) | 3/3 | 38% → 33% | 18:40:48 → 18:40:48 | `01a26403-17d5-7df1-8d6e-2bf059631bf2` |
| [astra_fill_084](astra_fill_084.json) · [JSONL](astra_fill_084.jsonl) · [Notes](astra_fill_084.notes.md) | 3/3 | 33% → 28% | 18:40:48 → 18:40:48 | `01a26404-2ec8-75d0-8a93-570c282bf38a` |
| [astra_fill_085](astra_fill_085.json) · [JSONL](astra_fill_085.jsonl) · [Notes](astra_fill_085.notes.md) | 3/3 | 28% → 24% | 18:40:48 → 18:40:48 | `01a26404-fadd-7d92-9b3a-92f1ef65aae2` |

Each batch ran in a fresh `gpt-6.2-astra` session at `xhigh` with web search disabled. The session logs confirmed the model, effort, rendered v3 prompt and assigned input for all seven batches. The five-hour balance was 50% at preflight and first launch, and 24% at close. The largest drop in a single batch was five percentage points.

### Retry and review

- [Batch 079](astra_fill_079.notes.md) — Check the father’s bank account in `ac-fill-test-000275`. It matches the assigned pack and also appears in a Gemini test record.
- [Batch 080](astra_fill_080.notes.md) — The scenario for `ac-fill-test-000278` calls for a device ID, but the pack supplies none. Check the added identifier.
- [Batch 080](astra_fill_080.notes.md) — The supplied ID issue date in `ac-fill-test-000284` puts the holder at age 12 or 13. Check the date against the persona’s birth year.
- [Batch 081](astra_fill_081.notes.md) — Check the added bank tax code and the use of the supplied address for the bank in `ac-fill-test-000294`. The pack provides only the representative’s tax code.
- [Batch 083](astra_fill_083.notes.md) — In `ac-fill-test-000314`, check which passport the 2025 issue date describes. The sender mentions a 2016 passport and a lost replacement.

### Annotation checks

The audit found no problems. All five required secrets matched, with six mentions because two floors share a Wi-Fi password. All 21 assigned look-alikes appeared across 15 cards, and all three planted name collisions were preserved. One national ID also served as a tax code. Six records had no disclosed PII. One traffic notice included an undisclosed example licence.

Of 26 tier B spans, ten had no detected keyword, 14 had strong context and two had weak context. On the five cards requesting keyword-free text, seven spans had no detected keyword and two had weak context. Both CSVs had consistent field counts, with one five-field data row in batch 079 and 11 two-field rows in batch 085.

### Corpus checks

Rebuilding Astra fill batches 001–085 from raw JSON reproduced all 255 stored records exactly. All passed. The five conversion and validation warnings were unchanged since batch 078. Across 2,101 release records on disk, the only structured value this wave shared with another persona was the bank account in `ac-fill-test-000275` and `ac-fill-test-000073` (`gemini_fill_018`). Both records are in test.

The fill now has 855 of 959 records. Astra accounts for 150 dev, 102 test and three test_ood records. All projected regex label counts meet their floors. Seven fall short of the 15% margin, covering IP address and health insurance in dev and test, plus driver’s licence, licence plate and social insurance in test. The estimated gap is 15 Fable cards, six in dev and nine in test.
