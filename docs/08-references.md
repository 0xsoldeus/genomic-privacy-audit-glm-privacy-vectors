# Papers I relied on

I keep this bibliography beside the manuscript so readers can trace the models, attack definitions, and statistical tools I used. I have linked primary papers where possible. This is not yet a systematic prior-art review, and I will verify publication details before a formal submission.

1. **Nemecek, A., Li, W., Jiang, X., Vaidya, J., and Ayday, E. (2026).** *Quantifying Memorization and Privacy Risks in Genomic Language Models*. ACM BCB 2026. [arXiv:2603.08913](https://arxiv.org/abs/2603.08913). [Original GLM-Memorization code](https://github.com/ANCP2021/GLM-Memorization). I used this study and its implementation as the starting point for the model and multi-vector audit.
2. **Carlini, N., et al. (2019).** *The Secret Sharer: Evaluating and Testing Unintended Memorization in Neural Networks*. [arXiv:1802.08232](https://arxiv.org/abs/1802.08232). I drew on its established canary insertion and exposure concepts.
3. **Carlini, N., et al. (2022).** *Membership Inference Attacks From First Principles*. [arXiv:2112.03570](https://arxiv.org/abs/2112.03570). I cite the likelihood-ratio membership inference method but cannot confirm full LiRA was implemented in my pilot without the original reference-model artifacts.
4. **Fishman, V., et al. (2025).** *GENA-LM: A Family of Open-Source Foundational DNA Language Models for Long Sequences*. [DOI:10.1093/nar/gkae1310](https://doi.org/10.1093/nar/gkae1310). I proposed this model for a future long-context comparison. It was not part of my completed pilot.
5. **Humbert, M., et al. (2013).** *Addressing the Concerns of the Lacks Family: Quantification of Kin Genomic Privacy*. [DOI:10.1145/2508859.2516707](https://doi.org/10.1145/2508859.2516707). This helped motivate my concern about familial genomic privacy.
6. **Erlich, Y., and Narayanan, A. (2014).** *Routes for breaching and protecting genetic privacy*. [DOI:10.1038/nrg3723](https://doi.org/10.1038/nrg3723). I use it for background on genetic privacy and re-identification.
7. **Wilson, E. B. (1927).** *Probable inference, the law of succession, and statistical inference*. Journal of the American Statistical Association, 22(158), 209-212. I use the established Wilson score interval as a descriptive uncertainty calculation.
8. **Kendall, M. G. (1938).** *A New Measure of Rank Correlation*. Biometrika. I use established rank-correlation mathematics to plan the larger architecture comparison.

## Why I use the name FAR

I call my directed bottom-quartile to top-quartile overlap the *false-assurance rate* within this study. I do not mean that I have established the first use of that name or a completely new mathematical operation. I still need to check related work under terms such as cross-metric disagreement, conditional error, rank overlap, diagnostic agreement, and selective prediction before making a priority claim.

## My citation checks

I noticed mismatches between some BibTeX keys and publication years in an earlier long draft. I now prefer explicit paper titles and persistent identifiers so I can catch these errors more easily. I credit the GLM-Memorization authors for their models and source code, and the earlier attack researchers for their methods. I will not label those foundations as work I independently invented.
