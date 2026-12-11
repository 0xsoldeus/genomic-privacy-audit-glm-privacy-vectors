# References, baseline methods, and citation policy

This bibliography gives official source links where available. It is **not** a completed systematic novelty review; titles, author attribution and source dates should be checked before journal submission.

1. **Nemecek, A., Li, W., Jiang, X., Vaidya, J., and Ayday, E. (2026).** *Quantifying Memorization and Privacy Risks in Genomic Language Models*. ACM BCB 2026; preprint [arXiv:2603.08913](https://arxiv.org/abs/2603.08913); [upstream code](https://github.com/ANCP2021/GLM-Memorization). **Source of model stack, training baseline, canary pipeline and original multi-vector audit.**
2. **Carlini, N., et al. (2019).** *The Secret Sharer: Evaluating and Testing Unintended Memorization in Neural Networks*. [arXiv:1802.08232](https://arxiv.org/abs/1802.08232). **Canary insertion and exposure concepts.**
3. **Carlini, N., et al. (2022).** *Membership Inference Attacks From First Principles*. [arXiv:2112.03570](https://arxiv.org/abs/2112.03570). **Likelihood-ratio MIA (LiRA); do not treat a simple loss-based proxy as equivalent without inspecting the implementation.**
4. **Fishman, V., et al. (2025).** *GENA-LM: A Family of Open-Source Foundational DNA Language Models for Long Sequences*. [DOI:10.1093/nar/gkae1310](https://doi.org/10.1093/nar/gkae1310). **Planned long-context model context, not tested in this pilot.**
5. **Humbert, M., et al. (2013).** *Addressing the Concerns of the Lacks Family: Quantification of Kin Genomic Privacy*. [DOI:10.1145/2508859.2516707](https://doi.org/10.1145/2508859.2516707). **Heritable and familial genomic privacy stakes.**
6. **Erlich, Y., and Narayanan, A. (2014).** *Routes for breaching and protecting genetic privacy*. [DOI:10.1038/nrg3723](https://doi.org/10.1038/nrg3723). **Genomic privacy and re-identification context.**
7. **Wilson, E. B. (1927).** *Probable inference, the law of succession, and statistical inference*. Journal of the American Statistical Association 22(158), 209–212. **Classical score interval construction; not invented here.**
8. **Kendall, M. G. (1938).** *A New Measure of Rank Correlation*. Biometrika. **Standard rank concordance metric.**

## Terminology

The phrase “False-Assurance Rate” is the project's **operational name** for a directed bottom-quartile/high-quartile conditional discordance measure, not a verified claim of first-ever naming or invention. Search for prior work under **cross-metric disagreement, conditional error, discordant decisions, false reassurance, diagnostic agreement, rank overlap and selective prediction** before presenting a novelty claim.

## Bibliographic cautions

Some references in the original long draft had mismatched BibTeX keys and publication years. This list prefers explicit titles and identifiers. Confirm them from the actual papers before producing a publication-grade reference list. The 2026 paper and software are by the listed upstream authors; this repository must not relabel their outputs as original work.
