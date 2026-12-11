# Engineering history, failures, fixes and limitations

**Source of record:** user-supplied `BUILD_LOG.md` (~959 lines), supported by `PILOT_REPORT.md`. This document is a structured engineering account rather than a claim that the author's current GitHub repo contains the original executable pilot. The source pilot scripts, checkpoint files, and raw observations were not supplied in this repository.

## 1. Hardware reconnaissance

The reported original workspace used **2 CPU cores, 3 GiB RAM, no GPU**, Python 3.11.2, network-mounted storage, and TeX Live. This is an extreme compute constraint for GLM training. The SimpleDNALM run consumed **about 2.3 GiB RSS**. EVO 7B and full multi-seed LiRA reference-model training could not be performed in that environment.

The work was deliberately divided into research planning, manuscript building, a small execution pilot, checkpoint scoring, and packaging. Importantly, the eventual pilot covered **one model × one synthetic dataset × one seed**, not the planned full study.

## 2. Dependency and environment failures

| Incident | Visible symptom | Root cause from log | Corrective action |
|---|---|---|---|
| Broken configured pip index | failed to resolve wheels | environment pointed to an unreachable package mirror | explicitly use official PyPI |
| PyTorch CUDA packages attempted on CPU machine | large CUDA downloads | dependency solver selected unsuitable build | install pinned CPU PyTorch first |
| Wheel/build dependency fallback | build frontend errors | incompatible package metadata/dependency ordering | install compatible typing extensions before the remaining stack |
| `peft` / Hugging Face Hub mismatch | `ModuleNotFoundError: huggingface_hub.errors` | PEFT 0.13.2 incompatible with older Hub 0.19.4 | upgrade Hub to 0.23.5 |
| process cleanup interrupted its own shell | command exited unexpectedly | broad `pkill` expression matched the caller | inspect PIDs; narrow matching |

These illustrate why version-pinning and a clean environment report are prerequisites to a reproducible experiment. The successful library import was an environment smoke test, **not** proof that the scientific pipeline was correct.

## 3. Measurement implementation errors and resolutions

1. **Position-embedding overflow.** Greedy decoding appended generated tokens after a maximum-length padded input. `position_embedding` was indexed beyond 288. Remedy: tokenize the real prefix without padding and only then incrementally decode within the context limit.
2. **Tokenizer tensor dimensionality.** The custom nucleotide tokenizer returned a one-dimensional tensor where the Hugging Face code path returned two dimensions. Remedy: normalize tensor rank before slicing.
3. **Bootstrap on a tiny sample.** Every bootstrap resample could have zero variance, leaving no valid correlations and causing an empty percentile calculation. Remedy: return an explicitly missing interval and disclose unstable inference.
4. **Trivial extraction success.** Early code declared `prefix_rank <= 100` successful with only 50 candidates, making all canaries succeed by definition. Remedy: use a valid threshold below candidate pool size and distinguish top-k ranking from true sequence reconstruction.
5. **Tokenizer-specific conditioning.** Initial position-based prefix masking failed for BPE tokenization. Proposed remedy: compare full-sequence and prefix log-probabilities for autoregressive likelihoods, while **not** assuming that equation has the same semantics for bidirectional masked encoders.
6. **Length mismatch.** The original score contrasted 64-nt canaries against 256-nt held-out sequences. A separate length-matched 64-nt reference was introduced; maintain both metrics and label which was used.
7. **Upstream canary flag bookkeeping.** The log reports 900 inserted instances, but 609 were correctly flagged and 84 of 100 unique identifiers appeared in flagged metadata, owing to insertion indices shifting as additional items were inserted. This requires a regression test and fixed metadata mapping before a large replication. The log argues text-based per-canary pilot scoring remained stable; that claim has **not** been reverified from the missing raw run.
8. **Top-k vs greedy extraction.** Reported 0.23 success means top-five ranking within 50 synthetic candidates; greedy exact-match success was 0.00. These cannot be conflated.

## 4. Actual compute and memory budget

The log recorded one training epoch of **88 batches × 16 sequences × 288 token positions ≈ 405,504 token positions** in about **751 seconds**. That gives approximately **540 token positions per second** (a descriptive ratio, not a hardware benchmark).

Reported rough planning estimates:
- Published-style cohort/512 max length: around nine hours for 12 epochs.
- Reduced cohort and 288 maximum length: around 1.9 hours for 12 epochs.
- Dynamic batch padding: reduced useless padding, but exact speed benefits vary by batch composition.

An interrupted training run reached partway through epoch 3 but died during concurrent compilation; **two epochs had completed**, and the two persisted best checkpoints both represented **epoch 1**.

### OOM and contention

Running a scorer or `pdflatex` concurrently with the ~2.3 GiB training job exhausted a 3 GiB machine; training was killed with no Python traceback. Later, stale `pdflatex` processes occupied CPU resources, making scoring appear hung. The response was to run only one heavy job at a time, inspect resident memory and orphan processes, and checkpoint independently of process lifetime.

The log states scoring took about 13 minutes for each checkpoint-selection label. Since both selected epoch 1, repeating scoring did **not** evaluate distinct trained models.

## 5. Faulty decision logic: a scientific, not merely software, failure

The first programmatic verdict required both perplexity *and* extraction means to increase strictly with repetition. Perplexity means were **0.008, 0.012, 0.016, 0.012**, so that conjunction returned false and generated a misleading statement that vectors moved together despite observed `rho=0.100`.

The code was revised to use the main weak-concordance gate and a monotonic extraction response, with a separate perplexity caveat. The screening rule **was revised during analysis**. It should **not** be described as strictly preregistered, immutable, or an unmodified original rule. The correlation threshold `|rho| < 0.8` is a coarse pilot screening heuristic, not a statistically significant test of independence.

The early-stopping comparison also initially implied a null sensitivity effect. In fact, both rules chose the **same epoch-1 checkpoint**; the contrast was **not identified**.

## 6. LaTeX and reporting failures

The log documents problems with missing pandoc macros (`tightlist`, `real`), table alignment, stale BibTeX auxiliary files, duplicated section numbering, inconsistent heading depth, malformed TeX escape sequences (backslashes consumed by JavaScript strings), misplaced alignment commands, floated figures split incorrectly, and nested output directories.

Corrections included isolated test conversion, safer string-escaping conventions, normalized section levels, bibliography rebuilds, figure-label checks, idempotent packaging, and PDF-render validation. These are **engineering corrections**, not independent evidence for the scientific claim.

## 7. Takeaways and reproducibility blockers

- Write a test that checks quartile orientation and denominator size before computing false-assurance rates.
- Validate the exposure metric separately from top-k and greedy decoding success.
- For monotonicity claims, publish actual tier means and within-tier bootstrap uncertainty.
- Freeze the final analysis plan *before* confirmatory runs; date and disclose post-hoc changes.
- Release de-identified/synthetic per-sequence scalar scores, train/validation/test split identifiers, exact random seeds, and package lockfile before asserting independent replication.
- Add tests for insertion-position drift, identical checkpoints, tokenizer shapes, and candidate pool bounds.

**Not recreated here:** the original live environment, the original full raw log, original execution scripts, per-canary observations, model weights, or full 5×5 results. Their absence is documented rather than filled in by synthetic data.
