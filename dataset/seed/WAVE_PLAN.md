# Seed generation wave plan — Fable 5.2, Gemini 4 Neon and Astra 6.2

Seed A and B cover the original 1,000 cards. Seed C planned a 500-card supplement and stopped after `astra_012`. The fill (§10) takes release v0.1 to 2,000 records.

- **Seed B, §1–§5:** all **126 Seed B batches (500 records)** in `dataset/seed/batches/gemini_001.txt`–`gemini_126.txt` using **Gemini 4 Neon (`gemini-4-neon`, effort `xhigh`)** via isolated Antigravity subagents.
- **Seed A, §6:** all **128 Seed A batches (500 records)** in `dataset/seed/batches/fable_001.txt`–`fable_128.txt` using **Claude Fable 5.2 (`claude-fable-5-2`, effort `high`)** via isolated Claude Code subagents. §6 reuses §2–§5 and lists only what differs.
- **Seed A and B, §7:** the joint check on the original 1,000 records.
- **Seed A and B, §8:** what to check when reviewing the 352 records written under prompt v1.
- **Seed C, §9** covers 500 fresh cards for GPT-6.2 Astra (`gpt-6.2-astra`, effort `xhigh`), beginning with a short pilot. Retired after `astra_012` (41 records); `astra_013`–`astra_248` are never sent.
- **Fill, §10:** the remaining Seed A and B cards, then 959 fill cards on all three models, under prompt v3.

> **Seed B prerequisite before starting any wave:** Ensure the active model in Antigravity is set to **Gemini 4 Neon (XHigh)**, because subagents inherit the parent model (`Model: "inherit"`).

---

## 1. Wave Schedule (11 Waves — 126 Batches / 500 Cards)

Waves are grouped by length regime (`short/medium`, `long`, `xlong`) and capped at **10–13 concurrent subagents per wave** so every wave carries a comparable output/thinking load (63–104 batch weight units: 80–104 in the short/medium waves, 63–72 in the long waves, 88 in the xlong waves). Wave 1 is a 10-batch pilot to verify formatting, validator pass rates, and warning patterns before running Waves 2–11.

| Wave | Batch Range | Batches | Cards | Length Regime | Status | Output Folder | Pass / Total | Notes |
|---|---|---:|---:|---|---|---|---|---|
| **Wave 1** | `gemini_001` – `gemini_010` | 10 | 80 | Short / Medium (8/batch, pilot) | Done | `Gemini20261205/` | 80 / 80 | Calibration pilot; 0 retries, 10 benign C05, 1 benign V20 |
| **Wave 2** | `gemini_011` – `gemini_022` | 12 | 96 | Short / Medium (8/batch) | Done | `Gemini20261205/` | 96 / 96 | 0 retries, 7 benign C05 (6 values), 2 benign V20; 0 cross-batch V15 across Waves 1–2 |
| **Wave 3** | `gemini_023` – `gemini_034` | 12 | 96 | Short / Medium (8/batch) | Done | `Gemini20261205/` | 96 / 96 | 2 r1 retries (`gemini_024` V18 split phone, `gemini_028` Rule 6 C05), 10 benign C05 (9 extra-person vals), 17/17 applicable collisions kept; 0 invented V15 across Waves 1–4 (376/376) |
| **Wave 4** | `gemini_035` – `gemini_047` | 13 | 104 | Short / Medium (8/batch) | Done | `Gemini20261205/` | 104 / 104 | 0 retries, 7 benign C05 + 2 PACK (all extra people), 2 benign V10; 9/9 named collisions kept; completes all 47 short/med batches (376 cards) |
| **Wave 5** | `gemini_048` – `gemini_059` | 12 | 24 | Long (2/batch) | Done | `Gemini20261205/` | 24 / 24 | First long wave (343–524 words); 0 retries, 14 benign C05 (11 extra-person vals), 1 benign V20, 2 benign V10; 3/3 collisions kept; 0 new V15 across Waves 1–5 (400/400) |
| **Wave 6** | `gemini_060` – `gemini_071` | 12 | 24 | Long (2/batch) | Done | `Gemini20261206/` | 24 / 24 | Long (352–541 words); 0 retries, 12 benign C05 (8 extra-person vals) + 2 PACK (1 extra-person val), 2 benign V10; 6/6 collisions kept; 0 new V15 across Waves 1–6 (424/424) |
| **Wave 7** | `gemini_072` – `gemini_082` | 11 | 22 | Long (2/batch) | Done | `Gemini20261206/` | 22 / 22 | Long (376–523 words); 0 retries, 6 benign C05 (5 extra-person vals) + 1 benign PACK (persona DOB not in pack), 2 benign V10; 3/3 applicable collisions kept (3/4 total, 1 `no name` on `single` card); 0 new V15 across Waves 1–7 (446/446) |
| **Wave 8** | `gemini_083` – `gemini_093` | 11 | 21 | Long (2/batch; `093` has 1) | Done | `Gemini20261206/` | 21 / 21 | Long (311–499 words); 1 r1 retry (`gemini_092` `ac-seed-000993` V18 partial TAX_CODE), 9 benign C05 (6 extra-person vals) + 6 benign PACK (4 extra-person vals), 0 validate warnings; 2/2 collisions kept; 0 unique-ID V15 across Waves 1–8 (1 benign shared invented DOB `1968-05-14`, 467/467); completes all 46 long batches (91 cards) |
| **Wave 9** | `gemini_094` – `gemini_104` | 11 | 11 | XLong (1/batch) | Done | `Gemini20261206/` | 11 / 11 | First xlong wave (1152–1358 words); 0 retries, 23 benign C05 (13 extra-person vals) + 23 benign PACK (8 extra-person vals), 1 benign V10; 3/3 applicable collisions kept (3/4 total, 1 `no name` on `single` card); Waves 1–9 combined 478/478 (1 pack-sourced relative V15 + 1 coincidental invented extra-person phone V15 `+84918462735` across `gemini_057`/`gemini_097`, 0 persona-bank collisions) |
| **Wave 10** | `gemini_105` – `gemini_115` | 11 | 11 | XLong (1/batch) | Pending | — | — | |
| **Wave 11** | `gemini_116` – `gemini_126` | 11 | 11 | XLong (1/batch) | Pending | — | — | Completes all 33 xlong batches (33 cards) |
| **Total** | **`gemini_001` – `gemini_126`** | **126** | **500** | **All Seed B cards** | **9 / 11** | `Gemini20261205/`, `Gemini20261206/` | **478 / 500** | |

