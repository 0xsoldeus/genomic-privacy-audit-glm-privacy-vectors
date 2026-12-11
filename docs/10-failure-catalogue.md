# The 33 build failures I recorded

I keep this short index beside [my engineering postmortem](04-engineering-postmortem.md). I reconstructed the incidents from the original `BUILD_LOG.md`. These are problems reported during the earlier build, **not new errors I independently reproduced from this GitHub repository**.

| # | Stage | What I ran into | What I changed or still need to check |
|---:|---|---|---|
| 1 | Environment | My default pip mirror could not be reached | I switched to official PyPI. |
| 2 | Environment | CUDA wheels appeared on a CPU-only host | I installed a pinned CPU PyTorch build first. |
| 3 | Environment | A Torch dependency fell back to a source build | I installed compatible `typing_extensions` before the ML stack. |
| 4 | Environment | PEFT could not import Hugging Face Hub | I upgraded Hub to the compatible release. |
| 5 | Shell | A broad `pkill` stopped its parent shell | I narrowed process matching. |
| 6 | Pilot | Position embeddings went out of range during decoding | I trimmed padding before generating tokens. |
| 7 | Pilot | One-dimensional token IDs were indexed as a matrix | I normalized tensor dimensions. |
| 8 | Pilot | Constant bootstrap samples left no valid correlations | I added an explicit missing-interval path. |
| 9 | Pilot | Every canary appeared to pass the top-k extraction test | I corrected a threshold that exceeded the candidate pool. |
| 10 | Pilot | Prefix scoring assumed one token layout | I revised the conditioning logic; architecture comparability still needs validation. |
| 11 | Compute | The reference-style training schedule was too expensive on CPU | I reduced the cohort and max length and used dynamic padding. |
| 12 | Runtime | Training was killed by exhausted memory | I separated heavy jobs; only two epochs completed. |
| 13 | Runtime | Scoring also ran out of memory | I ran scoring after training rather than concurrently. |
| 14 | Runtime | Orphaned `pdflatex` processes starved scoring of CPU | I inspected and stopped the orphaned processes. |
| 15 | LaTeX | `\tightlist` was undefined | I added a pandoc compatibility macro. |
| 16 | LaTeX | `\real{}` was undefined | I added the missing calculation compatibility definition. |
| 17 | LaTeX | A table produced an extra alignment tab error | I corrected the column specification. |
| 18 | LaTeX | BibTeX could not find citations | I cleaned stale auxiliary files before rebuilding. |
| 19 | LaTeX | Section numbers appeared twice | I stripped manual numeric prefixes. |
| 20 | LaTeX | Subsection nesting produced a wrong 5.0.1 number | I normalized the Markdown heading levels. |
| 21 | LaTeX | An appendix label resolved incorrectly | I repaired its starred-section references. |
| 22 | LaTeX | A caption had unbalanced math | I corrected the delimiters and braces. |
| 23 | LaTeX | I hit `Misplaced \noalign` | I fixed the table row endings. |
| 24 | LaTeX | String handling created a `\toppl` command | I corrected the token boundary. |
| 25 | LaTeX | One float disappeared during figure splitting | I grouped figures by labels rather than relying on array order. |
| 26 | LaTeX | Escaped characters corrupted math macros | I revised text construction to protect backslashes. |
| 27 | LaTeX | Backtick quotation broke JavaScript templating | I used placeholders for literal TeX quotation marks. |
| 28 | Analysis | My screening verdict contradicted the reported weak correlation | I separated correlation and monotonicity checks and documented that I changed the screening rule. |
| 29 | Analysis | My early-stopping comparison looked like two independent results | I disclosed that both labels selected the same epoch-one checkpoint. |
| 30 | Analysis | The scorer raised `KeyError: ext_vs_mia` | I made FAR and correlation keys consistent. |
| 31 | Output | Repetition tiers sorted as strings | I sorted them numerically. |
| 32 | Packaging | Output folders were duplicated | I cleaned the destination before rebuilding the package. |
| 33 | Documentation | Pandoc PDF templates and geometry caused errors | I switched to a compatible custom template. |

## The separate canary flag issue I noticed

My log also describes a suspected upstream insertion-index issue. It reports 900 inserted instances but only 609 flagged records, with 84 of 100 canary IDs appearing in flagged metadata. I have **not** reproduced this finding against a pinned upstream revision from this public repo, so I treat it as a regression-test target rather than an established upstream defect.

## Which errors worried me most

I am particularly concerned about **#9**, because a meaningless success criterion can make a failed attack appear perfect; **#28**, because the screening code returned the wrong scientific interpretation; and **#29**, because two labels were presenting the same trained checkpoint. I also have not recovered the raw score vectors.

I documented the fixes and remaining uncertainty in [my postmortem](04-engineering-postmortem.md). A clean PDF build does not mean I finished the planned five-model experiment.
