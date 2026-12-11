# What went wrong while I built the pilot

I kept the engineering record because several mistakes changed the scientific interpretation, not just whether the code ran. These notes are based on the original `BUILD_LOG.md` and `PILOT_REPORT.md` from the research process. I still need the original scripts, raw scores and checkpoints to independently rerun the entire pipeline from this public repository.

## The computer I was working with

My reported workspace had **2 CPU cores, 3 GiB of RAM, no GPU**, Python 3.11.2, a network-mounted filesystem and TeX Live. SimpleDNALM training occupied about **2.3 GiB of resident memory**. I could not realistically train Evo 7B or multiple full reference models for LiRA in that environment.

I split the work into reading the original paper, assembling the manuscript, building a small pilot, scoring saved checkpoints and packaging the results. I only completed **one architecture, one synthetic dataset and one random seed**.

## Installing the ML stack

| What happened | What I found in the build log | How I addressed it |
|---|---|---|
| pip could not download wheels | The environment's default Aliyun mirror was unreachable. | I switched to official PyPI. |
| CUDA packages appeared on a CPU machine | The dependency resolver selected an unsuitable PyTorch installation route. | I installed a pinned CPU build first. |
| A dependency fell back to a source build | The install sequence and typing extensions were incompatible. | I installed compatible `typing_extensions` before the remaining stack. |
| PEFT failed to import | `ModuleNotFoundError: huggingface_hub.errors` appeared with PEFT 0.13.2 and Hub 0.19.4. | I moved Hub to 0.23.5. |
| A cleanup command killed its own shell | An overly broad `pkill` matched the invoking process. | I narrowed process matching and inspected PIDs before stopping jobs. |

Getting imports to work was only my first checkpoint. It did not establish that the privacy metrics were being computed correctly.

## Errors that could have changed the results

### I overflowed the position embeddings

My original decoding loop appended generated tokens after a fully padded input, exceeding the model's positional limit of 288. I changed the process to start from the actual, unpadded prefix and decode only while within the model context. I also had to handle the custom tokenizer returning a one-dimensional tensor where other code expected a batch dimension.

### A tiny bootstrap sample sometimes broke the interval calculation

Some resamples had no usable variance, so an empty set of valid correlations reached the percentile calculation. I added a guard so the script reports a missing or unstable interval rather than inventing one.

### I discovered a meaningless extraction-success condition

One early check called a canary successful if its rank was at most 100 even though the candidate pool contained only 50 entries. That condition could never distinguish success from failure. I replaced it with a valid top-k threshold and kept **candidate ranking** separate from **greedy exact recovery**.

My reported top-five-of-fifty success is **0.23**, whereas greedy exact-match recovery is **0.00**. I do not call the former successful verbatim extraction.

### Prefix scoring depends on model architecture

Position-based token slicing was not sound for every tokenizer, especially BPE. I adjusted the intended conditioning for autoregressive likelihoods, but I have not shown that causal prefix completion and bidirectional masked-token reconstruction are interchangeable. That comparability issue is still open for the larger study.

### I needed to fix the reference-sequence length

At first I compared short 64-nt canaries with 256-nt held-out examples. I introduced a length-matched reference and made a point of distinguishing it from the original unequal-length calculation.

### I flagged a canary bookkeeping problem

The original log reports **900 nominal canary insertions**, but only **609 flagged instances** and **84 of 100 canary identifiers** appeared in the flagged metadata. Repeated insertion apparently shifted saved indices. The log argues that sequence-string-based scoring was unaffected, but I will not call that independently confirmed until I examine the original records and test the upstream revision.

## Why I had to cut down the training run

The build log records **88 batches times 16 sequences times 288 positions**, or roughly **405,504 token positions**, per epoch. An epoch took about **751 seconds**, giving a descriptive throughput of approximately **540 token positions per second**.

My initial estimate for a fuller 512-position, 12-epoch run was around nine hours. The reduced cohort and dynamic padding made the pilot more feasible, but also made it less comparable to the published upstream training protocol.

The main run completed **two epochs** before an out-of-memory kill during an attempted third. Simultaneous compilation and scoring pushed the 3 GiB machine past its limit. I also found leftover `pdflatex` processes taking CPU time when the scorer appeared frozen.

After those failures, I stopped treating concurrent heavy tasks as safe. I ran the scoring after training and relied on saved checkpoints instead of assuming a process would survive.

Both early-stopping methods selected **epoch one**. I originally considered that a sensitivity comparison, but identical checkpoints cannot tell me what different stopping criteria would do if they selected different epochs. I corrected that interpretation.

## The screening-rule error I had to disclose

This was the most important analysis correction.

The first decision code required **both** perplexity and candidate extraction to increase monotonically with repetition. My reported perplexity means were **0.008, 0.012, 0.016 and 0.012**, so that condition was false. An automated verdict then contradicted the observed weak correlation, `rho = 0.100`, by presenting the disagreement hypothesis as unsupported.

I changed the screening logic to assess weak correlation alongside the monotonic extraction response, while describing the non-monotonic perplexity result separately. That was a **revision during analysis**, not an untouched preregistered rule. I will not erase that history or pretend that a heuristic threshold of `|rho| < 0.8` is a statistical proof of independence.

## The writing and LaTeX build was not smooth either

I ran into missing pandoc macros such as `\tightlist` and `\real{}`, table column mismatches, stale BibTeX files, duplicated section numbers, incorrect heading levels, bad math delimiters, misplaced table alignment commands, escaped backslashes corrupted by JavaScript strings, and a figure omitted during float splitting.

I fixed those by testing converted sections separately, normalizing headings, cleaning auxiliary files, handling TeX escaping explicitly and inspecting rendered pages. I also found that my packaging step could create nested duplicate folders unless the output directory was cleaned first.

A clean PDF build confirms that a document compiled. It does not independently validate a single biological or statistical claim.

## What I took away

I now treat semantic scoring checks as seriously as unit tests. I want every rank threshold to be smaller than its candidate pool, every numerator and denominator to be inspectable, and every early-stopping comparison to identify actual distinct checkpoints.

Before my next confirmatory run, I plan to freeze the decision rules, preserve the complete command and environment record, and release synthetic-only per-sequence scores with split identifiers and hashes. I still need to recover the original runtime artifacts, so I cannot claim that this documentation alone reproduces the neural-network training.

I indexed the individual errors in [my full 33-incident catalogue](10-full-failure-catalogue.md). I have not included fabricated raw data to fill any gap.
