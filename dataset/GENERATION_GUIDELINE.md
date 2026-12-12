# Synthetic Vietnamese PII dataset: generation guideline

Operating manual for generating, validating and releasing the synthetic Vietnamese PII dataset: what
to generate, with which model, in what format, and what must pass before a record enters the dataset.
Background literature, evaluation design and source references live in
[synthetic-vi-pii-dataset-requirements.md](../research/synthetic-vi-pii-dataset-requirements.md); the
research behind the review plan (§11) is in [human-review-process.md](../research/human-review-process.md)
and [human-review-bare-minimum.md](../research/human-review-bare-minimum.md).

| File | Use |
|---|---|
| `GENERATION_GUIDELINE.md` | This manual |
| `prompts/label_guide.md` | Single source for tag syntax, labels and axis definitions; included in every prompt |
| `prompts/seed_system_prompt.md` | Seed and fill stage system prompt (Fable, Gemini Neon, Astra) |
| `prompts/bulk_system_prompt.md` | Bulk stage system prompt (Opus, Sonnet; the bulk stage is deferred) |
| `prompts/review_prompt.md` | Cross-model review system prompt; not run in v0.1 (§11) |
| `prompts/rendered/*.txt` | The three prompts with the label guide inlined. These are what you send |
| `prompts/axis_card_template.md` | Card, persona, value pack shapes; user message layout; sampling targets |
| `schema/generation_output.schema.json` | What a generator returns. Safe for Claude structured outputs |
| `schema/record.schema.json` | The stored record |
| `schema/taxonomy.md` | 34 labels with legal tier, Layer 1 scope, validators, verification status, the 2025 legal changes |
| `schema/formats.json` | Province codes, phone prefixes, regexes, sample values, context keywords, secret formats. Loaded by the tool |
| `tools/vipii.py` | Renders prompts, generates valid tax codes and card numbers, converts model output to records, runs the validators |
| `tools/assets.py` | Stage 0: builds the persona bank, samples axis cards, builds value packs and request messages |
| `tools/fill_plan.py` | Stage 1b: the scenario partition, the fill plan that takes the release to 2,000 records, the Fable top-up that takes it to 2,205, and the Astra second top-up of look-alikes that takes it to 2,276 |
| `tools/wave_check.py` | Checks, merges and retries generated batches of the seed, Astra, fill and top-up plans |
| `tools/astra_wave.py` | Runs the Astra fill and second top-up waves: quota gate, generation, review notes, retries, corpus checks (`seed/ASTRA_RUNBOOK.md`) |
| `tools/astra_plan.py` | Built the Seed C plan in `seed/astra/`, retired after `astra_012` |
| `tools/variants.py` | Builds and checks the robustness variants (§12) |
| `assets/names.json`, `gazetteer.json`, `occupations.json` | Raw material for personas: names with frequencies, 60 areas in all 34 provinces with streets and wards before and after the 2025 reform, jobs and employers |
| `assets/personas.jsonl` | Generated locally by `assets.py personas` (git-ignored): 2,000 people in about 960 households, each with a valid, stable set of identifiers that fits their age |
| `assets/scenarios.json` | The scenario bank: 462 one-line situations, 42 per domain, each tagged with formats, labels, look-alikes and participant roles. Frozen |
| `assets/scenarios_fill.json` | New scenarios for the fill plan, each bound to one side, and an overlay of secret kinds and labels on existing scenarios. Eight marked `topup` serve only the top-up |
| `assets/sampling.json` | Target shares, constraints, label quotas, holdouts, seed-plan floors, request sizes. The source of truth for sampling |
| `seed/` | The seed plan: 1,000 cards with personas and packs, and 254 ready-to-send user messages. See `seed/README.md`. Frozen |
| `seed/WAVE_PLAN.md` | How every seed, fill and top-up wave was run, with the progress tables; `seed/ASTRA_RUNBOOK.md` holds the steps for an Astra fill wave |
| `seed/astra/` | The Seed C plan for Astra; only `astra_001`–`012` ran |
| `topup/` | The Fable top-up: 145 cards for the rare regex labels the fill leaves under their floors and 60 technical PII-free cards, with packs, batches and a coverage report |
| `topup2/` | The Astra second top-up: 57 PII-free cards with look-alikes and 14 keyword-free PII cards, with packs, batches and a coverage report |
| `fill/` | The fill plan: cards, packs, batches and `partition.json`, which fixes every scenario's side |
| `examples/worked_examples.*` | Ten hand-written records that pass `vipii.py selftest` |
| `../variants/` | Robustness variants of release records (§12) |

Commands in this manual run from the repository root. After editing `label_guide.md` or a prompt, run:

```bash
python3 dataset/tools/vipii.py build-prompts
```

```bash
python3 dataset/tools/vipii.py selftest
```

After editing anything under `assets/` or `tools/assets.py`, run:

```bash
python3 dataset/tools/assets.py selftest
```

## 1. Goals and non-goals

Goal of release v0.1: 2,276 span-annotated Vietnamese records for developing and evaluating the
rule-based Layer 1 PII redactor of the AI gateway. Layer 1 covers the labels a regex can decide, by
format alone (tier A) or with a nearby keyword (tier B), as listed in `schema/taxonomy.md`. Every other
label is annotated all the same, so that rule precision can be scored and a token classifier trained
later. The text should look like gateway traffic: prompts, pasted documents, tickets, JSON, logs, and
model outputs (`llm_output`, about 8%).

Secrets (one-time codes, PINs, card security codes and expiry dates, passwords, API keys) are not PII.
They are tagged in a family of their own so the gateway's secret rules can be scored on the same text.

Non-goals: prompt-injection text (Layer 2), a corpus large enough to train a classifier (the bulk
stage, deferred), and real personal data of any kind. Every person and value is fictional.

## 2. Pipeline

```
Stage 0  Assets    persona bank, value generators, scenario bank, axis sampler
Stage 1  Seed      Fable + Gemini Neon (1,000 cards planned), Astra astra_001-012
Stage 1b Fill      959 new cards that take the release to 2,000 records
Stage 1c Top-up    205 Fable cards for the rare regex labels and technical look-alikes: 2,205 records
Stage 1d Top-up 2  71 GPT-6.3 Astra cards for look-alikes and keyword-free values: 2,276 records
Stage 2  Bulk      deferred: Opus (hard axes) + Sonnet (volume), Batches API, for classifier training
Stage 3  Review    validators, disagreement review against the redactor, live leak check
Stage 4  Gold      ~1K human-written texts, double annotated, never model-written
Stage 5  Release   v0.1: 2,276 records split by scenario, audits, dataset card
```

Release v0.1 has 2,276 records:

