# Attribution and missing hypotheses

## What is reused

The [December orbit calculation](../tape-source-orbit/orbit.md) at `1d7b9ceaeadb3200f067cf95050aed8131ea33c1` places the transformed donors inside the actual catalogue. The [span result](../tape-source-span/affine.md) at `c644e0ab1f7266d22e5181a8f7d9df495210424e` supplies a small-bias law relative to the row space and the full catalogue bound. Its [attribution record](../tape-source-span/literature.md) distinguishes the December preprint, classical field powering and the elementary passage to affine tests. We use that passage, including its version with an additional sign character. No tape splicing or lower bound for general machines is assumed.

The global acceptance class here is DNF of parities. A disjunction of conjunctions of signed parities is exactly a union of binary affine subspaces, with contradictory conjunctions allowed. See [Cohen and Shinkar, report 99 of 2014](https://eccc.weizmann.ac.il/report/2014/099/) and [ITCS 2016](https://doi.org/10.1145/2840728.2840734), and the affine covering interpretation in [Lower Bounds Beyond DNF of Parities, ITCS 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.112/LIPIcs.ITCS.2026.112.html). An exact size lower bound for a specified Boolean function does not imply our distributional assertion. A schedule may accept NO words, and the completeness is averaged across schedules. Likewise a theorem for a choice of generator would require its positive samples to be in the transformed donor family.

The supervisor suggested testing a polynomial in the fraction of hits, the quadratic scale and the failure of the estimate at cubic size. The Chebyshev approximation of OR by complementing AND is classical. See [Bun and Thaler, slides 6–7](https://people.cs.georgetown.edu/jthaler/DualPolys.pdf#page=7). The signed interpolation argument is adapted from [Špalek, Section 3, Definition 3 and Lemmas 4–5](https://arxiv.org/pdf/0803.4516#page=3). That proof uses square nodes and one extra node to lower bound degree. Here the rescaling leaves room to bound the contribution from **all** higher orders, giving an absolute coefficient obstruction even without any degree cap. The [rank inconsistency](moments.md#a-rank-inconsistency-already-at-order-four) tests the joint law. The [selector construction](counts.md) preserves uniform affine geometry on one side when only the count is retained.

## Why ordinary DNF results need a hypothesis

[De, Etesami, Trevisan and Tulsiani, 19 December 2009, Theorem 4.2](https://lucatrevisan.github.io/pubs/DETT10.pdf#page=8) gives a sufficient small-bias parameter for ordinary DNF with $`m'`$ terms and error $`\epsilon`$ of the form $`\exp(-O(\log^2(m'/\epsilon)\log\log(m'/\epsilon)))`$. The [proof on the following pages](https://lucatrevisan.github.io/pubs/DETT10.pdf#page=9) uses low spectral norm approximation under the independent uniform bit law. It applies directly if one common independent coordinate system makes every term a conjunction of literals. Arbitrary parity outputs can obey linear relations, so their joint reference law need not be uniform on that bit cube.

[Bazzi](https://doi.org/10.1137/070691954) and [Razborov, Theorem 1](https://people.cs.uchicago.edu/~razborov/files/bazzi.pdf#page=2) suffice for the [limited independence comparison](coordinates.md#condition-and-transfer). That argument corrects the small errors to **exact** independence on all short subsets by a positive perturbation with total mass bounded by the sum of the absolute short biases. It requires those subsets already independent under the uniform reference. For instance, three nonzero forms $`u,v,u+v`$ have product sign identically one. Retaining them as three separate bits violates the hypothesis. The [converse control](coordinates.md#a-converse-control) deals also with changes of generating forms and local affine cells.

## Evidence search

On 27 December 2026 the program and history searches used affine acceptance, overlapping unions, small bias, Chebyshev and DNF of parities as terms and aliases. The programs index led to the span and orbit evidence. The broader local semantic index had stale vectors, so its results were lexical only. The public index and title and citation searches used S2AG CS v2 of 10 November 2026, arXiv metadata through 25 December 2026 and the July Crossref to arXiv sample.

| Record | S2AG citing / referenced entries returned |
|---|---|
| [Špalek](https://arxiv.org/abs/0803.4516) | 7 / 0 |
| [Bazzi](https://doi.org/10.1137/070691954) and [Razborov](https://doi.org/10.1145/1490270.1490273) | 50 / 0 and 14 / 0 |
| [Cohen and Shinkar](https://doi.org/10.1145/2840728.2840734) and [the ITCS 2026 comparison](https://doi.org/10.4230/LIPIcs.ITCS.2026.112) | 21 / 0 and 1 / 39 |

The local query for the [conference DOI for De and coauthors](https://doi.org/10.1007/978-3-642-15369-3_38) had no match and one broad text search ended incompletely. We used the authors' dated PDF above for the theorem comparison. The local indexes are partial. No independent priority finding or review is claimed for the quantitative transfer, conditional tests or separating examples.
