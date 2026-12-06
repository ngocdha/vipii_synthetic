# Synthetic Vietnamese PII dataset: generation guideline

Operating manual for generating, validating and releasing the synthetic Vietnamese PII dataset: what
to generate, with which model, in what format, and what must pass before a record enters the dataset.
Background literature, evaluation design and source references live in
[synthetic-vi-pii-dataset-requirements.md](../research/synthetic-vi-pii-dataset-requirements.md).

| File | Use |
|---|---|
| `GENERATION_GUIDELINE.md` | This manual |
| `prompts/label_guide.md` | Single source for tag syntax, labels and axis definitions; included in every prompt |
| `prompts/seed_system_prompt.md` | Seed stage system prompt (Fable, Gemini Neon, Astra) |
| `prompts/bulk_system_prompt.md` | Bulk stage system prompt (Opus, Sonnet) |
| `prompts/review_prompt.md` | Cross-model review system prompt |
| `prompts/rendered/*.txt` | The three prompts with the label guide inlined. These are what you send |
| `prompts/axis_card_template.md` | Card, persona, value pack shapes; user message layout; sampling targets |
| `schema/generation_output.schema.json` | What a generator returns. Safe for Claude structured outputs |
| `schema/record.schema.json` | The stored record |
| `schema/taxonomy.md` | 34 labels with legal tier, validators, verification status |
| `schema/formats.json` | Province codes, phone prefixes, regexes, sample values. Loaded by the tool |
| `tools/vipii.py` | Renders prompts, generates valid tax codes and card numbers, converts model output to records, runs the validators |
| `tools/assets.py` | Stage 0: builds the persona bank, samples axis cards, builds value packs and request messages |
| `assets/names.json`, `gazetteer.json`, `occupations.json` | Raw material for personas: names with frequencies, 60 areas in all 34 provinces with streets and wards before and after the 2025 reform, jobs and employers |
| `assets/personas.jsonl` | Generated locally by `assets.py personas` (git-ignored): 2,000 people in about 960 households, each with a valid, stable set of identifiers that fits their age |
| `assets/scenarios.json` | The scenario bank: 462 one-line situations, 42 per domain, each tagged with formats, labels, look-alikes and participant roles |
| `assets/sampling.json` | Target shares, constraints, label quotas, holdouts, seed-plan floors, request sizes. The source of truth for sampling |
| `seed/` | The seed plan: 1,000 cards with personas and packs, and 254 ready-to-send user messages. See `seed/README.md` |
| `examples/worked_examples.*` | Eight hand-written records that pass `vipii.py selftest` |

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

Goal: a span-annotated Vietnamese corpus for building and evaluating the Layer 1 PII redactor of the
AI gateway, and later a token classifier. The text should look like gateway traffic: prompts, pasted
documents, tickets, JSON, logs, and model outputs.

Non-goals: secrets and API keys (their own detector), prompt-injection text (Layer 2), and real
personal data of any kind. Every person and value is fictional.

## 2. Pipeline

```
Stage 0  Assets    persona bank, value generators, scenario bank, axis sampler
Stage 1  Seed      Fable + Gemini Neon (1,000), plus a planned Astra supplement (500), human-reviewed
Stage 2  Bulk      Opus (hard axes) + Sonnet (volume), Batches API, 50-100K records
Stage 3  Review    validators, then cross-model review, then a human sample
Stage 4  Gold      ~1K human-written texts, double annotated, never model-written
Stage 5  Release   splits by persona, audits, dataset card
```

