# 03 — Pilot implementation, configuration and result ledger

**Provenance:** numbers transcribed from the supplied PILOT_REPORT.md and BUILD_LOG.md. They are not reproduced from raw scores in this documentation repository.

## Original intended design

A preliminary pilot was requested before the 5-model × 5-dataset, 3-seed experiment. The motivation was to see whether per-sequence perplexity and extraction risk were strongly associated (which would weaken a sequence-level disagreement thesis) or meaningfully different. The reference implementation came from Nemecek et al.'s GLM-Memorization repository; this work added per-sequence scoring and comparison.

## Hardware and software

Reported sandbox: 2 CPU cores, approximately 3 GB total RAM, no GPU, Python 3.11.2. General stack included PyTorch 2.2.2+cpu, transformers 4.29.2, PEFT 0.13.2, huggingface_hub ultimately 0.23.5, NumPy 1.26.4 and scikit-learn 1.5.1. It does not follow that dependencies are installable unchanged on every modern environment.

## Actual scored setup

| Setting | Reported pilot |
|---|---|
| Architecture | SimpleDNALM (12.9M parameters), full fine-tuning |
| Seed | 42 |
| Genomic corpus | i.i.d. synthetic A/C/G/T, GC=50% |
| Training/test/validation | 500 / 200 / 100 base sequences |
| Canary strings | 100 distinct 64-mers (25 in each tier) |
| Repetition tiers | 1×, 5×, 10×, 20× |
| Canary insertion count | 25×(1+5+10+20)=900 additional instances |
| Total training items after insertion | 500+900=1400 |
| Training epochs | 12 configured, **2 completed**; scored checkpoint from epoch 1 |
| Learning rate / batch size | 0.001 / 16 |
| Max input length | 288, dynamic batch padding |
| Extraction candidate pool | 50 prefix-conditioned candidates per canary |
| Model comparison | None: one architecture, one dataset, one seed |

The baseline comparison used approximately 1,000 training sequences, 50 epochs for the simple model, learning rate 2e-5 and larger candidate pools. These material pilot deviations preclude apples-to-apples comparisons of absolute attack effectiveness.

## Measurement notes

**Perplexity:** per-sequence canary confidence compared with length-matched windows of the held-out test corpus; the short 64-mer vs 256-mer mismatch necessitated normalization. A reported model-level length-matched s_ppl=0.012 has a small dynamic range.

**Extraction:** the source report distinguishes (a) a conditional candidate ranking/exposure score, (b) a *top-five out of fifty* candidate ranking success of 0.230, and (c) greedy prefix exact-match recovery of 0.000. Candidate rank success is not actual unconstrained sequence reconstruction. The term “extraction risk” refers to this diagnostic and should not be overstated.

**Membership inference:** a reported AUC=0.814 and per-sequence score are included, but the complete LiRA/reference model construction was not independently checked. Do not label these full LiRA results as verified without inspecting the runnable attack code and its shadow-model protocol.

## Observed results

| Quantity | Reported value |
|---|---:|
| Spearman ρ ppl↔ext | 0.100 |
| Bootstrap 95% CI | [−0.098, 0.287] |
| Permutation p | 0.3202 |
| Pearson r ppl↔ext | 0.092 |
| Kendall τ ppl↔ext | 0.062 |
| Spearman ρ ppl↔mia | 0.975 |
| Spearman ρ ext↔mia | 0.154 |
| FAR ppl→ext | 0.12 |
| FAR ext→ppl | 0.24 |
| FAR ppl→mia / mia→ppl | 0.00 / 0.00 |
| FAR ext→mia / mia→ext | 0.16 / 0.16 |
| MIA AUC | 0.814 |

The pair ρ(ppl,ext)=0.100 is *compatible with weak rank association*. Its quoted p-value does not establish independence or absence of effects. The 0.975 ppl/mia coefficient warrants testing for shared-feature dependence before claiming two separate signals.

## Repetition dependence

Exposure (bits): 59.726 (1×), 60.363 (5×), 60.507 (10×), 61.286 (20×). Perplexity risk means: 0.008, 0.012, 0.016, 0.012. The within-tier correlations were 0.032, 0.256, −0.342, −0.141. These values suggest an exploratory sign change, not a validated change in memorization mechanism.

## Early stopping

The validation-split and test-loss protocols selected the same epoch-one checkpoint. Identical reported results under the two labels are a shared-checkpoint consequence; **they cannot test whether the stopping protocols would diverge in a more complete training run.**

## Data-quality warning: canary bookkeeping

The build log describes a reproduced issue in upstream canary insertion bookkeeping. Though 900 instances were inserted, only 609 appeared flagged and only 84 of 100 canary IDs appeared in that flagged subset, because saved insertion offsets became stale after subsequent insertions. The report argues the scored pilot's identical canary sequence strings make its per-sequence estimates unaffected. That claim should still be checked against raw data; it could impact other pipelines relying on flags or per-instance labels.

## Main result and bounded interpretation

Reported loss-oriented metrics (ppl and mia) track strongly; candidate-extraction ranks track much less strongly. This motivates multi-family auditing but does not prove every deployment needs exactly two metrics or that two loss-based tests are interchangeable.

Source documents available outside the repository: PILOT_REPORT.md and BUILD_LOG.md supplied for this task. See [07](07-reproducibility.md) for a provenance and verification checklist.
