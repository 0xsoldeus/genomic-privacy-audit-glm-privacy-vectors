# What I can reproduce, and what I still need

I want someone reading this repository to know which calculations they can check today and which parts still depend on earlier run artifacts I have not recovered.

## The material I used

I built this record from the working documents that came out of the research process:

- `PILOT_REPORT.md` with the reported correlations, repetition effects, FAR matrix, and experiment constraints.
- `BUILD_LOG.md` and its PDF version, with the installation, scoring, training, memory, and writing failures.
- Earlier project README files and the research blueprint.
- The unfinished long manuscript, `Do_genomic_privacy_vectors_agree.pdf`.
- The revised short manuscript, its LaTeX source, and two pilot plots.
- The statistical analysis plan and related research briefs.

I have described these sources here, but I have **not** uploaded all those original working files. I have published a pilot manuscript at [paper/manuscript.pdf](../paper/manuscript.pdf), alongside its [LaTeX source](../paper/manuscript.tex). That manuscript does not replace the missing raw score table or model checkpoints.

## What I can check from the numbers already published

I can recompute:

- Every directed FAR from its integer count and denominator of 25.
- The independent-ranking conditional expectation of 25% and joint probability of 6.25%.
- Descriptive Wilson intervals for the reported quartile counts.
- The permutation resolution for five untied model rankings.
- The direction of the reported repetition-tier means.

I included [`scripts/check_statistics.py`](../scripts/check_statistics.py) to check this aggregate arithmetic using the Python standard library. I want to be clear about its scope: **passing that script does not reproduce neural-network training or the raw Spearman coefficients**.

## What I cannot yet reproduce independently

I still need the per-canary score file, exact synthetic sequence IDs and splits, checkpoint weights and hashes, full training history, extraction candidate construction, and reference-model artifacts for membership inference.

Without those files, I cannot independently recalculate the reported rank correlations, bootstrap confidence interval, or AUC from scratch. The original build log tells me what was reported to have run. It is not equivalent to rerunning the experiment from this GitHub commit.

## The evidence bundle I want to publish next

```text
evidence/
  MANIFEST.json
  environment.lock
  cohort_manifest.json
  splits.json
  checkpoint_manifest.json
  per_canary_scores.csv
  experiment_history.json
  metrics_recomputed.json
  command_log.txt
```

I want every file in that bundle to have a recorded origin and checksum, with exact generation commands and package versions. I will keep the canary data synthetic and exclude patient identifiers and sensitive clinical sequences.

## How I check the arithmetic now

```bash
python3 scripts/check_statistics.py
```

When I recover the original score vectors, I will compare newly calculated metrics against the reported summary, documenting tolerances, ranking orientation, and tie handling. I will not claim successful replication merely because a script can reconstruct the already reported aggregate rates.

## How I publish the paper

I keep the LaTeX source and PDF together in the [paper directory](../paper/). My GitHub Actions workflow recompiles the manuscript and checks the model spelling and unfinished placeholders. That build verifies the document, not the scientific experiment.
