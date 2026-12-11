# Genomic Privacy Audit: Do GLM Privacy Vectors Agree?

**Research and reproducibility documentation** · **Author:** Swarnava Mazumder, Independent Researcher · **Recorded:** 11 December 2026

> **Research status: exploratory CPU pilot, not a completed five-model study.** This repository documents a reported pilot using synthetic DNA and one SimpleDNALM checkpoint, the audit definitions, verified arithmetic, engineering difficulties, and an explicitly prospective validation plan. The exploratory pilot manuscript is published as a PDF alongside its LaTeX source; the full 5×5 matrix remains **unexecuted**.

## The actual problem

Genomic language models (GLMs) can memorize sequences from their fine-tuning data. A privacy evaluation may use perplexity, canary extraction, or membership inference. A single summary score—even the maximum across these tests—does **not** tell us whether the *same sequences* are classified as risky by different measurements. A researcher could overlook a sequence vulnerable according to one audit while relying on a different audit as reassurance.

The question investigated here is: **when one privacy signal says “low risk,” how frequently does another signal place that same sequence in its highest-risk quartile?** This is a diagnostic disagreement question, **not** proof of real-world clinical compromise or an established privacy guarantee.

## What we actually did

We documented a *directed quartile-disagreement* statistic and applied it to reported per-sequence scores from a small pilot adapted from Nemecek et al.'s [GLM-Memorization](https://github.com/ANCP2021/GLM-Memorization) implementation. We compared three score families: perplexity (ppl), candidate extraction (ext), and a reported membership-inference-related score (mia).

**Reported pilot:** one SimpleDNALM (~12.9M parameters), seed 42; 500 synthetic training sequences, 200 test sequences, 100 validation sequences, and 100 unique 64-nt canaries (25 per repetition tier 1×/5×/10×/20×). Only two training epochs completed; both checkpoint selection protocols chose epoch 1. The upstream full model/dataset matrix has **not** been executed.

| Pilot measurement | Reported value |
|---|---:|
| Spearman ρ: ppl vs ext | 0.100 (reported 95% bootstrap CI [−0.098, 0.287]; permutation p = 0.3202 for a zero-correlation null) |
| Spearman ρ: ppl vs mia | 0.975 |
| Spearman ρ: ext vs mia | 0.154 |
| Directed quartile disagreement: ppl → ext | 3/25 = 0.12 |
| Directed quartile disagreement: ext → ppl | 6/25 = 0.24 |
| Reported MIA AUC | 0.814 (attack implementation not independently revalidated here) |
| Top-5-of-50 candidate-ranking success | 0.23 |
| Greedy exact-match extraction | 0.00 |

Source: supplied `PILOT_REPORT.md` and `BUILD_LOG.md`. These summary metrics are transcribed, **not independently re-created from raw score vectors**. No raw per-sequence data or trained checkpoints are included here.

## The important mathematical distinction

For vectors `u` and `v`, define `L_u` as the bottom quartile under u and `H_v` as the top quartile under v:

`F(u→v) = |L_u ∩ H_v| / |L_u|`.

Under **independent random ranks**, its expected value is **0.25**; the *joint* probability of the two quartile events is **0.0625**. Neither figure is a newly discovered probability theorem. A rate of 0.24 is close to the 0.25 random-rank benchmark; it **does not prove independence**. Detailed derivations and uncertainty are in [docs/02-mathematics.md](docs/02-mathematics.md).

## Read the pilot manuscript

- **[Manuscript (PDF)](paper/manuscript.pdf)** — a seven-page-style exploratory pilot paper, with measured results explicitly distinguished from future experiments.
- **[Editable LaTeX manuscript](paper/manuscript.tex)** — source of the version built by GitHub Actions.
- **[Manuscript build workflow](.github/workflows/build-manuscript.yml)** — repeatable compilation, typo and placeholder checks.

The paper is intended as a documented exploratory preprint, **not** as a completed five-architecture experiment, a certified clinical-privacy assessment, or an independently reproduced study.

## Start here

- [01 — Problem, motivation and scope](docs/01-problem-and-motivation.md)
- [02 — Equations, baselines, and uncertainty](docs/02-mathematics.md)
- [03 — Pilot setup and measurement ledger](docs/03-pilot-and-measurements.md)
- [04 — Engineering build and failure postmortem](docs/04-engineering-postmortem.md)
- [05 — Attribution, novelty and claims audit](docs/05-novelty-and-attribution.md)
- [06 — Limitations and next experiments](docs/06-validation-roadmap.md)
- [07 — Reproducibility and provenance](docs/07-reproducibility.md)
- [08 — References and source links](docs/08-references.md)
- [09 — Public disclosure, priority, and claims](docs/09-public-claim-and-priority.md)
- [10 — Full catalogue of all 33 build failures](docs/10-full-failure-catalogue.md)
- [Statistical calculator (Python standard library)](scripts/check_statistics.py)

## What this project does **not** claim

No invention of Spearman's rho, Kendall's tau, conditional probability, exact permutation testing, Wilson intervals, or canary attacks. No proof that ppl and mia are universally redundant. No claim that 0.975 correlation reflects two fundamentally identical phenomena; related computations may share a loss primitive. No measured privacy leakage of a real person; no five-model statistical conclusion; and no verified priority claim over all published literature.

**Credit:** Core models and original attack implementation belong to Nemecek et al.; exposure/canary concepts to Carlini et al. The added framing, directed comparison, reporting structure, and pilot documentation are the contributions being documented. See [attribution](docs/05-novelty-and-attribution.md).

## Publication and priority

Git commits provide a public, dated record of **when these files were committed**, but they do not by themselves establish invention priority, ownership of statistical facts, or peer-reviewed novelty. Check independent literature and publish an appropriately qualified preprint if seeking formal public disclosure. Avoid including private genomic data.

## Scope and safety

Synthetic/public research data only. This is a defensive evaluation and educational documentation project. The pilot manuscript PDF and its LaTeX source are included in `paper/`. Clinical and individual genomic data remain excluded.
