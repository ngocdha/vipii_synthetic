# Minimal human sampling for an honest statement about evaluation-set label quality: sequential, adaptive and model-assisted designs

Scope: the bare-minimum human check behind a label-quality statement for the vipii test splits. test has 923 records (about 2,000 regex-label spans) and test_ood 326 records (about 650 spans; several labels have only 20–27 spans). An LLM reviewer can screen every record cheaply. These notes build on the first round (report lines 327–422 and `research/notes/human-review-process/sampling_statistics.md`) and do not repeat its interval formulas, its n = 100–300 bound tables, its two-phase estimator or its per-label bias algebra.

How the numbers were made: everything marked [computed] came from scipy 1.16.2 / numpy, using scripts in the session scratchpad (`/private/tmp/claude-501/s/852599114993/scratchpad/calc/a_fixed.py`, `b_seq.py`, `c_more.py`, `d_sim.py`). The scratchpad may be cleared later. Closed forms were checked where they exist; for example, the c = 0 binomial n is ln 0.05 / ln(1 − p_U), which is 148.3 → 149 for 2% and 98.4 → 99 for 3%.

Conventions:
- "Claim ≤ p_U" is a one-sided 95% statement about the record-level error rate: the share of records with at least one span error (wrong, missing, boundary or label).
- For a finite split, "≤ 3% of test" means D ≤ ⌊0.03·923⌋ = 27 erroneous records. The hypothesis to reject is D ≥ 28.
- [preprint] marks work that, as of December 2026, has no peer-reviewed venue on the page I read.

---

## 1. Sequential and curtailed sampling: how many records support "≤ 2%" or "≤ 3%", and how early can one stop?

### Takeaway
- **The c = 0 plan is already the cheapest valid design.** Draw n records at random; the claim holds if none has an error, and the plan fails at the first error found. Required n:
  - binomial: **149 for ≤ 2%, 99 for ≤ 3%**;
  - finite population: test **134 / 93**, test_ood **113 / 84**, both splits pooled (N = 1,249) **140 / 94** [computed].
- **The plan stops early on bad data.** At a true 5% error rate it stops after about 20 records on average [computed].
- **Each error found costs more records.** At ≤ 3% the requirement goes 99 → 157 → 208 records; at ≤ 2% it goes 149 → 236 → 313 [computed].
- **Ad-hoc extension is not valid.** Deciding to "keep going after an error" raises the real 5% risk to 9.3% [computed]. A pre-specified two-look plan (≤ 3%: 112 records with 0 errors, else 175 records with ≤ 1 error) or a Wald SPRT keeps the risk at 5%.
- **Anytime-valid confidence sequences** let you stop or continue at will. They cost about 18% more records at zero errors (test at ≤ 3%: 110 vs 93) [computed].

### Cited Findings
**NIST sequential sampling (Wald-type item-by-item plan).** Plot cumulative defectives against items inspected and decide by two parallel lines:
- acceptance line: x_a = −h₁ + s·n;
- rejection line: x_r = h₂ + s·n;
- with k = log[p₂(1−p₁)/(p₁(1−p₂))], h₁ = log((1−α)/β)/k, h₂ = log((1−β)/α)/k and s = log((1−p₁)/(1−p₂))/k.

NIST's other points:
- Rule of thumb: truncate the plan at three times the sample size of the comparable single plan.
- Worked example (p₁ = 0.01, p₂ = 0.10, α = 0.05, β = 0.10): acceptance with 0 defects is first possible at n = 24. The comparable single plan is (52, 2).
- Efficiency is judged by the average sample number (ASN) curve.

— [NIST/SEMATECH e-Handbook §6.2.6, "What is Sequential Sampling?"](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc26.htm)

**Confidence sequences for sampling without replacement** (Waudby-Smith & Ramdas, arXiv 2006.04347, v4 Jan 2021) [arXiv page lists no venue].
- What they are: time-uniform confidence sets for a parameter of a finite population of size N sampled sequentially without replacement. The sets hold "simultaneously" for n = 1…N, which is what licenses optional stopping and continuation.
- Constructions offered: a generic Bayesian-based construction, plus Hoeffding- and empirical-Bernstein-type sequences.