*Update this table at the end of every wave so future sessions know immediately which wave to run next.*

---

## 2. Daily Output Layout

Outputs are grouped into a new folder at the workspace root for each calendar day: `GeminiYYYYMMDD/` (e.g. `Gemini20261205/`).

```text
GeminiYYYYMMDD/
├── gemini_NNN.json          # Raw model output matching dataset/schema/generation_output.schema.json
├── gemini_NNN.jsonl         # Converted stored records from dataset/tools/vipii.py convert
├── retries/                 # Patch JSONs from same-subagent rewrite rounds (created only if needed)
│   └── gemini_NNN_r1.json
└── wave_report.md           # Per-batch pass/fail counts, retry log, and C05/V20 warning audit
```

If multiple waves run on the same day, they share that day's `GeminiYYYYMMDD/` folder (appending sections to `wave_report.md`). On a new day, create a new `GeminiYYYYMMDD/` folder.

---

## 3. Isolated Subagent Execution Protocol

Per `dataset/seed/README.md`, **every batch must run in a fresh, isolated conversation** so later batches never imitate earlier ones.

1. **Define subagent type `neon-seed-generator`** (`EnableWriteTools: true`, `EnableMCPTools: false`, `EnableSubagentTools: false`):
   - **SystemPrompt**: Exact verbatim contents of `dataset/prompts/rendered/seed_system_prompt.txt`, followed by the minimal File I/O Override below:
     - Read ONLY the single batch file path given in the prompt via `read_file`. Do NOT read any other files in the repo (no other batches, examples, outputs, or scripts) and do NOT run shell commands.
     - Write the pure UTF-8 JSON object `{"records": [...]}` (no markdown fences, no surrounding prose; inner quotes/newlines properly escaped) directly to `GeminiYYYYMMDD/gemini_NNN.json` using `write_file` (`Overwrite: true`).
     - Reply with a single confirmation line: `DONE: <output_path> (<N> records)`.
     - On a retry message with validator errors for specific `axis_card_id`s, rewrite ONLY those failing records in full and write `{"records": [...]}` containing just those rewritten records to `GeminiYYYYMMDD/retries/gemini_NNN_r<k>.json`.
   - Whenever `vipii.py build-prompts` changes the rendered prompt, paste the new file into the SystemPrompt before the next wave. Prompt v3 (2026-12-06) is such a change: paste it before Waves 10–11 and the fill.
2. **Launch one subagent per batch in the wave** (`Model: "inherit"`, `Workspace: "inherit"`):
   - All batches in the wave launch concurrently (10–13 subagents).
   - Each subagent touches only its own `gemini_NNN.txt` (read) and `GeminiYYYYMMDD/gemini_NNN.json` (write) — zero file contention.
3. **Wait reactively** for subagents to report completion (no polling).

---

## 4. Validation, Warning Audit & Retry Protocol

Once a wave's subagents finish, run deterministic checks on every batch:

1. **Schema & batch-integrity check** (against `dataset/schema/generation_output.schema.json` and `dataset/seed/assignments.json`):
   - Valid UTF-8 JSON with top-level `{"records": [...]}` and closed objects.
   - Exact `axis_card_id` set for that batch per `assignments.json`, in the order of the `### Item` headings in the batch file. The batch file is the authority on order; for all 126 Gemini batches it equals the `assignments.json` order.
   - Exact `persona_id` match for every item (`persona` must be `null` across all Seed B cards, since every non-zero card has a persona assigned and every zero-density card has none).
2. **Official conversion**:
   ```bash
   python3 dataset/tools/vipii.py convert GeminiYYYYMMDD/gemini_NNN.json dataset/seed/cards.json GeminiYYYYMMDD/gemini_NNN.jsonl --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/seed/packs.json --assignments=dataset/seed/assignments.json --prompt_versions=dataset/seed/prompt_versions.json
   ```
   `--assignments` fills `provenance.batch_id`; `--prompt_versions` fills `provenance.prompt_version` per batch from `dataset/seed/prompt_versions.json` (§8).
3. **Official validation** (plus V01 schema verification against `dataset/schema/record.schema.json` whenever `jsonschema` is not installed):
   ```bash
   python3 dataset/tools/vipii.py validate GeminiYYYYMMDD/gemini_NNN.jsonl dataset/seed/personas.json
   ```
4. **Warning audit (`C05` and `V20`)**:
   - Inspect every `C05` warning per `dataset/GENERATION_GUIDELINE.md` §7.3. Each line says whether the pack has no value of that label or has another one:
     - Invented value for an extra person not covered by the pack → expected; note in `wave_report.md`.
     - Extra identifier given to the persona → a **defect**: send the line back and trigger a rewrite.
     - Persona's own pack value written with altered digits/letters → not a warning: `convert` rejects a value within two characters of a pack value of the same label (`F C05 … differs from the pack value …`), so it arrives with the fatal lines.
   - Log all remaining warnings (`C03`, `V04-W`, `V11-W`, `V13`, `V15`, `V17-W`, `V20`) in `GeminiYYYYMMDD/wave_report.md` for human review.
