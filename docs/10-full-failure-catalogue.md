# Full failure catalogue from the original build log

**Provenance:** this is a condensed extraction of the 33 numbered failures in the user-supplied `BUILD_LOG.md`, not a claim that these failures were reproduced here. The original log is not committed to this repository; exact stack traces should be checked against the privately retained source log before independently reproducing the pipeline.

| ID | Phase | Original observed problem | Cause / remedy recorded in source |
|---:|---|---|---|
| 1 | Environment | pip mirror unavailable; wheel resolution failed | default Aliyun mirror unreachable; override with official PyPI |
| 2 | Environment | CUDA packages downloaded on CPU host | dependency resolver selected unwanted torch wheel; pin CPU torch first |
| 3 | Environment | torch dependency/source-build fallback | incompatible typing-extensions/build metadata; preinstall compatible package |
| 4 | Environment | `huggingface_hub.errors` missing | PEFT 0.13.2 / Hub 0.19.4 mismatch; Hub 0.23.5 |
| 5 | Shell | process cleanup terminated invoking shell | overly broad `pkill` matched its own command; narrow process targeting |
| 6 | Pilot | position embedding IndexError | appended tokens to padded full-length input; unpadded incremental encoding |
| 7 | Pilot | too many indices for 1-D tensor | custom tokenizer returned 1-D; add batch dimension |
| 8 | Pilot | empty bootstrap percentile IndexError | all valid resamples rejected; guard and report missing CI |
| 9 | Pilot | extraction success incorrectly always 100% | allowed success top-k greater than candidate pool; constrain top-k |
| 10 | Pilot | tokenizer-specific conditional scoring | token-position slicing invalid for BPE; redesign conditional likelihood (scope architecture) |
| 11 | Compute | faithful protocol required approximately 9 hours | ~540 token positions/s and fixed padding; reduced pilot + dynamic padding |
| 12 | Runtime | training killed during third epoch | ~2.3 GiB resident memory and concurrent LaTeX; serialize heavy tasks |
| 13 | Runtime | checkpoint scorer killed | same tight memory budget; single heavy process |
| 14 | Runtime | scorer appeared frozen at low CPU use | orphaned `pdflatex` processes consuming CPU; remove orphans |
| 15 | LaTeX | `\tightlist` undefined | pandoc macro absent; define compatibility macro |
| 16 | LaTeX | `\real{}` undefined | pandoc table-width macro absent; load calc / define macro |
| 17 | LaTeX | extra alignment tab errors | wrong number of table columns; correct column specification |
| 18 | LaTeX | BibTeX could not resolve citations | stale empty auxiliary files; clean and rebuild |
| 19 | LaTeX | duplicate section numbering | source headings numbered manually and automatically; strip source prefixes |
| 20 | LaTeX | wrong subsection nesting | inconsistent Markdown heading levels; normalize |
| 21 | LaTeX | appendix label pointed to ambiguous section number | `\label` on starred section; change referencing strategy |
| 22 | LaTeX | unbalanced math in caption | malformed concatenation of TeX delimiters; rewrite caption |
| 23 | LaTeX | misplaced `\noalign` | insufficient row-ending backslashes; fix table generator |
| 24 | LaTeX | malformed `\toppl` command | unsafe string concatenation; correct token boundary |
| 25 | LaTeX | figure lost when splitting float blocks | paired arrays via `zip` misaligned; split by LaTeX labels |
| 26 | LaTeX | backslashes interpreted as JS escapes | `\rho`, `\times` and control-character corruption; safe raw handling |
| 27 | LaTeX | JS `not a function` parsing error | TeX backticks conflicted with template literal; placeholder approach |
| 28 | Analysis | verdict incorrectly said disagreement unsupported | conjunctive monotonicity demanded of both vectors despite weak ρ; revise/report criteria transparently |
| 29 | Analysis | two sensitivity rows misleadingly identical | validation and test methods chose same epoch-one checkpoint; cannot infer early-stopping effect |
| 30 | Analysis | `KeyError: ext_vs_mia` | correlation/FAR key naming inconsistent; correct map |
| 31 | Output | tier order 1×,10×,20×,5× | string lexical sort; sort tier numbers numerically |
| 32 | Packaging | nested `sections/sections/` directories | non-idempotent copying; clean destination first |
| 33 | Documentation | pandoc PDF template failures | absent packages/macros and column specification problems; custom template |

## Cross-cutting lessons

**Correct computation is not enough.** Failures 9 and 28 gave plausible-looking yet objectively wrong *scientific* answers. A successful run therefore requires semantic checks on scoring definitions, denominators, upper/lower rank orientation, and decision rules, not only import/unit tests.

**A successful pipeline does not imply reproducible science.** The original scripts, synthetic sample identifiers, score vectors, training checkpoints, random seeds and full environment lockfile are not in this repository. The arithmetic checker verifies aggregate mathematics only.

**Do not conceal protocol deviations.** The pilot changed learning rate, sample size, candidate count, training duration and scoring implementation. All should remain visible in any public results discussion.

**Do not assume prior-work defects are established.** The insertion-index bookkeeping finding was reported from a local inspection of upstream code; a fixed, isolated regression test against an immutable upstream revision is still needed before calling it a confirmed upstream bug.

See [engineering postmortem](04-engineering-postmortem.md) and [pilot measurement ledger](03-pilot-and-measurements.md).
