# vipii_synthetic

A synthetic, span-annotated Vietnamese PII dataset for the Layer 1 PII redactor of the vAIGW AI gateway. Release v0.1 is 2,205 records for developing and evaluating the rule-based (regex) redactor; every other label is annotated too, so a token classifier can be trained later. The records imitate gateway traffic: chat prompts, tickets, emails, SMS/Zalo, JSON, CSV, logs, forms, code, OCR dumps and model outputs. Every person and value in them is fictional.

Deterministic generators produce the identifiers: CCCD, tax codes, phones, bank and card numbers, plates, BHXH/BHYT numbers, and addresses from before and after the 2025 reform. Models write the text around those values and tag them inline. A converter checks the tags against the value pack and turns them into character-offset spans with `form`, `disclosed`, `owner` and a derived legal tier. The text varies along 11 axes: format, domain, register, diacritics, casing, number format, context keywords, code-switching, density, length and address era. PII-free records and annotated look-alikes, such as hotlines, order IDs, prices and numbers shaped like an identifier, are included so that over-redaction can be scored. Secrets (OTPs, PINs, card security codes, passwords, API keys) are tagged in a family of their own, separate from PII.

## Pipeline

| Stage | What | Status |
|---|---|---|
| 0 Assets | Persona bank, scenario bank, value generators, axis-card sampler | Done |
| 1 Seed | 1,000 cards: Seed A on Claude Fable 5.2, Seed B on Gemini 4 Neon (its Wave 11, 11 cards, on Fable after Neon's quota ran out); Seed C on GPT-6.2 Astra (`astra_001`–`012`, the rest retired) | Seed A 500/500, Seed B 500/500 (489 Neon, 11 Fable in [Fable20261208](Fable20261208/wave_report.md#seed-b-wave-11-on-fable--gemini_116gemini_126-2026-12-08)), Seed C 41 |
| 1b Fill | 959 new cards that take release v0.1 to 2,000 records: Fable 800, Neon 800, Astra 400 in all (Fable 811, Neon 789 with Seed B Wave 11 on Fable), with the rare regex labels upsampled | 855/959 records passed automated validation. Astra contributed 9 in the [pilot](Astra20261207/wave_report.md), 6 in [dev batches 004–005](Astra20261207/wave_report.md#dev-batches-004005), 15 in [fill wave 3](Astra20261207/wave_report.md#astra-fill-wave-3), 18 in [fill wave 4](Astra20261208/wave_report.md), 18 in [fill wave 5](Astra20261208/wave_report.md#astra-fill-wave-5), 21 in [fill wave 6](Astra20261208/wave_report.md#astra-fill-wave-6), 21 in [fill wave 7](Astra20261208/wave_report.md#astra-fill-wave-7), 21 in [fill wave 8](Astra20261209/wave_report.md), 21 in [fill wave 9](Astra20261209/wave_report.md#astra-fill-wave-9), 21 in [fill wave 10](Astra20261209/wave_report.md#astra-fill-wave-10), 21 in [fill wave 11](Astra20261210/wave_report.md), 21 in [fill wave 12](Astra20261211/wave_report.md), 21 in [fill wave 13](Astra20261211/wave_report.md#astra-fill-wave-13) and 21 in [fill wave 14](Astra20261211/wave_report.md#astra-fill-wave-14). The remaining batches contributed 24 in the [Fable pilot](Fable20261207/wave_report.md), 66 in [Fable Wave F1](Fable20261207/wave_report.md#wave-f1--fable_fill_004fable_fill_016-2026-12-07), 104 in [Fable Wave F2](Fable20261207/wave_report.md#wave-f2--fable_fill_017fable_fill_029-2026-12-07), 50 in [Fable Wave F3](Fable20261207/wave_report.md#wave-f3--fable_fill_030fable_fill_042-2026-12-07) and 56 in [Fable Wave F4](Fable20261207/wave_report.md#wave-f4--fable_fill_043fable_fill_055-2026-12-07), 24 in the [Neon pilot](Gemini20261207/wave_report.md), 68 in [Neon Wave N1](Gemini20261207/wave_report.md#wave-n1-gemini_fill_004--gemini_fill_016-prompt-v3), 104 in [Neon Wave N2](Gemini20261207/wave_report.md#wave-n2-gemini_fill_017--gemini_fill_029-prompt-v3), 56 in [Neon Wave N3](Gemini20261207/wave_report.md#wave-n3-gemini_fill_030--gemini_fill_042-prompt-v3) and 48 in [Neon Wave N4](Gemini20261207/wave_report.md#wave-n4-gemini_fill_043--gemini_fill_053-prompt-v3) |
| 1c Top-up | 205 Fable cards, which take release v0.1 to 2,205: 145 for the rare regex labels the fill leaves under their release floors, and 60 PII-free logs, JSON and tables with machine-made look-alikes (Unix times, version numbers, job IDs, UUIDs, hashes) ([WAVE_PLAN §10.6](dataset/seed/WAVE_PLAN.md)) | Planned 2026-12-08 in `dataset/topup/`; 205/205 generated and passed automated validation (Waves T1–T3, 2026-12-08) |
| 2 Bulk | 50–100K records from Opus 5.5 (hard axes) and Sonnet 5.5 (volume) via the Batches API | Deferred |
| 3 Review | Validators, cross-model review, human review of every test and OOD record | Not started |
| 4 Gold | About 1K human-written, double-annotated texts | Not started |
| 5 Release | v0.1: dev 956 / test 923 / test_ood 326, isolated by scenario, audits, a dataset card | Not started |

Progress on 2026-12-06: Seed A has 441/500 records passing, Seed B 478/500 and Seed C 41 (its plan is retired after `astra_012`). [dataset/seed/WAVE_PLAN.md](dataset/seed/WAVE_PLAN.md) holds the live tables and the fill runbook (§10).

## Layout

| Path | Contents |
|---|---|
| [dataset/GENERATION_GUIDELINE.md](dataset/GENERATION_GUIDELINE.md) | **The operating manual**: formats, taxonomy, stages, splits, validators |
| `dataset/prompts/` | Label guide and system prompts for the seed, bulk and review stages. `rendered/*.txt` holds the versions you send |
| `dataset/schema/` | Generator output schema, stored record schema, the taxonomy of 34 labels with their Layer 1 scope, and format rules |
| `variants/` | Robustness variants made by `dataset/tools/variants.py`: copies of release records with identifiers glued to their keywords, scored as their own slice ([guideline §12](dataset/GENERATION_GUIDELINE.md#robustness-variants)) |
| `dataset/assets/` | Names, gazetteer, occupations, scenarios (frozen bank plus `scenarios_fill.json`), sampling targets |
| `dataset/tools/` | `vipii.py` (render prompts, convert, validate), `assets.py` (Stage 0), `astra_plan.py`, `fill_plan.py` (Stages 1b and 1c), `wave_check.py`, `variants.py` (robustness variants), `astra_wave.py` (Astra fill waves, [runbook](dataset/seed/ASTRA_RUNBOOK.md)) |
| `dataset/seed/` | Frozen seed plan: cards, personas, value packs, assignments, ready-to-send batches. See [its README](dataset/seed/README.md) |
| `dataset/fill/` | The fill plan and `partition.json`, which puts every scenario on one side of the split |
| `dataset/topup/` | The Fable top-up plan: 205 cards in `fable_topup_001`–`030`, with its coverage report |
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
