# Why I started comparing privacy audits

**Swarnava Mazumder, Independent Researcher**  
**Research stage:** Exploratory pilot, December 2026

## The problem that bothered me

Most discussions of privacy risks in genomic language models tell me whether a model is vulnerable under one or more tests. That is useful, but I wanted to know something more specific: **are those tests worried about the same training sequences?**

A genomic language model may memorize details from fine-tuning data. I can probe this using loss or perplexity, a candidate-extraction ranking, or membership inference. But a low-risk score under one probe is not an assurance that another probe will also give the same sequence a low-risk ranking.

Nemecek et al. published a multi-vector framework for genomic language models. I used their paper and released code as my starting point. Their work motivates reporting several measurements and taking their worst aggregate value. I wanted to look underneath that aggregate, at the sequences themselves.

An overall maximum tells me that at least one vector reports high measured risk. It does not tell me whether the high-risk sequences overlap, or whether a sequence that looks unremarkable under one test is near the top under another.

## My motivation

Genomic information caught my attention because it is persistent and because genetic relationships extend beyond one person. That gives a privacy audit unusually high stakes. It also makes me skeptical of comfortable conclusions based on a single score.

I am not claiming that my pilot exposes a patient's genome. It used synthetic DNA. The question I wanted to answer first was much narrower: **can I measure disagreement between established privacy indicators on the exact same synthetic sequences?**

I decided to test that cheaply before committing to an expensive study across several architectures. I worked with the existing model and attack framework, then focused on the per-sequence comparison and how to interpret it.

## Questions I wrote down

1. If I put a sequence in the lowest-risk quartile under score A, how often is it in the highest-risk quartile under score B?
2. Are perplexity, membership-related scores, and candidate extraction giving me mostly the same ordering?
3. What happens to those relationships when I repeat a canary more often?
4. Would the relationship survive a different model, random seed, biological dataset, or checkpoint?
5. What evidence would I need before making a statement about real genomic privacy?

## What I can answer so far

**I have defined the comparison.** I use a directed bottom-to-top quartile overlap and keep the direction visible. It does not require me to pretend that different audit scores have the same numeric scale.

**I have a reported pilot outcome.** The archived pilot reports low rank correlation between perplexity and candidate extraction on 100 synthetic canaries. It also reports a much stronger correlation between perplexity and the membership-related score. I can check the arithmetic from the published aggregate counts, but the raw score table and checkpoints are still missing from this repo.

**I have not answered the bigger question yet.** I cannot infer statistical independence, a biological leakage mechanism, clinical risk, or a general rule for all model architectures from one seed and one synthetic dataset.

## Why I think it is worth pursuing

The original idea was not to invent conditional probability or another way of calculating correlation. I wanted an audit to be able to say, in concrete terms, when its own low-risk ranking is contradicted by another test.

I think the most interesting result may eventually be about *where* tests disagree, rather than simply *which test has the highest model-level score*. That is a research hypothesis I still need to test properly, not a conclusion I am asking readers to accept in advance.

I document the arithmetic in [my calculation notes](02-mathematics.md), the actual pilot setup in [my measurement ledger](03-pilot-and-measurements.md), and the earlier work I used in [my references](08-references.md).
