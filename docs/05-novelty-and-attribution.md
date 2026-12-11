# What I contributed, and where I drew the line

I wanted this page because claiming too much would make the work harder to defend. I am interested in developing useful measurements, not pretending I invented established mathematics or another research group's code.

## My contribution

I started with a concrete problem: a model-level privacy summary hides which individual sequences each test flags. I set up a directed comparison between the low-risk quartile of one score and the high-risk quartile of another, applied that comparison to the reported synthetic pilot, and documented its baseline and limitations.

I call the project-specific measurement a **directed false-assurance rate (FAR)**. The formula is a conditional overlap of ranked sets. I have **not** completed a comprehensive prior-art search showing that this formulation was never used elsewhere. My contribution is the privacy-auditing application, paired reporting, and research question, not the invention of conditional probability.

## Four claims I will not make

| Tempting claim | What I can responsibly say |
|---|---|
| "I invented a completely new statistical law with FAR." | I defined and applied a directed quartile-disagreement measurement in this genomic-model auditing study. Its general mathematics is established. |
| "I invented the 25% baseline." | I derived the correct conditional expectation for independent quartile rankings in my analysis. The underlying probability result is elementary. |
| "I proved there are exactly two independent privacy mechanisms." | In one reported SimpleDNALM pilot, loss-related scores correlated strongly and candidate-extraction rankings much less strongly. I need broader experiments and verification before calling this a mechanism. |
| "I discovered a new five-model permutation theorem." | I checked that five untied ranks yield 5! = 120 possible permutations, with a conventional two-sided perfect-agreement floor of 2/120. That is standard combinatorics, and I used it as a design warning. |

The independent-ranking expectation matters because **24%** is close to **25%**. That makes this result compatible with random-rank overlap, not proof of independence. Likewise, my proposed **5% tolerance** is a possible operational requirement, not the mathematical independence baseline. I would need a carefully designed inferential test to make stronger claims.

I also cannot fairly say that "most researchers would guess 6.25%". I have no survey or evidence for that statement. The 6.25% value is the *joint* probability and 25% is the corresponding *conditional* probability.

## What I think is genuinely mine in this research record

1. **The question I chose.** I focused on disagreement at the same-sequence level, not only the maximum aggregate risk.
2. **My way of reporting it.** I paired directed quartile overlap with rank correlation and uncertainty instead of reducing everything to one number.
3. **My pilot interpretation.** I separated loss-related from candidate-ranking behavior as an observation worth testing, without treating a one-seed result as a universal discovery.
4. **My account of the errors.** I documented the revised screening decision, limited training schedule, top-k scoring bug, identical selected checkpoints, and missing artifacts.
5. **My next-stage design.** I described the checks required to repeat the experiment across architectures, biological datasets, and seeds.

These are contributions to a research investigation. Some are methodological choices and some are documented preliminary observations. I keep those categories separate.

## Work I relied on

I used **Nemecek, Li, Jiang, Vaidya, and Ayday's** published genomic privacy framework and their [GLM-Memorization code](https://github.com/ANCP2021/GLM-Memorization) as the baseline. I did not invent their SimpleDNALM architecture, their general multi-vector evaluation, or the original attack implementations.

I also relied on **Carlini and collaborators'** canary exposure and membership-inference literature. Spearman correlation, Kendall correlation, Wilson intervals, conditional probability, and exact permutations are established tools. I cite them as such.

I do not yet know whether a directed overlap with this name, or a close equivalent, appeared earlier in a different field. I would search for related terms in cross-metric disagreement and diagnostic assurance before claiming first publication of the idea.

## How I would describe this on a CV

> I developed and documented a pilot framework for comparing genomic language-model privacy audits, using directed quartile-disagreement analysis, rank correlations, and uncertainty checks on reported synthetic-canary measurements.

That sentence describes the work without claiming a completed five-model study or an independently verified model-training replication.

## Why I released it this way

I published this record because I wanted my reasoning, measurements, and failures to be inspectable. The Git history records the files I published at particular times. It does not establish exclusive ownership of a mathematical fact, prove I was first to use this idea, or replace peer review.

I have included the [pilot manuscript](../paper/manuscript.pdf) and the [reproducibility notes](07-reproducibility.md). I would rather defend a narrow, well-sourced contribution than a sweeping originality claim I cannot prove.
