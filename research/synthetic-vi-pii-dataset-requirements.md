# Research notes: synthetic Vietnamese PII dataset

Background literature, evaluation design and source references for the Layer 1 PII redaction dataset
of the vAIGW guardrail (rule-based first, model-assisted later).

The single operative specification—taxonomy, formats, schemas, prompts, Stage 0 assets and
validators—lives in [dataset/GENERATION_GUIDELINE.md](../dataset/GENERATION_GUIDELINE.md).

## 1. Why build a Vietnamese PII dataset

No public dataset is built for Vietnamese PII detection. Vietnamese appears only as one slice of
multilingual synthetic sets (ai4privacy OpenPII 1.5M, PDI-350K, Meddies-PII), none of which model
Vietnamese identifier formats, the July 2025 administrative reform, diacritic-free typing, or
teencode. A dataset for this gateway needs:

1. A Vietnamese-specific entity taxonomy with format-valid identifiers (CCCD, MST, phone prefixes,
   license plates, bank accounts, NAPAS/international cards, BHXH/BHYT, passports, driver's licences, pre- and
   post-2025 addresses) and legal tiers under PDPL 91/2025/QH15 and Decree 356/2025/ND-CP.
2. Systematic surface-form variation: diacritics (full, none, mixed, Telex slips), casing, number
   formatting, context keywords, teencode, code-switching, and non-complete disclosure forms
   (partial, masked, obfuscated, split).
3. Realistic gateway carrier formats: chat prompts, multi-turn dialogues, support tickets, emails,
   SMS/Zalo, JSON, CSV tables, logs, forms, code, OCR dumps, documents, and assistant outputs.
4. PII-free records and annotated look-alikes (hotlines, prices, order/invoice IDs, non-birth dates,
   product codes, place names, ordinary words that double as given names) to score over-redaction.
5. Character-offset spans on NFC text, with disclosure form, `disclosed` flag, `owner`, and legal
   tier per span.
6. Deterministic value generators, automated format/consistency validators, deduplication, and
   scenario-isolated splits (persona isolation only in bulk), including an OOD holdout slice.
7. A separate human-written, double-annotated gold set plus slice-level evaluation.

## 2. Existing datasets and tools

| Resource | Vietnamese content | Useful for | Gaps |
|---|---|---|---|
| ai4privacy OpenPII 1.5M / PDI-350K | vi slice, LLM-generated, 19 to 28 generic labels | Baseline eval slice, label ideas | Generic locale formats, audited label redundancy and heuristic leakage |
| OpenMed-PII-Vietnamese (DeBERTa-small) | ~25K synthetic vi rows (CCCD, +84, names, ₫) | Baseline model to compare against | Generation method undocumented, micro F1 0.73, no per-entity numbers |
| Meddies-PII (arXiv 2611.29491) | ~115K vi rows, 9 labels, clinical | Pipeline design: prompt attribute groups, fatal validators, perturbations | Not released yet; audit found 26.5% filler phones and unique-name ratio 0.10 in vi |
| vi-pii-guard (GitHub, thesis stage) | Vietnamese rules + synthetic generator, 11 entities | Vietnamese format baseline and hard-negative list | Test set uses the same templates as the rules; no real-text gold |
| Nemotron-PII (NVIDIA) | English only | Persona-grounded generation, 55+ labels, 50+ industries | No Vietnamese |
| REDACT (arXiv 2606.19881) | 25 languages, Thai only in SEA | Schema ideas: covering array, disclosed flag, disclosure form, tier | No Vietnamese |
| Mind the Gap (arXiv 2609.03464) | English only | Seven OOD robustness categories as a regression suite | No Vietnamese |
| presidio-research | Locale-agnostic | Fake-value generator and leakage-safe splitter patterns | No Vietnamese providers |

Recurring lessons from these benchmarks:

- Aggregate F1 hides architecture-specific failures. REDACT found Presidio at 0.07 recall on partial
  forms and 0.02 on obfuscated ones while LLMs reached about 0.8. Always report slices, not one
  number.
- Label noise in popular sets is high. OpenAI's Privacy Filter team adjudicated about 10K unlabeled
  real PII spans in public benchmarks.
- Synthetic sets collapse in diversity unless audited (filler phones, repeated names, sequential
  digits). Measure value diversity explicitly.
- Synthetic test sets are exact for regression but reflect model/template style. Keep a separately
  written human gold set as the headline benchmark.

## 3. Evaluation design

- **Core metrics:** Precision, recall, and F2 per label (recall matters more for redaction), with
  confidence intervals on small slices.
- **Char leak rate:** Fraction of disclosed PII characters not covered by a prediction.
- **Over-redaction:** False-positive rate on PII-free records and on look-alike spans, reported
  separately. Score `disclosed: false` and `owner: org` spans separately as optional slices.
- **Slices:** Every variation axis (`fmt`, `domain`, `register`, `diacritics`, `casing`, `num_fmt`,
  `ctx_kw`, `code_switch`, `density`, `length`, `address_era`), plus each disclosure `form`
  (complete, partial, masked, obfuscated, split).
- **OOD and robustness regression:** Held-out OOD slice (`ocr`, `code`, `insurance`, `obfuscated`)
  and Mind-the-Gap stress categories (run-on, conversational, overlapping, abbreviations, mixed
  context, typos, code-switched).
- **Latency:** Per-record latency on the gateway's CPU budget, since Layer 1 runs in-line.
- **Baselines:** Presidio with Vietnamese recognizers, vi-pii-guard rules, OpenMed-PII-Vietnamese,
  and an LLM judge.

