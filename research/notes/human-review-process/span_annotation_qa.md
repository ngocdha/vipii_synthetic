# Annotation quality assurance for span-level NER / PII annotation

Scope: double annotation, adjudication, calibration rounds, guideline iteration, span agreement metrics, error taxonomies, and known label-error rates. The target is a review protocol for a 2–4 person native-Vietnamese team checking a synthetic, span-annotated Vietnamese PII dataset (2,205 records; test + test_ood = 1,249 records; planned 300–500 record two-annotator agreement sample).

Source-access note: PMC article pages returned a CAPTCHA, so JAMIA/JBI papers were read through NCBI E-utilities (`efetch`). Full text was available for Stubbs & Uzuner 2015 (PMC4978170) and Stubbs, Filannino & Uzuner 2017 (PMC5705537). For Hripcsak & Rothschild 2005, Deleger et al. 2012 and Uzuner et al. 2007 only the abstracts were available. All ACL Anthology and arXiv papers were read in full text (PDF extraction). Items marked "2026 preprint" are arXiv preprints, not yet peer reviewed.

## Q1. How do established span-annotation projects structure annotation and review (single vs double annotation, adjudication, who adjudicates, feedback into guidelines)?

### Takeaway
The dominant gold-standard pattern for PII and de-identification corpora runs as follows. Two annotators work independently in parallel. One senior adjudicator (often a guideline author) resolves conflicts and also reads the text for entities both annotators missed. Script-based consistency checks then run repeatedly until they find nothing new. Small teams often double-annotate only a calibration or agreement subset and single-annotate the rest, with embedded gold items as a check. Projects that start from machine pre-annotations (TAB, CleanCoNLL, synthetic-PII benchmarks) still find that humans add or change roughly 5–25% of spans. Missed entities are the main thing human review exists to catch.

### Cited Findings
**i2b2/UTHealth 2014 de-identification corpus (closest PII analogue, older practice: 2013–2015)**
- Each patient's longitudinal records were annotated by two independent annotators working in parallel. There were 6 annotators in total, and each patient's record set was randomly assigned to two of them. — [Stubbs & Uzuner 2015, JBI (PMC4978170)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- The annotators were five MIT undergraduates and one senior researcher, none with medical training. All completed training and certification on handling authentic PHI first. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- Effort: 602 record annotations (301 patients, double annotated) took about 310 hours. Adjudication took "two months of part time effort" by one author. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- Adjudication used MAI (Multi-document Adjudication Interface), which shows where annotators agree and disagree. The adjudicator resolved conflicts and also "read the records for any missed PHI." — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- After adjudication, a script checked for PHI text annotated in one part of a record but not in another. The adjudicator added the missing annotations and re-ran the script "until no further missed PHI were found." Final read-throughs followed, by an author plus an MD and a medical assistant. The second read-through found only six missed PHI, all minor (e.g., "spring", an age under 90). — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- Before the main effort, the authors ran an experiment comparing parallel annotation (two annotators work separately) with serial annotation (the second annotator reviews the first annotator's work for missed PHI). They report neither method was more effective than the other. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- The same paper reports a prior study (South et al. 2014) in which pre-annotation by automated de-identification software "did not, in fact, improve inter-annotator agreement or significantly decrease the amount of time" annotators needed. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- Prior clinical corpora used other designs: Neamatullah et al. (2008) used three independent annotators, and Deleger et al. (2014) used double annotation. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- The 2016 CEGS N-GRID psychiatric corpus reused the 2014 guidelines and workflow: "We randomly assigned each record to two annotators, who worked in parallel," and one author adjudicated, "reading through the documents for any missed PHI." — [Stubbs, Filannino & Uzuner 2017, JBI (PMC5705537)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705537/)
- Guidelines were deliberately "risk-averse." For example, all ages were annotated, not only those over 89 as HIPAA requires, both to be safe and to produce more training examples. The full guideline is published as an appendix. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- The i2b2 2006 de-identification data was deliberately enriched with out-of-vocabulary surrogate PHI and with surrogates ambiguous with medical non-PHI terms. Ambiguous PHI "proved challenging" for systems. This is the clinical analogue of this project's look-alike negatives. — [Uzuner, Luo & Szolovits 2007, JAMIA (abstract)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1975792/)

**Text Anonymization Benchmark (TAB, 2022)**
- 12 law students annotated 1,268 ECHR cases over two months, about 800 hours in total (about 22 minutes per case), using a detailed guideline. — [Pilán et al. 2022, Computational Linguistics](https://arxiv.org/abs/2202.00443)
- Training phase: all annotators "annotate the same court cases, compare their outputs, and resolve any potential disagreements on the basis of the guidelines." — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)
- The process has five steps: (1) entity detection and typing, (2) masking decision (direct or quasi-identifier), (3) confidential-attribute flag, (4) coreference, (5) quality review. In step 5, students were paired to review each other's documents, using an auto-generated masked view in which all masked spans are replaced by `*`. — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)
- Pre-annotations came from an NER model plus heuristics. Even so, 18.23% of all entity mentions were inserted manually (±3.25% across annotators), and 23.89% were inserted or edited (±5.14%). — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)
- 274 documents have multiple annotators. The dev and test splits average 4.26 and 4.37 annotators per document. 956 document annotations (43%) were quality-reviewed by another annotator. — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)
- There was no adjudication. Because masking has several valid solutions, TAB "retains the masking choices of each annotator separately, without merging them into a single layer." — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)