| | dev | test | test_ood | Total |
|---|---|---|---|---|
| Claude Fable 5.2 | 421 | 447 | 148 | 1,016 |
| Gemini 4 Neon | 355 | 316 | 118 | 789 |
| GPT-6.2 Astra | 180 | 113 | 3 | 296 |
| GPT-6.3 Astra | 19 | 99 | 57 | 175 |
| **Total** | **975** | **975** | **326** | **2,276** |

All 960 records generated by 2026-12-06 are kept (Fable 441, Neon 478, Astra 41), and so are the 81
Seed A and B cards then unsent, all since generated. The fill plan (§7) supplies the rest: 300 Fable, 300 Neon and
359 Astra cards. The dev/test cut of existing records is set by `fill/partition.json` (§9), and the
fill plan makes each cell exact. The plan dealt 800 records to each of Fable and Neon; Seed B Wave 11
(`gemini_116`–`gemini_126`: dev 5, test 4, test_ood 2) is written by Fable because Neon's quota ran out
(decided 2026-12-08). That gives 2,000 records: dev 900, test 800, test_ood 300, with Fable at 811.

A Fable top-up of 205 cards (§7) adds dev 56, test 123 and test_ood 26 (decided 2026-12-08). A GPT-6.3
Astra second top-up of 71 cards (§7) adds dev 19 and test 52, which gives the table above (decided
2026-12-12).

| Stage | Model | Why |
|---|---|---|
| Seed A, fill, top-up | Claude Fable 5.2 (`claude-fable-5-2`, effort `high`) | Best adherence on the hardest cards |
| Seed B, fill | Gemini 4 Neon (`gemini-4-neon`, effort `xhigh`); Seed B Wave 11 (11 cards) by Fable 5.2 | A second model family at matching capability, so the seed style is not one model's style |
| Seed C and fill | GPT-6.2 Astra (`gpt-6.2-astra`, effort `xhigh`); fill batches `astra_fill_086`–`120` (104 cards) by GPT-6.3 Astra (`gpt-6.3-astra`, effort `high`), switched 2026-12-12 | A third model family: 400 records, from `astra_001`–`012` and the fill plan |
| Bulk, hard axes (deferred) | Claude Opus 5.5 (`claude-opus-5-5`) | Teencode, heavy code-switching, long documents, non-complete forms, code, OCR, logs |
| Bulk, volume (deferred) | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | Everything else |
| Review | People, against the redactor (§11) | No model review in v0.1; if §11 adds it back, a blind re-tag by the two families that did not write the record |
| Gold | Native speakers | Not generated |

## 3. Design decisions

1. **Values come from generators, text comes from models.** Every identifier of the persona, of the
   employer and of the other people a scene needs is produced by a deterministic generator, bundled
   into a value pack, and placed verbatim by the model. In bulk the converter rejects any phone, ID,
   tax code, account, card, passport, licence, plate, insurance number or e-mail address that is not
   in the pack (check C05). In the seed stage the same check only warns: a model may invent values
   for people the pack does not cover, except tax codes and card numbers, whose check digits models
   get wrong; spare ones are supplied with every seed request. The persona gets no identifier
   beyond the pack in either stage, and a value within two characters of a pack value is
   rejected as that value written wrongly.
2. **Models annotate inline, the pipeline computes offsets.** A model returns `tagged_text` with
   `⟦LABEL|surface⟧` tags around PII, `⟦NEG:kind|surface⟧` around look-alikes and
   `⟦SECRET:kind|surface⟧` around secrets. The converter strips
   the tags, which gives the final text and exact character offsets. Nothing is counted or located
   after the fact.
3. **Annotation is flat.** Spans never nest or overlap. A value with two roles (a bank account that is
   a phone number, a citizen ID used as a tax code) is one span with `alt_labels`.
4. **Every record carries its axis card.** The sampler chooses the card, not the model, so coverage is
   controlled and evaluation can slice. A text that contradicts its card is rejected, not relabeled.
5. **Personas give coherence, scenarios give variety.** A persona fixes who the record is about. A
   one-line scenario fixes the situation. These models reject or ignore sampling parameters such as
   temperature, so all diversity has to come from the inputs: cards, personas, scenarios, exemplars.
6. **Look-alikes are annotated too.** About a quarter of records contain no PII, and look-alikes
   (hotlines, amounts, reference numbers, non-birth dates, place names, names used as ordinary words)
   are tagged so over-redaction can be scored on them. Look-alikes with an identifier's shape (a
   12-digit transaction number that passes the citizen ID check, a 16-digit order number) carry
   `confusable_with`, the regex labels they could be mistaken for.
7. **Three attributes mark the hard cases.** `form` (complete, partial, masked, obfuscated, split),
   `disclosed` (false for documentation examples and sample data), `owner` (org for a company's tax
   code, address, phone line). Evaluation can treat undisclosed and org-owned spans as optional.
8. **Tier is derived.** The legal tier comes from the table in `schema/taxonomy.md`. Models never set
   it. So is each span's `ctx` (strong, weak or none): whether a keyword for its label stands next to
   it, which lets recall be reported for values a rule must find without a keyword.
9. **Secrets are their own family.** They are neither PII nor look-alikes, and they are stored in a
   record's `secrets`, never in `spans`. Old outputs tagged `⟦NEG:otp|…⟧` convert to `SECRET:otp`.

## 4. The two formats

What a generator returns (`schema/generation_output.schema.json`):

```json
{"records": [{
  "axis_card_id": "ex-C",
  "persona_id": "p-exC",
  "tagged_text": "ib mk nha, cccd duoi 4 so la ⟦NATIONAL_ID#a|7731⟧, sn ⟦DATE_OF_BIRTH|15/8/02⟧, ten ⟦PERSON|le hoang phuc⟧",
  "attrs": [{"ref": "a", "form": "partial", "disclosed": true, "owner": "person", "normalized": "079202617731"}],
  "persona": null
}]}
```

What is stored (`schema/record.schema.json`), produced by `vipii.py convert`:

```json
{
  "id": "vipii-seed-handwritten-ex-c",
  "text": "ib mk nha, cccd duoi 4 so la 7731, sn 15/8/02, ten le hoang phuc",
  "lang": "vi",
  "axes": {"fmt": "sms_zalo", "domain": "ecommerce", "register": "teencode_heavy", "diacritics": "none",
           "casing": "lower", "num_fmt": "plain", "ctx_kw": "teencode", "code_switch": "none",
           "density": "medium", "length": "short", "address_era": "na"},
  "spans": [
    {"start": 29, "end": 33, "text": "7731", "label": "NATIONAL_ID", "group": "a", "form": "partial",
     "disclosed": true, "normalized": "079202617731", "tier": "basic", "ctx": "strong"},
    {"start": 38, "end": 45, "text": "15/8/02", "label": "DATE_OF_BIRTH", "form": "complete",
     "disclosed": true, "normalized": "2002-08-15", "tier": "basic", "ctx": "strong"},
    {"start": 51, "end": 64, "text": "le hoang phuc", "label": "PERSON", "form": "complete",
     "disclosed": true, "tier": "basic"}
  ],
  "negatives": [],
  "secrets": [],
  "has_pii": true,
  "persona_id": "p-exC",
  "provenance": {"stage": "seed", "model": "handwritten", "prompt_version": "v1",
                 "axis_card_id": "ex-C", "value_pack_id": null, "batch_id": null},
  "review": {"status": "pending"},
  "split": null
}
```

