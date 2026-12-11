# Review tooling and logistics for span-level review of the pre-annotated Vietnamese PII dataset

Scope: picking a tool (or a custom page) to review about 2,205 existing pre-annotated records, and planning the review itself. The review covers verifying and fixing spans, labels and boundaries, flagging unnatural text, recording an error category, showing or hiding the LLM verdict depending on the pass, and having about 300 records labelled independently by two people. Sources were checked on 2026-12-11. Where something was confirmed only from a search-result summary and the page itself was not opened, it is marked "(search summary)".

Local data facts used below come from a scan of all git-tracked `*.jsonl` files in `/Users/ngocdha/ViettelIDC/vipii_synthetic`. The scan found 2,294 unique record ids, which is more than the 2,205 in the brief, so it probably includes variant or top-up files. Per record: median 532 characters, mean 841, p90 2,169. Whitespace tokens: median 105, mean 166, p90 432. Tags per record: on average 5.37 spans, 5.34 negatives and 0.24 secrets, about 11 in total (median 7). Span keys: `start, end, text, label, form, disclosed, tier`, plus optional `normalized, ctx, group, alt_labels, owner`. Dual roles are stored as `alt_labels` on one span (92 spans), not as overlapping spans. 0 overlapping span pairs, 0 spans with leading or trailing whitespace, 0 `text`/offset mismatches. 0 records that are not NFC, 0 with combining marks, 2 with non-BMP characters (emoji), 1,820 with `\n`, 0 with `\r`, 288 with double spaces.

## Q1. Tool capabilities and paywalls

Covers Label Studio, Argilla 2.x, Prodigy, doccano, INCEpTION and newer options: pre-annotation import with character offsets, span attributes and relations, review and adjudication, assigning one item to two annotators, agreement metrics, hiding or showing predictions, lossless export, Unicode, self-hosting, licence and cost.

