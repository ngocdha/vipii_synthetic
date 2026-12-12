# vipii_synthetic

A synthetic, span-annotated Vietnamese PII dataset for the Layer 1 PII redactor of the vAIGW AI gateway. Release v0.1 is 2,276 records for developing and evaluating the rule-based (regex) redactor; every other label is annotated too, so a token classifier can be trained later. The records imitate gateway traffic: chat prompts, tickets, emails, SMS/Zalo, JSON, CSV, logs, forms, code, OCR dumps and model outputs. Every person and value in them is fictional.

Deterministic generators produce the identifiers: CCCD, tax codes, phones, bank and card numbers, plates, BHXH/BHYT numbers, and addresses from before and after the 2025 reform. Models write the text around those values and tag them inline. A converter checks the tags against the value pack and turns them into character-offset spans with `form`, `disclosed`, `owner` and a derived legal tier. The text varies along 11 axes: format, domain, register, diacritics, casing, number format, context keywords, code-switching, density, length and address era. PII-free records and annotated look-alikes, such as hotlines, order IDs, prices and numbers shaped like an identifier, are included so that over-redaction can be scored. Secrets (OTPs, PINs, card security codes, passwords, API keys) are tagged in a family of their own, separate from PII.

## Pipeline

| Stage | What | Status |
|---|---|---|
| 0 Assets | Persona bank, scenario bank, value generators, axis-card sampler | Done |
| 1 Seed | 1,000 cards: Seed A on Claude Fable 5.2, Seed B on Gemini 4 Neon (its Wave 11, 11 cards, on Fable after Neon's quota ran out); Seed C on GPT-6.2 Astra (`astra_001`–`012`, the rest retired) | Done: Seed A 500/500, Seed B 500/500 (489 Neon, 11 Fable), Seed C 41 |
| 1b Fill | 959 new cards (Fable 300, Neon 300, Astra 359) that take the release to 2,000 records, with the rare regex labels upsampled | 959/959. Fable 300/300 and Neon 300/300 done 2026-12-07. Astra 359/359 done 2026-12-12 (waves 1–16, through `astra_fill_120`). Per-wave results in [WAVE_PLAN §10.4](dataset/seed/WAVE_PLAN.md#104-order-and-pace) |
| 1c Top-up | 205 Fable cards that take the release to 2,205: 145 for the rare regex labels the fill leaves under their floors, and 60 PII-free logs, JSON and tables with machine-made look-alikes (Unix times, version numbers, job IDs, UUIDs, hashes) | Done 2026-12-08: 205/205 (Waves T1–T3, [report](Fable20261208/wave_report.md)) |
| 1d Second top-up | 71 GPT-6.3 Astra cards that take the release to 2,276: 57 PII-free cards with look-alikes shaped like a health insurance number, a tax code or a licence plate (the thinnest in test), and 14 test cards with keyword-free card numbers and IP addresses ([WAVE_PLAN §10.6](dataset/seed/WAVE_PLAN.md#106-top-ups-fable-then-astra)) | Done 2026-12-12: 71/71 (Waves L1 and L2, `astra_topup2_001`–`025`) |
| 2 Bulk | 50–100K records from Opus 5.5 (hard axes) and Sonnet 5.5 (volume) via the Batches API | Deferred |
| 3 Review | Validators on every record, then a check of every disagreement between the redactor and the labels on test and test_ood, and a live leak check ([guideline §11](dataset/GENERATION_GUIDELINE.md#11-stage-3-review)) | Validators: every wave. Disagreement review and leak check: not started (they need the redactor) |
| 4 Gold | About 1K human-written, double-annotated texts | Not started |
| 5 Release | v0.1: dev 975 / test 975 / test_ood 326, isolated by scenario, audits, a dataset card | Not started; the assembly script is not written yet ([WAVE_PLAN §10.7](dataset/seed/WAVE_PLAN.md#107-release)) |

## Layout

| Path | Contents |
|---|---|
| [dataset/GENERATION_GUIDELINE.md](dataset/GENERATION_GUIDELINE.md) | **The operating manual**: formats, taxonomy, stages, splits, validators, review |
| `dataset/prompts/` | Label guide, `axis_card_template.md` (card, persona and pack shapes) and the system prompts for seed and fill, bulk (deferred) and cross-model review (not run in v0.1); `retag_prompt.md` is the Astra blind re-tag's instructions. `rendered/*.txt` holds the versions you send |
| `dataset/schema/` | Generator output schema, stored record schema, the taxonomy of 34 labels with their Layer 1 scope, and format rules |
| `dataset/assets/` | Names, gazetteer, occupations, scenarios (frozen bank plus `scenarios_fill.json`), sampling targets. `personas.jsonl`, the persona bank, is git-ignored and rebuilt by `assets.py personas` |
| `dataset/tools/` | `vipii.py` (render prompts, convert, validate), `assets.py` (Stage 0), `fill_plan.py` (fill and both top-up plans), `wave_check.py` (check, merge and retry batches), `astra_wave.py` (Astra fill and second top-up waves), `retag.py` (blind re-tag of test and test_ood by a family that did not write the record), `variants.py` (robustness variants), `astra_plan.py` (Seed C plan, retired) |
| `dataset/seed/` | Frozen seed plan: cards, personas, value packs, assignments, ready-to-send batches ([its README](dataset/seed/README.md)); `astra/` holds the Seed C plan, of which only `astra_001`–`012` ran. [WAVE_PLAN.md](dataset/seed/WAVE_PLAN.md) records how every wave ran, with the progress tables; [ASTRA_RUNBOOK.md](dataset/seed/ASTRA_RUNBOOK.md) has the steps for an Astra fill wave |
| `dataset/fill/` | The fill plan and `partition.json`, which puts every scenario on one side of the split |
| `dataset/topup/` | The Fable top-up plan: 205 cards in `fable_topup_001`–`030`, with its coverage report |
| `dataset/topup2/` | The second top-up plan: 71 GPT-6.3 Astra cards in `astra_topup2_001`–`025`, with its coverage report |
| `dataset/examples/` | Ten hand-written worked examples |
| `variants/` | Robustness variants made by `dataset/tools/variants.py`: copies of release records with identifiers glued to their keywords, scored as their own slice ([guideline §12](dataset/GENERATION_GUIDELINE.md#robustness-variants)) |
| `Fable*/`, `Gemini*/`, `Astra*/` | Generation outputs (seed, fill, top-up), one folder per model per day: raw `*.json`, converted `*.jsonl`, reviewer notes `*.notes.md`, `retries/`, `wave_report.md`. `Fable20261208/` also holds Seed B Wave 11 (`gemini_116`–`126`), written by Fable |
| `.claude/agents/` | The `fable-seed-generator` subagent that wrote every Fable batch (Seed A, Seed B Wave 11, fill, top-up) |
| `research/` | [Requirements and evaluation design](research/synthetic-vi-pii-dataset-requirements.md) with the background literature, and two reports on human review that guideline §11 builds on: [the full process](research/human-review-process.md) and [the bare minimum](research/human-review-bare-minimum.md), with their notes in `research/notes/` |
| `dataset/review/` | Review work: `retag_<tagger>/<run>/` holds a blind re-tag run's plan, the tagger's responses with per-batch metadata, flags (`flags.md` for the reviewer), verdicts and report; `label_fixes.jsonl` holds the confirmed label fixes |
| `.astra_runs/` | Git-ignored logs, quota readings and session ids from `astra_wave.py` and `retag.py`, and each re-tag run's working files (batch messages, raw answers, comparison cache), which `retag.py` rebuilds when missing |

## Quick start

Run these from the repository root. The tools use the Python 3 standard library only.

Build the persona bank locally. It is git-ignored:

```bash
python3 dataset/tools/assets.py personas --n=2000 --seed=1
```

Re-render the prompts and run the self-tests after you edit a prompt or the label guide:

```bash
python3 dataset/tools/vipii.py build-prompts && python3 dataset/tools/vipii.py selftest
```

Convert and validate one seed batch:

```bash
python3 dataset/tools/vipii.py convert out/fable_001.json dataset/seed/cards.json out/fable_001.jsonl --stage=seed --model=claude-fable-5-2 --effort=high --packs=dataset/seed/packs.json --assignments=dataset/seed/assignments.json --prompt_versions=dataset/seed/prompt_versions.json
```

```bash
python3 dataset/tools/vipii.py validate out/fable_001.jsonl dataset/seed/personas.json
```

The blind re-tag runs in steps, on runs named `<tagger>/<run>`: `retag.py plan` (`--skip=<tagger>/<run>` leaves out records an earlier run covered), then `run` for Astra or `launch` and `collect` for Fable's subagents, then `diff` and `report`; a person records a verdict on each open flag in `flags.md` (`verdict`), and `fixes` writes the confirmed label errors to `dataset/review/label_fixes.jsonl`. See the tool's docstring and guideline §11.

Do not run `assets.py seed-plan`. The seed batches are frozen, and that command overwrites all of them. `fill_plan.py plan` refuses to write into a directory that exists.