Offsets are Unicode code points into the NFC-normalized text, end exclusive. That is what Python string
indexing gives. A consumer working in UTF-16 (JavaScript, Java) or bytes must convert. Token-level BIO
tags for classifier training are an export from this file, never a second source of truth.

The converter fills in `normalized` for complete values (E.164 phone, digits-only identifiers, ISO
dates). The model supplies it only for partial, masked, obfuscated and split values, where the full
value is not in the text. The converter also sets `ctx` on spans of the regex labels, from the keyword
lists and window in `formats.json` (`ctx_keywords`); a look-alike's `confusable_with`; and the
`secrets` array, each entry with `start`, `end`, `text` and `kind`.

## 5. Taxonomy

34 labels, defined for models in `prompts/label_guide.md` and for the pipeline in `schema/taxonomy.md`.

Structured: NATIONAL_ID, OLD_NATIONAL_ID, PASSPORT, TAX_CODE, PHONE, EMAIL, BANK_ACCOUNT, CARD_NUMBER,
LICENSE_PLATE, SOCIAL_INSURANCE, HEALTH_INSURANCE, DRIVER_LICENSE, IP_ADDRESS, DEVICE_ID,
DATE_OF_BIRTH, OTHER_ID.

Free text: PERSON, ADDRESS, USERNAME, AGE, GENDER, NATIONALITY, MARITAL_STATUS, ORGANIZATION, JOB_TITLE.

Sensitive under Decree 356/2025 Article 4: ETHNICITY, RELIGION, POLITICAL_VIEW, HEALTH,
SEXUAL_ORIENTATION, CRIMINAL_RECORD, FINANCIAL_INFO, LOCATION, BIOMETRIC. BANK_ACCOUNT and CARD_NUMBER
also carry the sensitive tier.

Layer 1 scope (`schema/taxonomy.md`): tier A, decided by format alone, is NATIONAL_ID, PHONE, EMAIL,
CARD_NUMBER and IP_ADDRESS. Tier B, format plus keyword, is BANK_ACCOUNT, DATE_OF_BIRTH, PASSPORT,
DRIVER_LICENSE, LICENSE_PLATE, TAX_CODE, SOCIAL_INSURANCE, HEALTH_INSURANCE and OLD_NATIONAL_ID.
Everything else is left to a classifier. Secret kinds: otp, pin, cvv, card_expiry, password, api_key.

Key tagging rules:

- Tag by what a value is, not whose it is. A company's tax code or office address gets the normal label
  with `owner: org`. Hotlines and the provider's name are look-alikes.
- Titles and keywords stay outside the tag: `anh ⟦PERSON|An⟧`, `SĐT: ⟦PHONE|…⟧`.
- Everyone named is a PERSON, not only the persona.
- A city or hometown without street or ward is not ADDRESS and not LOCATION.
- A 12-digit number after "MST" is `NATIONAL_ID+TAX_CODE`. A 10-digit one is TAX_CODE. A 12-digit
  number given as the social insurance number is `NATIONAL_ID+SOCIAL_INSURANCE` (since August 2025).
- Secrets are `⟦SECRET:kind|…⟧`, every mention, the value alone.
- Requests and category mentions ("cho em xin số điện thoại", "số đó") are not tagged. Placeholders
  such as `09xxxxxxxx` and `[SĐT]` are `NEG:placeholder`.

## 6. Stage 0: assets, axis cards and sampling

Everything a request contains besides the system prompt is built by `tools/assets.py` from the files
in `assets/`. Shapes, target shares and constraints are documented in `prompts/axis_card_template.md`;
field meanings are in the label guide.

| Asset | What it guarantees |
|---|---|
| Persona bank | 2,000 people. Every identifier passes the validator that later judges the records. The citizen ID agrees with gender, birth year and province, the phone with the carrier. No identifier is shared |
| Households | The bank is built household by household: single adults, couples, same-sex partners, families with children, families with a grandparent at home, single parents, an adult with one or both elderly parents. Relatives are linked both ways and share a split. Spouses, partners and minors share the address, and a child carries the father's family name |
| Card numbers | Every adult has a domestic Napas card and an international one (Visa, Mastercard or JCB issuer range). A scenario about a credit card gets the international number; otherwise a quarter of card packs do, set by `intl_card_share` |
| Foreigners | 40 people are foreigners living in Vietnam, eight nationalities in every split: a passport name and number, a local phone and bank account, no citizen documents. Scenarios whose role is tagged with a nationality get one |
| Children | About 270 people are under 15 and 80 are 15 to 17. A child has a personal ID number, date of birth and insurance numbers, and no phone, e-mail, account, card or tax code. Every minor has a parent in the bank |
| Collision names | Each name-collision scenario (a customer named Hà in Hà Nội) has a matching person of the right gender and age in every split |
| Scenario bank | 462 situations, 42 per domain, 10 of those without personal data. Each lists the formats it suits, its labels in order of importance, its look-alike kinds, a planted name collision where it has one, and a `role`: the gender and age range of the persona and the further people the scene needs |
| Axis sampler | Cards follow the target shares, respect the compatibility rules, and take their required labels from the scenario. Remaining budget goes to value pairs that have not appeared |
| Value packs | Canonical values for exactly the labels a card requires, plus the employer's block for document-like cards and the further people the scenario's role or the format calls for. A spouse, child, parent or sibling comes from the persona's own household |

Rules the sampler and the picker enforce, beyond the constraints listed in the template file:

- A card requires only labels its scenario contains, or labels its format carries by nature: an
  e-mail address in an e-mail, ticket, form or user table, a login or IP address in a log
  (`fmt_labels` in `assets/sampling.json`).
- A number format other than `plain` is only asked for when the card has an identifier people write
  in groups of digits (phone, IDs, tax code, account, card, insurance number, licence).
- The persona fits the scenario's `role` tag: gender always, age in all but about 1% of train cards
  and up to 4% in the small splits. When nobody with a collision name is inside the age range, the nearest in age is taken,
  and never a minor in an adult's place. Occupation and employer are shown to the model only when
  the card requires them.
- When the role names a relative, a persona who has that relative is preferred, and the relative goes
  into the pack. Where no household fits, an unrelated person of fitting gender and age stands in.
- A minor's pack always includes a parent, who carries the identifiers the minor lacks.
- Marital status and religion follow the scenario where it implies them (a divorce means married, a
  pagoda means Buddhist); otherwise they are the persona's own.
