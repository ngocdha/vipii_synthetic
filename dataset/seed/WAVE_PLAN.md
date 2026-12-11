# Seed generation wave plan — Fable 5.2, Gemini 4 Neon and Astra 6.2

Seed A and B cover the original 1,000 cards. Seed C planned a 500-card supplement and stopped after `astra_012`. The fill (§10) takes release v0.1 to 2,000 records.

- **Seed B, §1–§5:** all **126 Seed B batches (500 records)** in `dataset/seed/batches/gemini_001.txt`–`gemini_126.txt` using **Gemini 4 Neon (`gemini-4-neon`, effort `xhigh`)** via isolated Antigravity subagents. Wave 11 (`gemini_116`–`gemini_126`, 11 cards) is written by Fable instead (§6.6).
- **Seed A, §6:** all **128 Seed A batches (500 records)** in `dataset/seed/batches/fable_001.txt`–`fable_128.txt` using **Claude Fable 5.2 (`claude-fable-5-2`, effort `high`)** via isolated Claude Code subagents. §6 reuses §2–§5 and lists only what differs. §6.6 runs Seed B Wave 11 on Fable.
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
| **Wave 10** | `gemini_105` – `gemini_115` | 11 | 11 | XLong (1/batch) | Done 2026-12-08 | `Gemini20261208/` | 11 / 11 | First Seed B wave under prompt v3 (1196–1413 words, median 1262; three PII-free). All 11 first-pass, 0 retries, 12 benign C05 (6 extra-person vals) + 34 benign PACK (17 extra-person vals in `gemini_112`), 1 benign V10 (`ac-seed-000369`, triple-counted phone forms); 0/0 planted collisions; combined Waves 1–10 rebuild 489/489 with 0 new V15 and 0 cross-corpus V15 across 1,678 on-disk records. See [wave_report.md](../../Gemini20261208/wave_report.md) |
| **Wave 11** | `gemini_116` – `gemini_126` | 11 | 11 | XLong (1/batch) | Done 2026-12-08 on Fable (§6.6) | `Fable20261208/` | 11 / 11 | Completes all 33 xlong batches (33 cards). Written by Claude Fable 5.2 (`high`) because Neon's quota ran out; outputs `Fable20261208/gemini_NNN.json`. 883–1,236 words; one PII-free. All 11 first-pass, 0 retries. 5 C05 (5 values, two records), all invented other people's (a lawyer's phone and e-mail, three bank accounts in a statement), none the persona's; 2 V10 (5 real pieces each, a name or plate counted in two forms; `ac-seed-000761` normalizes its partial plate differently from the complete one, for the reviewer); 1 benign V20. 0 of 2 planted collisions kept, both `single` cards with only PHONE (no name). Joint Seed A + B check: 1,000 / 1,000, one new V15, the invented persona date of birth 14/9/1995 of `ac-seed-000725`, also invented by Neon for two other personas. One pack person's phone (`ac-seed-000989`, dev) is a fill test persona's own; an invented persona OTHER_ID (`ac-seed-000817`) and a real school name (`ac-seed-000989`) raise no line, for the reviewer. Launched with the MCP connectors on. See [wave_report.md](../../Fable20261208/wave_report.md#seed-b-wave-11-on-fable--gemini_116gemini_126-2026-12-08) |
| **Total** | **`gemini_001` – `gemini_126`** | **126** | **500** | **All Seed B cards** | **11 / 11** | `Gemini20261205/`, `Gemini20261206/`, `Gemini20261208/`; Wave 11 in `Fable20261208/` | **500 / 500** | 489 by Neon, 11 by Fable |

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

1. Build the corpus from the raw `.json` outputs, not by concatenating the per-batch `.jsonl` files, so that the final retry merges are what gets converted. `vipii.py convert` derives each record id from its card (`ac-seed-000001` becomes `vipii-seed-gemini-4-neon-seed-000001`), so ids are the same in the per-batch and combined files and do not repeat across batches; `validate` rejects a repeated id (`V21`). Merge the `records` arrays of the final `gemini_001.json`–`gemini_115.json` in batch order, convert once, then validate. The combined pass also catches cross-batch `V15` identifier collisions. Seed B Wave 11 was written by Fable (§6.6): merge its 11 outputs the same way (glob `'Fable*/gemini_[0-9][0-9][0-9].json'`, output `<last-fable>/gemini_fable_all.json`, count `11`) and convert them with `--model=claude-fable-5-2 --effort=high` and the same other flags. With `<last>` as the most recent `GeminiYYYYMMDD` folder:

   ```bash
   python3 -c '
   import glob, json, os, sys
   files = sorted(glob.glob(sys.argv[1]), key=os.path.basename)
   assert len(files) == int(sys.argv[3]) == len({os.path.basename(f) for f in files}), files
   recs = [r for f in files for r in json.load(open(f, encoding="utf-8"))["records"]]
   json.dump({"records": recs}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
   print(len(files), "batches,", len(recs), "records ->", sys.argv[2])' 'Gemini*/gemini_[0-9][0-9][0-9].json' <last>/gemini_all.json 115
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
| **Wave 8** | `fable_081` – `fable_091` | 11 | 22 | Long (2/batch) | Done 2026-12-07 | `Fable20261207/` | 22 / 22 | Completes the 43 long batches (86 cards) plus mixed `048`. First Seed A wave under prompt v3. All 22 first-pass, 0 retries. 5 C05 (3 values), all invented staff's, none the persona's (one an invented mailbox on a real carrier's domain, for the reviewer); no PACK, V10 or V20; 1 V23 on another person's phone, for the reviewer. 1 of 1 planted collision kept. Combined pass over `fable_001`–`fable_091`: 463 / 463, no new cross-batch V15; the invented date of birth 14/03/1979 is also used for two fill personas. Launched with the MCP connectors on. See [wave_report.md](../../Fable20261207/wave_report.md#seed-a-wave-8--fable_081fable_091-2026-12-07) |
| **Wave 9** | `fable_092` – `fable_104` | 13 | 13 | XLong (1/batch) | Done 2026-12-07 | `Fable20261207/` | 13 / 13 | First xlong wave (925–1,420 words; six PII-free). All 13 first-pass, 0 retries. 7 C05 (3 values), all phones of the persona's invented wife, son or colleague, none the persona's; no PACK, V16, V20 or V23; 2 V10 (medium density, a value counted in two forms; 5 and 4 real pieces). Invented persona dates of birth (3) and device IDs (an IMEI, a SIM serial) raise no line, for the reviewer. 3 of 3 planted collisions kept. Combined pass over `fable_001`–`fable_104`: 476 / 476, no new cross-batch V15; no structured value shared with any other track. Launched with the MCP connectors on. See [wave_report.md](../../Fable20261207/wave_report.md#seed-a-wave-9--fable_092fable_104-2026-12-07) |
| **Wave 10** | `fable_105` – `fable_116` | 12 | 12 | XLong (1/batch) | Done 2026-12-07 | `Fable20261207/` | 12 / 12 | 897–1,326 words; four PII-free. All 12 first-pass, 0 retries. 3 C05 (2 values), the e-mail of an invented HR head and the phone of the persona's invented mother, none the persona's; no PACK, V16, V20 or V23; 1 V10 (medium density, 4 real pieces, the name and the phone counted in several forms). `ac-seed-000680` writes ETHNICITY "Thái" where the pack says "Kinh", because the scenario and the pack note describe an ethnic-minority persona (prompt rule 5; no validator line), for the reviewer. One invented persona date of birth, 14/09/2007, is also the invented date of birth of a fill persona (`fable_fill_018`); two hotlines the model supplied for real banks (Vietcombank, VIB) raise no line. 1 of 2 planted collisions kept, none lost its word (the other card is `single` and does not require PERSON). Combined pass over `fable_001`–`fable_116`: 488 / 488, no new cross-batch V15; run again over `fable_001`–`fable_128` after Wave 11: 500 / 500. Launched with the MCP connectors on, while Wave 11 ran from another session. See [wave_report.md](../../Fable20261207/wave_report.md#seed-a-wave-10--fable_105fable_116-2026-12-07) |
| **Wave 11** | `fable_117` – `fable_128` | 12 | 12 | XLong (1/batch) | Done 2026-12-07 | `Fable20261207/` | 12 / 12 | Completes all 37 xlong batches (37 cards). Launched while Wave 10 was running from another session. 853–1,356 words; four PII-free. All 12 first-pass, 0 retries. 4 C05 (2 values), phones of an invented colleague and an invented store clerk, none the persona's; 1 PACK (landline of an invented notary office); no V16, V20 or V23; 1 V10 (medium density, 5 real pieces, two job titles each counted in two forms). One invented persona date of birth and two hotlines the model supplied for real companies (OCB, VinaPhone) raise no line, for the reviewer. 1 of 1 planted collision kept. Combined pass over `fable_001`–`fable_128`, with the Wave 10 files as they stood before that wave's wrap-up: 500 / 500, no new cross-batch V15; no structured value shared with any other track. Launched with the MCP connectors on. See [wave_report.md](../../Fable20261207/wave_report.md#seed-a-wave-11--fable_117fable_128-2026-12-07) |
| **Total** | **`fable_001` – `fable_128`** | **128** | **500** | **All Seed A cards** | **11 / 11** | — | **500 / 500** | |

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

### 6.6 Seed B Wave 11 on Fable

Seed B Wave 11 (`gemini_116`–`gemini_126`, 11 xlong cards: dev 5, test 4, test_ood 2) is written by Fable instead of Neon, because Neon's quota ran out (decided 2026-12-08). The batch files are unchanged. Fable runs them with the §6.3 agent under prompt v3, and §6.4 applies. The wave's status is in the §1 table.

- Outputs go to the Fable daily folder under the batch's own name: `FableYYYYMMDD/gemini_NNN.json`, `.jsonl` and `.notes.md`, and `retries/gemini_NNN_r<k>.json`.
- `wave_check.py` takes `--batches=gemini`: the folder picks the model and effort, the flag picks the batch files (and the plan, `dataset/seed`).

  ```bash
  python3 dataset/tools/wave_check.py preflight 116 126 FableYYYYMMDD --batches=gemini
  ```

  ```bash
  python3 dataset/tools/wave_check.py check FableYYYYMMDD 116 126 --batches=gemini
  ```

  ```bash
  python3 dataset/tools/wave_check.py merge FableYYYYMMDD <batch-number> <retry-round> --batches=gemini
  ```

- `convert` derives each id from the model and the card, so these records are `vipii-seed-claude-fable-5-2-seed-<card number>`; `provenance.batch_id` stays `gemini_NNN`. No Seed A card has these numbers.
- `fill_plan.py` lists the batches in `MOVED`. `release_units`, and so `topup`, counts them as Fable records. The fill plan, `partition.json` included, still lists them as Neon kept cards and is not rewritten.
- Release v0.1 becomes Fable 1,016, Neon 789 and Astra 400; the splits do not change. At review (guideline §11) Neon reviews these records, as it reviews every Fable record.

---

## 7. Joint Seed A + B Check

`validate` looks for a structured value shared by two personas (`V15`) only inside the file it is given, so a value one model invented that collides with a persona in the other half is invisible to §5 and §6.5. After both halves are complete:

```bash
cat <last-gemini>/gemini_all.jsonl <last-fable>/gemini_fable_all.jsonl <last-fable>/fable_all.jsonl > seed_all.jsonl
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
| Corpus review | The 41 Astra records, with the release (§10.7) | Pending |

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

Release v0.1 has 2,000 records from the seed and fill plans: Fable 800, Neon 800, Astra 400 (Fable 811 and Neon 789 since Seed B Wave 11 moved to Fable, §6.6), split dev 900 / test 800 / test_ood 300 by scenario (`dataset/GENERATION_GUIDELINE.md` §2 and §9). A Fable top-up of 205 records (§10.6) takes it to 2,205. The 960 records generated before the fill are kept. This section sends what is left.

| Step | Scope | Status |
|---|---|---|
| Kept Seed A and B cards | `fable_081`–`fable_128` (59 cards, Seed A Waves 8–11) and `gemini_105`–`gemini_126` (22 cards, Seed B Waves 10–11), unchanged, under prompt v3 | Seed A Waves 8 (22 / 22), 9 (13 / 13), 10 (12 / 12) and 11 (12 / 12) done 2026-12-07, which completes Seed A (500 / 500). Seed B Wave 10 (11 / 11) done 2026-12-08; Seed B Wave 11 (11 / 11) done 2026-12-08 on Fable (§6.6), which completes Seed B (500 / 500) |
| Fill plan | `python3 dataset/tools/fill_plan.py plan dataset/fill`: 300 Fable, 300 Neon and 359 Astra cards in 228 batches (`fable_fill_001`–`055`, `gemini_fill_001`–`053`, `astra_fill_001`–`120`); every floor met in `dataset/fill/coverage_report.md` | Done (2026-12-06) |
| Pilots | One fill batch per model per split (§10.3) | Done 2026-12-07: Astra 9/9, Fable 24/24, Neon 24/24 passed. [Astra report](../../Astra20261207/wave_report.md) · [Fable report](../../Fable20261207/wave_report.md) · [Neon report](../../Gemini20261207/wave_report.md) |
| Fill waves | Fable and Neon fill batches in 4 waves each of 11–13 batches (§10.4); Astra fill batches one agent at a time as §9.2, started first | Fable Waves F1 (66 / 66), F2 (104 / 104), F3 (50 / 50) and F4 (56 / 56), Neon Waves N1 (68 / 68), N2 (104 / 104), N3 (56 / 56) and N4 (48 / 48), and Astra 004–010 (21 / 21) done 2026-12-07. Astra 011–036 (78 / 78) done 2026-12-08. Astra 037–057 (63 / 63) done 2026-12-09. Astra 058–064 (21 / 21) done 2026-12-10. Astra 065–071 (21 / 21) done 2026-12-11. Astra 072–078 (21 / 21) done 2026-12-11. Astra 079–085 (21 / 21) done 2026-12-11. Astra 086–120 pending |
| Top-up | Replacements for cards that fail twice (about 20 test cards, once 80% of test is generated, §10.5), and a Fable top-up for the rare regex labels the fill will leave under their floors and for technical look-alikes (§10.6) | Top-up planned 2026-12-08: 205 Fable cards (145 rare-label, 60 technical PII-free) in 30 batches (`dataset/topup/`, `fable_topup_001`–`030`), added to the release, which grows to 2,205. Waves T1 (80 / 80), T2 (88 / 88) and T3 (37 / 37) done 2026-12-08, which completes the top-up (205 / 205). Replacements pending |
| Release | Review (guideline §11), then assembly and audits (§10.7) | Pending |

### 10.1 Before the first v3 wave

1. `dataset/seed/prompt_versions.json` has `current: v3`, and every batch generated before it is listed under `v1` or `v2`. A batch not listed is converted as v3, which includes the kept Seed A and B cards and every fill batch.
2. Render the prompts and rebuild the generators' copies of them:

   ```bash
   python3 dataset/tools/vipii.py build-prompts
   ```

   - Fable: rebuild `.claude/agents/fable-seed-generator.md` with the §6.3 command, then open a new session to launch from.
   - Neon: paste the new `seed_system_prompt.txt` into the `neon-seed-generator` SystemPrompt (§3).
   - Astra: give each new Codex agent the new rendered prompt (§9.2).
3. Run the Fable and Neon generator subagents from a session with the MCP connectors turned off: in Seed A Wave 1 each subagent received about 9,000 characters of their instructions. Astra's Codex agents do not need this.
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

Astra is the critical path. After `astra_fill_085`, 35 batches remain in three waves of 11–12, one five-hour window per wave. Start it first, following the Astra pacing below, and run the kept Seed A and B waves and the Fable and Neon fill waves beside it.

Order per model:

1. Fable: Seed A Waves 8–11 (§6.1), then the fill pilot wave, then fill Waves F1–F4. Neon: Seed B Waves 10–11 (§1), then its pilot wave, then Waves N1–N4. The kept cards may run beside the pilots; the fill waves wait until that model's pilots pass §10.3.
2. A wave is a contiguous range of fill batches, so `wave_check.py check <folder> <first> <last> --plan=dataset/fill` covers it in one command. Unlike the seed waves, a fill wave may mix short/medium batches (8 cards, 8 weight units) and long ones (2 cards, 6 units), because the two weigh about the same; each wave stays at 11–13 concurrent subagents and 70–104 weight units, within the seed's 63–104.
3. Fill batches are numbered pilots first, then dev, test and test_ood, each split's short/medium batches before its long ones. So the waves finish dev first and test_ood last.

#### Fable fill waves (55 batches / 300 cards)

| Wave | Batch Range | Batches | Cards | Units | Splits and regime | Status | Output Folder | Pass / Total | Notes |
|---|---|---:|---:|---:|---|---|---|---|---|
| **Pilot** | `fable_fill_001` – `fable_fill_003` | 3 | 24 | 24 | dev, test, test_ood; short/medium | Done 2026-12-07 | `Fable20261207/` | 24 / 24 | All 24 first-pass, 0 retries. §10.3 checks passed: 12 of 12 required secrets with the pack's value (no C06, V22); 17 of 17 look-alikes verbatim (C07 on 0 of 13 cards); V23 on 0 of 3 `ctx_kw: none` cards, 2 of 28 tier B spans `ctx: none`; 3 of 3 dual roles tagged. 1 C05, another person's phone; no PACK, V10 or V20. 1 of 1 planted collision kept. Launched with the MCP connectors on (§10.1 step 3 not met). See [wave_report.md](../../Fable20261207/wave_report.md) |
| **Wave F1** | `fable_fill_004` – `fable_fill_016` | 13 | 66 | 84 | dev; 8 short/medium (`011` has 1 card), 5 long (`016` has 1) | Done 2026-12-07 | `Fable20261207/` | 66 / 66 | Completes dev (74 cards with `001`). All 66 first-pass, 0 retries. 35 of 35 required secrets with the pack's value (no C06, V22); 53 of 53 look-alikes in the text (C07 on 0 of 37 cards; one lowercased on a `casing: lower` card); V23 on 0 of 15 `ctx_kw: none` cards, 46 of 95 tier B spans `ctx: none`; no pack with a dual role. 2 C05 (2 values, one record), both other people's; 1 PACK (an invented persona date of birth); 2 V16 (1 benign, 1 for the reviewer); 1 V10 (5 pieces with a value counted in two forms); no V20. 2 of 2 planted collisions kept. Combined pass over `fable_fill_001`–`016`: 90 / 90, no V15. Launched with the MCP connectors on, and before Seed A Waves 8–11. See [wave_report.md](../../Fable20261207/wave_report.md) |
| **Wave F2** | `fable_fill_017` – `fable_fill_029` | 13 | 104 | 104 | test; short/medium | Done 2026-12-07 | `Fable20261207/` | 104 / 104 | All 104 first-pass, 0 retries. 44 of 44 required secrets with the pack's value (no C06, V22); 89 of 89 look-alikes verbatim (C07 on 0 of 61 cards); V23 on 2 of 18 `ctx_kw: none` cards (a PHONE under "Liên hệ:", for the reviewer), 60 of 145 tier B spans `ctx: none`; 2 of 2 dual roles tagged. 5 C05 (4 values, two records), all invented tour members' passports, none the persona's; 13 PACK (4 invented persona dates of birth, one on five rows; 4 dates of the invented tour members; 1 invented staff ID of another person); 1 V10 (5 pieces with a value counted in two forms); no V16 or V20. 2 of 2 planted collisions kept. Combined pass over `fable_fill_001`–`029`: 194 / 194, with 2 new cross-batch V15, both invented dates of birth used for two people (14/03/1979, 23/09/1988). Launched with the MCP connectors on, and before Seed A Waves 8–11. See [wave_report.md](../../Fable20261207/wave_report.md) |
| **Wave F3** | `fable_fill_030` – `fable_fill_042` | 13 | 50 | 82 | test; 5 short/medium (`034` has 2 cards), 8 long | Done 2026-12-07 | `Fable20261207/` | 50 / 50 | All 50 first-pass, 0 retries. 13 of 13 required secrets with the pack's value, one OTP grouped with a space as the prompt allows (no C06, V22); 37 of 37 look-alikes verbatim (C07 on 0 of 26 cards); V23 on 1 of 11 `ctx_kw: none` cards (an invented HR officer's PHONE under "liên hệ", for the reviewer), 41 of 125 tier B spans `ctx: none`; 3 of 3 dual roles tagged. 4 C05 (4 values, three records), all invented staff e-mails or phones, none the persona's; two are invented mailboxes on a real bank's domain, for the reviewer; no PACK; 3 V10 (each 4–5 pieces with a name or value counted in two forms); 1 V16 for the reviewer; no V13 or V20, but `ac-fill-test-000037` has 637 words against the long limit of 600 (inside the validator's 15% tolerance). 2 of 3 planted collisions kept, none lost its word (the third card does not require PERSON). Combined pass over `fable_fill_001`–`042`: 244 / 244, no new V15. Launched with the MCP connectors on, and before Seed A Waves 8–11. See [wave_report.md](../../Fable20261207/wave_report.md) |
| **Wave F4** | `fable_fill_043` – `fable_fill_055` | 13 | 56 | 80 | test (`043`–`045`, long), test_ood (`046`–`055`: 6 short/medium, 4 long) | Done 2026-12-07 | `Fable20261207/` | 56 / 56 | Completes test (167 cards) and test_ood (59), and with them the Fable fill. All 56 first-pass, 0 retries. 10 of 10 required secrets with the pack's value (no C06, V22); 46 of 46 look-alikes verbatim (C07 on 0 of 30 cards); V23 on 0 of 10 `ctx_kw: none` cards, 47 of 122 tier B spans `ctx: none`; 1 of 1 dual role tagged; 8 of 8 `disclosed_example` cards have a `disclosed: false` span. 2 C05 (2 values, two records), both invented phones of other people, none the persona's; 4 PACK (2 invented persona dates of birth, 1 persona birth year alone, 1 invented patient code of another person); 5 V10 (each 4–5 pieces with a value counted in two forms); 1 benign V20; no V13, V16 or V23. 8 of 8 planted collisions kept. Combined pass over `fable_fill_001`–`055`: 300 / 300, with 1 new cross-batch V15, one person in two cards by plan (`p-00700`, persona of a test card and a pack row of a test_ood card). Launched with the MCP connectors on, and before Seed A Waves 8–11. See [wave_report.md](../../Fable20261207/wave_report.md#wave-f4--fable_fill_043fable_fill_055-2026-12-07) |
| **Total** | **`fable_fill_001` – `fable_fill_055`** | **55** | **300** | | | **5 / 5** | `Fable20261207/` | **300 / 300** | |

#### Neon fill waves (53 batches / 300 cards)

| Wave | Batch Range | Batches | Cards | Units | Splits and regime | Status | Output Folder | Pass / Total | Notes |
|---|---|---:|---:|---:|---|---|---|---|---|
| **Pilot** | `gemini_fill_001` – `gemini_fill_003` | 3 | 24 | 24 | dev, test, test_ood; short/medium | Done 2026-12-07 | `Gemini20261207/` | 24 / 24 | All 24 first-pass, 0 retries. §10.3 checks passed: 16/16 required secrets (18 mentions, all 6 kinds, 0 C06/V22); 19/19 confusables verbatim (0/12 C07); 0/7 V23 on `ctx_kw: none` cards (13/13 tier B spans `ctx: none`; 14/27 = 51.9% across pilot); 1/1 dual role (`NATIONAL_ID+TAX_CODE`) tagged. 0 C05/PACK/V15/V20; 1 benign `W:V10` (form double-count on `ac-fill-testood-000026`); 1/1 planted collision kept (`An / An Giang`). See [wave_report.md](../../Gemini20261207/wave_report.md) |
| **Wave N1** | `gemini_fill_004` – `gemini_fill_016` | 13 | 68 | 86 | dev; 8 short/medium (`011` has 3 cards), 5 long (`016` has 1) | Done 2026-12-07 | `Gemini20261207/` | 68 / 68 | Completes dev (76 cards with `001`). All 68 first-pass, 0 retries. 40/40 required secrets verbatim (47 mentions, all 6 kinds, 0 C06/V22); 50/50 confusables verbatim (0/33 C07); 0/10 V23 on `ctx_kw: none` cards (16/16 tier B spans `ctx: none`; 26/101 = 25.7% across wave); 3/3 dual roles tagged (`NATIONAL_ID+TAX_CODE` ×1, `NATIONAL_ID+SOCIAL_INSURANCE` ×2). 3 benign C05 + 4 benign PACK (extra people + 2 consistent invented persona DOBs), 1 benign V16, 1 benign V20; 0/0 planted collisions. Combined pass over `gemini_fill_001`–`016`: 92/92, 0 V15 within Neon fill, 0 invented-value V15 across 1,151-record corpus. Launched before Seed B Waves 10–11. See [wave_report.md](../../Gemini20261207/wave_report.md) |
| **Wave N2** | `gemini_fill_017` – `gemini_fill_029` | 13 | 104 | 104 | test; short/medium | Done 2026-12-07 | `Gemini20261207/` | 104 / 104 | All 104 first-pass, 0 retries. 46/46 required secrets verbatim (48 mentions, all 6 kinds, 0 C06/V22); 80/80 confusables in text (0/56 C07; 1 lowercased on a `casing: lower` card); V23 on 2/23 `ctx_kw: none` cards (both Tier A `PHONE` after "liên hệ", for the reviewer; 33/34 tier B spans `ctx: none`; 42/122 = 34.4% across wave); 9/9 dual roles tagged (`NATIONAL_ID+TAX_CODE` ×7, `NATIONAL_ID+SOCIAL_INSURANCE` ×2); 3/3 `disclosed_example` cards satisfied. 1 benign C05 + 3 benign PACK (extra person phone, internal officer IP, 2 consistent invented persona DOBs), 4 benign V10 (form double-counts), 1 benign V20; 3/3 planted collisions kept. Combined pass over `gemini_fill_001`–`029`: 196/196 (1 plan-assigned `OTHER_PEOPLE` V15 within Neon fill), 0 invented unique-ID V15 across 1,486-record corpus (1 benign invented calendar DOB collision `2005-09-14`). Launched before Seed B Waves 10–11. See [wave_report.md](../../Gemini20261207/wave_report.md#wave-n2-gemini_fill_017--gemini_fill_029-prompt-v3) |
| **Wave N3** | `gemini_fill_030` – `gemini_fill_042` | 13 | 56 | 88 | test; 5 short/medium, 8 long | Done 2026-12-07 | `Gemini20261207/` | 56 / 56 | All 56 first-pass, 0 retries. 11/11 required secrets verbatim (17 mentions across all 4 requested kinds, 0 C06/V22); 46/46 confusables exact-case verbatim (0/31 C07); 0/8 V23 on `ctx_kw: none` cards (10/15 tier B spans `ctx: none`, 5 `weak`, 0 `strong`; 15/64 = 23.4% across wave); 5/5 dual roles tagged (`NATIONAL_ID+TAX_CODE` ×3, `NATIONAL_ID+SOCIAL_INSURANCE` ×1, `BANK_ACCOUNT+PHONE` ×1); 1/1 `disclosed_example` card satisfied. 8 benign C05 (all extra people) + 1 benign PACK (consistent invented persona DOB), 1 benign plan-assigned V15 (`p-01927` in `OTHER_PEOPLE`), 3 benign V20; 4/4 planted collisions kept. Combined pass over `gemini_fill_001`–`042`: 252/252 (4 plan-assigned V15 within `001`–`042`), 0 invented unique-ID V15 across 1,612-record corpus (1 benign invented calendar DOB collision `1995-09-14`). Launched before Seed B Waves 10–11. See [wave_report.md](../../Gemini20261207/wave_report.md#wave-n3-gemini_fill_030--gemini_fill_042-prompt-v3) |
| **Wave N4** | `gemini_fill_043` – `gemini_fill_053` | 11 | 48 | 70 | test (`043`–`045`, long), test_ood (`046`–`053`: 5 short/medium, 3 long) | Done 2026-12-07 | `Gemini20261207/` | 48 / 48 | Completes test_ood (51 cards with `003`) and the final 5 long test cards. All 48 first-pass, 0 retries. 6/6 required secrets verbatim (5 required kinds, 0 C06/V22); 35/35 confusables verbatim (0/23 C07); 0/7 V23 on `ctx_kw: none` cards (6/6 tier B spans `ctx: none`; 10/45 = 22.2% across wave); 3/3 dual roles tagged (`NATIONAL_ID+TAX_CODE` ×2, `NATIONAL_ID+SOCIAL_INSURANCE` ×1); 1/1 `disclosed_example` card satisfied; 5/5 `owner=org` spans verbatim. 0 C05/PACK/V10/V23; 2 benign V16, 1 benign V20; 3/3 applicable planted collisions kept (3/4 total, 1 `no name` on `single` card `ac-fill-testood-000062`). Combined rebuild over `gemini_fill_043`–`053` (48/48) and all 53 on-disk Neon fill batches (300/300) passes with 0 Wave N4 V15 within Neon fill and 0 invented-value V15 across the 1,612-record corpus. Launched before Seed B Waves 10–11. See [wave_report.md](../../Gemini20261207/wave_report.md#wave-n4-gemini_fill_043--gemini_fill_053-prompt-v3) |
| **Total** | **`gemini_fill_001` – `gemini_fill_053`** | **53** | **300** | | | **5 / 5** | `Gemini20261207/` | **300 / 300** | |

#### Astra fill batches (120 batches / 359 cards)

From Wave 13, each Astra wave runs with `dataset/tools/astra_wave.py` as [ASTRA_RUNBOOK.md](ASTRA_RUNBOOK.md) describes, from the launch prompt `Launch Astra fill wave <N>. Follow dataset/seed/ASTRA_RUNBOOK.md.` The runbook fixes the steps and the checks, so the orchestrating session no longer rebuilds them from earlier reports and scripts in `/tmp`.

Astra runs one fresh Codex agent per batch (§9.2), in batch order. Waves 4 and 5 ran six batches, Waves 6–14 seven, and Waves 15–17 run 11–12 (resized 2026-12-11). Check each finished wave with `wave_check.py check AstraYYYYMMDD <first> <last> --plan=dataset/fill`.

For the fill, these rules replace §9's five-batch waves and 30% reserve. Keep a 10% reserve: a batch or retry starts only if the balance minus its allowance stays at or above it. The allowance is 12 points, raised to the largest drop among the seven batches before. Fill Waves 1–12 used 4–13 points per batch. Since `astra_wave.py` (Waves 13–14), a batch uses 3–5 points, because the orchestrating session is much smaller. A wave is therefore sized to one window: `preflight` estimates a batch at the mean drop of the 14 batches before it, rounded up (5 points after Wave 14). A wave of 12 then needs an opening balance of about 77%: 11 batches at 5 points, plus the allowance and the reserve. A wave that does not fit waits for the reset. If a wave still runs out of balance, it stops and is relaunched in the next window. As in §9, record the balance and reset time before generation and after validation for each batch.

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
| **Wave 13** | `astra_fill_072` – `astra_fill_078` | 7 | 21 | test | Done 2026-12-11. [Wave 13 report](../../Astra20261211/wave_report.md#astra-fill-wave-13) | 21 / 21 | All records passed on the first attempt without warnings, with added values in batches 072 and 077 flagged for human review. |
| **Wave 14** | `astra_fill_079` – `astra_fill_085` | 7 | 21 | test | Done 2026-12-11. [Wave 14 report](../../Astra20261211/wave_report.md#astra-fill-wave-14) | 21 / 21 | All records passed on the first attempt without warnings, and one bank account also appeared in a Gemini test record. |
| **Wave 15** | `astra_fill_086` – `astra_fill_097` | 12 | 36 | test | Pending | — |  |
| **Wave 16** | `astra_fill_098` – `astra_fill_109` | 12 | 35 | test (`098`–`101`), test_ood (`102`–`109`) | Pending | — | Completes test |
| **Wave 17** | `astra_fill_110` – `astra_fill_120` | 11 | 33 | test_ood | Pending | — | Completes test_ood |
| **Total** | **`astra_fill_001` – `astra_fill_120`** | **120** | **359** | | **14 / 17** | **255 / 359** | |

*Update these tables at the end of every wave or Astra stretch, as for the seed.*

### 10.5 Retries

Two retry rounds with the same agent, as §4. A card that still fails gets one run with a fresh agent; if it fails again, it is replaced from the top-up plan so that every cell stays exact. Record every replacement in `wave_report.md`.

### 10.6 Top-up (Fable)

Release v0.1 grows by a Fable top-up of 205 cards (decided 2026-12-08), to 2,205 records. The top-up adds to the release rather than replacing records. It has two parts:

- **145 rare-label cards.** The fill plan turned span needs into cards at the seed records' yields, 1.4–2.2 spans per required label. The fill records yield less: Fable 1.12–1.52, Neon 1.04–1.59, Astra about 1.14. At 2,000 records, twelve split–label cells would stay under their guideline §12 floors: dev IP_ADDRESS, LICENSE_PLATE and SOCIAL_INSURANCE; test CARD_NUMBER, IP_ADDRESS, DRIVER_LICENSE, LICENSE_PLATE, TAX_CODE and SOCIAL_INSURANCE; test_ood IP_ADDRESS, TAX_CODE and SOCIAL_INSURANCE.
- **60 technical PII-free cards.** None of the 352 log, JSON, code and table records generated by 2026-12-08 held a UUID, a hash or a Unix timestamp, so the set could not show a regex misfiring on machine-written text. Each of these cards is in a log, JSON or table format (code on test_ood) and carries three look-alikes that machines write and that have a regex label's shape:
  - a Unix time in seconds (ten digits, shaped like SOCIAL_INSURANCE)
  - a Unix time in milliseconds (thirteen digits that pass the Luhn check, shaped like CARD_NUMBER)
  - a four-part version or build number (a valid IPv4 address, shaped like IP_ADDRESS)
  - a numeric job or request ID (passes the citizen ID structure, shaped like NATIONAL_ID)

  Each card also carries a UUID, trace ID, commit hash or request ID as its `ref_id`. The kinds are the existing `non_dob_date`, `product_code` and `ref_id`, so the prompt is unchanged, and C07 checks the shapes. They also lift the PII-free share of test from 19% to 23%.

Fable writes the top-up because it has passed every fill card first time.

| Split | Rare-label cards | Technical cards | Batches | Fable records | Split total | PII-free |
|---|---:|---:|---|---:|---:|---:|
| dev | 44 | 12 | `fable_topup_001`–`008` | 360 + 56 = 416 | 956 | 29% |
| test | 87 | 36 | `fable_topup_009`–`025` | 320 + 123 = 443 | 923 | 23% |
| test_ood | 14 | 12 | `fable_topup_026`–`030` | 120 + 26 = 146 | 326 | 22% |
| **Total** | **145** | **60** | **30** | **1,005** | **2,205** | **25%** |

The plan is in `dataset/topup/`: cards, packs, personas, assignments, batches and [`coverage_report.md`](../topup/coverage_report.md), which shows every target met. Test becomes 48% Fable. The plan was written with:

```bash
python3 dataset/tools/fill_plan.py topup --write
```

How `fill_plan.py topup` builds the plan:

- It counts the records on disk and estimates each card not yet generated at its model's yield on its fill records.
- The target is the floor times 1.15, as in the fill plan; `--margin=` changes it.
- Each shortfall becomes Fable label slots at Fable's own yield, and the fill sampler deals them out with Fable as the only model.
- Every rare-label card is a PII card, short or medium, with at most two rare labels. The cards follow the fill rules: `ctx_kw: none` on 35% of test cards with a tier B label and 30% elsewhere, confusables on about 40%, and a held-out value on every test_ood card.
- The technical cards (`TECH_CARDS`: dev 12, test 36, test_ood 12) take the log, JSON and table formats in turn. On test_ood they take code or the insurance domain.
- Eight held scenarios were added to `assets/scenarios_fill.json` for the top-up, marked `topup`:
  - `sc-fill-075`–`078`, where the scenarios for CARD_NUMBER, DRIVER_LICENSE and SOCIAL_INSURANCE were full
  - `sc-fill-079`–`082`, PII-free system logs, where the held log scenarios were full

  The fill plan leaves them out, and `fill_plan.py plan` still rebuilds `dataset/fill/` byte for byte.

Without `--write`, the command counts the top-up plan as pending Fable cards and prints what is still short. Run it again as the Astra waves land: the estimate rests on Astra's yield over only 101 required labels so far. If a cell falls short, plan a second top-up then. Four label cells sit exactly at their target, which is still 15% above the floor: dev PASSPORT (69), test HEALTH_INSURANCE and LICENSE_PLATE (92), and test_ood PASSPORT (23). Dev `pin` also sits exactly at its target (29), and that depends on the Astra cards that require it.

Run the top-up as Fable fill waves (§10.4, §6.3 launch protocol), with `--plan=dataset/topup`. It needs no pilot: the cards are fill cards under prompt v3, which the fill pilots already passed. A record written by hand for a technical card (`ac-topup-test-000088`) converted and validated with no issues, and the converter gave its three look-alikes the shapes CARD_NUMBER, IP_ADDRESS and NATIONAL_ID. Outputs go to the daily folder as `FableYYYYMMDD/fable_topup_NNN.json`. Within a split the sampler puts up to 8 cards on one scenario, and a batch takes one card per scenario, so a few batches are short. At the §10.3 review, check that the technical look-alikes read as machine output (a `ts` or `version` field, not prose) and that none is tagged as PII.

```bash
python3 dataset/tools/wave_check.py preflight 1 11 FableYYYYMMDD --plan=dataset/topup
```

```bash
python3 dataset/tools/wave_check.py check FableYYYYMMDD 1 11 --plan=dataset/topup
```

| Wave | Batch Range | Batches | Cards | Units | Splits | Status | Output Folder | Pass / Total | Notes |
|---|---|---:|---:|---:|---|---|---|---|---|
| **Wave T1** | `fable_topup_001` – `fable_topup_011` | 11 | 80 | 80 | dev (`001`–`008`: 12 technical in `006`–`008`; `007` has 7 cards, `008` has 1), test (`009`–`011`) | Done 2026-12-08 | `Fable20261208/` | 80 / 80 | Completes the top-up's dev (56 cards). 78 first-pass, 2 retries (`fable_topup_001` r1: V18 on a plate split over two columns under one ref for every row; `fable_topup_007` r1: V12, a `table_csv` card written as a paragraph plus a semicolon-delimited table). 13 of 13 required secrets with the pack's value, one OTP grouped with a space (no C06, V22); 66 of 66 look-alikes verbatim (C07 on 0 of 42 cards); V23 on 0 of 19 `ctx_kw: none` cards, 77 of 208 spans with a context level `ctx: none`; 8 of 8 dual roles tagged; 4 of 4 `disclosed_example` cards have a `disclosed: false` span. Technical cards: 12 of 12 have no PII span, all 36 look-alikes and 12 `ref_id` values are `NEG:` spans in machine fields. 4 C05 (4 values, three records), all invented e-mails or an ID of other people, none the persona's; 7 PACK (4 invented persona dates of birth, 2 persona birth years alone, 1 invented IP of another person); 4 V10 (each 5 pieces with a value counted in two forms); 1 V16 for the reviewer; no V13, V20 or V23. 2 of 3 planted collisions kept, none lost its word. Combined pass over `fable_topup_001`–`011`: 80 / 80, with 1 cross-batch V15 by plan: Callum Mitchell is in the pack of a dev card (`ac-topup-dev-000044`) and a test card (`ac-topup-test-000020`). Two more pack people of dev cards are in held records of other tracks (`ac-fill-testood-000146`, Fable `ac-seed-000040`); for whoever decides whether an identifier may repeat across splits. Launched with the MCP connectors on. See [wave_report.md](../../Fable20261208/wave_report.md) |
| **Wave T2** | `fable_topup_012` – `fable_topup_022` | 11 | 88 | 88 | test (63 rare-label cards; 25 technical: 2 in `019`, 7 in `020`, all of `021` and `022`) | Done 2026-12-08 | `Fable20261208/` | 88 / 88 | Completes the top-up's 87 rare-label test cards. All 88 first-pass, 0 retries. 20 of 20 required secrets with the pack's value (no C06, V22); 100 of 100 look-alikes in the text (C07 on 0 of 50 cards; three lowercased on `casing: lower` cards); V23 on 0 of 23 `ctx_kw: none` cards, 63 of 188 spans with a context level `ctx: none`; 10 of 10 dual roles tagged; 1 of 1 `disclosed_example` card has a `disclosed: false` span (the prompt's own example number, for the reviewer). Technical cards: 25 of 25 have no PII span, all 75 look-alikes and 25 `ref_id` values are `NEG:` spans; two log records on `code_switch: none` cards write them in Vietnamese sentences, not fields, for the reviewer. 1 C05, an invented travel companion's passport, not the persona's; 3 PACK (invented codes of other people in a JSON list and a table); 4 V10 (three with 5 pieces and a value counted in two forms; `ac-topup-test-000026` overlapping pattern not found); 1 V16 for the reviewer; 1 benign V20; no V13 or V23. 3 invented persona dates of birth and 1 birth year alone raise no line. 1 of 1 planted collision kept. Combined pass over `fable_topup_001`–`022`: 168 / 168, with 1 new cross-batch V15 by plan: Châu Lan Huế is the persona of a T1 test card (`ac-topup-test-000010`) and in the pack of `ac-topup-test-000038`. One persona's card number (`ac-topup-test-000049`) is also in a dev record of Seed A (`ac-seed-000810`); for whoever decides whether an identifier may repeat across splits. Launched with the MCP connectors on. See [wave_report.md](../../Fable20261208/wave_report.md#wave-t2--fable_topup_012fable_topup_022-2026-12-08) |
| **Wave T3** | `fable_topup_023` – `fable_topup_030` | 8 | 37 | 37 | test (`023`–`025`: 6, 3 and 2 cards, all technical), test_ood (`026`–`030`: 8, 8, 6, 3 and 1 cards, 12 technical) | Done 2026-12-08 | `Fable20261208/` | 37 / 37 | Completes the top-up's 36 technical test cards and its test_ood (26 cards), and with them the top-up. All 37 first-pass, 0 retries. 4 of 4 required secrets with the pack's value (no C06, V22); one secret no card asks for, an invented API key in `ac-topup-testood-000021`, for the reviewer; 74 of 74 look-alikes verbatim (C07 on 0 of 28 cards); V23 on 0 of 4 `ctx_kw: none` PII cards, 14 of 48 spans with a context level `ctx: none`; 3 of 3 dual roles tagged; 5 of 5 `disclosed_example` cards have a `disclosed: false` span. Technical cards: 23 of 23 have no disclosed PII span (four code cards carry only the format examples their cards ask for), all 69 look-alikes and 23 `ref_id` values are `NEG:` spans; three records write a job ID or a Unix time in a phrase, not a field, for the reviewer. No C05 or PACK; 1 V10 (5 pieces, two values each counted in two forms); no V13, V16, V20 or V23. 1 invented persona date of birth (14/09/1987) raises no line. No planted collision in this wave. Combined pass over `fable_topup_001`–`030`: 205 / 205, with 1 new cross-batch V15 by plan: Phạm Minh Vỹ is the persona of a T2 test card (`ac-topup-test-000052`) and in the pack of `ac-topup-testood-000006`. Two personas' phones (`ac-topup-testood-000012`, `000014`) are also in dev records of Seed B and Seed A (`ac-seed-000249`, `ac-seed-000990`); for whoever decides whether an identifier may repeat across splits. `fill_plan.py topup` run again with the top-up on disk: every cell is projected at or above its floor, and 12 cells are 0.2–2.9 spans under the 15% target (14 Fable cards if a second top-up is wanted). Launched with the MCP connectors on. See [wave_report.md](../../Fable20261208/wave_report.md#wave-t3--fable_topup_023fable_topup_030-2026-12-08) |
| **Total** | **`fable_topup_001` – `fable_topup_030`** | **30** | **205** | | | **3 / 3** | `Fable20261208/` | **205 / 205** | |

The replacement top-up for cards that fail twice (§10.5) is separate.

### 10.7 Release

Review every record (guideline §11), then build release v0.1 from the raw `.json` outputs, not from the per-batch `.jsonl` files: reconvert each track with the current converter, set every record's split from `dataset/fill/partition.json` and, for the top-up, `dataset/topup/assignments.json`, validate the combined file, deduplicate, prove that dev shares no scenario with test or test_ood, and check the floors of guideline §12. The assembly script is still to be written; it refuses outputs of the retired Astra batches. Then rebuild the robustness variants from the release file (`variants.py glue variants/glue.jsonl --from=<release file>`, guideline §12), so that they carry the reviewed text and labels.
