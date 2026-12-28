# Checks and prior work

For [the intact obstruction](decision.md). The status is a candidate with finite formal coverage. There has been no independent review of this ticket.

## Reproduction

Run at the repository root with Python 3.10 or later, Node, the repository Lean toolchain and the sibling Mathlib build used by the [parent checker](../tape2-prefix-donors/formal.py).

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-intact
python3 -B "$d/replay.py"
python3 -B "$d/affine.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[The first replay](replay.py) checks 149,796 monic polynomial divisions against the reciprocal construction, 65,536 block and lookup translations, and 8,960 decompositions from two coefficient positions on all unordered complementary halves of eight points. The last test uses arbitrary pairs of error scalars. It tests the linear recovery under the necessary divisibility condition even for some raw arrays that would fail other packet checks.

In each of four sampled systems it generates 512 units with actual evaluation agreement, including default units and errors added by the suppliers on their own hidden units. A greedy selection and the gated formula recover every bit. The last column counts the units misreconstructed if we instead OR the selected raw deviations with no enable test.

| Level | Selected indices | Ungated failures |
|---:|---:|---:|
| 2 | 4 | 342 |
| 4 | 2 | 196 |
| 8 | 2 | 125 |
| 16 | 1 | 5 |

It also runs 8,192 subcube checks and 4,229 nontrivial circuit reductions, removing 92,401 gates and restoring 3,466 changed predecessor occurrences. The graph test checks the constant-trace pin bound and recovery of the original output after expanding the projected graph. It does not assert minimality of the reduced circuit.

[The directional replay](affine.py) uses six high bits and a field of order 16 with a fixed random seed. It tests all 1,032,066 combinations of a nonzero high shift and a preserving affine hyperplane. The minimum number of unordered unequal pairs on a patch is 896 of 4,096. It computes all the sums by the Walsh transform, checking direct counts on selected equations. This is a finite example of a property proved for the source distribution in [the affine argument](affine.md). Neither replay computes asymptotic MCSP labels.

## Formal scope

[The checker](formal.py) uses Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, dependency revision checks, `--trust=0` and `-DwarningAsError=true`.

* [Intact.lean](Intact.lean) proves the finite short cover from the missed-index incidence bound, gated bit recovery from matched exposure, and uniqueness of a polynomial difference decomposition for disjoint root sets of sufficient total size. It also verifies double counting for the average pin or exposure bounds and the arithmetic of (17) from the input-pin inequalities.
* [Weight.lean](Weight.lean) uses only Std. The recursive degree condition for sections $a,b$ at the first variable $x$ uses $a+x(a+b)$ over the binary field. It verifies closure under binary sum, the minimum weight inequality and exclusion of a second low-degree truth table by a sparse nonempty difference.
* [Affine.lean](Affine.lean) proves uniform counting of the vector of differences on disjoint seed pairs and the edit lower bound from disjoint address pairs. The seed coordinates for that count are already organized into the chosen pairs and the remaining bits.

`#print axioms` reports `propext` and `Quot.sound` for `slicePrice`, `gatedBit` and `lowDiff`. The seven other printed results also use `Classical.choice`. The actual projection, gate tracing, syntax counts, affine patch selection and probability estimates, field routing, degree of the original, matrix inversion and asymptotic gate prices remain hand proofs. The parent supplies the guard labels, the frame tests, the one-tape costs and the distinct-prefix lemma. No proof checker for that whole chain is claimed.

## Comparison and priority

* The [parent](../tape2-prefix-donors/decision.md) at `c81485025e7d302848af8f2509e1f9b1c797097d` obtains the minimum number of different suppliers by simplifying adjustment rows. The [guard](../tape2-prefix-guards/guards.md) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf` and its [early-row rule](../tape2-prefix-guards/control.md#which-words-are-positive) give the exact cost and the small region containing the irregular adjustment. [The spare-input theorem](../tape2-scale-guarded/spares.md) at `5b4e906bb830ada9bc929f925a77de702f2cfeea` needs the full unmasked core. Here it is used only in that special case. The [earlier degree study](https://github.com/amcnamara/research-complexity/blob/62684ab7a3b914058b252b1cddf9aba94dc51227/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-degree/scope.md) concerns degree-bounded row laws and length-dependent machines. The present argument bounds the degree of individual supplier functions from below.
* [Hirahara, FOCS 2022, PDF p. 3](https://ieee-focs.org/FOCS-2022-Papers/pdfs/FOCS2022-4Bu7jGV9xIcveUWYj3oWoi/551900a968/551900a968.pdf#page=3) formulates partial MCSP. The relevant step here is a particular partial function whose **every** completion reconstructs the exact original core at small additive cost. General complexity of partial MCSP does not determine the cost of rejecting a particular tape record. [Chatterjee, Mishchenko and Brayton, PDF p. 5](https://people.eecs.berkeley.edu/~alanmi/publications/2005/iwls05_map.pdf#page=5) discuss functional reduction for circuit mapping. We merge equal values only on the common protected inputs, then count restorations including unrestricted reattachment at individual pins.
* [Reed and Solomon, pp. 300–301](https://sites.math.rutgers.edu/~zeilberg/akherim/reed.pdf#page=2) use polynomial evaluation codes. The two-supplier result uses **differences** with vanishing constraints from disjoint assigned columns, hence a small set of coefficient reads. The family bound uses [Madiman and Tetali, Proposition II (8)](https://arxiv.org/pdf/0901.0044#page=6) as in the parent. The application here is to a library of near-minimum projected graphs.
* [Abbe, Shpilka and Ye, Section II.B](https://arxiv.org/pdf/2002.03317#page=5) give the binary polynomial distance used in (19). [Gryaznov, Pudlák and Talebanfard, CCC 2022, Definition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.4/LIPIcs.CCC.2022.4.pdf#page=8) consider derivatives in **every** nonzero direction in their definition of a directional affine extractor. [Braulov et al., Theorem 1.1](https://arxiv.org/pdf/2612.22834v1#page=3) give a multiplicative-complexity bound for directional affine dispersers. The field here ignores scratch bits and has identically zero derivatives in some directions. We prove a robust pair count just for high address directions on patches of bounded codimension, sufficient to force the branch choice of an affine recoding. No unrestricted extractor property or multiplicative-complexity consequence is used.
* Public semantic, program and historical searches included partial circuit minimization, functional reduction, gate elimination, Reed–Muller distance and directional affine dispersers. The historical index and parts of the vector index reported staleness. The academic graph covered partial S2AG CS v2 of 2026-11-10, arXiv 316 through 2026-12-25 and the July 2026 Crossref mapping. Searching both directions by preprint and publication identifiers where resolved gave 97 citing and 54 referenced S2AG records for the Reed–Muller survey, 16 and 21 for the CCC paper, and 31 and zero for the fractional entropy paper. The partial MCSP conference DOI gave 44 and 90. The Reed–Solomon DOI and the recent multiplicative-complexity preprint lacked resolved S2AG edges. The technology mapping comparison uses the authors' PDF. Journal and preprint numbering may differ, and conference reports and alternate editions are incompletely indexed. These are discovery checks only. Priority of the combined argument is open.