- A collision scenario always gets a persona with the colliding name.
- Personas and scenarios never cross splits. Held-out axis values appear only in OOD cards.

The persona bank is not in git. Rebuild it with:

```bash
python3 dataset/tools/assets.py personas --n=2000 --seed=1
```

The rebuild is deterministic and must match the SHA-256 in section 15. The bank is frozen: records
point at its persona ids, so it is never regenerated with other settings.

The seed plan in `seed/` is frozen as well. It was built with `assets.py seed-plan --seed=7` from the
code and assets of 2026-12-05, both models have answered its batch files, and the Astra plan is built
from them. Do not run `seed-plan` in this repository: the current code writes a different plan and
replaces the 254 batch files in the `dataset/seed/` beside the script, whatever the working
directory. Try sampler changes on a copy of `dataset/`. The Astra plan in `seed/astra/` is frozen too;
its batches `astra_013`–`astra_248` were never sent and are retired. `fill_plan.py plan` refuses to
write into a directory that exists, so the fill plan cannot be overwritten either.

Routing and weights:

- Route to Opus: `register: teencode_heavy`, `code_switch: heavy`, `length: long` or `xlong`,
  `density: overlapping`, any non-complete form target, and `fmt` in code, ocr, log.
- The target shares are coverage weights, not measured traffic. Replace the `fmt`, `domain` and
  `register` rows in `assets/sampling.json` when gateway statistics exist.

Known limits of the assets are listed in section 15.

## 7. Stage 1: seed

Seed A and B are complete: Seed A 500/500 on Fable, and Seed B 500/500, of which Wave 11
(`gemini_116`–`gemini_126`, 11 cards) was written by Fable after Neon's quota ran out
(`seed/WAVE_PLAN.md` §6.6). Seed C planned 500 Astra records; `astra_001`–`astra_012` gave 41, and
the rest of its plan is retired in favour of the fill. See [the wave plan](seed/WAVE_PLAN.md).

The original plan in `seed/` covers every axis value at least 20 times, every
label in at least 25 cards, every non-complete form at least 35 times, all 1,492 compatible value pairs
at least once, a PII-free card for every format (24.8% PII-free overall), and 199 planted name
collisions. 32 cards have a persona under 18 and 16 a foreign one. `seed/coverage_report.md` shows the
full breakdown. Seed records are release records, split by scenario like the rest (§9). The release
review is in §11.

Per batch, which is one file in `seed/batches/`:

1. Send `prompts/rendered/seed_system_prompt.txt` as the system prompt and the batch file, unchanged,
   as the user message. `fable_001`–`fable_128` go to Claude Fable 5.2 (`high` effort),
   `gemini_001`–`gemini_126` go to Gemini 4 Neon (`xhigh` effort). If the API
   offers schema-constrained JSON, give it `generation_output.schema.json`. Every seed batch ran in a
   subagent (`seed/WAVE_PLAN.md`).
2. Convert and validate:

   ```bash
   python3 dataset/tools/vipii.py convert out/fable_001.json dataset/seed/cards.json out/fable_001.jsonl --stage=seed --model=claude-fable-5-2 --effort=high --packs=dataset/seed/packs.json --assignments=dataset/seed/assignments.json --prompt_versions=dataset/seed/prompt_versions.json
   ```

   ```bash
   python3 dataset/tools/vipii.py validate out/fable_001.jsonl dataset/seed/personas.json
   ```

3. Read the C05 warnings. Each says whether the pack has no value of that label or has another one.
   An invented value for a person the pack does not cover is expected. An extra identifier for the
   persona is a defect: regenerate the record. A pack value written with different digits never
   reaches this step, because `convert` rejects it.
4. Regenerate records with fatal issues; do not hand-edit text or record files. Label fixes go into
   `dataset/review/label_fixes.jsonl` (§11 step 4).
5. Review follows §11; the per-record human review first planned here is dropped.

Each card belongs to a pool, recorded in `seed/assignments.json` and, for Seed C,
`seed/astra/assignments.json`. The pools did not keep scenarios apart (47 of 54 Fable `seed_test`
records share a scenario with an exemplar record), so release v0.1 ignores them and splits every
record by scenario instead (§9).

### Fill (Stage 1b)

`tools/fill_plan.py` plans the 959 cards that take the release to 2,000 records:

```bash
python3 dataset/tools/fill_plan.py partition
```

```bash
python3 dataset/tools/fill_plan.py plan dataset/fill
```

The first prints the scenario partition and the room each label has on each side, and writes nothing.
The second writes `dataset/fill/`: `partition.json`, cards, packs, personas, assignments, batches and a
coverage report. It refuses a directory that exists. It plans:

- Per model and split, exactly the cards that make the §2 cells.
- Scenarios from the frozen bank on their side, and 74 new ones in `assets/scenarios_fill.json` (32
  dev, 42 held; 70 of them used), whose overlay adds rare labels to 16 frozen scenarios and secret
  kinds to 21. At most 8 cards per scenario, earlier records included.
- Labels by shortfall against the §12 floors, so the nine rare regex labels are upsampled: in dev and
  test every PII card takes one while any is short, and scenarios that list two are preferred. About
  1.3 per PII card (1.37 dev, 1.25 test, 0.68 test_ood). PHONE gets no targeted slots.
- `ctx_kw: none` on about 35% of test cards with a tier B label and 30% in dev and OOD; extra forms at
  partial 18%, masked 12%, obfuscated 8% (OOD only), and split on 25% of the cards that can hold it.
- Secrets (`secrets_required` with a `SECRETS` pack block) to 15% above the floors in dev and test;
  shape-confusable look-alikes (`confusables_required` with a `CONFUSABLES` block) on 40% of PII cards
  and two on every PII-free card.
- About 30% of personal `TAX_CODE` and `SOCIAL_INSURANCE` values as the citizen ID number, with the
  dual tag; none on cards that show a 9-digit ID, whose records are old.
- About 25% PII-free cards, 12% single-label cards (20% in the seed), and the format shares of
  `assets/sampling.json`. Astra cards are short or medium; Fable and Neon add 12% long cards.

The planner tries up to 12 seeds per split and keeps the first whose cards meet every target.
`dataset/fill/coverage_report.md` shows the result: every floor met with the margin, at least 8
scenarios per rare label per split, and 2 of 719 PII cards with a persona outside the scenario's age
range. The domain mix leans toward the scenarios that carry the rare labels (telecom is 5% of the new
cards against 18% in `sampling.json`); the release audit reports domain shares on the whole set.

Fill batches are named `fable_fill_NNN`, `gemini_fill_NNN` and `astra_fill_NNN` and are run as
`seed/WAVE_PLAN.md` §10 describes, with the same seed system prompt (v3).

