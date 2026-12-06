# Astra Wave 1 pilot

On 2026-12-05, all eight short or medium exemplar cards in `astra_001` passed conversion and validation on the first attempt. Human review is pending.

| Batch | Model | Effort | Prompt | Converted | Validated | Warnings | Retries |
|---|---|---|---|---:|---:|---:|---:|
| `astra_001` | `gpt-6.2-astra` | `xhigh` | v2 | 8/8 | 8/8 | 0 | 0 |

The Codex CLI reported the model and reasoning effort shown above for session `01a246ea-15af-7342-8493-7f2aa9f140b5`. Each stored record carries that model, effort, prompt version and batch ID. The raw output passed the generation schema. All eight card IDs and persona IDs matched the frozen manifest in order. [Raw output](astra_001.json) · [Validated records](astra_001.jsonl)

The official validator and the pack audit reported zero warnings. The one planted name collision survived in `ac-astra-train-000011`, with the customer name “Mai” tagged separately from “ngày mai”. In `000006`, the partial phone belongs to the schoolchild’s father. In `000010`, the rent payment goes to the landlord’s account. Both values match the additional people in the respective packs. [Generator’s reviewer notes](astra_001.notes.md)

## Inputs at the time of the pilot

The original manifest covered 500 unique card specifications in 147 batches. The scenario and household checks found zero cross-pool overlaps introduced by Astra. The 375 exemplars covered 151 scenarios, the 60 standard test cards covered four, and the 65 OOD test cards covered 21. An independent rebuild reproduced that input directory byte for byte. After the pilot, the pending waves were resized and their cards resampled to allow scenarios used in other seed pools. [Current wave plan](../dataset/seed/WAVE_PLAN.md#9-seed-c--gpt-62-astra-xhigh)