## 4. Sources

Vietnamese PII and formats
- vi-pii-guard, Vietnamese rule-based PII detector and generator: https://github.com/tranhoangluong/vi-pii-guard
- OpenMed-PII-Vietnamese model card: https://huggingface.co/OpenMed/OpenMed-PII-Vietnamese-SuperClinical-Small-44M-v1
- CCCD structure (lawnet): https://lawnet.vn/thong-tin-phap-luat/en/tu-van-luat/vietnam-meaning-of-the-citizen-identification-number-111440.html
- Province codes on CCCD: https://lawnet.vn/ngan-hang-phap-luat/en/tu-van-luat/bo-may-hanh-chinh/what-are-codes-of-63-provinces-on-the-latest-citizen-identity-card-in-vietnam-394412
- Vietnamese identity card (Wikipedia): https://en.wikipedia.org/wiki/Vietnamese_identity_card
- Telephone numbers in Vietnam (Wikipedia): https://en.wikipedia.org/wiki/Telephone_numbers_in_Vietnam
- Mobile prefixes (lawnet): https://lawnet.vn/en/laws/what-is-the-current-list-of-prefixes-of-vietnamese-phone-numbers-of-mobile-network-operators-what-i-134777.html
- Tax code structure, python-stdnum vn.mst: https://arthurdejong.org/python-stdnum/doc/stdnum.vn.mst
- 10 vs 13 digit tax codes (lawnet): https://lawnet.vn/ngan-hang-phap-luat/en/tu-van-luat/doanh-nghiep/what-are-differences-between-10-digit-and-13-digit-tax-identification-numbers-in-vietnam-which-entit-1102798
- Bank account lengths (community compiled): https://github.com/azerc18/legacy-vault/pull/228
- Vietnamese names (Wikipedia): https://en.wikipedia.org/wiki/Vietnamese_name
- 2025 administrative reform (Wikipedia): https://en.wikipedia.org/wiki/2025_Vietnamese_administrative_reform
- New address guidance (Tilleke): https://www.tilleke.com/insights/vietnam-provides-guidance-on-new-addresses-following-administrative-boundary-changes/2/
- Vietnam address format guide: https://www.yourvietnamtravel.com/vietnam-address-format

Vietnamese law
- Law on Personal Data Protection 91/2025/QH15 (LuatVietnam, bilingual): https://english.luatvietnam.vn/dan-su/law-on-personal-data-protection-law-no-91-2025-qh15-405135-d1.html
- Decree 356/2025/ND-CP (LuatVietnam): https://english.luatvietnam.vn/decree-no-356-2025-nd-cp-dated-december-31-2025-of-the-government-detailing-a-number-of-articles-and-measures-for-the-implementation-of-the-law-on-p-422896-doc1.html
- Decree 356 vs Decree 13 comparison: https://english.luatvietnam.vn/legal-updates/new-features-of-decree-356-2025-compared-with-decree-13-2023-on-personal-data-protection-892-106712-article.html
- EY legal alert on Decree 356: https://www.ey.com/en_vn/technical/tax/tax-and-law-updates/legal-alert-march-2026-decree-no-356-2025-nd-cp-providing-detailed-guidance-for-implementation-of-personal-data-protection-law
- FPF issue brief (Jan 2026): https://fpf.org/wp-content/uploads/2026/01/January-2026-FPF-Issue-Brief-Making-Sense-of-Vietnams-Latest-Data-Protection-and-Governance-Regime-1.pdf

Informal Vietnamese text
- ViLexNorm lexical normalization corpus: https://aclanthology.org/2024.eacl-long.85
- ViSoLex: https://arxiv.org/abs/2501.07020v1
- VietMix code-switching corpus: https://arxiv.org/pdf/2505.24472
- PhoBERT: https://arxiv.org/abs/2003.00744

Benchmarks and generation methodology
- REDACT multilingual PII benchmark: https://arxiv.org/abs/2606.19881
- Mind the Gap, robustness risks in PII detection: https://arxiv.org/abs/2609.03464
- Meddies-PII multilingual clinical PII generation: https://arxiv.org/abs/2611.29491
- Nemotron-PII blog: https://huggingface.co/blog/nvidia/nemotron-pii
- Nemotron-PII dataset: https://huggingface.co/datasets/nvidia/Nemotron-PII
- ai4privacy OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- ai4privacy PDI-350K (Asia Pacific digital PII): https://huggingface.co/datasets/ai4privacy/pii-masking-digital-pdi-350k
- Unmasking the Reality of PII Masking Models (ai4privacy audit): https://arxiv.org/pdf/2504.12308
- Lightweight PII masking models and ai4privacy label audit: https://arxiv.org/pdf/2512.18608
- Broad and Efficient PII Detection with Unified Labels: https://arxiv.org/pdf/2610.22597
- PIIBench unified corpus: https://arxiv.org/pdf/2604.15776
- GLiNER Guard / PII-Bench: https://arxiv.org/pdf/2605.05277
- OpenAI Privacy Filter model card: https://arxiv.org/pdf/2608.18274
- OpenAI Privacy Filter 32-benchmark evaluation: https://arxiv.org/pdf/2608.02616
- SPY synthetic PII dataset (NAACL 2025 SRW): https://preview.aclanthology.org/moar-dois/2025.naacl-srw.23.pdf
- Presidio evaluation docs: https://microsoft.github.io/presidio/evaluation
- presidio-research (generator and splitter): https://github.com/microsoft/presidio-research
- Localizing anonymization for Malaysian PII (closest SEA analogue): https://arxiv.org/pdf/2611.23704