### Top-up

A Fable top-up of 205 cards follows the fill. It has two parts:

- **145 rare-label cards.** The fill plan turned span needs into cards at the seed records' yields of
  1.4–2.2 spans per required label. The fill records yield 1.0–1.6, so twelve split–label cells of the
  nine rare labels would end under their §12 floors.
- **60 technical PII-free cards.** No log, JSON, code or table record held a UUID, a hash or a Unix
  timestamp. These cards, in log, JSON and table formats (code on test_ood), each carry three machine-made
  look-alikes with a regex label's shape and a machine-made `ref_id`:
  - a Unix time in seconds (shaped like SOCIAL_INSURANCE)
  - a Unix time in milliseconds that passes the Luhn check (shaped like CARD_NUMBER)
  - a four-part version number (shaped like IP_ADDRESS)
  - a numeric job ID that passes the citizen ID structure (shaped like NATIONAL_ID)

  The `ref_id` is a UUID, a trace ID, a commit hash or a request ID. The kinds are the existing
  `non_dob_date`, `product_code` and `ref_id`, so the prompt is unchanged.

`fill_plan.py topup` sizes what is short, and `--write` writes the plan to `dataset/topup/`:

```bash
python3 dataset/tools/fill_plan.py topup
```

```bash
python3 dataset/tools/fill_plan.py topup --write
```

- The plan counts the records on disk and estimates each pending card at its model's yield on its fill
  records. It asks Fable for label slots up to the floor times 1.15, at Fable's own yield.
- The fill sampler deals the slots with Fable as the only model. Every rare-label card is a PII card,
  short or medium, with at most two rare labels, and otherwise follows the fill rules above.
- Eight held scenarios marked `topup` add room where the plan had none:
  - `sc-fill-075`–`078` for CARD_NUMBER, DRIVER_LICENSE and SOCIAL_INSURANCE
  - `sc-fill-079`–`082`, PII-free system logs

  The fill plan leaves them out, so `plan` still rebuilds `dataset/fill/`.
- The 2026-12-08 plan has 205 cards in 30 batches, `fable_topup_001`–`030`. Its coverage report shows every
  target met on the estimate.
- The PII-free share of the release stays at 25% (test 23%), and test becomes 48% Fable.
- Without `--write`, the command counts the plan and prints what is still short. Run it again as the
  Astra waves land.

### Second top-up

Once the fill was done, every floor was met, and seven cells were 1–3 spans under the 15% target. What
test measured worst was precision on look-alikes (§12): it held 4 look-alikes shaped like a health
insurance number and 28 each shaped like a tax code and a licence plate. With 4, a rule that misfires on
none of them is only known to misfire on fewer than 53%. A second top-up of 71 GPT-6.3 Astra cards at
`high` (decided 2026-12-12) adds:

- **57 PII-free cards** (dev 19, test 38), each with three CONFUSABLES values written exactly as given,
  up to 60 per shape in test and 40 in dev. No false hit in 60 bounds the rate under 5%.
  - A 15-character stock, shipping or record code with the health insurance shape. On healthcare
    cards it is mostly a medical record or lab sample code, the hard case for a keyword rule.
  - Ten digits that pass the tax code check, as an order, invoice or record number.
  - A plate-shaped warehouse, SKU or parking code.
- **14 `ctx_kw: none` PII cards** in test, 7 requiring CARD_NUMBER and 7 IP_ADDRESS. Their keyword-free
  share in test is 22% against the 25% of §12.

A PII-free card sits on a scenario that lists a product code or a reference number, so its codes have a
place. The writer picks each code's role from those its shape allows, and a note asks it not to set the
codes apart as text pasted by mistake. Wave L1 (dev) ran before this rule, and six of its 19 records set
the codes apart. `--replan` planned the cards not yet generated again and kept L1's batches as they were.

```bash
python3 dataset/tools/fill_plan.py topup2
```

```bash
python3 dataset/tools/fill_plan.py topup2 --write
```

```bash
python3 dataset/tools/fill_plan.py topup2 --replan
```

The plan is in `dataset/topup2/`: 25 batches of three, `astra_topup2_001`–`025`. `astra_wave.py` runs
them with `--plan=topup2` (`seed/ASTRA_RUNBOOK.md`).

## 8. Stage 2: bulk

Deferred: release v0.1 has no bulk records. When a classifier needs them, the bulk run must exclude
the held-out scenarios in `fill/partition.json` and the personas used in them, and its exemplars come
from dev only.

50-100K records through the Message Batches API, which is asynchronous and half the per-token price.

Request shape:

- System: `prompts/rendered/bulk_system_prompt.txt`, byte-identical in every request so the prefix is
  served from the prompt cache. Everything variable goes in the user message.
- User: the items (card, persona, value pack), then three exemplars drawn from the exemplar pool and
  matched to the items' `fmt` and `register`. Two commands build these; the first samples cards and
  attaches personas and packs, the second writes one user message per request:

  ```bash
  python3 dataset/tools/assets.py sample --n=3000 --split=train --out=out/bulk_train_01 --seed=11
  ```

  ```bash
  python3 dataset/tools/assets.py batches out/bulk_train_01 --exemplars=out/seed_exemplars.json
  ```

  Use a new `--seed` for every run of `sample`. Submitting the messages to the Batches API is not
  scripted yet.
- Output: `output_config.format` with `schema/generation_output.schema.json`. Forcing a tool call is
  not available on these models. The schema already avoids the keywords structured outputs reject
  (length, pattern and numeric constraints) and closes every object.
- Effort: set it explicitly, because the default differs by model (medium on Opus 5.5, high on Sonnet
  5.5). Start at `medium` for both and raise it for the hard-axis batches only if review scores show a
  gain. Thinking cannot be switched off on Opus 5.5 and its tokens are billed as output.
- Records per request: weight budget 8 (short/medium weight 1, long weight 3, xlong weight 8 — so up
  to 8 short/medium cards, 2 long cards, or 1 xlong card). Vietnamese costs more tokens per word than
  English; give `max_tokens` room (16,000 is a safe ceiling for these sizes).
- Do not send `temperature`, `top_p` or `top_k`.

Handling results:

- Results come back in any order. Key them by `custom_id`.
- `stop_reason: "refusal"`: log the card and resample it with a different scenario; do not retry the
  same request in a loop. `stop_reason: "max_tokens"`: halve the items and resend.
- A request whose output fails conversion or a fatal validator is re-sent once with the tool's messages
  appended to the user message. A second failure drops the whole request, and its cards return to the
  sampler, so the planned distribution holds.
- Write a manifest per batch: model, prompt version, effort, card distribution, value pack ids,
  `custom_id` to card ids.


## 9. Splits and leakage control

Release v0.1 is split by scenario:

- A record is `test_ood` when its card uses a held-out axis value (formats `ocr` and `code`, domain
  `insurance`, form `obfuscated`; `assets.uses_holdout`).