— [arXiv 2006.04347](https://arxiv.org/abs/2006.04347)

**ATLAS ("Not All Mislabels Are Equal", Lin, Krever, Černý & Xu; Oct–Nov 2026)** [preprint].
- It audits a dataset's mislabel rate with finite-sample, anytime-valid confidence sequences.
- It chooses which items to audit next by label uncertainty and by the item's influence on a downstream score.
- It reportedly reaches the precision of competing anytime-valid methods "with substantially fewer audits". Generic bounds such as Serfling's "can require prohibitively many expert reviews".
- A Bayesian variant needs fewer audits but rests on modelling assumptions.
- The abstract gives no numbers.

— [arXiv 2610.33262](https://arxiv.org/abs/2610.33262)

### Inferences
**(a) Fixed-n plans accepting c errors** [computed]. The table gives the smallest n with P(X ≤ c) ≤ 0.05 at the boundary rate. Binomial values are for an infinite pool. Hypergeometric values use N = 923 (test), 326 (test_ood) and 1,249 (both splits pooled), with D* = ⌊p_U·N⌋ + 1.

| claim | c | binomial | test (D ≥ D*) | test_ood | pooled 1,249 |
|---|---|---|---|---|---|
| ≤ 2% | 0 | 149 | 134 (19) | 113 (7) | 140 (25) |
| ≤ 2% | 1 | 236 | 208 | 169 | 219 |
| ≤ 2% | 2 | 313 | 272 | 214 | 287 |
| ≤ 3% | 0 | 99 | 93 (28) | 84 (10) | 94 (38) |
| ≤ 3% | 1 | 157 | 145 | 128 | 147 |
| ≤ 3% | 2 | 208 | 191 | 164 | 194 |
| ≤ 5% | 0 | 59 | 56 (47) | 52 (17) | 57 (63) |
| ≤ 5% | 1 | 93 | 88 | 81 | 90 |

**(b) Curtailment: how early the plan stops.** Under semi-curtailment the plan stops and fails at the (c+1)-th error; a claim still needs all n records. The table gives the chance of making the claim and the expected number of records checked (ASN), by true error rate [computed]:

| plan | true 0% | 0.5% | 1% | 2% | 3% | 5% | 10% |
|---|---|---|---|---|---|---|---|
| ≤ 3%, n = 99, c = 0 | 1.00 / 99 | 0.61 / 78 | 0.37 / 63 | 0.14 / 43 | 0.05 / 32 | 0.01 / 20 | 0 / 10 |
| ≤ 3%, n = 157, c = 1 | 1.00 / 157 | 0.81 / 146 | 0.53 / 126 | 0.18 / 89 | 0.05 / 65 | 0.00 / 40 | 0 / 20 |
| ≤ 2%, n = 149, c = 0 | 1.00 / 149 | 0.47 / 105 | 0.22 / 78 | 0.05 / 48 | 0.01 / 33 | 0 / 20 | 0 / 10 |
| ≤ 2%, n = 236, c = 1 | 1.00 / 236 | 0.67 / 205 | 0.32 / 159 | 0.05 / 97 | 0.01 / 66 | 0 / 40 | 0 / 20 |

(Each cell is P(claim) / ASN.)

**The hidden cost of a "bare minimum" threshold plan is power.** A c = 0 plan at ≤ 3% passes only when the true rate is well below 3%. With the hypergeometric model, test n = 93 passes with probability 0.81 / 0.59 / 0.38 / 0.15 at true rates of 0.2% / 0.5% / 1% / 2%. test_ood n = 84 passes with probability 0.74 / 0.55 / 0.41 / 0.12 [computed].

The LLM screen raises that chance by fixing errors before the sample is drawn; it does not lower n. For example, suppose the pre-fix rate is 3% and every LLM-flagged record is corrected. Then the residual is 3% × (1 − Se):
- Se = 0.77 leaves 0.69%, and P(0 errors in 93) = 0.53;
- Se = 0.90 leaves 0.30%, and P(0 errors in 93) = 0.76 [computed, hypothetical Se].

**(c) "Extend on error" must be pre-specified.**
- The naive rule (claim at 149 if 0 errors, else go to 236 and claim if ≤ 1, else go to 313 and claim if ≤ 2) has a true consumer risk of **9.3%** at p = 2%. The 3% analogue (99/157/208) is also 9.3% [computed].
- Valid two-look plans, binomial and therefore conservative for the finite splits [computed by exact DP]:
  - **≤ 3%: 112 records with 0 errors, else 175 with ≤ 1.** Risk 4.98%. P(claim)/ASN: 0.81/125 at 0.5%, 0.52/116 at 1%, 0.05/64 at 3%.
  - **≤ 2%: 166 with 0, else 269 with ≤ 1.** Risk 4.97%. P(claim)/ASN: 0.65/183 at 0.5%, 0.30/151 at 1%.
  - Other valid ≤ 3% pairs: (104, 198), (108, 183), (116, 170). Other ≤ 2% pairs: (158, 292), (162, 278), (170, 262).

**(d) Wald SPRT for a proportion** (NIST formulas above).
- Set-up: p_good = 0.75%, p_bad = 3%, producer risk α = 0.10, consumer risk β = 0.05. Then h₁ = 2.051, h₂ = 1.598 and s = 0.01627.
- The claim is made once n ≥ 127 / 188 / 249 / 311 with 0 / 1 / 2 / 3 errors.
- Exact DP shows that Wald's approximations overshoot the consumer risk slightly (5.1%). With β = 0.048 the exact risk is 4.9%; the claim thresholds become 128 / 190 / 251.
- Results with β = 0.048, as P(claim) / ASN: 0.98 / 178 at 0.5%, 0.85 / 237 at 1%, 0.28 / 220 at 2%, 0.05 / 128 at 3%.
- For ≤ 2% (p_good = 0.5%, β = 0.047): thresholds are 195 / 287 / 379, and P(claim) / ASN is 0.94 / 318 at 0.5% and 0.56 / 392 at 1% [computed].
- Reading: the SPRT tolerates errors and is much more likely than c = 0 to support the claim when the true rate is around 0.5–1%. It needs about 30% more records when the data are perfectly clean (128 vs 99) and many more when they are not.

**(e) Anytime-valid confidence sequence (finite population, prior–posterior-ratio construction)** [computed].
- Construction: put a beta-binomial prior π₀ on D, chosen before sampling. After n draws with x errors, D leaves the 95% sequence when π_n(D)/π₀(D) ≤ 0.05. This is the Bayesian-based construction family in Waudby-Smith & Ramdas, and it is valid under any stopping rule.
- Smallest n at which the sequence's upper end reaches the claim:

| split, claim | prior | x = 0 | x = 1 | x = 2 |
|---|---|---|---|---|
| test, ≤ 3% | BetaBin(0.5, 50) | 110 | 196 | 259 |
| test, ≤ 3% | uniform | 238 | 304 | 358 |
| test, ≤ 2% | BetaBin(0.5, 50) | 163 | 280 | 364 |
| test_ood, ≤ 3% | BetaBin(0.5, 50) | 96 | 163 | 207 |
| test_ood, ≤ 2% | BetaBin(0.5, 50) | 131 | 210 | 257 |

- Cost: 14–22% more records than the fixed c = 0 plan when no errors appear (110 vs 93, 163 vs 134, 96 vs 84, 131 vs 113). In return the reviewer can stop, continue or extend at any time without a pre-registered plan.
- A prior concentrated near small error rates matters a great deal: the uniform prior needs about twice as many records.

**(f) "Audit until k errors" (inverse binomial sampling) brings no saving for an upper-bound claim.**
- If the k-th error arrives at record N, the exact upper bound is the Clopper–Pearson upper limit for k − 1 errors in N − 1 records.
- So a ≤ 3% claim needs the 1st / 2nd / 3rd error to arrive no earlier than record 100 / 158 / 209; for ≤ 2% the figures are 150 / 237 / 314 [computed]. These are the fixed-plan numbers shifted by one.
- Its real use is fail-fast estimation when errors are common. At a true 10% rate, k = 3 errors arrive after about 30 records; the Haldane estimate is then (k−1)/(N−1) = 6.9%, with a 95% interval of 2.1–22.8% [computed]. That is enough to say "this split needs full review", and too wide for anything else.

**(g) Practical rule.**
- If the goal is a statement rather than a gate, pre-register a fixed n, say 93–100 per split, and report the exact bound for whatever x is observed (the bound tables are in the first-round notes).
- If the goal is a gate, use the two-look plan in (c).
- Use a confidence sequence only if the team expects to stop and restart informally.

### Gaps
- I did not fetch Wald (1945/1947) or a curtailed-sampling text. The SPRT and curtailment numbers rest on NIST's formulas and exact computation here.
- I did not confirm the peer-reviewed venue of Waudby-Smith & Ramdas 2006.04347; the arXiv page lists none. The prior–posterior-ratio sample sizes above are my own computation with that construction, not figures from the paper.
- ATLAS's abstract gives no audit counts, so its savings cannot be quantified here.
- I did not research risk-limiting election audits (BRAVO/ALPHA), which are the closest applied analogue of sequential auditing.

---

## 2. Model-assisted estimators (PPI and variants, confidence-driven inference, difference estimators): how many human checks they save, and which assumptions are non-negotiable

### Takeaway
**PPI-type estimators save little at these error rates.** These estimators keep uniform random sampling and use the LLM as a control variate. Their saving is capped at τ ≤ 1/(1 − ρ²), where ρ is the correlation between the human label and the LLM output (Dorner et al.). At record error rates of 1–3% and a realistic screener (Se 0.77–0.90, Sp 0.91–0.95), ρ ≈ 0.23–0.55 and **only 5–30% of human labels are saved** [computed]. The literature reports savings of "over 25%" (confidence-driven inference) and an effective sample size up to 50% larger (AutoEval). When the judge is no more accurate than the thing being judged, the ceiling is 2×.

**Using the LLM flag in the sampling design does better.** Stratification with Neyman allocation, or active sampling, gains a factor of 1/[√(Se(1−Sp)) + √((1−Se)Sp)]², which is 1.9× to 7.8× and does not depend on prevalence [derived and computed]. Fogliato et al. report 10× efficiency gains from prediction-based stratification.

**But none of this lowers n for a near-zero upper bound.** All of these are variance (CLT) methods. With about 2 expected errors in the sample, PPI and Wald one-sided "95%" bounds cover only about 85% of the time [simulated].

**Non-negotiable assumptions:**
- the human-checked records are a probability sample with known inclusion probabilities;
- the human label is made blind to the LLM's output;
- the LLM output is fixed before the labels are seen;
- the interval method is valid at the observed error count (exact or betting-based when errors are few).

### Cited Findings
**Dorner, Nastl & Hardt, "Limits to scalable evaluation at the frontier: LLM as Judge won't beat twice the data" (ICLR 2025; arXiv v4 Aug 2026):**
- "no debiasing method can decrease the required amount of ground truth labels by more than half" when "the judge is no more accurate than the evaluated model".
- The sample-efficiency factor τ is the variance of the ground-truth-only estimator divided by the debiased estimator's variance. For tuned PPI, τ ≤ 1/(1 − ρ²), with ρ the Pearson correlation between the true score and the proxy.
- Corollary 7: τ_max ≤ 2 if 0.5 ≤ judge agreement ≤ the model's score.
- Empirically τ "consistently stays below" 2 and is "often substantially smaller than two, especially on MMLU".

— [arXiv 2410.13341](https://arxiv.org/abs/2410.13341); [HTML v4](https://arxiv.org/html/2410.13341v4)

**PPI++ (Angelopoulos, Duchi & Zrnic, arXiv 2311.01453, 2023–24)** adapts automatically to prediction quality and gives confidence sets that "always improve on classical intervals using only the labeled data". This is the power-tuning λ, which falls back to the classical estimator when predictions are useless. — [arXiv 2311.01453](https://arxiv.org/abs/2311.01453). The original PPI, from the same group (Science 2023), is cited in the first-round notes.

**Confidence-driven inference** (Gligorić, Zrnic, Lee, Candès & Jurafsky; NAACL 2025): it uses LLM annotations and LLM confidence to choose which items get human labels. It cut "the needed number of human annotations by over 25%" in each of three tasks (politeness, stance, bias), while keeping intervals valid and "no less accurate than if we only relied on human annotations". — [arXiv 2408.15204](https://arxiv.org/abs/2408.15204)

**AutoEval Done Right** (Boyeau, Angelopoulos, Yosef, Malik & Jordan; arXiv v3 June 2026) [preprint]: PPI-style evaluation "increase[s] the effective human-labeled sample size by up to 50%" in GPT-4 experiments, which is equivalent to about 33% fewer human labels. — [arXiv 2403.07008](https://arxiv.org/abs/2403.07008)

**Stratified PPI** (Fisch et al., arXiv v2 Dec 2024) [arXiv lists no venue]: "simple data stratification strategies" considerably improve basic PPI, giving "substantially tighter confidence intervals than unstratified approaches". Gains come when the autorater's performance varies across strata. The abstract gives no numbers. — [arXiv 2406.04291](https://arxiv.org/abs/2406.04291)

**Active statistical inference** (Zrnic & Candès, arXiv v3 Apr 2026) [arXiv lists no venue]: it labels points "where the model exhibits uncertainty" and keeps "provably valid confidence intervals". It claims the same accuracy "with far fewer samples" than non-adaptive baselines; the abstract gives no number. — [arXiv 2403.03208](https://arxiv.org/abs/2403.03208)

**Fogliato, Patil, Monfort & Perona (ECCV 2024):** stratifying the test set by predicted model performance "consistently provides more precise accuracy estimates" than simple random sampling, "with efficiency gains of 10x" on computer-vision datasets. Model-assisted estimators are "generally more efficient" than labeled-only estimates. — [arXiv 2406.07320](https://arxiv.org/abs/2406.07320)

**PPI is the classical difference estimator** (Mozer, arXiv 2603.19160, Mar 2026) [preprint]: the PPI mean estimator "is algebraically equivalent to the difference estimator of Cassel et al. (1976)", and power-tuned PPI corresponds to the GREG estimator of Särndal et al. Survey sampling's "calibration, optimal allocation, and design-based diagnostics" carry over. — [arXiv 2603.19160](https://arxiv.org/abs/2603.19160)

**Anchoring of human reviewers on AI suggestions** (Beck, Eckman, Kern & Kreuter, arXiv 2509.08514, Sep 2025) [preprint]: a randomized experiment with 2,784 participants. "Requiring corrections for flagged AI errors reduced engagement and increased the tendency to accept incorrect suggestions". Participants sceptical of AI "detected errors more reliably". A related search summary found mixed evidence across other pre-annotation studies. — [arXiv 2509.08514](https://arxiv.org/abs/2509.08514)

### Inferences
**Formulas** (standard; the PPI/difference-estimator identity is Mozer's).
- Notation: N records, of which n are human-checked by simple random sampling. Y is the human "record has an error" indicator and f the LLM flag.
- Difference / PPI estimator: θ̂ = (1/N)Σ_all f_i + (1/n)Σ_lab (Y_i − f_i).
- Power-tuned estimator: θ̂_λ = λ·mean_all(f) + mean_lab(Y − λf).
  - Optimal λ* = Cov(Y,f) / [Var(f)(1 + n/N)].
  - Var(θ̂_λ*) ≈ Var(Y)(1 − ρ²)/n when N ≫ n.
  - Hence τ = 1/(1 − ρ²), matching Dorner et al.'s bound.
- For binary Y and f, ρ is the phi coefficient. With prevalence p and flag rate q = p·Se + (1−p)(1−Sp): ρ = p(Se − q) / √(p(1−p)·q(1−q)).
- Neyman-allocated stratification on the flag gives V_strat = (Σ_h W_h S_h)²/n. Here Σ_h W_h S_h = √(p(1−p))·[√(Se(1−Sp)) + √((1−Se)Sp)], so the efficiency is 1/[√(Se(1−Sp)) + √((1−Se)Sp)]², independent of p. This is my derivation, checked numerically.

**Human-label savings** [computed]. Se/Sp are hypothetical; 0.77/0.91 is the first round's worked example. Each cell is the PPI++ factor τ (share of labels saved) / Neyman stratification factor (share saved).

| true record error rate | Se 0.77, Sp 0.91 | Se 0.90, Sp 0.95 | Se 0.95, Sp 0.98 |
|---|---|---|---|
| 1% | 1.06 (5%) / 1.93 (48%) | 1.15 (13%) / 3.69 (73%) | 1.43 (30%) / 7.75 (87%) |
| 2% | 1.11 (10%) / 1.93 | 1.29 (23%) / 3.69 | 1.84 (46%) / 7.75 |
| 3% | 1.16 (14%) / 1.93 | 1.43 (30%) / 3.69 | 2.23 (55%) / 7.75 |
| 5% | 1.25 (20%) / 1.93 | 1.69 (41%) / 3.69 | 2.96 (66%) / 7.75 |
| 10% | 1.46 (31%) / 1.93 | 2.26 (56%) / 3.69 | 4.48 (78%) / 7.75 |

- Neyman puts about 37–41% of the sample in the flagged stratum, which holds only 4–16% of records.
- Uniform-sampling PPI gains are small because at low prevalence even a good screener's flag correlates weakly with the error indicator (ρ ≈ 0.3–0.5). Spending the sample unevenly is where the gain lies.

**CLT intervals undercover at this scale** [simulated; 10,000 reps; N = 923 superpopulation draws; one-sided nominal 95% upper bound on the split's error rate]:

| n | true p | screener Se/Sp | Wald coverage (mean bound) | Clopper–Pearson coverage (mean bound) | PPI++ coverage (mean bound) |
|---|---|---|---|---|---|
| 100 | 2% | 0.80 / 0.90 | 0.85 (4.1%) | 0.999 (6.1%) | 0.85 (3.9%) |
| 100 | 2% | 0.95 / 0.98 | 0.85 (4.1%) | 0.999 (6.1%) | 0.85 (3.4%) |
| 150 | 2% | 0.95 / 0.98 | 0.88 (3.8%) | 0.99 (5.0%) | 0.90 (3.3%) |
| 300 | 2% | 0.95 / 0.98 | 0.93 (3.3%) | 0.99 (3.9%) | 0.945 (3.0%) |
| 100 | 5% | 0.95 / 0.98 | 0.90 (8.5%) | 0.98 (10.2%) | 0.93 (7.1%) |

- PPI's tighter bound at n = 100 is not honest: about one release in seven would overstate quality.
- PPI's CLT interval nears nominal coverage only at about 300 labels, or about 6 expected errors.
- For the bare-minimum "≤ 3%, 0 errors" statement, model assistance cannot reduce n below the exact-bound figures in §1. What it can do is raise the chance of seeing 0 errors, by fixing flagged records first.

**Where model assistance does pay:** estimating a non-trivial rate with a margin. Examples are the pre-review error rate, the LLM's sensitivity, or the error rate in the flagged stratum. These have enough events for CLT-based PPI or stratified intervals.

For a bound near zero, use design-based stratification with exact per-stratum bounds:
- the two-phase "census of flagged records + sample of passed records" from the first round, which is the extreme of using the flag in the design; or
- a betting or prior–posterior confidence sequence.

**Non-negotiable assumptions** (inferred from the PPI, active and stratified set-ups cited above, plus the anchoring evidence):
1. **Probability sampling.** Human-checked records must be drawn uniformly (PPI), by stratum with known fractions (stratified PPI / Neyman), or with known positive inclusion probabilities (active inference, by inverse-probability weighting). Records a reviewer chooses to look at cannot enter the estimate.
2. **Blind human labels.** If reviewers see the LLM verdict, then on passed records they detect only a fraction d < 1 of the errors. The passed-stratum estimate is then biased down by the factor d, and the "rectifier" in PPI is biased in the same direction, toward the LLM.
   - Beck et al. show that being shown AI suggestions changes what reviewers accept.
   - The audit sample should therefore be reviewed without the LLM flag or its proposed fix. Flagged-record adjudication, which is correction work, can show the flag.
3. **Fixed predictions.** The LLM prompt or model must not be tuned on the audit sample. If it is, cross-fitting is needed (cross-prediction PPI; not fetched here).
4. **Valid small-count intervals.** With fewer than about 5–10 expected errors in the labeled set, use exact (Clopper–Pearson or hypergeometric) or anytime-valid bounds, not CLT intervals.

### Gaps
- I did not fetch the ppi_py code or documentation. Whether ppi_py offers exact or small-count intervals for binary means is unverified.
- The full papers for StratPPI, active inference and confidence-driven inference were not read. Their task-specific label savings (beyond "over 25%" and "up to 50%" ESS) are not quoted.
- I found no published LLM-vs-human audit of span-annotation errors reporting ρ, Se or Sp for an error-flagging screener. The Se/Sp values above are hypothetical.
- The anchoring evidence is from survey-style labelling (Beck et al.), not span annotation. I found no NER- or PII-specific study of reviewer anchoring on LLM flags.

---

## 3. What minimum claim is meaningful for a per-label regex benchmark?

### Takeaway
The minimum honest dataset-level statement is a **per-split record-level upper bound**: for example, "≤ 3% of test records and ≤ 3% of test_ood records contain any span error (95%, exact)". It costs **93 + 84 = 177 random records** if none has an error. A pooled bound over both splits needs 94 records, but it does not cover either split on its own.

A pooled or split-level record bound **does not bound any single label**. In the worst case, every one of the ≤ 9 erroneous test_ood records allowed by a 3% bound could sit in one 20-span label. Per-label scores should therefore carry:
- the 1/k sensitivity (one gold error moves a k-span label by 1/k);
- a label-noise band derived from the pooled bound under an explicitly stated assumption that errors spread across labels in proportion to span counts.

For the handful of 20–27-span test_ood labels, a direct check of every gold span (about 25 spans per label) is cheap. It is the only route to a per-label claim, and it covers spurious, wrong-type and boundary errors but not missing spans.

Lean published practice is thinner than this:
- most surveyed datasets estimate error on a subset (median 200, often a round number chosen without rationale);
- Klie et al. recommend at least 500.

### Cited Findings
**Klie, Eckart de Castilho & Gurevych, "Analyzing Dataset Annotation Quality Management in the Wild" (Computational Linguistics 50(3), 2024)**, which surveyed 591 dataset papers. On error-rate estimation:
- "64 out of 80 error rates were computed by inspecting only a subset of the data".
- "The mean sample size is 1305.68, while its median is 200.00".
- "round numbers like 100 or 200 were picked often".
- "We suggest inspecting at least 500 instances". Their footnote: "a sample size of 456 yields a 95% CI with h≈0.02 or the whole dataset, whichever is smaller", with the caveat that this "assumes independent and identically distributed instances".
- Recommendation: subset sizes "should be statistically grounded, for instance, by computing them based on confidence intervals", and "it is crucial to have experts check the actual percentage of errors".

— [arXiv HTML v3](https://arxiv.org/html/2307.08153v3); [ACL Anthology 2024.cl-3.1](https://aclanthology.org/2024.cl-3.1)

**MMLU-Redux** (Gema et al., arXiv v3 Jan 2025) [arXiv lists no venue] re-annotated "5,700 … questions across all 57 MMLU subjects", which is 100 per subject by arithmetic. It estimated that "6.49% of MMLU questions contain errors", with 57% in the Virology subset. This is a per-category audit design, the analogue of a per-label audit. — [arXiv 2406.04127](https://arxiv.org/abs/2406.04127)

From the first-round notes (not repeated): test-set label errors average at least 3.3% across 10 benchmarks (Northcutt et al. 2021), and the CoNLL-2003 ranking survived the correction of about 8% of labels (Reiss et al. 2020).

### Inferences
**What Klie's "500" means here.** The footnote's 456 equals 1.96²·0.05·0.95 / 0.02² = 456.2, a ±2-point Wald margin assuming a 5% error rate. That is my reconstruction of their footnote [computed]. It is an estimation target for typical crowd data, not a requirement for bounding a low rate. With 0–1 errors expected, the bound-based numbers in §1 (about 90–150 per split) give an equally honest claim, provided it is worded as an upper bound rather than "±2 points".

**Converting record bounds to span bounds** [computed].
- "≤ 3% of test" allows at most 27 erroneous records. That is ≤ 1.35% of about 2,000 spans if each bad record has one span error, and ≤ 2.70% if it has two.
- test_ood: ≤ 9 records, which is 1.38% or 2.77% of about 650 spans.
- "≤ 2% of test" allows at most 18 records: 0.90% or 1.80% of spans.

**Per-label label-noise band**, assuming errors are spread at random across labels at span error rate ε. The band is k_U/k, where k_U is the 95th percentile of Binomial(k, ε) [computed]:

| ε (pooled span-error bound) | k = 20 | k = 25 | k = 27 | k = 50 | k = 140 | k = 300 |
|---|---|---|---|---|---|---|
| 1% | 1 (5.0 pp) | 1 (4.0) | 1 (3.7) | 2 (4.0) | 4 (2.9) | 6 (2.0) |
| 2% | 2 (10.0) | 2 (8.0) | 2 (7.4) | 3 (6.0) | 6 (4.3) | 10 (3.3) |
| 3% | 2 (10.0) | 2 (8.0) | 2 (7.4) | 4 (8.0) | 8 (5.7) | 14 (4.7) |

The band is a worst case: the errors are applied all in one direction, to precision or recall. For the small test_ood labels it is about as wide as the sampling interval (about ±10 pp, from the first-round notes). For large test labels it dominates the sampling noise. State the exchangeability assumption next to it. If LLM screening flags any label at an outlying rate, that label breaks the assumption and needs its own check.

**Cheap per-label checks** (my inference).
- **Rare labels.** For each test_ood label with ≤ 30 spans, a human confirms each gold span's text, type and boundary. That is about 25 span checks per label, far cheaper than reading 25 whole records. It supports "0 spurious, wrong-type or boundary errors among this label's k gold spans". Missing spans of that label still rely on the record-level sample.
- **Disagreements.** Reviewing every redactor-vs-gold disagreement for a label (false positives and false negatives) catches the gold errors that make the redactor look worse. It cannot see two other error types:
  - gold-spurious spans that the redactor also matches, which inflate the score;
  - PII that both gold and redactor miss.
  
  Only the random record sample bounds those. Per the first round, fixing errors found this way, without class-wide correction, biases scores upward. Use the disagreement review only as a diagnostic, or apply every fix class-wide.

**Menu of minimal designs** [computed; hypergeometric unless noted; "if 0 errors" assumes none is found]:

| # | Human work | Claim supported | If errors appear | Gives up |
|---|---|---|---|---|
| M0 | 0 (LLM screen only) | "LLM-screened; no human-verified error rate" | — | Any quantitative claim. Rogan–Gladen correction is unstable (first round). |
| M1 | 57 pooled (≈ 42 test + 15 ood) | pooled eval records ≤ 5% | Fails at the first error; extend to 90 for c = 1 | Barely informative (benchmarks average ≥ 3.3% test errors); no split claims |
| M2 | 94 pooled (≈ 70 test + 25 ood, proportional) | pooled ≤ 3% | Extend to 147 (c = 1) | No separate test_ood claim; passes only about 40% of the time at a true 1% rate |
| M3 | **93 test + 84 test_ood = 177** | each split ≤ 3% | Pre-specified second look (binomial plan 112 → 175 per split, or hypergeometric c = 1: 145 / 128) | Bounds 2–3× looser than the first round's ~1%; per-label claims only under exchangeability |
| M4 | 134 test + 84 test_ood = 218 | test ≤ 2%, test_ood ≤ 3% | test c = 1: 208 | As M3, with a tighter test bound |
| M5 | M3 + about 25 span checks per rare test_ood label (e.g. 6 labels ≈ 150 span checks; label count assumed) | M3 + "no spurious, wrong-type or boundary gold errors in labels X, Y" | Fix class-wide | Missing spans in rare labels remain bounded only at split level |
| M6 | M3 + LLM-flag correction first (human adjudication of flagged records, about 7–12% of records) | Same claim, but more likely to pass: at a 3% pre-fix rate, P(0 errors in 93) rises from 0.05 (no fixing) to 0.53 / 0.76 (LLM Se 0.77 / 0.90, all flagged errors fixed) | — | Adds flagged-record adjudication, which is correction work rather than measurement |
| ref | First round: 300 test + 326 test_ood census + 300 agreement | test residual ≤ ~1%; ood exact | — | — |

### Gaps
- I found no synthetic-PII or PII-redaction benchmark paper that reports a random-sample human audit statistic for its test labels.
  - A search summary said PII-Bench (arXiv 2502.18545) used a 100-instance, author-annotated real validation set. I did not verify this.
  - SPY (NAACL 2025 SRW) says it "validated" quality; the method was not retrieved.
- I found no published method for per-label score intervals that combine sampling and annotation uncertainty. The band above is the first round's recipe, quantified.
- Human time per span check vs per record check was not sourced, so M5's cost is stated in units, not hours.

---

## 4. Is a separate inter-annotator agreement study necessary for a verified evaluation set?

### Takeaway
**No.** For a verified evaluation set, the quantity that matters is how many errors the verifiers miss (reviewer sensitivity), not guideline reproducibility. Agreement is "no panacea" (Klie et al.). Klie et al. recommend agreement on about 500 or more items or the whole dataset when agreement is the instrument, which is far beyond a bare-minimum budget.

**A random 50-record second-review overlap shows little at 2–3% error rates.**
- It contains no erroneous record at all 22–36% of the time.
- 50/50 agreement only proves agreement ≥ 94.2% (one-sided 95%).
- Kappa intervals run from about 0.34 to 1.00 [computed].

**Better value for the same effort:**
- enrich the 50-record overlap with LLM-flagged records, so it contains enough disputed cases;
- seed about 20 known errors into the reviewers' queue to estimate detection;
- report the claim adjusted for detection. With 18 of 20 seeds found, "≤ 3%" becomes "≤ 4.2%" [computed].

### Cited Findings
**Klie et al. 2024 on agreement:**
- 52% of works using manual annotation reported agreement (156 publications).
- "197 have had the complete dataset annotated multiple times, 91 were computed from a subset", with a subset median of 200; "47 (51%) agreement values were computed on 200 instances or less".
- Recommendations: "agreement should be either computed on the whole dataset", or "a sufficiently large (⪆500 instances) subset should be annotated by multiple annotators".
- On its limits: "agreement is no panacea; high agreement does not automatically guarantee high-quality labels"; "If the sample size is chosen too small, the resulting agreement value might have only limited explanatory power"; "In addition to agreement, manual inspection is recommended to validate annotations and estimate accuracy".

— [arXiv HTML v3](https://arxiv.org/html/2307.08153v3)

**Kappa depends on prevalence.** Sim & Wright (2005, *Physical Therapy*) cover how prevalence and bias affect kappa and tabulate sample sizes; the tables were not retrieved. — [PubMed 15733050](https://pubmed.ncbi.nlm.nih.gov/15733050/). The R package kappaSize takes prevalence as an explicit input and warns "if any of the expected cell counts are less than 5". — [kappaSize reference manual](https://cran.r-project.org/web/packages/kappaSize/refman/kappaSize.html)

**Reviewer anchoring** (Beck et al. 2025, above) argues for keeping the second reviewer blind to the first reviewer's verdict and to the LLM flag.

### Inferences
**What a 50-record overlap can show** [computed].
- *Random overlap, true record error rate 2% / 3% / 5%:* it holds 1.0 / 1.5 / 2.5 erroneous records on average, and P(no erroneous record in the overlap) is 36% / 22% / 8%. Kappa is then undefined or meaningless.
- *Record-level agreement (Wilson 95%):*
  - 50/50: one-sided lower bound 94.2%;
  - 49/50: 89.5–99.6%;
  - 48/50: 86.5–98.9%.
  
  These rule out only gross reviewer failure.
- *Enriched overlap* (for example, half drawn from LLM-flagged records). With a table of both-error 8, A-only 2, B-only 2, both-clean 38, κ = 0.75 (bootstrap 95% 0.46–0.94) and positive specific agreement = 0.80. With 4 / 1 / 1 / 44, κ = 0.78 (0.34–1.00). An enriched overlap shows whether reviewers agree on what counts as an error, which is the guideline question. Agreement statistics from an enriched sample must not be presented as dataset-level agreement.

**Seeded errors measure reviewer sensitivity directly.** Error seeding is a standard software-inspection technique; no annotation-specific source was fetched. The one-sided 95% lower bound d_L on the detection rate [computed]:

| seeds found | detection d̂ | Clopper–Pearson 95% | one-sided 95% lower d_L |
|---|---|---|---|
| 9/10 | 90% | 55.5–99.7% | 60.6% |
| 17/20 | 85% | 62.1–96.8% | 65.6% |
| 18/20 | 90% | 68.3–98.8% | 71.7% |
| 27/30 | 90% | 73.5–97.9% | 76.1% |
| 36/40 | 90% | 76.3–97.2% | 78.6% |

**Detection-adjusted claim.** If reviewers catch a fraction d of errors, a c = 0 sample really bounds d·p, so the honest bound is p ≤ U/d_L.
- With d_L = 71.7% (18 of 20 seeds): "≤ 3%" becomes ≤ 4.18% and "≤ 2%" becomes ≤ 2.79%.
- With d_L = 76.1% (27 of 30 seeds): ≤ 3.94% and ≤ 2.63%.
- Combining two 95% bounds gives about 90% joint confidence (Bonferroni). To keep 95% overall, use 97.5% for each bound.
- Caveat from the first round: seeded errors may be easier or harder to spot than natural ones. Seed them using the project's real error classes (confusables, boundary slips, missing secrets).

**Minimal recommendation** (my synthesis).
- Skip the 300-record agreement study.
- Have one trained reviewer check the M3 sample, blind to the LLM.
- Have a second reviewer independently check 50 records: about 25 drawn from the M3 sample and about 25 from the flagged records.
- Seed about 20 errors across both reviewers' queues.
- Report three things: the split bounds, the detection-adjusted bounds, and the overlap's raw disagreements with how each was adjudicated (rather than a kappa).
- A full agreement study is justified only if the guidelines themselves are being validated for reuse, for example by other annotators or a train split.

### Gaps
- I found no study that compares single-reviewer verification plus a small overlap with full double annotation for the final error rate of an NLP test set.
- I did not retrieve Sim & Wright's or Krippendorff's sample-size tables for rare categories, so no published minimum n for kappa or alpha at 2–5% prevalence is quoted.
- I did not fetch a source on error seeding (Mills 1972, or capture–recapture inspection) for annotation review. Its use here rests on the first-round notes and standard practice.