5. **Same-subagent retry loop** (strictly **no hand-editing** of generated text):
   - For any batch with malformed JSON, missing/extra IDs, fatal `convert`/`validate` errors, or a confirmed `C05` persona-value defect:
     - Send the exact validator error lines back to **that batch's existing subagent** (`send_message`), asking it to rewrite ONLY the failing `axis_card_id`s in full into `GeminiYYYYMMDD/retries/gemini_NNN_r<k>.json`.
     - Merge ONLY the rewritten records back into `GeminiYYYYMMDD/gemini_NNN.json` (preserving item order and leaving passing records byte-for-byte untouched), then re-run Steps 1–4.
   - **Retry cap**: Up to **2 retry rounds** per batch. Any record still failing after 2 rounds is marked `NEEDS_RERUN` in `wave_report.md` for manual inspection or a fresh-subagent rerun.
6. **Wave wrap-up**:
   - Write/update `GeminiYYYYMMDD/wave_report.md`.
   - Terminate finished wave subagents so none remain dangling.
   - Update the Wave Schedule table in this file (`dataset/seed/WAVE_PLAN.md`).

---

## 5. Post-Completion Corpus Check

After all 11 waves finish across daily folders (`GeminiYYYYMMDD/`):

1. Build the corpus from the raw `.json` outputs, not by concatenating the per-batch `.jsonl` files, so that the final retry merges are what gets converted. `vipii.py convert` derives each record id from its card (`ac-seed-000001` becomes `vipii-seed-gemini-4-neon-seed-000001`), so ids are the same in the per-batch and combined files and do not repeat across batches; `validate` rejects a repeated id (`V21`). Merge the `records` arrays of the final `gemini_001.json`–`gemini_126.json` in batch order, convert once, then validate. The combined pass also catches cross-batch `V15` identifier collisions. With `<last>` as the most recent `GeminiYYYYMMDD` folder:

   ```bash
   python3 -c '
   import glob, json, os, sys
   files = sorted(glob.glob(sys.argv[1]), key=os.path.basename)
   assert len(files) == int(sys.argv[3]) == len({os.path.basename(f) for f in files}), files
   recs = [r for f in files for r in json.load(open(f, encoding="utf-8"))["records"]]
   json.dump({"records": recs}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
   print(len(files), "batches,", len(recs), "records ->", sys.argv[2])' 'Gemini*/gemini_[0-9][0-9][0-9].json' <last>/gemini_all.json 126
   ```

   ```bash
   python3 dataset/tools/vipii.py convert <last>/gemini_all.json dataset/seed/cards.json <last>/gemini_all.jsonl --stage=seed --model=gemini-4-neon --effort=xhigh --packs=dataset/seed/packs.json --assignments=dataset/seed/assignments.json --prompt_versions=dataset/seed/prompt_versions.json
   ```

   ```bash
   python3 dataset/tools/vipii.py validate <last>/gemini_all.jsonl dataset/seed/personas.json
   ```

   The merge stops if a batch is missing or the same batch file exists in two daily folders; keep only the final version of each batch before running it.
2. Hand off the combined Seed B corpus and `wave_report.md` summaries for human review (`dataset/GENERATION_GUIDELINE.md` §7.5) before releasing into the `exemplar` / `seed_test` / `seed_test_ood` pools.

---

## 6. Seed A — Claude Fable 5.2 (High)

All **128 Seed A batches (500 records)**, `fable_001.txt`–`fable_128.txt`, on **Claude Fable 5.2 (`claude-fable-5-2`, effort `high`)** via isolated Claude Code subagents. §2–§5 apply as written with `gemini` → `fable`, `GeminiYYYYMMDD/` → `FableYYYYMMDD/` and `--model=claude-fable-5-2`. This section lists only what differs.

> **Starting a Seed A wave:** open a **new** session in this workspace (§6.3 step 1), run `python3 dataset/tools/wave_check.py preflight <first> <last>`, then launch.

> **Seed A prerequisites:** Model and effort are fixed by the subagent definition in §6.3, not inherited, so the parent session may run on any model. Do not pass a per-launch `model`: it overrides the definition, and the `fable` alias means "latest Fable", not the pinned ID. Fable 5.2 is not available to organizations on zero data retention; if that applies, follow `dataset/GENERATION_GUIDELINE.md` §8 (Opus 5.5 at `high`) and convert with `--model=claude-opus-5-5`.

### 6.1 Wave Schedule (11 Waves — 128 Batches / 500 Cards)

Same grouping and cap as §1 (length regime, 10–13 concurrent subagents, 66–104 batch weight units per wave). Seed A has two mixed batches at the short/long boundary, so its ranges differ from Seed B's. Wave 1 is the 10-batch pilot.

