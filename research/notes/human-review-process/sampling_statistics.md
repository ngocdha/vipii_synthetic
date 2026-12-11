# Sampling statistics for QC of an annotated dataset: residual error rates, acceptance sampling and an imperfect LLM screener

Scope: statistics for the planned review of the test splits (923 test + 326 test_ood records; about 2,000 / 650 regex-label spans). The plan: an LLM screens every record, humans check every flagged record plus a random sample (about 150 to 300) of the records the LLM passed, and the dataset card reports a residual error rate with a confidence interval.

How the numbers were made: every number marked "computed here" came from scipy 1.16.2 / numpy 2.3.3 (scripts in the session scratchpad: `calc.py`, `calc2.py`, `calc3.py`) and was checked against the closed forms where they exist, for example CP upper at x=0 is 1-0.05^(1/n). Numbers marked "hypothetical" are illustrative inputs, not project data. The flag counts used in the examples (120 of 923 flagged, 40 confirmed) are hypothetical.

Notation: N = records in a split; N_F / N_P = records the LLM flagged / passed; e_F = confirmed errors among the flagged records (a census); n = human sample drawn from the passed records; x = errors found in that sample; D_P = true number of erroneous records in the passed pool.

---

## 1. Confidence intervals for a proportion with few or zero errors (Wilson, Clopper–Pearson, Agresti–Coull, rule of three): which to report

### Takeaway
Do not use the Wald interval: at x=0 it collapses to [0, 0]. For the dataset card's headline, report the exact one-sided 95% upper bound: Clopper–Pearson, or hypergeometric when the sample comes from a finite pool such as "the 803 passed records". Next to it, give the point estimate and a two-sided Wilson 95% interval. With 0 errors in n, 3/n is a good mental check, but at 95% it is slightly conservative compared with the exact one-sided bound.

