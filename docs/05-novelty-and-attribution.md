# What is contributed, what is standard, and what remains unproven

## Evaluation of the four “inventions” attributed by another AI

| AI's claim | Defensible assessment | Safer attribution |
|---|---|---|
| Directed FAR is a wholly new metric invented here | **Unverified novelty.** The formula is a simple conditional overlap of two ranked sets. Similar conditional miss/discordance measures could exist across ML evaluation and auditing; a comprehensive priority search has not been completed. | “Defined and applied a directed quartile-disagreement statistic to genomic-model audit scores.” |
| 25% independent-rank expectation invented here | **False as a priority claim.** This follows directly from elementary conditional probability and independence; its application is useful, but the theorem is not new. | “Made the independent-rank 25% baseline explicit to calibrate the disagreement statistic.” |
| Loss versus generation partition proven universally | **Overclaim.** A single synthetic pilot showed ρ(ppl, mia)=0.975 and ρ(ppl, ext)=0.100, but a strong association is not identity. MIA may be computed from related loss features. Extraction differs by candidate pool and ranking mechanism. | “Observed exploratory clustering of loss-related signals and candidate-extraction scores in one synthetic SimpleDNALM pilot.” |
| Exact permutation minimum with 5 models invented here | **False as a priority claim.** Five distinct objects have 5! = 120 permutations: ordinary combinatorics. For an untied perfect agreement statistic with symmetric tails, the smallest attainable conventional two-sided p-value under that permutation null is 2/120=0.0167. Tail definition and the statistic matter. | “Flagged discreteness and low resolution of five-model rank permutations as a design limitation.” |

The statement “most ML researchers would guess 6.25%” has no supporting evidence. **6.25% is the joint event probability, not the conditional probability.** Neither it nor the 25% conditional result makes the pilot's 24% rate proof of independence.

A more subtle issue: **24% disagreement under random ranks is expected to be around 25%**. One cannot use this observation alone to claim single-vector audits are unusually unreliable versus a null with no informative relationship. A 5% *tolerance threshold* must be described as a policy/design judgment, not a calibrated statistical-null threshold. Under an exact binomial test with n=25 and null p=0.05, observing six or more discordances is a small upper-tail probability; but selection of quartiles from the same 100 sequences and several vector comparisons requires careful dependence-aware inference and multiplicity control.

## Creditable project contributions

1. A defensible **problem formulation** that asks whether privacy measurements agree on individual sequences, rather than only aggregating each model's worst metric.
2. A **directed bottom-to-top quartile statistic** and baseline/uncertainty reporting protocol for cross-vector comparisons, offered as a project-specific operationalization rather than a priority claim.
3. A **measured exploratory example** with 100 synthetic canaries and three score types that can guide a larger study.
4. An **audit of experimental validity** including full disclosure of a changed screening rule, insufficient training, a candidate-ranking/exact-reconstruction distinction, and build failures.
5. A **prospective multi-model study design**, which is not yet an executed result.

## Essential prior-art credit

- **Nemecek, Li, Jiang, Vaidya and Ayday (2026)**: original GLM memorization study, models, multi-vector motivation and released implementation. Cite upstream directly; this project is a derivative research extension, not an independent reimplementation of their full framework.
- **Carlini et al.**: exposure, canaries and likelihood-ratio attack literature.
- **Spearman / Kendall / Wilson / exact permutation mathematics**: standard statistical tools, not inventions of this project.
- **Conditional probability and combinatorics**: standard mathematics.
- **The model architecture SimpleDNALM and synthetic genomics setup**: upstream attribution required.

No source here establishes who first proposed conditional cross-audit discrepancy in all fields. The use of the word **novel** should be limited to a carefully verified configuration or empirical contribution after broader literature screening.

## Suggested CV description

> **Developed a documented pilot framework for cross-vector privacy auditing of genomic language models, applying directed quartile-disagreement analysis, Spearman correlations and uncertainty checks to synthetic-canary memorization measurements while auditing reproduction and scoring limitations.**

Avoid “invented fundamental statistics,” “proved auditing redundancy,” “established clinical safety,” or “demonstrated five-model architecture causality.”

## Responsible release and attribution

A public Git commit creates a timestamped provenance record for the documentation but is **not** a patent filing, copyright registration, scientific proof of invention priority, or peer-review validation. Copyright in prose/code and priority for ideas are different concepts. Preserve upstream citations, the current limitations, and manuscript-free repository scope.
