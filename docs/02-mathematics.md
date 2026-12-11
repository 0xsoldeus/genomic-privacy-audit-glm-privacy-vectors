# My calculations and statistical checks

I wrote this page so I can trace every number back to a definition or an integer count. I separate the mathematics I can verify from the correlations and model scores reported in my pilot record.

## 1. Which direction is risky?

Before comparing two audit scores, I orient each one so that larger means greater *measured* risk. Perplexity, negative log-likelihood, candidate rank, and membership scores do not automatically point in the same direction.

For each of my N sequences, I define:

- `L_u`: the bottom quartile of score `u`, the 25 sequences that look least risky under that score.
- `H_v`: the top quartile of score `v`, the 25 sequences that look most risky under that score.
- `F(u -> v) = |L_u ∩ H_v| / |L_u|`: the fraction of sequences called low risk by `u` but high risk by `v`.

I call this my **directed false-assurance rate (FAR)**. I use the name as shorthand for *relative ranking disagreement*, not for the clinical probability of a genuine privacy breach. I do not have ground-truth clinical leakage labels.

The direction matters. For `N = 100`, the pilot gives:

```text
F(ppl -> ext) = 3 / 25 = 0.12
F(ext -> ppl) = 6 / 25 = 0.24
```

A reverse comparison changes the sets, even though the denominator remains 25. I would need original sequence identifiers and a stated tie-breaking rule to independently verify these exact intersections. The counts below come from reported rounded rates and quartile sizes.

## 2. Why my independence baseline is 25%, not 6.25%

I initially wanted a clear benchmark for interpreting a 24% directed rate. The important distinction is between a joint event and a conditional event.

Let A mean "in the bottom quartile of u" and B mean "in the top quartile of v." Under independent rankings:

```text
P(A) = 0.25
P(B) = 0.25
P(A and B) = 0.25 * 0.25 = 0.0625
P(B | A) = P(A and B) / P(A) = 0.0625 / 0.25 = 0.25
```

So I use **0.25 as the expected conditional FAR under random independent ranks**. The 0.0625 value describes the *joint* probability among all sequences. This follows from elementary conditional probability. I am not presenting it as an invented theorem.

For fixed quartiles of 25 drawn from 100 sequences, I can calculate the expected number of overlaps as:

```text
E[K] = 25 * 25 / 100 = 6.25
E[F] = E[K] / 25 = 0.25
```

I use a hypergeometric random-permutation model for the intersection count: `K ~ Hypergeometric(100, 25, 25)`. I do not use a simple binomial model as the exact random-rank null, because ranks are assigned without replacement.

A reported 0.24 is **compatible** with this 0.25 benchmark. I cannot infer statistical independence simply because two numbers are close, and a non-significant correlation test does not prove that the underlying relationship is absent.

## 3. My directed comparison ledger

| Low-risk score -> high-risk score | Intersection | Conditioning size | FAR |
|---|---:|---:|---:|
| Perplexity -> extraction | 3 | 25 | 0.12 |
| Extraction -> perplexity | 6 | 25 | 0.24 |
| Perplexity -> membership | 0 | 25 | 0.00 |
| Membership -> perplexity | 0 | 25 | 0.00 |
| Extraction -> membership | 4 | 25 | 0.16 |
| Membership -> extraction | 4 | 25 | 0.16 |

I reconstructed these integer counts from the reported rates and exact 25-sequence conditioning quartiles. I have not independently recomputed the intersections from raw scores.

## 4. How I calculated the Wilson intervals

For an observed count `k` from `n = 25`, I use `p = k/n` and `z = 1.9599639845`.

```text
d = 1 + z^2/n
c = (p + z^2/(2*n)) / d
h = z * sqrt(p*(1-p)/n + z^2/(4*n^2)) / d
95% Wilson interval = [c - h, c + h]
```

| k/n | Rate | My calculated 95% interval |
|---|---:|---|
| 3/25 | 0.12 | [0.042, 0.300] |
| 6/25 | 0.24 | [0.115, 0.434] |
| 0/25 | 0.00 | [0.000, 0.133] |
| 4/25 | 0.16 | [0.064, 0.347] |

I checked these calculations using [my standard-library checker](../scripts/check_statistics.py). These are descriptive binomial-style intervals. Because I select fixed-sized quartiles from the same 100 ranks, I would use a rank-permutation or hypergeometric test for a confirmatory independence-null calculation. I would also report tie handling and multiple-comparison corrections.

## 5. What the reported correlations tell me

The pilot report gives:

- Perplexity vs extraction: Spearman `rho = 0.100`, reported bootstrap 95% interval `[-0.098, 0.287]` and permutation `p = 0.3202`.
- Perplexity vs membership-related score: `rho = 0.975`.
- Extraction vs membership-related score: `rho = 0.154`.
- Perplexity vs extraction: Pearson `r = 0.092` and Kendall `tau = 0.062`.

I can explain how the statistics are defined, but I cannot independently recalculate these coefficients or their bootstrap distribution without the 100 per-canary score rows. The high perplexity/membership correlation could partly reflect shared loss-derived features. I do not interpret it as proof that the two attacks are universally redundant.

### What happened across repetition tiers

| Repetitions | My canaries | Reported mean ppl risk | Reported mean exposure (bits) | Reported within-tier rho |
|---|---:|---:|---:|---:|
| 1x | 25 | 0.008 | 59.726 | +0.032 |
| 5x | 25 | 0.012 | 60.363 | +0.256 |
| 10x | 25 | 0.016 | 60.507 | -0.342 |
| 20x | 25 | 0.012 | 61.286 | -0.141 |

I see increasing *mean exposure* across these four tiers, but not a monotonic perplexity response. The tier-specific correlation changes sign between 5x and 10x. With only 25 canaries per tier, I cannot claim a newly discovered memorization mechanism; the absolute correlation also falls from 10x to 20x.

## 6. Why five architectures are statistically restrictive

If I evaluate exactly five untied model rankings, I have `5! = 120` possible permutations after fixing one ranking. For a conventional symmetric two-sided perfect-agreement test, the finest extreme probability is `2/120 = 0.016667`. A one-sided extreme tail is `1/120 = 0.008333`.

I did not invent this combinatorics. I use it to avoid overclaiming a study with very few architectures. Multiple datasets evaluated on the same five architectures do not become independent additional architectures, and bootstrapping cannot manufacture that independence.

## 7. How I interpret a 5% tolerance

I may adopt `F <= 0.05` as a *desired auditing tolerance* in a future study. I cannot call 5% the random-ranking null because that null is 25%. A binomial calculation for at least 3 successes in 25 trials at `p = 0.05` gives about 0.1271, but the exact fixed-quartile rank problem is not an independent binomial trial sequence.

Before making confirmatory statements, I need to recover raw scores, document score orientation and rank ties, freeze the hypothesis tests, run additional seeds, and account for multiple comparisons. I have kept the current analysis explicitly exploratory.