| Stage | Model | Why |
|---|---|---|
| Seed A | Claude Fable 5.2 (`claude-fable-5-2`, effort `high`) | Best adherence on the hardest cards |
| Seed B | Gemini 4 Neon (`gemini-4-neon`, effort `xhigh`) | A second model family at matching capability, so the seed style is not one model's style |
| Seed C (planned supplement) | GPT-6.2 Astra (`gpt-6.2-astra`, effort `xhigh`) | 500 fresh cards from a third model family |
| Bulk, hard axes | Claude Opus 5.5 (`claude-opus-5-5`) | Teencode, heavy code-switching, long documents, non-complete forms, code, OCR, logs |
| Bulk, volume | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | Everything else |
| Review | Never the record's generator | Opus reviews Sonnet records; Sonnet or Gemini reviews Opus records |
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
   `⟦LABEL|surface⟧` tags around PII and `⟦NEG:kind|surface⟧` around look-alikes. The converter strips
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
   are tagged so over-redaction can be scored on them.
7. **Three attributes mark the hard cases.** `form` (complete, partial, masked, obfuscated, split),
   `disclosed` (false for documentation examples and sample data), `owner` (org for a company's tax
   code, address, phone line). Evaluation can treat undisclosed and org-owned spans as optional.
8. **Tier is derived.** The legal tier comes from the table in `schema/taxonomy.md`. Models never set
   it.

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
     "disclosed": true, "normalized": "079202617731", "tier": "basic"},
    {"start": 38, "end": 45, "text": "15/8/02", "label": "DATE_OF_BIRTH", "form": "complete",
     "disclosed": true, "normalized": "2002-08-15", "tier": "basic"},
    {"start": 51, "end": 64, "text": "le hoang phuc", "label": "PERSON", "form": "complete",
     "disclosed": true, "tier": "basic"}
  ],
  "negatives": [],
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
value is not in the text.

## 5. Taxonomy

34 labels, defined for models in `prompts/label_guide.md` and for the pipeline in `schema/taxonomy.md`.

Structured: NATIONAL_ID, OLD_NATIONAL_ID, PASSPORT, TAX_CODE, PHONE, EMAIL, BANK_ACCOUNT, CARD_NUMBER,
LICENSE_PLATE, SOCIAL_INSURANCE, HEALTH_INSURANCE, DRIVER_LICENSE, IP_ADDRESS, DEVICE_ID,
DATE_OF_BIRTH, OTHER_ID.

Free text: PERSON, ADDRESS, USERNAME, AGE, GENDER, NATIONALITY, MARITAL_STATUS, ORGANIZATION, JOB_TITLE.

Sensitive under Decree 356/2025 Article 4: ETHNICITY, RELIGION, POLITICAL_VIEW, HEALTH,
SEXUAL_ORIENTATION, CRIMINAL_RECORD, FINANCIAL_INFO, LOCATION, BIOMETRIC. BANK_ACCOUNT and CARD_NUMBER
also carry the sensitive tier.

Key tagging rules:

- Tag by what a value is, not whose it is. A company's tax code or office address gets the normal label
  with `owner: org`. Hotlines and the provider's name are look-alikes.
- Titles and keywords stay outside the tag: `anh ⟦PERSON|An⟧`, `SĐT: ⟦PHONE|…⟧`.
- Everyone named is a PERSON, not only the persona.
- A city or hometown without street or ward is not ADDRESS and not LOCATION.
- A 12-digit number after "MST" is `NATIONAL_ID+TAX_CODE`. A 10-digit one is TAX_CODE.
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
directory. Try sampler changes on a copy of `dataset/`.

Routing and weights:

- Route to Opus: `register: teencode_heavy`, `code_switch: heavy`, `length: long` or `xlong`,
  `density: overlapping`, any non-complete form target, and `fmt` in code, ocr, log.
- The target shares are coverage weights, not measured traffic. Replace the `fmt`, `domain` and
  `register` rows in `assets/sampling.json` when gateway statistics exist.

Known limits of the assets are listed in section 15.

## 7. Stage 1: seed