### Takeaway
INCEpTION (Apache-2.0, actively released, 42.6 on 2026-12-08) is the only free, self-hosted tool with all of the following built in: per-span features, curation (adjudication) with auto-merge, "annotators per document" assignment, and span-aware agreement (Krippendorff's unitizing alpha, Gamma). Its traps are UTF-16 offsets and token-level span snapping by default. Label Studio Community is free but has no overlap configuration, agreement metrics or reviewer workflow; those come with Starter Cloud (hosted only) or Enterprise (custom price, on-prem). Argilla 2.x went into maintenance-only mode in 2025 and has no per-span attributes or agreement metrics. doccano has no span attributes and no agreement metrics, and silently drops overlapping spans on import. Prodigy is paid per seat and snaps spans to tokens unless `--highlight-chars` is used. Potato 2.x (GPL-3.0) is a strong newer option: character offsets, per-span attributes, pre-annotation, IAA, adjudication and gold items.

### Cited Findings

#### Project activity snapshot (Dec 2026)
- **Label Studio:** latest stable release 1.23.2 (2026-09-29), with a nightly build on 2026-12-11 and commits on 2026-12-11. Licence Apache-2.0. The GitHub API counts 999 open issues and pull requests together — [GitHub releases](https://github.com/HumanSignal/label-studio/releases), [repo](https://github.com/HumanSignal/label-studio)
- **INCEpTION:** the repo is now `eclipse-inception/inception`. Releases 42.4 (2026-11-18), 42.5 (2026-11-24) and 42.6 (2026-12-08). Apache-2.0 — [GitHub releases](https://github.com/eclipse-inception/inception/releases). The docs moved to eclipse-inception.github.io — [documentation index](https://eclipse-inception.github.io/documentation/)
- **doccano:** v1.8.5 on 2026-01-11, the first release since v1.8.4 (2023-07-20). It added "Assign examples to members" (PR #2261) and "filter examples by assignee" (PR #2371). Dependency-update commits continue as of 2026-12-08. MIT licence. The GitHub API counts 387 open issues and pull requests together — [GitHub releases](https://github.com/doccano/doccano/releases)
- **Argilla:** last release v2.8.0 (2025-03-11). The last commit on the default branch is a README edit on 2025-08-05. Apache-2.0 — [GitHub releases](https://github.com/argilla-io/argilla/releases)
  - In May 2025 the README gained a notice: "The original authors have moved on to other projects… the original team does not plan to develop new features, bug fixes, or updates" — [commit 829af12](https://github.com/argilla-io/argilla/commit/829af12cba3297ac494606850c5b525ab25eedc9)
  - In July 2025 this was softened to: "While we won't be adding new features going forward, we're committed to solve bug fixes and publish patches as needed", plus a call for new maintainers — [commit cf3278a](https://github.com/argilla-io/argilla/commit/cf3278a271c7b5fb0059e7947b47f821da4c0b38)
  - Hugging Face acquired Argilla in June 2024 (search summary) — [Intel community blog](https://community.intel.com/t5/Blogs/Tech-Innovation/Artificial-Intelligence-AI/Hugging-Face-Acquires-Intel-Liftoff-Member-Argilla/post/1610698)
- **Prodigy:** latest v1.18.8 (2026-09-08), after v1.18.7 (2026-06-26) and v1.18.6 (2026-06-18) — [Prodigy changelog](https://prodi.gy/docs/changelog)
- **Potato:** v2.15.0 (2026-12-02), v2.16.0 (2026-12-09) and v2.16.1 (2026-12-10). GPL-3.0, about 455 stars. The Potato 2.0 paper is an ACL 2026 demo — [GitHub repo/README](https://github.com/davidjurgens/potato), [ACL Anthology 2026.acl-demo.37](https://aclanthology.org/2026.acl-demo.37/)

#### Label Studio (Community vs Starter Cloud vs Enterprise)
- **Edition comparison table:**
  - Agreement metrics: Community no, Starter Cloud "Limited", Enterprise yes.
  - Task assignment: Community no, Starter and Enterprise yes.
  - Overlap configuration (multiple annotators per task): Community no, Starter and Enterprise yes.
  - Reviewer workflow: Community no, Starter and Enterprise yes.
  - Annotator-only view, role-based access control, automatic task assignment: Community no.
  - SSO, analytics/reporting, annotator performance dashboards: Enterprise only.
  - Source: [Label Studio — Compare editions](https://labelstud.io/guide/label_studio_compare)
- **Pricing:** Community is open source. Starter Cloud is $99/month including up to 12 users, plus $49/month per extra user, and is fully hosted. Enterprise is custom-priced and can be "SOC2 and HIPAA compliant cloud or on-prem". Question-level agreement, automatic reassignment on low agreement and annotator performance dashboards are Enterprise only — [HumanSignal pricing](https://humansignal.com/pricing/)
- **Quality features:** The quality guide says "Ground truth annotations are only available in Label Studio Enterprise Edition" and "The annotation review workflow is only available in Label Studio Enterprise Edition". Reviewers can Accept, Fix & Accept, or Reject. Enterprise can auto-pause annotators below a ground-truth or acceptance score threshold. "Random" and "By Annotator" task ordering are Enterprise only — [HumanSignal docs — quality](https://docs.humansignal.com/guide/quality). This contradicts the compare page, which lists the reviewer workflow under Starter Cloud — [Compare editions](https://labelstud.io/guide/label_studio_compare)
- **Overlap and prediction fields in open-source code:** the project model in the open-source code has `maximum_annotations`, `overlap_cohort_percentage` (default 100), `show_collab_predictions` (default True, "If set, the annotator can view model predictions"), `reveal_preannotations_interactively` and `show_ground_truth_first` — [label_studio/projects/models.py](https://github.com/HumanSignal/label-studio/blob/develop/label_studio/projects/models.py)
  - The open-source next-task logic routes tasks with `overlap > 1` — [next_task.py](https://github.com/HumanSignal/label-studio/blob/develop/label_studio/projects/functions/next_task.py)
  - The projects API accepts `maximum_annotations` ("Maximum number of annotations for one task") and `show_collab_predictions` (search summary) — [Label Studio API — update project](https://api.labelstud.io/api-reference/api-reference/projects/update)
  - A HumanSignal tutorial sets `maximum_annotations=3` with `show_collab_predictions=True` through the SDK (search summary) — [IAA tutorial](https://labelstud.io/tutorials/how_to_measure_inter_annotator_agreement_and_build_human_consensus)
- **Pre-annotations:** imported as `predictions`, each with `model_version`, optional `score`, and `result` items whose `value` holds `start`, `end`, `text` and `labels`. End offsets are exclusive. The "Show predictions to annotators in the Label Stream and Quick View" toggle copies predictions into new annotations. "Predictions cannot be modified and are always read-only" — [Label Studio — predictions](https://labelstud.io/guide/predictions)
- **Per-span attributes and relations:** the `Choices` tag takes `perRegion` ("select a choice for a specific region instead of the entire task"), `choice` (`single`/`single-radio`/`multiple`), `required`, and `visibleWhen=region-selected`. `Relation`/`Relations` control tags exist — [Label Studio — Choices tag](https://labelstud.io/tags/choices)
- **Text tag:** `granularity` is one of symbol, word, sentence or paragraph. "Every space in the text sample is counted when calculating result offsets". Spaces "are trimmed when displayed and saved in the results" unless you use `white-space: pre-wrap`. `\r\n` counts as two symbols, and the docs advise replacing it with `\n` — [Label Studio — Text tag](https://labelstud.io/tags/text)

#### Argilla 2.x
- **Assignment:** distribution uses `rg.TaskDistribution(min_submitted=N)`. A record is "completed" once N submissions exist and then leaves other users' Pending queues. `min_submitted` can only be changed before annotation starts and shouldn't exceed team size. The docs describe no way to assign specific records to specific users, and no agreement metrics. Progress reports cover completed/pending counts and per-user submissions only — [Argilla docs — distribution](https://docs.argilla.io/latest/how_to_guides/distribution/)
- **SpanQuestion parameters:** `field`, `labels`, `allow_overlapping` (default False) and `visible_labels`. There is no per-span attribute or feature parameter. Other question types (LabelQuestion, MultiLabelQuestion, TextQuestion, RatingQuestion 0–10) are record-level. The reference page doesn't say whether spans are character offsets — [Argilla docs — questions](https://docs.argilla.io/latest/reference/argilla/settings/questions/)
- **UI:** suggestions show as pre-filled responses with a ✨ icon and optional scores. "If you agree with the suggestions, you just need to click on the Submit button." Hold Shift to "fit span to character selection". "Suggestions are not shown in bulk view (except for Spans)". Statuses are pending, draft, discarded and submitted. No review or adjudication workflow is described, and the page doesn't say whether suggestions can be hidden per user — [Argilla docs — annotate](https://docs.argilla.io/latest/how_to_guides/annotate/)
- **Self-hosting:** the Docker Compose stack runs `argilla-server` + `worker` + `postgres:14` + `elasticsearch:8.17.0` + `redis`, on port 6900 — [docker-compose.yaml](https://github.com/argilla-io/argilla/blob/main/examples/deployments/docker/docker-compose.yaml), [Argilla docs — deploy with Docker](https://docs.argilla.io/latest/getting_started/how-to-deploy-argilla-with-docker/)

#### Prodigy
- **Licence:** Personal $390 lifetime. Company $490 per seat, sold in packs of 5, transferable within the company, with SSO (OpenID Connect). Both are "buy once, keep forever" with 12 months of upgrades. It "works offline on your own hardware", including air-gapped machines, and is a commercial licence, not open source — [Prodigy — buy](https://prodi.gy/buy)
- **`review` recipe:** for manual annotations it pre-selects the "most popular" version. `--auto-accept` adds conflict-free annotations automatically, and `--accept-single` also accepts single-annotator ones — [Prodigy recipes](https://prodi.gy/docs/recipes)
- **Agreement recipes:** `metric.iaa.span` gives micro-averaged pairwise F1, with `--partial` for partial matches and per-label scores plus a confusion matrix. `metric.iaa.doc` gives percent agreement, Krippendorff's alpha and Gwet's AC2 — [Prodigy recipes](https://prodi.gy/docs/recipes)
- **Routing:** `"feed_overlap": true` (everyone sees everything) or `"annotations_per_task": 2` (or 1.5), with `PRODIGY_ALLOWED_SESSIONS` for exact counts. Custom `task_router` functions can send specific items to named sessions. Work stealing is on by default and is disabled with `allow_work_stealing`. You must restart the server to add users — [Prodigy — task routing](https://prodi.gy/docs/task-routing)
- **Spans:** tasks carry `"spans"` as `{"start","end","label"}` character offsets plus optional `"tokens"`. Manual interfaces snap to tokens. `--highlight-chars` allows character-level selection and stores only character offsets. `ner.manual` can't do overlapping spans, but `spans.manual` (v1.11+) can — [Prodigy — NER docs](https://prodi.gy/docs/named-entity-recognition)

#### doccano
- **Project options:** `allow_overlapping`, `grapheme_mode`, `use_relation` and `collaborative_annotation` — [backend/projects/models.py](https://github.com/doccano/doccano/blob/master/backend/projects/models.py)
  - The create-project checkbox reads "Count grapheme clusters as one character", with the tooltip "Like emoji(🌷, 💩, and 👍), CRLF(\r\n), and so on." — [frontend/pages/projects/create.vue](https://github.com/doccano/doccano/blob/master/frontend/pages/projects/create.vue)
- **Import drops overlapping spans:** if `allow_overlapping` is false, the span importer sorts the spans and keeps one only when `start_offset >= last_offset`. Overlapping imported spans are silently discarded — [backend/data_import/pipeline/labels.py](https://github.com/doccano/doccano/blob/master/backend/data_import/pipeline/labels.py)
- **Review and assignment:** examples have an `annotations_approved_by` field (a single approval state) — [backend/examples/models.py](https://github.com/doccano/doccano/blob/master/backend/examples/models.py). Assignment strategies are weighted_sequential, weighted_random and sampling_without_replacement — [assignment/strategies.py](https://github.com/doccano/doccano/blob/master/backend/examples/assignment/strategies.py)
- **Metrics:** progress, member progress and label distributions only, with no agreement endpoint — [backend/metrics/views.py](https://github.com/doccano/doccano/blob/master/backend/metrics/views.py)
- **Export:** JSONL with `labels` as [start, end, label] plus `username` — [doccano tutorial](https://doccano.github.io/doccano/tutorial/)

#### INCEpTION (42.6 user guide)
- **Curation:** a curation page with automatic pre-merge, the default strategy being "Merge completely agreeing non-stacked annotations". Re-merge can keep or discard curated annotations, and "Anonymized curation" hides annotator names from curators — [INCEpTION user guide 42.6](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)
- **Workload management:** under static assignment, managers control which users annotate which documents. Under dynamic workload, "Annotators per document" sets how many annotators must finish a document. Options include randomized order and abandoned-document timeouts — [INCEpTION user guide 42.6](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)
- **Agreement:** available for span and relation layers per feature, as a pairwise matrix or per document, with CSV, JSON or "Diagnosis" export. Measures:
  - Cohen's kappa, Fleiss' kappa, Krippendorff's alpha (nominal)
  - Krippendorff's alpha (unitizing): partial overlap credited by character overlap
  - Gamma (Mathet et al. 2015)
  - "include original" compares annotators against imported pre-annotations, and "include curator" compares them against the curated version
  - Source: [INCEpTION user guide 42.6](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)
- **Layers:** span-layer granularity is character-level, token-level (the default: "The default is one or more tokens") or sentence-level. The overlap behaviour setting distinguishes overlap from stacking. Feature types include String, Integer, Boolean, Link and Concept/KB features, plus tagsets — [INCEpTION user guide 42.6](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)
- **Pre-annotated documents:** "For pre-annotated documents on which annotators have not started working yet, the pre-annotations are considered as if they had been created by the respective annotator". Recommenders show suggestions that can be accepted or rejected. UIMA CAS JSON 0.4.0 "is the recommended format when possible — it preserves all annotation data with full fidelity" — [INCEpTION user guide 42.6](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)

#### Potato 2.x (newer option)
- **Overview:** "free, open-source", runs locally with `pip install potato-annotation; potato start config.yaml`. Features include span/entity labelling, multi-annotator agreement, adjudication and "AI pre-labeling for annotators to correct" — [Potato README](https://github.com/davidjurgens/potato)
- **Spans:** "Potato stores every span as character offsets into the item text". `span_units: words` optionally snaps to words. Pre-annotation is loaded through `pre_annotation.enabled` and `pre_annotation.field` from a per-item field holding `start`/`end`/`label`/`confidence`.
  - Per-span `attributes` (select or bool, `required`, `default`) are supported since v2.15.0, and `/admin/iaa` reports agreement per attribute.
  - Overlap is allowed by default.
  - Export holds `start, end, text, label` (+ attributes) as JSONL.
  - Items nobody opens export empty, even if they had predictions.
  - Source: [Potato docs — span annotation](https://www.potatoannotator.com/docs/annotation-types/span-annotation)
- **Gold items:** gold standards run in silent or feedback mode, with config `gold_standards: {enabled, items_file, mode: mixed, frequency: 20}`. Attention checks and too-fast-submission flags are also available. The docs recommend a training phase with a passing threshold — [Potato docs — gold standards](https://www.potatoannotator.com/docs/guides/gold-standards-and-attention-checks), [Potato docs index](https://www.potatoannotator.com/docs)

### Inferences
- Approximate fit matrix for this project (Y = built in, P = partial or workaround, N = no):

  | | LS Community | LS Enterprise | Argilla 2.x | Prodigy | doccano | INCEpTION | Potato 2.x |
  |---|---|---|---|---|---|---|---|
  | Import char-offset pre-annotations | Y | Y | Y (offset units unverified) | Y (token snap unless `--highlight-chars`) | Y (overlaps dropped unless allowed) | Y (via CAS JSON/XMI; UTF-16) | Y |
  | Per-span attributes (disclosed, form, tier…) | Y (`perRegion` Choices) | Y | N (record-level only) | P (custom recipe/blocks) | N | Y (span-layer features) | Y (v2.15+) |
  | Same item to 2 people | P (fields exist in OSS; UI not in Community) | Y | Y (`min_submitted=2`, no targeting) | Y (`annotations_per_task`, routers) | P (assignment, no overlap control verified) | Y (annotators per document / static) | Y (per docs) |
  | Agreement metrics | N | Y | N | Y (span F1) | N | Y (kappa, alpha-unitizing, gamma) | Y |
  | Adjudication / review | N (manual) | Y | N | Y (`review`) | P (approve flag) | Y (curation) | Y |
  | Free + self-hosted | Y | N (on-prem, custom price) | Y (but maintenance mode) | N (paid, local) | Y | Y | Y (GPL) |
- **Shortlist:** INCEpTION is the most complete free fit. Potato is the most modern lightweight one, but very fast-moving (3 releases in 9 days), so pin a version. Label Studio Community is fine for single-pass verification, but you would have to build agreement and adjudication yourself.
- **Prodigy cost:** a team of 2–4 needs the Company licence, at least 5 seats × $490 = $2,450 (arithmetic from the buy page). Span attributes would need a custom recipe.
- **Argilla and doccano:** both are poor fits. Argilla has no span attributes and is in maintenance mode. doccano has no attributes and no agreement, and drops overlapping spans.
- **Showing or hiding the LLM verdict per pass:** none of the tools document a per-user, per-pass toggle for one item set. The practical pattern everywhere is one project (or dataset/config) per pass:
  - Hidden pass: import plain text, or the spans without the LLM verdict.
  - Shown pass: import the LLM verdict as a prediction or suggestion, or as a read-only text field.
  - In Label Studio, `show_collab_predictions` is project-level. In INCEpTION, imported pre-annotations become every annotator's starting state.
- **Lossless export:** every web tool will need a round-trip test, because the project's span schema carries 5–7 attributes. Only INCEpTION (features), Label Studio (`perRegion` Choices/TextArea) and Potato (`attributes`) can hold those per span. In the others the attributes are lost, or must be re-joined from the source file by span id or offsets.
- **Custom page:** it keeps exact offsets because the project's Python tooling and the JSONL stay the source of truth, and it can show the LLM verdict per pass trivially. The cost is building assignment, agreement (span F1 or unitizing alpha) and adjudication yourself, which INCEpTION and Potato already have.

### Gaps
- **Label Studio Community overlap:** whether setting `maximum_annotations=2` through the API on Community actually makes the label stream serve the same task to two users was not tested. The fields exist in the open-source code, but the compare page says overlap configuration is not in Community.
- **Label Studio Enterprise price:** not public.
- **Starter Cloud:** whether it includes the reviewer workflow conflicts between the HumanSignal pages.
- **Argilla span offsets:** whether span responses and suggestions are code-point character offsets wasn't confirmed on the reference page, and the Argilla 2.x docs describe no agreement metric.
- **doccano:**
  - whether `grapheme_mode=false` stores code-point or UTF-16 offsets (the frontend uses the `v-annotator` 0.1.28 library), and whether imported labels show to all users or only the importer
  - whether doccano supports exactly-N overlap per example
- **Potato:** user-management/assignment details (annotators per instance) and the span-linking (relations) output format weren't read. Neither was the separate training-phase page.
- **Newer tools:** no other strong self-hosted entrant was evaluated. Commercial SaaS tools (Datasaur, Labelbox, Kili and others) were out of scope because data must stay local.

## Q2. Offset pitfalls

Covers known problems (UTF-16 vs code points in web tools, whitespace trimming, normalisation) that could corrupt exact character offsets on a round trip.

### Takeaway
The main documented risks are:
- UTF-16 vs code-point counting. This is a live issue for INCEpTION/UIMA formats, and was historically one for Label Studio before PR #1559.
- Whitespace trimming and `\r\n` handling in Label Studio's Text tag.
- Token or grapheme snapping (Prodigy without `--highlight-chars`, INCEpTION token-level layers, doccano grapheme mode).
- Silent dropping of overlapping spans on import (doccano).

The project text is all NFC with no combining marks, so code points, UTF-16 units and grapheme clusters coincide for Vietnamese letters. Only the 2 emoji-bearing records, the 288 double-space records and the 1,820 newline records need special care.

### Cited Findings
- **Label Studio emoji offsets (#1347):** offsets shifted by one after an emoji because JavaScript treats astral characters as surrogate pairs. The issue was closed on 2021-10-07 (milestone 1.4), and the fix (PR #1559) counts code points, "which matches Python's behavior". Composed emoji such as a rainbow flag count as several code points — [Label Studio issue #1347](https://github.com/HumanSignal/label-studio/issues/1347)
- **Other Label Studio offset reports** (search summary):
  - emoji counted as two characters — [#1008](https://github.com/heartexlabs/label-studio/issues/1008)
  - end offsets one past the text in mixed Arabic/emoji text — [#2007](https://github.com/HumanSignal/label-studio/issues/2007)
  - `end - start` not matching the labelled text in HTML labelling — [#6446](https://github.com/HumanSignal/label-studio/issues/6446)
  - wrong offsets in HTML entity export — [#2777](https://github.com/HumanSignal/label-studio/issues/2777)
- **Label Studio Text tag:** spaces "are trimmed when displayed and saved in the results" unless you set `white-space: pre-wrap`. Every space counts toward offsets. `\r\n` is two symbols, so normalise to `\n` — [Label Studio — Text tag](https://labelstud.io/tags/text)
- **INCEpTION/WebAnno TSV:** offsets are UTF-16 even though the file is UTF-8. "Unicode characters starting at U+10000 increase the offset count by 2". The example 😊 occupies offsets 10–12 — [INCEpTION user guide 42.6, WebAnno TSV "Encoding and Offsets"](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)
- **UIMA CAS JSON and cassis:** the JSON CAS spec expects offsets in UTF-16 code units, a point clarified in a 2024 commit (search summary) — [Apache UIMA commits list](https://www.mail-archive.com/commits@uima.apache.org/msg22521.html). DKPro cassis converts UTF-16 offsets to code points when building a CAS and back when writing XMI (search summary). Whether this also applies to its JSON path was not confirmed — [cassis cas.py source](https://cassis.readthedocs.io/en/stable/_modules/cassis/cas.html)
- **INCEpTION trimming and granularity:** the "Trim annotations" repair moves boundaries so they "do not include any whitespace at the beginning or end", and can reduce annotations to zero length. With token-level or sentence-level granularity, "annotation boundaries are forced to coincide with token/sentence boundaries" — [INCEpTION user guide 42.6](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)
- **Prodigy:** manual interfaces snap to tokens. `--highlight-chars` stores character offsets only, and there is "no guarantee that the spans you annotate map to actual tokens". For mismatched tokens, `add_tokens(skip=True)` will "just ignore the mismatches" — [Prodigy — NER docs](https://prodi.gy/docs/named-entity-recognition)
- **doccano:** the grapheme option "Count grapheme clusters as one character" (emoji, CRLF) changes what counts as one character — [create.vue](https://github.com/doccano/doccano/blob/master/frontend/pages/projects/create.vue). Overlapping spans are silently dropped on import unless `allow_overlapping` is set — [labels.py](https://github.com/doccano/doccano/blob/master/backend/data_import/pipeline/labels.py)
- **The general pattern:** other web tools report the same class of bug, where offsets counted in UTF-16 code units are read as characters (search summary) — [Prismic community thread](https://community.prismic.io/t/what-is-a-spans-start-end-actually-counting-code-units-or-graphemes/20032). Microsoft's Language service makes callers choose the offset scheme, with UTF-16 the default for JavaScript, Java and .NET (search summary) — [Microsoft Learn — multilingual and emoji support](https://learn.microsoft.com/EN-US/AZURE/ai-services/language-service/concepts/multilingual-emoji-support)
- **Project data:** 0 records are non-NFC and 0 contain combining marks, but 2 contain non-BMP characters, 1,820 contain `\n`, 288 contain double spaces and 0 contain `\r`. 0 spans have edge whitespace and 0 span pairs overlap. Dual roles are stored as `alt_labels` on a single span — local scan of git-tracked `*.jsonl` in `/Users/ngocdha/ViettelIDC/vipii_synthetic`

### Inferences
- **Vietnamese text is safe for UTF-16:** precomposed Vietnamese letters are all in the BMP, so for the 2,292 records without emoji, UTF-16 offsets equal Python code-point offsets. The 2 emoji records are the UTF-16 canaries. Include them in every round-trip test, or convert with a code-point/UTF-16 mapper on import and export.
- **Normalisation:** no tool documents silently NFC-normalising text, but any component that does (a database, an editor, a reviewer's IME if they edit the text) would shift offsets only if the input were NFD. The data is already NFC, so enforce `unicodedata.is_normalized("NFC", text)` as an import and export assertion rather than relying on the tool. Re-check any reviewer-edited text, because Vietnamese IMEs can emit composed or combining output depending on settings. This IME point comes from general knowledge, not from a source in this note.
- **Label Studio:** use `<Text ... style="white-space: pre-wrap">` (or a `<Style>` block), because 288 records have double spaces. Then verify `text[start:end] == span.text` on every exported region.
- **INCEpTION:** set span layers to character-level granularity. Otherwise Vietnamese syllable tokenisation would snap boundaries, for example on `NV42086`-style codes glued to punctuation. Do not run the "Trim annotations" repair blindly. Export UIMA CAS JSON and read it with cassis, or convert offsets yourself.
- **Dual roles:** keep them as a multi-select attribute on one span, matching the project's `alt_labels`, rather than as stacked spans. This avoids doccano's overlap dropping and INCEpTION's stacking rules.
- **Round-trip test for any tool:**
  1. Import 20–30 records that include the 2 emoji records, the longest records, double-space records and records with `\n`.
  2. Export without edits.
  3. Assert identical text and identical (start, end, label, attributes) for every span, negative and secret.

### Gaps
- No Label Studio issue was found confirming that whitespace trimming changes `start`/`end` offsets rather than only the saved `text`. A direct test is needed.
- It was not confirmed whether Argilla 2.x or Potato count offsets in code points or UTF-16 units in their web UIs. Both are JavaScript frontends with Python backends, so the 2-emoji test applies.
- No source documents a web annotation tool NFC/NFD-normalising imported text.

## Q3. Throughput

Covers published or reported review rates for verifying pre-annotated NER and de-identification, used to estimate reviewer hours for about 1,250–1,450 records.

### Takeaway
The published clinical de-identification figures are:
- about 87 s per note, for about 8 PHI per note, when done manually (Dorr 2006)
- about 13.7 s per PHI annotation, where pre-annotation gave no significant time saving and lowered precision and IAA (South 2014)
- about 3.7 min per ~356-token document for a pre-annotation-assisted double-annotated Dutch corpus (Trienes 2020)
- 14–22% per-entity time savings from dictionary pre-annotation in clinical NER (Lingren 2014)

Scaled to this dataset (median 105, mean 166 whitespace tokens; about 11 tags per record including negatives and secrets), a reasonable planning figure is about 2–4 min per record. That is roughly 45–100 reviewer-hours for a single pass over 1,250–1,450 records, plus about 15–30 h for the 300-record double-labelling, adjudication and calibration.

### Cited Findings
- **Dorr et al. 2006** (Methods Inf Med): 262 notes, 2,074 PHI (7.9 ± 6.1 per note). "Manually de-identifying a note took 87.3 +/- 61 seconds on average". Single-reviewer recall was 95.9% and precision 99.6% — [PubMed 16685332](https://pubmed.ncbi.nlm.nih.gov/16685332/)
- **South et al. 2014** (J Biomed Inform):
  - Seven reviewers. 13.7 s per annotation on raw documents versus 13.6 s with machine pre-annotation (BoB + eHOST Oracle), with "no statistically significant difference" in time. MTSamples documents average about 4.0 PHI each.
  - Exact F1: control 0.86 vs pre-annotated 0.81. Precision: 0.91 vs 0.81. Exact IAA: 0.75 vs 0.66.
  - The authors warn that annotators may over-trust high-precision pre-annotations.
  - Source: [PMC5627768](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768)
  - A secondary account summarises it as pre-annotation "neither improved the quality nor decreased the time investment" (search summary) — [Dernoncourt et al. JAMIA 2016 PDF](https://groups.csail.mit.edu/medg/ftp/psz-papers/Journal%20of%20the%20American%20Medical%20Informatics%20Association%202016%20Dernoncourt.pdf)
- **Lingren et al. 2014** (JAMIA): 1,400 clinical trial announcements, double-annotated, with dictionary pre-annotation. "Time savings ranged from 13.85% to 21.5% per entity", IAA was 93.4–95.5%, and there was no significant bias — [PubMed 24001514 / JAMIA 21(3):406](https://academic.oup.com/jamia/article/21/3/406/2909253)
- **Trienes et al. 2020** (Dutch de-identification):
  - 1,260 records, 448,795 tokens (about 356 per document, documents limited to 50–1,000 tokens), 12 non-expert annotators, BRAT with optional DEDUCE pre-annotation, double annotation.
  - "It took 77 hours to double-annotate the entire dataset of 1260 documents", which the authors give as "approximately 3.7 minutes per document". The gold standard is 17,464 PHI (about 13.9 per document) and entity-level IAA F1 is 0.84.
  - The main author reviewed 19,165 annotations to adjudicate.
  - Source: [arXiv 2001.05714 (ar5iv HTML)](https://ar5iv.labs.arxiv.org/html/2001.05714)
- **CLEAN vs BRAT (2018):** 84 clinical notes, 87 data elements, 2 users. 7.262 min per note with CLEAN (pre-annotation) vs 8.286 with BRAT, not significant (P = 0.188). Time was driven mostly by note length (P < 0.001). Note-level F1 was 0.896 vs 0.820 — [arXiv 1808.03806](https://arxiv.org/abs/1808.03806)
- **LLM pre-annotation (2026):** an LREC 2026 workshop paper, "ChatGPT, why can't anyone afford a house? On the Effects of LLM pre-annotation on Annotator Subjectivity", reports a noticeable time reduction with LLM pre-annotation (search summary; numbers not extracted) — [NLPerspectives 2026 PDF](https://www.lrec-conf.org/proceedings/lrec2026/workshops/nlperspectives/pdf/2026.nlperspectives-1.10.pdf). A 2026 medical NER workflow paper says that measuring real time savings against manual annotation "remains open" (search summary) — [NERFlow, Electronics 2026](https://www.mdpi.com/2079-9292/15/15/3484)
- **Project data:** median 532 and mean 841 characters per record (p90 2,169). Median 105 and mean 166 whitespace tokens (p90 432). Tags per record: 5.37 spans, 5.34 negatives and 0.24 secrets, about 10.96 in total (median 7). Length axis counts: short 1,011, medium 930, long 275, xlong 78. 535 records have `has_pii: false` — local scan of git-tracked `*.jsonl`

### Inferences
- **Per-record time:** per-tag decision times in the literature sit around 10–14 s (Dorr: 87 s / 7.9 PHI ≈ 11 s; South: 13.7 s). With about 11 tags per record, that gives about 1.8–2.6 min per record. Adding about 0.5–1 min for reading, the naturalness flag and the error category gives **about 2.5–3.5 min per record** on average. Long and xlong records (353, about 15%) will take several times longer than short ones.
- **Single-pass hours:**
  - For 1,250 records: about 52–73 h at 2.5–3.5 min, or 42–83 h at a wider 2–4 min.
  - For 1,450 records: about 60–85 h, or 48–97 h at 2–4 min.
  - Trienes' 3.7 min per document (about 356 tokens, 14 PHI) is an upper-ish anchor, because the documents here are shorter on median.
- **Double-labelling (300 records):** about 10–20 h for the second independent pass. Adjudication of disagreements is about 5–10 h if roughly 30–50% of records have at least one disagreement at 1–2 min each; this disagreement rate is an assumption, not a cited figure. Calibration is about 2–3 h per reviewer.
- **Total:** about **70–130 person-hours**. With 3 reviewers each doing about 3 focused hours a day, that is roughly 8–15 working days.
- **Showing the LLM verdict:** the evidence is mixed on whether pre-annotation saves time (South found no saving, Lingren 14–22%). Plan hours assuming little time saved by showing the verdict. Its main effect may be on quality (anchoring), which is a reason to keep a hidden pass for the agreement subset.

### Gaps
- No study was found that reports review rates specifically for LLM pre-annotated NER/PII in Vietnamese, or for synthetic short texts.
- No per-record time for verification-only workflows (accept/fix) separate from annotation from scratch was found.
- Trienes' 77 hours is ambiguous: it could be total person-hours across both annotators or a per-pass figure. The paper's "3.7 min per document" implies total ÷ documents.

## Q4. Logistics

Covers reviewer onboarding, a training/calibration set, per-reviewer accuracy tracking with gold items, fatigue and session length, and paying or crediting reviewers.

### Takeaway
- **Gold items and calibration:** these are built into Potato (silent or feedback mode, set frequency) and Label Studio Enterprise (ground truth, auto-pause below a threshold). INCEpTION can approximate them by comparing annotators against the imported original or the curated version.
- **Fatigue:** the evidence is mixed. A 9-million-annotation crowd study found steady quality over long sequences, and that early performance predicts later quality. Smaller studies report slowing or "autopilot" patterns, so monitor time per item and gold accuracy instead of assuming a fixed limit. One project used 45–50 min blocks with 10–15 min breaks.
- **Pay floor:** Vietnam's 2026 Region I minimum wage is VND 25,500 per hour (VND 5.31 m per month), a floor rather than a target.

### Cited Findings
- **Potato gold items and checks:**
  - Gold standards compare each annotator's response to a known answer for per-person accuracy, and can be "silent (used only for scoring) or give immediate feedback (used for training)".
  - The guide advises building gold sets from clear cases, since ambiguous items "will punish good annotators for reasonable choices".
  - Attention checks and too-fast-submission flags are available, and the guide recommends a training phase with a passing threshold.
  - Example config: `gold_standards: {enabled: true, items_file, mode: mixed, frequency: 20}` and `attention_checks: {frequency: 10}`.
  - Source: [Potato docs — gold standards and attention checks](https://www.potatoannotator.com/docs/guides/gold-standards-and-attention-checks)
- **Label Studio Enterprise:** ground truth per task, accuracy scored 0–1, and annotators auto-paused below a ground-truth or acceptance threshold. The Members dashboard shows per-annotator agreement, review outcomes, time spent, and agreement with ground truth and predictions — [HumanSignal docs — quality](https://docs.humansignal.com/guide/quality). The open-source model has a `show_ground_truth_first` field — [models.py](https://github.com/HumanSignal/label-studio/blob/develop/label_studio/projects/models.py)
- **INCEpTION:** agreement options "include original" (annotators vs imported pre-annotations) and "include curator" (annotators vs the final curated version). Anonymized curation hides annotator names from curators — [INCEpTION user guide 42.6](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)
- **Prodigy:** `metric.iaa.span` (pairwise F1) for agreement, and `review` with the most-agreed version pre-selected — [Prodigy recipes](https://prodi.gy/docs/recipes)
- **Fatigue evidence** (all search summaries):
  - **Long-term crowd quality (CSCW 2017):** over about 9 million Mechanical Turk annotations, workers doing long microtask sequences "kept a fairly steady level of quality", and early performance predicted later quality — [Hata et al., arXiv 1609.04855](https://arxiv.org/abs/1609.04855)
  - **Dense image captioning (2025):** speed fell from 0.40 to 0.25 units by round four. The authors recommend considering session duration and rest intervals — [CoTalk, arXiv 2505.22627](https://arxiv.org/pdf/2505.22627)
  - **Sentiment labelling (2026):** mean label run-length rose from about 1.4–1.5 in the training batch to 1.7–1.9 by batches 6–7, read as a fatigue symptom — [arXiv 2605.27239](https://arxiv.org/pdf/2605.27239)
  - **Bangla meme annotation:** focused 45–50 min labelling blocks with mandatory 10–15 min breaks and a soft session cap — [BanglaMemeX, arXiv 2609.08029](https://arxiv.org/pdf/2609.08029)
  - No controlled study isolating the effect of breaks was found.
- **Anchoring and over-trust:** South et al. found pre-annotation lowered precision (0.91→0.81) and IAA (0.75→0.66), and warn of over-trust in high-precision pre-annotations — [PMC5627768](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768). Lingren et al. found no significant bias — [PubMed 24001514](https://academic.oup.com/jamia/article/21/3/406/2909253)
- **Pay:** Decree 293/2025/ND-CP, effective 2026-01-01, sets Region I at VND 5,310,000 per month and VND 25,500 per hour (up from VND 23,800) — [LuatVietnam — Decree 293/2025](https://english.luatvietnam.vn/decree-no-293-2025-nd-cp-dated-november-10-2025-of-the-government-prescribing-minimum-wage-levels-applicable-to-employees-working-under-labor-contra-418212-doc1.html), [Lao Động](https://news.laodong.vn/thoi-su/chinh-thuc-tang-luong-toi-thieu-vung-tu-112026-1606919.ldo). That is about US$0.97 per hour — [ASEAN Briefing](https://www.aseanbriefing.com/vietnam-news/vietnams-new-minimum-wage-january-1-2026). A rise of about 7.8% from 2027-01-01 was being drafted in mid/late 2026 and is not yet in force — [Báo Chính phủ](https://en.baochinhphu.vn/regional-minimum-wage-may-increase-from-january-1-2027-111260722162831426.htm), [The Star](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/09/28/vietnam-ministry-proposes-78-per-cent-increase-in-minimum-wage-from-2027)

### Inferences
- **Onboarding:**
  1. A short guideline walkthrough.
  2. A **calibration set of about 30–50 records**, everyone labels it, covering each label, the dual roles (`alt_labels`), secrets and look-alike negatives, plus the 2 emoji records.
  3. A group discussion of the disagreements.
  4. Guideline fixes.
  5. A second mini-round of about 20 records before live work.
- **Gold items for accuracy tracking:** use about 5% silent gold items (for example 1 in 20, matching Potato's `frequency: 20`) drawn from clear calibration cases. Track per-reviewer span F1 against gold and against the adjudicated subset. Because early performance predicts later quality (Hata), review each reviewer's first 50–100 records closely.
- **Passes for the 300-record agreement subset:** use the **hidden** LLM-verdict pass, so agreement measures human judgement rather than anchoring. Use the shown pass for the remaining records, where speed matters more. Report agreement both strictly (exact-span F1) and with partial credit (INCEpTION unitizing alpha or Prodigy `--partial`).
- **Sessions:** plan 45–60 min blocks with 10–15 min breaks and at most about 3–4 focused hours a day per reviewer. Monitor median time per record and gold accuracy per session, and stop or rotate when either drifts.
- **Pay:** pay hourly or per session rather than per record, to avoid rewarding speed over accuracy. Rates for skilled native-speaker reviewers should be well above the VND 25,500 per hour floor. At 70–130 person-hours, even 3–4× the floor (about VND 77k–102k per hour) comes to roughly VND 5.4–13.3 m in total; the multiplier is an assumption.
- **Credit:** credit reviewers in the dataset card or acknowledgements, with their consent, and record a reviewer id (pseudonymous) per annotation for the agreement statistics.

### Gaps
- No published guidance specific to Vietnamese annotators, or to synthetic-text naturalness review, was found.
- No controlled evidence on the optimal session length or break schedule for span review was found.
- Typical market rates for Vietnamese freelance annotation and linguistic review in 2026 were not researched; only the legal minimum is cited.
- The ACL/ethics guidance on annotator compensation was not fetched in this session.
