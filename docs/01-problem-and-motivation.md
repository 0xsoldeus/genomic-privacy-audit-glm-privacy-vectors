# 01 — Problem, motivation and scope

**Author:** Swarnava Mazumder, Independent Researcher. **Status:** documented exploratory pilot, 11 December 2026.

## The actual problem

Models trained or fine-tuned on genomic material may encode details of the training set. A model can be evaluated with distinct privacy tests: loss/perplexity differences, deliberate canary sequence ranking or recovery, and inference of membership in the training data. A result from one test is not automatically a privacy guarantee under another access pattern.

The reference work by Nemecek et al. measures multiple memorization indicators for genomic language models and summarizes them with a worst-case aggregate. A maximum is useful for flagging any high measured signal, but cannot identify whether individual training sequences are consistently ranked as risky by every vector. In particular, averaging or taking maxima across the entire configuration loses the information about *which individual sequences* are vulnerable in different ways.

## What motivated this project

The motivating concern is epistemic, not simply that one metric outperforms another: **does an audit provide unwarranted reassurance because it tests the wrong surface?** Genome-derived information can be persistent and may implicate relatives, so a false sense of confidence merits investigation, while the present synthetic experiment does not demonstrate any human privacy breach.

The research aim was to make per-sequence comparison testable before investing resources in an expensive multi-architecture study. The experiment was intentionally a cheap screening pilot, not a comprehensive model evaluation. The project reused existing attack/model infrastructure and added per-sequence measurement, paired vector comparison, and an engineering/audit log.

## Research questions

1. How often does a sequence scored in the lowest-risk quartile by method u fall in the highest-risk quartile by method v?
2. Do per-sequence scores share rank information (Spearman correlation), and do they form distinguishable diagnostic families?
3. Does an increasing canary repetition count consistently change each diagnostic?
4. Can these observations survive different seeds, architectures, datasets and sound checkpoint selection?
5. Can a short pilot motivate a full audit without making unverified clinical safety claims?

## What was solved and what was not

**Solved at a design level:** a clearly defined directed top/bottom-quartile overlap statistic, its random-ranking null expectation, a report layout for ordered vector pairs, and a plan to pair it with correlations and intervals.

**Observed in the supplied pilot report:** weak rank correlation between perplexity and candidate-extraction scores on 100 synthetic canaries, stronger association between perplexity and the reported membership signal, and asymmetric quartile overlap rates.

**Not solved:** demonstrating statistical independence, identifying causal biological mechanisms, proving a new privacy attack, validating clinical variant leakage, training all five proposed models, or conclusively proving that an audit can certify privacy.

## Why the direction matters

The novelty *candidate* is the framing and application: assessing the failure of cross-metric reassurance using per-sequence directed overlaps, not inventing conditional probability. The framing may be useful in other domains where several detector scores are reported without paired-instance disagreement. That transfer remains a proposed use, not an experimentally established result.

## Literature and credit

Refer to [08 — References](08-references.md) and [05 — Novelty and attribution](05-novelty-and-attribution.md). This research grows out of Nemecek et al.'s GLM privacy evaluation and established canary/membership-inference literature. It must never imply that borrowed model architecture or attack code was independently invented.
