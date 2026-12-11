# Why I made my research record public

**Swarnava Mazumder | Independent Researcher**

I wanted a clear public record of the question I investigated, the reported pilot results, the equations, and the mistakes that shaped the work. I also wanted someone visiting the repository to see the manuscript rather than only an abstract description of it.

## What my GitHub history records

When I commit a document, Git records a version of that file and its associated commit metadata. It can help other people trace what I published and when. I know that a Git timestamp alone does not establish scientific originality, cannot guarantee that an idea was first proposed by me, and does not substitute for independent verification or peer review.

Publishing my application of conditional probability does not make the underlying mathematical identity privately mine. I distinguish the wording, documentation, and analysis I created from general mathematics and the original upstream model and attack code.

If I want a more formal public research record, I would prepare an externally archived release with a persistent identifier and submit an appropriately qualified preprint. I would retain the original raw logs, hashes, and source artifacts to support those claims.

## What I can say today

| Statement I might make | My current evidence |
|---|---|
| I have a documented single-model synthetic pilot | Yes. I have a pilot report and build record describing that run. |
| I defined and calculated a directed quartile overlap | Yes. I provide the formula and aggregate-count arithmetic. |
| I derived the 25% independent-ranking benchmark | Yes, using standard conditional probability. |
| I observed weak ppl/extraction rank correlation | Reported in the pilot, but I still need the raw per-canary scores for independent verification. |
| I established that ppl and membership inference are always redundant | No. My pilot cannot support that claim. |
| I proved 24% FAR means the attacks are independent | No. It is merely compatible with the 25% independence benchmark. |
| I have completed the five-model comparison | No. That is future work. |
| I was first to invent all directed audit disagreement measurements | I have not completed the literature search needed to establish that. |
| I demonstrated a real patient's genome was leaked | No. I only have synthetic pilot measurements. |

## How I describe this work publicly

> I have published my exploratory study of privacy-audit disagreement in genomic language models. I compared reported per-sequence risk rankings on synthetic DNA, applied a directed quartile overlap, calculated the 25% random-ranking benchmark, and documented the limits of my pilot. I built on established GLM and privacy-attack research, and I still need to reproduce the raw measurements before expanding the study.

## What I intend to do next

I want an archived, versioned release that contains accurate checksums and a manuscript with limitations stated clearly. I plan to recover the original scores and checkpoints, run additional seeds, and invite independent scrutiny. I will not treat a Git commit as exclusive ownership of a probability formula, and I will keep private genomic records out of the public repository.
