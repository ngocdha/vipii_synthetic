# Automated and targeted error detection as a replacement for broad human review of span annotations

Scope: evidence current to December 2026 on how much of the error a human span reviewer finds can be found more cheaply by automatic detectors, LLM re-taggers and PII-specific sweeps, and whether a flagged-only human review leaves a measurable residual. This round does not repeat the first-round findings in `research/notes/human-review-process/`. Those notes cover benchmark error rates, LLM-as-annotator accuracy, anchoring, correlated LLM errors, PPI and two-phase estimation, and the Reiss/CleanCoNLL history; they are cited here only where needed.

Markers: **[2026 preprint]** / **[2025 preprint]** / **[2024 preprint]** = arXiv, not peer reviewed; **[search summary]** = figure from a search-result summary, source page not read; **[abstract only]**; **[vendor]** = commercial or product documentation; **[blog]** = practitioner blog; **[computed]** = my own arithmetic from the cited numbers; **[project fact]** = from the repository code, not an external source.

## Q1. What does the annotation error detection (AED) literature report about recall and precision on span/NER errors, and which methods need no trained model?

### Takeaway
On span labelling with real (not injected) errors, no single automatic detector catches most errors. The best model-based flaggers (Retag, label aggregation, ensembles) reach about **0.33 recall on CoNLL-2003** and **0.53–0.75 on three ~500-sentence "SI" sets (Companies, Flights, Forex)**. Confident learning is precise (0.39–0.92) but recall is low (0.18–0.46). Training-free surface methods (variation n-grams, label entropy) are near-useless for recall (variation n-grams: 0.01–0.17) but are the only family good at *inconsistencies*, so the two families complement each other. A ranked review of the top ~5% of CoNLL sentences from a cleanlab-style scorer catches roughly half the erroneous sentences [computed]. The practical implication is that automatic AED is a **prioritiser that finds roughly a third to three quarters of errors**, not a certifier.

