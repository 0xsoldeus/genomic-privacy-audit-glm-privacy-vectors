# Complete 33-incident failure catalogue

This is a concise traceability index derived from the supplied **BUILD_LOG.md**'s 33-item consolidated catalogue. The detailed root-cause narrative is in [04-engineering-postmortem.md](04-engineering-postmortem.md). Events are the **previous reported run**, not new reproductions in this repository.

| # | Stage | Reported issue | Outcome / qualification |
|---:|---|---|---|
| 1 | Environment | Default pip mirror unreachable | Override index with official PyPI |
| 2 | Environment | CUDA wheels downloaded on CPU-only host | Install CPU PyTorch explicitly first |
| 3 | Environment | Torch dependency source-build fallback | Compatible `typing_extensions` installed before ML stack |
| 4 | Environment | PEFT/Hugging Face Hub incompatibility | Upgrade Hub to compatible version |
| 5 | Shell | Broad `pkill` killed parent shell | Narrow process matching |
| 6 | Pilot | Position embedding out-of-range during decoding | Trim padded tokens before appending |
| 7 | Pilot | 1D token IDs indexed as 2D tensor | Normalize dimensions |
| 8 | Pilot | Bootstrap resamples all constant | Handle empty valid-resample distribution |
| 9 | Pilot | Every canary passed extraction top-k | Threshold exceeded candidate pool; corrected |
| 10 | Pilot | Prefix conditioning assumed a token layout | Revise conditioning; architecture differences still need validation |
| 11 | Compute | Reference schedule estimated ~9 h | Reduce cohort, max length and padding |
| 12 | Runtime | Model training OOM-killed | Serialize resource-heavy processes; only 2 epochs finished |
| 13 | Runtime | Scoring OOM-killed | Run scoring after training |
| 14 | Runtime | Orphan `pdflatex` starved scorer of CPU | Inspect and terminate orphans |
| 15 | LaTeX | `\tightlist` undefined | Add pandoc compatibility macro |
| 16 | LaTeX | `\real{}` undefined | Add required calc/real compatibility definition |
| 17 | LaTeX | Table alignment extra-tab errors | Correct column specification |
| 18 | LaTeX | Bibliography found no citations | Clean stale auxiliary files and rebuild |
| 19 | LaTeX | Double-printed section numbering | Strip manual numeric prefixes |
| 20 | LaTeX | Incorrect 5.0.1 subsection numbering | Normalize Markdown heading levels |
| 21 | LaTeX | Appendix label resolved incorrectly | Repair starred-section reference handling |
| 22 | LaTeX | Unbalanced math caption | Correct delimiters and braces |
| 23 | LaTeX | `Misplaced \noalign` | Fix table row terminators |
| 24 | LaTeX | Accidental `\toppl` command | Repair string concatenation |
| 25 | LaTeX | Figure split omitted a float | Identify float groups by labels |
| 26 | LaTeX | Escaped characters corrupted math macros | Use safe text construction and normalization |
| 27 | LaTeX | Backtick quotations terminated JS template | Use placeholders for literal quotes |
| 28 | Analysis | Verdict incorrectly said orthogonality unsupported | Separate correlation and monotonicity gates; acknowledge changed screening rule |
| 29 | Analysis | Two early-stopping rows looked independent | Disclose identical epoch-one checkpoint |
| 30 | Analysis | `KeyError: ext_vs_mia` | Normalize FAR vs correlation key names |
| 31 | Output | Tiers sorted lexicographically | Sort tiers by integer repetition |
| 32 | Packaging | Nested duplicate source directories | Clean output before copying; make packaging idempotent |
| 33 | Docs | Pandoc PDF template/geometry and columns failed | Custom compatible template / engine |

## Additional upstream finding: canary flag drift

The log separately documents a possible upstream metadata bug: repeated insertions shift saved positions. The report says 900 instances were inserted, but 609 were flagged and only 84 of 100 IDs were found in flagged metadata. This is **not** one of the 33 numbered failures above and must not be presented as independently retested here.

## Research-integrity implications

The most consequential incidents are **#9** (a trivially passing success criterion), **#28** (a faulty scientific verdict), **#29** (a misleading apparent sensitivity comparison), and the **unresolved raw-data reproducibility gap**. Fixing code exceptions is necessary but does not establish that the pilot measurements are scientifically validated.

The reported final manuscript compiler log was clean, but that is not evidence that the full experiment matrix was executed. Consult the [original pilot ledger](03-pilot-and-measurements.md), [mathematics](02-mathematics.md), and [validation plan](06-validation-roadmap.md).