Seed A and B cover 1,000 records, half per model. Seed C adds a planned 500-record Astra supplement with its own inputs and pilot. See [the Astra wave plan](seed/WAVE_PLAN.md#9-seed-c--gpt-62-astra-xhigh).

The original plan in `seed/` covers every axis value at least 20 times, every
label in at least 25 cards, every non-complete form at least 35 times, all 1,492 compatible value pairs
at least once, a PII-free card for every format (24.8% PII-free overall), and 199 planted name
collisions. 32 cards have a persona under 18 and 16 a foreign one. `seed/coverage_report.md` shows the
full breakdown. Seeds serve as bulk exemplars, as the first regression test, and as reference for the
people writing gold. Every seed record is human-reviewed.

Per batch, which is one file in `seed/batches/`:

1. Send `prompts/rendered/seed_system_prompt.txt` as the system prompt and the batch file, unchanged,
   as the user message. `fable_001`–`fable_128` go to Claude Fable 5.2 (`high` effort),
   `gemini_001`–`gemini_126` go to Gemini 4 Neon (`xhigh` effort). If the API
   offers schema-constrained JSON, give it `generation_output.schema.json`. `seed/README.md` covers
   running a batch from a chat app.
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
4. Regenerate records with fatal issues; do not hand-edit text. Tag fixes by a human reviewer are
   allowed and recorded in `review`.
5. Human review of every record: missed mentions, boundaries, naturalness, card compliance.

Each card belongs to a pool, recorded in `seed/assignments.json` and, for Seed C,
`seed/astra/assignments.json`. The `exemplar` records (750 in Seed A and B, 375 in Seed C) may be shown
inside bulk prompts. The `seed_test` (120 + 60) and `seed_test_ood` (130 + 65) records are never shown
to a generator; the second pool is every card that uses a held-out axis value.

## 8. Stage 2: bulk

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

Fable 5.2 is not available to organizations on zero data retention. If that applies to the account
used for seeding, generate seeds with Opus 5.5 at high effort instead and keep Gemini as the second
family.

## 9. Splits and leakage control

- Partition households first. A household, and therefore every person and value in a pack built from
  it, lives in one split. Ordinary households are drawn 80% train, 5% dev, 10% test and 5% OOD test.
  Households built around a collision name are dealt evenly instead, so that small splits have them,
  which leaves the bank at about 66% train, 10% dev, 13% test and 11% OOD test.
- Partition scenarios the same way, so test situations are not paraphrases of train situations.
- Seeds split into an exemplar pool (shown inside bulk prompts, train only) and a seed-test pool that
  no model ever sees.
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
| C01-C03 | Card's required labels, forms and look-alike kinds are present | F, F, W | yes |
| C04 | Record echoes the right `axis_card_id` | F | yes |
| C05 | Every phone, ID, tax code, account, card, passport, licence, plate, insurance number and e-mail of a person is in the value pack. Phones and digit-only identifiers are compared by their digits, e-mail addresses ignoring case, and passport, health insurance and plate numbers by their letters and digits. Fatal in bulk, a warning in the seed stage. A value within two characters of a pack value of the same label is fatal in both | F, W | yes |
| V01 | Record matches `record.schema.json` | F | yes |
| V02 | Text is NFC, with no tag characters or control characters left in it | F | yes |
| V03 | Each span's offsets reproduce its text | F | yes |
| V04 | No untagged repeat of a disclosed identifier (fatal); possible untagged repeat of a full name (warning) | F, W | yes |
| V05 | Spans and look-alikes do not overlap | F | yes |
| V06 | Structured values pass their format check: citizen ID structure, tax code checksum, phone prefix, Luhn, plate pattern, real dates | F | yes |
| V07 | Labels and alt labels are in the taxonomy | F | yes |
| V08 | No sample-looking disclosed values: known samples, six or more identical or counting digits, sample names and domains, hotlines tagged as phones | F | yes |
| V09 | No public figure and no real hotline tagged as PII (blocklists) | F | no |
| V10 | `has_pii` and `density` agree with the spans | F | yes |
| V11 | Diacritics match the card: none means none; full and mixed have some. An `english_carrier` text without a name or address has nothing to carry them and passes; with one, missing diacritics are a warning | F | yes |
| V12 | Card compliance that can be computed: JSON parses, name casing, number style | F | yes |
| V13 | Word count is inside the card's band | W | yes |
| V14 | Not an exact or near duplicate of an existing record | F | no |
| V15 | A structured value is not shared by two personas | W | yes |
| V16 | English share matches `code_switch` | W | no |
| V17 | Address era: pre_2025 has a district level, post_2025 has none. A district level is a district word, a provincial city followed by its province, or a known district-level city | F, W | yes |
| V18 | `normalized` agrees with the text for its form; split fragments rebuild the value. Phones are read in both their `0` and `84` forms, and dates of birth may use digits, "tháng" or an English month name. Each occurrence of a split value needs its own ref, which the label guide does not say yet | F | yes |
| V19 | Look-alike tags do not overlap PII (subsumed by V05) | F | yes |
| V20 | Persona consistency: some PERSON span matches the persona, and where IDs, birth dates or phones occur, at least one agrees with the persona (other people's values appear too) | W | yes |
| V21 | Record ids are unique within the file. An id is `vipii-<stage>-<model>-<card>`, with the card id's `ac-` prefix dropped, so one model has at most one record per card | F | yes |

Validators cannot see a missing tag on free-text PII, a wrong label, or unnatural Vietnamese. Those are
the reviewer's job.

## 11. Stage 3: review

1. Validators first. Only clean records go to model review.
2. Cross-model review with `prompts/rendered/review_prompt.txt`. Show the reviewer the record rendered
   back to tagged text (`to_tagged` in the tool), its card, persona and pack. A `fix` verdict returns a
   corrected tagged text, which must equal the original once tags are stripped and must pass the
   validators again. `reject` drops the record.
3. Track the fix and reject rates per generator model and per axis value. A value with a reject rate
   far above the rest points at a prompt problem, not at bad luck.
4. Human sample per release: 300-500 records stratified by label and axis, two annotators. Report
   agreement on boundaries, labels and `disclosed`. Any label under 0.8 agreement goes back to the
   label guide before release.

## 12. Release audits

Publish in the dataset card:

- Records, spans and PII characters per split; share of PII-free records.
- Spans per label per split. A label under 300 test spans is marked low-support.
- Counts per axis value and the pairwise coverage table.
- Unique-value ratio per structured label (target above 0.6 in train) and unique-name ratio for PERSON
  (target above 0.5).
- Near-duplicate rate after deduplication (target under 0.5%).
- Reviewer fix and reject rates by generator model.
- Human agreement figures.
- Baseline results for the rule-based detector per label, per form and per axis value, with
  undisclosed and org-owned spans scored separately.

## 13. Dataset card checklist

Name and version; purpose; taxonomy with the tier source and its verification status; generation
models, prompt versions and effort settings; persona, value and scenario generator versions; axis
definitions and target proportions; OOD holdouts; validator pass rates; the audit numbers above; known
limitations (synthetic, no real text, address era mix, low-support labels, format assumptions listed in
`taxonomy.md`); license; contact.

## 14. Worked examples

`examples/worked_examples.gen.json` holds eight records in generation-output form, with their cards and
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

## 15. Open decisions and known limits

| Decision | Default until decided |
|---|---|
| Should org-owned identifiers be redacted by Layer 1? | Tagged with `owner: org`; scored separately |
| Public figures in text | Not generated; blocklist check V09 still to be built |
| Model outputs as their own `fmt` quota | Yes, 8% (`llm_output`) |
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
- **Label quotas:** Steered on cards and audited on finished records. In the seed plan, `TAX_CODE`,
  `CARD_NUMBER` and `LICENSE_PLATE` sit below their target share due to scenario frequency; review span
  counts after the first bulk run and adjust quotas or expand scenarios if needed.
