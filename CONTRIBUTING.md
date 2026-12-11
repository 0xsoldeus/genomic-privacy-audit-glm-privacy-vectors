# Contributing and correction policy

Contributions correcting statistical reasoning, equations, formatting, citations or provenance are welcome. This project is a documented **reported pilot**, not an independently verified complete implementation.

Before opening a change:

1. State whether your proposed claim comes from the supplied project log, independently reproduced evidence, standard mathematics, or published literature.
2. Do not add individual-identifiable genomic sequences, sensitive clinical material or unverifiable results.
3. Cite upstream Nemecek et al. and the original authors of any borrowed attacks, code or models.
4. For numeric revisions, include the integer numerator and denominator, rank direction, tie convention, confidence interval method, and the computation that produced the change.
5. Keep confirmatory analyses separate from exploratory or post-hoc interpretations.
6. Keep `paper/manuscript.tex` as the canonical source, and regenerate `paper/manuscript.pdf` through the manuscript workflow. Do not introduce unpublished results or additional manuscripts as if they were validated.

Open an issue documenting errors, then submit a focused pull request where possible. Git history preserves revisions; do not rewrite it to conceal analysis changes.