**MUC/ACE/LDC and OntoNotes (older practice: 1990s–2006)**
- LDC's standard model is gold standard data "labeled for the same task by multiple annotators, and then adjudicated by a senior annotator to resolve discrepancies." Adjudication catches both *detection* mismatches (finding an instance) and *characterization* mismatches (describing it). It "provides insight into the nature of annotation discrepancies, and can suggest improvements to annotation guidelines and annotator training." — [LDC: Decision points for gold-standard annotation, LREC 2006](https://aclanthology.org/L06-1332/)
- LDC typically produced gold (adjudicated) files for all evaluation text but only for 10–15% of training data. In 2005 ACE required all training and evaluation data (over a million words) to be dually annotated and adjudicated. In 2004 adjudication had been left out of the training pipeline because it was "time-consuming and fatiguing." — [LDC, LREC 2006](https://aclanthology.org/L06-1332/)
- LDC's fix was decision-point adjudication. The adjudicator resolves one kind of decision at a time (Is there a mention? What is its extent? Its type? ...), which reduces cognitive load and raised adjudication throughput over 2004 rates. — [LDC, LREC 2006](https://aclanthology.org/L06-1332/)
- OntoNotes (word senses) used a loop: a 50-sentence sample is annotated by 2 people and immediately checked. If inter-tagger agreement is below 90%, the linguist revises the sense groupings. One person adjudicates. Coreference was entirely double annotated and adjudicated, and annotator-vs-adjudicated agreement was 91.8% (coreference) and 94.2% (appositives). — [Hovy et al. 2006, OntoNotes: The 90% Solution](https://aclanthology.org/N06-2015/)

**Vietnamese NER**
- PhoNER_COVID19: two guideline developers independently annotated a pilot of 1,000 randomly sampled sentences, reaching entity-span F1 = 0.88. A discussion session then resolved conflicts, identified complex cases and refined the guidelines. In phase 2, 10 undergraduate annotators each single-annotated a non-overlapping subset (paid 0.05 USD per sentence). Each subset contained 100 gold pilot sentences, and annotators had to revise their work until F1 ≥ 0.92 on those. A final pass revisited every sentence. — [Truong, Dao & Nguyen 2021, NAACL](https://aclanthology.org/2021.naacl-main.173/)
- PhoNER annotation was done at syllable level "for convenience," and the word-level variant was derived automatically with RDRSegmenter. Final size: 10,027 sentences, 34,984 entities, 10 types. — [Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)
- VLSP 2016 and 2018 NER: the overview paper's abstract describes the datasets and campaigns. No inter-annotator agreement or adjudication procedure could be retrieved (full text unavailable; see Gaps). — [Huyen et al., VLSP shared task: NER, JCC 2018](https://vjs.ac.vn/index.php/jcc/article/view/13161)

**Recent PII annotation and synthetic-PII benchmarks (2025–2026)**
- Centific multilingual PII annotation (13 locales, about 336 PII types) ran in three phases: Pilot (diagnostic, small volume, drives guideline updates and training material), Training (iterative feedback, targeted reviews, calibration), Production. Annotators needed a qualification score ≥85% to enter production. — [Meena et al. 2025, arXiv 2510.06250](https://arxiv.org/abs/2510.06250)
- In production every task went to at least two annotators. Tasks with inter-rater agreement of 85–100% (threshold locale-dependent) were accepted. Tasks below that went to arbitration by an expert reviewer, who picked the best submission as ground truth and corrected it. QA coverage: 100% of flagged cases in Pilot, 50–80% of disagreements in Training, and 10–15% of data in Production. — [Meena et al. 2025](https://arxiv.org/abs/2510.06250)
- REDACT (2026 preprint; synthetic, 25 languages, 13,427 records, with a `disclosed` boolean and stratified axes) relies on deterministic offset checking and release gates rather than full human review. Its human QA consisted of: two annotators validating 510 entities (10 per type) for type, span, disclosed flag, disclosure form and sensitivity tier; plus a separate 25-record audit of 521 entities for missed PII. — [Vats et al. 2026, REDACT, arXiv 2606.19881](https://arxiv.org/abs/2606.19881)
- PrivacyBench (vendor benchmark; fully synthetic; labels derived from the generation seed): annotators reviewed generated labels for 6 of 21 datasets (25,855 spans) and confirmed 95.8% exactly, then added spans the generator missed. The v2.5 key correction removed a net 2,539 spans (mostly ORG labels that did not belong). — [Tonic.ai PrivacyBench](https://www.tonic.ai/ai-model-benchmarks/privacy-bench)
- Survey of practice (591 dataset papers, 314 with human annotation): majority voting was the most common adjudication method (34%), manual curation was second (14%), and 46% did not report adjudication clearly or at all. The authors recommend publishing raw per-annotator annotations alongside the adjudicated corpus. — [Klie, Eckart de Castilho & Gurevych 2024, Computational Linguistics](https://arxiv.org/abs/2307.08153)

### Inferences
- The i2b2 model (two in parallel, one adjudicator who also hunts for misses, then a "same string labelled elsewhere?" script loop) fits a 2–4 person team. Use it on the 300–500 record agreement sample. For the rest of the ~1,250 test records, use single review plus embedded gold, as PhoNER did. Because the parallel-vs-serial study found no difference, serial review ("second reviewer checks first reviewer's output") is a defensible, cheaper default outside the agreement sample.
- This dataset ships generator-produced spans, so human work is correction of pre-annotations. TAB (18% of spans inserted manually despite pre-annotation) and PrivacyBench (4.2% of generator labels not confirmed, plus additions) suggest expecting several percent of spans to change. Missed tags are likely the dominant error class.
- Anchoring risk (inference): two reviewers looking at the same generator spans will tend to agree with the generator and with each other. That inflates agreement and hides shared misses. At least part of the agreement sample should be annotated blind from raw text, or with the generator spans hidden on the first pass, so that recall for missed tags is measured honestly.
- The LDC decision-point idea maps onto this schema. Adjudicate in a fixed order: (1) is there a PII/secret/look-alike span here, (2) extent, (3) label (including dual-role sets), (4) `disclosed`. This keeps label and boundary disagreements separate and simplifies logging.
- The adjudicator should be the guideline owner (i2b2: author AS; PhoNER: guideline developers). Every adjudication ruling then becomes a candidate guideline example.

### Gaps
- Numeric results of Stubbs & Uzuner's parallel-vs-serial experiment were not retrieved; only the conclusion "neither more effective" is reported.
- No IAA or adjudication procedure could be found for VLSP 2016/2018 NER. The full text was unavailable and the search found no reported agreement figures.
- No Vietnamese PII or de-identification corpus with a published QA/IAA procedure was found. Centific's results mention a vi-VN locale, but its Table I locale list does not include Vietnamese, and no Vietnamese-specific IAA is given.
- The exact ACE 2005 per-document annotator count and adjudicator profile were not retrieved; the LDC catalog page is behind a bot challenge.

## Q2. Which agreement metric is right for spans? Exact vs partial matching, separate boundary/label/attribute reporting, thresholds and typical PII values

### Takeaway
For spans, use pairwise span-level F1 (equivalently, positive specific agreement), computed under both strict (exact offsets + label) and relaxed (overlap) matching. Report it per label, never only micro-averaged. Cohen's or Fleiss' kappa is ill-defined for spans because negatives are uncountable. Token-level kappa is inflated by the "O" class. Use chance-corrected coefficients (kappa or alpha) only for categorical decisions on matched spans, such as the `disclosed` flag. Even there they collapse when one value dominates (TAB: 0.97 raw agreement but kappa 0.30). Unitizing alpha (uα) and gamma (γ) exist and handle boundaries plus labels in one coefficient, but almost no NER or PII corpus reports them. Typical PII IAA is entity-level F1 of about 0.85–0.90 (strict) and about 0.91–0.93 (token or overlap). Per-category values range from about 0.99 (ZIP, email) down to below 0.5 for confusable ID subtypes.

### Cited Findings
**Why F1 rather than kappa**
- "It can be shown that the average F-measure among pairs of experts is numerically identical to the average positive specific agreement among experts and that κ approaches these measures as the number of negative cases grows large." Span-marking studies "lack a well-defined number of negative cases," which "prevents the use of traditional interrater reliability metrics like the κ statistic." — [Hripcsak & Rothschild 2005, JAMIA (abstract)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1090460/)
- Kappa "needs the number of negative cases, which isn't known for named entities." Token-level kappa does not reflect the task, because annotators mark sequences, not tokens. It is also skewed because "O" tokens vastly outnumber entities, while kappa on annotated tokens only underestimates IAA. On the same 100 sentences: kappa (all tokens) 0.82, kappa (annotated tokens only) 0.67, pairwise F1 0.95. Scores were averaged over all annotator pairs. — [Brandsen et al. 2020, LREC](https://aclanthology.org/2020.lrec-1.562/)
- PhoNER_COVID19 explicitly followed Brandsen et al. in using entity-span F1 as IAA. — [Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)
- Caveats on F1 as agreement: it is pairwise only (more than two annotators requires averaging); it is not chance-corrected; and precision and recall swap when the annotators are swapped (precision(a,b) = recall(b,a)), though F1 itself is symmetric. "Agreement is no panacea": high agreement shows a reliable process but not correct labels, so manual inspection is still needed. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)
- Klie et al. recommend computing agreement per label and per annotator pair to find hard labels and weak annotators. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)

**Unitizing coefficients (alpha-U, u-alpha, gamma)**
- Krippendorff's αU treats unitizing as boundary identification plus unit selection. For overlapping units, disagreement is the square of the non-overlapping segment lengths; for a non-overlapped unit, it is the square of the whole unit's length. αU assumes units do not overlap within one coder's output, and Artstein and Poesio knew of no CL application at the time. — [Artstein & Poesio 2008, Computational Linguistics](https://aclanthology.org/J08-4004/)
- Krippendorff (2013) later proposed uα (focused on positioning) and c|uα (ignores positioning disagreement, focuses on categories). These "are not currently designed to cope with embedding or free overlapping between the units of the same annotator." — [Mathet, Widlöcher & Métivier 2015, Computational Linguistics](https://aclanthology.org/J15-3003/)
- Mathet et al. propose γ, which jointly aligns units across annotators and measures agreement on both unitizing and categorization, with chance correction. It supports any number of annotators and, unlike uα, overlapping units. — [Mathet et al. 2015](https://aclanthology.org/J15-3003/)
- Open-source implementation: the `pygamma-agreement` Python package computes γ by (1) a dissimilarity/disorder for candidate alignments, (2) the best global alignment, (3) chance correction by sampling random annotations. Mathet et al. released the earlier implementation as a Java GUI. — [Titeux & Riad 2021, JOSS](https://joss.theoj.org/papers/10.21105/joss.02989)

**Thresholds**
- In CL practice, "K > .8 as good reliability, with .67 < K < .8 allowing tentative conclusions" (Krippendorff via Carletta). Krippendorff later considered 0.8 the minimum: "Even a cutoff point of α = .800 ... is a pretty low standard." Neuendorf's synthesis: ≥0.90 acceptable to all, ≥0.80 in most situations. — [Artstein & Poesio 2008](https://aclanthology.org/J08-4004/)
- Klie et al. stress that these boundaries are "arbitrary ... and have no theoretical foundation." Report the threshold, justify it, and compare against similar tasks. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)
- Prevalence paradox: when one category dominates, expected agreement is high, so kappa can be low even though observed agreement and accuracy are high. — [Artstein & Poesio 2008](https://aclanthology.org/J08-4004/)
- Thresholds used in practice:
  - PhoNER annotators had to reach F1 ≥ 0.92 on embedded gold. — [Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)
  - OntoNotes revised its guidelines when agreement fell below 90%. — [Hovy et al. 2006](https://aclanthology.org/N06-2015/)
  - Brandsen treated 0.94 F1 between two testers as "sufficient." — [Brandsen et al. 2020](https://aclanthology.org/2020.lrec-1.562/)
  - Centific accepted double-annotated tasks at 85–100% agreement and arbitrated the rest. — [Meena et al. 2025](https://arxiv.org/abs/2510.06250)

**Exact vs partial matching**
- SemEval-2013 Task 9 defined four matching modes: strict (exact boundary + type), exact boundary (ignoring type), partial boundary (ignoring type), and type (some overlap + correct type). — [Segura-Bedmar et al. 2013, SemEval](https://aclanthology.org/S13-2056/)
- The CEGS N-GRID IAA was reported both strict ("beginning and ending of each tag had to match ... exactly") and overlap/token-based. Under overlap matching, split tags such as "Tamika" + "Flynn" count as equivalent to one "Tamika Flynn" tag. — [Stubbs et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705537/)
- TAB reports "exact" (start and end offsets match) and "partial" (only start offsets match) agreement, each at span and at character level. Character-level scores are "somewhat more optimistic," because all non-annotated characters count toward agreement. — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)
- REDACT (2026 preprint) reports exact, partial (any same-type overlap) and fuzzy (≥50% overlap of the shorter span) F1. It uses partial overlap as primary, "following TAB ... and the de-identification literature," because boundaries vary even when the detection decision is right. — [Vats et al. 2026](https://arxiv.org/abs/2606.19881)

**Typical values for PII / de-identification**
- i2b2/UTHealth 2014 IAA (each annotator compared with the adjudicated gold, then averaged): entity-based micro P/R/F1 = 0.904/0.887/0.895; token-based micro P/R/F1 = 0.939/0.920/0.930. The abstract reports the average token-based F1 as 0.927. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- i2b2 2014 per-category entity-level micro F1 (Table 10) shows that format-defined types agree well while confusable ID subtypes do not:

  | Group | Category | Entity-level micro F1 |
  |---|---|---|
  | Contact / format-defined | EMAIL | 1.0 |
  | | ZIP | 0.990 |
  | | PHONE | 0.936 |
  | | FAX | 0.762 |
  | Names, age, date | NAME | 0.957 |
  | | AGE | 0.955 |
  | | DATE | 0.949 |
  | ID (overall 0.869) | MEDICAL RECORD | 0.878 |
  | | ID NUMBER | 0.540 |
  | | DEVICE | 0.445 |
  | | HEALTH PLAN | 0.167 |
  | | BIO ID | 0.032 |
  | Location and other | ROOM | 0.570 |
  | | ORGANIZATION | 0.454 |
  | | DEPARTMENT | 0.389 |
  | | PROFESSION | 0.714 |

  The authors attribute the ID losses to confusion such as BIOID vs MEDICALRECORD, and the location losses to unclear ORGANIZATION/DEPARTMENT/HOSPITAL distinctions. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- CEGS N-GRID 2016 vs i2b2 2014: strict F1 0.851 vs 0.895 (precision 0.896 vs 0.904; recall 0.816 vs 0.887). Overlap F1 0.913 vs 0.930. The 2016 drop was mostly in recall (missed PHI), attributed to sparser PHI, unclear generic descriptions ("teen" annotated, "child" not), and line-formatting problems. — [Stubbs et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705537/)
- Deleger et al. report overall IAA F-measures of 0.8467–0.9176 across their PHI de-identification and clinical IE annotation tasks. — [Deleger et al. 2012, AMIA (abstract)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3540456/)
- TAB IAA (Table 5):

  | Layer | Unit | AOA (exact / partial) | Fleiss κ (exact / partial) | Krippendorff α (exact / partial) |
  |---|---|---|---|---|
  | Entity type | span | 0.75 / 0.80 | 0.67 / 0.74 | 0.96 / 0.95 |
  | Entity type | character | 0.96 / – | 0.86 / – | 0.94 / – |
  | Identifier type | span | 0.67 / 0.71 | 0.46 / 0.51 | 0.68 / 0.67 |
  | Confidential attribute | span | 0.97 / 0.97 | 0.30 / 0.33 | 0.30 / 0.32 |

  For the confidential attribute, the low κ and α despite 0.97 raw agreement occur because more than 96% of entities were "not confidential," producing very high expected agreement. TAB's α ignores items missing from one annotator, which partly explains the large κ/α gap. — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)
- REDACT (2026 preprint, synthetic PII): agreement of human validators with the generated gold was 99.1% for type, 99.1% for span, 99.7% for the disclosed flag and 99.8% for disclosure form. Raw agreement between the two validators was 96.4%. Sensitivity tier was the only field with substantial disagreement (90.5% agreement, κ = 0.25). — [Vats et al. 2026](https://arxiv.org/abs/2606.19881)
- Human NER IAA across the UNER v2 multilingual datasets averages 0.741 F1 (at least 5% of documents overlap-annotated). PER agrees much better than LOC and ORG. — [Blevins et al. 2026, UNER v2, arXiv 2604.12744](https://arxiv.org/abs/2604.12744)

### Inferences
- Recommended agreement report for this dataset. Each item is backed by the precedents above; the combination is my synthesis.
  1. Pairwise span F1, strict (identical char offsets + identical label set), per label and micro, with CIs.
  2. Relaxed F1 (overlap + same label) per label. The strict-relaxed gap is the "boundary disagreement" signal.
  3. Boundary-only F1 (exact offsets, ignore label).
  4. Label agreement on span pairs that overlap, shown as a confusion matrix. This is where confusable pairs (NATIONAL_ID vs TAX_CODE vs SOCIAL_INSURANCE; BANK_ACCOUNT vs CARD_NUMBER) show up, as BIOID vs MEDICALRECORD did in i2b2.
  5. `disclosed` agreement on matched spans only: raw agreement plus κ or α, with the class prevalence stated. Expect κ to look bad if, for example, more than 90% of spans are `disclosed=true`.
  6. Separate F1 for the secret layer and the look-alike negative layer.
- Dual-role labels (e.g., NATIONAL_ID+TAX_CODE): treat the label as a set. Count strict agreement only when the sets are identical, and report a partial or Jaccard variant. No precedent was found for this specific case; it is an inference.
- Because automatic validators already enforce formats and checksums, boundary disagreement on regex-decidable labels should be near zero. Where it appears, it most likely reflects guideline gaps of the CEGS kind: off-by-one whitespace or punctuation, whether a "CCCD:" or "SĐT" prefix or "+84" belongs in the span, whether a spaced card number is one span or several. Recommendation: fix those rules in the guide, and do not tolerate them through relaxed matching.
- Apply the planned "<0.8 goes back to the guide" rule to per-label strict F1 with a confidence interval, not to a pooled figure. The i2b2 and TAB data show that micro averages around 0.9 can hide sub-0.5 categories.
- Note on comparability: i2b2 IAA was "annotator vs adjudicated gold, averaged." This is not the same as pairwise annotator-vs-annotator F1 and is likely higher. Say which was computed.
- γ (`pygamma-agreement`) is an option if one chance-corrected coefficient covering boundaries and labels is wanted (for example, for a paper). Few PII/NER corpora report it, so pairwise F1 should stay primary for comparability.

### Gaps
- Krippendorff's primary texts on u-alpha (1995; 2013 section 12.4; Krippendorff et al. 2016) were not read directly; the University of Pennsylvania page is behind a bot challenge. Descriptions come from Artstein & Poesio (2008) and Mathet et al. (2015).
- MUC-7 and ACE NE inter-annotator agreement figures were not retrieved.
- No published precedent was found for agreement on dual-role (multi-label) spans or on a "look-alike negative" layer.

## Q3. Calibration and pilot rounds, guideline revision, annotator training and re-testing, drift monitoring

### Takeaway
Run one or more small pilot rounds on corner-case-rich samples, starting with the guideline authors. Precedents use roughly 50–1,000 items: OntoNotes 50 sentences per check, Brandsen about 100, PhoNER 1,000. Measure span F1, hold a disagreement-resolution session, revise the guide, and repeat until a target such as F1 ≥ 0.90–0.94 is met. Then qualify each annotator against gold (PhoNER: F1 ≥ 0.92 on 100 embedded gold sentences; Centific: ≥85% qualification score). During production, monitor with embedded control items, per-annotator dashboards, re-training on recurring error patterns, and a living FAQ or example list. Stability (no drift) is a named quality dimension, but published quantitative drift results for NER are scarce.

### Cited Findings
- Pustejovsky & Stubbs' MATTER cycle (Model, Annotate, Train, Test, Evaluate, Revise) includes a "MAMA" sub-cycle (Model-Annotate-Model-Annotate) at project start. In it, several annotators annotate a small amount of data, which is checked directly or with IAA before the model or guideline is revised. — [O'Reilly: Natural Language Annotation for Machine Learning, ch. 9](https://www.oreilly.com/library/view/natural-language-annotation/9781449332693/ch09.html); [Overview of Annotation Creation: Processes & Tools, arXiv 1602.05753](https://arxiv.org/abs/1602.05753) (both read via search summary only)
- Pilot studies should be run "with only a small annotator team (Pustejovsky and Stubbs 2013)," first by experts or project managers, then by the target annotators. Pilot data "should be selected to contain as many corner cases and difficult instances as possible," which reduces the chance of costly, non-backward-compatible re-annotation later. Expert-run pilots risk relying on "implicit knowledge that will not transfer." — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)
- On training, Klie et al. cite a meta-study (Bayerl & Paul 2011): "the better and more intensely annotators are trained, the higher the agreement becomes," and this benefits experts too. Training also matters for stability, since early annotations tend to be inconsistent with later ones. They also recommend annotator debriefing during and after the project, feeding into guideline and scheme updates. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)
- Stability is defined as follows: a process "is stable if its output does not drift over time," meaning similar phenomena are annotated alike early and late. Instability can come from "carelessness, distractions or tiredness, change in annotation guidelines, or even learning through practice." — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)
- Control instances: items with known answers are injected to estimate annotator performance (Callison-Burch & Dredze 2010). Results can drive re-training, sending batches back for re-annotation, or removing annotators. Only 9% of surveyed papers used control questions, and only 8% reported giving annotators expert feedback. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)
- Brandsen et al. 2020 sequence:
  - A draft guideline with difficult examples was produced first.
  - Two domain experts annotated about 100 sentences, which were compared with the authors' desired annotations.
  - The guideline was revised and re-tested, reaching 0.94 F1 between the two testers.
  - During production, "whenever one of the annotators ran into a situation that was unclear, this was added as an example to the guidelines."
  - The IAA set of about 100 sentences was manually chosen to contain every entity type and specific difficult cases.
  — [Brandsen et al. 2020](https://aclanthology.org/2020.lrec-1.562/)
- PhoNER_COVID19 sequence:
  - Pilot: 1,000 sentences, 2 annotators, F1 0.88, then a discussion session and guideline refinement.
  - Production: 10 annotators, each with 100 gold sentences embedded in their subset (about 10% of each subset), required to revise until F1 ≥ 0.92.
  - A final correction pass followed.
  — [Truong et al. 2021](https://aclanthology.org/2021.naacl-main.173/)
- CleanCoNLL relabeling: in the first round "all spans were independently labeled by two annotators (agreement was 79.3%), after which the guidelines were refined and the rest was done primarily by one." Annotators could mark cases of doubt (2.4%), which went to the second annotator. They were also asked to note "error classes that may go beyond a single instance." For example, time zones ("GMT", "EST") were labeled inconsistently, so the guideline was clarified and every instance in the corpus was corrected. — [Rücker & Akbik 2023, EMNLP](https://arxiv.org/abs/2310.16225)
- Centific PII pipeline: the Pilot phase surfaced locale-specific challenges, PII type ambiguities ("difficulties distinguishing between similar PII types"), and culturally specific identifiers. These fed guideline updates and training materials. In Training and Production, the team relied on iterative feedback loops, "targeted re-training focused on common error patterns," "live FAQ sessions," and dashboards of per-annotator quality scores used to retrain, remove, or assign more tasks. False-positive rate fell from pilot to production, for example pt-BR 0.015 to 0.0003. — [Meena et al. 2025](https://arxiv.org/abs/2510.06250)
- TAB's training phase had all annotators annotate the same cases, compare, and resolve disagreements against the guidelines. The project also held regular "status meetings" (their hours were excluded from the 800-hour total). — [Pilán et al. 2022](https://arxiv.org/abs/2202.00443)
- OntoNotes: each new sense grouping was tested on a 50-sentence double-annotated sample. Below 90% agreement, the grouping was revised before full annotation. — [Hovy et al. 2006](https://aclanthology.org/N06-2015/)
- `pygamma-agreement` explicitly supports intra-annotator agreement (the same annotator re-annotating), which is one way to measure drift. — [Titeux & Riad 2021, JOSS](https://joss.theoj.org/papers/10.21105/joss.02989)

### Inferences
Suggested calibration plan for 2–4 reviewers. Each step is anchored in the precedents above; the specific numbers are my recommendation.

- **Round 0 (guide owners).** Two people independently review about 50–100 records, deliberately enriched for corner cases: dual-role IDs, look-alikes, secrets next to PII, OCR noise, JSON/CSV/log formats, Zalo/SMS abbreviations, test_ood formats. Compute strict and relaxed per-label F1, hold a disagreement session, and revise the label guide with a worked example for each disagreement.
- **Round 1 (all reviewers).** A fresh 50–100 enriched records. Target strict micro F1 ≥ 0.90 and no label below 0.8; otherwise revise and repeat. Freeze the guide version and record it in each review record.
- **Qualification.** Each reviewer annotates a small adjudicated gold set (for example, 30–50 records) and must reach a preset F1, analogous to PhoNER's ≥ 0.92.
- **Production monitoring.**
  - Embed about 5–10% previously adjudicated gold records in every batch, blind (PhoNER-style, about 10%).
  - Track per-reviewer F1 against gold by label over time, which addresses drift.
  - Re-insert a few of each reviewer's own earlier records to measure intra-annotator consistency.
  - Keep a living FAQ/decision log. When an error class recurs, follow the CleanCoNLL pattern: clarify the guide, then search and fix every instance across all splits, not only the record at hand.
- **Guide changes after review has started** are a stability risk ("change in annotation guidelines" causes drift). Version the guide, and after any rule change, re-run a targeted search over already-reviewed records affected by that rule.

### Gaps
- No primary source was found with quantitative drift measurements (e.g., agreement with gold by week) for NER or PII annotation. The guidance above is qualitative.
- No primary source states how many calibration rounds are typically needed for span tasks. Published examples show one pilot plus continuous refinement (PhoNER, Brandsen) or a loop gated by a threshold (OntoNotes).
- Pustejovsky & Stubbs (2012) was not read directly (paywalled). The MATTER/MAMA descriptions come from search summaries and Klie et al.'s citation.

## Q4. Error taxonomies for span-annotation review and how reviewers record them

### Takeaway
A consistent core taxonomy goes back to MUC scoring: correct, partial (boundary), incorrect (label), missing, spurious. Recent PII QA rubrics collapse it to three codes: missing label, wrong label, incorrect span. Corpus-cleaning projects add: both label and boundary wrong, tokenization or segmentation errors, split/merge of one entity, and cross-document inconsistency (the same string labeled differently). Reviewers should log each correction with a code and the guideline section involved, so that error classes, not just instances, can be fixed corpus-wide.

### Cited Findings
- MUC-5 scoring categories:
  - COR: key and response equivalent.
  - PAR: near match.
  - INC: mismatch.
  - MIS: key has a fill, response has none.
  - SPU: response has a fill with no key.
  - NON: both blank.

  Derived measures:
  - Error per response fill = (INC + PAR/2 + MIS + SPU) / (COR + PAR + INC + MIS + SPU).
  - Undergeneration = MIS / (COR + PAR + INC + MIS).
  - Overgeneration = SPU / (COR + PAR + INC + SPU).
  - Substitution = (INC + PAR/2) / (COR + PAR + INC).
  — [Chinchor & Sundheim 1993, MUC-5 evaluation metrics](https://aclanthology.org/M93-1007/)
- SemEval-2013 matching modes (strict / exact boundary / partial boundary / type) allow boundary and type errors to be scored separately. — [Segura-Bedmar et al. 2013](https://aclanthology.org/S13-2056/)
- Reiss et al. coded every corrected CoNLL-2003 error so it could be applied automatically later:
  - **Tag:** span right, type wrong.
  - **Span:** type right, boundaries wrong.
  - **Both:** type and boundaries wrong.
  - **Wrong:** the corpus "incorrectly identifies an entity mention" (spurious).
  - **Sentence:** wrong sentence boundary corrupts spans.
  - **Token:** wrong token boundary corrupts spans.
  - **Missing:** an entity is unannotated (appears in their result figures).

  Tag errors were the most frequent, at 48% of all errors; Both was least frequent. They published the full error list with labeler notes. — [Reiss et al. 2020, CoNLL](https://aclanthology.org/2020.conll-1.16/)
- Centific PII QA rubric: reviewers chose from a drop-down of error categories, namely "Missing labels" (PII not spotted, added by QA), "Wrong labels added" (wrong PII category), and "Incorrect span" (wrong onset or offset). Counts fed per-annotator quality scores in dashboards. Disagreement aspects were recorded as PII_SPAN, PII_TEXT (wrong text captured) and PII_TYPE. Annotators also wrongly answered "No PII Found" on prompts that contained PII. — [Meena et al. 2025](https://arxiv.org/abs/2510.06250)
- Error patterns observed in de-identification annotation:
  - "many off-by-one-character errors at the beginning and end of words and phrases (i.e., including a space or a period)";
  - split vs merged names ("Tamika" "Flynn" vs "Tamika Flynn");
  - inconsistent inclusion of head words ("Mass General Hospital" vs "Mass General" Hospital);
  - uncertainty over whether generic descriptions count ("teen" vs "child", "Army");
  - PHI hidden in unformatted tables or mid-paragraph, where it is easy to miss.
  — [Stubbs et al. 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705537/); [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- i2b2 2014 also lists disagreement from phrases "that appeared to be PHI, but were not" (look-alikes) and from guideline hedges. "Mark only unique department names, but if unsure mark anyway" led some annotators to mark all department names. — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- CleanCoNLL's qualitative error classes are "outright wrong labels, missing mentions, boundary problems as well as inconsistent use of labels on similar or even the same instances." Remaining ambiguities are segmentation choices (e.g., "Florida Supreme Court" as one entity or LOC + ORG; they favored the longer entity). — [Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)
- LDC distinguishes detection mismatches (whether an instance exists) from characterization mismatches (its attributes) in adjudication. — [LDC, LREC 2006](https://aclanthology.org/L06-1332/)
- Error *detection* methods differ by error kind. Model-based flaggers (Retag, classification uncertainty, confident learning) find errors well but "performed poorly when detecting inconsistencies." Surface-form methods (label entropy, kNN entropy, variation n-grams) do the opposite, and the authors recommend combining both. Confident learning has "high precision for token and span labeling." — [Klie, Webber & Gurevych 2023, Computational Linguistics](https://arxiv.org/abs/2206.02280)

### Inferences
Suggested reviewer error codes (a synthesis of MUC/Reiss/Centific/CEGS, extended for this schema). Record one code per correction, plus the guide section number and a free-text note.

| Code | Meaning | Source |
|---|---|---|
| MISS | Missed span: PII, secret or look-alike not tagged | MUC MIS; Reiss Missing; Centific Missing labels |
| SPUR | Spurious span: tagged but not PII, e.g., a look-alike tagged as an identifier | MUC SPU; Reiss Wrong |
| LABEL | Wrong label, same span | Reiss Tag; Centific Wrong label |
| LABEL-SET | Dual-role set wrong (missing or extra role) | Project-specific |
| BOUND-WIDE / BOUND-NARROW | Boundary too wide or too narrow, including off-by-one whitespace or punctuation and prefix/suffix inclusion | Reiss Span; CEGS |
| SPLIT / MERGE | One entity split into several spans, or several merged into one | CEGS name split |
| BOTH | Label and boundary both wrong | Reiss Both |
| LAYER | Wrong layer, e.g., OTP tagged as PII instead of secret, or look-alike negative tagged as PII | Project-specific |
| ATTR-DISCLOSED | Wrong `disclosed` flag | TAB-style attribute layer |
| INCONSIST | Same value or string labeled differently elsewhere | i2b2 script check; CleanCoNLL |
| TEXT | Unnatural Vietnamese, wrong diacritics, implausible context. A record-quality issue, not a span issue; log separately so it does not distort span metrics | Project-specific |

- Process recommendations follow from these codes:
  - Run an i2b2-style "same string annotated here but not there" script after adjudication.
  - Run a label-entropy pass (same surface value with different labels across records) for inconsistencies.
  - Use the regex redactor's own disagreements only as a *flagger*. Reviewing only the redactor-flagged spans would bias gold toward the system under evaluation; see Q5 inferences.

### Gaps
- No published standard taxonomy for attribute errors (e.g., disclosure flags) or for "secret vs PII" layer confusion was found; those codes are proposals.
- No source quantifies the share of boundary vs label vs missing errors in a PII (as opposed to newswire NER) corpus. PrivacyBench does not break its 4.2% down.

## Q5. Known label-error rates in public NER benchmarks and the kinds of errors that survived review

### Takeaway
Even heavily used, reviewed NER benchmarks carry about 4–10% label errors. CoNLL-2003 is about 3.8% of all labels per Reiss et al. and about 7–9% of test labels per Reiss and CleanCoNLL. Most surviving errors are wrong types and inconsistent treatment of the same name across documents, followed by missing mentions and boundary or segmentation problems. Sentence-by-sentence review finds fewer errors than document-level review. Error-rate estimates from small samples (median 200 items in the literature) are unreliable; Klie et al. recommend inspecting at least about 500 items or the whole set. Synthetic PII benchmarks with generator-derived labels show similar residual rates: about 4% of generator labels not confirmed, missed spans on top of that, and labels found incomplete by model-assisted audits.

### Cited Findings
**CoNLL-2003 error studies**
- Reiss et al. 2020 found 1,320 incorrect labels out of 35,089 (about 3.8%). The test fold had 421 incorrect of 5,648 labels (about 7.5%), comparable to the roughly 400 errors a 0.93-F1 model makes. Their flagger flagged 3,182 labels, of which 850 (27%) were truly wrong. A further 470 errors were found "in close proximity" to flagged ones, meaning errors cluster. — [Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16/)
- Correcting almost 8% of test labels changed no model's F1 by more than 0.01 and did not change model ranking. — [Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16/)
- CrossWeigh found label mistakes in about 5.38% of CoNLL-03 test sentences. 5 hired experts, trained on the guideline and encouraged to use search engines, corrected them. Examples:
  - boundary: [Sporting] → [Sporting Gijon];
  - type: China PER → LOC; Nats PER → ORG;
  - segmentation: [NZ] First → [NZ First].
  — [Wang et al. 2019, EMNLP](https://aclanthology.org/D19-1519/)
- Reiss et al. explain why their test-fold rate (6.16% of entities, same error types) exceeds CrossWeigh's 5.38% of sentences. Partly, CrossWeigh's labelers did not look for tokenization or sentence errors. Partly, Reiss's labelers "examined entire documents and looked for consistency across documents," while CrossWeigh's saw sentences in isolation. — [Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16/)
- CleanCoNLL (2023) changed 7.0% of all labels: 5.2% updated and 1.8% new mentions (including re-bounded ones). This affected 10.3% of sentences. In the test split, 9.4% of labels changed, affecting 14.2% of sentences. Compared with Reiss's corrected version, CleanCoNLL still changed 3.4% of labels and added 1.5% of mentions. — [Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)
- In a manual evaluation of 100 disputed sentences, each double-annotated by experts, about 10% of mentions were incorrect or missing in original CoNLL-03, about 7% in Reiss's version, and about 1% in CleanCoNLL, with no missing mentions. — [Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)
- Among a strong model's "errors" on the test set, the share that were actually annotation errors fell from 47% (original CoNLL-03) to 31% (Reiss) to 6–7% (CleanCoNLL). — [Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)
- Error kinds that survived the original annotation and earlier corrections:
  - inconsistent labels for the same entity across the corpus: sports teams named by place, sports leagues, deities, ministries;
  - segmentation errors at token, entity and sentence boundaries;
  - inconsistently labeled minor classes (time zones).
  — [Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)
- CleanCoNLL's method was: entity linking to Wikidata as an external consistency anchor (1,432 manual type assignments by two experts, 94.9% agreement); then cross-checking, where models are trained on data that excludes a batch of surface forms and disagreements with gold are flagged for human review; then a boundary-only labeler round (726 sentences, 1,720 spans). — [Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)

**Dataset error rates in general**
- Across surveyed dataset papers, only 18% of those with human annotation reported an error rate. The mean reported rate was 8.27% and the median 6.00%. Error rates were mostly estimated on subsets: median sample 200, mean 1,305.68, and none with a statistical rationale. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)
- Cautionary example: TACRED's authors estimated about 6.7% error from 300 inspected instances, but a full inspection later found 23.9%. Klie et al. "suggest inspecting at least 500 instances or the whole dataset, whichever is smaller," and report the error rate with a binomial confidence interval. With a true error rate of 5%, n = 456 gives a 95% CI half-width of about 0.02. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153)

**Synthetic and model-assisted PII benchmarks (2025–2026)**
- PrivacyBench (generator-derived labels): human reviewers confirmed 95.8% of generated labels exactly on the reviewed subset, then added spans the generator missed. v2.5 removed a net 2,539 spans. — [Tonic.ai PrivacyBench](https://www.tonic.ai/ai-model-benchmarks/privacy-bench)
- OpenAI Privacy Filter model card (2026 preprint): an evaluation dataset's labels proved incomplete. A reasoning model adjudicated spans that the detector found but gold lacked, marking about 10k spans in 8k examples as missing labels. Humans validated 100 of these decisions with 100% agreement. Model adjudication of gold-only spans (possible false positives in gold) reached only 85% agreement with humans, so those were not corrected. — [OpenAI Privacy Filter model card, arXiv 2608.18274](https://arxiv.org/abs/2608.18274)
- REDACT (2026 preprint, synthetic): a 25-record audit (521 entities) found a missed-entity rate below 3.3%. Gold accuracy on 510 sampled entities was 99.1% for type and for span. — [Vats et al. 2026](https://arxiv.org/abs/2606.19881)
- LLMs as annotators remain below human agreement on NER: the best model averages 0.497 F1 against humans vs 0.741 human IAA. GPT and Gemini produce 30–90% more entities than humans on English-type data and miss guideline nuances. These figures come from small or fast model tiers (gemini-2.5-flash-lite, claude-sonnet-4, gpt-5-mini). — [Blevins et al. 2026, UNER v2](https://arxiv.org/abs/2604.12744)

### Inferences
- A realistic prior for this synthetic dataset's generator labels is a few percent of spans needing change. Missed tags and inconsistent labeling of the same value or format across records are likely to dominate; pure format errors should not, since validators already catch them. These inferences come from TAB, PrivacyBench, REDACT and CleanCoNLL.
- Use document-level (whole-record) review, not span-by-span confirmation. Reiss et al. show that context-free review undercounts errors, and errors cluster ("470 additional errors in close proximity").
- Sample-size arithmetic (my own Wilson 95% interval calculation, not from a source):

  | True span-error rate | n = 300 | n = 500 | n = 1,250 |
  |---|---|---|---|
  | 2% | ±1.7 pp | ±1.3 pp | ±0.8 pp |
  | 5% | ±2.5 pp | ±1.9 pp | ±1.2 pp |

  For a per-label agreement check: a label with only 20 spans in the agreement sample and 85% matched has a 95% CI of about 0.64–0.95, so it cannot be distinguished from the 0.8 threshold. With 50 spans the CI is about 0.71–0.92; with 100 spans, about 0.77–0.91.
  - **Implication:** stratify the 300–500 record agreement sample so that each of the 14 regex-decidable labels (and the secret and look-alike layers) gets roughly 50 or more spans. Otherwise, report wide CIs and pool across calibration rounds.
  - **Implication:** since test + test_ood is about 1,250 records (more than the 500 Klie et al. suggest), the "whole dataset" option is affordable. Single-review all test records and double-review the stratified sample.
- Circularity risk: if reviewers mainly inspect spans where the regex redactor disagrees with gold, as CrossWeigh and Reiss did with models, the corrected gold will move toward the redactor's behavior. Systematic redactor blind spots, such as formats no regex covers, would then remain unlabeled. Model- or redactor-flagging should add to full review, not replace it. The OpenAI card's asymmetric result (100% on model-found misses vs 85% on gold-only spans) shows automated adjudication is less trustworthy in one direction.
- Report the post-review error rate with a CI, and publish the per-reviewer raw layers plus the adjudicated layer, as Klie et al. and TAB recommend.

### Gaps
- No published error-rate study for a Vietnamese NER or PII corpus was found.
- The PrivacyBench page does not give the count of added (missed) spans or a boundary vs type breakdown. It is a vendor benchmark, so independent verification is advisable.
- The 2026 sources (REDACT, OpenAI Privacy Filter card, UNER v2) are preprints and not yet peer reviewed.
