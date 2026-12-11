# Reproducibility, chain of evidence and what is missing

## Evidence actually received

The documentation was constructed from the user's supplied:
- `PILOT_REPORT.md` — setup, reported correlations, tier effects, directed-rate matrix, and limitations.
- `BUILD_LOG.md` and `BUILD_LOG.pdf` — chronological installation, implementation, scoring, manuscript, and packaging engineering record.
- `README (3).md` and `README (4).md` — previous package inventories and delimitations.
- `Do_genomic_privacy_vectors_agree.pdf` — earlier incomplete proposed full-matrix manuscript.
- `Genomic_Privacy_Audit_Revised.pdf` and corresponding source ZIP — later short pilot-focused manuscript and two visualizations.
- `pilot_far_matrix.webp` and `pilot_scatter_ppl_vs_ext.webp` — supplied figures.
- The earlier T1–T10 research brief, source ledger, statistical analysis plan and prompt briefs.

**The files above are provenance sources reviewed for this documentation. They are not all committed here**, and there is no automatic public mirror of the attachments. This repository includes the exploratory pilot manuscript at `paper/manuscript.pdf` along with the reproducible LaTeX source at `paper/manuscript.tex`. It does not contain the unfinished 5×5 full-matrix paper. In particular, the available ZIP of the revised short paper only contains `paper.tex` and two figures, not the Python pipeline, full score table, or trained checkpoints.

## What is genuinely recomputable from the published summary

- The six directed rates from integer counts with quartile denominator 25.
- The 25% independent-ranking baseline and 6.25% joint-event baseline.
- Conditional Wilson score intervals for observed counts.
- Permutation resolution limits for five distinct models.
- The reported per-tier mean trends and effect direction.

The included `scripts/check_statistics.py` implements these arithmetic checks using only the Python standard library. It contains **reported aggregate counts**, not fabricated per-sequence observations; it cannot reproduce ρ, a bootstrap CI or a trained model's MIA AUC without raw inputs.

## What is not reproducible yet

The precise per-canary scores, original scripts, checkpoint weights, trained epochs and history, versions beyond a subset visible in the log, random samples and generated sequence identifiers, and LiRA/reference-model artifacts are missing. Therefore independent reproduction of the scientific pilot **has not occurred** in this repository. The original build log is evidence of what was reported to run, not a test run from the current GitHub commit.

## Recommended evidence manifest for a future release

```text
evidence/
  MANIFEST.json                 # sha256 + origin + generation command per artifact
  environment.lock              # OS, Python, exact packages, CPU/GPU info
  cohort_manifest.json          # datasets, seeds, canary repetition counts
  splits.json                   # hashes or synthetic IDs for disjoint splits
  checkpoint_manifest.json      # hashes, epochs, stopping rule
  per_canary_scores.csv         # canary_id, tier, ppl_score, ext_score, mia_score
  experiment_history.json       # epochs/losses and stopping decision
  metrics_recomputed.json       # numeric results, CI method, tie convention
  command_log.txt               # commands with exit statuses
```

Prefer scripts and tabular metrics with synthetic canary identifiers only; no clinical haplotypes or patient-identifying variant data. All future output should state explicitly if generated from illustrative or simulated inputs.

## How to audit the calculations

```bash
python3 scripts/check_statistics.py
```

To check a future pipeline, compare raw-derived metrics to the summary ledger (with tolerances and specified ranking conventions). Do **not** assert a successful reproduction solely from the summary-only calculator.

## Repository PDF policy

The exploratory pilot manuscript PDF is published at `paper/manuscript.pdf`, with its LaTeX source at `paper/manuscript.tex`. The publicly readable paper does **not** supply missing raw scores or checkpoints and does **not** imply completion of the 5×5 matrix. A GitHub Actions workflow compiles and checks the manuscript.
