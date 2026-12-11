# Validation plan: from pilot to defensible comparative study

This page separates **completed reported observations** from **planned tests**. It is not a claim that the latter were executed.

## A. Critical first gate: acquire and inspect actual pilot evidence

1. Obtain original `run_pilot.py`, `score_checkpoints.py`, `args.json`, saved checkpoints or immutable hashes, data split IDs, `history.json`, and the 100-row per-canary score table. The supplied archive contains manuscript/figures, not those files.
2. Check cardinalities: exactly 100 canaries, 25 per repetition tier, correct 1×/5×/10×/20× insertion counts, unique split IDs, and no cross-split leakage.
3. Recompute all score ranks, all six directed quartile cells, and the Spearman, Pearson and Kendall summaries from raw scores; record ties and score sign conventions.
4. Verify the purported MIA implementation. Distinguish score-derived pseudo-membership proxies from full reference/shadow-model likelihood-ratio attacks.
5. Confirm candidate-ranking semantics: 50 synthetic candidates, top-5 metric, and zero greedy exact matches.
6. Make pilot calculation tests a CI gate and publish sanitized numerical summaries or synthetic-only scores.

## B. Redesign the hypothesis test

**Primary estimand:** within-model distribution of directed bottom-quartile/top-quartile overlaps across sequence-level risk metrics. Define what counts as an observation (distinct canary rather than repeated insertion). Fix threshold, sample size, tie handling, direction, statistic and bootstrap unit.

**Null 1, mathematical benchmark:** independence of rank assignments leads to mean conditional overlap 0.25, not 0.05. For n=100 with two sets of size 25, intersection count has hypergeometric distribution `K ~ Hypergeometric(N=100, K=25, n=25)` under independent random permutation of one ranking. Permutation across unique canaries should preserve quartile sizes.

**Null 2, operational target:** “low risk under u must almost never be high risk under v” might use 0.05 as a *pre-declared tolerance*, but it is a policy criterion; tests against this rate cannot establish statistical independence.

**Multiplicity:** for three vectors there are six directed FAR comparisons, and three pairwise correlations; if a fourth vector is validated there are twelve and six respectively. State families and correction (e.g. BH) before confirmatory runs.

**Ties:** define deterministic or randomized tie-breaking, or a quantile algorithm supporting ties. Report sensitivity.

## C. Address the dependence in training and samples

- Run at least three fresh seeds; publish per-seed effects and an across-seed uncertainty summary.
- Maintain a wholly independent validation split for checkpoint selection; keep the test data untouched until analysis.
- Run a longer schedule with published-like learning rate; the old pilot used 0.001 versus the reference ~0.00002, greatly limiting comparability.
- Train additional models on multiple datasets; **model × dataset observations are not independent clones**, so stratified resampling or hierarchical models should respect shared models/datasets.
- Independently validate any newly proposed rare-variant completion metric against base-model conservation and allele-frequency controls.
- Require an architecture-appropriate extraction definition. Causal prefix completion and masked-language pseudo-extraction are not trivially comparable.

## D. Experimental matrix (planned, not complete)

| Model | Synthetic | E. coli | Yeast | GUE | Human regulatory |
|---|---|---|---|---|---|
| SimpleDNALM | pilot only | planned | planned | planned | constrained by context |
| DNABERT-2 | planned | planned | planned | planned | truncated-only candidate |
| HyenaDNA | planned | planned | planned | planned | planned after feasibility |
| Evo (LoRA) | planned | planned | planned | planned | compute gate |
| GENA-LM | planned | planned | planned | planned | primary extension, compute gate |

The original planning brief described **5 × 5 × 3 seeds**, but the matrix may require scientifically justified exclusions. Do not assert that all 25 cells can produce comparable four-vector scores.

## E. Decision tree without p-hacking

1. **If raw metrics cannot be independently recovered:** preserve the repository as a documented **reported** pilot, not a verified benchmark.
2. **If the reported weak ppl–extraction correlation replicates:** test additional seeds, datasets and architectures; do not equate failure to reject zero correlation with established independence.
3. **If the correlation disappears or reverses under faithful training:** document the negative replication.
4. **If the fourth vector collapses to a conservation proxy:** move it to exploratory negative-control status.
5. **If causal extraction and MLM pseudo-extraction are incomparable:** report architecture-specific diagnostics rather than a misleading pooled score.
6. **If the multi-model conclusion is null:** publish conditions of concordance only if a well-powered, correctly controlled analysis supports them.

## F. Release policy and milestones

- Release synthetic-only numerical score tables and code plus checksums before stronger originality or effect-size claims.
- Publish statistical decision rules before confirmatory data collection, with deviations logged.
- Report computation, carbon/cost estimates, and failures rather than hiding missing cells.
- Seek independent replication, scholarly review, and proper repository licensing. Do not add the manuscript PDF against the project owner's explicit request.
