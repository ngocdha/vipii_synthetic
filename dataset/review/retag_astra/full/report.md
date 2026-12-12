# Re-tag run `astra/full`: gpt-6.3-astra at high

131 of 131 batches answered; 1029 of 1029 records (169,984 words) compared with the stored labels.

## Cost

75 points of the five-hour balance for 169,984 words in 131 batches: 0.44 points per 1,000 words (balance readings are whole points, so a small run is coarse). All 1,029 records (169,984 words) would take about 75 points.
Session logs: all confirmed.

## Values listed

2430 listed, 0 not located (0.0%).

## Agreement with the stored labels

Where a stored label is right, this is Astra's recall on it. Same labels is strict: the whole label set must match, so a two-label value that Astra gives one label misses it. Same primary compares the first label only.

| Stored label | Spans | Found by Astra | Same labels | Same primary | Same owner and disclosed |
|---|---:|---:|---:|---:|---:|
| PHONE | 614 | 100.0% | 100.0% | 100.0% | 98.4% |
| EMAIL | 294 | 100.0% | 100.0% | 100.0% | 97.3% |
| NATIONAL_ID | 273 | 100.0% | 99.6% | 100.0% | 99.3% |
| DATE_OF_BIRTH | 242 | 100.0% | 100.0% | 100.0% | 100.0% |
| BANK_ACCOUNT | 150 | 100.0% | 99.3% | 99.3% | 97.3% |
| IP_ADDRESS | 121 | 100.0% | 100.0% | 100.0% | 93.4% |
| CARD_NUMBER | 117 | 100.0% | 100.0% | 100.0% | 100.0% |
| LICENSE_PLATE | 100 | 100.0% | 100.0% | 100.0% | 100.0% |
| PASSPORT | 100 | 100.0% | 100.0% | 100.0% | 100.0% |
| OLD_NATIONAL_ID | 98 | 100.0% | 100.0% | 100.0% | 100.0% |
| DRIVER_LICENSE | 97 | 100.0% | 95.9% | 95.9% | 100.0% |
| HEALTH_INSURANCE | 94 | 100.0% | 100.0% | 100.0% | 100.0% |
| TAX_CODE | 85 | 100.0% | 97.6% | 97.6% | 88.2% |
| SOCIAL_INSURANCE | 75 | 100.0% | 98.7% | 98.7% | 100.0% |
| NATIONAL_ID+TAX_CODE | 29 | 100.0% | 62.1% | 100.0% | 89.7% |
| NATIONAL_ID+SOCIAL_INSURANCE | 20 | 100.0% | 85.0% | 100.0% | 100.0% |
| BANK_ACCOUNT+PHONE | 1 | 100.0% | 100.0% | 100.0% | 100.0% |
| **All** | 2510 | 100.0% | 99.1% | 99.7% | 98.2% |

| Writer | Spans | Found | Same labels | Secrets | Secrets found |
|---|---:|---:|---:|---:|---:|
| claude-fable-5-2 | 1489 | 100.0% | 99.2% | 124 | 100.0% |
| gemini-4-neon | 1021 | 100.0% | 98.9% | 101 | 100.0% |

## Flags

Dismissed and ambiguous flags are closed by rule and go to nobody; the verdict columns count open flags.

| Type | Open | Dismissed by rule | Ambiguous by rule | label_error | astra_error | unclear |
|---|---:|---:|---:|---:|---:|---:|
| tagger_only | 0 | 0 | 0 | 0 | 0 | 0 |
| stored_only | 0 | 0 | 0 | 0 | 0 | 0 |
| label | 10 | 14 | 1 | 1 | 1 | 8 |
| boundary | 0 | 0 | 0 | 0 | 0 | 0 |
| attribute | 3 | 42 | 0 | 1 | 2 | 0 |
| kind | 1 | 0 | 0 | 1 | 0 | 0 |
| **All** | 14 | 56 | 1 | 3 | 3 | 8 |

- 42 dismissed: a value-pack value, which the writers mark disclosed even in a test fixture or seed file (seed prompt, rule 5).
- 14 dismissed: same first label; the stored second label is the role the card gave the value.
- 1 ambiguous: a partial value with no keyword; the text does not settle its label.

## Go / no-go

- Values not located: 0.0%; within the 2% limit.
- Records with an open flag: 13 of 1029, 1%; within the 20% limit.
- Open flags per record: 0.01.
- Ambiguous labels (a partial value with no keyword): 1; a known limit for the dataset card.
- Verdicts: 14 of 14 open flags judged; 3 label errors (21% of those judged).
- Cost of all 1,029 records: about 75 points of the five-hour balance.
- Label fixes from this run in dataset/review/label_fixes.jsonl: 3 on 3 records.
