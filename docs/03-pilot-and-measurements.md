# My pilot setup and measurement ledger

I recorded the pilot because I wanted to know whether comparing individual sequences was worth pursuing before committing to a much larger study. These numbers come from the original `PILOT_REPORT.md` and `BUILD_LOG.md` supplied during the research workflow. I have not yet independently recreated the full scores from the original checkpoint and canary data.

## The experiment I intended

My broader plan considered five model architectures, five datasets, and three seeds. I decided to begin with one small synthetic experiment. I used the released [GLM-Memorization](https://github.com/ANCP2021/GLM-Memorization) project by Nemecek et al. as the model and attack baseline and extended the reporting to matched per-sequence comparisons.

I wanted to test whether perplexity and candidate-extraction rankings were strongly aligned, in which case my sequence-level disagreement question would be less promising.

## The machine I had

The run recorded a two-core CPU environment with about 3 GB of RAM and no GPU, using Python 3.11.2. The stack included PyTorch 2.2.2+cpu, Transformers 4.29.2, PEFT 0.13.2, Hugging Face Hub 0.23.5, NumPy 1.26.4, and scikit-learn 1.5.1. I have not verified that this old pinned stack installs unchanged on present-day machines.

## What I actually ran

| Setting | My recorded pilot |
|---|---|
| Model | SimpleDNALM, approximately 12.9M parameters |
| Seed | 42 |
| Sequence distribution | Synthetic i.i.d. A/C/G/T, 50% GC |
| Base train / test / validation | 500 / 200 / 100 sequences |
| Unique canaries | 100 synthetic 64-mers |
| Canary tiers | 25 each at 1x, 5x, 10x, 20x |
| Nominal canary insertions | 25 * (1+5+10+20) = 900 |
| Nominal final training size | 500+900 = 1400 records |
| Training | 12 epochs configured, 2 completed |
| Checkpoint I scored | Epoch 1 under both selection labels |
| Learning rate / batch size | 0.001 / 16 |
| Max sequence length | 288, dynamically padded |
| Candidate pool | 50 prefix-conditioned candidates per canary |
| Architecture comparisons | None. One model, dataset and seed |

I departed from the published reference protocol to fit the CPU and memory budget. In particular, I used a substantially larger learning rate and a smaller candidate pool. That means I cannot use my absolute success rates as a like-for-like replication of the upstream study.

## How I read each measurement

**Perplexity-related risk:** I compared canary confidence with length-matched windows from a held-out synthetic reference. A 64-nucleotide canary and a 256-nucleotide reference sequence cannot be compared naively. The report gives a small mean length-matched score of roughly `0.012`.

**Candidate extraction:** I kept three outcomes separate: the candidate-ranking/exposure score, a top-five success rate within 50 options of **0.23**, and greedy exact reconstruction of **0.00**. The top-five number does not mean I extracted 23% of sequences verbatim.

**Membership inference:** I recorded an AUC of **0.814** and a per-sequence score. I have not revalidated the reference/shadow-model construction from executable artifacts, so I do not label this as independently confirmed full LiRA.

## What I observed in the reported output

| Statistic | Value |
|---|---:|
| Spearman rho, ppl vs extraction | 0.100 |
| Reported bootstrap 95% interval | [-0.098, 0.287] |
| Permutation p-value | 0.3202 |
| Pearson r, ppl vs extraction | 0.092 |
| Kendall tau, ppl vs extraction | 0.062 |
| Spearman rho, ppl vs membership | 0.975 |
| Spearman rho, extraction vs membership | 0.154 |
| FAR ppl -> extraction | 0.12 |
| FAR extraction -> ppl | 0.24 |
| FAR ppl -> membership / reverse | 0.00 / 0.00 |
| FAR extraction -> membership / reverse | 0.16 / 0.16 |
| Membership AUC | 0.814 |

I find the difference between the strongly aligned loss-related scores and the weakly aligned candidate-ranking score worth investigating. It is still one synthetic pilot, and its reported p-value does not prove the absence of association.

## The repetition result that interested me

The report gives candidate exposure means of **59.726, 60.363, 60.507, and 61.286 bits** from 1x to 20x. Perplexity means are **0.008, 0.012, 0.016, and 0.012**.

I noticed the within-tier correlation goes **+0.032, +0.256, -0.342, -0.141**. Its sign changes at the higher tiers, but I do not have uncertainty intervals or enough seeds to call that a new memorization mechanism.

## The checkpoint limitation

I initially wanted to compare validation-based and test-loss early stopping. Both protocols selected **the same epoch-one checkpoint**. This is not evidence that the protocols produce equivalent privacy outcomes; I did not actually compare two different trained checkpoints.

## The canary bookkeeping issue

I found a warning in the build log about insertion-position bookkeeping. Although it reports 900 inserted instances, it found only 609 flagged and only 84 of the 100 unique canary IDs in the flagged metadata. The explanation was that insertion indices shifted during repeated insertion. The log argues that the string-based scoring remained unaffected, but I need the original records to check that claim properly before scaling up.

## My provisional conclusion

In this synthetic run, loss-related scores appear closely aligned and candidate extraction appears less aligned. I regard this as a prompt for more carefully controlled experiments, not proof that one type of audit is redundant or another is universally superior.

I have written down the math in [my calculation notes](02-mathematics.md), the engineering difficulties in [my build postmortem](04-engineering-postmortem.md), and what I still need for reproducibility in [my evidence checklist](07-reproducibility.md).
