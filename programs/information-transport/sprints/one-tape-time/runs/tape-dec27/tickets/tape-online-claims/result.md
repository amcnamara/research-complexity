# A single verdict on supplied convolution claims

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof · Independent review and priority open

**Finding.** For one separate pausable one-way input, a fixed finite control and one blank two-way work tape, exact verification of the interleaved pairs requires

```math
\Omega\!\left(\frac{n^2}{\sqrt{\log_2 n}\,\log_2\log_2 n}\right)
```

work-head moves on all but a $`2^{-\Omega(n/\sqrt{\log_2 n})}`$ fraction of the correctly labelled words of length $n$ pairs. The distribution chooses the $n$ data bits uniformly and supplies their actual labels. The decision is due only at halt. Preparation, pauses and work after the last pair are included. The model, malformed-input conventions, repeated probes and scope for an arbitrary prepared tape are in [the movement proof](movement.md).

## Why the labels change the test

Each label is the XOR of earlier data at distances $`1,2,4,\ldots`$ when present. A correct label can reveal earlier data. In fact, given the second half of a correct word of dyadic length, its data and labels determine the first half of the data by a triangular matrix. The entropy of the first half conditional on those supplied pairs vanishes.

The [immediate-output comparison](../tape-online/deadlines.md) used the output schedule of [Clifford, Jalsenius and Sach, 2019, Problem 1.1 and Theorem 1.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf). The [final parity control](../tape-online/decision.md) permits a single late sweep on its pattern-and-data input. Both comparisons are pinned at `fd40dd647e7a652ad93e1b1dc757a51e3a9c5945`. Neither supplies an online deadline here.

* An isolated flipped claim is wrong. At length eight, changing the first data bit of the zero word requires changing the claims at indices one, two and four together. Changing only the first of those claims leaves two errors invisible to their aggregate parity. Both completions agree through the first two pairs. A deterministic machine may log that common prefix and defer the distinction.
* For any fixed finite lag set the bounded history fits in finite control. The full-rank cross matrix in the proof needs the diagonal lag at every dyadic scale. The control with all labels zero also has only two valid data words at each positive length, since only the final data bit is free.
* For the actual growing set of lags, a common record at a physical boundary permits mixing the pairs consumed on either side. [Equation (1)](cuts.md) identifies exactly which coordinated changes survive. A balanced record loses rank by [equations (2)–(3)](cuts.md). If too many advances are concentrated in a short strip instead, a snapshot and the exterior record fix the prefix. The median argument in [equations (7)–(8)](movement.md) counts repeated crossings on one completed path. There is no cost assigned to a hypothetical suffix.

## Evidence and limits

| Evidence | Coverage |
|---|---|
| [Cut proof](cuts.md) and [finite checks](cuts.py) at `39f699ad93c607c67090a0d3f81b343462588263` | All 65,814 cuts on dyadic lengths through sixteen, 278 kernel sizes and 4,168 explicit mixtures. The balanced rank guarantee is sharp in order. |
| [Tape proof](movement.md) and [finite replay](splice.py) at `2fbcee4da6d0680a0996d72f5846184445725227` | 40,962 isolated errors and as many coordinated changes. A separate test machine checked 9,623 boundary splices and 20,480 strip splices. |
| [Density.lean](Density.lean) and [Mixture.lean](Mixture.lean) | The normalized induction, affine mixing identity, class size, block rank inequality and rank from an injective minor. The particular triangular minors, extraction of records from machine paths and asymptotic estimates remain hand arguments. |

The Lean checks used the [pinned commands and library](cuts.md#checks), substituting `Mixture.lean` for `Density.lean` for the second file. The five public theorem reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The finite checks used `python3 -B cuts.py` and `python3 -B splice.py` in this directory.

The numerical argument adapts [Cam, Gavoille, Le Borgne and Martiel, v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9). The visit record adapts [REUSE](../tape-reuse/motion.md) at `89cf4a9d5ab1c3c29b7ecc04c8f1064c02bcc886`. Related precedents include [Maass, STOC 1984, Theorems 1–2](https://igi-web.tugraz.at/PDF/20.pdf#page=2) for different languages and [Viola, 2022, §3](https://theoryofcomputing.org/articles/v018a010/v018a010.pdf#page=6) for simulation by crossing records. The shared index, semantic search and citation checks covered one-tape lower bounds, online convolution and hypercube rank-width. The local academic data included S2AG CS v2 of 10 November 2026, Crossref links from July 2026 and arXiv updates through 25 December 2026. Older citations and semantic coverage were incomplete. The streaming journal DOI was unresolved in the local citation index.

**Scope for reassessment.** The near-quadratic claim is the strongest result returned. A comparison across different stopping lengths was unfinished. No full quadratic bound or matching upper bound is claimed. The blank-tape argument even covers sound nondeterministic accepting paths. That leaves the early circuit guess objection intact. No reduction supplies these labels or the same substitution restriction for exact circuit-size membership. Keep the target obligation open. The most consequential unreviewed step is the two-region and strip splicing argument, including paused crossings and translated initial positions.
