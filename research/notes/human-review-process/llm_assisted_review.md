# LLM-assisted annotation review for span-level PII/NER: accuracy, anchoring, correlated errors and routing

Scope note: these notes cover evidence up to December 2026. Older studies (2009–2014 pre-annotation work, 2021 CHI/CSCW work) are labelled with their year. "Search snippet" means the figure came from a search-result summary and was not checked against the full paper. Vendor blogs are flagged as vendor claims.

## 1. How accurate are LLMs as span annotators / reviewers for NER, PII and de-identification, and where do they fail?

### Takeaway
LLMs are now about as error-prone as skilled crowdworkers on span tasks, at a tiny fraction of the cost, but they agree only moderately with humans. On multilingual NER the best LLMs reach about 0.50 F1 against human annotation, where humans agree with each other at about 0.74 F1. The typical failures are guideline-specific: over-annotating generic mentions, under-annotating in some languages, confusing related labels, ignoring guideline conventions such as GPE vs ORG, and putting span boundaries somewhere other than where humans put them. LLM de-identification tends to be high-precision and lower-recall, so the main risk is missed PII. Vietnamese-specific evidence is thin but points the same way: a published Vietnamese NER effort found prompted GPT-4 pre-tagging not accurate enough to use.

### Cited Findings
- **LLMs vs humans as span annotators (Kasner et al., EACL 2026 MME workshop; arXiv first posted April 2025).** Six LLMs were tested on three span tasks: data-to-text error spans, MT error spans and propaganda techniques. The models were Llama 3.3 70B, GPT-4o, Claude 3.7 Sonnet, DeepSeek-R1 70B, o3-mini and Gemini 2.0 Flash Thinking. LLM–human agreement is only "moderate", and LLMs make errors "at a similar rate as skilled crowdworkers" — [arXiv abstract](https://arxiv.org/abs/2504.08697)
  - Manual check of 216 LLM annotations: 49.5% were correct and 9.2% partially correct. Reasoning models reached 56.4% correct. Of 108 sampled human crowd annotations, 45.3% were correct — [arXiv HTML v4](https://arxiv.org/html/2504.08697v4)
  - Even the LLM spans rated correct had only 24% hard (51% soft) character overlap with human spans. Boundary placement differs a lot even when both sides find the issue — [arXiv HTML v4](https://arxiv.org/html/2504.08697v4)
  - Cost per 1k outputs: crowdworkers about $500; o3-mini $3.60; Claude 3.7 Sonnet $10.5. Time per output: crowd 129.1 s; Claude 3.7 Sonnet 9.0 s — [arXiv HTML v4](https://arxiv.org/html/2504.08697v4)
  - Failure modes: right issue but wrong category; over-flagging (for example markup noise); misreading the input; a less diverse category distribution than humans. GPT-4o sometimes flagged a span as an error while its own explanation called it correct. On propaganda, human γ = 0.31 vs best LLM γ = 0.16 (Claude 3.7) — [arXiv HTML v4](https://arxiv.org/html/2504.08697v4)
  - Prompt sensitivity: chain-of-thought made Llama 3.3 under-annotate (0.8 vs 2.4 annotations per output; F1 0.09 vs 0.20). Removing the annotation guidelines lowered F1 for both models tested — [arXiv HTML v4](https://arxiv.org/html/2504.08697v4)
- **Multilingual NER (Universal NER v2, April 2026, LREC 2026 submission).** Gemini 2.5 Flash Lite, Claude Sonnet 4 and GPT-5 Mini were each prompted with the human guidelines and compared with human annotation on 19 test sets — [arXiv HTML](https://arxiv.org/html/2604.12744v1)
  - The best average F1 was Claude at 0.497. Human inter-annotator agreement averages 0.741 F1, and all LLMs are "substantially below" it — [arXiv HTML](https://arxiv.org/html/2604.12744v1)
  - Over-annotation: on the PUD parallel sets, GPT and Gemini produce 30–90% more entities than humans. On English PUD, humans annotated 682 entities and GPT produced 1,262, mostly generic, non-named references. Under-annotation: on Hebrew and Korean, all three models produce 30–60% fewer entities than humans — [arXiv HTML](https://arxiv.org/html/2604.12744v1)
  - Guideline failures: models ignored the rule to tag geopolitical entities as ORG and missed the nationality vs location distinction. PER is easiest; LOC and ORG are harder. Vietnamese is not among the languages analysed — [arXiv HTML](https://arxiv.org/html/2604.12744v1)
- **LLM pre-annotation on clinical medication extraction (Goel et al., Google, Dec 2023; older).** Results on i2b2 medication extraction, 216 test documents — [arXiv HTML](https://arxiv.org/html/2312.02296v1):
  - The raw LLM had recall 0.850 and precision 0.762 (F1 0.804). A human base rater had recall 0.789 and precision 0.893.
  - After expert refinement, F1 was 0.907 from the LLM base vs 0.910 from the human base.
  - Mean human time fell from 26.67 to 11.32 min per document (−58%).
  - Pattern: the LLM over-includes and humans prune; deleting a span is much faster than adding a missing one.
- **GPT-4 de-identification (Scientific Reports, Jan 2025; search snippet).** GPT-4 reached precision 0.9925 and recall 0.8318, so it missed roughly one identifier in six while rarely flagging non-PII — [PMC11785955](https://pmc.ncbi.nlm.nih.gov/articles/PMC11785955/). A 2025 survey argues that LLM de-identification evaluations rely on classification metrics that "fail to capture the full variety of errors" (search snippet) — [arXiv 2509.14464](https://arxiv.org/html/2509.14464v1)
- **Vietnamese.**
  - VietMed-NER (Vietnamese medical spoken NER, 18 entity types) reports that "using prompt engineering with large language models like GPT-4 for pre-tagging did not achieve acceptable accuracy". The authors fell back to gazetteer pre-tagging plus human review — [arXiv HTML v3](https://arxiv.org/html/2406.13337v3)
  - RECAP (hybrid regex + LLM PII detection, 13 low-resource locales, about 150 vi_VN samples) reached weighted F1 0.468 → 0.539 → 0.571 across its three phases for vi_VN. Vietnamese gained less from LLM refinement than Swedish (0.396 → 0.703). The LLM prompt needed explicit Vietnamese name-order instructions — [arXiv HTML](https://arxiv.org/html/2510.07551v1)
  - En-ViMedNER (2026) reports few-shot GPT-5.4 F1 of about 34 in one 3-shot setting on Vietnamese biomedical NER (search snippet) — [arXiv PDF](https://arxiv.org/pdf/2608.29890)
- **Low-resource non-English pre-annotation (AnnoHID, ACL 2026 demo; Bahasa Indonesia medical social media; Gemini 2.5 Flash; 21 participants).** Raw LLM NER scored precision 0.55, recall 0.30, F1 0.39 against an expert. Human review raised it to F1 0.46, vs 0.43 for manual annotation with no LLM. Within-group span F1 consistency was 0.70 LLM-assisted vs 0.55 manual — [ACL Anthology PDF](https://aclanthology.org/2026.acl-demo.67.pdf)

### Inferences
- For a synthetic dataset where the writer LLM produced the tags, the LLM reviewer is effectively a second annotator. Expect it to catch label and type errors fairly well, and to be noisier on (a) boundary conventions, (b) guideline-specific rules (what counts as PII, nested or adjacent spans, titles and honorifics in Vietnamese names) and (c) omissions. Evidence from UNER v2 and Kasner et al. suggests LLM–human disagreement on boundaries will be large even when both "see" the entity. Reviewer prompts should therefore embed the dataset's own boundary rules and examples, and humans should score boundary changes separately from label changes.
- LLMs over-annotate in some languages and under-annotate in others, so the direction of LLM error on Vietnamese PII cannot be assumed. The project should measure it on a small human-labelled pilot before trusting "keep" verdicts.
- Precision-heavy, recall-light behaviour in LLM de-identification means the residual-error sample should be designed mainly to find missed spans (false negatives), not just wrong labels.

### Gaps
- No peer-reviewed study was found that measures LLMs as *reviewers* (keep/fix/reject verdicts) of LLM-written span annotations, as opposed to LLMs as first-pass annotators.
- No study was found that evaluates any LLM on Vietnamese PII span annotation specifically. VietMed-NER gives only a qualitative statement. RECAP's vi_VN sample is small, about 150 items.
- The per-identifier-type breakdown of GPT-4's de-identification misses in the Scientific Reports 2025 paper was not verified.

## 2. What happens to human quality and speed when annotators see pre-annotations or LLM suggestions?

### Takeaway
Pre-annotation reliably increases agreement with the suggestion. Agreement with the gold standard improves only when the suggestions are good, and humans become measurably less likely to add things the model missed. Time savings are inconsistent:
- **Large savings:** a 58% cut in one LLM clinical extraction study; POS-tagging time from about 7.5–11.5 to about 2.5 min per 10 sentences (2010).
- **Moderate:** 14–22% in dictionary-based clinical NER (2014).
- **None:** clinical de-identification (2014), a Bahasa Indonesia NER study (2026), and a subjective labeling task where suggestions made annotators slower (2025).

For a de-identification-like task the most relevant classic study (South et al. 2014) found that machine pre-annotation slightly lowered quality and saved no time.

### Cited Findings
- **Fort & Sagot 2010 (LAW IV, POS tagging on the Penn Treebank; older).** — [ACL Anthology PDF](https://aclanthology.org/W10-1807.pdf)
  - Pre-annotation improved accuracy and inter-annotator agreement, but "biases do appear and should be taken into account".
  - Annotation time fell from about 7.5 min (Annotator 1) and 11.5 min (Annotator 2) per 10 sentences to about 2.5 min with a good tagger.
  - A 96.4%-accurate tagger did not speed annotation significantly more than an 81.6%-accurate one. The authors put the useful threshold between 66.5% and 81.6% accuracy.
  - The weaker annotator's accuracy rose with pre-annotation "whether it be good or bad": 94.6 → 95.2 with the 81.6% tagger, 94.1 → 97.1 with the 96.4% tagger. The strongest annotator dropped from 98.1 to 95.8 with the weaker tagger, attributed to lapses in concentration, and was stable with the best tagger (98.4 → 98.2).
  - Recommendation: biases "should be identified and notified to the annotators".
- **Earlier work summarised by Fort & Sagot (2010).** — [ACL Anthology PDF](https://aclanthology.org/W10-1807.pdf)
  - Fort et al. (2009) argued that in *named-entity* annotation, pre-annotation biases annotators toward what is already marked, "preventing them from noticing entities that were not pre-annotated".
  - Marcus et al. (1993) found that correcting pre-tagged text took half the time of manual tagging and gave half the disagreement.
  - Dandapat et al. (2009) found untrained annotators more influenced by pre-annotation than trained ones.
- **Lingren et al. 2014 (JAMIA; dictionary pre-annotation of 1,400 clinical trial announcements, diagnoses/signs/symptoms; older).** Time savings were 13.85–21.5% per entity, and IAA was 93.4–95.5%. There was "no statistically significant difference for IAA and annotator performance", and the authors concluded pre-annotation saved cost "without introducing bias" — [PubMed 24001514](https://pubmed.ncbi.nlm.nih.gov/24001514/)
- **South et al. 2014 (J Biomed Inform; de-identification of MTSamples, HIPAA PHI classes; older).** — [PMC5627768](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768/) / [PubMed 24859155](https://pubmed.ncbi.nlm.nih.gov/24859155/)
  - Machine pre-annotation (the BoB de-id system) plus an interactive interface "did not improve annotation quality for most PHI classes and did not provide statistically significant time-savings".
  - Mean time per annotation was 13.7 s on raw text vs 13.6 s with pre-annotation.
  - Averaged exact F1 was *higher* on raw documents (0.84 vs 0.81, p = 0.0018).
  - Raw annotation gave better data for patient names, other person names, relative names, street/city/state/country, other organization names and health care unit names.
  - Low-quality pre-annotations introduced false positives, and the authors suggest the time spent deleting false positives cancelled out the savings.
  - Coverage: recall went from 0.66 with 1 reviewer to a plateau of 0.92 with 7. Two annotators gave the best F1. For a de-id reference standard, "it is better to err on the side of high recall".
- **Levy et al. 2021 (CHI; 18 clinicians annotating clinical concepts; older).** Clinicians generally calibrated when to trust the aid. However, "when presented with fully pre-populated suggestions, these expert users exhibit less agency: accepting improper mentions, and taking less initiative in creating additional annotations" — [arXiv](https://arxiv.org/abs/2103.04725)
- **Schroeder, Roy & Kabbara 2025 (pre-registered; 410 Prolific annotators; >7,000 annotations; GPT-4 and Llama 3.1 70B suggestions; subjective quote labeling; reported as ACL 2025 Findings).** — [arXiv HTML](https://arxiv.org/html/2507.15821v1)
  - Suggestions did *not* speed annotators up. In the NYC set, baseline was 54.3 s per item vs 66.2–91.1 s with suggestions.
  - Suggestions shifted labels strongly toward the LLM: full 5/5 crowd overlap with the LLM rose from 8% to 38% when suggestions were pre-highlighted (p = .001).
  - Using LLM-assisted labels as ground truth inflated the suggesting model's weighted F1 from 0.47 to 0.79 (GPT-4) and from 0.44 to 0.79 (Llama).
  - The authors warn against evaluating a model on labels it helped produce, and against reading high IRR as reliability when annotators saw the same suggestions.
- **Choi et al. 2024 (EMNLP main, "The LLM Effect"; 4 policy experts; Latin-square design).** — [arXiv HTML](https://arxiv.org/html/2410.04699v1)
  - Annotator–LLM agreement (Cohen's κ) rose from 43.9% without suggestions to 71.5% with them (paired t-test over 176 paragraphs, p ≈ 1e-14).
  - Speed rose from 96.4 to 225.0 words per minute.
  - Authors' conclusion: experts "tend to become anchored to and biased by these LLM outputs". The sample is small.
- **Akter et al. 2025 (BEA workshop; topic coding of school improvement plans).** LLM assistance improved efficiency but "may introduce anchoring bias that awareness prompts alone do not eliminate", so warning annotators was not sufficient — [ACL Anthology](https://aclanthology.org/2025.bea-1.34/)
- **AnnoHID 2026 (ACL demo, Bahasa Indonesia).** LLM assistance did not reduce annotation time. The authors observed "normalization bias", where annotators accepted LLM-suggested concept IDs "without critically evaluating" them. They cite this as consistent with Wang et al. 2024 and Choi et al. 2024 — [ACL Anthology PDF](https://aclanthology.org/2026.acl-demo.67.pdf)
- **Wang et al. 2024 (CHI, "Human-LLM Collaborative Annotation Through Effective Verification of LLM Labels"; search snippets only).** Showing *wrong* LLM labels hurt human accuracy. Snippets disagree on whether adding LLM explanations helped beyond showing the label alone — [DOI 10.1145/3613904.3641960](https://api.openalex.org/works/doi:10.1145%2F3613904.3641960)
- **Ambiguous video labeling (arXiv 2510.21798, 18 annotators; search snippet).** CLIP pre-annotation cut time by 23.11%. The authors say their metrics cannot show that assistance "eliminates anchoring" — [arXiv HTML](https://arxiv.org/html/2510.21798v3)

### Inferences
- The two failure modes that matter most for a PII review are both documented:
  - **Accepting a wrong suggested fix:** Levy 2021; Schroeder 2025; AnnoHID 2026.
  - **Not adding a span the model missed:** Fort et al. 2009, via Fort & Sagot; Levy 2021.

  For the flagged-record queue, showing the reviewer's proposed corrected text as an editable pre-fill is the riskiest presentation. Showing the original record plus a pointer to the disputed span, and asking the human to decide, is less anchoring. Humans should also be asked to re-scan the whole record for omissions.
- Agreement statistics computed after humans have seen the LLM verdict will overstate reliability (Schroeder 2025; Choi 2024). The project's reported human–LLM agreement should come only from blind passes.
- Experienced annotators were less swayed in the 2009–2010 POS work and in Levy's experts, but still lost initiative with fully pre-populated suggestions. A small, trained native-speaker team helps but is not protection on its own.
- Time savings are unreliable when the suggestion quality is middling (South 2014; AnnoHID 2026). Since each record is short and humans must verify anyway, a blind-first protocol may cost little extra time relative to a suggestion-first protocol. This is an inference that should be checked in a pilot.

### Gaps
- No controlled study was found of LLM *review verdicts* (keep/fix/reject) shown to humans on span-level PII; existing evidence is on pre-annotation or label suggestions.
- No study was found on anchoring effects in Vietnamese annotators or Vietnamese text.
- Full numbers from Wang et al. CHI 2024 (verifier accuracy, human accuracy by condition) were not retrieved; the Megagon page returned HTTP 403.

## 3. Which review designs limit anchoring and measure reviewer vigilance?

### Takeaway
The strongest evidence-backed lever is cognitive forcing: humans commit to their own judgment before seeing the AI's. This reduces overreliance but does not eliminate it, and people dislike it. Disclosure or warnings alone do not remove anchoring. Seeded known-answer items ("gold" or "honeypot" questions) are standard practice for measuring annotator quality and correlate with accuracy on regular items. However, no rigorous study was found that measures how often *reviewers* catch planted errors in span annotation, so the project would have to measure that itself.

### Cited Findings
- **Cognitive forcing (Buçinca, Malaya & Gajos, CSCW 2021; N = 199; older).** Three cognitive-forcing designs were compared with simple explainable-AI conditions and a no-AI baseline. Two features matter here:
  - forcing a decision before seeing the AI,
  - slowing the process.

  Results:
  - They "significantly reduced overreliance on AI compared to the simpler approaches".
  - They did not eliminate it.
  - Participants rated the most effective designs least favourably.
  - Benefits concentrated in people high in Need for Cognition.

  — [arXiv](https://arxiv.org/abs/2102.09692)
- **Warnings are insufficient.** Anchoring persisted despite awareness prompts — [Akter et al., BEA 2025](https://aclanthology.org/2025.bea-1.34/). AI disclosure in Schroeder et al. made no notable difference to helpfulness ratings or speed (78.0 vs 78.8 s) — [arXiv HTML](https://arxiv.org/html/2507.15821v1)
- **Presentation matters.** Pre-highlighted suggestions produced the largest convergence on the LLM (8% → 38% full consensus with the LLM). The authors suggest showing model confidence or multiple alternative suggestions rather than one set, to reduce homogenisation — [Schroeder et al. 2025](https://arxiv.org/html/2507.15821v1). Fully pre-populated suggestions reduced experts' initiative to add annotations, compared with label recommendations — [Levy et al. 2021](https://arxiv.org/abs/2103.04725)
- **Notify annotators of known biases.** Fort & Sagot recommend identifying pre-annotation biases and notifying annotators "so that they can be extra careful during correction" — [ACL Anthology PDF](https://aclanthology.org/W10-1807.pdf)
- **Golden questions.** A 2025 study on incentivising annotation quality with golden questions found that annotators who answer them correctly also tend to be more accurate on regular items. Good golden questions should have high certainty and match the format of normal items, so they cannot be spotted (search snippet) — [arXiv 2505.19134](https://arxiv.org/html/2505.19134v1)
- **Vendor practice (vendor claim).** Production gold sets are commonly 150–300 items, seeded at 5–10% of task volume. Gold sets reportedly catch per-annotator and per-class systematic errors that random audits miss — [AI Taggers blog](https://aitaggers.com.au/blog/gold-set-consensus-qa-annotation). A practitioner post recommends seeding the QA sample with known-answer items to test the reviewer too — [DEV Community](https://dev.to/taskmonkai/how-many-labels-should-a-reviewer-check-sample-sizes-for-annotation-qa-3odg)
- **Acceptance gates.** The xView dataset's expert stage required batches to pass a gold standard at precision 0.75 and recall 0.95, with remediation of failures (search snippet) — [arXiv](https://arxiv.org/pdf/1802.07856)
- **Multiple independent passes.** Independent human passes raise PHI recall with diminishing returns: 0.66 with one reviewer, plateauing at 0.92 with seven; two annotators gave the best F1 — [South et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768/)

### Inferences
These are design proposals for the vipii review, based on the findings above.
- **Residual-error sample (LLM "keep" records): fully blind.**
  - Reviewers should not see the LLM verdict, should not know the record was passed, and should not see which model wrote it.
  - Interleave passed records, a few flagged records and seeded-error records in one randomised queue, so the queue composition gives nothing away.
  - The human marks the spans (or keep/fix/reject) independently. Only that blind judgment counts toward the residual error-rate estimate.
- **Flagged records: blind first, then reveal (cognitive forcing).**
  - Step 1: the human reviews the record unaided and records a verdict, plus a corrected tagging if needed.
  - Step 2: the LLM's verdict and fix are revealed, and the human may revise, giving a reason code (for example: accept-LLM, keep-mine, both-wrong).
  - Log both decisions. The before/after flip rate is itself a direct measure of anchoring.
  - If two-step review is too costly, show the LLM's *location* of the problem (span highlight plus issue category) but not its corrected text. Keep the "re-scan whole record for missed PII" checkbox mandatory.
- **Seeded errors for vigilance.**
  - Plant known errors at roughly 5–10% (vendor practice, not evidence-based) into both queues. Error types should match the dataset's risk profile: dropped PII span, boundary shifted by one syllable, wrong label between confusable Vietnamese PII types, a non-PII span tagged as PII, and a secret or confusable value left untagged.
  - Seeds must look like normal records.
  - Per-reviewer detection rate on seeds estimates vigilance. It can be used to correct the residual-error estimate: if reviewers catch only a fraction *d* of seeded errors, observed residual errors understate the true rate by about 1/*d*. This classic error-seeding / capture-recapture logic is an inference; no annotation-specific validation was found.
  - Seeds can also be planted *into records the LLM reviewer sees*. This measures the LLM reviewer's own recall per error type, which is not otherwise observable.
- **Reason codes.** Requiring a short reason for each *accept* of an LLM fix is a lightweight forcing function. No study was found that isolates "justify accepts" for span annotation, so treat it as plausible, not proven.
- **Use annotator strengths.** Trained annotators were less swayed in older studies, and Need for Cognition moderated the benefit of forcing functions. Rotate which reviewer gets which queue, and track per-reviewer flip and seed-detection rates rather than assuming the team is uniform.

### Gaps
- No peer-reviewed study was found that reports reviewer detection rates for planted errors in text or span annotation audits; the evidence for seeding rates is vendor or practitioner guidance.
- No study was found that isolates the effect of "justify your accept" prompts on span annotation accuracy.
- No study was found comparing blind-first vs suggestion-first protocols specifically for NER/PII spans; the cognitive-forcing evidence comes from AI-assisted decision tasks.

## 4. How big is the risk of same-family self-preference and correlated misses, and do cross-family reviewers or ensembles help?

### Takeaway
LLM judges favour their own outputs and outputs from similar models. The bias is linked to self-recognition and to low perplexity, meaning the judge finds the text familiar. So using a reviewer from a different family than the writer is the right default. But cross-family review is not independent review: errors of strong LLMs are correlated across providers and architectures, and the correlation grows with capability. Panels of diverse models reduce intra-model bias, but the human residual sample must still be sized as if the LLM's misses overlap with the writer's.

### Cited Findings
- **Self-recognition drives self-preference (Panickssery, Bowman & Feng 2024, NeurIPS 2024).** GPT-4 and Llama 2 can distinguish their own outputs from other LLMs' and humans' with non-trivial accuracy. Across fine-tuning, there is "a linear correlation between self-recognition capability and the strength of self-preference bias" — [arXiv](https://arxiv.org/abs/2404.13076)
- **Familiarity drives the bias (Wataoka et al. 2024).** GPT-4 shows significant self-preference. LLM judges give significantly higher scores to lower-perplexity outputs than humans do, "regardless of whether the outputs were self-generated" — [arXiv](https://arxiv.org/abs/2410.21819)
- **Similarity bias and converging mistakes (Goel et al. 2025, ICML 2025).** Using an error-overlap similarity metric, CAPA, LLM-as-judge scores favour models similar to the judge, which generalises self-preference. "Model mistakes are becoming more similar with increasing capabilities, pointing to risks from correlated failures" — [arXiv](https://arxiv.org/abs/2502.04313)
- **Correlated errors across providers (Kim, Garg & Peng 2025, ICML 2025; over 350 LLMs).** On one leaderboard dataset, models agree 60% of the time when both err. "Larger and more accurate models have highly correlated errors, even with distinct architectures and providers." The correlation propagates into LLM-as-judge evaluation — [arXiv](https://arxiv.org/abs/2506.07962)
- **Family-conditioned preference (Awuni et al., Sept 2026; open-weight families Llama 3.1, Qwen 2.5, Gemma 2, Yi 1.5; 9,312 pairwise judgments).**
  - Same-family lift was 3.4–8.4 percentage points, positive for all four families.
  - Global same-family preference statistic: 0.067 (95% CI 0.053–0.084, p = 0.0002).
  - 55.4% of AB/BA swapped pairs reversed, showing strong order sensitivity.
  - Panel composition changed 18.5% of pairwise outcomes relative to a family-balanced reference.

  — [arXiv](https://arxiv.org/abs/2609.17857)
- **Juries (Verga et al. 2024, "Replacing Judges with Juries").** A Panel of LLM evaluators (PoLL) built from smaller models of disjoint families outperformed a single large judge across 6 datasets. It "exhibits less intra-model bias", at over seven times lower cost — [arXiv](https://arxiv.org/abs/2404.18796)
- **Position and other judge biases (Zheng et al. 2023, MT-Bench; older).** The paper documents position, verbosity and self-enhancement biases in LLM judges. GPT-4 judges still reach over 80% agreement with human preferences, the same level as human–human agreement — [arXiv](https://arxiv.org/abs/2306.05685)

### Inferences
- **Correlation 1: writer and reviewer share blind spots.** In this dataset each record's tags come from the writer model (Fable, Gemini or GPT). A cross-family reviewer removes the self-recognition and own-style familiarity channel (Panickssery; Wataoka). It does not remove shared blind spots common to strong LLMs (Kim 2025; Goel 2025). For example, all frontier models may share the same convention for Vietnamese name boundaries or the same confusion between two ID formats. "LLM said keep" should therefore be treated as weaker evidence on exactly those systematic error types. Seeded errors and the blind human sample are what reveal them.
- **Correlation 2: all three writer families are also the candidate reviewer families.** Any reviewer is a writer elsewhere in the dataset, so the reviewer may share conventions it applied in its own records. Error rates should be reported per (writer family × reviewer family) cell, and the human residual sample should be stratified by that cell so that a weak pairing cannot hide in the aggregate.
- **Two-reviewer variant.** If budget allows, review each record with the two families that did not write it, and route any disagreement to humans. Juries reduce intra-model bias (Verga 2024), and disagreement between diverse reviewers is a cheap uncertainty signal. Agreement between them is still not independent confirmation (Kim 2025).
- **Order effects.** Order sensitivity in LLM judges is large (55.4% AB/BA reversals in Awuni 2026). Prompts that show the original and the "expected" tagging, or list options in a fixed order, should be checked for order effects. Running the review twice with shuffled option or label order on a subset is a cheap test.

### Gaps
- No study was found that measures self-preference or family bias specifically for *span-annotation review* (keep/fix/reject of tagged text). All cited evidence is on free-text generation judging or multiple-choice/benchmark errors.
- No evidence was found on correlated errors across Claude, Gemini and GPT on Vietnamese text or PII tagging specifically.

## 5. How should LLM disagreement, confidence or multiple reviewers decide which records humans see, and how should the residual error be estimated?

### Takeaway
Uncertainty-based routing works:
- Allocating human effort by LLM uncertainty beats random allocation, by up to 21% in CoAnnotating.
- Learned verifiers flag wrong LLM labels better than raw logit confidence.
- Per-entity confidence thresholds can auto-accept 55–90% of reports while sending low-confidence ones to experts.

For estimating residual error with a small human sample, prediction-powered inference and confidence-driven inference give statistically valid intervals while using the LLM to reduce the number of human labels needed. The sampled human labels must be collected blind for this to be valid.

### Cited Findings
- **CoAnnotating (Li et al., EMNLP 2023; older).** Uses LLM uncertainty to estimate where the LLM is capable and allocates the rest to humans. Up to 21% performance improvement over a random allocation baseline — [arXiv](https://arxiv.org/abs/2310.15638)
- **Verifier-based routing (Wang et al., CHI 2024; search snippets).** A three-step pipeline: the LLM labels and explains, a verifier scores the label and explanation, and humans re-annotate the lowest-scored instances. The verifier "better identifies incorrect LLM labels" than a logit-based uncertainty baseline — [DOI 10.1145/3613904.3641960](https://api.openalex.org/works/doi:10.1145%2F3613904.3641960). The related MEGAnno+ system supports "exploratory verification of LLM labels by humans" — [arXiv](https://arxiv.org/abs/2402.18050)
- **Confidence-based selective automation (RadAnnotate, March 2026; radiology entity labeling).** With entity-specific confidence thresholds, it auto-annotates 55–90% of reports at a 0.86–0.92 entity match score and routes low-confidence cases to expert review — [arXiv](https://arxiv.org/abs/2603.16002)
- **Confidence-Driven Inference (Gligorić et al. 2024).** Combines LLM annotations and confidence to choose which items get human labels. It gives valid confidence intervals and guarantees results "no less accurate than if we only relied on human annotations", while cutting needed human annotations by over 25% in three settings — [arXiv](https://arxiv.org/abs/2408.15204)
- **Prediction-Powered Inference (Angelopoulos et al. 2023, Science; older).** Valid confidence intervals from a small labelled set plus model predictions on a large unlabelled set, with no assumptions about the model. Better predictions give tighter intervals — [arXiv](https://arxiv.org/abs/2301.09633)
- **Caution on evaluation contamination.** Labels produced with LLM assistance inflate that LLM's measured F1, from 0.47 to 0.79 in Schroeder et al. So any validation labels used to estimate LLM-reviewer accuracy must come from un-assisted (blind) humans — [arXiv HTML](https://arxiv.org/html/2507.15821v1)
- **Diminishing returns of extra human reviewers on PHI recall.** Recall went from 0.66 with 1 reviewer to a plateau of 0.92 with 7 — [South et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627768/)

### Inferences
- Suggested routing for about 1,250 test and test_ood records:
  - **Tier A, always human:** LLM verdict fix or reject; any disagreement between two cross-family reviewers, if two are used; low reviewer self-reported confidence; records containing rare or confusable PII types; records where the reviewer's fix changes span boundaries only (boundary conventions are where LLMs and humans diverge most, per Kasner 2025).
  - **Tier B, blind random sample of "keep" records:** stratified by writer family × reviewer family × split (test vs test_ood) × PII type mix. This sample estimates residual error.
  - **Tier C, seeds:** distributed across both tiers.
- **Sample size for Tier B.** For a pure binomial estimate, finding zero errors in *n* blind-reviewed passed records gives an approximate 95% upper bound of 3/*n* on the residual error rate: n = 300 bounds it below about 1%; n = 150 below about 2%. Applying PPI or confidence-driven inference, with LLM verdicts as predictions, can tighten the interval for the same human effort. Both require that the human labels in the sample are blind. This is a standard statistics inference, not taken from a cited annotation study.
- **Correct for vigilance.** Correct the residual estimate for human vigilance using seed detection rates (see section 3). Report the residual estimate per stratum, not just in aggregate, because correlated LLM misses (section 4) are likely to cluster in specific PII types and writer–reviewer pairings.
- **Calibrate the router.** Confidence scores from LLM reviewers are weaker routing signals than learned verifiers or disagreement (Wang 2024). If only one reviewer is used, a cheap extra signal is a second pass by the same reviewer with shuffled prompt order or option order, routing any self-inconsistency to humans.

### Gaps
- No study was found that applies PPI or confidence-driven inference to *span-level* annotation error rates. Published demonstrations are on classification or statistical estimates, so adapting them to per-span or per-record error needs care: for example, whether to define the estimand as a record-level error indicator.
- No published comparison of routing signals (verbalised confidence vs cross-family disagreement vs self-consistency) was found for NER/PII span review.
- Exact verifier precision and recall and human-accuracy numbers from Wang et al. CHI 2024 were not retrieved; the page was blocked.
