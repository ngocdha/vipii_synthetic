# Minimum review and quality documentation for a synthetic, span-annotated Vietnamese PII dataset

Scope: the least human review and documentation needed to (a) trust internal test scores for the Layer 1 rule-based redactor and (b) publish later without the card being rejected or misleading. Hard requirements are separated from recommendations throughout. Researched 2026-12-11. This note avoids repeating the first round (the decision-log section of `research/human-review-process.md` and `research/notes/human-review-process/dataset_card_reporting.md`). Where it reuses a first-round finding, the finding is marked **[prior round]** and was not re-fetched.

Markers: **[preprint]** = arXiv, not peer reviewed; **[abstract only]** = only the abstract was read; **[vendor claim]** = commercial source; **[search summary]** = taken from a search-engine summary, page not read; **[computed]** = my own arithmetic.

Project facts assumed from the assignment, not from sources: 2,205 records; every person and value is fictional; span labels come from the generation pipeline (cards and values fixed before the text is written); the dataset is used internally to score a regex/rule-based redactor; public release undecided.

## Overall: what is the least we can do and still (a) trust test scores and (b) publish without a rejected or misleading card?

### Takeaway
No framework, venue or law checked makes human review, inter-annotator agreement or a measured error rate mandatory. The hard requirements for publication are about disclosure: a Croissant file with eight "minimal" RAI fields (NeurIPS E&D), an accessible dataset, a completed checklist (NeurIPS, ACL; "No" with a justification is allowed), and an honest description of how labels were produced and checked. Lean precedents got by with no human check at all (ai4privacy, Gretel, Nemotron-PII, SPY) or with small audits: REDACT, 510 entities plus 25 records; PrivacyBench, 6 of 21 sub-datasets; OpenAI Privacy Filter, 100 sampled decisions. The datasets that skipped human checks drew later criticism specifically for unlabelled PII ("overgeneration"). So the defensible minimum is (1) the automatic validators, (2) one blind random-sample human check of the test splits aimed at missed PII, reported with a binomial bound, and (3) a card that states plainly what was and was not checked.

