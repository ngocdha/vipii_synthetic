# vipii_synthetic

A synthetic, span-annotated Vietnamese PII dataset for the Layer 1 PII redactor of the vAIGW AI gateway. Release v0.1 is 2,000 records for developing and evaluating the rule-based (regex) redactor; every other label is annotated too, so a token classifier can be trained later. The records imitate gateway traffic: chat prompts, tickets, emails, SMS/Zalo, JSON, CSV, logs, forms, code, OCR dumps and model outputs. Every person and value in them is fictional.

Deterministic generators produce the identifiers: CCCD, tax codes, phones, bank and card numbers, plates, BHXH/BHYT numbers, and addresses from before and after the 2025 reform. Models write the text around those values and tag them inline. A converter checks the tags against the value pack and turns them into character-offset spans with `form`, `disclosed`, `owner` and a derived legal tier. The text varies along 11 axes: format, domain, register, diacritics, casing, number format, context keywords, code-switching, density, length and address era. PII-free records and annotated look-alikes, such as hotlines, order IDs, prices and numbers shaped like an identifier, are included so that over-redaction can be scored. Secrets (OTPs, PINs, card security codes, passwords, API keys) are tagged in a family of their own, separate from PII.

## Pipeline

| Stage | What | Status |
|---|---|---|
| 0 Assets | Persona bank, scenario bank, value generators, axis-card sampler | Done |
| 1 Seed | 1,000 cards: Seed A on Claude Fable 5.2, Seed B on Gemini 4 Neon; Seed C on GPT-6.2 Astra (`astra_001`–`012`, the rest retired) | 960 records; 81 cards to send |
| 1b Fill | 959 new cards that take release v0.1 to 2,000 records: Fable 800, Neon 800, Astra 400 in all, with the rare regex labels upsampled | Planned (`dataset/fill/`, 228 batches); not generated |
| 2 Bulk | 50–100K records from Opus 5.5 (hard axes) and Sonnet 5.5 (volume) via the Batches API | Deferred |
| 3 Review | Validators, cross-model review, human review of every test and OOD record | Not started |
| 4 Gold | About 1K human-written, double-annotated texts | Not started |
| 5 Release | v0.1: dev 900 / test 800 / test_ood 300, isolated by scenario, audits, a dataset card | Not started |

Progress on 2026-12-06: Seed A has 441/500 records passing, Seed B 478/500 and Seed C 41 (its plan is retired after `astra_012`). [dataset/seed/WAVE_PLAN.md](dataset/seed/WAVE_PLAN.md) holds the live tables and the fill runbook (§10).

## Layout

| Path | Contents |
|---|---|
| [dataset/GENERATION_GUIDELINE.md](dataset/GENERATION_GUIDELINE.md) | **The operating manual**: formats, taxonomy, stages, splits, validators |
| `dataset/prompts/` | Label guide and system prompts for the seed, bulk and review stages. `rendered/*.txt` holds the versions you send |
| `dataset/schema/` | Generator output schema, stored record schema, the taxonomy of 34 labels with their Layer 1 scope, and format rules |
| `dataset/assets/` | Names, gazetteer, occupations, scenarios (frozen bank plus `scenarios_fill.json`), sampling targets |
| `dataset/tools/` | `vipii.py` (render prompts, convert, validate), `assets.py` (Stage 0), `astra_plan.py`, `fill_plan.py` (Stage 1b), `wave_check.py`, `astra_wave.py` (Astra fill waves, [runbook](dataset/seed/ASTRA_RUNBOOK.md)) |
| `dataset/seed/` | Frozen seed plan: cards, personas, value packs, assignments, ready-to-send batches. See [its README](dataset/seed/README.md) |
| `dataset/fill/` | The fill plan and `partition.json`, which puts every scenario on one side of the split |
| `dataset/examples/` | Ten hand-written worked examples |
| `Fable*/`, `Gemini*/`, `Astra*/` | Seed outputs, one folder per model per day: raw `*.json`, converted `*.jsonl`, `retries/`, `wave_report.md` |
| `.claude/agents/` | The `fable-seed-generator` subagent used for Seed A and the Fable fill |
| [research/](research/synthetic-vi-pii-dataset-requirements.md) | Background literature and evaluation design |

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

Do not run `assets.py seed-plan`. The seed batches are frozen, and that command overwrites all of them. `fill_plan.py plan` refuses to write into a directory that exists.
