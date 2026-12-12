# Wave plan: seed, fill and top-up runs (Fable 5.2, Gemini 4 Neon, GPT-6.2 and GPT-6.3 Astra)

How every batch of release v0.1 was generated, with the progress tables. The details of each wave are in its `wave_report.md`; this file keeps one row per wave.

**Status.** Release v0.1 is 2,276 records: dev 975, test 975, test_ood 326; Fable 1,016, Neon 789, Astra 471.

- Seed A (Fable): 500 / 500.
- Seed B (Neon): 500 / 500, of which Wave 11 (11 cards) was written by Fable (§6.6).
- Seed C (Astra): 41 records from `astra_001`–`012`; the rest of its plan is retired (§9).
- Fill (§10): Fable 300 / 300, Neon 300 / 300 and Astra 359 / 359 done (§10.4).
- Top-up (§10.6): 205 / 205.
- Second top-up (§10.6, GPT-6.3 Astra, look-alikes): 71 / 71 in `astra_topup2_001`–`025`, done 2026-12-12 (Waves L1 and L2).
- Blind re-tag (guideline §11): all 1,301 test and test_ood records, each by a family that did not write it; no untagged PII, 3 label fixes in `dataset/review/label_fixes.jsonl`.
- Next: release assembly (§10.7).

---

## 1. Seed B wave schedule (126 batches / 500 cards)

All 126 Seed B batches, `dataset/seed/batches/gemini_001.txt`–`gemini_126.txt`, on Gemini 4 Neon (`gemini-4-neon`, effort `xhigh`), except Wave 11, which Fable wrote (§6.6). Waves were grouped by length regime and capped at 10–13 concurrent subagents (63–104 batch weight units per wave). Wave 1 was the pilot.