### Cited Findings
- NeurIPS 2026 E&D: "All submissions that include a dataset as a contribution must provide answers to these RAI fields, at least in the Croissant file". "Failure to do so may constitute grounds for rejection." Inter-annotator agreement is asked for only "where available" (under `prov:wasGeneratedBy`). — [NeurIPS 2026 E&D Hosting guidelines](https://neurips.cc/Conferences/2026/EvaluationsDatasetsHosting)
- NeurIPS 2026 paper checklist: "In general, answering 'no' or 'n/a' is not grounds for rejection", given a justification. "The papers not including the checklist will be desk rejected." No item asks for agreement or label error rates. — [NeurIPS 2026 Paper Checklist](https://neurips.cc/public/guides/PaperChecklist)
- ACL Rolling Review: "Not answering positively to a question is not grounds for rejection". But "Submissions that systematically fail to provide either specific relevant sections or justification" are desk-rejected. No item asks for agreement or error rates. — [ARR Responsible NLP checklist](https://aclrollingreview.org/responsibleNLPresearch/)
- Hugging Face: a dataset "may be documented by the README.md". The card is not required, and the "Annotations" section of the template is optional. — [HF Hub docs, Dataset Cards](https://huggingface.co/docs/hub/datasets-cards); [HF card template](https://raw.githubusercontent.com/huggingface/huggingface_hub/main/src/huggingface_hub/templates/datasetcard_template.md) [prior round]
- In a survey of 591 dataset papers, only 18% of those with human annotation reported an error rate. Most estimated it from about 200 items, and the authors recommend at least 500 items or the whole dataset, with a binomial confidence interval. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153) [prior round]
- Test-set label errors matter for ranking systems: on average at least 3.3% errors across 10 benchmark test sets, and "ResNet-18 outperforms ResNet-50 if the prevalence of originally mislabeled test examples increases by just 6%". — [Northcutt, Athalye & Mueller, NeurIPS 2021 D&B](https://arxiv.org/abs/2103.14749)
- Lean synthetic PII datasets were later criticised for unlabelled PII. A vendor's majority-vote analysis says "In SPY, we found more than half of the PII appears to be unlabelled" and that "Every other public dataset also exhibits some form of overgeneration" [vendor claim; the method is a 5-detector majority vote plus regexes, not human review]. — [Protegrity blog, 2026-11-03](https://www.protegrity.com/blog/the-importance-of-pii-detection/)

### Inferences
- **(a) Internal trust, bare minimum.** Labels made by construction are usually right where they exist. The realistic error is PII-like text the writer LLM added without a label, plus boundary and type slips. One reviewer, blind to the redactor's output, reading a simple random sample of test and test_ood records whole and asking "is any PII unlabelled, mis-bounded or mis-typed?" targets exactly the failure that the lean datasets were criticised for. With zero errors found, the one-sided 95% upper bound on the record-level error rate is about 2.95% at n = 100, 1.98% at n = 150, 1.49% at n = 200, and 0.99% at n = 300 [computed: exact binomial, 1 − 0.05^(1/n), infinite population]. Pick n so that the bound is smaller than the score differences the team will act on.
- If the sample finds errors, fix the whole error class across all splits. Do not fix only the sampled records or only where the redactor disagrees (the first round explains why the latter biases scores upward) [prior round].
- **(b) Publication, bare minimum.** Fill the eight NeurIPS minimal RAI fields: `rai:hasSyntheticData` = true, `prov:wasGeneratedBy` naming the generator models, prompts and validators, and a sentence on human checking. Add a short card covering generation, labels-by-construction, the size and result of the human sample, limitations (synthetic text, not tested on real Vietnamese text, research/evaluation use), and the fact that all values are fictional. Answer the checklist items on agreement, crowdsourcing and IRB "No" or "N/A" with a one-line reason. That meets every hard requirement found. The agreement study and the multi-stage protocol in the first-round report are good practice, not requirements.
- The card is misleading only if it implies more checking than was done. "Automated validation" without saying what it was (Gretel's wording) is the pattern to avoid [prior round]. Stating "no inter-annotator agreement was measured; labels come from generation; a single reviewer checked n random records and found k errors (95% upper bound x%)" is honest and meets the precedent bar.

### Gaps
- No venue, framework or regulator was found that states a minimum human-check size for a synthetic test set. Every sample size above is the team's choice, anchored on precedents and binomial arithmetic.
- How NeurIPS 2026 reviewers actually treated lean synthetic datasets (compliance or rejection statistics for the RAI requirement) is not published. The track's reflections post gives submission counts only (see Q1).

## Q1. Which items are hard requirements versus recommendations (NeurIPS 2026 E&D, ACL ARR, Hugging Face, Datasheets)? Is agreement or a measured error rate ever mandatory?

### Takeaway
The hard requirements are procedural. NeurIPS 2026 E&D requires a Croissant file with eight named RAI fields, data accessible at submission and public by camera-ready, and the paper checklist; missing RAI fields "may constitute grounds for rejection" and inaccessible data may be desk-rejected. ACL requires the checklist to be completed, but "No" answers with justification are allowed. Hugging Face cards and Datasheets are voluntary. Inter-annotator agreement is asked for only "where available" (NeurIPS) or in optional template sections (HF). No source makes a measured label error rate mandatory.

### Cited Findings

**NeurIPS 2026 Evaluations & Datasets track (hard requirements)**
- The "Minimal Responsible AI metadata" table lists eight fields: `rai:dataLimitations`, `rai:dataBiases`, `rai:personalSensitiveInformation`, `rai:dataUseCases`, `rai:dataSocialImpact`, `rai:hasSyntheticData` (boolean), `prov:wasDerivedFrom` (source dataset URIs, or the seeds used for synthetic data), and `prov:wasGeneratedBy` (provenance: preprocessing, collection and annotation activities). — [NeurIPS 2026 E&D Hosting](https://neurips.cc/Conferences/2026/EvaluationsDatasetsHosting)
- Under `prov:wasGeneratedBy`, authors should describe the labelling schema, annotator instructions, quality control, and "inter-annotator agreement scores where available", and "Describe the human teams, synthetic agents and platforms used to collect, annotate or preprocess the data". For synthetic data, document the seeds, prompts or generator. — [NeurIPS 2026 E&D Hosting](https://neurips.cc/Conferences/2026/EvaluationsDatasetsHosting)
- Consequences: missing RAI fields "may constitute grounds for rejection"; "if your data is not accessible, your submission may be desk-rejected"; and failing to make the dataset public after acceptance "may result in removal from the conference and proceedings". — [NeurIPS 2026 E&D Hosting](https://neurips.cc/Conferences/2026/EvaluationsDatasetsHosting)
- The chairs' May 2026 post says only that submissions missing RAI metadata "will be flagged during review". It does not mention desk rejection, annotation agreement, error rates or human review. — [NeurIPS blog, 2026-05-04](https://blog.neurips.cc/2026/05/04/responsible-ai-metadata-requirements-for-the-evaluations-and-datasets-track-neurips-2026/)
- E&D FAQ: "All data hosting guidelines apply to synthetic datasets as well." Datasets were due in final form by May 6, 2026 and must be public by camera-ready. Datasets over 4 GB need a sample. The FAQ is silent on annotation quality and human validation. — [NeurIPS 2026 E&D FAQ](https://neurips.cc/Conferences/2026/EvaluationsDatasetsFAQ)
- Track outcome: 3,757 valid submissions and 970 accepted (25.8%). The track introduced "mandatory Responsible AI (RAI) metadata", but the post gives no compliance or enforcement figures (only the first 100k characters of the page were read). — [NeurIPS blog, Reflections on the 2026 E&D track, 2026-12-04](https://blog.neurips.cc/2026/12/04/reflections-on-the-neurips-2026-evaluations-datasets-track/)

**NeurIPS 2026 paper checklist (applies to all tracks)**
- "No" or "N/A" is not grounds for rejection if justified. Omitting the checklist means desk rejection. — [NeurIPS 2026 Paper Checklist](https://neurips.cc/public/guides/PaperChecklist)
- Item 13 (new assets): document the dataset and say how consent was obtained from people whose assets are used. Item 14 (crowdsourcing/human subjects): give full participant instructions and pay workers "at least the minimum wage in your country". Item 15: IRB or equivalent "if applicable". Item 16: describe LLM use when it is "an important, original, or non-standard component of the core methods"; writing-only use needs no declaration. No item requires agreement statistics or error rates. — [NeurIPS 2026 Paper Checklist](https://neurips.cc/public/guides/PaperChecklist)

**ACL Rolling Review Responsible NLP checklist**
- The checklist is completed as part of the submission form. "Not answering positively to a question is not grounds for rejection", but a "No" should be justified, and systematic failure to give sections or justifications leads to desk rejection. — [ARR checklist](https://aclrollingreview.org/responsibleNLPresearch/)
- Section D (annotators) asks for instructions (D1), recruitment and pay (D2), consent (D3), ethics review (D4) and demographics (D5). E1 asks about AI-assistant use. No item asks for inter-annotator agreement or label error rates; the nearest are C3 (error bars on results) and B6 (dataset statistics and splits). — [ARR checklist](https://aclrollingreview.org/responsibleNLPresearch/)

**Hugging Face**
- A dataset "may be documented" by a README card. YAML metadata (license, language, tags) is recommended for display and discovery. No section is described as mandatory. — [HF Hub docs, Dataset Cards](https://huggingface.co/docs/hub/datasets-cards)
- The template's "Annotations" section, including inter-annotator statistics and validation, is marked optional. — [HF card template](https://raw.githubusercontent.com/huggingface/huggingface_hub/main/src/huggingface_hub/templates/datasetcard_template.md) [prior round]

**Datasheets for Datasets**
- Datasheets is a voluntary question set. It asks about errors, noise and labelling validation, and it allows skipping questions about people's consent "if the dataset does not relate to people". — [Gebru et al.](https://arxiv.org/abs/1803.09010) [prior round]

**Practice in accepted venues (agreement is often partial)**
- Universal NER v1 (NAACL 2024): unpaid volunteers, "we did not issue any language tests", and secondary annotation on "(at least) a subset", aiming for "at least 5% coverage of each data split". Agreement was reported as per-label F1 for some datasets only (e.g., en_ewt train PER 0.925, ORG 0.533, 20% of docs double-annotated). "Not every dataset had this resolution process." — [Mayhew et al. 2024, UNER](https://arxiv.org/html/2311.09122)
- Only 18% of 591 dataset papers with human annotation reported an error rate. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153) [prior round]

### Inferences
- **Hard requirements, NeurIPS E&D route:** (1) a Croissant file with core fields plus the eight minimal RAI fields; (2) the data accessible at submission and public by camera-ready; (3) the paper checklist, answering items 14 and 15 "N/A" or "No" with a reason if only staff reviewers were used, and declaring LLM use under item 16, since LLM generation is a core method. Agreement, error rates and annotator demographics are recommended, not required.
- **Hard requirements, ACL route:** complete the checklist with justified answers, and declare AI use (E1). D-items can be answered "No" or "N/A" for in-house staff review of fictional data, with a reason.
- **HF-only release:** there is no gate. The only consequences of a thin card are reputational and the risk of misleading users.
- **Is agreement or an error rate ever mandatory?** Not in any source checked. NeurIPS's "where available" wording explicitly allows its absence. UNER shows that partial agreement coverage passed NAACL review, and Klie et al. show that reporting an error rate is the exception, not the norm.

### Gaps
- Whether NeurIPS's online RAI editor or validator enforces more fields than the eight listed was not checked.
- The NeurIPS 2026 Main Track Handbook (LLM policy detail) was not read.
- ACL's E1 wording for LLM-generated datasets (as opposed to writing assistance) was not checked beyond the checklist page.
- The Hugging Face content policy on personal information was not checked. Fictional data probably raises no issue, but this is unverified.

## Q2. Lean precedents: synthetic or LLM-labelled NER/PII datasets released with spot checks or a small human audit. How big was the check, how was it reported, and was it criticised?

### Takeaway
Lean is the norm for synthetic PII data. Most widely used sets (ai4privacy, Gretel, Nemotron-PII, SPY) report no human check at all. The few with one used small samples: REDACT, 2 annotators on 510 entities plus a 25-record missed-entity audit; PrivacyBench, human review of 6 of 21 sub-datasets; OpenAI Privacy Filter, 100 sampled decisions; ReCoPII, 4 annotators on 300 pairs. Criticism has fallen on the no-check datasets, for unlabelled PII, inconsistent label definitions and easy text, and comes mainly from vendors and relabelling papers rather than peer-reviewed audits.

### Cited Findings

**No human check reported**
- **Nemotron-PII (NVIDIA):** fully synthetic, made with NeMo Data Designer, labels added automatically during generation, 55+ PII types. The blog says 100K records (50k train, 50k test) [search summary]; the HF viewer shows train and test splits of 100k rows each. Neither source describes human review, LLM-judge results or error rates. — [NVIDIA blog on HF](https://huggingface.co/blog/nvidia/nemotron-pii); [Nemotron-PII on HF](https://huggingface.co/datasets/nvidia/Nemotron-PII)
- **ai4privacy, Gretel, SPY:** generators named; no human review, agreement or error rate. Gretel says only "automated validation"; SPY presents its method as needing no human supervision. — [ai4privacy card](https://huggingface.co/datasets/ai4privacy/open-pii-masking-500k-ai4privacy); [Gretel card](https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1); [Savkin et al. 2025](https://aclanthology.org/2025.naacl-srw.23/) [prior round]

**Small human audits**
- **REDACT** (multilingual synthetic PII benchmark, June 2026) [preprint]. Two annotators checked 510 entities (10 per type × 51 types): agreement with gold was 99.1% for type and 99.1% for span; inter-annotator raw agreement was 96.4%; the sensitivity tier reached 90.5% agreement but κ = 0.25. A 25-record audit (521 entities) found a missed-entity rate below 3.3%. The paper calls these "independent checks" that "support the synthetic gold" and treats its LLM-as-judge panel as a "diagnostic check rather than ground truth". The small audit size is not listed as a limitation. — [Vats et al. 2026, §4.5, §5.3](https://arxiv.org/html/2606.19881)
- **PrivacyBench (Tonic.ai)** [vendor claim]: labels are "a byproduct of generation rather than a hand-labeling project". Annotators reviewed the generated labels for 6 of 21 datasets, "confirmed 95.8% of them exactly, then added the spans the generator missed". Humans labelled every span in those 6 datasets (25,855 spans) for detection scoring. Version 2.5 removed a net 2,539 spans, mostly organisation labels, after a correction. The number of reviewers is not given. — [Tonic.ai PrivacyBench](https://www.tonic.ai/ai-model-benchmarks/privacy-bench)
- **OpenAI Privacy Filter card**: an evaluation set's gold was incomplete; a reasoning model proposed about 10k missing spans in 8k examples, and humans agreed with all 100 sampled decisions [preprint]. — [OpenAI Privacy Filter card](https://arxiv.org/abs/2608.18274) [prior round]
- **ReCoPII** (Korean contextual PII masking, Oct 2026) [preprint; abstract only]: four annotators labelled 300 sampled pairs and "agree with 88.42% of its sampled KEEP labels", against 26.27% for SPY-style augmentation. — [Lee 2026](https://arxiv.org/abs/2610.35925)
- **Other synthetic-data audits, for scale:** a BioNLP 2025 paper hand-reviewed 100 synthetic NER samples and categorised the errors (unlabelled entities, non-entities tagged) [search summary]; VersaPRM checked 30 auto-labelled items; X-Coder's 150-task human audit found a 12.7% gold error rate [search summary]. — [BioNLP 2025](https://aclanthology.org/anthology-files/anthology-files/pdf/bionlp/2025.bionlp-1.28.pdf); [VersaPRM](https://arxiv.org/pdf/2502.06737); [X-Coder](https://arxiv.org/pdf/2601.06953)
- **Cautionary precedent:** TACRED's authors estimated a 6.7% error rate from 300 instances; a full inspection later found 23.9%. — [Klie et al. 2024](https://arxiv.org/abs/2307.08153) [prior round]

**Criticism**
- A vendor ran five detectors with majority vote, plus regexes as a "proxy for human annotation". It reports that more than half of SPY's PII appears unlabelled, that every other public dataset over-generates to some degree, and about 3.86 entities per ai4privacy row (too easy) [vendor claim; not ground truth; the vendor sells a competing detector and benchmark]. — [Protegrity, 2026-11-03](https://www.protegrity.com/blog/the-importance-of-pii-detection/)
- Hsu & Berlin relabelled 1.12M examples from 77 public datasets, including ai4privacy's validation split for evaluation, because "labels can disagree on what counts as a detection, producing inconsistent training and evaluation signals" [preprint; abstract only]. — [Hsu & Berlin 2026](https://arxiv.org/abs/2610.22597)
- RedactionBench (200 manually annotated, mostly real-seeded documents) says existing benchmarks "conflate extraction mechanics with privacy semantics". In its human evaluation, annotators agreed with only 47.7% of contextual redactions [preprint; abstract only]. — [Brynjólfsson et al. 2026](https://arxiv.org/abs/2606.18782)
- ReCoPII's 26.27% agreement with SPY-style labels (above) is a further criticism of substitution-only labelling [abstract only]. — [Lee 2026](https://arxiv.org/abs/2610.35925)

### Inferences
- **Precedent bar:** releasing with no human check is common but now draws criticism. A small, clearly reported audit (REDACT-scale, about 25–100 records read whole, plus an entity sample) has passed without criticism so far; only arXiv versions exist, so no reviewer verdict is known. Reporting a check of a few hundred records with a bound would put vipii above every synthetic PII precedent found.
- **What the audit should target:** the criticism is almost all about unlabelled PII (overgeneration) and inconsistent definitions, not about wrong labels on spans that exist. A record-level read for missed spans matters more than re-verifying the generator's spans. REDACT and PrivacyBench both measured "added spans the generator missed" separately.
- PrivacyBench's v2.5 net removal of 2,539 spans shows that an errata and versioning mechanism is the cheap substitute for exhaustive pre-release review. Datasheets' maintenance question also asks for one [prior round].

### Gaps
- The full Nemotron-PII card text past the first 100k characters was not read, so a validation statement there cannot be ruled out. The fetch tool noticed odd sample rows (e.g., "Kyle Kyle" tagged `last_name` twice), but these were not verified and are not a citable error rate.
- The Hsu & Berlin and ReCoPII full texts were not read, so their per-dataset disagreement figures are unknown.
- No peer-reviewed independent audit of ai4privacy, Gretel or Nemotron-PII label quality was found. The strongest criticism is a vendor's.
- Gretel's other PII datasets (possibly with LLM-judge scores) were not checked.

## Q3. For internal engineering use, what do industry practitioners do to verify PII-detector test sets? Is there published guidance on minimal verification?

### Takeaway
Industry documentation tells customers to evaluate on their own representative, labelled data. None of it says how much to verify those labels. Microsoft Presidio's own evaluation toolkit relies on template-plus-Faker synthetic data whose labels are correct by construction, with no ground-truth verification step, and splits by template to avoid leakage. AWS scores its own service against labels "generated by human experts" and tells customers to "collect a representative set of inputs, label the text fields of each". Google's docs cover precision/recall tuning but give no test-set procedure. No published guidance on a minimum verification size for a detector test set was found.

### Cited Findings
- **Microsoft Presidio (presidio-research):** the evaluator "creates new synthetic sentences by sampling templates and PII values" (e.g., `My name is {{name}}`) with fake identities. Labels and spans are produced automatically. The README says nothing about verifying ground truth or labelling errors. It recommends template-disjoint train/test splits, "only applicable for synthetically generated data", and warns that vanilla Presidio's results "aren't very accurate". — [presidio-research README](https://github.com/microsoft/presidio-research)
- **AWS Comprehend Detect PII service card:**
  - "To evaluate the accuracy of Detect PII, Comprehend compares the service predictions to results generated by human experts". A prediction is correct only if type and start/end both match.
  - "We recommend that customers assess the service on their own content". To set a threshold, "a customer may collect a representative set of inputs, label the text fields of each, and try higher or lower thresholds".
  - It also advises periodic retesting for drift. No verification procedure for customer labels is given.
  — [AWS AI Service Card, Comprehend Detect PII](https://docs.aws.amazon.com/ai/responsible-ai/comprehend-detectpii/overview.html)
- **AWS community guidance:** build test data from made-up personal data, not real customer records, and include tricky cases (names that are common words, unusual phone and date formats, multi-line addresses) [search summary]. — [AWS Builder Center](https://builder.aws.com/content/3Lo2NDjRSZhJK7DQIMLSk5CGxOS/detecting-and-masking-pii-with-amazon-comprehend-before-you-call-a-model)
- **Google Cloud Sensitive Data Protection:** defines precision and recall with a worked street-address example and recommends likelihood thresholds per infoType to trade them off. No test-set construction or verification guidance was found. — [Google SDP, Match likelihood](https://docs.cloud.google.com/sensitive-data-protection/docs/likelihood)
- **NVIDIA GLiNER-PII model card:** labelling of the evaluation benchmarks (Argilla PII, ai4privacy, Gretel PII) is listed as "Hybrid: Automated, Human" [search summary]. — [NVIDIA GLiNER-PII model card](https://build.nvidia.com/nvidia/gliner-pii/modelcard)
- **OpenAI Privacy Filter:** gold labels of an evaluation set were found incomplete and corrected with a reasoning model plus a 100-item human check [preprint]. — [OpenAI Privacy Filter card](https://arxiv.org/abs/2608.18274) [prior round]

### Inferences
- **Internal regex scoring:** the industry baseline for a synthetic test set is "labels by construction, no human verification" (Presidio). vipii's generation-then-validators pipeline already exceeds that. The known weakness of the Presidio approach is unlabelled PII-like text. Templates cannot add any, but free-writing LLMs can, which is why vipii needs at least the small blind missed-PII sample that Presidio-style data does not.
- AWS's own evaluation uses expert labels, but its advice to customers is just "label a representative set". By that standard, a single reviewer checking a random sample is in line with vendor practice for internal threshold-setting.
- Two practices from these sources are cheap and worth copying: template- or card-disjoint splits (Presidio), so the regex is not tuned on the test cards; and periodic re-testing (AWS).

### Gaps
- Private AI's benchmark methodology was not found in the search.
- No vendor doc (Microsoft, AWS, Google, Private AI, OpenAI) states a minimum sample size or error tolerance for verifying a customer's PII test set.
- Presidio's official docs evaluation page returned 404; only the presidio-research README was read.

## Q4. Do Vietnamese data-protection law or EU AI Act Article 10 require human review of test or validation data here?

### Takeaway
No. Vietnam's PDPL (Law 91/2025/QH15, in force 1 January 2026; Decree 356/2025 replaced Decree 13/2023 on the same date) covers data that identifies or helps identify a specific individual. Fictional records don't, and the law has no test-data review rule. EU AI Act Article 10 applies only to high-risk systems and asks for datasets that are, "to the best extent possible", free of errors, with no human-review mandate. A gateway PII redactor in Vietnam is very likely neither high-risk nor on the EU market, and high-risk obligations now start 2 December 2027.

### Cited Findings
- PDPL definition of personal data: "digital data or information in other forms that identify or helps to identify a specific individual". De-identified data is no longer personal data. In force 1 January 2026. Decree 356/2025 formally replaced Decree 13/2023. The law also requires personal-data protection measures "within AI systems". — [DLA Piper, Data Protection in Vietnam](https://www.dlapiperdataprotection.com/?c=VN&t=law); [Tilleke & Gibbins](https://tilleke.com/insights/vietnams-new-personal-data-protection-law-a-closer-look)
- Vietnam's Law on Artificial Intelligence (No. 134/2025/QH15) was passed 10 December 2025 and took effect 1 March 2026. Providers self-classify systems, and the Prime Minister issues the high-risk list. High-risk obligations include data governance, documentation, human oversight and conformity assessment, with details left to implementing decrees [law-firm summaries via search]. — [Baker McKenzie](https://www.bakermckenzie.com/en/insight/publications/2026/02/vietnam-artificial-intelligence-law-foundation-and-outlook); [Duane Morris](https://blogs.duanemorris.com/vietnam/2026/03/03/vietnam-the-first-law-on-artificial-intelligence-what-you-must-know/)
- EU AI Act Article 10 covers training, validation and testing data of high-risk AI systems. Para 3: data sets must be relevant, sufficiently representative and, "to the best extent possible, free of errors and complete". Para 6: for high-risk systems that are not trained, paragraphs 2–5 "apply only to the testing data sets". No human review or specific error rate is required. — [AI Act Article 10](https://artificialintelligenceact.eu/article/10/)
- The Digital Omnibus on AI, Regulation (EU) 2026/1744 (signed 8 July 2026, published in the Official Journal 24 July 2026), moves standalone high-risk obligations to 2 December 2027 and embedded ones to 2 August 2028. — [European Parliament Legislative Train](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai)

### Inferences
- Fully fictional records are outside the PDPL's definition, so no PDPL duties attach to the dataset itself. The PDPL's AI-system security duty applies to the gateway's processing of real user data, not to the test set. The card should still state that the values are fictional and say how coincidence with real people was avoided. That is a disclosure point, not a legal requirement.
- Article 10(6) would apply only if the redactor were a high-risk system on the EU market: it would then reach the rule-based redactor's *test* set, but only as an error-minimisation and representativeness duty, without human review. That premise very likely does not hold.
- The brief's reference to Decree 13/2023 is outdated; cite PDPL 91/2025 and Decree 356/2025.

### Gaps
- The statutory Vietnamese text of the PDPL and the AI Law was not read; definitions come from law-firm summaries.
- Whether the Vietnamese high-risk AI list (Prime Minister's decision) or the AI Law's implementing decrees include PII filtering or AI gateways was not checked.
- Whether Regulation 2026/1744 amended the wording of Article 10 was not confirmed. The legislative-train page mentions only the bias-processing provision, which the final deal kept under a strict-necessity standard.
