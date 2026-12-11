# How I handle corrections and contributions

I welcome corrections to the mathematics, citations, reported measurements, reproducibility instructions, and code. I want this to be a useful research record, not a polished-looking collection of unsupported claims.

If you spot a problem, please open an issue and explain what you checked. For numerical corrections, I ask that you include the original count and denominator, score orientation, tie handling, interval method, and a reproducible calculation. If a claim comes from an external paper or the upstream implementation, please cite it.

I keep exploratory interpretations separate from confirmatory results. I have only a reported single-model synthetic pilot at this stage, and the public repository does not yet contain the raw per-canary scores or trained checkpoints.

I will not merge patient-identifying sequence data or fabricated results. I also want to preserve proper credit to Nemecek et al. for the underlying GLM implementation and to the earlier authors of the attack methods.

I maintain the paper from [`paper/manuscript.tex`](paper/manuscript.tex). My GitHub Actions workflow recompiles [`paper/manuscript.pdf`](paper/manuscript.pdf) when the source changes. Please edit the source rather than manually replacing the compiled PDF.

I prefer focused changes and a clear explanation of what was corrected. I keep the revision history visible so a later reader can see where the analysis changed.