- Every scenario used by an OOD record is bound to the held-out side, and that scenario's other
  records go to `test`. The remaining scenarios are dealt to dev or test whole, balancing rare-label
  spans and scenario counts. Unused scenarios go to test, insurance ones to OOD.
- Dev shares no scenario with test or test_ood. A fictional person's values may appear in more than
  one split: the bank has too few personas to keep them apart at 2,205 records, so new cards prefer
  unused personas and avoid personas already used on the other side.
- `fill/partition.json` records every scenario's side and every existing record's split; a top-up
  record's split is its pool in `topup/assignments.json`. The release assembly (to be written,
  `seed/WAVE_PLAN.md` §10.7) must prove the isolation and fail on any dev record near-duplicating a
  held-out one.

The rules below apply to the bulk stage, when it runs.

- Partition households first. A household, and therefore every person and value in a pack built from
  it, lives in one split. Ordinary households are drawn 80% train, 5% dev, 10% test and 5% OOD test.
  Households built around a collision name are dealt evenly instead, so that small splits have them,
  which leaves the bank at about 66% train, 10% dev, 13% test and 11% OOD test.
- Partition scenarios the same way, so test situations are not paraphrases of train situations.
- Bulk exemplars come from dev records only (§8); no model sees test or test_ood records.
- The OOD test holds out whole axis values chosen before bulk generation: two `fmt` values, one
  `domain`, one non-complete form. The defaults in `assets/sampling.json` are `ocr` and `code`,
  `insurance`, and `obfuscated`. The sampler keeps them out of train, dev and test cards and puts at
  least one into every test_ood card. Change them before bulk generation, never after, and list them
  in the dataset card.
- Deduplicate before splitting: exact hash of the normalized text, then near-duplicates at ROUGE-L 0.7
  or embedding cosine 0.9 within the same `fmt` and `domain`.
- Gold is human-written and stands outside all of this.

## 10. Validators

F rejects the record. W keeps it and flags it for review. "Tool" marks what `tools/vipii.py` runs today.