| Wave | Batch Range | Batches | Cards | Length Regime | Status | Output Folder | Pass / Total | Notes |
|---|---|---:|---:|---|---|---|---|---|
| **Wave 1** | `fable_001` – `fable_010` | 10 | 80 | Short / Medium (8/batch, pilot) | Done 2026-12-05 | `Fable20261205/` | 80 / 80 | Calibration pilot; §6.3 pilot checks passed. 79 first-pass, 1 retry (`fable_004` r1, V11). 13 C05, none a pack-value defect. See `wave_report.md` for review items and the MCP-instructions context note |
| **Wave 2** | `fable_011` – `fable_022` | 12 | 96 | Short / Medium (8/batch) | Done 2026-12-05 | `Fable20261205/` | 96 / 96 | 94 first-pass, 2 retries (`fable_011` r1, `fable_013` r1, both V11 on English-carrier cards). 10 C05, none a pack-value defect; 1 benign V20. See `wave_report.md` |
| **Wave 3** | `fable_023` – `fable_034` | 12 | 96 | Short / Medium (8/batch) | Done 2026-12-05 | `Fable20261205/` | 96 / 96 | 94 first-pass, 2 retries (`fable_027` r1: one item left out; `fable_030` r1: V18 on a masked phone written `84…` without the plus, a validator gap). 9 C05, all other people's values, none the persona's; 1 benign V20; 11 V10 (medium density, 6–7 pieces). 17 of 18 planted collisions kept, none lost its word. See `wave_report.md` |
| **Wave 4** | `fable_035` – `fable_047` | 13 | 102 | Short / Medium (8/batch; `047` has 5 short/medium + 1 long) | Done 2026-12-05 | `Fable20261205/` | 102 / 102 | Completes the 46 short/medium batches (368 cards) plus mixed `047`. All 102 first-pass, 0 retries. 5 C05 (4 values), all other people's, none the persona's; 3 PACK (2 invented persona dates of birth, 1 invented staff ID); no V20; 10 V10 (medium density, 6–7 pieces: 9 are one value counted in two forms, `ac-seed-000744` is a real 6). 12 of 15 planted collisions kept, none lost its word. See `wave_report.md` |
| **Wave 5** | `fable_048` – `fable_058` | 11 | 23 | Long (2/batch; `048` has 2 long + 1 short) | Done 2026-12-05 | `Fable20261205/` | 23 / 23 | First long wave. 22 first-pass, 1 retry (`fable_052` r1, V18 on a phone split as `+84` / subscriber number under one ref for every row). 12 C05 (11 values), all other people's, none the persona's; 41 PACK, 40 of them the invented student rows of `ac-seed-000150`; no V20; 6 V10 (5 medium density, each 5 pieces with a value counted once; `ac-seed-000212` overlapping pattern not found). 1 of 3 planted collisions kept, none lost its word. The 12 invented e-mails of `ac-seed-000150` were audited by hand. See `wave_report.md` |
| **Wave 6** | `fable_059` – `fable_069` | 11 | 22 | Long (2/batch) | Done 2026-12-05 | `Fable20261205/` | 22 / 22 | All 22 first-pass, 0 retries. 3 C05 (3 values), all other people's, none the persona's; 3 PACK (staff IDs of 2 invented employees); no V20; 5 V10 (medium density, each 4–5 pieces with a value counted once). 7 of 8 planted collisions kept, none lost its word. Combined pass over `fable_001`–`fable_069`: 419 / 419, with 2 new cross-batch V15 (one person in two cards by plan; one date of birth, 14/03/1967, invented for two personas). See `wave_report.md` |
| **Wave 7** | `fable_070` – `fable_080` | 11 | 22 | Long (2/batch) | Done 2026-12-05 | `Fable20261205/` | 22 / 22 | 21 first-pass, 1 retry (`fable_070` r1, V18 on a date of birth written with an English month name, "9 February 1996", a validator gap). 4 C05 (4 values, one record), all other people's, none the persona's; no PACK after the retry; no V20; 2 V10 (`ac-seed-000494` medium density, 5 pieces with a value counted once; `ac-seed-000686` overlapping pattern not found). 3 of 3 planted collisions kept. Combined pass over `fable_001`–`fable_080`: 441 / 441, no new cross-batch V15. See `wave_report.md` |
| **Wave 8** | `fable_081` – `fable_091` | 11 | 22 | Long (2/batch) | Pending | — | — | Completes the 43 long batches (86 cards) plus mixed `048` |
| **Wave 9** | `fable_092` – `fable_104` | 13 | 13 | XLong (1/batch) | Pending | — | — | |
| **Wave 10** | `fable_105` – `fable_116` | 12 | 12 | XLong (1/batch) | Pending | — | — | |
| **Wave 11** | `fable_117` – `fable_128` | 12 | 12 | XLong (1/batch) | Pending | — | — | Completes all 37 xlong batches (37 cards) |
| **Total** | **`fable_001` – `fable_128`** | **128** | **500** | **All Seed A cards** | **7 / 11** | — | **441 / 500** | |

*Update this table at the end of every wave, as for Seed B.*

### 6.2 Daily Output Layout

Same shape as §2, in `FableYYYYMMDD/` at the workspace root (e.g. `Fable20261205/`): `fable_NNN.json`, `fable_NNN.jsonl`, `retries/fable_NNN_r<k>.json`, `wave_report.md`. Each subagent also writes `fable_NNN.notes.md` (and `retries/fable_NNN_r<k>.notes.md` on a retry): its own remarks for the reviewer, one line per record, or the word `none`. `fable_001`–`fable_022` have no notes file. The notes are model output for `wave_report.md`, not part of the dataset.

### 6.3 Isolated Subagent Execution Protocol (Claude Code)

1. **Define subagent type `fable-seed-generator`** as a project agent file. Its body is the system prompt, so build it from the rendered prompt instead of copying text by hand, and rebuild it whenever `vipii.py build-prompts` has been run:

