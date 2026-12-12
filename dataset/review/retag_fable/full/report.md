# Re-tag run `fable/full`: claude-fable-5-2 at high

12 of 12 batches answered; 220 of 220 records (17,218 words) compared with the stored labels.

## Cost

12 batches ran in Claude Code subagents (17,218 words); their usage is Claude usage, which this tool does not meter.
Subagent transcripts: all confirmed.

## Values listed

459 listed, 0 not located (0.0%).

## Agreement with the stored labels

Where a stored label is right, this is Fable's recall on it. Same labels is strict: the whole label set must match, so a two-label value that Fable gives one label misses it. Same primary compares the first label only.

| Stored label | Spans | Found by Fable | Same labels | Same primary | Same owner and disclosed |
|---|---:|---:|---:|---:|---:|
| PHONE | 64 | 100.0% | 100.0% | 100.0% | 96.9% |
| DATE_OF_BIRTH | 50 | 100.0% | 100.0% | 100.0% | 100.0% |
| EMAIL | 36 | 100.0% | 100.0% | 100.0% | 100.0% |
| TAX_CODE | 27 | 100.0% | 100.0% | 100.0% | 100.0% |
| NATIONAL_ID | 27 | 100.0% | 100.0% | 100.0% | 100.0% |
| CARD_NUMBER | 26 | 100.0% | 100.0% | 100.0% | 100.0% |
| HEALTH_INSURANCE | 26 | 96.2% | 96.2% | 96.2% | 96.2% |
| OLD_NATIONAL_ID | 21 | 100.0% | 95.2% | 95.2% | 100.0% |
| DRIVER_LICENSE | 20 | 100.0% | 90.0% | 90.0% | 100.0% |
| LICENSE_PLATE | 19 | 100.0% | 100.0% | 100.0% | 100.0% |
| IP_ADDRESS | 19 | 100.0% | 100.0% | 100.0% | 100.0% |
| PASSPORT | 17 | 100.0% | 100.0% | 100.0% | 100.0% |
| BANK_ACCOUNT | 16 | 100.0% | 93.8% | 93.8% | 100.0% |
| SOCIAL_INSURANCE | 13 | 100.0% | 100.0% | 100.0% | 100.0% |
| NATIONAL_ID+TAX_CODE | 6 | 100.0% | 50.0% | 100.0% | 100.0% |
| NATIONAL_ID+SOCIAL_INSURANCE | 4 | 100.0% | 75.0% | 100.0% | 100.0% |
| BANK_ACCOUNT+PHONE | 2 | 100.0% | 50.0% | 50.0% | 100.0% |
| **All** | 393 | 99.7% | 97.5% | 98.5% | 99.2% |

| Writer | Spans | Found | Same labels | Secrets | Secrets found |
|---|---:|---:|---:|---:|---:|
| gpt-6.2-astra | 209 | 100.0% | 97.6% | 59 | 100.0% |
| gpt-6.3-astra | 184 | 99.5% | 97.3% | 13 | 100.0% |

## Flags

Dismissed and ambiguous flags are closed by rule and go to nobody; the verdict columns count open flags.

| Type | Open | Dismissed by rule | Ambiguous by rule | label_error | fable_error | unclear |
|---|---:|---:|---:|---:|---:|---:|
| tagger_only | 0 | 0 | 0 | 0 | 0 | 0 |
| stored_only | 0 | 1 | 0 | 0 | 0 | 0 |
| label | 3 | 4 | 2 | 0 | 1 | 2 |
| boundary | 0 | 0 | 0 | 0 | 0 | 0 |
| attribute | 2 | 0 | 0 | 0 | 2 | 0 |
| kind | 0 | 0 | 0 | 0 | 0 | 0 |
| **All** | 5 | 5 | 2 | 0 | 3 | 2 |

- 4 dismissed: same first label; the stored second label is the role the card gave the value.
- 2 ambiguous: a partial value with no keyword; the text does not settle its label.
- 1 dismissed: value from the card's value pack.

## Go / no-go

- Values not located: 0.0%; within the 2% limit.
- Records with an open flag: 5 of 220, 2%; within the 20% limit.
- Open flags per record: 0.02.
- Ambiguous labels (a partial value with no keyword): 2; a known limit for the dataset card.
- Verdicts: 5 of 5 open flags judged; 0 label errors (0% of those judged).
- Cost: Claude usage, not metered by this tool.
- Label fixes from this run in dataset/review/label_fixes.jsonl: 0 on 0 records.