### Cited Findings
- Brown, Cai & DasGupta (2001, *Statistical Science* 16:101–133) find the standard Wald interval's coverage "erratic", poorer than textbooks admit. They recommend Wilson or the equal-tailed Jeffreys interval for small n (about n ≤ 40) and Agresti–Coull for larger n. For larger n, Wilson, Jeffreys and Agresti–Coull are "all very similar". Wilson has a closed form and Jeffreys does not. — [Brown, Cai & DasGupta 2001, Project Euclid](https://projecteuclid.org/euclid.ss/1009213286); companion asymptotics in [Brown, Cai & DasGupta 2002, Ann. Stat.](https://projecteuclid.org/journals/annals-of-statistics/volume-30/issue-1/Confidence-Intervals-for-a-binomial-proportion-and-asymptotic-expansions/10.1214/aos/1015362189.short)
- Rule of three (Hanley & Lippman-Hand, JAMA 1983, 249(13):1743–5): with 0 events in n trials, 3/n is approximately the upper 95% confidence limit. It comes from the Poisson approximation or from (1−p)^n = 0.05. Worked example from a JAMA letter: 0 deaths in 50 patients gives an upper bound of about 3/50 = 6%. — [JAMA abstract](https://jamanetwork.com/journals/jama/article-abstract/389714); a 1997 *American Statistician* paper notes the rule predates 1983 (Louis 1981) — [Jovanovic & Levy, "A Look at the Rule of Three"](https://scilit.com/publications/9556769c9079eff2c67f7e5569fb27ce)

### Inferences
**Formulas.** z = 1.96 for two-sided 95%; z = 1.645 for a one-sided 95% bound. These are the standard definitions, as set out in Brown et al. 2001.
- Wald: p̂ ± z·√(p̂(1−p̂)/n).
- Wilson (score): [p̂ + z²/2n ± z·√(p̂(1−p̂)/n + z²/4n²)] / (1 + z²/n). At x=0 the upper limit is z²/(n+z²).
- Agresti–Coull: ñ = n + z², p̃ = (x + z²/2)/ñ, then p̃ ± z·√(p̃(1−p̃)/ñ). This is the "add 2 successes and 2 failures" rule.
- Clopper–Pearson (exact): lower = Beta⁻¹(α/2; x, n−x+1), upper = Beta⁻¹(1−α/2; x+1, n−x). One-sided upper = Beta⁻¹(1−α; x+1, n−x). At x=0 the one-sided upper is 1−α^(1/n), exactly.
- Jeffreys: Beta⁻¹(α/2 and 1−α/2; x+½, n−x+½), with the lower limit set to 0 when x=0.
- Rule of three: 3/n. It is a 95% one-sided bound because −ln(0.05) = 2.996.

**Worked table (computed here; all values in %).**

| n | x | p̂ | Wald 95% | Wilson 95% | Agresti–Coull 95% | Clopper–Pearson 95% | Jeffreys 95% | 1-sided 95% upper, CP | 1-sided 95% upper, Wilson | 3/n |
|---|---|---|---|---|---|---|---|---|---|---|
| 100 | 0 | 0.00 | 0.00–0.00 | 0.00–3.70 | 0.00–4.44 | 0.00–3.62 | 0.00–2.47 | 2.95 | 2.63 | 3.00 |
| 100 | 3 | 3.00 | 0.00–6.34 | 1.03–8.45 | 0.65–8.83 | 0.62–8.52 | 0.85–7.79 | 7.57 | 7.27 | |
| 100 | 6 | 6.00 | 1.35–10.65 | 2.78–12.48 | 2.52–12.73 | 2.23–12.60 | 2.54–11.95 | 11.50 | 11.18 | |
| 150 | 0 | 0.00 | 0.00–0.00 | 0.00–2.50 | 0.00–3.00 | 0.00–2.43 | 0.00–1.66 | 1.98 | 1.77 | 2.00 |
| 150 | 3 | 2.00 | 0.00–4.24 | 0.68–5.71 | 0.42–5.98 | 0.41–5.73 | 0.57–5.24 | 5.09 | 4.90 | |
| 150 | 6 | 4.00 | 0.86–7.14 | 1.85–8.45 | 1.66–8.64 | 1.48–8.50 | 1.69–8.06 | 7.74 | 7.55 | |
| 300 | 0 | 0.00 | 0.00–0.00 | 0.00–1.26 | 0.00–1.52 | 0.00–1.22 | 0.00–0.83 | 0.99 | 0.89 | 1.00 |
| 300 | 3 | 1.00 | 0.00–2.13 | 0.34–2.90 | 0.20–3.04 | 0.21–2.89 | 0.28–2.64 | 2.56 | 2.48 | |
| 300 | 6 | 2.00 | 0.42–3.58 | 0.92–4.29 | 0.82–4.40 | 0.74–4.30 | 0.84–4.08 | 3.91 | 3.82 | |
| 500 | 0 | 0.00 | 0.00–0.00 | 0.00–0.76 | 0.00–0.92 | 0.00–0.74 | 0.00–0.50 | 0.60 | 0.54 | 0.60 |
| 500 | 3 | 0.60 | 0.00–1.28 | 0.20–1.75 | 0.12–1.84 | 0.12–1.74 | 0.17–1.59 | 1.54 | 1.49 | |
| 500 | 6 | 1.20 | 0.25–2.15 | 0.55–2.59 | 0.49–2.66 | 0.44–2.59 | 0.50–2.46 | 2.35 | 2.30 | |

(The Wald lower limits shown as 0.00 at x=3 were negative and have been truncated to 0.)

Spot checks: CP one-sided at n=100, x=0 is 1−0.05^(1/100) = 2.95%. Wilson two-sided at x=0 is 3.8415/103.84 = 3.70%. Agresti–Coull at x=0: p̃ = 1.92/103.84 = 1.85% and the half-width is 2.59%, so the upper limit is 4.44%.

**What to report.**
- Wilson's two-sided interval and CP's are close for n ≥ 150. Agresti–Coull is the most conservative at x=0: its upper limit is about 1.2× the CP upper there.
- Jeffreys is the narrowest at x=0. Its upper limit there, 2.47% at n=100, is below even the CP one-sided bound of 2.95%. That makes it a poor choice for a published "at most" claim.
- Recommended wording for the card: "x errors in a random sample of n records from the LLM-passed pool; estimated residual record error rate r̂, 95% one-sided upper bound U (exact hypergeometric)". Add "(Wilson 95%: a–b)" for context. CP and hypergeometric bounds guarantee coverage of at least the nominal level. Wilson's coverage is about nominal on average but can dip below it at some p.
- At x=0, 3/n differs from the exact one-sided CP bound by less than 1.5% of the bound for n ≥ 100: 3.00 vs 2.95, 2.00 vs 1.98, 1.00 vs 0.99, 0.60 vs 0.60. It is a fine mental check, but publish the exact figure.

### Gaps
- I did not retrieve Agresti & Coull (1998), "Approximate is better than 'exact'…", *American Statistician* 52:119–126, directly. The Agresti–Coull formula above is the standard one used in Brown et al. 2001.
- I did not retrieve the coverage plots in Brown et al. 2001, so coverage claims beyond the abstract-level summary above are not quoted.

---

## 2. Sample size for a target margin or upper bound; stratification and combining strata; record vs span as the unit; clustering and design effect

### Takeaway
With 0 errors, about 3/p_U records are needed to bound the error rate below p_U at 95%: about 150 for <2% and about 300 for <1%. Each error observed raises the requirement steeply (table below). Sample whole records, not spans: a missing span can only be seen by reading the whole record, and spans in the same record are correlated. Estimate the span-level rate as a ratio estimator with a cluster-aware variance. Stratify by split × generator, and by flagged vs passed, which the two-phase design (section 4) already does. Report each split separately, because test_ood is used on its own.

### Cited Findings
- The design effect for cluster sampling is DEFF = 1 + (m̄* − 1)ρ, where ρ is the intraclass correlation and m̄* = Σm_k²/Σm_k is the weighted mean cluster size. With equal cluster sizes this reduces to 1 + (m − 1)ρ. Effective sample size = n / DEFF; for example, n=1000 with DEFF 1.25 gives n_eff = 800. Clustering raises DEFF and stratification lowers it. Kish coined the term in *Survey Sampling* (1965). — [Design effect, Wikipedia](https://en.wikipedia.org/wiki/Design_effect); [PracTools vignette "Design Effects and Effective Sample Size"](https://cran.r-project.org/web/packages/PracTools/vignettes/Design-effects.html); Kish's combined formula is treated as a conservative (upper-bound) design effect in [Statistics Canada, Survey Methodology 1999](https://www150.statcan.gc.ca/n1/pub/12-001-x/1999001/article/4718-eng.pdf)
- Annotation errors cluster within documents. Reiss et al., re-checking CoNLL-2003, found "470 additional errors in the vicinity of flagged errors" while examining the affected documents. — [Reiss et al. 2020, CoNLL, PDF](https://aclanthology.org/2020.conll-1.16.pdf)

### Inferences
**(a) Sample size to show p < p_U, binomial, one-sided 95%.** This is the smallest n such that P(X ≤ c | n, p_U) ≤ 0.05 when c errors are found. Computed here:

| p_U | c=0 | c=1 | c=2 | c=3 | c=5 | 0 errors at 90% conf. |
|---|---|---|---|---|---|---|
| 0.5% | 598 | – | – | – | – | 460 |
| 1% | 299 | 473 | 628 | 773 | 1049 | 230 |
| 2% | 149 | 236 | 313 | 386 | 523 | 114 |
| 3% | 99 | 157 | 208 | 257 | 348 | 76 |
| 5% | 59 | 93 | 124 | 153 | 208 | 45 |

With c=0 the formula is n = ⌈ln 0.05 / ln(1−p_U)⌉, for example ln 0.05/ln 0.99 = 298.07, which rounds up to 299.

**(b) Sample size for a target margin E, two-sided 95%, Wald-based planning formula.** Use n₀ = z²·p(1−p)/E², then apply the finite-population correction n = n₀ / (1 + (n₀−1)/N). Computed here:

| assumed p | E | n₀ (infinite N) | N=326 (test_ood) | N=923 (test) | N=1249 (both) |
|---|---|---|---|---|---|
| 1% | ±1 pp | 381 | 176 | 270 | 292 |
| 1% | ±2 pp | 96 | 74 | 87 | 89 |
| 2% | ±1 pp | 753 | 228 | 415 | 470 |
| 2% | ±2 pp | 189 | 120 | 157 | 164 |
| 5% | ±1 pp | 1825 | 277 | 614 | 742 |
| 5% | ±2 pp | 457 | 191 | 306 | 335 |

Wald planning understates n when p is small. Better to plan on the expected Wilson half-width (computed here, at x = round(np)): n=150 gives ±2.2 / 2.5 / 3.7 pp at p = 1 / 2 / 5%; n=300 gives ±1.3 / 1.7 / 2.5 pp; n=500 gives ±1.0 / 1.3 / 1.9 pp.

**(c) Finite population: use the hypergeometric distribution.** The sample is drawn without replacement from a small pool, for example about 800 passed test records. The exact bound is then: D_upper = max D such that P(X ≤ x | N_P, D, n) ≥ 0.05. Computed here for a hypothetical passed pool N_P = 803 (test), as erroneous records in the pool and as a % of the pool:

| n | x=0 | x=1 | x=3 |
|---|---|---|---|
| 100 | 22 (2.74%; binomial CP 2.95%) | 35 (4.36%) | 58 (7.22%) |
| 150 | 14 (1.74%; CP 1.98%) | 23 (2.86%) | 38 (4.73%) |
| 200 | 10 (1.25%; CP 1.49%) | 16 (1.99%) | 28 (3.49%) |
| 300 | 6 (0.75%; CP 0.99%) | 10 (1.25%) | 18 (2.24%) |

For test_ood with N_P = 281, the hypergeometric saving is larger. At x=0: n=60 gives 12 (4.27%), n=100 gives 6 (2.14% vs CP 2.95%), n=150 gives 3 (1.07% vs CP 1.98%).

**(d) Residual error rate of the whole split after correction, hypergeometric 95% one-sided upper bound** (computed here; hypothetical pools of 803 passed of 923 in test and 281 passed of 326 in test_ood). Residual = errors left in the passed records nobody sampled = D_upper − x, divided by N:

| split, n sampled from passed pool | x=0 | x=1 | x=2 | x=3 |
|---|---|---|---|---|
| test, n=100 | 2.38% | 3.68% | 4.88% | 5.96% |
| test, n=150 | 1.52% | 2.38% | 3.14% | 3.79% |
| test, n=200 | 1.08% | 1.63% | 2.17% | 2.71% |
| test, n=250 | 0.76% | 1.30% | 1.63% | 2.06% |
| test, n=300 | 0.65% | 0.98% | 1.30% | 1.63% |
| test_ood, n=50 | 4.29% | 6.75% | 8.90% | 11.04% |
| test_ood, n=75 | 2.76% | 4.29% | 5.52% | 6.75% |
| test_ood, n=100 | 1.84% | 3.07% | 3.99% | 4.60% |
| test_ood, n=150 | 0.92% | 1.53% | 2.15% | 2.45% |

Reading: a 300-record budget split 200 (test) + 100 (test_ood), with no errors found, supports "residual record error rate ≤ 1.1% (test) and ≤ 1.8% (test_ood), 95% one-sided". A purely proportional split (about 222 + 78) would leave the test_ood bound near 2.8%. Because test_ood is reported separately, give it more than its proportional share.

**(e) Stratified estimation.** Strata h are generator (3) × split (2), and the screen result (flagged/passed) adds another layer. Use the standard estimator (Cochran, *Sampling Techniques*, ch. 5):
- Estimate: p̂_st = Σ W_h p̂_h, with W_h = N_h/N.
- Variance: v(p̂_st) = Σ W_h² (1 − n_h/N_h) p̂_h(1−p̂_h)/(n_h − 1).
- Neyman allocation: n_h ∝ N_h √(p_h(1−p_h)).

Weight by stratum size: do not pool the sampled records as if they were one simple random sample when the sampling fractions differ.

Neyman example (computed here; hypothetical N_h and p_h for 6 passed-pool strata, budget 300):

| stratum | N_h | p_h | proportional n_h | Neyman n_h |
|---|---|---|---|---|
| A/test | 300 | 2% | 83 | 87 |
| B/test | 300 | 1% | 83 | 62 |
| C/test | 203 | 3% | 56 | 72 |
| A/ood | 100 | 2% | 28 | 29 |
| B/ood | 100 | 1% | 28 | 21 |
| C/ood | 81 | 3% | 22 | 29 |

The overall SE drops only from 0.668 to 0.648 pp. Gains from Neyman allocation are modest when the p_h are all small. The real reasons to stratify are to get per-generator estimates and to guarantee that every generator appears in the sample.

**Zero-error strata.** When a stratum has x_h = 0, its Wald variance term is 0, which understates uncertainty. Two practical fixes:
- (i) Bayesian: put a Jeffreys Beta(x_h+½, n_h−x_h+½) posterior on each p_h, simulate the weighted total, and report its 95th percentile.
- (ii) Kish effective n: compute n_eff = p̂(1−p̂)/v(p̂_st), then apply Wilson with n_eff.

Worked example (computed here, hypothetical results): test passed pool, 3 errors in 200 of 803; test_ood passed pool, 1 error in 100 of 281.
- Combined residual point estimate = (603·0.015 + 181·0.01)/1249 = 0.87%.
- Stratified SE = 0.38 pp, so the Wald one-sided upper bound is 1.49%.
- Wilson with n_eff ≈ 600 gives an upper bound of 1.75%.
- The Jeffreys Monte Carlo 95th percentile of the residual count is 24.2 records, i.e. 1.94% of 1,249.

The Bayesian figure is the most conservative of the three here. Its posterior mean (x+½)/(n+1) exceeds x/n.

**(f) Unit of sampling: record vs span.**
- Use the record as the primary unit, for three reasons: (1) missing-span errors (PII the gold set does not label) are only visible to someone reading the whole record; (2) the LLM screener works per record; (3) the record is the unit of the published split.
- From the same sample, report two figures:
  - the record-level rate: share of records with at least one error;
  - the span-level rate, as a ratio estimator p̂_span = Σe_i / Σm_i (e_i = span errors in record i, counting wrong label, wrong boundary, spurious and missing spans; m_i = gold spans).
- Variance for p̂_span (Cochran ch. 6 ratio estimator): v(p̂_span) ≈ (1−f)/(n·m̄²) · Σ(e_i − p̂_span·m_i)²/(n−1). This automatically accounts for clustering.
- Design effect for a span-level SRS: test has m̄ = 2000/923 ≈ 2.17 spans per record. If cluster sizes vary (variance about 2), m̄* ≈ 3.09. Then (computed here):
  - ρ = 0.05 gives DEFF 1.10;
  - ρ = 0.2 gives DEFF 1.42;
  - ρ = 0.5 gives DEFF 2.05.
  - So 300 sampled records (about 651 spans) are worth only about 589 / 459 / 318 independent spans.
  - With equal cluster sizes of 2.17, the DEFFs are 1.06 / 1.23 / 1.58.
- If span errors were independent, a span error rate of 1% would imply a record-level rate of about 1 − 0.99^2.17 = 2.16%. Records are therefore the more sensitive alarm. Clustering (ρ > 0) lowers the record rate for a given span rate.

### Gaps
- I did not retrieve Cochran (1977), *Sampling Techniques*, online. The stratified, Neyman and ratio-estimator formulas above are the standard textbook forms, stated without a fetched source.
- I found no published estimate of the intraclass correlation of annotation errors within records for NER or PII data. ρ must be estimated from the project's own audit sample, for example with a one-way ANOVA estimator on e_i.

---

## 3. Acceptance sampling (ANSI/ASQ Z1.4, ISO 2859-1, c=0 plans, AQL/LTPD): does it fit annotation batches?

### Takeaway
Acceptance sampling fits a gate decision: "does this generator's batch, or this split, go into test as-is, or does it get a full re-review?" It does not replace estimation. A c=0 plan with n=150 rejects a 1%-defective pool 78% of the time and a 2%-defective pool 95% of the time. Under a "reject means review 100%" (rectifying) rule, that holds the average outgoing quality at or below about 0.2% for a pool of about 800. Z1.4's AQL-indexed plans protect the producer. For a test set, the consumer-side LTPD/RQL framing (c=0 plans) is the relevant one.

### Cited Findings
- NIST/SEMATECH definitions:
  - AQL is the "base-line" quality the producer wants accepted with high probability.
  - LTPD is a defect level the consumer considers unacceptable and wants accepted with low probability.
  - Producer's risk α is P(reject | p = AQL); consumer's risk β is P(accept | p = LTPD). Both are typically 0.2 to 0.01.
  - The OC curve plots P(accept) against the lot defect fraction and is "the primary tool" for studying a plan.
  - A single sampling plan (n, c) rejects when more than c defectives are found.
  - Average outgoing quality: AOQ = p_a·p·(N−n)/N. Average total inspection: ATI = n + (1−p_a)(N−n).

  — [NIST/SEMATECH e-Handbook §6.2.2](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc22.htm)
- Minitab: a c=0 ("accept on none") plan is appropriate when "you have a specified or implied RQL and beta" and do not use an AQL. — [Minitab support: create an accept-on-none (c=0) plan](https://support.minitab.com/minitab/help-and-how-to/quality-and-process-improvement/acceptance-sampling/supporting-topics/create-an-accept-on-none-cequals0-plan)
- Quality Digest commentary: c=0 plans need much less inspection than the corresponding Z1.4 plan and are viable when the supplier is very confident of its quality. c=0 plans are consumer-oriented, so describing them as having an AQL is "improper". A separate piece tests the "widely believed" claim that c=0 plans are more cost-effective than Z1.4, using hypergeometric comparisons. — [Quality Digest node 31374](https://qualitydigest.com/node/31374); [Quality Digest node 23830](https://www.qualitydigest.com/node/23830/)
- Squeglia, *Zero Acceptance Number Sampling Plans*, 6th ed. (ASQ Quality Press, 2023), reinstates the original c=0 table from the 4th and earlier editions and has sections comparing c=0 plans with AQL > 0 plans and with MIL-STD-105E/Z1.4. — [ASQ Quality Press listing](https://asq.org/quality-press/display-item?item=H1607)
- Z1.4 Table I (General Inspection Level II, the default) maps lot sizes 501–1,200 to code letter J, sample size 80. A lot of 500 maps to H. These come from secondary sources, not the standard itself. — [iFactory Z1.4 code-letter guide](https://ifactoryapp.com/tools/incoming-inspection-iqc/z1-4-code-letter); [apparelsearch AQL 2.5 table](https://www.apparelsearch.com/quality/aql/2.5_aql_clothing_inspection_apparel.htm). One archived AQL-4.0 chart lists 501–1200 → n=32, which conflicts and probably reflects a different inspection level — [archived chart](https://webarchive.library.unt.edu/web/20120928171036/http:/www.shopmyexchange.com/DoingBusiness/QualityAssurance/Inspection/4-0normal.htm)
- An ANSI webstore preview file named "ISO 2859-1 2026" appeared in search results, which suggests a 2026 edition of ISO 2859-1. — [ANSI webstore preview](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+2859-1-2026.pdf) (not opened; see Gaps)

### Inferences
**c=0 OC table.** Computed here; binomial P(accept) = (1−p)^n, in %:

| n | p=0.5% | 1% | 2% | 3% | 5% | LTPD at β=0.10 | LTPD at β=0.05 | p with P(accept)=0.95 |
|---|---|---|---|---|---|---|---|---|
| 50 | 77.8 | 60.5 | 36.4 | 21.8 | 7.7 | 4.50% | 5.82% | 0.103% |
| 80 | 67.0 | 44.8 | 19.9 | 8.7 | 1.7 | 2.84% | 3.68% | 0.064% |
| 100 | 60.6 | 36.6 | 13.3 | 4.8 | 0.6 | 2.28% | 2.95% | 0.051% |
| 150 | 47.1 | 22.1 | 4.8 | 1.0 | 0.0 | 1.52% | 1.98% | 0.034% |
| 200 | 36.7 | 13.4 | 1.8 | 0.2 | 0.0 | 1.14% | 1.49% | 0.026% |
| 300 | 22.2 | 4.9 | 0.2 | 0.0 | 0.0 | 0.76% | 0.99% | 0.017% |

LTPD_β = 1 − β^(1/n). The "p with P(accept)=0.95" column is 1 − 0.95^(1/n).

For a finite lot of N=803 with n=150, the hypergeometric P(accept) is 19.0% / 3.5% / 0.6% at 1% / 2% / 3% defective, against 22.1 / 4.8 / 1.0 from the binomial.

**The c=0 trade-off.** A c=0 plan only reliably accepts a lot whose defect rate is around 0.03% to 0.1%. Applied to a pool where about 1% of records have some error, which is realistic for LLM-generated annotations, a c=0 plan with n=150 sends about 78% of lots to full review. Expected total inspection is then ATI = 150 + 0.779·653 = 658 of 803 records (computed here). The plan is effectively a trigger for 100% review unless quality is very high.

**Rectifying inspection (rejected lot → 100% review).** NIST's AOQ formula with N=803 and n=150 (computed here):

| incoming p | P(accept) | AOQ | ATI (records) |
|---|---|---|---|
| 0.5% | 47.1% | 0.19% | 495 |
| 1% | 22.1% | 0.18% | 658 |
| 2% | 4.8% | 0.08% | 772 |

The average outgoing quality limit is AOQL ≈ 0.20%, reached at p ≈ 0.66% = 1/(n+1). This is a real guarantee on the average outgoing error rate. It assumes the human reviewers fix every error found during full review.

**Z1.4/ISO 2859-1 fit.**
- A 923-record split would be code letter J (n=80) at Level II. The plan then depends on the AQL chosen. Computed OC for n=80:

  | plan | P(accept) at p=1% | p=2% | p=3% |
  |---|---|---|---|
  | c=1 | 80.9% | 52.3% | 30.4% |
  | c=2 | 95.3% | 78.4% | 56.8% |

- A c=2 plan with n=80 accepts a 3%-defective test set more often than not. Z1.4 is built for a continuing series of lots with switching rules (normal, tightened, reduced). A one-off dataset release has no "series", so the switching rules do not apply.
- Recommendation: use a c=0 or c=1 LTPD-based gate per generator×split batch. Report the same sample's exact upper bound (section 2) on the card. The gate and the estimate share one sample.

### Gaps
- I did not access the text of ANSI/ASQ Z1.4 or ISO 2859-1, so the Ac/Re numbers for specific AQLs at code letter J are not quoted. Check them against Table II-A before use.
- I did not open the ISO 2859-1 "2026" preview, so whether a 2026 revision changed anything relevant is unverified.
- I did not retrieve Squeglia's actual c=0 table values.
- I found no published use of formal acceptance sampling for ML annotation batches, beyond general data-QA practice.

---

## 4. Estimating true error with an imperfect screener (LLM): Se/Sp from a verification sample, Rogan–Gladen, two-phase sampling, capture–recapture

### Takeaway
The planned design is a two-phase (double) sampling design with the screen result as the stratifier: a census of the flagged stratum plus a simple random sample of the passed stratum. It gives unbiased estimates of the pre-review error rate, the residual rate and the LLM's sensitivity directly. Two cautions:
- Rogan–Gladen is not needed for the test splits, and it is very unstable at low prevalence.
- Naive sensitivity computed from the verified records alone is badly inflated (0.93 vs 0.77 in the worked example). Weight the passed sample by N_P/n.

Capture–recapture with two reviewers (LLM + human) tends to underestimate the number of errors left undetected. Use it only as a sanity check.

### Cited Findings
- Rogan–Gladen (1978) corrects apparent prevalence for test sensitivity and specificity. The epiR package implements it, with intervals based on code from Reiczigel et al. (2010). The estimate is usually truncated to [0, 1] and is undefined when Se + Sp = 1. — [epiR `epi.prev` documentation](https://search.r-project.org/CRAN/refmans/epiR/html/epi.prev.html)
- In a simulation comparison, "all of the traditional frequentist methods exhibited strong under-coverage". A Bayesian interval and the Lang–Reiczigel interval did better. The authors call Rogan–Gladen point estimate plus Lang–Reiczigel CI "an acceptable alternative". The Lang–Reiczigel interval applies when Se and Sp come from separate validation samples. — [Flor et al., BMC Public Health 2020](https://link.springer.com/10.1186/s12889-020-09177-4); [arXiv 2205.13494, "Confidence Intervals for Prevalence Estimates from Complex Surveys with Imperfect Assays" (`prevSeSp`)](https://arxiv.org/pdf/2205.13494)
- Exact limits when Se and Sp are known: applying the Rogan–Gladen transform to exact CP limits for apparent prevalence gives an exact interval for true prevalence. — [Reiczigel, Földi & Özsvári 2010, Epidemiol. Infect.](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0644C396D4364B292419FB0BA1A30BA2/S0950268810000385a.pdf/exact-confidence-limits-for-prevalence-of-a-disease-with-an-imperfect-diagnostic-test.pdf). A 2023 profile-likelihood interval reports shorter expected length than Lang–Reiczigel at about the same coverage — [Hársfalvi & Reiczigel, Statisztikai Szemle 2023](https://www.ksh.hu/statszemle_archive/all/2023/2023_11/2023_11_1033.pdf)
- Capture–recapture in software inspection (Briand, El Emam, Freimut & Laitenberger, ISERN-97-22, later IEEE TSE 2000):
  - Models: M0 (equal detection probability), Mt (inspectors differ), Mh (defects differ in detectability) and Mth.
  - "When the number of inspectors is below 4, no model is sufficiently accurate and underestimation may be substantial."
  - The authors recommend a model with heterogeneous defect-detection probabilities (Mh) and the jackknife estimator.
  - Vander Wiel & Votta found the Mt MLE generally underestimates.
  - Eick et al. (ICSE-14, 1992, "Estimating Software Fault Content Before Coding", pp. 59–65) first applied capture–recapture to inspections: inspectors searched independently before the meeting, and the Mt model was used.

  — [Briand et al., ISERN-97-22 PDF](https://ehealthinformation.ca/web/default/files/wp-files/isern-97-22.pdf); [TSE 2000 record](https://pure.ul.ie/en/publications/a-comprehensive-evaluation-of-capture-recapture-models-for-estima/)
- Chapman estimator: N̂ = (n₁+1)(n₂+1)/(m+1) − 1, with Var = (n₁+1)(n₂+1)(n₁−m)(n₂−m)/[(m+1)²(m+2)]. It is less biased than Lincoln–Petersen (N̂ = n₁n₂/m) and defined when m = 0. The asymptotic variance is unreliable for small m. — [recapr `vChapman` docs](https://search.r-project.org/CRAN/refmans/recapr/html/vChapman.html); [Mark and recapture, Wikipedia](https://en.wikipedia.org/wiki/Mark_and_recapture); [arXiv 2510.27580](https://arxiv.org/pdf/2510.27580)
- Prediction-powered inference (Angelopoulos, Bates, Fannjiang, Jordan & Zrnić, *Science* 382:669–674, 2023) combines many ML predictions with a small gold-labeled set. The labeled set corrects the predictions' bias, giving valid confidence intervals for any ML model, and better predictions give narrower intervals. — [arXiv 2301.09633](https://arxiv.org/abs/2301.09633v4)
- Newer work (Oct–Nov 2026): ATLAS ("Not All Mislabels Are Equal", Lin, Krever, Černý & Xu) uses anytime-valid confidence sequences plus task-aware adaptive choice of which items to audit. It reportedly matches competing anytime-valid methods' precision "with substantially fewer audits". Generic bounds such as Serfling's can need "prohibitively many expert reviews". — [arXiv 2610.33262](https://arxiv.org/abs/2610.33262)
- Real screener precision from CoNLL-2003: of labels flagged by model ensembles, 34% (train fold) and 23% (other folds) turned out to be actually incorrect. Manual review of the ranked list stopped when this hit rate fell below 20%. — [Reiss et al. 2020, PDF](https://aclanthology.org/2020.conll-1.16.pdf). Northcutt et al. report 51% of algorithmically flagged test-set candidates confirmed by crowd validation, averaged across datasets — [arXiv 2103.14749](https://arxiv.org/abs/2103.14749)

### Inferences
**Two-phase estimator for the planned design** (standard double sampling for stratification, Cochran ch. 12):
- Pre-review errors: Ê = e_F + N_P·(x/n). Its variance is N_P²(1 − n/N_P)·p̂_P(1−p̂_P)/(n−1); the flagged stratum is a census and contributes nothing.
- Residual after fixing everything found: R̂ = (N_P − n)·x/n. Report R̂/N with the hypergeometric upper bound (D_upper − x)/N.
- LLM sensitivity: Ŝe = e_F / Ê. Specificity: Ŝp = (N_P − D̂_P)/(N − Ê). LLM precision: e_F / N_F.

**Worked example** (computed here; hypothetical counts):

| quantity | test (N=923) | test_ood (N=326) |
|---|---|---|
| flagged by LLM | 120 | 45 |
| confirmed errors among flagged (LLM precision) | 40 (0.333) | 15 (0.333) |
| passed pool | 803 | 281 |
| human sample of passed / errors found | 200 / 3 | 100 / 1 |
| p̂ in passed pool | 1.50% | 1.00% |
| D̂_P (95% one-sided exact bounds) | 12.0 (5 to 28) | 2.8 (1 to 11) |
| pre-review error rate (bounds) | 5.64% (4.88 to 7.37) | 5.46% (4.91 to 7.98) |
| residual errors, estimate | 9.0 records = 0.98% | 1.8 records = 0.56% |
| residual, 95% one-sided upper (hypergeometric) | 25 records = 2.71% | 10 records = 3.07% |
| residual, binomial CP approximation | 2.50% | 2.59% |
| LLM sensitivity Ŝe (bounds) | 0.769 (0.588 to 0.889) | 0.842 (0.577 to 0.938) |
| naive Se = e_F/(e_F + x), wrong | 0.930 | 0.938 |
| LLM specificity Ŝp | 0.908 | 0.903 |

The naive figure ignores that only n of N_P passed records were checked. This is verification bias. The weighted estimator fixes it; this is the Begg–Greenes-type correction, though I did not fetch that source. Report the sensitivity bounds as well: with only a few errors in the passed sample, the LLM's sensitivity is poorly determined (0.59 to 0.89 here).

**Rogan–Gladen.** True prevalence = (AP + Sp − 1)/(Se + Sp − 1), where J = Se + Sp − 1 is Youden's index. Delta-method variance:

Var ≈ [Var(AP) + TP²·Var(Se) + (1−TP)²·Var(Sp)] / J²

Use it only where the LLM screens records that humans never verify: future batches, or the train split if it is only LLM-screened.

Worked example (computed here): AP = 10% of 1,000 records flagged, with Se = 40/52 = 0.769 and Sp = 791/871 = 0.908 from the two-phase test audit.
- TP = (0.10 + 0.908 − 1)/0.677 = 1.2%, with delta SE 2.0 pp. The 95% CI runs from −2.7% to +5.1%, i.e. 0 to 5.1% after truncation.
- A Monte Carlo with Jeffreys posteriors on AP, Se and Sp gives 0 to 5.2%, with 28% of draws truncated at 0.
- Moving Sp from 0.90 to 0.92 to 0.95 moves TP from 0% to 2.9% to 7.0%.

Conclusion: at low error prevalence and Sp around 0.9, RG cannot distinguish "almost clean" from "5% bad". Spend the human budget on verifying samples rather than on correcting apparent rates.

**Capture–recapture (two independent reviewers on the same records).** Computed here:
- Reviewer A finds n₁=30 errors, B finds n₂=25, and 20 are found by both, so the union is 35. Lincoln–Petersen gives 37.5 and Chapman 37.4 (SE 2.0), so about 2.4 errors remain undetected. Implied Se_A = 0.80, Se_B = 0.67, and the union catches 0.94.
- With low overlap (m=10, union 45), Chapman gives 72.3 (SE 12.9), so about 27 remain undetected. Overlap drives everything.
- Caveats:
  - The estimators assume reviewers detect independently. An LLM and a human both tend to miss the same subtle errors, such as plausible but wrong boundaries or confusables. That positive dependence, and the heterogeneous detectability of errors (model Mh), bias Lincoln–Petersen and Chapman toward underestimation.
  - Briand et al. found no model accurate with fewer than 4 inspectors.
  - Use capture–recapture with two or three reviewers as a lower-bound sanity check, not as the card's headline. If used, record which reviewer found each error, per record, and prefer Mh jackknife estimators when there are 3 or more reviewers.

**Prediction-powered inference.** PPI fits a design where the human sample is a uniform random sample of all records rather than stratified by flag status. It debiases the LLM-flag rate with the human-labeled residuals. With the planned design (100% of flagged records verified), the stratified two-phase estimator already uses the LLM's information efficiently.

**Two more cautions.**
- Human reviewers are imperfect too. "Residual error" is measured relative to the human adjudicated label. Double-review a subset of the passed sample and of the flagged records, and report the human-human agreement.
- The LLM screener's Se and Sp may differ by generator, especially if the screener and a generator are the same model family. Estimate Se per generator stratum.

### Gaps
- I did not fetch the original Rogan & Gladen (1978, *Am. J. Epidemiol.*) or Begg & Greenes (1983) papers. The formulas above are the standard forms.
- I could not retrieve the abstract of Eick et al. 1992 directly. Its description comes from Briand et al.'s literature review.
- I found no study that measures LLM-reviewer vs human-reviewer detection dependence for annotation errors. This is the key input for capture–recapture validity.

---

## 5. How test-set label noise biases measured precision and recall and model rankings, and how to express that uncertainty per label

### Takeaway
Test-set label errors shift measured scores by up to one count per error, in either direction. They can reverse the ranking of close systems:
- ImageNet: ranking flips after a 6 pp increase in noise prevalence;
- CIFAR-10: flips after a 5 pp increase.

They need not change rankings when errors hit all systems alike: CoNLL-2003 entries kept their ranking after about 8% of test labels were corrected. For per-label regex scores in test_ood (20 to 27 spans), sampling noise alone gives roughly ±10 pp recall intervals, and a single label error moves recall by 4 to 5 pp. Report a sampling CI plus a label-noise sensitivity range.

### Cited Findings
- Northcutt, Athalye & Mueller (NeurIPS 2021 Datasets & Benchmarks):
  - Test-set label errors average at least 3.3% across 10 benchmark datasets, and at least 6% of ImageNet's validation set.
  - 51% of algorithmically flagged candidates were confirmed by crowdsourced validation.
  - On corrected labels, ResNet-18 outperforms ResNet-50 on ImageNet once the prevalence of originally mislabeled test examples rises by 6 pp. VGG-11 outperforms VGG-19 on CIFAR-10 once it rises by 5 pp.

  — [arXiv 2103.14749](https://arxiv.org/abs/2103.14749)
- CleanCoNLL (Rücker & Akbik, EMNLP 2023) corrects 7.0% of all labels in English CoNLL-03. State-of-the-art models reach 97.1% F1 on the cleaned data. "The share of correct predictions falsely counted as errors due to annotation noise drops from 47% to 6%." — [arXiv 2310.16225](https://arxiv.org/abs/2310.16225v1)
- Reiss, Xu, Cutler, Muthuraman & Eichenberger (CoNLL 2020):
  - They found over 1,300 incorrect labels among 35,089 labels in CoNLL-2003.
  - The test fold has about as many incorrect labels as state-of-the-art models make errors.
  - "Although we changed nearly 8% of the labels in the test fold, all the models' metrics decreased by 1% or less". The top entry's F1 fell by 0.0054 and the bottom entry's by 0.0122, "As a result, the ranking of entries did not change."
  - For models trained on the original corpus, metrics on the corrected vs original test fold differ "mostly within 0.002 and no larger than 0.01".

  — [ACL Anthology abstract](https://aclanthology.org/2020.conll-1.16/); [PDF](https://aclanthology.org/2020.conll-1.16.pdf)
- CrossWeigh (Wang et al., EMNLP-IJCNLP 2019) found label mistakes in about 5.38% of CoNLL03 test sentences (about 186 sentences), with two annotators at 95.66% agreement. The authors call this significant because the best models were at about 93% test F1. — [ACL Anthology D19-1519](https://aclanthology.org/D19-1519/); [arXiv 1909.01441](https://arxiv.org/pdf/1909.01441v1.pdf)
- Token-classification label-error detection is an active area. See for example "Detecting Label Errors in Token Classification Data" — [arXiv 2210.03920](https://arxiv.org/pdf/2210.03920) (not read in full).

### Inferences
**Bias algebra for one label.** Notation:
- T = true spans, G = gold spans, R = the redactor's predicted spans;
- S = spurious gold spans (in G, not in T), s = |S|; M = true spans missing from gold, m = |M|;
- a = |R ∩ S| (redactor "hits" a spurious gold span); b = |R ∩ M| (redactor finds a span gold missed).

Then:
- Measured TP_meas = TP_true − b + a.
- Measured precision − true precision = (a − b)/|R|.
- Measured recall = (TP_true − b + a)/(|T| − m + s).
- |TP_meas − TP_true| ≤ a + b ≤ s + m, i.e. at most the number of gold errors for that label.

A good regex is penalized for finding PII that gold missed (b), and rewarded for matching confusables that gold wrongly labeled as PII (a). The second effect matters for this project's v3 "confusables": if the generator or the annotation step and the regex share a blind spot, errors are correlated with the system under test and the bias is one-directional, toward optimism.

**Worked example** (computed here): a label with |G| = 25 gold spans; the redactor predicts 26 spans and matches 24 gold spans.
- Measured: P = 24/26 = 92.3%, R = 24/25 = 96.0%.
- If one "false positive" is actually PII that gold missed (m = b = 1): true P = 25/26 = 96.2% and true R = 25/26 = 96.2%. One gold error moved precision by 3.8 pp.
- If instead one matched gold span is a spurious confusable (s = a = 1): true P = 23/26 = 88.5% and true R = 23/24 = 95.8%. Measured precision was inflated by 3.8 pp.

**Size of sampling vs label-noise uncertainty** (computed here).
- Sampling uncertainty (Wilson 95%):
  - recall 24/25: 80.5 to 99.3%;
  - 25/25: 86.7 to 100%;
  - 20/20: 83.9 to 100%;
  - 190/200: 91.0 to 97.3%.
- Label noise: with span error rate ε, the number of gold errors in a label with k spans is about Binomial(k, ε).
  - ε = 1%, k = 25: P(≥1 error) = 22%, P(≥2) = 2.6%, 95th percentile = 1 error, i.e. up to ±4 pp on recall.
  - ε = 2%, k = 25: P(≥1) = 40%, P(≥2) = 8.9%, 95th percentile = 2 errors, up to ±8 pp.
  - ε = 2%, k = 200: 95th percentile = 7 errors, up to ±3.5 pp. This is comparable to that label's ±3 pp sampling half-width.
- Takeaways: for the 20 to 27-span test_ood labels, sampling noise dominates, but one undetected gold error is still a 4 to 5 pp swing. For large labels, residual label noise is as large as the sampling noise.

**Recommended reporting recipe for per-label scores.**
- (1) Point P/R/F1 with a record-level bootstrap 95% CI (resample records, because spans cluster), or Wilson for recall.
- (2) Census audit for small labels. A label with ≤ 30 spans in test_ood is cheaper to audit 100% than to sample: review every gold span, plus every redactor-only prediction of that label, for missed gold.
- (3) For the remaining labels, a label-noise sensitivity band. Take ε_U, the audit's 95% upper bound on the span error rate. Let k_U = the 95% quantile of Binomial(k_label, ε_U). Report P and R recomputed under the worst-case placements (all k_U errors helping the redactor; all hurting it).
  - Alternatively, a combined interval: in each bootstrap replicate, draw ε from its posterior and flip that many randomly chosen gold spans of the label. This assumes errors are not correlated with the regex; state that assumption.
- (4) When comparing redactor versions, use paired comparisons on the same records, such as a paired bootstrap or McNemar on spans. Treat differences smaller than the label-noise band as unresolved. Northcutt et al. show that small gaps between close systems can reverse at a few points of noise; Reiss et al. show the ranking can also survive when errors hit all systems alike.
- (5) In the dataset card, state the audited residual error rates (record level and span level, per split, with exact upper bounds). For the smallest test_ood labels, state that a single label error changes recall by 1/k (4 to 5 pp).

### Gaps
- I found no study that quantifies label-noise effects on regex or rule-based PII redactors specifically, nor on Vietnamese NER or PII test sets.
- CleanCoNLL's model-ranking table was not retrieved; only abstract-level numbers are quoted.
- I did not find a standard, published method for per-class (per-label) score intervals that combine sampling and annotation uncertainty. The recipe above is my synthesis of the cited methods.
