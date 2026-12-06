# vipii_synthetic

A synthetic, span-annotated Vietnamese PII dataset for the Layer 1 PII redactor of the vAIGW AI gateway. It will later train a token classifier as well. The records imitate gateway traffic: chat prompts, tickets, emails, SMS/Zalo, JSON, CSV, logs, forms, code, OCR dumps and model outputs. Every person and value in them is fictional.

Deterministic generators produce the identifiers: CCCD, tax codes, phones, bank and card numbers, plates, BHXH/BHYT numbers, and addresses from before and after the 2025 reform. Models write the text around those values and tag them inline. A converter checks the tags against the value pack and turns them into character-offset spans with `form`, `disclosed`, `owner` and a derived legal tier. The text varies along 11 axes: format, domain, register, diacritics, casing, number format, context keywords, code-switching, density, length and address era. PII-free records and annotated look-alikes, such as hotlines, order IDs and prices, are included so that over-redaction can be scored.

## Pipeline

| Stage | What | Status |
|---|---|---|
| 0 Assets | Persona bank, scenario bank, value generators, axis-card sampler | Done |
| 1 Seed | 1,000 cards: Seed A on Claude Fable 5.2, Seed B on Gemini 4 Neon. A 500-card Seed C supplement on GPT-6.2 Astra. Every record is human-reviewed | In progress |
| 2 Bulk | 50–100K records from Opus 5.5 (hard axes) and Sonnet 5.5 (volume) via the Batches API | Not started |
| 3 Review | Validators, cross-model review, a human sample | Not started |
| 4 Gold | About 1K human-written, double-annotated texts | Not started |
| 5 Release | Persona- and scenario-isolated splits, an OOD holdout, audits, a dataset card | Not started |

Seed progress on 2026-12-06: Seed A has 441/500 records passing, Seed B 478/500 and Seed C 41/500. [dataset/seed/WAVE_PLAN.md](dataset/seed/WAVE_PLAN.md) holds the live tables.

## Layout

| Path | Contents |
|---|---|
| [dataset/GENERATION_GUIDELINE.md](dataset/GENERATION_GUIDELINE.md) | **The operating manual**: formats, taxonomy, stages, splits, validators |
| `dataset/prompts/` | Label guide and system prompts for the seed, bulk and review stages. `rendered/*.txt` holds the versions you send |
| `dataset/schema/` | Generator output schema, stored record schema, the taxonomy of 34 labels, and format rules |
| `dataset/assets/` | Names, gazetteer, occupations, scenarios, sampling targets |
| `dataset/tools/` | `vipii.py` (render prompts, convert, validate), `assets.py` (Stage 0), `astra_plan.py`, `wave_check.py` |
| `dataset/seed/` | Frozen seed plan: cards, personas, value packs, assignments, ready-to-send batches. See [its README](dataset/seed/README.md) |
| `dataset/examples/` | Eight hand-written worked examples |
| `Fable*/`, `Gemini*/`, `Astra*/` | Seed outputs, one folder per model per day: raw `*.json`, converted `*.jsonl`, `retries/`, `wave_report.md` |
| `.claude/agents/` | The `fable-seed-generator` subagent used for Seed A |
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

Do not run `assets.py seed-plan`. The seed batches are frozen, and that command overwrites all of them.
