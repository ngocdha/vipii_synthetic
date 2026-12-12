# Re-tag run `fable/topup2`: claude-fable-5-2 at high

3 of 3 batches answered; 52 of 52 records (4,234 words) compared with the stored labels.

## Cost

3 batches ran in Claude Code subagents (4,234 words); their usage is Claude usage, which this tool does not meter.
Subagent transcripts: all confirmed.

## Values listed

47 listed, 0 not located (0.0%).

## Agreement with the stored labels

Where a stored label is right, this is Fable's recall on it. Same labels is strict: the whole label set must match, so a two-label value that Fable gives one label misses it. Same primary compares the first label only.

| Stored label | Spans | Found by Fable | Same labels | Same primary | Same owner and disclosed |
|---|---:|---:|---:|---:|---:|
| IP_ADDRESS | 10 | 100.0% | 100.0% | 100.0% | 100.0% |
| PHONE | 8 | 100.0% | 100.0% | 100.0% | 87.5% |
| CARD_NUMBER | 8 | 100.0% | 100.0% | 100.0% | 100.0% |
| EMAIL | 5 | 100.0% | 100.0% | 100.0% | 100.0% |
| BANK_ACCOUNT | 4 | 100.0% | 100.0% | 100.0% | 100.0% |
| DATE_OF_BIRTH | 3 | 100.0% | 100.0% | 100.0% | 100.0% |
| NATIONAL_ID | 2 | 100.0% | 100.0% | 100.0% | 100.0% |
| PASSPORT | 1 | 100.0% | 100.0% | 100.0% | 100.0% |
| **All** | 41 | 100.0% | 100.0% | 100.0% | 97.6% |

| Writer | Spans | Found | Same labels | Secrets | Secrets found |
|---|---:|---:|---:|---:|---:|
| gpt-6.2-astra | 0 | n/a | n/a | 0 | n/a |
| gpt-6.3-astra | 41 | 100.0% | 100.0% | 5 | 100.0% |

## Flags

Dismissed and ambiguous flags are closed by rule and go to nobody; the verdict columns count open flags.

| Type | Open | Dismissed by rule | Ambiguous by rule | label_error | fable_error | unclear |
|---|---:|---:|---:|---:|---:|---:|
| tagger_only | 0 | 0 | 0 | 0 | 0 | 0 |
| stored_only | 0 | 0 | 0 | 0 | 0 | 0 |
| label | 1 | 0 | 0 | 0 | 0 | 1 |
| boundary | 0 | 0 | 0 | 0 | 0 | 0 |
| attribute | 1 | 0 | 0 | 0 | 1 | 0 |
| kind | 1 | 0 | 0 | 0 | 0 | 1 |
| **All** | 3 | 0 | 0 | 0 | 1 | 2 |


## Go / no-go

- Values not located: 0.0%; within the 2% limit.
- Records with an open flag: 3 of 52, 6%; within the 20% limit.
- Open flags per record: 0.06.
- Ambiguous labels (a partial value with no keyword): 0; a known limit for the dataset card.
- Verdicts: 3 of 3 open flags judged; 0 label errors (0% of those judged).
- Cost: Claude usage, not metered by this tool.
- Label fixes from this run in dataset/review/label_fixes.jsonl: 0 on 0 records.
