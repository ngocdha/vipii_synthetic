# Re-tag run `astra/pilot`: gpt-6.3-astra at high

6 of 6 batches answered; 50 of 50 records (6,617 words) compared with the stored labels.

## Cost

4 points of the five-hour balance for 6,617 words in 6 batches: 0.60 points per 1,000 words (balance readings are whole points, so a small run is coarse). All 1,029 records (169,984 words) would take about 103 points.
Session logs: all confirmed.

## Values listed

98 listed, 0 not located (0.0%).

## Agreement with the stored labels

Where a stored label is right, this is Astra's recall on it. Same labels is strict: the whole label set must match, so a two-label value that Astra gives one label misses it. Same primary compares the first label only.

| Stored label | Spans | Found by Astra | Same labels | Same primary | Same owner and disclosed |
|---|---:|---:|---:|---:|---:|
| PHONE | 28 | 100.0% | 100.0% | 100.0% | 100.0% |
| DATE_OF_BIRTH | 15 | 100.0% | 100.0% | 100.0% | 100.0% |
| NATIONAL_ID | 12 | 100.0% | 100.0% | 100.0% | 100.0% |
| PASSPORT | 7 | 100.0% | 100.0% | 100.0% | 100.0% |
| BANK_ACCOUNT | 6 | 100.0% | 100.0% | 100.0% | 100.0% |
| EMAIL | 5 | 100.0% | 100.0% | 100.0% | 100.0% |
| LICENSE_PLATE | 4 | 100.0% | 100.0% | 100.0% | 100.0% |
| NATIONAL_ID+TAX_CODE | 4 | 100.0% | 50.0% | 100.0% | 100.0% |
| SOCIAL_INSURANCE | 4 | 100.0% | 100.0% | 100.0% | 100.0% |
| IP_ADDRESS | 3 | 100.0% | 100.0% | 100.0% | 100.0% |
| OLD_NATIONAL_ID | 3 | 100.0% | 100.0% | 100.0% | 100.0% |
| NATIONAL_ID+SOCIAL_INSURANCE | 2 | 100.0% | 0.0% | 100.0% | 100.0% |
| DRIVER_LICENSE | 2 | 100.0% | 50.0% | 50.0% | 100.0% |
| CARD_NUMBER | 2 | 100.0% | 100.0% | 100.0% | 100.0% |
| TAX_CODE | 1 | 100.0% | 100.0% | 100.0% | 100.0% |
| HEALTH_INSURANCE | 1 | 100.0% | 100.0% | 100.0% | 100.0% |
| **All** | 99 | 100.0% | 94.9% | 99.0% | 100.0% |

| Writer | Spans | Found | Same labels | Secrets | Secrets found |
|---|---:|---:|---:|---:|---:|
| claude-fable-5-2 | 56 | 100.0% | 98.2% | 5 | 100.0% |
| gemini-4-neon | 43 | 100.0% | 90.7% | 6 | 100.0% |

## Flags

Dismissed and ambiguous flags are closed by rule and go to nobody; the verdict columns count open flags.

| Type | Open | Dismissed by rule | Ambiguous by rule | label_error | astra_error | unclear |
|---|---:|---:|---:|---:|---:|---:|
| tagger_only | 0 | 0 | 0 | 0 | 0 | 0 |
| stored_only | 0 | 0 | 0 | 0 | 0 | 0 |
| label | 0 | 4 | 1 | 0 | 0 | 0 |
| boundary | 0 | 0 | 0 | 0 | 0 | 0 |
| attribute | 0 | 0 | 0 | 0 | 0 | 0 |
| kind | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | 0 | 4 | 1 | 0 | 0 | 0 |

- 4 dismissed: same first label; the stored second label is the role the card gave the value.
- 1 ambiguous: a partial value with no keyword; the text does not settle its label.

## Go / no-go

- Values not located: 0.0%; within the 2% limit.
- Records with an open flag: 0 of 50, 0%; within the 20% limit.
- Open flags per record: 0.00.
- Ambiguous labels (a partial value with no keyword): 1; a known limit for the dataset card.
- Verdicts: 0 of 0 open flags judged; 0 label errors.
- Cost of all 1,029 records: about 103 points of the five-hour balance.
- Label fixes from this run in dataset/review/label_fixes.jsonl: 0 on 0 records.
