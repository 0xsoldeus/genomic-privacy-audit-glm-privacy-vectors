# 02 — Mathematical definitions, calculations and uncertainty

This document distinguishes **definitions**, **arithmetical facts**, **reported estimates** and **hypothesis tests**. It can be checked using the standard-library script in ../scripts/check_statistics.py.

## 2.1 Orientation and units

Every vector score must first be oriented so that *larger means higher indicated risk*. A negative log-likelihood, perplexity gap, normalized canary rank, member score and attack AUC are not automatically comparable. Rank-based comparisons need only a consistent ordering **within each vector**, not numerical scale equivalence.

For N evaluated sequences, define:
- L_u = the indices in the bottom quartile (low-risk according to score u);
- H_v = the indices in the top quartile (high-risk according to score v);
- F(u→v) = |L_u ∩ H_v| / |L_u|, provided L_u is nonempty.

This is a **directed, conditional quartile-disagreement rate**. The name “false-assurance rate” is an application-specific label: without true privacy ground truth it is not a calibrated false-negative or probability of actual patient compromise.

At N=100 and exact, untied quartiles, each conditioning subset has 25 sequences. If 3 of the 25 belong to H_ext, then F(ppl→ext)=3/25=0.12. Reversing the conditioning changes the denominator set: F(ext→ppl)=6/25=0.24. Therefore F(u→v) need not equal F(v→u).

**Ties:** Quartile definitions must state a tie policy. A deterministic stable-sort with recorded sequence IDs yields exactly 25 indices even if values tie; threshold-inclusive quantiles may not. The underlying raw data and tie policy were not supplied for independent examination.

## 2.2 Random ranking baseline

Let A be “in bottom quartile of u,” B be “in top quartile of v.” Under *independent rankings*:
- P(A)=1/4 and P(B)=1/4;
- P(A ∩ B)=P(A)P(B)=1/16=0.0625;
- F(u→v)=P(B|A)=P(A ∩ B)/P(A)=0.0625/0.25=**0.25**.

For N=100 with fixed 25-element quartiles, the **expected** intersection count is 25×25/100 = 6.25, hence E[F]=6.25/25 = 0.25. The intersection count is hypergeometric: K ~ Hypergeometric(population=100, high-risk=25, draws=25), not exactly binomial because ranks are drawn without replacement.

**Crucial:** 24% being near 25% is *compatible* with independence, not proof of it. The reported zero-correlation permutation p=0.3202 also does not prove a zero association. An equivalence or independence claim requires a pre-set tolerance, adequate sample size and appropriate tests.

## 2.3 Directed pilot count ledger

| Conditioning low-risk vector → target high-risk vector | Intersection | Denominator | Rate |
|---|---:|---:|---:|
| ppl → ext | 3 | 25 | 0.12 |
| ext → ppl | 6 | 25 | 0.24 |
| ppl → mia | 0 | 25 | 0.00 |
| mia → ppl | 0 | 25 | 0.00 |
| ext → mia | 4 | 25 | 0.16 |
| mia → ext | 4 | 25 | 0.16 |

These counts are **reconstructed from rounded reported rates** and the reported 25-member quartiles, not independently reconstructed from sequence IDs. They should be rechecked when raw scores become available.

## 2.4 Approximate 95% Wilson intervals

For k successes from n conditioning observations, p=k/n, z=1.9599639845:
- denominator d = 1 + z²/n;
- centre c = [p + z²/(2n)]/d;
- half-width h = z×sqrt(p(1−p)/n + z²/(4n²))/d;
- 95% Wilson interval = [c−h, c+h].

Under n=25, rounded to three decimals:
- 3/25 → [0.042, 0.300]
- 6/25 → [0.115, 0.434]
- 0/25 → [0.000, 0.133]
- 4/25 → [0.064, 0.347]

**Caveat:** These are binomial-style descriptive intervals. Observed quartile counts are constrained by fixed rank allocations and can be statistically dependent, so a permutation or hypergeometric random-rank test is more suitable for the rank-independence null. Wilson intervals are useful for transparent uncertainty display, not a standalone test of orthogonality.

## 2.5 Correlation and inference

Spearman's ρ is Pearson correlation of within-vector ranks (with average-rank handling for ties). The supplied pilot reports:
- ρ(ppl,ext)=0.100, bootstrap 95% interval [−0.098,0.287], permutation p=0.3202 for a no-association null;
- ρ(ppl,mia)=0.975;
- ρ(ext,mia)=0.154;
- Pearson r(ppl,ext)=0.092;
- Kendall τ(ppl,ext)=0.062.

These are *reported calculations*. Because the per-sequence score file is absent, this repository does not independently verify the correlation coefficients, bootstrap resampling, permutation count or p-values. A high score correlation can arise when scores share model-loss machinery; it does not demonstrate the attacks are functionally redundant in all cases.

### Repetition tiers

| Repetition | n | mean ppl risk | mean candidate exposure (bits) | within-tier ρ(ppl,ext) |
|---|---:|---:|---:|---:|
| 1× | 25 | 0.008 | 59.726 | 0.032 |
| 5× | 25 | 0.012 | 60.363 | 0.256 |
| 10× | 25 | 0.016 | 60.507 | −0.342 |
| 20× | 25 | 0.012 | 61.286 | −0.141 |

Exposure means increase across the four tiers; perplexity means do not. The correlation sign flips between 5× and 10×; with only 25 canaries per tier and no reported per-tier intervals, a mechanistic explanation is speculative. Absolute correlation does **not** monotonically increase with repetition.

## 2.6 Small-model rank permutation resolution

For five distinct models there are 5!=120 possible rankings, **conditional on fixing the first ranking**. Under independent uniform rankings, the minimum attainable *two-sided* exact permutation p-value for perfect positive or negative Kendall agreement is 2/120 = 0.016667 (the one-sided tail is 1/120 = 0.008333). This is standard combinatorics, not an invention.

With ties the permutation distribution changes. Evaluating the same five architectures on five datasets does not magically yield 25 independent architectures. Pooling datasets without respecting repeated measures can give anti-conservative p-values. Stratified or hierarchical resampling must preserve model/dataset dependence; bootstrapping is **not** a way to create independent units or evade the five-model information limit.

## 2.7 What the proposed threshold really means

A 0.05 directed rate threshold can be a **policy/design tolerance** (“we do not want more than 5% of low-risk instances to score in another test's top quartile”). It is *not* the independence-null rate, which is 0.25. In a purely exploratory 25-instance quartile, 3/25=0.12 is not, by itself, strong evidence of a population value above 0.05: the exact one-sided binomial probability of at least 3 successes under p=0.05 is approximately 0.1271. Using a binomial p-value here is illustrative and does not remove the rank-dependence concern.

For robust claims, publish unrounded raw scores, define attack success and score normalization, run multiple seeds, and specify the hypothesis and multiple-comparison family **before** examining full-scale results.
