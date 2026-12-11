# Hide the LLM verdict until humans commit

Structure vipii's human review as a **blind-first, two-phase audit**. Every record a human touches is first annotated from raw text, with the generator's spans and the LLM reviewer's verdict hidden. It is then diffed against the generator's gold, with a mandatory error code on every difference. Only after that, and only for records the LLM flagged, does the reviewer see the LLM verdict. Humans review all flagged records (a census) plus a stratified random sample of passed records. Together these give unbiased estimates of the residual error rate and of the LLM reviewer's real sensitivity.

The evidence makes the stakes concrete. Carefully reviewed NER benchmarks still carry **about 4–10% label errors**. In a curated anonymization benchmark, annotators inserted or edited **about 24% of all entity mentions** despite machine pre-annotation. LLM de-identification tends to miss identifiers rather than over-flag them. Pre-annotation measurably lowers human recall and inflates agreement. And the errors of strong LLMs **correlate across providers**, so a reviewer from a different family is not an independent check.

For this dataset we recommend:

- **Test:** a 300-record blind sample of test's passed pool, stratified by writer. Zero errors found would bound the residual record-error rate at **0.65%**; three errors at **1.6%**.
- **Test_ood:** a full human review of all **326 records**, because a single undetected error there moves a label's recall by 4–5 points.
- **Dev:** the planned 15% sample.
- **Agreement:** a 300-record sample, scored as pairwise strict and relaxed span F1 per label. Apply the 0.8 rule only to labels with **at least about 50 spans**.
- **Seeds:** planted errors (about 5% of the queue) measure how many errors both the humans and the LLM catch, and correct the residual estimate.

The protocol costs roughly **135–210 person-hours** (three to five weeks for three reviewers). It lets the dataset card report a sampled residual error rate with an exact bound. None of the synthetic PII datasets we checked has done that.

**How to read this report.** Each section has two kinds of subsection:

- **Evidence** reports what cited sources found.
- **Inference** is the research team's own reasoning and recommendations for this dataset.

Markers flag weaker sources and our own numbers:

| Marker | Meaning |
|---|---|
| **[2026 preprint]** | arXiv preprint posted in 2026, not yet peer reviewed |
| **[2025 preprint]** | the same, posted in 2025 |
| **[search summary]** | figure taken from a search-result summary; the source page was not read |
| **[vendor claim]** | commercial source |
| **[abstract only]** | paper read only in abstract |
| **[computed]** | the team's own calculation from standard binomial, hypergeometric or Wilson formulas |

Some computed figures use hypothetical inputs, such as a 12–13% LLM flag rate; the assumption is stated wherever it is used. Project facts (record lengths, tag counts, Unicode properties, label definitions) come from the team's scan of the repository's JSONL files and from `dataset/prompts/label_guide.md`, not from external sources. One assumption runs through the report: the brief's "flagged records" in dev means the same cross-family LLM reviewer also screens dev.

## Reviewed corpora keep 4–10% label errors, and missed spans dominate

### Evidence: human review of machine labels still changes several percent of spans

**CoNLL-2003.** Label errors survive even heavy, repeated review. Reiss et al. found **1,320 wrong labels among 35,089 (3.8%), and 7.5% in the test fold**, about as many errors as a 0.93-F1 model makes. Only 27% of the labels their ensemble flagged were truly wrong. Another 470 errors turned up "in close proximity" to flagged ones, so errors cluster ([Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16/)). CleanCoNLL later changed **7.0% of all labels and 9.4% of test labels**, including 3.4% of labels that Reiss's correction had left untouched ([Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)).

**Across dataset papers.** In a survey of 591 dataset papers, only 18% of those with human annotation reported an error rate. Their median was **6.0%**, usually estimated from a subset of about 200 items with no statistical rationale. TACRED's authors estimated 6.7% from 300 instances; a full inspection later found **23.9%**. For that reason the survey suggests inspecting at least 500 items or the whole dataset, whichever is smaller, and reporting a binomial confidence interval ([Klie et al. 2024](https://arxiv.org/abs/2307.08153)).

**Starting from machine labels.** This does not reduce the human job to rubber-stamping:

- **TAB:** an NER model plus heuristics pre-annotated the court cases, yet annotators still inserted **18.23% of all entity mentions** by hand and inserted or edited **23.89%** ([Pilán et al. 2022](https://arxiv.org/abs/2202.00443)).
- **PrivacyBench (fully synthetic):** reviewers confirmed **95.8%** of generator-derived labels exactly, then added spans the generator missed [vendor claim] ([Tonic.ai PrivacyBench](https://www.tonic.ai/ai-model-benchmarks/privacy-bench)).
- **REDACT (synthetic, 25 languages):** 99.1% type and span accuracy on 510 sampled entities, and a missed-entity rate below 3.3% from a 25-record audit [2026 preprint] ([Vats et al. 2026](https://arxiv.org/abs/2606.19881)).
- **OpenAI's Privacy Filter model card:** an evaluation set's gold labels turned out incomplete. A reasoning model marked about 10k missing spans in 8k examples, and humans agreed with all 100 sampled decisions. The same model's rulings on spans found only in gold agreed with humans just 85% of the time, so those were not corrected [2026 preprint] ([OpenAI Privacy Filter card](https://arxiv.org/abs/2608.18274)).

**LLMs as span annotators.** They are fast but only moderately aligned with humans:

- On three span tasks, six LLMs made errors "at a similar rate as skilled crowdworkers". Even LLM spans judged correct had only **24% hard character overlap** with human spans ([Kasner et al. 2025](https://arxiv.org/html/2504.08697v4)).
- On 19 multilingual NER test sets, the best LLM reached **0.497 F1 against human annotation, where humans agree with each other at 0.741**. Models over-annotated by 30–90% in some languages and under-annotated by 30–60% in others. Vietnamese was not analysed [2026 preprint] ([Blevins et al. 2026, UNER v2](https://arxiv.org/abs/2604.12744)).
- GPT-4 de-identification scored precision 0.9925 but recall 0.8318, missing roughly one identifier in six [search summary] ([Scientific Reports 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11785955/)).
- The Vietnamese evidence is thin. VietMed-NER reports that GPT-4 pre-tagging "did not achieve acceptable accuracy" ([VietMed-NER](https://arxiv.org/html/2406.13337v3)). A hybrid regex-plus-LLM PII system reached weighted F1 0.571 on about 150 vi_VN samples [2025 preprint] ([RECAP](https://arxiv.org/html/2510.07551v1)).

**The errors that outlive review are systematic.** CleanCoNLL's survivors were inconsistent labels for the same entity across documents, segmentation errors at token, entity and sentence boundaries, and inconsistently labelled minor classes ([Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)). De-identification annotators made four kinds of mistake ([Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/); [Stubbs et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705537/)):

- off-by-one boundaries that took in a space or a period;
- split or merged names;
- inconsistent inclusion of head words;
- phrases that "appeared to be PHI, but were not".

Whole-document review finds more errors than sentence-by-sentence review. Reiss's document-level check found 6.16% of test entities wrong, against CrossWeigh's 5.38% of sentences, partly because Reiss's labellers checked consistency across documents ([Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16/)).

### Inference: hunt for misses and cross-record inconsistency, one whole record at a time

**What to expect.** A few percent of generator spans will probably need a change. Three error types should dominate:

- missed spans;
- inconsistent treatment of the same value or format across records;
- confusion between labels that share a shape.

The automatic validators already enforce formats and checksums, so pure format errors should be rare. The hard cases are contextual, and the project's label guide names them:

- NATIONAL_ID and DRIVER_LICENSE are both 12 digits.
- TAX_CODE, SOCIAL_INSURANCE and PHONE all come in 10-digit forms.
- A bank account can be its owner's phone number (the `BANK_ACCOUNT+PHONE` dual role).
- Short given names collide with place names (`Hà` against `Hà Nội`).

A per-label regex succeeds or fails on exactly these context decisions, so review must look hardest there.

**Three design consequences follow.**

1. **Review whole records.** A missed span is invisible to span-by-span confirmation, and errors cluster.
2. **Design the residual sample to catch false negatives.** The de-identification evidence points to recall loss. UNER v2 shows the direction can flip by language, so the pilot must measure it for Vietnamese rather than assume it.
3. **Treat an LLM "keep" as weak evidence on systematic error types.** TACRED shows how a small, convenient sample can understate the true error rate more than threefold.

The cost of getting this wrong is concrete. Test_ood's regex-decidable labels have only 20–27 spans each, so **one wrong gold span moves that label's measured recall by 4–5 points**.

## Blind-first review stops the LLM from steering the humans

### Evidence: suggestions anchor annotators, and LLM errors correlate across families

**Pre-annotation pulls humans toward what is already marked.** Fort and Sagot summarise earlier named-entity work showing that pre-annotation keeps annotators from "noticing entities that were not pre-annotated". They recommend telling annotators about known biases ([Fort & Sagot 2010](https://aclanthology.org/W10-1807.pdf)).

- **Clinical de-identification**, the closest task to this one ([South et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768/)):
  - Machine pre-annotation saved no time: **13.7 s against 13.6 s per annotation**.
  - It lowered exact F1 to 0.81, from 0.84–0.86 on raw text (p = 0.0018). The research notes' two readings of the paper differ on the control value.
  - It cut exact inter-annotator agreement from **0.75 to 0.66**.
- **Clinicians** given fully pre-populated suggestions accepted improper mentions and took "less initiative in creating additional annotations" ([Levy et al. 2021](https://arxiv.org/abs/2103.04725)).
- **LLM suggestions**, crowd setting: full crowd agreement with the LLM rose from **8% to 38%** when suggestions were pre-highlighted. Using the assisted labels as ground truth inflated the suggesting model's F1 from **0.47 to 0.79** ([Schroeder et al. 2025](https://arxiv.org/html/2507.15821v1)).
- **LLM suggestions**, expert setting: policy experts' agreement with the LLM rose from κ 43.9% to 71.5% ([Choi et al. 2024](https://arxiv.org/html/2410.04699v1)).

**Two remedies have evidence.**

- **Cognitive forcing**, which makes people commit to a decision before seeing the AI's, "significantly reduced overreliance" in a 199-person study. It did not eliminate overreliance, and participants liked the most effective designs least ([Buçinca et al. 2021](https://arxiv.org/abs/2102.09692)).
- **Independent passes** add recall, with diminishing returns: PHI recall rose from **0.66 with one reviewer to a plateau of 0.92 with seven**, and two annotators gave the best F1 ([South et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768/)).

Warnings alone do not work: anchoring persisted despite awareness prompts ([Akter et al. 2025](https://aclanthology.org/2025.bea-1.34/)).

**Cross-family review removes one bias but not correlated error.**

- LLM judges prefer their own outputs, and the preference grows linearly with how well they recognise them ([Panickssery et al. 2024](https://arxiv.org/abs/2404.13076)).
- They also favour low-perplexity, familiar text, whoever wrote it ([Wataoka et al. 2024](https://arxiv.org/abs/2410.21819)).
- Across more than 350 LLMs, models agreed 60% of the time when both erred on one leaderboard dataset. "Larger and more accurate models have highly correlated errors, even with distinct architectures and providers" ([Kim et al. 2025](https://arxiv.org/abs/2506.07962)).
- Model mistakes grow more similar as capability rises ([Goel et al. 2025](https://arxiv.org/abs/2502.04313)).
- Across four open-weight families, judges gave their own family a **3.4–8.4 point** preference. **55.4%** of pairwise judgments reversed when the order of the two options was swapped [2026 preprint] ([Awuni et al. 2026](https://arxiv.org/abs/2609.17857)).
- Panels of judges from disjoint families show less intra-model bias than one large judge ([Verga et al. 2024](https://arxiv.org/abs/2404.18796)).

**Seeded known-answer items are standard practice, but thin on evidence for span review.**

- Only 9% of surveyed dataset papers used control questions ([Klie et al. 2024](https://arxiv.org/abs/2307.08153)).
- Vendor guidance puts gold sets at 150–300 items, seeded at 5–10% of volume [vendor claim] ([AI Taggers](https://aitaggers.com.au/blog/gold-set-consensus-qa-annotation)).
- A 2025 study found that annotators who answer golden questions correctly are also more accurate on regular items [search summary] ([arXiv 2505.19134](https://arxiv.org/html/2505.19134v1)).

No study was found that measures how often reviewers catch planted errors in span annotation. None tests LLM keep/fix/reject verdicts shown to humans, and none measures anchoring in Vietnamese annotators.

### Inference: one blind queue, commit-then-reveal, and seeds on both sides

**One blind queue.** Run every human review of dev, test and test_ood records through a single randomised queue. Reviewers should not be able to tell a flagged record from a passed one, a seed or an agreement item. Each record goes through three stages:

1. **Blind marking.** The reviewer marks PII and secret spans from the raw text. Generator spans, the LLM verdict and the writer's identity are hidden. Only non-default attributes are set.
2. **Diff against gold.** The tool overlays the generator's gold spans and requires a decision and an error code on every difference.
3. **Reveal (flagged records only).** After the reviewer commits, the tool shows the LLM's verdict, span pointer and proposed fix. The reviewer may revise, but must give a reason code: accept-LLM, keep-mine or both-wrong.

Log each stage separately. That gives a per-reviewer measure of anchoring: the share of decisions that move toward the generator at the diff stage, and toward the LLM at the reveal stage. The human's blind judgments on flagged records also give an unanchored estimate of the LLM's flag precision.

South et al.'s identical per-annotation times suggest that marking from raw text costs little more than correcting, though the pilot should confirm this. If the reveal stage proves too slow in dev, fall back to revealing only the location and category of the LLM's concern. Never pre-fill its corrected text: that is the presentation the evidence ranks riskiest.

**Correlated misses.** A cross-family reviewer shares the blind spots of strong LLMs. So stratify the residual sample by writer family, which fixes the reviewer family, and report results per cell, so a weak pairing cannot hide in the pooled figure.

**Seeds on both sides.** Plant the same kinds of errors in copies of adjudicated records and send the copies both to the LLM reviewer and to the human queue. This measures the LLM's recall per error type and per writer–reviewer cell, which nothing else in the design reveals. Concentrate seeds on:

- the confusable label pairs above;
- dropped dual roles;
- untagged secrets;
- boundary shifts that absorb a prefix such as `SĐT:` or `CCCD`.

**Two cheap LLM-side checks.**

- Re-run the reviewer on a subset with the spans in shuffled order, and send any self-inconsistency to humans.
- If the pilot shows weak recall on missed spans, add the second non-writer family as another reviewer and send a record to humans when either reviewer flags it (an OR rule).

LLM calls cost orders of magnitude less than human time. Kasner et al. priced Claude 3.7 Sonnet at about $10.5 per 1,000 outputs against about $500 for crowdworkers ([Kasner et al. 2025](https://arxiv.org/html/2504.08697v4)). The real constraint is the extra flagged records humans must then review. Agreement between two LLM reviewers is not independent confirmation, so it never replaces the blind human sample.

**Keep the regex redactor out of the review until gold is frozen.** If reviewers mostly inspect spans where the redactor disagrees with gold, gold drifts toward the redactor and the redactor's blind spots stay unlabelled. In a team of two to four, the regex developers will probably also review. Where possible, give test_ood to reviewers who did not write the patterns, and disclose any overlap on the card.

## Per-label strict span F1, not kappa, should decide what returns to the guide

### Evidence: span F1 is the standard, and pooled scores hide weak labels

**Why F1 rather than kappa.** Kappa needs a count of negative cases, which span marking does not have. As negatives grow, the average pairwise F1 equals positive specific agreement, and κ approaches it [abstract only] ([Hripcsak & Rothschild 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1090460/)). On the same 100 sentences, κ was 0.82 over all tokens and 0.67 over annotated tokens only, while pairwise F1 was 0.95 ([Brandsen et al. 2020](https://aclanthology.org/2020.lrec-1.562/)). PhoNER_COVID19 adopted entity-span F1 as its agreement measure for Vietnamese for this reason ([Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)).

**Caveats.**

- F1 is pairwise and not chance-corrected ([Klie et al. 2024](https://arxiv.org/abs/2307.08153)).
- "Agreement is no panacea": it shows the process is reliable, not that the labels are right. Compute it per label and per annotator pair (same source).
- A chance-corrected coefficient that covers both boundaries and labels exists: γ, implemented in `pygamma-agreement` ([Mathet et al. 2015](https://aclanthology.org/J15-3003/); [Titeux & Riad 2021](https://joss.theoj.org/papers/10.21105/joss.02989)). Few NER or PII corpora report it.

**Matching mode changes the number, and pooled figures hide weak categories.**

- **i2b2 2014 de-identification corpus** ([Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)):
  - Agreement was entity micro F1 **0.895** and token micro F1 0.930, computed annotator against adjudicated gold.
  - Per category: EMAIL 1.0, PHONE 0.936, NAME 0.957 and DATE 0.949. But ID NUMBER 0.540, HEALTH PLAN 0.167 and BIO ID 0.032, losses the authors attribute to confusable ID subtypes.
- **CEGS N-GRID**, under the same guidelines: strict F1 **0.851** against overlap F1 0.913. The drop came mostly from missed PHI ([Stubbs et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705537/)).
- **TAB**: entity-type agreement was 0.75 under exact spans and 0.80 under partial matching. Its "confidential" attribute showed **0.97 raw agreement but κ 0.30**, because more than 96% of entities carried one value ([Pilán et al. 2022](https://arxiv.org/abs/2202.00443)). This is the prevalence paradox: when one category dominates, kappa can be low even though observed agreement is high ([Artstein & Poesio 2008](https://aclanthology.org/J08-4004/)).
- **REDACT**: two validators of synthetic PII agreed 96.4% raw. Sensitivity tier was the only weak field, at κ 0.25 [2026 preprint] ([Vats et al. 2026](https://arxiv.org/abs/2606.19881)).

**Thresholds are conventions.**

- **0.8:** CL practice reads K > 0.8 as good and 0.67–0.8 as tentative. Krippendorff called even α = 0.800 "a pretty low standard" ([Artstein & Poesio 2008](https://aclanthology.org/J08-4004/)).
- **90%:** OntoNotes revised sense groupings below 90% agreement ([Hovy et al. 2006](https://aclanthology.org/N06-2015/)).
- **0.92:** PhoNER annotators had to reach F1 ≥ 0.92 on embedded gold ([Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)).

Klie et al. stress that such cut-offs have "no theoretical foundation" and should be justified.

**Adjudication.**

- **Who adjudicates.** Gold standards are standardly built by multiple annotators followed by adjudication by a senior annotator ([LDC 2006](https://aclanthology.org/L06-1332/)).
- **Decision-point adjudication.** LDC resolves one kind of decision at a time (is there a mention, its extent, its type), which raised adjudicator throughput (same source).
- **Reading for misses.** i2b2's adjudicator also "read the records for any missed PHI" ([Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)).
- **Consistency script.** i2b2 then ran a script that finds text tagged in one place but not another, re-running it "until no further missed PHI were found" (same source).
- **Parallel or serial review.** The same team found neither parallel nor serial (second-reviewer) annotation more effective (same source).
- **Detecting inconsistencies.** Model-based error flaggers perform poorly on inconsistencies; surface-form methods such as label entropy catch them ([Klie, Webber & Gurevych 2023](https://arxiv.org/abs/2206.02280)).
- **Fixing error classes.** When CleanCoNLL found a class of error, such as inconsistently labelled time zones, it clarified the guideline and corrected every instance in the corpus ([Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)).
- **Current practice.** 46% of dataset papers do not report adjudication clearly. Klie et al. recommend publishing each annotator's raw annotations next to the adjudicated layer ([Klie et al. 2024](https://arxiv.org/abs/2307.08153)).

### Inference: a seven-part agreement report and a 0.8 rule that respects its confidence interval

The metric suite below combines the precedents above. Agreement is always computed annotator against annotator, on records both annotated from raw text.

| Metric | Matching | What it diagnoses | Precedent |
|---|---|---|---|
| Strict span F1, per label and micro, with record-bootstrap 95% CI | identical offsets and identical label set | the 0.8 gate | PhoNER, Brandsen, CEGS strict |
| Relaxed span F1, per label | overlap and same label | the strict–relaxed gap is boundary disagreement | CEGS overlap, TAB partial |
| Boundary-only F1 | exact offsets, label ignored | extent rules separated from type | SemEval-2013 modes ([Segura-Bedmar et al.](https://aclanthology.org/S13-2056/)) |
| Label confusion matrix | overlapping span pairs | confusable IDs (NATIONAL_ID/DRIVER_LICENSE, TAX_CODE/SOCIAL_INSURANCE/PHONE, BANK_ACCOUNT/PHONE) | i2b2 ID subtypes |
| Attribute agreement (`disclosed`, `form`, `owner`) | matched spans only | raw %, κ and prevalence together | TAB prevalence paradox |
| Layer scores | SECRET span F1; share of NEG tags confirmed non-PII | different error costs per layer | project-specific |
| Each annotator against adjudicated gold | per annotator | comparability with i2b2's figure, which is higher than pairwise | i2b2 |

**How to apply the 0.8 rule.** Apply the planned rule to per-label strict pairwise F1, with a confidence interval from bootstrapping over records, because spans cluster within records. A label returns to the guide when its point estimate falls below 0.8.

The rule only counts for labels with **at least about 50 spans in the sample**. At an agreement of 0.85 [computed]:

| Spans in sample | 95% interval |
|---|---|
| 20 | about 0.64–0.95 |
| 50 | about 0.71–0.92 |
| 100 | about 0.77–0.91 |

Below 50 spans, enrich the sample or report the label as "not measured". Do not let it pass by default.

**Match the fix to the failure:**

- A large strict–relaxed gap means a boundary rule is missing. Fix the rule; do not loosen the matching.
- A filled cell in the confusion matrix means the context cues that separate two labels need worked examples.
- A recall gap between annotators means one person is missing a pattern. Retrain that person.

For regex-decidable labels, where formats are enforced, strict F1 below about 0.9 already signals a guide gap worth fixing, even above the 0.8 line. i2b2's email, ZIP and phone categories reached 0.94–1.0, though fax reached only 0.76.

**Composition of the 300.**

- **200 drawn at random** from the blind test and test_ood records, stratified by split and writer.
- **About 100 enriched records**, chosen so that each regex-decidable label, the SECRET layer, dual-role spans and `disclosed=false` cases approach 50 spans.

A purely random 300 would not get there. Test averages about 2.2 regex-label spans per record, so 300 records yield about 650 spans across 14 labels: roughly 46 per label on average, and far fewer for rare labels [computed].

**Two tranches of 150.** The first runs early in production, when most records are still unreviewed, so guide gaps can be fixed in time. The second runs late. It gives the headline figure under the frozen guide and doubles as a drift check.

**The random 200 do double duty.** Their independent double annotation also measures human error on the same records used to estimate residual error. Both annotators work from raw text in both tranches. Agreement measured after both saw the same generator spans would measure the spans, not the guide.

**Layers and attributes.**

- **Score each layer separately.**
- **Look-alike negatives (NEG).** The guide asks writers to tag "the first mention of each look-alike you use on purpose", which is the writer's intent and cannot be reproduced blind. Evaluate the NEG layer at the diff stage instead, as the share of NEG tags confirmed not to be PII. Count a NEG that is really PII as a layer error.
- **Dual roles** (stored as `alt_labels`) are label sets. Strict agreement requires identical sets; also report primary-label agreement and set Jaccard. No precedent was found for multi-label span agreement.
- **Attributes** (`disclosed`, `form`, `owner`): report raw agreement plus κ, with the class prevalence stated, and expect TAB's paradox wherever one value dominates.

**Adjudication procedure.**

1. **Adjudicator.** The guide owner adjudicates, as in i2b2 and PhoNER. Keep the adjudicator out of the pair being adjudicated where team size allows. With only two reviewers, record both independent versions first, then decide jointly, with the guide owner casting the deciding vote and logging the ruling.
2. **Order and blinding.** Adjudicate in LDC's decision-point order: is there a span, its extent, its label or label set, its layer, then its attributes. Hide annotator names.
3. **Re-read.** Read each adjudicated record once more for spans both annotators missed.
4. **Scripts after every batch**, re-run until they find nothing new:
   - i2b2's check for a value tagged in one place and untagged elsewhere. The guide's rule 1 requires every mention to be tagged.
   - A label-entropy check for the same surface or normalized value carrying different labels in different records.
5. **Error classes.** When a ruling exposes a class of error rather than one instance, change the guide and fix every instance across all splits.
6. **Release.** Publish both annotators' raw layers next to the adjudicated layer.

## Two calibration rounds and a frozen guide come before production

### Evidence: pilots on hard cases, gold-gated qualification and continuous refinement

**Pilots.** Pilot studies should start with a small team, beginning with the experts. Pilot data "should be selected to contain as many corner cases and difficult instances as possible", to avoid costly re-annotation later. The better annotators are trained, the higher agreement becomes, and early annotations tend to be inconsistent with later ones ([Klie et al. 2024](https://arxiv.org/abs/2307.08153)). Precedents:

- **PhoNER_COVID19 (Vietnamese)** ([Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)):
  - Two guideline developers double-annotated a 1,000-sentence pilot and reached **F1 0.88**.
  - A discussion session resolved conflicts and refined the guidelines.
  - Each production annotator's subset then embedded 100 gold sentences, and annotators revised their work until they reached **F1 ≥ 0.92** against them.
  - A final pass revisited every sentence.
- **Brandsen et al.:** two experts annotated about 100 sentences. The guideline was revised and re-tested to **0.94 F1**, and every unclear case met during production was added to the guide as an example ([Brandsen et al. 2020](https://aclanthology.org/2020.lrec-1.562/)).
- **OntoNotes:** each new sense grouping was tested on 50 double-annotated sentences and revised below 90% agreement ([Hovy et al. 2006](https://aclanthology.org/N06-2015/)).
- **CleanCoNLL:** the first relabelling round was fully double-annotated at **79.3% agreement**. The guide was then refined and the rest was single-annotated. Annotators marked cases of doubt (2.4%) and reported error classes "that may go beyond a single instance" ([Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)).
- **Centific multilingual PII annotation** ran Pilot, Training and Production phases [2025 preprint] ([Meena et al. 2025](https://arxiv.org/abs/2510.06250)):
  - Annotators needed a **≥85% qualification score** to enter production.
  - QA covered 100% of flagged cases in Pilot, 50–80% of disagreements in Training, and 10–15% of data in Production.
  - The team used targeted retraining on common error patterns and live FAQ sessions.
  - False-positive rates fell over the project; for pt-BR, from 0.015 to 0.0003.
- **TAB's training phase** had every annotator annotate the same cases, then compare results and resolve disagreements against the guidelines ([Pilán et al. 2022](https://arxiv.org/abs/2202.00443)).
- **The MATTER cycle**, with its "model-annotate-model-annotate" pilot sub-cycle, is described in Pustejovsky and Stubbs' annotation handbook [search summary] ([O'Reilly ch. 9](https://www.oreilly.com/library/view/natural-language-annotation/9781449332693/ch09.html)).

**Monitoring.**

- **Control items** with known answers estimate annotator performance, yet only 9% of surveyed papers used them, and only 8% reported giving annotators expert feedback ([Klie et al. 2024](https://arxiv.org/abs/2307.08153)).
- **Early performance:** in a study of about 9 million crowd annotations, workers' early performance predicted their later quality [search summary] ([Hata et al. 2017](https://arxiv.org/abs/1609.04855)).
- **Prompting LLMs:** removing the annotation guidelines from the prompt lowered LLM span F1, and chain-of-thought made one model under-annotate ([Kasner et al. 2025](https://arxiv.org/html/2504.08697v4)).

No source quantifies drift week by week for NER, or says how many calibration rounds span tasks typically need.

### Inference: calibrate the people and the LLM reviewer on the same adjudicated records

**Round 0 (guide owners).** The two guide owners independently annotate **about 60 dev records chosen to be hard**:

- every dual-role type;
- look-alikes next to real values, and secrets beside PII;
- OCR noise;
- JSON, CSV and log formats;
- Zalo and SMS abbreviations;
- test_ood-style formats;
- the two emoji records.

Compute strict and relaxed per-label F1, hold a disagreement session, and turn every disagreement into a rule or a worked example.

**Round 1 (all reviewers).** Everyone annotates a fresh **60 enriched dev records**. The target is strict micro F1 ≥ 0.90, with no well-populated label below 0.8. If the target is missed, revise the guide and repeat on 40 more records. Then freeze the guide as a tagged version and stamp that version on every review event.

**Qualification.** Each reviewer who is not a guide owner annotates **40 adjudicated Round 0 records** they have not seen. The bar is **strict F1 ≥ 0.90** against gold. That is slightly below PhoNER's 0.92, because these records carry attributes and three layers. Drawing calibration records from dev spends no test records and adds to dev's review coverage.

**LLM reviewer pilot.** Use the same material, before screening at scale:

1. Run the cross-family reviewer on the roughly 120 adjudicated calibration records plus about 100 seeded copies, with the full label guide in the prompt.
2. Measure flag precision and per-error-type recall for each writer–reviewer pairing.
3. Re-run half the records with the spans in shuffled order to measure self-consistency.
4. Revise the prompt once, then freeze its version.
5. If recall on seeded missed spans is below about 0.5, adopt the two-reviewer OR rule before production.

**Production monitoring.**

- Seed **5% silent known-answer items** (about 1 in 20).
- Track each reviewer's strict F1 on seeds and on the agreement sample, week by week.
- Re-insert a few of each reviewer's own earlier records to measure intra-annotator consistency.
- Check each reviewer's first 50–100 production records closely.
- Hold a one-hour sync each week that updates a living FAQ.
- Any rule change after production starts gets a version bump, a changelog entry, and a scripted search of the already-reviewed records the rule touches. A guide change is itself a named cause of drift.

## Three hundred passed test records plus a test_ood census bound residual error near 1%

### Evidence: exact bounds, two-phase designs, and why screener corrections fail at low prevalence

**Interval methods.**

- The textbook Wald interval has "erratic" coverage. Wilson or Jeffreys is preferred for small n, and Agresti–Coull for larger n ([Brown, Cai & DasGupta 2001](https://projecteuclid.org/euclid.ss/1009213286)).
- With zero events in n trials, **3/n** approximates the 95% upper limit (the rule of three; [Hanley & Lippman-Hand 1983](https://jamanetwork.com/journals/jama/article-abstract/389714)).
- When samples are clustered, the design effect 1 + (m̄ − 1)ρ shrinks the effective sample size ([PracTools vignette](https://cran.r-project.org/web/packages/PracTools/vignettes/Design-effects.html)).

**Acceptance sampling.** It frames a gate through the operating characteristic curve, producer's and consumer's risk, and average outgoing quality ([NIST/SEMATECH e-Handbook](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm)). An accept-on-zero (c = 0) plan suits a consumer-side rejectable quality level, not an AQL ([Minitab](https://support.minitab.com/minitab/help-and-how-to/quality-and-process-improvement/acceptance-sampling/supporting-topics/create-an-accept-on-none-cequals0-plan)).

**Correcting for an imperfect screener.**

- **Rogan–Gladen** adjusts an apparent prevalence for the screener's sensitivity and specificity ([epiR documentation](https://search.r-project.org/CRAN/refmans/epiR/html/epi.prev.html)). In simulations, "all of the traditional frequentist methods exhibited strong under-coverage" ([Flor et al. 2020](https://link.springer.com/10.1186/s12889-020-09177-4)).
- **Capture–recapture**, as used in software inspection, underestimates the number of errors: "When the number of inspectors is below 4, no model is sufficiently accurate and underestimation may be substantial" ([Briand et al. 2000](https://ehealthinformation.ca/web/default/files/wp-files/isern-97-22.pdf)).
- **Prediction-powered inference** combines model predictions on many items with a small gold sample and gives valid intervals ([Angelopoulos et al. 2023](https://arxiv.org/abs/2301.09633)).
- **Confidence-driven inference** used LLM confidence to cut the human labels needed by over 25% while keeping valid intervals ([Gligorić et al. 2024](https://arxiv.org/abs/2408.15204)).
- **Anytime-valid sequential auditing** reportedly needs "substantially fewer audits" [2026 preprint] ([ATLAS](https://arxiv.org/abs/2610.33262)).

**Test-set noise moves scores and sometimes rankings.**

- Test sets average at least 3.3% label errors across 10 benchmarks. Close models swap ranks after the share of mislabelled test items rises by 5–6 points ([Northcutt et al. 2021](https://arxiv.org/abs/2103.14749)).
- In CoNLL-2003, correcting nearly 8% of test labels changed every entry's F1 by at most about 0.01 and left the ranking unchanged ([Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16/)).
- In CleanCoNLL, the share of a strong model's apparent errors that were really annotation errors fell from 47% to 6–7% after cleaning ([Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)).

### Inference: sample sizes, estimators and escalation gates for vipii

**Unit of sampling.** Sample whole records, report both record-level and span-level rates, and stratify by split and writer. The headline should be the exact one-sided 95% upper bound, because the sample comes from a small finite pool: hypergeometric, or Clopper–Pearson as an approximation. Give the point estimate and a two-sided Wilson interval alongside. Never use Wald, which collapses to [0, 0] at zero errors.

The table shows the bound on the **whole split's residual record-error rate after every found error is fixed** [computed]. It assumes about 12–13% of records are flagged, which leaves passed pools of 803 (test), 281 (test_ood) and 841 (dev).

| Split and sample drawn from the passed pool | 0 errors found | 1 | 2 | 3 |
|---|---|---|---|---|
| test, n = 150 | 1.52% | 2.38% | 3.14% | 3.79% |
| test, n = 200 | 1.08% | 1.63% | 2.17% | 2.71% |
| **test, n = 300 (recommended)** | **0.65%** | **0.98%** | **1.30%** | **1.63%** |
| test_ood, n = 100 | 1.84% | 3.07% | 3.99% | 4.60% |
| test_ood, n = 150 | 0.92% | 1.53% | 2.15% | 2.45% |
| **test_ood, census of all 326 (recommended)** | no sampling residual; only the errors humans miss | | | |
| dev, n ≈ 143 (the planned 15%) | 1.57% | 2.51% | 3.35% | 4.08% |

**Test: 300 passed records.** Draw them as about **100 per writer family** and weight each stratum by its size in the estimator. Equal allocation guarantees a usable estimate for every writer–reviewer cell. Neyman allocation barely helps when all error rates are small: in the research notes' example the overall standard error only fell from 0.67 to 0.65 points [computed].

**Test_ood: review everything.** The passed pool is about 280 records. Going from a 150-record sample to a census costs roughly 10 extra hours. It removes sampling error from the split whose per-label counts (20–27 spans) are most fragile. The census plus the 300 test records also clear Klie et al.'s "500 or the whole dataset" floor.

**Dev: keep the planned 15% sample.** Dev drives regex development rather than the reported score, and a bound near 2% is adequate for that.

**Correcting for the imperfect LLM screener.** Flagged records form a census and passed records a random sample, so the design is two-phase sampling with the screen result as the stratifier. The estimators below are standard double-sampling forms (Cochran, ch. 12). Notation:

- N = records in the split;
- N_P = records the LLM passed;
- e_F = confirmed errors among flagged records;
- x = errors found among the n sampled passed records.

The estimators:

- pre-review error count: `Ê = e_F + N_P·x/n`;
- residual errors after fixes: `R̂ = (N_P − n)·x/n`;
- LLM sensitivity: `Ŝe = e_F / Ê`;
- LLM flag precision: `e_F / N_F`, where N_F is the number of flagged records.

**Worked example (hypothetical counts) [computed].**

| Quantity | Value |
|---|---|
| Records flagged in test | 120 of 923 |
| Flagged records with a confirmed error | 40 |
| Passed records sampled | 200 of 803 |
| Errors found in the sample | 3 |
| Pre-review error rate | 5.64% |
| Residual after fixes, point estimate | 0.98% |
| Residual after fixes, upper bound | 2.71% |
| Weighted LLM sensitivity | 0.77 (bounds 0.59–0.89) |
| Naive sensitivity, e_F/(e_F + x) | 0.93 |

**Do not report the naive sensitivity.** It ignores that only some passed records were checked; the weighted estimate fixes that (verification bias).

**Rogan–Gladen is the wrong tool here.** It is needed only for pools nobody verified, and it is unstable at low prevalence. In the notes' example, 10% apparent flags with Se 0.77 and Sp 0.91 give a true rate of 1.2%, with an interval of 0–5.1%. Moving Sp from 0.90 to 0.95 moves the estimate from 0% to 7% [computed]. Prediction-powered inference also adds little: it suits uniform human samples, and with every flagged record verified, the stratified estimator already uses the screener's information.

**Correcting for imperfect humans.** "Residual error" is measured against human labels, so humans need a correction too. If reviewers catch a fraction d of seeded errors, the errors they missed are about found × (1 − d)/d. For example, 20 errors found in the test_ood census with d = 0.85 implies about 3.5 missed records, or 1.1% of the split [computed, hypothetical]. Report the corrected figure next to the uncorrected one, with a caveat: seeded errors may be easier or harder to see than natural ones.

**A capture–recapture check.** Use the double-annotated random 200 for a two-reviewer capture–recapture estimate, and treat it as a lower bound only. Two reviewers are too few, and their misses are positively correlated.

**Span-level rates.** Compute the span-level rate as a ratio estimator, `Σe_i / Σm_i` (span errors over gold spans), with a variance that accounts for clustering. Spans cluster within records. At within-record correlations of 0.05, 0.2 and 0.5, 300 test records (about 650 regex spans) are worth only about 590, 460 and 320 independent spans [computed].

**Escalation gates.** Use the same sample for gates rather than formal ANSI/ISO tables. Those tables assume a continuing series of lots, and at code letter J (n = 80) a c = 2 plan accepts a 3%-defective test set 57% of the time [computed].

- **Per writer stratum:** if a writer's ~100 sampled passed test records contain **three or more errors**, review that writer's whole passed pool. The stratum's upper bound is then above 4.5%. The trigger fires 8%, 58% and 88% of the time at true error rates of 1%, 3% and 5% [computed].
- **Pooled test:** if the pooled one-sided bound exceeds 2% (five or more errors in 300), extend the sample.
- **Why not c = 0:** a c = 0 plan with n = 150 would reject a 1%-defective pool 78% of the time [computed]. At realistic LLM-label quality it acts as a trigger for 100% review.

**Per-label scores.** Report each label's precision, recall and F1 with a record-bootstrap interval, plus a label-noise band. A label with k gold spans moves by 1/k per gold error: about 4–5 points for test_ood's small labels, and under a point for test labels averaging roughly 140 spans.

**Do not "fix" test gold by auditing only where the redactor disagrees.** Each correction that kind of audit makes, whether adding a span the redactor found or removing a gold span it missed, favours the redactor. The errors that hurt it stay invisible, so selective fixing biases measured scores upward. When any source reveals an error class, use a class-wide, guide-driven search of all splits instead.

## Error codes, a thin review page, and roughly 135–210 reviewer-hours

### Evidence: taxonomies, tool capabilities and throughput anchors

**Error taxonomies.**

- **MUC scoring** distinguishes correct, partial, incorrect, missing and spurious fills ([Chinchor & Sundheim 1993](https://aclanthology.org/M93-1007/)).
- **Reiss et al.** coded corrected errors as Tag (wrong type), Span (wrong boundaries), Both, Wrong (spurious), Sentence and Token. Tag errors were the most frequent, at **48%** ([Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16/)).
- **Centific's PII rubric** used a drop-down of missing labels, wrong labels and incorrect span, which fed per-annotator quality dashboards [2025 preprint] ([Meena et al. 2025](https://arxiv.org/abs/2510.06250)).

**Tools (as of December 2026).**

- **INCEpTION 42.6** (2026-12-08, Apache-2.0) is the only free self-hosted tool found with all of these built in ([INCEpTION 42.6 guide](https://eclipse-inception.github.io/releases/42.6/docs/user-guide.html)):
  - span-layer features;
  - curation with automatic pre-merge and anonymized curation;
  - "annotators per document" assignment;
  - span-aware agreement, including Krippendorff's unitizing alpha and γ.

  Its catches: layers default to token granularity, offsets are UTF-16 code units, and a "Trim annotations" repair can move boundaries.
- **Potato 2.16.1** (GPL-3.0) is a strong newer option ([Potato](https://github.com/davidjurgens/potato); [span docs](https://www.potatoannotator.com/docs/annotation-types/span-annotation); [gold docs](https://www.potatoannotator.com/docs/guides/gold-standards-and-attention-checks)):
  - stores spans as character offsets;
  - supports per-span attributes since 2.15.0;
  - offers silent gold items, agreement and adjudication;
  - released three times in nine days, so pin a version.
- **Label Studio Community** lacks overlap configuration, agreement metrics and a reviewer workflow ([Label Studio editions](https://labelstud.io/guide/label_studio_compare)). It also trims spaces unless `white-space: pre-wrap` is set ([Text tag](https://labelstud.io/tags/text)).
- **Argilla 2.x** is in maintenance mode ([commit cf3278a](https://github.com/argilla-io/argilla/commit/cf3278a271c7b5fb0059e7947b47f821da4c0b38)).
- **doccano** silently drops overlapping spans on import ([labels.py](https://github.com/doccano/doccano/blob/master/backend/data_import/pipeline/labels.py)).
- **Prodigy** is commercial: $490 per seat in packs of five ([Prodigy](https://prodi.gy/buy)).

**Project data (team scan).** The text is all NFC with no combining marks. 2 records contain emoji (non-BMP characters), 1,820 contain newlines and 288 contain double spaces. No spans overlap, and 92 spans carry `alt_labels`.

**Throughput anchors.**

| Source | Task | Reported time |
|---|---|---|
| [Dorr et al. 2006](https://pubmed.ncbi.nlm.nih.gov/16685332/) | manual de-identification of clinical notes, ~7.9 PHI per note | **87 s per note** |
| [South et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768/) | clinical de-identification, with or without pre-annotation | **13.7 s per annotation** |
| [Trienes et al. 2020](https://ar5iv.labs.arxiv.org/html/2001.05714) | double annotation with pre-annotation, ~356-token documents | **3.7 min per document** |
| [Pilán et al. 2022](https://arxiv.org/abs/2202.00443) | TAB court cases | about 22 min per case (~800 h total) |
| [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/) | i2b2 longitudinal record sets | 310 h for 602 annotations |

**Fatigue and pay.**

- **Fatigue:** the evidence is mixed. One project used 45–50 minute blocks with 10–15 minute breaks [search summary; 2026 preprint] ([BanglaMemeX](https://arxiv.org/pdf/2609.08029)).
- **Pay floor:** Vietnam's Region I minimum wage from 2026-01-01 is **VND 25,500 per hour** ([Decree 293/2025](https://english.luatvietnam.vn/decree-no-293-2025-nd-cp-dated-november-10-2025-of-the-government-prescribing-minimum-wage-levels-applicable-to-employees-working-under-labor-contra-418212-doc1.html)).

### Inference: the codes, the tool, and the budget

**Error codes.** Reviewers record one code per difference, plus the guide section it relies on. Severity separates errors that change per-label evaluation (S1) from attribute-only errors (S2) and record-level issues (R). The codes extend MUC, Reiss and Centific with project-specific layers. No published taxonomy covers attribute errors or PII/secret layer confusion.

| Code | Meaning | Severity |
|---|---|---|
| MISS | PII or secret present but untagged, including untagged repeats (guide rule 1) | S1 |
| SPUR | tagged as PII but not PII | S1 |
| LABEL | right span, wrong label | S1 |
| LABEL-SET | dual role missing or extra | S1 |
| BOUND | boundary too wide or narrow, e.g. `SĐT:`, `+84` or punctuation inside the span | S1 |
| SPLIT/MERGE | one value split into several spans, two merged, or `form: split` misused | S1 |
| BOTH | label and boundary both wrong | S1 |
| LAYER | PII, SECRET or NEG layer confused | S1 |
| INCONSIST | same value or format labelled differently in another record | S1 |
| ATTR | `form`, `disclosed`, `owner` or `normalized` wrong | S2 |
| FORMAT | value escaped validation (checksum, province code) | S2 |
| REAL | value plausibly belongs to a real person or organization | R (reject or replace) |
| TEXT | unnatural Vietnamese, wrong diacritics, implausible context | R (logged apart from span metrics) |
| GUIDE | the guide does not decide the case | escalate |

**Tool: build a thin custom review page.** Back it directly with the project's JSONL and Python tooling. Three reasons:

- The protocol's core sequence is not a built-in feature of any tool reviewed: blind marking, then a diff with mandatory codes, then a reveal of the LLM verdict. Every tool would need one project per stage.
- The schema carries five to seven attributes per span plus `alt_labels`, and only exact code-point offsets survive the round trip safely.
- For two to four people, assignment can be a static list. Per-label span F1 is a short script, with `pygamma-agreement` available if γ is wanted.

If building is not feasible, **INCEpTION is the best fallback**. Set character granularity, convert UTF-16 offsets, never run Trim, and use anonymized curation for adjudication. Whatever the tool, run a round-trip test before production:

1. Import 20–30 records, including the 2 emoji records, the longest records, and records with double spaces and newlines.
2. Export them without edits.
3. Assert identical text and identical start, end, label and attributes for every span, negative and secret, plus `text[start:end] == span.text` and NFC text.

**Hours.** Per-tag decision times of about 11–14 s, applied to about 5.6 PII-plus-secret tags per record, give 1–1.3 minutes to mark a record from scratch. Records have a median of 105 tokens and about 11 gold tags including negatives to diff. That suggests **3–4.5 minutes per record**. The long and extra-long records (about 15%) take several times longer.

The table assumes a 10–15% LLM flag rate [computed]:

| Block | Volume | Person-hours |
|---|---|---|
| Round 0 calibration and disagreement session | 2 guide owners × 60 records | 16 |
| Round 1 calibration and session | 3–4 reviewers × 60 records | 22–30 |
| Qualification | 1–2 reviewers × 40 records | 3–5 |
| Blind production queue (test flagged, 300 test sample, 326 test_ood, dev flagged, ~140 dev sample) | ~950–1,050 records | 48–79 |
| Reveal stage on flagged records | ~220–330 records | 4–6 |
| Second independent pass on the agreement sample | 300 records | 15–23 |
| First pass on enriched records not already queued | 0–100 records | 0–8 |
| Seeds | ~50 items | 3–4 |
| Adjudication and escalations | 300 plus ~50 | 6–10 |
| Consistency-script sweeps and re-checks after guide changes | — | 5–10 |
| Weekly syncs over four weeks | 3–4 people | 12–16 |
| **Total** | | **~135–210** |

This is above the research notes' 70–130-hour single-pass estimate. The difference is the test_ood census, dev review, seeds and meetings.

**Calendar.** Three reviewers working about 3 focused hours a day need **15–23 working days**; four need 11–17. Schedule 45–60 minute blocks, and watch time per record and seed accuracy for drift rather than assuming a fixed fatigue limit.

**Pay.** Pay hourly, not per record, so speed is not rewarded over care. At an assumed 3–4× the legal floor, 135–210 hours costs roughly **VND 10–21 million** [computed; the multiplier is an assumption].

## Log every decision so the card can report what no synthetic PII card has

### Evidence: what the frameworks ask, and what comparable datasets disclosed

**What the frameworks ask.**

- **Datasheets for Datasets** asks how labels were produced and validated, who took part and how they were paid, whether raw pre-label data was kept, and what errors or noise remain. It advises reading these questions before labelling starts ([Gebru et al.](https://arxiv.org/abs/1803.09010)).
- **Data Statements** ask for the demographics, native language and training of annotators *and* guideline developers ([Bender & Friedman 2018](https://aclanthology.org/Q18-1041/)).
- **The Hugging Face card template** asks about the annotation process, inter-annotator statistics and validation. Its "Who are the annotators?" covers people *or systems* ([HF template](https://raw.githubusercontent.com/huggingface/huggingface_hub/main/src/huggingface_hub/templates/datasetcard_template.md)).
- **Croissant RAI** has separate fields for human annotation (`rai:dataAnnotationProtocol`, `rai:annotationsPerItem`, `rai:annotatorDemographics`, `rai:dataAnnotationAnalysis`) and machine annotation (`rai:machineAnnotationTools`). It has no synthetic-data field ([Croissant RAI](https://docs.mlcommons.org/croissant/docs/croissant-rai-spec.html)).
- **NeurIPS 2026** replaced its Datasets & Benchmarks track with an Evaluations & Datasets track. That track requires Croissant files with hand-added RAI fields ([NeurIPS 2026 E&D CFP](https://neurips.cc/Conferences/2026/CallForEvaluationsDatasets)), and submissions missing them "will be flagged during review" ([NeurIPS blog](https://blog.neurips.cc/2026/05/04/responsible-ai-metadata-requirements-for-the-evaluations-and-datasets-track-neurips-2026/)).
- **ACL's Responsible NLP checklist** asks for annotator instructions, recruitment and pay, consent, ethics review, demographics, and any use of AI assistants ([ARR checklist](https://aclrollingreview.org/responsibleNLPresearch/)).

**Comparable datasets.**

- **Human-built corpora** report their process in detail:
  - i2b2 gives agreement against adjudicated gold and a final read-through count of six missed PHI ([Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)).
  - TAB gives hours, review coverage (43% of document annotations), its pre-annotator, and human edit rates on pre-annotations ([Pilán et al. 2022](https://arxiv.org/abs/2202.00443)).
  - PhoNER gives pilot agreement, the qualification threshold and pay per sentence ([Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)).
- **Synthetic PII datasets** name their generators but report no human review, agreement or measured error rate:
  - ai4privacy: Llama 3.1/3.3 ([ai4privacy card](https://huggingface.co/datasets/ai4privacy/open-pii-masking-500k-ai4privacy));
  - Gretel: Navigator on mistral-nemo, with only "automated validation" ([Gretel card](https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1));
  - SPY: Llama-3-70B plus Faker, presented as needing no human supervision ([Savkin et al. 2025](https://aclanthology.org/2025.naacl-srw.23/)).
- **LLM-annotation guidance** stresses naming the model, keeping the prompts, and validating against humans ([Törnberg 2024](https://arxiv.org/abs/2402.05129)).

### Inference: five logs, and a card that makes the LLM reviewer measurable

Every number on the card has to be logged per record, per reviewer and per stage while the review happens. It cannot be reconstructed afterward. Keep five logs in the repository, with pseudonymous reviewer ids:

| Log | One row per | Key fields | Feeds on the card |
|---|---|---|---|
| Review event log (append-only) | record × review stage | record id and split; writer family, model id, prompt version and wave; validator results; LLM reviewer model id, prompt version, verdict, span pointers, categories and self-consistency result; queue type (flagged, sample, census, agreement A or B, seed, calibration) with sampling frame and random seed; reviewer id; guide version; active time; blind spans; each diff decision with code and severity; post-reveal decision and reason code; final keep/fix/reject; naturalness flag; note | coverage, edit rates, flag precision, LLM sensitivity, residual rates, anchoring flip rates, hours |
| Adjudication log | disagreement | both versions, decision point, ruling, guide section, whether it created a rule, adjudicator id | agreement figures, adjudication rule, guide changes |
| Seed registry | seeded copy | base record, planted error type and location, whether each human and each LLM caught it | human vigilance d, LLM recall per error type and cell |
| Guideline changelog | rule change | version, date, change, rationale, triggering records, decider, re-check scope, records changed | revision count, stability |
| Reviewer register | reviewer | role (guide author, dataset author, regex developer, external), native language and dialect region, relevant training, qualification score, hours, pay basis, consented demographics | annotator section |

**Card contents.** The card should report:

- **Generators.** The three writer families with exact model ids and their share of each split.
- **Machine annotators.** The validators (rule set and pass/fail counts) and the LLM reviewer or reviewers, with model id, prompt version, flag rate, flag precision, and **weighted sensitivity with bounds per writer–reviewer cell**.
- **Human review coverage.** Coverage by split and by queue, and annotations per item.
- **Process.** The blind-first protocol, the versioned guide, the tool and the qualification threshold.
- **Agreement.** The seven-part agreement report, stating explicitly that annotators worked from raw text.
- **Adjudication.** The adjudication rule, with both annotators' raw layers published.
- **Edit rates.** TAB-style rates: the share of generator spans that humans inserted, deleted, relabelled or re-bounded.
- **Residual error.** For each split, record-level and span-level rates, each with a point estimate, an exact one-sided bound and a Wilson interval. Break them down by writer stratum and error code, and give the vigilance-adjusted variant.
- **Per-label noise.** The label-noise note for small labels.
- **People.** Annotator background, including overlap with guide authors and regex developers, plus hours and pay basis.
- **Limitations.** Synthetic text, generator artifacts, no evaluation on real Vietnamese text, fictional values that could coincide with real ones, and research use.
- **Maintenance.** An errata and versioning plan.

Mirror these into the Croissant RAI fields by hand. Measured LLM-reviewer sensitivity and a sampled residual bound would make the LLM step measurable rather than merely declared. The closest precedents are a 25-record missed-PII audit [2026 preprint] and a 95.8% confirmation rate [vendor claim]; neither gives a sampled bound on accepted records.

## Recommended protocol, step by step

The steps below put the inferences above into execution order. Sizes assume a 10–15% LLM flag rate. Thresholds are the team's recommendations, anchored on the cited precedents.

| # | Step | Size and who | Done when |
|---|---|---|---|
| 1 | **Build and verify the review page and logs.** Blind marking, then diff with mandatory codes, then reveal for flagged records; append-only logs; NFC and `text[start:end]` assertions | one developer, about 2–4 days | the round-trip test on 20–30 hard records (2 emoji, double spaces, newlines, longest) changes nothing |
| 2 | **Round 0 calibration.** Guide owners annotate hard dev records from raw text; compute per-label strict and relaxed F1; hold a disagreement session | 2 guide owners × ~60 records | every disagreement is a rule or worked example in the guide |
| 3 | **Round 1 calibration.** All reviewers annotate fresh enriched dev records; then tag the frozen guide version | 3–4 reviewers × ~60 records (+40 if repeated) | strict micro F1 ≥ 0.90 and no well-populated label below 0.8 |
| 4 | **Qualification.** Each non-owner reviewer annotates unseen adjudicated Round 0 records | 40 records per reviewer | strict F1 ≥ 0.90 against gold; otherwise retrain and retest |
| 5 | **Build seeds.** Plant MISS, BOUND (prefix, one syllable), LABEL on confusable pairs, LAYER (NEG↔PII, untagged secret), LABEL-SET and `disclosed` flips into copies of adjudicated records; register every one | ~50 for the human queue, ~100+ for the LLM | the seed registry is complete; no seed touches a real record |
| 6 | **LLM reviewer pilot.** Run the cross-family reviewer with the full guide on adjudicated calibration records plus seeds; re-run half with shuffled span order; revise the prompt once and freeze it | ~120 records + ~100 seeds | flag precision and per-error-type recall known per writer–reviewer cell; adopt the OR rule with a second family if seeded-miss recall < ~0.5 |
| 7 | **Screen at scale.** Run the LLM reviewer on every dev, test and test_ood record; route fix, reject and self-inconsistent records to the flagged set | 2,205 records | every record has a logged verdict and prompt version |
| 8 | **Pre-register and draw samples.** Commit the sampling script and seed: test passed SRS of 300 (~100 per writer); test_ood census; dev flagged plus 15% of dev passed; agreement set of 200 random blind test/test_ood records plus ~100 enriched toward ≥50 spans per label | sampling frames fixed before review | the sample lists are committed to git |
| 9 | **Blind production queue.** One randomised queue mixing flagged, sampled, census, agreement-B and seed items; agreement tranche 1 (150) interleaved in week 1 | ~950–1,050 records + 300 second passes | queue empty; daily per-reviewer seed accuracy and time per record within bounds |
| 10 | **Tranche 1 agreement analysis.** Per-label strict and relaxed F1 with bootstrap CIs, confusion matrix, attribute agreement; fix the guide; sweep affected records | first 150 double-annotated records | each sub-0.8 label (with enough spans) has a guide fix and a completed re-check |
| 11 | **Continuous adjudication.** Guide owner adjudicates in decision-point order, names hidden; run the untagged-repeat and label-entropy scripts until no new finds; fix error classes across all splits | all disagreements and escalations | the scripts return nothing new |
| 12 | **Tranche 2 agreement and final gate.** Compute the headline agreement under the frozen guide; any label below 0.8 gets a guide revision and a targeted re-review of that label's spans in test and test_ood | remaining 150 records | every label with ≥50 spans has strict F1 ≥ 0.8, or a documented re-review |
| 13 | **Escalation gates.** Any writer stratum with ≥3 errors in its ~100 sampled passed test records gets full review of its passed pool; extend the test sample if the pooled bound exceeds 2% | per writer × split | gates are logged as passed or escalated |
| 14 | **Freeze gold and estimate.** Compute two-phase estimates per split: residual record and span rates with exact bounds and Wilson intervals, LLM weighted sensitivity and precision per cell, seed-based vigilance correction, a two-reviewer capture–recapture lower bound, and per-label noise bands | test, test_ood, dev | all figures are reproducible from the logs by script |
| 15 | **Release.** Write the card and Croissant RAI fields; publish the adjudicated layer, both raw agreement layers and the pseudonymous logs; strip seeds; open an errata process. Later error classes are fixed by class-wide search, never by redactor-disagreement audits alone | — | the card reports every item in the card list above |

## Conclusion

The weak point of this design is not the LLM reviewer's false flags. Humans see every flagged record, so those get caught. The weak point is its **silent, correlated misses**. Strong models from different providers err together, writer and reviewer families are drawn from the same three, and anchoring makes humans repeat whatever they are shown. That puts the centre of gravity in the blind sample and the seeds, not the flagged queue. The two changes that matter most for a per-label regex benchmark are reviewing test_ood in full and requiring about 50 spans before a label's agreement verdict counts. The decisions already made (300 sampled records, a 300-record agreement set, a 0.8 rule, 15% of dev) are about right in size. Without these two changes, though, they would misjudge the smallest labels, which are exactly the ones where one error moves recall by five points.

The design also turns unknowns into measurements. No published study measures LLM keep/fix/reject verdicts on span annotation, anchoring in Vietnamese annotators, or the within-record correlation of annotation errors. Every one of those numbers falls out of this protocol's logs. That is a reason to treat the first two weeks (calibration, the LLM pilot and tranche 1) as an experiment whose results can resize the rest. It is also why vipii's card could become the first synthetic PII dataset card to state, with an exact bound, how many errors its reviewers probably left behind.