| Wave | Batch range | Cards | Regime | Done | Pass / Total | Notes |
|---|---|---:|---|---|---|---|
| **Wave 1** | `gemini_001` – `gemini_010` | 80 | Short / medium, pilot | 2026-12-05 | 80 / 80 | 0 retries; 10 benign C05, 1 benign V20. [Report](../../Gemini20261205/wave_report.md) |
| **Wave 2** | `gemini_011` – `gemini_022` | 96 | Short / medium | 2026-12-05 | 96 / 96 | 0 retries; 7 benign C05, 2 benign V20 |
| **Wave 3** | `gemini_023` – `gemini_034` | 96 | Short / medium | 2026-12-05 | 96 / 96 | 2 retries (`gemini_024` V18 on a split phone, `gemini_028` C05); 10 benign C05 |
| **Wave 4** | `gemini_035` – `gemini_047` | 104 | Short / medium | 2026-12-05 | 104 / 104 | 0 retries. Completes the 47 short/medium batches (376 cards) |
| **Wave 5** | `gemini_048` – `gemini_059` | 24 | Long | 2026-12-05 | 24 / 24 | First long wave; 0 retries; 14 benign C05 |
| **Wave 6** | `gemini_060` – `gemini_071` | 24 | Long | 2026-12-06 | 24 / 24 | 0 retries; 12 benign C05, 2 PACK. [Report](../../Gemini20261206/wave_report.md) |
| **Wave 7** | `gemini_072` – `gemini_082` | 22 | Long | 2026-12-06 | 22 / 22 | 0 retries; 6 benign C05, 1 PACK |
| **Wave 8** | `gemini_083` – `gemini_093` | 21 | Long | 2026-12-06 | 21 / 21 | 1 retry (`gemini_092`, V18 on a partial TAX_CODE). Completes the 46 long batches |
| **Wave 9** | `gemini_094` – `gemini_104` | 11 | XLong | 2026-12-06 | 11 / 11 | First xlong wave; 0 retries; Waves 1–9 combined 478 / 478 |
| **Wave 10** | `gemini_105` – `gemini_115` | 11 | XLong | 2026-12-08 | 11 / 11 | First Seed B wave under prompt v3; 0 retries. [Report](../../Gemini20261208/wave_report.md) |
| **Wave 11** | `gemini_116` – `gemini_126` | 11 | XLong | 2026-12-08, on Fable | 11 / 11 | Written by Fable (§6.6); 0 retries. Completes Seed B. [Report](../../Fable20261208/wave_report.md#seed-b-wave-11-on-fable--gemini_116gemini_126-2026-12-08) |
| **Total** | **`gemini_001` – `gemini_126`** | **500** | | | **500 / 500** | 489 by Neon, 11 by Fable |

## 2. Output folders

One folder per model per calendar day at the repository root: `GeminiYYYYMMDD/`, `FableYYYYMMDD/` and `AstraYYYYMMDD/`. Waves on the same day share the folder. Each holds, per batch:

- `<batch>.json`: the raw model output (`dataset/schema/generation_output.schema.json`);
- `<batch>.jsonl`: the records `vipii.py convert` made from it;
- `<batch>.notes.md`: the generator's own remarks for the reviewer, one line per record or `none`. Fable writes them from `fable_023` on, Astra for every batch, Neon never. They are model output, not part of the dataset;
- `retries/<batch>_r<k>.json`, with `.notes.md` where the generator writes notes: the records rewritten in retry round `k`.

The folder's `wave_report.md` has a section per wave.

## 3. How Neon ran

Each Neon batch ran in a fresh Antigravity subagent of type `neon-seed-generator`: write tools only, no MCP or subagent tools, with the model inherited from a parent session set to Gemini 4 Neon (XHigh). Its system prompt was `dataset/prompts/rendered/seed_system_prompt.txt` plus a File I/O block like §6.3's: read only the batch file, write `{"records": [...]}` to the output file, and rewrite only the failing records on a retry.

## 4. Rules for every wave

These held for every seed, fill and top-up wave on every model. `wave_check.py` (Fable and Neon) and `astra_wave.py` (Astra) run the checks.

1. **Batch integrity.** The output parses as `{"records": [...]}`, with exactly the batch's `axis_card_id`s in the order of the batch file's `### Item` headings and `persona` null in every record.
2. **Convert and validate** with the plan's files (`--packs`, `--assignments`, `--prompt_versions=dataset/seed/prompt_versions.json`). `convert` writes only the records it accepts, so passes count against the batch's card count.
3. **Warning audit.** Each `C05` is classified as guideline §7 step 3 says. An invented value for another person is expected; an extra identifier for the persona is a defect and is sent back. The other warnings go into `wave_report.md`.
4. **Retries.** Generated text is never edited by hand. The validator lines go back to the batch's own session, which rewrites only the failing records into `retries/`. The rewritten records are merged by `axis_card_id`, and the batch is checked again. At most two rounds (§10.5).

## 5. Seed B result

Waves 1–10, rebuilt from the raw JSON in one pass: 489 / 489, no new cross-batch `V15`. Wave 11 on Fable: 11 / 11. The joint check is in §7.

---

## 6. Seed A — Claude Fable 5.2 (High)

All 128 Seed A batches, `fable_001.txt`–`fable_128.txt`, on Claude Fable 5.2 (`claude-fable-5-2`, effort `high`), each in an isolated Claude Code subagent (§6.3). Model and effort are pinned by the agent definition, not inherited, so the parent session may run on any model. Do not pass a per-launch `model`: it overrides the definition.

### 6.1 Wave schedule (128 batches / 500 cards)

Grouped as §1. Seed A has two mixed batches at the short/long boundary (`047`, `048`), so its ranges differ from Seed B's.

| Wave | Batch range | Cards | Regime | Done | Pass / Total | Notes |
|---|---|---:|---|---|---|---|
| **Wave 1** | `fable_001` – `fable_010` | 80 | Short / medium, pilot | 2026-12-05 | 80 / 80 | 1 retry (`fable_004`, V11). MCP server instructions reached the subagents (§11). [Report](../../Fable20261205/wave_report.md) |
| **Wave 2** | `fable_011` – `fable_022` | 96 | Short / medium | 2026-12-05 | 96 / 96 | 2 retries (`fable_011`, `fable_013`: V11 on English-carrier cards) |
| **Wave 3** | `fable_023` – `fable_034` | 96 | Short / medium | 2026-12-05 | 96 / 96 | 2 retries (`fable_027` left an item out; `fable_030` V18, a validator gap). First notes files |
| **Wave 4** | `fable_035` – `fable_047` | 102 | Short / medium (`047` mixed) | 2026-12-05 | 102 / 102 | 0 retries. Completes the short/medium batches |
| **Wave 5** | `fable_048` – `fable_058` | 23 | Long (`048` mixed) | 2026-12-05 | 23 / 23 | First long wave; 1 retry (`fable_052`, V18 on a split phone) |
| **Wave 6** | `fable_059` – `fable_069` | 22 | Long | 2026-12-05 | 22 / 22 | 0 retries |
| **Wave 7** | `fable_070` – `fable_080` | 22 | Long | 2026-12-05 | 22 / 22 | 1 retry (`fable_070`, V18 on an English month name, a validator gap) |
| **Wave 8** | `fable_081` – `fable_091` | 22 | Long | 2026-12-07 | 22 / 22 | First Seed A wave under prompt v3; 0 retries. Completes the long batches. [Report](../../Fable20261207/wave_report.md#seed-a-wave-8--fable_081fable_091-2026-12-07) |
| **Wave 9** | `fable_092` – `fable_104` | 13 | XLong | 2026-12-07 | 13 / 13 | First xlong wave; 0 retries. [Report](../../Fable20261207/wave_report.md#seed-a-wave-9--fable_092fable_104-2026-12-07) |
| **Wave 10** | `fable_105` – `fable_116` | 12 | XLong | 2026-12-07 | 12 / 12 | 0 retries. [Report](../../Fable20261207/wave_report.md#seed-a-wave-10--fable_105fable_116-2026-12-07) |
| **Wave 11** | `fable_117` – `fable_128` | 12 | XLong | 2026-12-07 | 12 / 12 | 0 retries. Completes Seed A. [Report](../../Fable20261207/wave_report.md#seed-a-wave-11--fable_117fable_128-2026-12-07) |
| **Total** | **`fable_001` – `fable_128`** | **500** | | | **500 / 500** | |

### 6.2 Output folders

As §2, in `FableYYYYMMDD/`. `fable_001`–`fable_022` have no notes file.

### 6.3 The Fable subagent

Every Fable batch (Seed A, Seed B Wave 11, fill and top-up) ran in a subagent of type `fable-seed-generator`, defined by `.claude/agents/fable-seed-generator.md`. Its body is the rendered seed prompt plus a File I/O block, so rebuild it from the rendered prompt whenever `vipii.py build-prompts` has run, then open a new session to launch from (a session started before the file changed may not see the new definition):

```bash
mkdir -p .claude/agents && {
cat <<'EOF'
---
name: fable-seed-generator
description: Writes one Fable batch (seed, fill or top-up) of the synthetic Vietnamese PII dataset. Launched only by dataset/seed/WAVE_PLAN.md.
model: claude-fable-5-2
effort: high
tools: Read, Write
omitClaudeMd: true
---

EOF
cat dataset/prompts/rendered/seed_system_prompt.txt
cat <<'EOF'

## File I/O for this run

- The message gives two absolute paths: a batch file and an output file. Read ONLY that batch file with the Read tool. Its contents are the request; the line numbers Read shows are not part of it. Do not read any other file (no other batches, examples, outputs or scripts).
- Write the pure UTF-8 JSON object {"records": [...]} (no markdown fences, no surrounding prose; inner quotes and newlines properly escaped) to the output file with the Write tool.
- Then write a notes file with the Write tool, at the output file's path with .notes.md in place of .json. It holds one line per record a reviewer should look at, as "<axis_card_id>: <what you did and why>": a scenario detail you left out or changed, a person or value you invented, a pack value you restyled, a tagging decision that could have gone the other way, a length within a few words of its limit. Write the single word none when no record needs a line. The notes are for the reviewer and stay out of the JSON.
- Reply with a single confirmation line and nothing else: DONE: <output_path> (<N> records)
- On a later message with validator errors for specific axis_card_ids, rewrite ONLY those records in full and write {"records": [...]} containing just the rewritten records to the retry path given in that message, and their notes to that path with .notes.md in place of .json.
EOF
} > .claude/agents/fable-seed-generator.md
```

`python3 dataset/tools/wave_check.py preflight <first> <last> <folder>` confirms the file carries the current rendered prompt and prints each batch's two-line launch prompt (`Batch file: …` / `Output file: …`). All batches of a wave launch in one message; retries go to the same subagent with `SendMessage`, naming the retry path.

### 6.4 Seed A specifics

§4 applies, with two details:

- `fable_047` and `fable_048` list their items in a different order from `assignments.json`; the batch file is the authority.
- `wave_check.py check <folder> <first> <last>` runs §4 steps 1–3 for a range, lists planted name collisions that did not reach the text, and prints the notes files. `wave_check.py merge <folder> <batch> <round>` merges a retry.

### 6.5 Seed A result

`fable_001`–`fable_128` combined: 500 / 500, no new cross-batch `V15`.

### 6.6 Seed B Wave 11 on Fable

Seed B Wave 11 (`gemini_116`–`gemini_126`, 11 xlong cards: dev 5, test 4, test_ood 2) was written by Fable instead of Neon, because Neon's quota ran out (decided 2026-12-08). The batch files were unchanged; Fable ran them with the §6.3 agent under prompt v3.

- Outputs are `Fable20261208/gemini_NNN.json`, `.jsonl` and `.notes.md`. `wave_check.py` takes `--batches=gemini` for them: the folder picks the model, the flag picks the batch files and the plan (`dataset/seed`).
- `convert` derives each id from the model and the card, so these records are `vipii-seed-claude-fable-5-2-seed-<card number>`; `provenance.batch_id` stays `gemini_NNN`. No Seed A card has these numbers.
- `fill_plan.py` lists the batches in `MOVED`; `release_units`, and so `topup`, counts them as Fable records. The fill plan, `partition.json` included, still lists them as Neon kept cards and is not rewritten. Release v0.1 has Fable 1,016, Neon 789 and Astra 400; the splits did not change.

---

## 7. Joint Seed A + B check

`validate` looks for a structured value shared by two personas (`V15`) only inside the file it is given, so the two halves were validated together: 1,000 / 1,000, with one new `V15`, the invented date of birth 14/9/1995 of `ac-seed-000725`, which Neon also invented for two other personas. 17 personas appear in cards of both halves by design; a persona repeating its own values does not raise `V15`.

## 8. Prompt versions

`dataset/seed/prompt_versions.json` gives each batch its prompt version, and `convert` writes it into `provenance.prompt_version`:

- v1: `fable_001`–`022` and `gemini_001`–`022` (352 records).
- v2: `fable_023`–`080`, `gemini_023`–`104` and `astra_001`–`012`.
- v3 (2026-12-06), every later batch: the rest of Seed A and B, the fill and the top-up. It adds the `SECRET` tag, the secrets and confusables pack blocks and the `NATIONAL_ID+SOCIAL_INSURANCE` dual role. Cards planned before v3 that list `otp` among their negatives write it as `⟦SECRET:otp|…⟧`.

Points to check in the v1 records, if they are ever reviewed (guideline §11 does not review them up front):

- The persona has no identifier its pack lacks; the C05 audits in the wave reports list the candidates.
- A planted name collision keeps its ordinary word whenever the name is in the text.
- `ac-seed-000290` tags the clean-record phrase "khong co an tich", which is not PII (§10.7 open items).
- `ac-seed-000068`, `ac-seed-000244` and `ac-seed-000266` gained Vietnamese words in a retry; check that they still fit their `code_switch` value.

---

## 9. Seed C — GPT-6.2 Astra (xHigh)

Seed C planned 500 Astra cards in 248 batches (pools: 375 exemplar, 60 seed-test, 65 OOD seed-test). It was retired on 2026-12-06 after `astra_012`: release v0.1 keeps those 41 records and takes the rest of Astra's 400 from the fill (§10). `astra_013`–`astra_248` were never sent. The plan stays in `astra/`, because its cards, packs and assignments are what the 41 records convert with.

| Waves | Batches | Cards | Done | Pass / Total | Notes |
|---|---|---:|---|---|---|
| 1 (pilot) | `astra_001` | 8 | 2026-12-05 | 8 / 8 | 0 warnings, 0 retries. [Report](../../Astra20261205/wave_report.md) |
| 2–7 | `astra_002` – `astra_012` | 33 | 2026-12-06 | 33 / 33 | 0 warnings, 0 retries. [Report](../../Astra20261206/wave_report.md) |

A Seed C batch of three cards used 6–12 points of the shared five-hour Codex balance (`Astra20261206/wave_report.md` has the readings).

### 9.1 The Astra inputs

`astra/assignments.json` lists each card in batch and item order; each batch holds one pool and one length regime. `python3 dataset/tools/astra_plan.py <new directory>` rebuilds the plan: it restores the eight pilot inputs from `astra_pilot.json` and samples the remaining 492 cards with seed 62.

### 9.2 How Astra batches run

One fresh Codex session per batch, `gpt-6.2-astra` at effort `xhigh`, with the rendered seed prompt and the batch file, in batch order; outputs and notes go to `AstraYYYYMMDD/`. Retries resume the batch's own session (§4). From fill Wave 13, `astra_wave.py` runs all of this (§10.4). From `astra_fill_086` (fill Wave 15) the sessions run `gpt-6.3-astra` at effort `high` instead (switched 2026-12-12); `dataset/fill/assignments.json` names each card's model.

---

## 10. Fill and top-up (prompt v3)

The fill plan (959 cards) takes the 1,041 seed records to 2,000; the Fable top-up (§10.6) adds 205, for 2,205, and the Astra second top-up 71, for 2,276: dev 975, test 975, test_ood 326, split by scenario (guideline §2 and §9).

| Step | Scope | Status |
|---|---|---|
| Kept Seed A and B cards | `fable_081`–`fable_128` (59 cards) and `gemini_105`–`gemini_126` (22 cards) under prompt v3 | Done 2026-12-08: Seed A and Seed B complete |
| Fill plan | `python3 dataset/tools/fill_plan.py plan dataset/fill`: 300 Fable, 300 Neon and 359 Astra cards in 228 batches (`fable_fill_001`–`055`, `gemini_fill_001`–`053`, `astra_fill_001`–`120`); every floor met in `dataset/fill/coverage_report.md` | Done 2026-12-06 |
| Pilots | One fill batch per model per split (§10.3) | Done 2026-12-07: Astra 9 / 9, Fable 24 / 24, Neon 24 / 24 |
| Fill waves | Fable and Neon in four waves each, Astra one batch at a time (§10.4) | Fable 300 / 300 and Neon 300 / 300 done 2026-12-07. Astra 359 / 359 done through `astra_fill_120` (2026-12-12). |
| Top-up | 205 Fable cards (§10.6) | Done 2026-12-08: 205 / 205. No card has needed a replacement (§10.5) |
| Second top-up | 71 GPT-6.3 Astra cards: look-alikes, and keyword-free card numbers and IP addresses (§10.6) | Done 2026-12-12: 71 / 71 (Waves L1 and L2) |
| Release | Assembly and audits (§10.7), then review (guideline §11) and a rebuild with its label fixes | Pending |

### 10.1 Prompt v3

Every batch not listed in `prompt_versions.json` converts as v3 (§8). The generators' copies were rebuilt for v3: the Fable agent file (§6.3), the Neon subagent prompt (§3), and each Astra session's prompt.

### 10.2 Fill batches

`dataset/fill/batches/` holds `fable_fill_NNN.txt` (55), `gemini_fill_NNN.txt` (53) and `astra_fill_NNN.txt` (120). Fable and Neon batches are packed to a weight of 8 (eight short or medium cards, or two long ones); an Astra batch holds 3 short or medium cards. Each batch holds one split and one length regime, and `_fill_001`–`003` of each model are its dev, test and test_ood pilots. Batches are numbered pilots first, then dev, test and test_ood, so the waves finish dev first and test_ood last. `wave_check.py` takes `--plan=dataset/fill`, with which batch number 7 means `<model>_fill_007`.

### 10.3 Pilots

Beyond §4, the pilots checked the v3 features: every required secret present with the pack's value (`C06`) and valid (`V22`); the look-alikes a card asks for present (`C07`, sent back like a fatal line); the `V23` rate on `ctx_kw: none` cards; and dual roles tagged where a pack value plays both. `astra_wave.py` runs these checks on every Astra batch.

### 10.4 Order and pace

Astra is done. Wave 16 completed `test_ood` through `astra_fill_120` on 2026-12-12.

Fable and Neon ran their kept seed waves, a pilot wave, and four fill waves each, all on 2026-12-07. A fill wave is a contiguous range of batches, at 11–13 concurrent subagents and 70–104 weight units.

#### Fable fill waves (55 batches / 300 cards)

| Wave | Batch range | Cards | Units | Splits | Done | Pass / Total | Notes |
|---|---|---:|---:|---|---|---|---|
| **Pilot** | `fable_fill_001` – `003` | 24 | 24 | dev, test, test_ood | 2026-12-07 | 24 / 24 | 0 retries; §10.3 checks passed. [Report](../../Fable20261207/wave_report.md) |
| **Wave F1** | `fable_fill_004` – `016` | 66 | 84 | dev | 2026-12-07 | 66 / 66 | 0 retries. Completes dev. [Report](../../Fable20261207/wave_report.md#wave-f1--fable_fill_004fable_fill_016-2026-12-07) |
| **Wave F2** | `fable_fill_017` – `029` | 104 | 104 | test | 2026-12-07 | 104 / 104 | 0 retries; 2 V23 for the reviewer. [Report](../../Fable20261207/wave_report.md#wave-f2--fable_fill_017fable_fill_029-2026-12-07) |
| **Wave F3** | `fable_fill_030` – `042` | 50 | 82 | test | 2026-12-07 | 50 / 50 | 0 retries; `ac-fill-test-000037` has 637 words against a limit of 600. [Report](../../Fable20261207/wave_report.md#wave-f3--fable_fill_030fable_fill_042-2026-12-07) |
| **Wave F4** | `fable_fill_043` – `055` | 56 | 80 | test, test_ood | 2026-12-07 | 56 / 56 | 0 retries. Completes the Fable fill. [Report](../../Fable20261207/wave_report.md#wave-f4--fable_fill_043fable_fill_055-2026-12-07) |
| **Total** | **`fable_fill_001` – `055`** | **300** | | | | **300 / 300** | |

#### Neon fill waves (53 batches / 300 cards)

| Wave | Batch range | Cards | Units | Splits | Done | Pass / Total | Notes |
|---|---|---:|---:|---|---|---|---|
| **Pilot** | `gemini_fill_001` – `003` | 24 | 24 | dev, test, test_ood | 2026-12-07 | 24 / 24 | 0 retries; §10.3 checks passed. [Report](../../Gemini20261207/wave_report.md) |
| **Wave N1** | `gemini_fill_004` – `016` | 68 | 86 | dev | 2026-12-07 | 68 / 68 | 0 retries. Completes dev. [Report](../../Gemini20261207/wave_report.md#wave-n1-gemini_fill_004--gemini_fill_016-prompt-v3) |
| **Wave N2** | `gemini_fill_017` – `029` | 104 | 104 | test | 2026-12-07 | 104 / 104 | 0 retries; 2 V23 for the reviewer. [Report](../../Gemini20261207/wave_report.md#wave-n2-gemini_fill_017--gemini_fill_029-prompt-v3) |
| **Wave N3** | `gemini_fill_030` – `042` | 56 | 88 | test | 2026-12-07 | 56 / 56 | 0 retries. [Report](../../Gemini20261207/wave_report.md#wave-n3-gemini_fill_030--gemini_fill_042-prompt-v3) |
| **Wave N4** | `gemini_fill_043` – `053` | 48 | 70 | test, test_ood | 2026-12-07 | 48 / 48 | 0 retries. Completes the Neon fill. [Report](../../Gemini20261207/wave_report.md#wave-n4-gemini_fill_043--gemini_fill_053-prompt-v3) |
| **Total** | **`gemini_fill_001` – `053`** | **300** | | | | **300 / 300** | |

#### Astra fill batches (120 batches / 359 cards)

From Wave 13, each Astra wave runs with `dataset/tools/astra_wave.py` as [ASTRA_RUNBOOK.md](ASTRA_RUNBOOK.md) describes, from the launch prompt `Launch Astra fill wave <N>. Follow dataset/seed/ASTRA_RUNBOOK.md.` Waves 4 and 5 ran six batches, Waves 6–14 seven, and Waves 15 and 16 run one split each, 16 and 19 batches (resized 2026-12-12). From Wave 15 the batches run on GPT-6.3 Astra (`gpt-6.3-astra`) at effort `high` instead of GPT-6.2 Astra at `xhigh` (switched 2026-12-12). `dataset/fill/assignments.json` names each card's model, and `astra_wave.py`, `wave_check.py` and the rebuild in `close` stamp, check and reconvert each batch with its own model and effort.

Pacing: a batch or retry starts only if the balance minus its allowance stays at or above a 10% reserve. The allowance is 8 points (12 through Wave 14), raised to the largest drop among the seven batches before. Fill Waves 1–12 used 4–13 points per batch; with `astra_wave.py` (Waves 13–14) a batch uses 3–5, because the orchestrating session is much smaller. `preflight` estimates a batch at the mean drop of the 14 batches before it, rounded up (5 points after Wave 14, all at `xhigh`; `high`'s own drops replace them as they come in). From Wave 15 a wave starts when at least one batch fits. A wave larger than the balance stops at a quota hold and is relaunched after the reset, and `run` skips the batches already closed.

| Wave | Batch Range | Batches | Cards | Split | Status | Pass / Total | Notes |
|---|---|---:|---:|---|---|---|---|
| **Wave 1 (pilot)** | `astra_fill_001` – `astra_fill_003` | 3 | 9 | pilots: dev, test, test_ood | Done 2026-12-07. [Wave report](../../Astra20261207/wave_report.md) | 9 / 9 | |
| **Wave 2** | `astra_fill_004` – `astra_fill_005` | 2 | 6 | dev | Done 2026-12-07. [Wave report](../../Astra20261207/wave_report.md#dev-batches-004005) | 6 / 6 | |
| **Wave 3** | `astra_fill_006` – `astra_fill_010` | 5 | 15 | dev | Done 2026-12-07. [Wave 3 report](../../Astra20261207/wave_report.md#astra-fill-wave-3) | 15 / 15 | |
| **Wave 4** | `astra_fill_011` – `astra_fill_016` | 6 | 18 | dev | Done 2026-12-08. [Wave 4 report](../../Astra20261208/wave_report.md) | 18 / 18 | First pass. Two pack warnings for a second fictional customer. |
| **Wave 5** | `astra_fill_017` – `astra_fill_022` | 6 | 18 | dev | Done 2026-12-08. [Wave 5 report](../../Astra20261208/wave_report.md#astra-fill-wave-5) | 18 / 18 | Zero validator warnings. One same-session correction added a missing provider tag. |
| **Wave 6** | `astra_fill_023` – `astra_fill_029` | 7 | 21 | dev | Done 2026-12-08. [Wave 6 report](../../Astra20261208/wave_report.md#astra-fill-wave-6) | 21 / 21 | First pass. Three birth-date pack warnings audited. |
| **Wave 7** | `astra_fill_030` – `astra_fill_036` | 7 | 21 | dev | Done 2026-12-08. [Wave 7 report](../../Astra20261208/wave_report.md#astra-fill-wave-7) | 21 / 21 | First pass. Two warnings on one card audited. |
| **Wave 8** | `astra_fill_037` – `astra_fill_043` | 7 | 21 | dev | Done 2026-12-09. [Wave 8 report](../../Astra20261209/wave_report.md) | 21 / 21 | Two batch warnings audited. A shared passport identified the same person across batches. One birth date corrected in the original session. |
| **Wave 9** | `astra_fill_044` – `astra_fill_050` | 7 | 21 | dev | Done 2026-12-09. [Wave 9 report](../../Astra20261209/wave_report.md#astra-fill-wave-9) | 21 / 21 | One birth-date pack warning audited. One birth date corrected in the original session after a cross-batch check. |
| **Wave 10** | `astra_fill_051` – `astra_fill_057` | 7 | 21 | dev (`051`–`052`), test (`053`–`057`) | Done 2026-12-09. [Wave 10 report](../../Astra20261209/wave_report.md#astra-fill-wave-10) | 21 / 21 | Completes dev (150 / 150). All first-pass. Two warnings audited and one pack-assigned phone shared across test and test_ood. |
| **Wave 11** | `astra_fill_058` – `astra_fill_064` | 7 | 21 | test | Done 2026-12-10. [Wave 11 report](../../Astra20261210/wave_report.md) | 21 / 21 | All first-pass. One birth-date pack warning audited. |
| **Wave 12** | `astra_fill_065` – `astra_fill_071` | 7 | 21 | test | Done 2026-12-11. [Wave 12 report](../../Astra20261211/wave_report.md) | 21 / 21 | One V11 retry in batch 067 corrected a currency suffix. No final warnings. Review the insurance prefix in batch 068. |
| **Wave 13** | `astra_fill_072` – `astra_fill_078` | 7 | 21 | test | Done 2026-12-11. [Wave 13 report](../../Astra20261211/wave_report.md#astra-fill-wave-13) | 21 / 21 | All records passed on the first attempt without warnings; added values in batches 072 and 077 are noted in the batch notes. |
| **Wave 14** | `astra_fill_079` – `astra_fill_085` | 7 | 21 | test | Done 2026-12-11. [Wave 14 report](../../Astra20261211/wave_report.md#astra-fill-wave-14) | 21 / 21 | All records passed on the first attempt without warnings, and one bank account also appeared in a Gemini test record. |
| **Wave 15** | `astra_fill_086` – `astra_fill_101` | 16 | 47 | test | Done 2026-12-12. [Wave 15 report](../../Astra20261212/wave_report.md) | 47 / 47 | Completed test with three retries and three reviewed warnings, two for birth dates and one for a child’s name. |
| **Wave 16** | `astra_fill_102` – `astra_fill_120` | 19 | 57 | test_ood | Done 2026-12-12. [Wave 16 report](../../Astra20261212/wave_report.md#astra-fill-wave-16) | 57 / 57 | Completed test_ood with four retries and five reviewed warnings covering two birth dates, two patient IDs and a receiving account. |
| **Total** | **`astra_fill_001` – `astra_fill_120`** | **120** | **359** | | **16 / 16** | **359 / 359** | |

### 10.5 Retries

Two retry rounds in the batch's own session (§4; `astra_wave.py retry` for Astra). A card that still fails is reported in `wave_report.md`, and a rerun or a replacement card is then planned by hand. None has been needed so far.

### 10.6 Top-ups (Fable, then Astra)

A Fable top-up of 205 cards takes release v0.1 to 2,205 records (decided 2026-12-08). It adds records rather than replacing any:

- **145 rare-label cards.** The fill plan turned span needs into cards at the seed records' yields, 1.4–2.2 spans per required label, but the fill records yield less (Fable 1.12–1.52, Neon 1.04–1.59, Astra about 1.14). At 2,000 records twelve split–label cells would have stayed under their guideline §12 floors: dev IP_ADDRESS, LICENSE_PLATE and SOCIAL_INSURANCE; test CARD_NUMBER, IP_ADDRESS, DRIVER_LICENSE, LICENSE_PLATE, TAX_CODE and SOCIAL_INSURANCE; test_ood IP_ADDRESS, TAX_CODE and SOCIAL_INSURANCE.
- **60 technical PII-free cards.** None of the 352 log, JSON, code and table records then generated held a UUID, a hash or a Unix timestamp, so the set could not show a regex misfiring on machine-written text. Each card is a log, JSON or table (code on test_ood) with machine-made look-alikes of a regex label's shape: a Unix time in seconds (like SOCIAL_INSURANCE) or milliseconds (passes Luhn, like CARD_NUMBER), a four-part version number (a valid IPv4 address), a numeric job ID (passes the citizen ID structure), and a UUID, trace ID or hash as its `ref_id`. They lift the PII-free share of test from 19% to 23%.

Fable wrote the top-up because it had passed every fill card first time. The plan is in `dataset/topup/` (cards, packs, personas, assignments, batches and [`coverage_report.md`](../topup/coverage_report.md)), written by `python3 dataset/tools/fill_plan.py topup --write`, which uses the fill sampler with Fable as the only model, a target of the floor times 1.15, and eight held scenarios added for it (`sc-fill-075`–`082` in `dataset/assets/scenarios_fill.json`, marked `topup`). The fill plan leaves those out, and `fill_plan.py plan` still rebuilds `dataset/fill/` byte for byte.

| Split | Rare-label cards | Technical cards | Batches | Fable records | Split total | PII-free |
|---|---:|---:|---|---:|---:|---:|
| dev | 44 | 12 | `fable_topup_001`–`008` | 360 + 56 = 416 | 956 | 29% |
| test | 87 | 36 | `fable_topup_009`–`025` | 320 + 123 = 443 | 923 | 23% |
| test_ood | 14 | 12 | `fable_topup_026`–`030` | 120 + 26 = 146 | 326 | 22% |
| **Total** | **145** | **60** | **30** | **1,005** | **2,205** | **25%** |

The Fable column counts seed and fill records only; Seed B Wave 11 adds 11 (§6.6).

| Wave | Batch range | Cards | Splits | Done | Pass / Total | Notes |
|---|---|---:|---|---|---|---|
| **Wave T1** | `fable_topup_001` – `011` | 80 | dev, test | 2026-12-08 | 80 / 80 | 2 retries (`fable_topup_001` V18, `fable_topup_007` V12). Completes the top-up's dev. [Report](../../Fable20261208/wave_report.md) |
| **Wave T2** | `fable_topup_012` – `022` | 88 | test | 2026-12-08 | 88 / 88 | 0 retries. [Report](../../Fable20261208/wave_report.md#wave-t2--fable_topup_012fable_topup_022-2026-12-08) |
| **Wave T3** | `fable_topup_023` – `030` | 37 | test, test_ood | 2026-12-08 | 37 / 37 | 0 retries. Completes the top-up. [Report](../../Fable20261208/wave_report.md#wave-t3--fable_topup_023fable_topup_030-2026-12-08) |
| **Total** | **`fable_topup_001` – `030`** | **205** | | | **205 / 205** | |

After T3, `fill_plan.py topup` projected every cell at or above its floor, with 12 cells 0.2–2.9 spans under the 15% target (about 14 Fable cards if a second top-up is wanted). `astra_wave.py close` prints the current projection.

#### Second top-up (Astra)

Decided 2026-12-12. After Wave 16 every floor was met and seven cells were 1–3 spans under the 15% target, which changes little; what test measured worst was precision on look-alikes (guideline §12). The second top-up is 71 GPT-6.3 Astra cards at effort `high`, planned by `python3 dataset/tools/fill_plan.py topup2 --write` into `dataset/topup2/` (see its `coverage_report.md`), in 25 batches of three, `astra_topup2_001`–`025`, run with `astra_wave.py <command> ... --plan=topup2` (`ASTRA_RUNBOOK.md`):

- **57 PII-free look-alike cards** (dev 19, test 38). Test held 4 look-alikes shaped like a health insurance number and 28 each like a tax code and a licence plate; with 4, even no false hit bounds a rule's misfire rate only under 53%. Each card carries three CONFUSABLES values, written exactly as given, for up to 60 per shape in test and 40 in dev (no false hit in 60 bounds the rate under 5%): a 15-character stock, shipping or record code of the health insurance shape, ten digits that pass the tax code check as an order, invoice or record number, and a plate-shaped warehouse, SKU or parking code. Health-insurance-shaped codes go in as medical record or sample codes on healthcare cards, the hard case for a keyword rule.
- **Replanned after Wave L1** (2026-12-12, `fill_plan.py topup2 --replan`). Six of L1's 19 records set the codes apart as text pasted or sent by mistake, because the scenario had no place for them. Wave L2's 52 cards were planned again, with L1's batches kept byte for byte: each PII-free card now sits on a scenario that lists a product code or a reference number, the writer picks a role for each code that the situation really has, and a note asks it not to set the codes apart. The look-alike counts are unchanged.
- **14 `ctx_kw: none` PII cards** (test), 7 requiring CARD_NUMBER and 7 IP_ADDRESS, whose keyword-free share in test is 22% against the 25% of guideline §12.


| Wave | Batch range | Cards | Splits | Done | Pass / Total | Notes |
|---|---|---:|---|---|---|---|
| **Wave L1** | `astra_topup2_001` – `007` | 19 | dev | 2026-12-12. [Report](../../Astra20261212/wave_report.md#astra-second-top-up-wave-l1) | 19 / 19 | 0 retries, 0 warnings, 6 points. Six records set the codes aside as pasted by mistake |
| **Wave L2** | `astra_topup2_008` – `025` | 52 | test | 2026-12-12. [Report](../../Astra20261212/wave_report.md#astra-second-top-up-wave-l2) | 52 / 52 | 2 retries (`008`, `009` V23), 14 points. Codes fit their situations after the replan |
| **Total** | **`astra_topup2_001` – `025`** | **71** | | | **71 / 71** | Test look-alikes 62 / 60 / 60; keyword-free CARD_NUMBER 27%, IP_ADDRESS 28% |

### 10.7 Release

Build release v0.1 from the raw `.json` outputs, not from the per-batch `.jsonl` files: reconvert each track with the current converter, set every record's split from `dataset/fill/partition.json` and, for the top-ups, `dataset/topup/assignments.json` and `dataset/topup2/assignments.json`, validate the combined file, deduplicate, prove that dev shares no scenario with test or test_ood, and check the floors of guideline §12. The assembly script is still to be written; it refuses outputs of the retired Astra batches, and after reconversion it applies the label fixes in `dataset/review/label_fixes.jsonl` (created by the review). The review (guideline §11) adds those fixes once the redactor is scored on this release, so rebuild the release after it. Then rebuild the robustness variants from the release file (`variants.py glue variants/glue.jsonl --from=<release file>`, guideline §12), so that they carry the reviewed text and labels.

| Track | Raw outputs | Plan | Model flags | Records |
|---|---|---|---|---:|
| Seed A | `Fable*/fable_NNN.json` (128) | `dataset/seed` | `--model=claude-fable-5-2 --effort=high` | 500 |
| Seed B | `Gemini*/gemini_NNN.json` (115) | `dataset/seed` | `--model=gemini-4-neon --effort=xhigh` | 489 |
| Seed B Wave 11 | `Fable20261208/gemini_116`–`126.json` | `dataset/seed` | Fable's | 11 |
| Seed C | `Astra*/astra_001`–`012.json` | `dataset/seed/astra` | `--model=gpt-6.2-astra --effort=xhigh` | 41 |
| Fill | `<Model>*/<model>_fill_NNN.json` | `dataset/fill` | per card, the model in `assignments.json`: Astra is `--model=gpt-6.2-astra --effort=xhigh` through `astra_fill_085` and `--model=gpt-6.3-astra --effort=high` from `086` | 959 |
| Top-up | `Fable*/fable_topup_NNN.json` (30) | `dataset/topup` | Fable's | 205 |
| Top-up 2 | `Astra*/astra_topup2_NNN.json` (25) | `dataset/topup2` | `--model=gpt-6.3-astra --effort=high` | 71 |

Every `convert` takes `--stage=seed --packs=<plan>/packs.json --assignments=<plan>/assignments.json --prompt_versions=dataset/seed/prompt_versions.json`; `validate` takes `<plan>/personas.json --packs=<plan>/packs.json`. Seed B Wave 11 converts with Fable's flags but counts as Neon in `partition.json` (§6.6).

Open items for the assembly:

- **Identifiers shared across records.** Guideline §9 lets a fictional person's values appear in more than one split, but the wave reports list the cases for a decision: Seed B Wave 11 (`ac-seed-000989`), Astra fill Waves 10 and 14, and top-up Waves T1–T3 (`ac-topup-dev-000044`, `ac-topup-test-000049` with `ac-seed-000810`, `ac-topup-testood-000012` and `000014` with `ac-seed-000249` and `ac-seed-000990`). The assembly should list every structured value shared across splits.
- **Label fixes.** `dataset/review/label_fixes.jsonl` holds the 3 fixes of the blind re-tag: span, secret and look-alike items (`old` and `new` with their `layer`) and record-level fields (`layer: record`, `axes.<name>` for an axis). `retag.apply_fixes` applies them and refuses an `old` that does not match. Still to add: `ac-seed-000290` tags "khong co an tich" (§8), and its removal goes in the same file.

---

## 11. Generation settings

For the dataset card's generation settings:

- **Fable:** Claude Code subagents of type `fable-seed-generator` (§6.3), with model and effort pinned, only the Read and Write tools, and no `CLAUDE.md`. Besides the agent body, a subagent receives basic environment details and a git status snapshot. When the launching session had MCP connectors on, about 9,000 characters of their instructions reached the subagents too (measured in Seed A Wave 1); that includes every prompt-v3 Fable wave.
- **Neon:** Antigravity subagents (§3), model inherited from a parent set to Gemini 4 Neon (XHigh).
- **Astra:** a fresh Codex session per batch (§9.2), GPT-6.2 Astra at `xhigh` through `astra_fill_085` and GPT-6.3 Astra at `high` from `086`; from fill Wave 13, `astra_wave.py` starts each one with web search disabled and confirms its log.
