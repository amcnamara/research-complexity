# Evidence and review boundary

ESCAPE · [slack](../../../../../../OBLIGATIONS.md). The [planar upper bound](plane.md) and [cap proof](hit.md) are the main candidate at `5b2ad307915ba1301c60086b523a5488d6c5207c`. The [grid-only lower test](limits.md) at `66f3a57a3075df36c7b4fb34349ea95e4537115b` is logically separate. None of these files records an independent verdict.

## Dependencies and changes

* The input is the exact partial cut from [the grid](../tp-escape-residual/grid.md), including all encodings. The unshifted reflected segments alone retain forbidden vertices. The three-address cost from [SHIFT](../tp-shift-threshold/packing.md) grows exponentially in the length of that encoding. Neither benchmark is a lower bound on arbitrary inner lifts.
* [SWITCH](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/charges.md) and the [depth check](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-depth/review.md) supply the short-trace implication and deletion count. The [earlier lower bound on polyhedra in pair coordinates](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/leaves.md) requires a local real polyhedron satisfying word inequalities throughout its projection. Our Boolean gate lift has the relevant interpretation at binary input vertices only. Ordinary nonnegative products from the original grid transfer give the exact joint payment. The nonnegative rank of the supervisor's particular fixed integer matrix additionally uses its scale comparison.
* The move from the [previous upper rate](../../reports/2027-01-01-forced-bits.md) to the cube-root exponent uses the cap identity, the simultaneous validity for every optional subset, and the rationally centered endpoint test. The previous costs for the lift and dictionary separately differ. Here the original comparison lift stays polynomial and the joint dictionary bears the larger cost. Every gate and each copy of the resulting separator are charged. No generalized optimization result is claimed.
* [PRICE's interval comparison](../tp-price-flags/intervals.md) uses the implication from squares to hit losses on every abstract functional. The separate lower test here uses local soundness on integer inputs, and needs unconditional admission of every exact feasible input for each chosen list. Local soundness can fail in a globally sound redesign. Even within such interval proofs a cost that charges an arbitrary polynomial basis only by its dimension could evade the sparse monomial test.

## Formal and finite coverage

[Hits.lean](Hits.lean) checks eight declarations with trust zero and warnings as errors. All report only `propext`, `Classical.choice` and `Quot.sound`. In an arbitrary commutative ring, the first three lemmas establish positivity of the falling factorial terms by deleting selected labels. The fourth combines those terms with an interval identity for twice the loss and the prescribed tested squares. A truncated real moment functional may be extended additively by assigning the other squarefree values zero. The remaining declarations check the scalar sign rule, the rounded integer implication and both directions of bit linkage. Degree accounting, existence of the univariate polynomials, center and bit theorem, tree, all-price transfer and the lower bound are hand arguments.

[checks.py](checks.py) uses integer and fraction arithmetic. It checks 360 phase samples with rational brackets for the equal-height choice and Taylor bounds, 12,288 inclusion inverse and localizer identities on a reduced fixture, 40,962 endpoint steps and 172,032 mask–word readings at $`r=3`$ including 80,640 ties. The positive forbidden pair array has loss $`-22`$ before scaling. It checks 8,595 sufficient trace budgets including 30 positive equalities $`T=sG_3`$ and 832 with zero mandatory loss. Bracket samples are controls only. The proof chooses an exact equal-height point by continuity.

[limits.py](limits.py) checks a small forbidden witness from a dyadic functional on four bits. In units of $`1/128`$ its moments by degree are $`128,48,8,-2,3`$. The explicit eleven-row square matrix through degree two decomposes by six positive pivots, with the remaining block zero. Six completions at $`r=16`$ check all budgets with no allowance, including the two-hit mandatory-demand correction and padding inside and outside the optional set. In each case the selected loss in integer units before division by $M$ is $`-16`$. This verifies the completion mechanism separately from the asymptotic degree lower bound. Neither script estimates a minimum lift size.

## Literature and priority

The closest full-cube antecedents are [Kurpisz, Potechin and Wirth, Theorem 1](https://arxiv.org/pdf/2107.04100#page=3) and [Lee, Prakash, de Wolf and Yuen, Theorem 1.1](https://arxiv.org/pdf/1601.02311#page=3). The first gives an exact upper bound involving the number of cube variables and the root location. Here a single extra cap on the ambient count controls the degree for all subwords. The second supplies the uniform-error obstruction used after restriction. For the bit-size step I used [de Klerk and Vallentin, Theorem 1.1](https://arxiv.org/pdf/1507.03549#page=2), the rational affine matrix-slice theorem with known Frobenius radii. The [discussion of large certificates in Bortolotti et al.](https://arxiv.org/pdf/2509.06928#page=1) is a reason to check size separately. No coefficient bound on the real square identity itself is used to deduce the polyhedral cost.

Searches included the local program index by operation and semantic matches, the academic graph for symmetric quadratic functions and Boolean cube sums of squares, and primary papers online. The graph reported S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 with metadata window through 2026-12-29 and Crossref to arXiv 2026-07. Both directions were queried for arXiv `2107.04100`, `1601.02311` and `1507.03549` and their published identifiers [ICALP 2021](https://doi.org/10.4230/LIPIcs.ICALP.2021.90), [CCC 2016](https://doi.org/10.4230/LIPIcs.CCC.2016.17) and [SIAM](https://doi.org/10.1137/15M103114X). The first preprint returned three S2AG citations and 52 references. The latter two returned no S2AG references, and the CCC DOI did not resolve locally. The [later journal record](https://doi.org/10.1287/moor.2024.0422) had no resolved S2AG corpus ID locally. Edition changes and non-CS citations are incompletely covered. Priority is open.

## Replay

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape-plane
python3 -B "$d/checks.py"
python3 -B "$d/limits.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Hits.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