### Cited Findings
**Klie, Webber & Gurevych, "Annotation Error Detection", Computational Linguistics 49(1), 2023** (read in the arXiv v1 HTML; the final CL tables may differ slightly) — [arXiv](https://arxiv.org/abs/2206.02280); [CL DOI](https://dx.doi.org/10.1162/coli_a_00464); [arXiv HTML v1](https://arxiv.org/html/2206.02280v1)
- 18 methods re-implemented and compared on one benchmark:
  - **No trained model** (surface form or pretrained embeddings): Variation n-grams (VN), Label Entropy (LE), Weighted Discrepancy (WD), kNN Entropy (KNN), Mean Distance (MD).
  - **Trained model with k-fold cross-validation:** Retag (RE), Classification Uncertainty (CU), Confident Learning (CL), Dropout Uncertainty, Prediction Margin, Label Aggregation (LA), Projection Ensemble (PE), Diverse Ensemble (DE), Item Response Theory.
  - **Single training run** (training dynamics): Curriculum Spotter, Leitner Spotter, Datamap Confidence.
  - **Aggregation:** Borda Count (BC).
- **Span datasets and their error rates:**

  | Dataset | Sentences with errors | Erroneous spans |
  |---|---|---|
  | CoNLL-2003 | 217 of 3,380 (6.42%) | 262 of 5,505 (4.76%) |
  | SI Companies | 224 of 500 (44.8%) | 325 of 1,365 (23.8%) |
  | SI Flights | 43 of 500 (8.6%) | 49 of 1,196 (4.1%) |
  | SI Forex | 63 of 520 (12.1%) | 98 of 1,263 (7.8%) |

  Only the token-level GUM set is marked as randomly injected noise.
- **Span-level flaggers, precision / recall (best configuration, Table C.1):**

  | Method | Companies | CoNLL | Flights | Forex |
  |---|---|---|---|---|
  | CL | 0.83 / 0.35 | 0.39 / 0.18 | 0.92 / 0.27 | 0.73 / 0.46 |
  | DE | 0.57 / 0.58 | 0.26 / 0.30 | 0.41 / 0.80 | 0.52 / 0.81 |
  | LA | 0.78 / 0.48 | 0.29 / 0.31 | 0.60 / 0.73 | 0.65 / 0.76 |
  | RE (Retag) | 0.80 / 0.53 | 0.30 / 0.33 | 0.61 / 0.73 | 0.67 / 0.75 |
  | VN | 0.69 / 0.06 | 0.60 / 0.01 | 1.00 / 0.17 | 1.00 / 0.07 |

- **Span-level scorers, AP / precision@10% / recall@10%:**

  | Method | Companies | CoNLL | Flights | Forex |
  |---|---|---|---|---|
  | CU | 0.70 / 0.87 / 0.21 | 0.17 / 0.18 / 0.34 | 0.68 / 0.29 / 0.76 | 0.70 / 0.71 / 0.71 |
  | BC | 0.68 / 0.83 / 0.20 | 0.14 / 0.13 / 0.24 | 0.49 / 0.24 / 0.63 | 0.54 / 0.49 / 0.49 |
  | LE | 0.41 / 0.38 / 0.09 | 0.19 / 0.17 / 0.32 | 0.10 / 0.10 / 0.27 | 0.11 / 0.09 / 0.09 |
  | WD | 0.45 / 0.48 / 0.11 | 0.16 / 0.17 / 0.32 | 0.11 / 0.12 / 0.32 | 0.14 / 0.20 / 0.20 |
  | KNN | 0.61 / 0.75 / 0.18 | 0.12 / 0.13 / 0.24 | 0.07 / 0.07 / 0.20 | 0.16 / 0.14 / 0.14 |

- **Span F1 summary (Table 3):** RE 0.32 on CoNLL and 0.64–0.70 on the SI sets; LA 0.30 / 0.59–0.70; DE 0.28 / 0.55–0.64; CL 0.24 / 0.42–0.57; VN 0.02 / 0.11–0.29.
- **Authors' conclusions:**
  - Borda Count, Diverse Ensemble, Label Aggregation and Retag "perform especially well across tasks and datasets".
  - Classification Uncertainty and Retag are easy to implement and do well.
  - Model-based methods detect *errors* well but *inconsistencies* poorly; LE, KNN and WD show the opposite pattern, so combining both may help.
  - VN usually has high precision and is worth running when the data has enough surface-form overlap. LE, KNN and VN are the options when machine learning is unsuitable.
  - Skipping cross-validation mostly hurts recall.
  - Retag with a *lower-recall* model raises AED recall for token and span labelling (more disagreements), at the cost of precision and more items to inspect.
  - Performance drops substantially on real corpora compared with artificial noise.
  - The paper gives no recommendation for how many flagged items to check.
- **Scope limit:** the benchmark covers errors in instance labels, not tokenisation or segmentation. The parts I read do not say whether *missing* (unannotated) spans are detectable.

**Wang & Mueller 2022, "Detecting Label Errors in Token Classification Data" (cleanlab)** — [ar5iv HTML](https://ar5iv.labs.arxiv.org/html/2210.03920); [arXiv](https://arxiv.org/abs/2210.03920)
- 11 sentence-scoring methods were compared on CoNLL-2003 test, using CoNLL++ as ground truth. The authors did not use Reiss et al.'s corrections because about 8% of them are wrong.
- 186 sentences (5.38%) contain at least one token error.
- **Best method:** "worst-token" self-confidence. With an off-the-shelf bert-base-NER model it scored AUPRC 0.4357, AUROC 0.9058 and lift at #errors 9.02; xlm-roberta-large scored AUPRC 0.4021 and AUROC 0.9141.
- B-/I- prefixes were ignored, so boundary-only errors are not counted. The evaluation deliberately focuses on "more severe" type confusions such as LOC vs ORG.
- **[computed]** Lift 9.02 × base rate 5.38% ≈ 48.5% precision at k = #errors (top 186 sentences). At that k, precision equals recall, so reviewing the top ~5.4% of sentences finds about half of the erroneous sentences.
- **Inputs required (cleanlab docs):** token labels plus "out-of-sample `pred_probs` obtained from a token classification model via cross-validation"; output is a per-sentence quality score for ranked review — [cleanlab token classification tutorial](https://docs.cleanlab.ai/stable/tutorials/token_classification.html) [vendor]

**Clustering of mention embeddings (CoNLL#, LAW XX at ACL 2026; arXiv 2612.15763)**
- PCA then UMAP on sentence embeddings, with silhouette outliers per entity type; no NER training mentioned.
- Precision against CoNLL# corrections: 5 of the top 5 (100%), 7 of the top 10 (70%), 32 of the top 50 (64%). Recall not reported.

— [arXiv](https://arxiv.org/abs/2612.15763)

**OntoNotes 5.0 re-annotation (Bernier-Colborne & Vajjala)** [2024 preprint] — [arXiv HTML](https://arxiv.org/html/2406.19172)
- **Detection was semi-automatic, without NER predictions as the flag source:**
  - a script with three boundary rules (leading determiners, trailing possessives, leading/trailing punctuation);
  - 10-fold "HardEval" token lists;
  - manual review of all mentions of the four rarest types;
  - inspection of frequent mention–type pairs.
- **Result:** span and/or type corrected for 7.92% (train), 7.84% (dev) and 7.59% (test) of mentions.
- **Train changes by kind:** 6,171 span-only, 428 type-only, 118 both, 320 deleted, 353 added, 40 split, 8 merged.
- **[computed]** Span-only changes are about 83% of the 7,438 train changes, so boundary convention errors dominated.
- **Authors' caveats:**
  - They focused on precision, not recall, so overlooked mentions were not systematically searched for.
  - The methods are "not exhaustive, and cannot find all annotation errors".
  - No estimate of remaining errors is given.

**ActiveAED (Weber & Plank, Findings of ACL 2023)** [abstract only / search summary]
- An AUM-based detector that repeatedly queries a human for corrections inside its loop.
- It beat the prior state of the art on 7 of 8 datasets across 5 tasks, by up to 6 AP points.

— [ACL Anthology](https://aclanthology.org/2023.findings-acl.562); [arXiv](https://arxiv.org/abs/2305.20045)

**Already in the first-round notes (precision of ranked flag lists):**
- Reiss et al. 2020: ensemble-flagged CoNLL labels were truly wrong 23–34% of the time; review stopped when the hit rate fell below 20%.
- Northcutt et al. 2021: 51% of confident-learning flags were confirmed across 10 test sets.

— [Reiss et al. 2020](https://aclanthology.org/2020.conll-1.16.pdf); [Northcutt et al.](https://arxiv.org/abs/2103.14749)

### Inferences
- **The blind LLM re-annotation step is Klie's "Retag" with an LLM as the model.** It is the best-performing family in the benchmark: recall 0.33 on CoNLL and 0.53–0.75 on the ~500-sentence SI sets. The SI sets are close in size to vipii's test (923) and test_ood (326) splits, so model-based AED is not ruled out by dataset size.
  - Klie's low-recall-model effect suggests a *less* aligned re-tagger produces more disagreements and higher AED recall. A different-family LLM re-tagging from raw text, with spans hidden, is the right shape.
- **Cleanlab or confident learning needs a trained Vietnamese PII token classifier with k-fold out-of-sample probabilities.** On a 2,205-record dataset that is 1–2 days of work (e.g., an XLM-R or PhoBERT fold run). Its real-error recall (CL 0.18–0.46) is not better than Retag's. For a 1–2 person team it is optional; Retag plus surface checks give most of the value.
  - The regex redactor under test must not be the "model": that would bias gold toward the system being scored (first-round finding).
- **Training-free surface methods should target inconsistencies, not recall:**
  - label entropy over identical normalised values;
  - variation n-grams over identical contexts;
  - Klie's evidence that VN is precise when there is surface overlap.

  Synthetic data written from a fixed card and value-pack design has a lot of repeated values and contexts, which favours VN/LE precision.
- **Expect boundary errors to be the largest single class once missing-span errors are swept** (OntoNotes: 83% of changes were span-only [computed]). Boundary errors are the class rule scripts handle best: OntoNotes used three conditional rules.
- **Assume any automatic AED stack will miss somewhere between a quarter and two thirds of real errors** (recall 0.33–0.75 for the best single flaggers; real noise is harder than injected noise). Planted-error recall will overstate it.

### Gaps
- No AED benchmark on PII or de-identification spans, on Vietnamese, or on LLM-written gold was found. All recall figures are from CoNLL newswire or the three small SI sets.
- Klie's tables do not break recall down by error type (missing vs wrong label vs boundary), and I could not confirm what the paper says about missing-span detectability.
- Wang & Mueller report no recall at a fixed review budget beyond the lift figure; the ~48% figure is my derivation.
- ActiveAED per-dataset numbers were not read.

## Q2. How well do LLMs, single or cross-family, detect missing or wrong spans compared with humans, and does requiring two-family agreement give enough recall to replace human breadth?

### Takeaway
On PII, a frontier LLM run as a blind re-annotator finds identifiers human gold missed, and its "this is missing" flags are highly precise:
- 49 of 49 checked were true PHI [2026 preprint].
- 100 of 100 in OpenAI's card [2026 preprint].

LLM recall against human gold is about 0.93–0.98 on clinical PHI, at or above a single human annotator against adjudicated gold (about 0.89 entity recall on i2b2 2014; different corpus, so only indicative). Cross-family ensembles add little:
- A 3-family majority vote raised recall only from 0.981 to 0.986.
- About 20% of misses were shared by all of the top four models.

**Requiring agreement of two families (AND) lowers recall.** For screening, use the union (OR) of families, and keep a small random human check for the misses they share.

### Cited Findings
**Institution-specific LLM prompting for PHI (Texas Children's; 8 LLMs × 3 prompts)** [2026 preprint] — [arXiv HTML](https://arxiv.org/html/2608.17051v1)
- **Data:** 100 pediatric oncology notes with 5,322 gold PHI spans; 49-note validation set with 409 spans.
- **Single-model results:**
  - Claude Sonnet 4.6 (Baseline prompt): recall 96.0%, precision 88.3%, F1 0.920 (0.918 ± 0.001 over 5 trials).
  - Opus 4.8: recall 93.1%.
  - Targeted prompt: Sonnet recall rose from 0.958 to 0.975.
- **Gold misses:**
  - The LLMs redacted 414 identifiers absent from gold. Experts reviewed 49 of them; all 49 were true PHI.
  - Re-annotating the 10 notes with the highest model–gold discrepancy added 227 spans (1,531 → 1,758, +14.8% [computed]): 209 geographic, 9 name, 9 other IDs. Missed items were institution abbreviations, building and campus names, and OR location codes.
- **Baselines on the same corpus:**

  | System | Recall | Precision |
  |---|---|---|
  | Regex only | 57.4% | 96.4% |
  | spaCy NER + regex | 77.3% | 34.4% |
  | Stanford TiDE | 75.9% | — |
  | OpenMed PII | 80.1% | 69.4% |

- **Ensembles and voting:**
  - 14 multi-agent and ensemble configurations: none beat the single-pass Precision prompt on F1 (0.906–0.908 vs ≈0.907).
  - A cross-family majority vote (Sonnet + DeepSeek + Kimi, at least 2 of 3) raised recall to 0.986 from 0.981 and lowered precision to 0.832 from 0.844.
  - "Across the top four LLMs, 20.3% of false negatives were shared."
  - Ensembles cost about 6× single-pass inference.
- **Authors' limitations:**
  - The re-annotated notes were chosen by discrepancy, which biases results toward the models.
  - The gold had no independent double annotation.
  - The prompt addenda were tuned in-sample.

**OpenAI Privacy Filter model card** (from the first-round report, not re-read) [2026 preprint] — [arXiv](https://arxiv.org/abs/2608.18274)
- A reasoning model marked about 10k missing spans in 8k evaluation examples, and humans agreed with all 100 sampled decisions.
- Its rulings on spans found only in gold agreed with humans just 85% of the time.

**Human annotator recall for comparison (i2b2/UTHealth 2014 de-id corpus)** — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- Individual annotators against the adjudicated gold: entity-based micro precision 0.904, recall 0.887, F1 0.895; token-based F1 0.930.
- Per-category entity F1 was high for NAME 0.957 and DATE 0.949. It was very low for some ID and organisation subtypes:

  | Category | Entity F1 |
  |---|---|
  | ID:BIO ID | 0.032 |
  | ID:HEALTH PLAN | 0.167 |
  | LOCATION:DEPARTMENT | 0.389 |
  | LOCATION:ORGANIZATION | 0.454 |

- **Annotator error types:**
  - confusing ID subtypes (BIOID vs MEDICALRECORD);
  - tagging non-PHI look-alikes ("2/2" as DATE);
  - missing PHI inside paragraphs and unformatted tables.

**LLM ensembles as label-error flaggers (Nahum et al., EMNLP 2025; binary and ordinal tasks, not spans)** — [ACL Anthology](https://aclanthology.org/2025.emnlp-main.1360); [arXiv HTML](https://arxiv.org/html/2410.18889v2)
- **Method:** 4 LLMs (GPT-4, PaLM 2, Mistral 7B, Llama 3 8B) × 4 zero-shot prompts, with averaged probabilities. An item is flagged when the ensemble confidently disagrees with the original label.
- **Precision:** above 95% confidence, "over two-thirds" of flagged labels were human errors.
- **Ensemble effect:** adding models and prompts raised ROC AUC and error-detection F1 and reduced variance.
- **Verification effort:** two experts re-annotated every disagreement (about 180 items).
- **Expert-estimated error rates:** 6.2–21.2% across four TRUE datasets.

**Error mix of LLM-produced NER labels** [2026 preprint] — [arXiv HTML](https://arxiv.org/html/2608.30827)
- Shares of erroneous mentions across 12 LLM label variants:

  | Error type | Range across variants |
  |---|---|
  | Missing mention (FN) | 13.5–63.0% |
  | Hallucinated mention (FP) | 12.3–64.3% |
  | Wrong type | 0.3–50.2% |
  | Partial boundary | 7.9–33.9% |

- FN and FP each dominate 5 variants. Type errors dominate only on NoiseBench (CoNLL) and are near zero with two entity types (BC5CDR).

**From first-round notes (relevant limits):**
- LLM spans judged correct still had only 24% hard character overlap with human spans — [Kasner et al.](https://arxiv.org/html/2504.08697v4).
- Errors of strong LLMs are correlated across providers ("larger and more accurate models have highly correlated errors, even with distinct architectures and providers") — [Kim, Garg & Peng 2025](https://arxiv.org/abs/2506.07962).

### Inferences
- **For missing PII, a blind LLM re-tag is the closest substitute for human breadth.** Its recall on clinical PHI (0.93–0.98) is at least a single human's (0.887 vs adjudicated gold, different corpus), and its "missing" flags are almost all real.
  - The risk sits in the shared blind spots: about 20% of misses were common to four frontier models. In the PHI study these were domain-specific identifiers (institution abbreviations, location codes).
  - The vipii analogue is likely Vietnamese-specific forms: house and ward abbreviations, plate numbers, bank-account strings without keywords, and names written without diacritics. This is an inference to test, not a finding.
- **"Two families must agree" is the wrong rule for a screener.** AND gives higher precision and lower recall. The PHI majority-vote result shows even the more lenient 2-of-3 rule buys only +0.5 points of recall.
  - Route a record to humans if *either* non-writer family's blind re-tag disagrees with gold (OR rule).
  - Use AND only to *auto-apply* a fix without human review, e.g. both non-writer families independently add the same span with the same label. Even then, log it so a later random sample can check auto-applied fixes.
- **LLM re-taggers will flag many boundary differences that are convention, not error** (24% hard overlap, Kasner). Pre-normalise boundaries with the guide's deterministic rules before diffing (see Q3) so LLM boundary noise does not flood the human queue.
- **Wrong labels between confusable ID types** are where both humans (i2b2 ID-subtype F1 0.03–0.17) and LLMs (type errors up to 50% of NER errors in some setups) are weak. For vipii, format rules (length, prefix, checksum) decide most ID-type labels, so a deterministic format-to-label check should outperform both humans and LLMs on this class (Q3).
- **Cost:** ensembles cost about 6× a single pass with no F1 gain. Two non-writer families, each run once, is the sensible ceiling; a third adds little.

### Gaps
- No study measures LLMs detecting *missing spans in LLM-written synthetic gold*, or any LLM detection of span errors in Vietnamese text.
- No head-to-head study on the same corpus compares an LLM re-tagger's error-detection recall with a human reviewer's.
- No study reports detection recall for `disclosed`-type attribute errors or for "unnatural language" judgements by LLMs.
- The OpenAI card figures were not re-verified in this round.

## Q3. Which cheap, targeted PII heuristics (untagged-string sweeps, cross-record consistency, confusable-ID checks) catch residual errors, and how much?

### Takeaway
High-recall pattern sweeps are well proven for structured identifiers:
- A Philter-style design (171 PHI regexes, a 133-pattern safe list and a large whitelist; everything not whitelisted is flagged) reached **99.92% recall at about 78.6% precision** on i2b2 2014.
- A precision-oriented regex set reached only 57.4% recall on the PHI corpus above.

Recall comes from design: default-flag and whitelist rather than enumerating patterns. Consistency scripts ("annotated here but not there", label entropy) are standard practice in de-id corpora, but no one reports how many errors they find. Boundary-rule scripts are the precedent for the dominant class in re-annotation projects. None of these sweeps covers names and addresses without keywords as reliably as numeric identifiers, which is where the LLM re-tag (Q2) is needed.

### Cited Findings
**Philter (Norgeot et al., npj Digital Medicine 2020)** — [PMC7156708](https://pmc.ncbi.nlm.nih.gov/articles/PMC7156708/)
- **Design:**
  - 171 PHI regexes (salutations, emails, phones, DOB, SSN, postal codes);
  - 133 safe-phrase regexes;
  - census and Social Security name lists applied only to NNP tokens;
  - a whitelist of about 195,000 tokens.

  Every token not explicitly whitelisted is removed.
- **Results:**

  | Corpus | Recall | Precision | F2 |
  |---|---|---|---|
  | i2b2 2014 test | 99.92% | 78.58% | 94.77 |
  | UCSF | 99.46% | 78.28% | 94.36 |

  Physionet deid scored 69.84% recall on i2b2; Scrubber 87.80%.
- **Residual PHI on i2b2:** only a handful of instances (doctor 5; patient, street, city, other location and ID numbers 2 each; username 1). Zero remained for dates, phones, faxes, ZIPs, ages and medical record numbers. On UCSF the residual was mostly provider phone/fax (45) and provider locations (43).

**Regex alone vs NER** [2026 preprint] — [arXiv HTML](https://arxiv.org/html/2608.17051v1)
- A precision-oriented regex set on the same PHI corpus: recall 57.4%, precision 96.4%.
- Adding spaCy NER: recall 77.3%, precision 34.4%.

**Regex covers what NER misses** [search summary] — [PIIBench, arXiv 2604.15776](https://arxiv.org/pdf/2604.15776)
- In a 2026 PII benchmark, "Presidio's regex recognizers provide coverage of DATE, EMAIL, and PHONE that transformer NER models entirely miss".

**Synthetic PII precedent (Gretel synthetic_pii_finance_multilingual)** [vendor] — [dataset card](https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual/blob/main/README.md)
- A GLiNER NER pass was used "to double-check and validate the labeled PII spans" and to "identify any additional PII that may have been inadvertently inserted by the LLM".
- An LLM judge (Mistral-7B) scored quality and conformance, not span accuracy.
- Humans "spot-checked" results, which "largely relied on AI-based validation"; "some errors may still be present". No error rate was reported.

**Consistency scripts in de-id corpus building (i2b2/UTHealth 2014)** — [Stubbs & Uzuner 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4978170/)
- **Annotation set-up:** records were merged per patient so "annotate all" could propagate existing annotations.
- **Consistency script:** it flagged PHI text annotated in one part of a patient's records but not another. The adjudicator added the missing annotations and re-ran it "until no new misses appeared". The number of finds is not reported.
- **Final read-through:** after double annotation, adjudication and scripts, a read-through at about 3 minutes per record found six missed PHI, all minor (e.g., "spring", an age under 90).

**CleanCoNLL** [abstract only] — [arXiv](https://arxiv.org/abs/2310.16225)
- Relabelling used "automatic consistency checking" plus an entity-linking layer as a safeguard; 7.0% of labels were corrected.
- The share of corrections that came from automatic flags is not given in the abstract.

**Surface-consistency AED recall (Klie et al. 2023, span sets)** — [arXiv](https://arxiv.org/abs/2206.02280)
- Recall@10%: LE 0.09–0.32, WD 0.11–0.32.
- VN: precision 0.60–1.00, recall 0.01–0.17.
- These methods are the ones that find *inconsistencies*, which model-based methods miss.

**Boundary-rule script (OntoNotes 5.0)** [2024 preprint] — [arXiv HTML](https://arxiv.org/html/2406.19172)
- Three conditional rules: leading determiners, trailing possessives, leading/trailing punctuation.
- Span-only fixes were the bulk of corrections (6,171 of 7,438 train changes, ≈83% [computed]).

**What vipii already checks** [project fact] — `dataset/tools/vipii.py`, `validate_record`:
- **V03** offsets; **V05** overlaps; **V06** value and checksum errors (`mst_ok`, `luhn_ok`); **V18** normalised-vs-surface consistency for complete, partial, masked and split forms; **V08** placeholder, hotline and sample-domain/name values; **V10** density vs disclosed pieces; **V22** secret formats; **V11** diacritics axis.
- **V04** untagged repeats: digit strings of already-tagged identifiers are a hard fail. Repeats of tagged multi-word PERSON names are only a warning.
- **V22** also flags untagged repeats of secrets.

### Inferences
**Concrete sweeps to add.** Each is a few hours of Python on the existing `vipii.py` helpers. Every hit goes to humans or is auto-classified.
1. **Untagged-candidate sweep** (the Philter principle: flag by default, whitelist the known-safe):
   - **What to flag** when it lies outside every span, negative and secret:
     - any maximal digit run of 4 or more digits, allowing separators (space, dot, hyphen);
     - any `@`-string or URL;
     - any `+84`/`84` prefix;
     - any 1–2 letter plus 4–5 digit plate-like pattern;
     - any run of 2–4 capitalised syllables whose first syllable is a common Vietnamese surname, with or without diacritics;
     - any token after an address keyword (số nhà, ngõ, ngách, phường, quận, xã, huyện, tỉnh, đường, thôn).
   - **Whitelist:** years, times, money amounts, quantities and the guide's hotline list (the code already has a `NOT_PHONE_RE`).
   - This generalises V04 from "repeats of tagged values" to "any PII-shaped string". For digit-bearing identifiers it should approach Philter-level recall, because every numeric identifier is a digit run by construction.
2. **Format-to-label consistency for confusable IDs.** Compute the format class of every span's digits (length, prefix, checksum validity) and flag spans whose label is not the best-fitting class, or that fit two classes. Example classes: 12-digit citizen ID, 9-digit old ID, 10/13-digit tax code, 10-digit mobile with an `0[35789]` prefix, Luhn-valid 16–19-digit card, bank account. This targets the class where humans are weakest (i2b2 ID-subtype F1 0.03–0.17).
3. **Cross-record label entropy.** Group spans by normalised value and by (format class, context keyword) across all 2,205 records. Flag any group with more than one label, or with both tagged and untagged occurrences (VN/LE-style: high precision, aimed at inconsistencies).
4. **Boundary-rule lint.** Flag spans that:
   - start or end with whitespace or punctuation;
   - include an introducing keyword ("SĐT", "số", "CCCD:", "email:");
   - include or exclude honorifics (anh/chị/ông/bà/em) contrary to the guide;
   - include trailing particles;
   - treat the same surface string's boundary differently across records.

   This follows the OntoNotes precedent, where span-only fixes were the majority class.
5. **`disclosed` lint.** Flag `disclosed=true` spans within a few tokens of negation or example cues ("không phải", "ví dụ", "mẫu", "giả sử", "sai", "cũ"). Flag `disclosed=false` spans with no such cue. Flag masked or partial forms whose flag disagrees with the guide's rule.
6. **Run the sweeps against the regex redactor's own blind spots:**
   - Untagged PII that the redactor also misses is invisible in scoring and *inflates* its recall.
   - Untagged PII it catches is counted as a false positive.

   So the sweep must be broader than the redactor's patterns: whitelist-based, not the same regex family. The LLM re-tag is what covers name and address forms no regex anticipates.
- **Expected yield (inference):** sweeps 1–2 should catch nearly all missing or mislabelled *numeric and structured* identifiers. Sweeps 3–5 catch consistency, boundary and flag errors at good precision but unknown recall. None reliably catches untagged free-form names or addresses, or unnatural Vietnamese; those need the LLM re-tag (Q2) and a small human sample (Q4).

### Gaps
- No published figure for how many errors an "annotated here but not there" script finds (i2b2 does not report it), or for how many corrections in CleanCoNLL came from automatic flags.
- No recall figure for any regex or NER sweep on Vietnamese PII was found. Philter's numbers are for English clinical text.
- No source measures automatic detection of `disclosed`-style attribute errors or of unnatural generated text. The Gretel card uses an LLM judge for "quality" but reports no accuracy.

## Q4. Does reviewing only detector-flagged records leave a measurable, acceptable residual error, or does every credible study keep a random sample?

### Takeaway
Flagged-only review cannot measure its own residual: it gives a lower bound on errors, never an upper bound. Every study that reports a dataset error rate *with an interval* used a random or exhaustive sample. Every flagged-only study states its counts as lower bounds or "not exhaustive", and later full passes found more:
- CleanCoNLL found 3.4% of labels that Reiss's flag-driven correction had left untouched.
- TACRED: 6.7% estimated from 300 items vs 23.9% on full inspection.

The mature discipline here, e-discovery technology-assisted review (TAR), requires a random "elusion" sample of the unreviewed pile to certify recall, and has found elusion-only estimates misleading. The legitimate way to shrink the human sample is not to drop it but to make it small and **probability-weighted** toward flagged records, so that it still yields an unbiased residual estimate.

### Cited Findings
- **Northcutt et al. 2021 (confident learning on 10 test sets):** 51% of flagged candidates were confirmed errors. The headline is "an average of at least 3.3% errors", a lower bound because only flagged items were validated [abstract only] — [arXiv](https://arxiv.org/abs/2103.14749)
- **OntoNotes re-annotation:** the methods are "not exhaustive, and cannot find all annotation errors"; no remaining-error estimate or random check was made [2024 preprint] — [arXiv HTML](https://arxiv.org/html/2406.19172)
- **PHI LLM study:** only the 10 highest-discrepancy notes were re-annotated. The authors say this biases results toward the models and makes enhanced-gold results relative, not corpus-wide [2026 preprint] — [arXiv HTML](https://arxiv.org/html/2608.17051v1)
- **SciFact audit (BioNLP 2026):**
  - Method: automated screening by a small language model ($0.11 in API fees) plus "exhaustive manual verification against source publications".
  - Result: an error rate with a CI, 11 of 209 dev pairs (5.3%, 95% CI 2.7–9.2%).
  - The abstract does not report the screener's flag count or recall.

  — [ACL Anthology](https://aclanthology.org/2026.bionlp-1.9/)
- **Gretel synthetic PII:** AI validation plus human "spot-checks"; no error rate reported [vendor] — [dataset card](https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual/blob/main/README.md)
- **SynthAVE (LLM-arena label validation, e-commerce)** [search summary; 2026 preprint] — [arXiv PDF](https://arxiv.org/pdf/2607.07469)
  - The judge flagged bad labels at 98.0% precision and 95.2% recall.
  - The authors caution the figure is "not fully independent of the arena", because agreement cases were accepted when the arena concurred with the synthetic label.
- **TAR / e-discovery practice:**
  - **Elusion test** = a random sample of the documents not slated for review, used to estimate how many relevant items "eluded" the process. A common default is about 383 documents (95% confidence, ±5%) [vendor] — [Relativity docs](https://help.relativity.com/Server2025/Content/Relativity/Active_Learning/Elusion_Test.htm)
  - Elusion-only validation assumes the reviewed pile was coded correctly. One practitioner comparison reports elusion-based recall estimates of 94% and 100% in cases where stratified or full-population validation gave 65% and 64% [blog; search summary] — [ACEDS](https://aceds.org/the-elusion-illusion-and-the-ai-revolution-aceds-blog/)
  - **Lewis, Yang & Frieder (CIKM 2021):** they present what they call the first broadly applicable, statistically valid, *sample-based* stopping rules. Spending more on sampling to cut excess recall usually lowers total cost [abstract] — [arXiv](https://arxiv.org/abs/2108.12746)
  - That paper also states that among earlier rules only Cormack & Grossman's Target rule was statistically valid [search summary]. The Target rule draws 10 random relevant documents and gives 95% reliability for at least 70% recall [search summary] — [Cormack & Grossman 2016](https://plg.uwaterloo.ca/~gvcormac/reliability/cormackgrossman16.pdf)
- **Planted errors overstate detector recall:** AED performance "drops substantially on real corpora compared with artificial noise" — [Klie et al. 2023](https://arxiv.org/abs/2206.02280)
- **From first-round notes:**
  - Klie et al. 2024 survey: TACRED 6.7% from 300 items vs 23.9% on full inspection; it recommends inspecting at least 500 items or the whole dataset and reporting a binomial CI — [arXiv](https://arxiv.org/abs/2307.08153)
  - CleanCoNLL changed 3.4% of labels that the flag-driven Reiss correction had left untouched — [Rücker & Akbik 2023](https://arxiv.org/abs/2310.16225)
  - ATLAS: task-aware adaptive choice of which items to audit, with anytime-valid confidence sequences, "with substantially fewer audits" [2026 preprint] — [arXiv](https://arxiv.org/abs/2610.33262)
  - Prediction-powered inference gives valid intervals from a small labelled set plus model predictions — [arXiv](https://arxiv.org/abs/2301.09633)

### Inferences
- **No credible precedent supports zero random sample** if the dataset card is to state a residual error rate. With flags only, the card can honestly say "N errors found and fixed (a lower bound)", which is what Northcutt- and OntoNotes-style work reports.
- **Bare-minimum design for vipii** (inference, built on Q1–Q3):
  1. **Zero-human automated layer (2–3 developer days):**
     - existing validators;
     - the five sweeps in Q3;
     - blind re-tag by both non-writer LLM families with the full guide, diffed against gold after boundary normalisation;
     - OR-rule routing.
  2. **Seed the detectors, not the humans:** plant about 100 errors (MISS, LABEL on confusable IDs, BOUND, `disclosed` flips) and measure each detector's recall per error type at no human cost. Treat the result as an *upper* bound on real recall (Klie: real noise is harder).
  3. **Human review of every flagged record** in test and test_ood. Adjudicate whole error classes with scripts (the i2b2 "re-run until no new misses" loop), not record by record.
  4. **One small blind random sample of unflagged records**, stratified by writer and over-weighted to test_ood. Its only purpose is to estimate what escaped the detectors (an elusion test).
     - Zero errors in 100 records bounds the escape rate below about 3% (rule of three) [computed].
     - Zero errors in 150 bounds it below about 2% [computed].
     - Use known inclusion probabilities (two-phase or PPI weighting, first-round notes) so flagged and unflagged strata combine into one unbiased residual estimate.
- **Human time** [computed]: at the i2b2 read-through rate of about 3 minutes per record, 150 random records ≈ 7.5 h, and a flagged queue of about 150–250 records ≈ 7.5–12.5 h (more for adjudication). That is roughly 15–30 person-hours of review, versus 135–210 for the first-round protocol. Throughput for vipii is not measured; the rate is borrowed from i2b2.
- **What this design gives up:**
  - inter-annotator agreement figures (no second human pass);
  - per-label noise bands for small labels: 100–150 random records cannot bound per-label error for rare labels, so per-label claims rest on detector coverage;
  - a measured human vigilance rate.

  These should be stated as limitations on the card, not hidden.
- **Unnatural Vietnamese and `disclosed` judgement are the two items no sweep or cited detector certifies.** The random sample is where they get measured; if budget forces a choice, prioritise test_ood.

### Gaps
- No annotation study was found that measures the residual error left by a flagged-only review against a later random or exhaustive audit of the *unflagged* pool, so no direct figure exists for "how much flagged-only review leaves". The Reiss → CleanCoNLL and TACRED comparisons are the closest, indirect evidence.
- The ACEDS elusion-vs-recall figures come from a practitioner blog via a search summary and were not verified.
- Whether 100–150 random records is "acceptable" depends on the dataset card's claim; no external standard for synthetic PII benchmarks was found.
