# My complete build-failure notebook

I compiled this longer record from the 33 numbered failures in the original `BUILD_LOG.md`. It helps me understand not just what failed, but which fixes changed the research itself. I have not rerun all 33 incidents in this GitHub repository, and I do not have the original execution scripts or complete stack traces committed here.

| # | Where I was | What went wrong | How I dealt with it or what remains |
|---:|---|---|---|
| 1 | Environment | The configured pip mirror reset connections and failed to resolve wheels. | I switched from the unreachable mirror to official PyPI. |
| 2 | Environment | A CPU-only machine started downloading CUDA dependencies. | I installed a pinned CPU PyTorch wheel before the remaining packages. |
| 3 | Environment | A dependency fell back to an unsuccessful source build. | I adjusted package ordering and installed compatible typing extensions. |
| 4 | Environment | PEFT raised `ModuleNotFoundError: huggingface_hub.errors`. | I upgraded Hugging Face Hub from 0.19.4 to 0.23.5 alongside PEFT 0.13.2. |
| 5 | Shell | A broad cleanup command matched the shell that invoked it. | I switched to narrower process matching and inspected PIDs. |
| 6 | Pilot | Token generation exceeded the position embedding limit. | I stopped appending after fully padded input and decoded from the unpadded prefix. |
| 7 | Pilot | My custom tokenizer gave a 1D tensor where slicing expected 2D. | I added the missing batch dimension. |
| 8 | Pilot | Every bootstrap resample in a small test could be constant. | I guarded the empty valid-correlation set rather than computing a fake interval. |
| 9 | Pilot | The extraction top-k check was always true because the threshold exceeded the candidate count. | I constrained k and separated candidate-ranking success from exact sequence generation. |
| 10 | Pilot | The prefix-conditioning code assumed token positions that did not transfer cleanly to BPE. | I revised causal conditional scoring. I still need a valid design for masked encoders. |
| 11 | Compute | My first faithful training estimate was about nine hours on CPU. | I reduced the pilot cohort and length and used dynamic padding, with the loss of upstream comparability disclosed. |
| 12 | Runtime | Training exhausted memory during the third epoch. | I serialized CPU-heavy jobs. Two epochs had completed; the saved selection was epoch one. |
| 13 | Runtime | Running a scorer alongside training also exhausted memory. | I stopped parallel scoring on the 3 GiB machine. |
| 14 | Runtime | Scoring appeared stalled while orphaned `pdflatex` processes held CPU time. | I inspected and cleared those processes. |
| 15 | LaTeX | Pandoc output used an undefined `\tightlist`. | I added a compatibility macro. |
| 16 | LaTeX | Pandoc output used an undefined `\real{}`. | I added the required calculation macro or package definition. |
| 17 | LaTeX | My generated table declared too few or mismatched columns. | I corrected the alignment specification. |
| 18 | LaTeX | Citations did not resolve after a stale BibTeX build. | I deleted temporary files and rebuilt in the proper sequence. |
| 19 | LaTeX | Sections had both manual and automatic numbers. | I stripped manual prefixes. |
| 20 | LaTeX | A heading conversion led to incorrect nested numbering. | I normalized Markdown levels. |
| 21 | LaTeX | A label on a starred appendix section pointed to the wrong location. | I changed the reference handling. |
| 22 | LaTeX | A figure caption contained unbalanced math delimiters. | I rebuilt the caption. |
| 23 | LaTeX | A generated table hit `Misplaced \noalign`. | I repaired row terminators. |
| 24 | LaTeX | String concatenation produced the accidental command `\toppl`. | I corrected the spacing and token boundary. |
| 25 | LaTeX | A float disappeared when I paired arrays during figure splitting. | I matched floats using their labels. |
| 26 | LaTeX | JavaScript escaping consumed backslashes in `\rho` and `\times`. | I protected LaTeX strings and scanned generated output for control characters. |
| 27 | LaTeX | Backticks in TeX text terminated a JavaScript template literal. | I used temporary placeholders for quotations. |
| 28 | Analysis | My screening verdict required both scores to increase monotonically and contradicted the low observed correlation. | I revised the screening heuristic and disclosed that the rule changed during analysis. |
| 29 | Analysis | Two early-stopping results looked like a meaningful comparison. | I recorded that both methods chose exactly the same epoch-one checkpoint. |
| 30 | Analysis | A metric lookup raised `KeyError: ext_vs_mia`. | I normalized the key names. |
| 31 | Output | The repetition tiers appeared in lexical order, such as 1x, 10x, 20x, 5x. | I sorted by numerical repetition count. |
| 32 | Packaging | Repeated packaging produced nested `sections/sections/` folders. | I cleared the output destination before copying. |
| 33 | Documentation | Pandoc PDF creation failed under template, geometry, and column conventions. | I built with a compatible custom template. |

## The problems I care about most

**A running program can still give me the wrong scientific answer.** Errors 9 and 28 were more serious than a typical crash because their outputs looked like conclusions. I now want tests for the meaning of every ranking direction, threshold, numerator, denominator, and decision rule, not just tests that the code imports and executes.

**I need the original data to claim reproduction.** This public repository does not yet contain my raw synthetic canary identifiers, score vectors, model weights, checkpoint hashes, or full environment lockfile. The arithmetic checker verifies the integer summary calculations; it does not rerun training or recompute the original correlations.

**I changed the protocol under resource constraints.** I used a smaller dataset, a different learning rate, fewer epochs, and a smaller extraction candidate set. I must keep those departures visible instead of presenting the run as a direct full-scale replication.

**I do not consider the upstream canary insertion issue closed.** My log reports shifting insertion indices and inconsistent flag metadata. Before calling it an upstream software bug, I want a regression test using a fixed upstream commit.

For the broader account of what I tried and learned, see [my engineering postmortem](04-engineering-postmortem.md). For the recorded metrics, see [my pilot ledger](03-pilot-and-measurements.md).
