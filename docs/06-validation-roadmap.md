# What I need to test next

I have one reported synthetic pilot. I do not yet have a completed comparison across five architectures or an independently reproduced set of raw canary scores. This is my plan to get from preliminary measurements to a defensible larger study.

## First, I need the original evidence

1. I need the original `run_pilot.py`, `score_checkpoints.py`, `args.json`, checkpoint hashes or weights, split IDs, training history, and a 100-row per-canary score table. I do not have those artifacts in this repository.
2. I will check that the canaries are unique, with exactly 25 in each 1x, 5x, 10x, and 20x tier, and that training, validation, and test splits do not leak across one another.
3. I will recompute all ranks, pairwise correlations, and six directed quartile intersections using a declared score direction and a stated tie policy.
4. I will inspect the membership attack implementation before claiming a full reference-model LiRA reproduction.
5. I will verify that my 23% candidate-ranking success means top-five within 50 candidates, not actual greedy exact-match extraction.
6. I will put the raw-derived arithmetic tests in CI once I have the data.

## Then, I will freeze the analysis

My primary sequence-level quantity is the fraction of the bottom quartile under one score that lands in the top quartile under another. I will define a unique canary as the observation, rather than counting each inserted copy as independent.

I will use two separate benchmarks:

- **Random-rank benchmark:** for 100 sequences with fixed quartiles of 25, the intersection count follows `K ~ Hypergeometric(100, 25, 25)`, with expected FAR 0.25.
- **Operational tolerance:** I may separately choose 0.05 as the maximum disagreement I would tolerate under a proposed auditing policy. That is a design threshold, not the independence null.

I will publish the rank-tie convention, quartile algorithm, sample sizes, hypothesis, bootstrap unit, and multiple-comparison family before the confirmatory runs. Three scores give six directed comparisons and three unordered correlations. If I add a fourth validated vector, that becomes twelve directed comparisons and six unordered correlations. I will decide how to control multiplicity before looking at final outcomes.

## I need stronger training comparisons

I plan to run at least three genuinely independent seeds, reserve a validation-only checkpoint selection split, and keep test data untouched until final evaluation. I also need a longer and more comparable training schedule because my pilot used a learning rate of 0.001 versus approximately 0.00002 in the upstream protocol.

I will not treat several datasets evaluated on the same five architectures as independent new architectures. If I combine dataset-level estimates, my inferential method must reflect repeated measures. More bootstrap samples cannot create more independent models.

I also need to check whether a new variant-completion probe measures memorization rather than simply exploiting biological conservation or population allele frequencies.

## The wider comparison I originally planned

| Model | Synthetic | E. coli | Yeast | GUE | Human regulatory |
|---|---|---|---|---|---|
| SimpleDNALM | Pilot reported | Planned | Planned | Planned | Context-limited |
| DNABERT-2 | Planned | Planned | Planned | Planned | Feasibility check |
| HyenaDNA | Planned | Planned | Planned | Planned | Feasibility check |
| Evo with LoRA | Planned | Planned | Planned | Planned | Compute-dependent |
| GENA-LM | Planned | Planned | Planned | Planned | Main proposed extension |

I have not executed these 25 combinations. Some may need to be excluded or evaluated with architecture-specific diagnostics because causal prefix decoding and bidirectional masked-token reconstruction are not directly the same test.

## What I will do if my hypothesis fails

I do not want to build a paper that can only succeed if the result goes in one direction.

- If I cannot recover the raw scores, I will keep this as a documented *reported pilot*, not a verified benchmark.
- If the weak perplexity/extraction relationship reproduces, I will test it on more seeds and architectures before treating it as general.
- If it disappears with better training, I will report the negative result.
- If variant completion mostly reflects conserved motifs, I will move it to a control instead of presenting it as a privacy attack.
- If the metrics cannot be defined comparably across architectures, I will report architecture-specific results instead of forcing a pooled number.
- If the larger study finds agreement rather than disagreement, I will report the conditions under which agreement holds.

## How I want to release the next stage

I intend to release synthetic-only raw scores, code, hashes, and enough execution information for someone else to recompute the findings. I will disclose departures from my analysis plan, record compute constraints and failed attempts, and seek independent replication before making stronger claims. My exploratory pilot manuscript is already in [paper/manuscript.pdf](../paper/manuscript.pdf).
