# Do Genomic Privacy Audits Agree?

**My research notes on cross-vector disagreement in genomic language models**

Swarnava Mazumder | Independent Researcher | December 2026

[Read my manuscript (PDF)](paper/manuscript.pdf) | [LaTeX source](paper/manuscript.tex) | [My calculations](docs/02-mathematics.md) | [What went wrong during the build](docs/04-engineering-postmortem.md)

## Why I started this

I kept coming back to a question I couldn't answer from a model's overall privacy score: **are the different attacks finding the same vulnerable DNA sequences?**

A genomic language model can look relatively safe under a loss-based test and still rank a particular training sequence highly in a candidate-extraction test. Taking the maximum of several model-level scores is useful for raising an alarm, but it doesn't tell me whether the individual sequences behind those alarms are the same.

That distinction matters to me because genomic information is persistent and can reveal something about relatives as well as individuals. I wanted to examine the disagreement itself, not just compare three numbers at the end of an experiment.

I built this study on the published work and open-source implementation of [Nemecek et al.](https://github.com/ANCP2021/GLM-Memorization). I did **not** develop their model architectures or the original privacy attacks. My extension focuses on comparing matched sequences across audit scores, defining a directed disagreement measurement, and recording where my interpretation could fail.

## The question I tested

Suppose I call a sequence low risk under one audit. What fraction of those same sequences would another audit place in its highest-risk quartile?

I describe that as a **directed false-assurance rate (FAR)**, although the name needs a qualification: I am measuring disagreement between *relative risk rankings*, not a clinically validated probability of actual genetic disclosure.

For a low-risk quartile under score `u` and a high-risk quartile under score `v`, I use:

```text
F(u -> v) = |low_quartile(u) intersect high_quartile(v)| / |low_quartile(u)|
```

The order matters. In my reported pilot, perplexity to extraction is 3/25 = **0.12**, while extraction to perplexity is 6/25 = **0.24**.

I also worked through the baseline that is easy to misread. For independent random rankings, the expected *conditional* rate is **0.25**. The **0.0625** figure is the joint probability, not the conditional rate. This is ordinary conditional probability applied to my measurement, not a new theorem.

## What I have evidence for

I have a reported pilot on a **12.9-million-parameter SimpleDNALM**, using one synthetic DNA dataset, one random seed (42), and 100 distinct canaries inserted at four repetition levels. I worked from the pilot output and engineering log produced during the research workflow. I have not yet independently recovered and rerun its per-sequence data or model checkpoints.

| Measurement | Reported pilot result |
|---|---:|
| Spearman correlation: perplexity vs candidate extraction | 0.100 |
| Reported 95% interval for that correlation | [-0.098, 0.287] |
| Perplexity vs membership-related score | 0.975 |
| Candidate extraction vs membership-related score | 0.154 |
| Perplexity to extraction, directed FAR | 0.12 |
| Extraction to perplexity, directed FAR | 0.24 |
| Reported membership AUC | 0.814 |
| Candidate ranking, top 5 of 50 | 0.23 |
| Greedy exact sequence reconstruction | 0.00 |

The candidate-ranking result is **not** the same as extracting a DNA sequence verbatim. The membership result is also not yet an independently verified full LiRA replication.

I originally planned a five-model, five-dataset comparison. **I have not run that full matrix.** The pilot completed two training epochs, and the scored checkpoints both refer to epoch one. I am keeping those constraints visible because they affect how much I can conclude.

## What I learned

The strongest pattern in this pilot is that perplexity and the membership-related score track each other closely, while candidate-extraction rankings track them much less closely. I think that is worth investigating across other architectures, but I do **not** think one small experiment proves these are universally separate attack mechanisms.

The 24% directed rate is close to the 25% independence benchmark. I cannot call that proof of independence. I can say it gives me a concrete way to ask where one audit's low-risk ranking conflicts with another audit's high-risk ranking.

I also learned how easily the experiment itself can mislead me. The build encountered dependency conflicts, memory exhaustion, a faulty top-k success condition, a changed screening rule, and two supposed early-stopping comparisons that actually selected the same checkpoint. I kept the failure record because it is part of the research, not an embarrassment to erase.

## Read the work

| File | What I put there |
|---|---|
| [The problem](docs/01-problem-and-motivation.md) | My motivation, research questions, and what I actually answered |
| [Calculations](docs/02-mathematics.md) | Quartile formula, 25% baseline, uncertainty, and rank statistics |
| [Pilot measurements](docs/03-pilot-and-measurements.md) | Configuration, reported observations, extraction semantics, and caveats |
| [Engineering notes](docs/04-engineering-postmortem.md) | My account of the build, crashes, debugging, and interpretation mistakes |
| [Originality and credit](docs/05-novelty-and-attribution.md) | What I contributed and what I borrowed |
| [What I would test next](docs/06-validation-roadmap.md) | The experiments needed before stronger claims |
| [Reproducibility](docs/07-reproducibility.md) | What I can recalculate and what evidence I still need |
| [References](docs/08-references.md) | The papers I relied on |
| [Public release and priority](docs/09-public-claim-and-priority.md) | What my Git history records and what it does not |
| [33 build failures](docs/10-full-failure-catalogue.md) | My indexed troubleshooting record |
| [Arithmetic checker](scripts/check_statistics.py) | A small, dependency-free check of the reported aggregate math |
| [Manuscript](paper/manuscript.pdf) | My exploratory pilot paper, with source in [LaTeX](paper/manuscript.tex) |

## Where I am taking this

My next step is to retrieve the exact 100-row score table and checkpoints, recompute the results, fix the canary bookkeeping in a regression test, and repeat the experiment with more seeds. Only after that would I expand to different genomic models and biologically structured datasets.

I am publishing the paper and notes now so the question, calculations, limitations, and development history can be examined together. A Git commit records what I published, but I don't confuse that with establishing exclusive priority over a mathematical idea or peer-reviewed proof.

I use synthetic research sequences in this pilot. I have not demonstrated leakage of identifiable patient data, and I do not include private genomic records here.

## Repository policies

I welcome constructive corrections, but I also want the project's boundaries to be clear. I use [my Code of Conduct](CODE_OF_CONDUCT.md) for discussions, [my Security Policy](SECURITY.md) for responsible vulnerability reports, and [my contribution guidelines](CONTRIBUTING.md) for research corrections.

My [MIT license](LICENSE) covers the original software and its accompanying software documentation. It does not relicense third-party code, published research by other authors, or the separate research manuscript. I explain that distinction in [my license scope notes](LICENSE_SCOPE.md).

## Credit

My starting point is **Nemecek, Li, Jiang, Vaidya, and Ayday (2026)** and their [GLM-Memorization implementation](https://github.com/ANCP2021/GLM-Memorization). Canary exposure and membership-inference methods also build on established work by **Carlini and collaborators**. I credit those foundations while documenting the question and cross-vector analysis I pursued.

[See my detailed source and attribution notes](docs/05-novelty-and-attribution.md).