| ID | Check | Level | Tool |
|---|---|---|---|
| C01-C03 | Card's required labels, forms and look-alike kinds are present. An `otp` listed among the look-alikes is found among the secrets | F, F, W | yes |
| C04 | Record echoes the right `axis_card_id` | F | yes |
| C06 | Every secret kind in `secrets_required` is present | F | yes |
| C07 | For every label in `confusables_required`, a look-alike with that label's shape is present | W | yes |
| C05 | Every phone, ID, tax code, account, card, passport, licence, plate, insurance number and e-mail of a person is in the value pack. Phones and digit-only identifiers are compared by their digits, e-mail addresses ignoring case, and passport, health insurance and plate numbers by their letters and digits. Fatal in bulk, a warning in the seed stage. A value within two characters of a pack value of the same label is fatal in both | F, W | yes |
| V01 | Record matches `record.schema.json` | F | yes |
| V02 | Text is NFC, with no tag characters or control characters left in it | F | yes |
| V03 | Each span's, look-alike's and secret's offsets reproduce its text | F | yes |
| V04 | No untagged repeat of a disclosed identifier (fatal); possible untagged repeat of a full name (warning) | F, W | yes |
| V05 | Spans, look-alikes and secrets do not overlap | F | yes |
| V06 | Structured values pass their format check: citizen ID structure, tax code checksum, phone prefix, Luhn, plate pattern, real dates. A citizen ID number with a tax code or social insurance alt label is checked as a citizen ID | F | yes |
| V07 | Labels and alt labels are in the taxonomy | F | yes |
| V08 | No sample-looking disclosed values: known samples, six or more identical or counting digits, sample names and domains, hotlines tagged as phones | F | yes |
| V09 | No public figure and no real hotline tagged as PII (blocklists) | F | no |
| V10 | `has_pii` and `density` agree with the spans | F | yes |
| V11 | Diacritics match the card: none means none; full and mixed have some. An `english_carrier` text without a name or address has nothing to carry them and passes; with one, missing diacritics are a warning | F | yes |
| V12 | Card compliance that can be computed: JSON parses, name casing, number style | F | yes |
| V13 | Word count is inside the card's band | W | yes |
| V14 | Not an exact or near duplicate of an existing record | F | no |
| V15 | A structured value is not shared by two personas | W | yes |
| V16 | English share of the carrier text (outside spans, look-alikes and secrets) matches `code_switch` | W | yes |
| V17 | Address era: pre_2025 has a district level, post_2025 has none. A district level is a district word, a provincial city followed by its province, or a known district-level city | F, W | yes |
| V18 | `normalized` agrees with the text for its form; split fragments rebuild the value. Phones are read in both their `0` and `84` forms, and dates of birth may use digits, "tháng" or an English month name. Each occurrence of a split value needs its own ref, which the label guide does not say yet | F | yes |
| V19 | Look-alike tags do not overlap PII (subsumed by V05) | F | yes |
| V20 | Persona consistency: some PERSON span matches the persona, and where IDs, birth dates or phones occur, at least one agrees with the persona (other people's values appear too) | W | yes |
| V21 | Record ids are unique within the file. An id is `vipii-<stage>-<model>-<card>`, with the card id's `ac-` prefix dropped, so one model has at most one record per card | F | yes |
| V22 | Secrets: a known kind, the kind's format (`secret_formats`), no real provider's API key prefix, no placeholder OTP or PIN, no untagged repeat | F | yes |
| V23 | On a `ctx_kw: none` card, no strong keyword stands next to a disclosed regex-label span | W | yes |

Validators cannot see a missing tag on free-text PII, a wrong label, or unnatural Vietnamese. In
release v0.1 review catches these only where they change a Layer 1 score (§11).

## 11. Stage 3: review

Release v0.1 has no up-front human review. The Layer 1 redactor is built on dev and launched, review
effort goes only where it changes a decision, and more is added when the live check below shows it is
needed (decided 2026-12-11). This replaces the earlier plan of a cross-model review with
`prompts/rendered/review_prompt.txt`, a human review of every test and test_ood record, a dev sample
and a two-annotator agreement sample; none of them runs in v0.1. The research behind both plans is in
`research/human-review-process.md` and `research/human-review-bare-minimum.md`.

1. Validators on every record, as each wave already does. Only records that pass enter the release.
2. Build the redactor on dev. Dev records are read for formats and edge cases; nobody reviews them in
   advance. A label error found along the way is fixed as in step 4.
3. Before scoring, set the launch thresholds: recall and precision per Layer 1 label and per secret
   kind on test, and precision on look-alikes.
4. Disagreement review. Score the redactor on test and test_ood. A person checks every span where the
   redactor and the labels disagree: each miss, each extra redaction, each look-alike it redacted. Each
   one is either a redactor bug or a label error. A label error goes into
   `dataset/review/label_fixes.jsonl` (record id, old and new span, reason), which the release assembly
   applies after reconversion so that a rebuild keeps it, and the record's `review` gets `status:
   fixed`, `human: true` and the fix in `notes`. Count the fixes per split, label and generator model,
   then score again.
5. Decide the launch on the new test scores against the thresholds of step 3. Read low-support labels
   (§12) one by one: their intervals are wide.
6. Shadow mode first: the redactor runs on live gateway traffic and logs what it would redact without
   changing any prompt. That adds no risk only where the gateway already sends this traffic without a
   redactor. If it does not, starting in shadow mode means starting unprotected, which is a separate
   decision.
7. Live leak check, written down before launch: who checks (someone authorised to read real traffic),
   how many prompts a week, how they are drawn (including prompts the redactor left untouched, where
   misses hide), and the miss rate that means more investment. Over-redaction is counted from the same
   sample and from user reports.

Left unchecked in v0.1, and stated on the dataset card:

- A span that both the labels and the redactor miss counts as correct. Only a blind read or the live
  check finds it.
- Labels the redactor does not predict (names, addresses and the other labels outside Layer 1) get no
  review. They are reviewed before a classifier is trained on them (Stage 2).
- The rate of label errors left in test and test_ood is not measured.
- Nobody checks that the Vietnamese reads naturally.

Added back when needed:

- Before the dataset is published or its scores are quoted outside the team: a blind random read of
  100 test and 100 test_ood records, with no tags, flags or generator shown, continued to 171 and 134
  records if exactly one error turns up. If none turns up, the card can say that at most 2.7% of test
  records and 2.5% of test_ood records contain a span error (95%, exact hypergeometric).
- When the live check misses more than its threshold, or step 4 finds label errors bunched in one label
  or generator model: automated sweeps for untagged PII-shaped text, and a blind re-tag of test and
  test_ood by the two model families that did not write each record, with every disagreement checked
  by a person.

The blind re-tag is built ahead of need (decided 2026-12-12). `dataset/tools/retag.py` gives a model
family the text of the test and test_ood records it did not write, with no tags, card, pack or writer,
and the rules of `prompts/retag_prompt.md` for the 14 Layer 1 labels and 6 secret kinds: GPT-6.3 Astra
at `high` re-tags the 1,029 records of Fable and Neon in `codex exec` sessions, and Claude Fable 5.2 at
`high` the 272 of Astra in `fable-retagger` subagents, whose transcripts `retag.py collect` checks. It
compares the tagger's list with the stored labels and writes every disagreement as a flag.
Fixed rules close a flag, logged. Dismissed: a stored value from the card's value pack that the tagger
did not list; a value-pack value the tagger calls undisclosed, because the writers' prompt marks pack
values `disclosed: true` even in a test fixture or seed file (seed prompt, rule 5: a realistic value
there is still someone's data, and the label guide's "sample or test data" means samples a writer
invents); a boundary that differs only by a keyword or punctuation set apart from the value; and a
two-label value that the tagger gives its first label only, since the second label is the role the
card gave the value and the text need not show it. Marked ambiguous and counted: a partial value with
no keyword that the two sides label differently. A person checks every open flag, which leaves the ones
with a factual answer, in the same pass as step 4; the tool changes no label.

Results, 2026-12-12 and 13 (each run's `report.md`, `flags.md` and verdicts are in
`dataset/review/retag_<tagger>/<run>/`; Astra's full run followed a 50-record pilot, and Fable's
`topup2` run, planned with `--skip=fable/full`, covers the second top-up's 52 test records):

| Run | Records | Stored Layer 1 values found | Secrets found | Open flags | Label errors |
|---|---:|---:|---:|---:|---:|
| `astra/full` (75 points of the five-hour balance) | 1,029 | 2,510 / 2,510 | 225 / 225 | 14 on 13 records | 3 |
| `fable/full` | 220 | 392 / 393 | 72 / 72 | 5 on 5 records | 0 |
| `fable/topup2` | 52 | 41 / 41 | 5 / 5 | 3 on 3 records | 0 |

No tagger listed a value the labels lack, and Fable called none of the second top-up's 158 look-alikes
PII. So no untagged Layer 1 value turned up in the 1,301 scored records: at 95%, fewer than 0.23% carry
one a second family would see (shared blind spots stay possible). The one stored value Fable missed, the
bare `HT3` prefix of a health insurance code, is a pack value and closed by rule. The 3 label errors, a
card expiry stored as a date look-alike, a citizen ID in a tax filing without its TAX_CODE label, and an
internal agency IP that no pack supplied (owner org), are fixed in `dataset/review/label_fixes.jsonl`.
The other open flags were judged tagger errors (owners and attributes that the value pack or the writers'
rule 5 settles, second labels that stand) or unclear (bare numbers with no keyword, whose role the text
does not show). Dev is re-tagged only if a later finding shows errors bunched in one label or writer.

## 12. Release audits

Publish in the dataset card:

- Records, spans and PII characters per split; share of PII-free records.
- Spans per label per split, and label by generator model. Support floors for release v0.1, on
  disclosed person-owned spans: in test, 100 per tier A label and 80 per tier B label, of which at
  least 25% with `ctx: none`; in dev, 60 per regex label; in test_ood, 20 per regex label; 25 per
  secret kind in dev and in test. The fill plan aims 15% above them. A label under its floor is
  marked low-support. With 100 positives at 90% recall the 95% interval is about ±6 points; with 80,
  about ±7.
- The rare regex labels are upsampled (§7): report scores per label and macro-averaged, and reweight
  any pooled score by a natural prior such as `label_quota_per_10k`.
- Counts per axis value and the pairwise coverage table.
- Unique-value ratio per structured label (target above 0.6 per split) and unique-name ratio for PERSON
  (target above 0.5).
- Near-duplicate rate after deduplication (target under 0.5%).
- Review figures (§11): spans checked in the disagreement review and label fixes per split, label and
  generator model; live leak-check results once there are any.
- Baseline results for the rule-based detector per label, per form, per `ctx` and per axis value,
  with undisclosed and org-owned spans scored separately, precision on look-alikes by
  `confusable_with`, and secret detection per kind.
- Results on the robustness variants below, beside the same spans in their source records.

### Robustness variants

The generators write every identifier with a space or a colon after its keyword, so the test split
cannot show a detector that needs a word boundary before the value. `tools/variants.py` makes copies
of release records with one kind of exact edit in code, no model involved, and keeps them out of the
split counts and the floors: each copy has the split of its source, its source's id plus a suffix, and
a `variant` object naming the source and every changed span. Score them as their own slice, paired
with the source spans, and never pool them with the split they come from.

- `glue`: in records typed in a chat register or format, an identifier that follows an abbreviated
  keyword of its own label is glued to it (`sđt0912 457 386`, `ns14/05/1994`, `cmnd017832503`). A
  glued span keeps its source `ctx`. On the records of 2026-12-09 this gives 183 copies with 298
  glued spans, 126 of them in test; the look-alikes already hold the other side of the trade-off,
  codes glued to digits such as `DH2026178650`.

```bash
python3 dataset/tools/variants.py glue variants/glue.jsonl
```

```bash
python3 dataset/tools/variants.py check variants/glue.jsonl
```

`check` runs the record validators and proves that every copy gives back its source exactly. Rebuild
the variants from the release file with `--from=` once it exists. Typos (a digit dropped, doubled or
swapped) would fit the same tool, but need a decision first: whether a mistyped identifier is still
PII, and how a span marks a value that fails its format check, which V06 now rejects.

## 13. Dataset card checklist

Name and version; purpose; taxonomy with the tier source and its verification status; generation
models, prompt versions and effort settings; persona, value and scenario generator versions; axis
definitions and target proportions; OOD holdouts; how labels were made (inline by the writing model,
checked by validators, not correct by construction); validator pass rates; the audit numbers above; known
limitations (synthetic, no real text, address era mix, low-support labels, format assumptions listed in
`taxonomy.md`, what the review leaves unchecked in §11); license; contact.

## 14. Worked examples

`examples/worked_examples.gen.json` holds ten records in generation-output form, with their cards and
personas beside them. `selftest` converts and validates them, so they cannot drift from the spec.

| Id | Shows |
|---|---|
| ex-A | Chat, lowercase, spaced phone, amount and product-code look-alikes |
| ex-B | JSON carrier with tags inside values, stripped name next to an accented address, post-2025 address |
| ex-C | Teencode without diacritics, a partial citizen ID with its hidden full value |
| ex-D | PII-free notice made only of look-alikes |
| ex-E | Contract: uppercase names, pre-2025 address, a second named person, a company tax code with `owner: org` |
| ex-F | The name Hà beside Hà Nội; a phone number used as a bank account |
| ex-G | Assistant output: masked and spelled-out phone, a placeholder, a documentation example marked undisclosed |
| ex-H | English log lines: a split account number, repeated values, reference numbers and timestamps |
| ex-I | A card number read out with its expiry, CVV and OTP as secrets, and a 12-digit transaction number that is a citizen-ID look-alike |
| ex-J | A developer's chat with an e-mail, a password and an API key with an invented prefix |

## 15. Open decisions and known limits

| Decision | Default until decided |
|---|---|
| Should org-owned identifiers be redacted by Layer 1? | Tagged with `owner: org`; scored separately |
| Public figures in text | Not generated; blocklist check V09 still to be built |
| Model outputs as their own `fmt` quota | Yes, 8% (`llm_output`) |
| Release v0.1 size and models | 2,000 records: Fable 800, Neon 800, Astra 400 at the time (decided 2026-12-06), plus a Fable top-up of 205 for the rare regex labels and technical look-alikes, 2,205 in all (decided 2026-12-08). Seed B Wave 11 (11 cards) moved from Neon to Fable when Neon's quota ran out: Fable 1,016, Neon 789 (decided 2026-12-08). A second top-up of 71 GPT-6.3 Astra cards for look-alikes and keyword-free values, 2,276 in all and Astra 471 (decided 2026-12-12) |
| Release v0.1 splits | dev 900, test 800, test_ood 300 before the top-up (decided 2026-12-06); dev 956, test 923, test_ood 326 with it; dev 975, test 975, test_ood 326 with the second top-up (2026-12-12). Isolated by scenario only |
| Secrets | Their own `SECRET` tag family, not PII; the 74 `NEG:otp` tags moved there (decided 2026-12-06) |
| Bulk stage | Deferred until a classifier is built |
| Human review scope in v0.1 | None up front: a disagreement review against the redactor on test and test_ood, then a live leak check; a blind random read before any public release (§11, decided 2026-12-11) |
| Gemini-written seeds as exemplars for Claude bulk models | Yes; that is the point of two families |
| Bank account numbers as sensitive tier | Sensitive, pending a legal reading of Article 4(1)(k) |
| VNeID account login names | Under `OTHER_ID` (`basic`); Decree 356 Article 4(1)(i) lists them as sensitive — confirm with legal |
| Province-level hometown and place of birth | Not tagged, although Article 3(4) lists them |
| Held-out values for the OOD test | Formats `ocr` and `code`, domain `insurance`, form `obfuscated`. Change in `assets/sampling.json` before bulk |
| Persona bank storage | `dataset/assets/personas.jsonl` is ignored by `.gitignore` (only that file; other `.jsonl` files are not ignored) and rebuilt deterministically from `--seed=1` on demand. Frozen: a rebuild must have SHA-256 `5f637ab72da3f0e0214ab8cf78a78a80551bdecd8d1194960c560e428cc8c281` |

Known limits of the Stage 0 assets:

- **Gazetteer coverage:** 60 areas covering all 34 post-2025 provinces (39 of 63 pre-2025 provinces),
  with verified post-2025 ward/commune names (Resolution 202/2025/QH15 and June 16, 2025 UBTVQH
  resolutions) and explicit old-to-new `ward_merges` on 46 of 60 areas. Addresses are urban-heavy;
  add rural communes per province before bulk generation if deep rural coverage is required.
- **Scenario bank & roles:** The 462 scenarios and their `role` tags are model-authored and
  cross-model-reviewed, not yet reviewed by a native speaker.
- **Households:** Stop at three generations, with no step-families and no homes with both sets of
  grandparents; a child of a single mother usually carries a family name nobody else in the bank has.
  Roles outside the household model (uncle, cousin) fall back to an unrelated person of fitting age
  (same family name where available).
- **International cards:** Follow ISO/IEC 7812 issuer ranges (Visa `4`, Mastercard `51–55`/`23–26`,
  JCB `353–358`) and pass Luhn, without bank-specific BINs.
- **Foreigners:** 40 personas across eight nationalities with verified country passport formats,
  urban Vietnamese addresses and international e-mail domains; none has a household, work permit
  number or temporary residence card.
- **Demographics:** Ethnic groups and southern religions (`Cao Đài`, `Phật giáo Hòa Hảo`) are
  region-filtered, but religion is not coupled to ethnicity or Party-membership scenarios.
- **Label quotas:** Steered on cards and audited on finished records. In the seed plan, the rare regex
  labels (card number, passport, driver's licence, plate, tax code, insurance numbers, old ID, IP
  address) sit at 2-3% of records each. The fill plan upsamples them and adds scenarios for them
  (`assets/scenarios_fill.json`), so their share in the release is well above their share of real
  traffic.
- **Persona reuse:** With 2,000 personas and scenario-only isolation, one fictional person's values
  can occur in two splits.