```bash
mkdir -p .claude/agents && {
cat <<'EOF'
---
name: fable-seed-generator
description: Writes one Seed A batch of the synthetic Vietnamese PII dataset. Launched only by dataset/seed/WAVE_PLAN.md.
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

   `tools: Read, Write` leaves the subagent no shell, MCP or subagent tools. `omitClaudeMd: true` keeps user and project `CLAUDE.md` files out of its context. It does not keep out the instructions of the session's connected MCP servers: in Wave 1 each subagent received about 9,000 characters of them (`Fable20261205/wave_report.md`). To keep them out, launch the wave from a session with the connectors turned off, and confirm from one subagent transcript that the block is gone.

   **Start the launching session after the file exists.** A session started before the file was built may never register the type: its launches fail with `Agent type 'fable-seed-generator' not found`, even after the file is touched. After building or rebuilding the file, open a new session and launch the wave from there. `python3 dataset/tools/wave_check.py preflight` confirms the file is present and not stale against the rendered prompt; with a range (`preflight 1 10`) it also prints each batch's two-line launch prompt for today's folder.
2. **Launch one subagent per batch in the wave**, all in one message so they run concurrently, with `subagent_type: fable-seed-generator` and a prompt of exactly two lines:

   ```text
   Batch file: <workspace>/dataset/seed/batches/fable_NNN.txt
   Output file: <workspace>/FableYYYYMMDD/fable_NNN.json
   ```

   The subagent reads the batch file itself, so identifiers never pass through the parent session, where retyping could alter a digit. Each subagent touches only its own batch file (read) and output file (write).
3. **Wait reactively** for the completion notifications (no polling).
4. **Retries** go to the same subagent with `SendMessage` (its history is kept), from the same parent session, naming the retry path `<workspace>/FableYYYYMMDD/retries/fable_NNN_r<k>.json`. Nothing needs terminating at wrap-up: a finished Claude Code subagent is already stopped.

**Pilot checks (Wave 1 only, before Wave 2):**

- The definition loaded: the launches resolve `fable-seed-generator` instead of failing or falling back to a general agent. If they fail with `not found`, do not substitute another agent type; open a new session (§6.3 step 1).
- The pinned model resolved: before trusting pilot output, confirm from the session's usage or transcript that the subagents ran on `claude-fable-5-2`.
- A Claude Code subagent receives the definition body plus basic environment details (working directory) and a git status snapshot. That is more than the bare system prompt an API call would send; note it in the dataset card's generation settings. Whether text injected by plugin SessionStart hooks also reaches subagents is not documented: if a pilot record shows off-task content, disable the plugins for the run.
- Every output file parses as JSON on the first attempt. If malformed JSON recurs, tighten the File I/O block before Wave 2 rather than relying on retries.

### 6.4 Validation, Warning Audit & Retry Protocol

§4 applies unchanged (2 retry rounds, no hand-editing, `NEEDS_RERUN` after that), with these Seed A specifics:

- **Item order:** check against the `### Item` order of the batch file, not `assignments.json`. They differ for `fable_047` and `fable_048`, where the batch file lists items in a different order.
- **`persona` field:** the §4.1 rule also holds for Seed A. All 125 zero-density cards have no persona and the other 375 have one, so `persona` must be `null` in every record.
- **Commands:**

  ```bash
  python3 dataset/tools/vipii.py convert FableYYYYMMDD/fable_NNN.json dataset/seed/cards.json FableYYYYMMDD/fable_NNN.jsonl --stage=seed --model=claude-fable-5-2 --effort=high --packs=dataset/seed/packs.json --assignments=dataset/seed/assignments.json --prompt_versions=dataset/seed/prompt_versions.json
  ```

  ```bash
  python3 dataset/tools/vipii.py validate FableYYYYMMDD/fable_NNN.jsonl dataset/seed/personas.json
  ```

- **Pass / Total:** `convert` writes only the records it accepts and exits 1 if it rejected any. Count passes against the batch's card count, not the `.jsonl` line count.
- **One command per wave:** `dataset/tools/wave_check.py` runs §4 steps 1–3 for a batch range with the two commands above, counts passes against the card count, and prints the fatal lines per `axis_card_id` (the text to send back to that batch's subagent) and each distinct warning once with its count, `C05` first (a second value beside the pack's before an invented one), then `V20`. It then lists the planted name collisions that did not reach the text and prints the subagents' notes files. It does not decide whose value a `C05` is, and it does not write `wave_report.md`.
- **Planted name collisions:** a scenario with a collision (chị Hà in Hà Nội) is lost in two ways. "The name is in the text, the ordinary word is not" is the model's doing: it breaks prompt rule 2, so send it back like a validator line. "The name is not in the text" comes from the card (a `single` card whose one label is not PERSON) and is not a defect of the record; count it in `wave_report.md`.

  ```bash
  python3 dataset/tools/wave_check.py check FableYYYYMMDD 1 10
  ```

  After a retry round, merge the patch by `axis_card_id` in item order, then check again. `merge` re-serializes the batch file: passing records keep their values, and the pre-retry text of the replaced records is not kept.

  ```bash
  python3 dataset/tools/wave_check.py merge FableYYYYMMDD <batch-number> <retry-round>
  ```

  On the §6 fallback model, add `--model=claude-opus-5-5` to `check`.

### 6.5 Post-Completion Corpus Check

As §5, with 128 batches: merge `fable_001.json`–`fable_128.json` in batch order (glob `'Fable*/fable_[0-9][0-9][0-9].json'`, output `<last>/fable_all.json`, count `128`), convert once with `--model=claude-fable-5-2 --effort=high` and the same `--assignments` and `--prompt_versions` flags (ids `vipii-seed-claude-fable-5-2-seed-<card number>`), validate, then hand off for human review.

---

## 7. Joint Seed A + B Check

`validate` looks for a structured value shared by two personas (`V15`) only inside the file it is given, so a value one model invented that collides with a persona in the other half is invisible to §5 and §6.5. After both halves are complete:

```bash
cat <last-gemini>/gemini_all.jsonl <last-fable>/fable_all.jsonl > seed_all.jsonl
```

```bash
python3 dataset/tools/vipii.py validate seed_all.jsonl dataset/seed/personas.json
```

The ids stay unique because the model slug and the card are part of the id. 17 personas appear in cards of both halves by design; the same persona repeating its own values does not raise `V15`. Expect 1,000 records, and review any new `V15` line that the two per-model passes did not show.

---

## 8. Reviewing Records Written Under Prompt v1

`fable_001`–`fable_022` and `gemini_001`–`gemini_022` (352 records) were generated with prompt v1, as `dataset/seed/prompt_versions.json` lists; each record's `provenance.prompt_version` names its prompt. Review them against the current prompt and label guide, and check these points in particular:

- The persona has no identifier its pack lacks. The C05 audits in the wave reports list the candidates; Seed B's audit of these batches marks them benign, so judge them again.
- A planted name collision keeps its ordinary word whenever the name is in the text.
- A clean criminal-record result ("không có án tích") is not tagged, and neither is the certificate or the check named on its own. `ac-seed-000290` tags "khong co an tich"; remove that tag.
- In an `english_carrier` text, `diacritics` applies only to its Vietnamese names and addresses. `ac-seed-000068`, `ac-seed-000244` and `ac-seed-000266` gained Vietnamese words in a retry; check that they still fit their `code_switch` value.

---

## 9. Seed C — GPT-6.2 Astra (xHigh)

> **Retired after `astra_012`.** Release v0.1 keeps the 41 records of `astra_001`–`astra_012` and takes the rest of Astra's 400 records from the fill plan (§10). The plan below is kept as it was, because its cards, packs and assignments are what those 41 records were converted with. The run procedure in §9.2 and the quota readings carry over to the Astra fill.

Plan 500 additional records, matching the size of each original model contribution. The target is 375 train exemplars, 60 seed-test records and 65 OOD seed-test records, in the same proportions as Seed A and B combined.

| Milestone | Scope | Status |
|---|---|---|
| Prepare inputs | `astra_001`–`astra_248`, 500 cards | Done; frozen (§9.1) |
| Wave 1 pilot | `astra_001`, 8 short or medium exemplar cards | Done 2026-12-05. 8/8 passed, 0 warnings, 0 retries. [Wave report](../../Astra20261205/wave_report.md) |
| Wave 2 | `astra_002`, 1 short and 2 medium exemplar cards | Done 2026-12-06. 3/3 passed, 0 warnings, 0 retries. [Wave report](../../Astra20261206/wave_report.md) |
| Wave 3 | `astra_003`, 1 short and 2 medium exemplar cards | Done 2026-12-06. 3/3 passed, 0 warnings, 0 retries. [Wave report](../../Astra20261206/wave_report.md#astra-wave-3) |
| Wave 4 | `astra_004`, 2 short and 1 medium exemplar cards | Done 2026-12-06. 3/3 passed, 0 warnings, 0 retries. [Wave report](../../Astra20261206/wave_report.md#astra-wave-4) |
| Wave 5 | `astra_005`, 2 short and 1 medium exemplar cards | Done 2026-12-06. 3/3 passed, 0 warnings, 0 retries. [Wave report](../../Astra20261206/wave_report.md#astra-wave-5) |
| Wave 6 | `astra_006`–`astra_010`, 8 short and 7 medium exemplar cards | Done 2026-12-06. 15/15 passed, 0 warnings, 0 retries. [Wave report](../../Astra20261206/wave_report.md#astra-wave-6) |
| Wave 7 | `astra_011`–`astra_012`, 6 short or medium exemplar cards | Done 2026-12-06. 6/6 passed, 0 warnings, 0 retries. The wave planned `astra_011`–`astra_015` and paused at the quota reserve; the plan was retired before `astra_013`. [Wave report](../../Astra20261206/wave_report.md#astra-wave-7) |
| Waves 8–153 | `astra_013`–`astra_248`, 459 cards | Retired 2026-12-06, never sent. The Astra share of release v0.1 comes from the fill (§10) |
| Corpus review | The 41 Astra records, with the release (§10.6) | Pending |

Waves 2–5 each ran one three-card batch. The shared five-hour balance fell by 11, 11, 6 and 12 percentage points respectively, averaging 10 points per batch. The eight-card pilot also included plan preparation, so the estimate uses the four later runs. [Quota readings by wave](../../Astra20261206/wave_report.md)

Budget a full short/medium wave at five batches, or about 50 percentage points. From a 95% opening balance that projects 45% remaining. If all five batches use the observed high of 12 points each, the projected balance is 35%. These readings include other account activity. Wave 29 has four batches and an estimated cost of 40 points.

Run the assigned batches in order, validating each before starting the next. Record the five-hour balance and reset time before generation and after validation for each batch. Use 12 points as the initial allowance for the next batch, and raise it if a batch in the wave costs more. If the next batch or retry would put the projected balance below the 30% reserve, resume the same wave in the next window. For a retry, resume the original generator session. After Wave 6, use its same-window readings to check the five-batch estimate for subsequent waves. Measure the first long and extra-long batches separately, each in a fresh window.

Wave 6 completed five batches in one window. The shared balance fell 29 percentage points through joint validation, against the 50-point estimate. Keep the existing allowance and reserve for subsequent waves while additional five-batch readings accumulate. [Wave 6 readings](../../Astra20261206/wave_report.md#astra-wave-6)

### 9.1 Prepare the Astra inputs

The frozen assignments list each card in batch and item order. The three pools contain 375 exemplars, 60 standard test cards and 65 OOD test cards. Each batch contains a single pool and length regime. [Astra assignments](astra/assignments.json)

To reproduce the plan, run the builder from the repository root with a new output directory.

```bash
python3 dataset/tools/astra_plan.py /tmp/astra-plan-rebuild
```

The builder restores the eight completed inputs from the [pilot snapshot](astra_pilot.json) and samples the remaining 492 cards with seed 62. A scenario used in another seed pool remains eligible under the sampler's usual split and OOD rules. Persona households follow their assigned splits, including additional people in value packs.

The standard test pool covers 30 distinct scenarios across 60 cards. The exemplar pool covers 214 scenarios and the OOD pool covers 36. [Standard test coverage](astra/test/coverage_report.md)

### 9.2 Generate, validate and review

Use a fresh Codex agent per batch with model `gpt-6.2-astra` and reasoning effort `xhigh`. Give it the rendered seed system prompt and its assigned batch. Save the raw JSON and reviewer notes in `AstraYYYYMMDD/`. At the pilot, confirm the recorded model and effort, item order and persona IDs. Apply the §4 warning audit and same-agent retry procedure before continuing.

For each batch, set `out` to its daily output directory and `batch` to its manifest name. From the repository root run:

```bash
plan=dataset/seed/astra
python3 dataset/tools/vipii.py convert "$out/$batch.json" "$plan/cards.json" "$out/$batch.jsonl" --stage=seed --model=gpt-6.2-astra --effort=xhigh --packs="$plan/packs.json" --assignments="$plan/assignments.json" --prompt_versions=dataset/seed/prompt_versions.json
python3 dataset/tools/vipii.py validate "$out/$batch.jsonl" "$plan/personas.json" --packs="$plan/packs.json"
```

At completion, merge the final raw batches in manifest order and convert once as in §5. Verify 500 unique Astra record IDs and exact card coverage. For the three-model check, combine the three corpus-level JSONL files and validate with a persona index covering all three tracks. Audit cross-model V15 warnings and send the Astra records and wave report for human review before admission to their pools.

---

## 10. Fill to 2,000 records (prompt v3)

Release v0.1 has 2,000 records: Fable 800, Neon 800, Astra 400, split dev 900 / test 800 / test_ood 300 by scenario (`dataset/GENERATION_GUIDELINE.md` §2 and §9). The 960 records generated so far are kept. This section sends what is left.

| Step | Scope | Status |
|---|---|---|
| Kept Seed A and B cards | `fable_081`–`fable_128` (59 cards, Seed A Waves 8–11) and `gemini_105`–`gemini_126` (22 cards, Seed B Waves 10–11), unchanged, under prompt v3 | Pending |
| Fill plan | `python3 dataset/tools/fill_plan.py plan dataset/fill`: 300 Fable, 300 Neon and 359 Astra cards in 228 batches (`fable_fill_001`–`055`, `gemini_fill_001`–`053`, `astra_fill_001`–`120`); every floor met in `dataset/fill/coverage_report.md` | Done (2026-12-06) |
| Pilots | One fill batch per model per split (§10.3) | Pending |
| Fill waves | Fable and Neon fill batches in 4 waves each of 11–13 batches (§10.4); Astra fill batches one agent at a time as §9.2, started first | Pending |
| Top-up | About 20 test cards planned once 80% of test is generated, to replace cards that fail twice | Pending |
| Release | Review (guideline §11), then assembly and audits (§10.6) | Pending |

### 10.1 Before the first v3 wave

1. `dataset/seed/prompt_versions.json` has `current: v3`, and every batch generated before it is listed under `v1` or `v2`. A batch not listed is converted as v3, which includes the kept Seed A and B cards and every fill batch.
2. Render the prompts and rebuild the generators' copies of them:

   ```bash
   python3 dataset/tools/vipii.py build-prompts
   ```

   - Fable: rebuild `.claude/agents/fable-seed-generator.md` with the §6.3 command, then open a new session to launch from.
   - Neon: paste the new `seed_system_prompt.txt` into the `neon-seed-generator` SystemPrompt (§3).
   - Astra: give each new Codex agent the new rendered prompt (§9.2).
3. Run generator subagents from a session with the MCP connectors turned off: in Seed A Wave 1 each subagent received about 9,000 characters of their instructions.
4. Check the Fable agent file against the rendered prompt:

   ```bash
   python3 dataset/tools/wave_check.py preflight
   ```

The kept Seed A and B cards run exactly as §6 and §1–§5 describe; only the prompt is new. Their cards were planned before v3, so an `otp` in their `negatives_required` is written as `⟦SECRET:otp|…⟧`, as the label guide says.

### 10.2 Fill batches

`dataset/fill/batches/` holds `fable_fill_NNN.txt` (55), `gemini_fill_NNN.txt` (53) and `astra_fill_NNN.txt` (120). Fable and Neon batches are packed to the weight budget of 8, as in the seed: eight short or medium cards, or two long ones. An Astra batch holds 3 short or medium cards. Each batch holds one split and one length regime, and `_fill_001`, `_fill_002` and `_fill_003` of each model are its dev, test and test_ood pilots (§10.3). Outputs go to the daily folders as before, named after the batch: `FableYYYYMMDD/fable_fill_NNN.json`, `GeminiYYYYMMDD/gemini_fill_NNN.json`, `AstraYYYYMMDD/astra_fill_NNN.json`. Launch prompts name the fill batch file:

```text
Batch file: <workspace>/dataset/fill/batches/fable_fill_NNN.txt
Output file: <workspace>/FableYYYYMMDD/fable_fill_NNN.json
```

`wave_check.py` takes the plan directory; with `--plan=dataset/fill`, batch number 7 means `<model>_fill_007`:

```bash
python3 dataset/tools/wave_check.py preflight 1 10 FableYYYYMMDD --plan=dataset/fill
```

```bash
python3 dataset/tools/wave_check.py check FableYYYYMMDD 1 10 --plan=dataset/fill
```

```bash
python3 dataset/tools/wave_check.py merge FableYYYYMMDD 7 1 --plan=dataset/fill
```

The same commands with a `GeminiYYYYMMDD` or `AstraYYYYMMDD` folder check the other models' batches. By hand, with `$out` the daily folder and `$batch` the batch name:

```bash
plan=dataset/fill
python3 dataset/tools/vipii.py convert "$out/$batch.json" "$plan/cards.json" "$out/$batch.jsonl" --stage=seed --model=claude-fable-5-2 --effort=high --packs="$plan/packs.json" --assignments="$plan/assignments.json" --prompt_versions=dataset/seed/prompt_versions.json
python3 dataset/tools/vipii.py validate "$out/$batch.jsonl" "$plan/personas.json" --packs="$plan/packs.json"
```

Use `--model=gemini-4-neon --effort=xhigh` or `--model=gpt-6.2-astra --effort=xhigh` for the other models.

### 10.3 Pilots

Run `_fill_001` (dev), `_fill_002` (test) and `_fill_003` (test_ood) of each model before the fill waves, and check, beyond §4:

- Secrets: every `secrets_required` kind present with the pack's value (`C06`), formats pass (`V22`), no secret tagged as PII or `NEG:`.
- Look-alikes: the `C07` rate. A record without the confusable its card asks for is sent back like a fatal line.
- `ctx_kw: none`: the `V23` rate, and the share of tier B spans with `ctx: none` in the converted records.
- Dual roles: a pack `TAX_CODE` or `SOCIAL_INSURANCE` that is the citizen ID number is tagged `NATIONAL_ID+TAX_CODE` or `NATIONAL_ID+SOCIAL_INSURANCE` where it is introduced in that role.

### 10.4 Order and pace

Astra is the critical path: 120 batches at the observed 6–12 quota points each need about 13–23 five-hour windows. Start it first, following §9's quota rules, and run the kept Seed A and B waves and the Fable and Neon fill waves beside it.

Order per model:

1. Fable: Seed A Waves 8–11 (§6.1), then the fill pilot wave, then fill Waves F1–F4. Neon: Seed B Waves 10–11 (§1), then its pilot wave, then Waves N1–N4. The kept cards may run beside the pilots; the fill waves wait until that model's pilots pass §10.3.
2. A wave is a contiguous range of fill batches, so `wave_check.py check <folder> <first> <last> --plan=dataset/fill` covers it in one command. Unlike the seed waves, a fill wave may mix short/medium batches (8 cards, 8 weight units) and long ones (2 cards, 6 units), because the two weigh about the same; each wave stays at 11–13 concurrent subagents and 70–104 weight units, within the seed's 63–104.
3. Fill batches are numbered pilots first, then dev, test and test_ood, each split's short/medium batches before its long ones. So the waves finish dev first and test_ood last.

#### Fable fill waves (55 batches / 300 cards)

| Wave | Batch Range | Batches | Cards | Units | Splits and regime | Status | Output Folder | Pass / Total | Notes |
|---|---|---:|---:|---:|---|---|---|---|---|
| **Pilot** | `fable_fill_001` – `fable_fill_003` | 3 | 24 | 24 | dev, test, test_ood; short/medium | Pending | — | — | §10.3 checks before Wave F1 |
| **Wave F1** | `fable_fill_004` – `fable_fill_016` | 13 | 66 | 84 | dev; 8 short/medium (`011` has 1 card), 5 long (`016` has 1) | Pending | — | — | Completes dev |
| **Wave F2** | `fable_fill_017` – `fable_fill_029` | 13 | 104 | 104 | test; short/medium | Pending | — | — | |
| **Wave F3** | `fable_fill_030` – `fable_fill_042` | 13 | 50 | 82 | test; 5 short/medium (`034` has 2 cards), 8 long | Pending | — | — | |
| **Wave F4** | `fable_fill_043` – `fable_fill_055` | 13 | 56 | 80 | test (`043`–`045`, long), test_ood (`046`–`055`: 6 short/medium, 4 long) | Pending | — | — | Completes test and test_ood |
| **Total** | **`fable_fill_001` – `fable_fill_055`** | **55** | **300** | | | **0 / 5** | — | **0 / 300** | |

#### Neon fill waves (53 batches / 300 cards)

| Wave | Batch Range | Batches | Cards | Units | Splits and regime | Status | Output Folder | Pass / Total | Notes |
|---|---|---:|---:|---:|---|---|---|---|---|
| **Pilot** | `gemini_fill_001` – `gemini_fill_003` | 3 | 24 | 24 | dev, test, test_ood; short/medium | Pending | — | — | §10.3 checks before Wave N1 |
| **Wave N1** | `gemini_fill_004` – `gemini_fill_016` | 13 | 68 | 86 | dev; 8 short/medium (`011` has 3 cards), 5 long (`016` has 1) | Pending | — | — | Completes dev |
| **Wave N2** | `gemini_fill_017` – `gemini_fill_029` | 13 | 104 | 104 | test; short/medium | Pending | — | — | |
| **Wave N3** | `gemini_fill_030` – `gemini_fill_042` | 13 | 56 | 88 | test; 5 short/medium, 8 long | Pending | — | — | |
| **Wave N4** | `gemini_fill_043` – `gemini_fill_053` | 11 | 48 | 70 | test (`043`–`045`, long), test_ood (`046`–`053`: 5 short/medium, 3 long) | Pending | — | — | Completes test and test_ood |
| **Total** | **`gemini_fill_001` – `gemini_fill_053`** | **53** | **300** | | | **0 / 5** | — | **0 / 300** | |

#### Astra fill batches (120 batches / 359 cards)

From Wave 13, each Astra wave runs with `dataset/tools/astra_wave.py` as [ASTRA_RUNBOOK.md](ASTRA_RUNBOOK.md) describes, from the launch prompt `Launch Astra fill wave <N>. Follow dataset/seed/ASTRA_RUNBOOK.md.` The runbook fixes the steps and the checks, so the orchestrating session no longer rebuilds them from earlier reports and scripts in `/tmp`.

Astra has no waves: one fresh Codex agent per batch (§9.2), as many at a time as the quota allows, in batch order. Check each finished stretch with `wave_check.py check AstraYYYYMMDD <first> <last> --plan=dataset/fill`.

| Range | Batches | Cards | Split | Status | Pass / Total |
|---|---:|---:|---|---|---|
| `astra_fill_001` – `astra_fill_003` | 3 | 9 | pilots: dev, test, test_ood | Pending | — |
| `astra_fill_004` – `astra_fill_052` | 49 | 147 | dev | Pending | — |
| `astra_fill_053` – `astra_fill_101` | 49 | 146 | test | Pending | — |
| `astra_fill_102` – `astra_fill_120` | 19 | 57 | test_ood | Pending | — |
| **Total** | **120** | **359** | | **0 / 120** | **0 / 359** |

*Update these tables at the end of every wave or Astra stretch, as for the seed.*

### 10.5 Retries

Two retry rounds with the same agent, as §4. A card that still fails gets one run with a fresh agent; if it fails again, it is replaced from the top-up plan so that every cell stays exact. Record every replacement in `wave_report.md`.

### 10.6 Release

Review every record (guideline §11), then build release v0.1 from the raw `.json` outputs, not from the per-batch `.jsonl` files: reconvert each track with the current converter, set every record's split from `dataset/fill/partition.json`, validate the combined file, deduplicate, prove that dev shares no scenario with test or test_ood, and check the floors of guideline §12. The assembly script is still to be written; it refuses outputs of the retired Astra batches.
