# Independent permutations still miss individual sparse values

**GRID · formal · candidate · 27 December 2026 UTC.** Retire the summed path tests as an obstruction to linear degree in the requested range. The [construction](construction.md) gives one circuit chosen before all placements, terminal labels, local permutations **and** common caps. It can fail on a sparse input of one of the very paths tested.

## Decision

For the parity grid over $`\mathbb F_2`$, take $`d=r^2`$, $`Q=q+2`$ and $`\log_2 q\ge d^3`$. Use the [parent's all-input product model](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#model) with bounded band span, polynomial total extension dimension and polynomial binary gate count, including computation inside factors. The DAG allows free affine leaves and reuse. Fix any integer $`a\ge1`$.

* One circuit of degree $`O_a(d)`$ even before cancellation uses sums of products over the binary field. Each factor is supported on at most two adjacent rows. It computes parity whenever the total number of enabled entries is at most $ad$.
* On every vertex-disjoint layout of simple paths of length at least two, retain an independent zero-fixing permutation graph at each internal vertex, and use zero for labels off the paths. For each common cap from two through $r$, the positive sparse coefficient sum gives the tensor product of the composed permutation matrices, on every terminal label. The family includes the separated layouts for either orientation and for mixtures.
* [The error](construction.md#an-error-one-bit-beyond-the-total-weight-guarantee) occurs at weight $`ad+1`$, with at most $`a+1`$ entries per table, on a path separated in both coordinates. The grid gives one and the circuit gives zero. Taking $`a=1`$ already gives a counterexample for every cap from two through $r$.
* More generally the [optimal excess for the tests](construction.md#consequence-for-the-degree-threshold-of-these-tests) through a maximum cap $`2\le H\le\lfloor Q^{1/d}\rfloor`$ has order $`\max\{d,rH\}`$ for fixed $a$. The matching lower bound also applies to mixed band products, even without a local gate bound. The upper estimate charges for all gates and constants and uses the large alphabet in its enumeration bound.

The [earlier circuit](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/allpaths.md) stored the discrepancy matrices for fixed equal-label paths. With unknown permutations one cannot simply store a separate matrix for every possibility. In [the local calculation](site.md) at `60ffa8583d0597f6392f54a62cc9c36abfd7b61f`, ordering tuples by the earlier edge makes the new transfer a constant matrix times a permutation. One data row of the table implements that dependence. Up to $`k-1`$ other rows let the same table compare cut labels at design cap $k$. At one distinguished table an extra product cancels the response at every larger cap. The [band computation](construction.md#realizing-one-term-of-the-discrepancy) at `b1500a51ea7d807d98cfc1d564035fb14f439b95` splits paths at vertical edges, computes the remaining fragments by matrix products, and compares the two independent labels of each cut only under the filter. Its [cost](construction.md#paying-for-the-factors-and-constants) includes all repeated uses.

The outstanding question remains correctness at **all individual settings** with unbounded per-table cap $`k=O(r)`$ at linear excess. The failure input shows exactly what the aggregate loses. A further argument would need to use constraints on individual subsets, for example the simultaneous vanishing of every wrong coefficient on prescribed supports of sizes at most $k$. No inference about unrestricted Boolean DAGs or a language of existential witnesses follows.

## Comparison and priority

The immediate parent [bt-bands](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/return.md) is pinned at `a8b2d798668c99b77405a6a85a30fea5125059a7`. Its mixed cap differences, matrix counts, gap estimate and equal-label controls are reused. The new steps are the local joint use of a permutation-dependent row and shared comparison labels, discrimination of all common caps in a single circuit, the cut assignment and the first missed input on the path itself.

* [Cui and coauthors, Theorem 3.8 and proof](https://www.math.purdue.edu/~cui177/Papers/8.pdf#page=8) route equal indices on paths and fix other labels. The present restriction allows independent changes of index at each internal vertex and asks for correct coefficient sums in a prescribed circuit model.
* [He and Rossman, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.68/LIPIcs.ITCS.2023.68.pdf#page=3) study a product of permutations under syntactic invariance of the formula. Correctness for every test permutation imposes no such symmetry on our syntax. For instance the pools use fixed distinguished labels.
* [Rossman, Theorem 1.6](https://arxiv.org/pdf/2406.16015#page=6) gives formula size and depth tradeoffs for iterated sub-permutation matrix multiplication. Those restrictions on formula depth, basis and fan-in are absent here. Our arithmetic DAG can reuse intermediate products. Moreover the composition appears after applying the filters to the DAG.

The comparisons use primary texts, including the 2016 journal paper, ITCS 2023 paper and the June 2024 preprint corresponding to [STOC 2024](https://doi.org/10.1145/3618260.3649628). None of these theorems is a premise of the construction. Searches covered the program and historical indices, public semantic index, academic titles, references and citing records for iterated permutation multiplication, tensor network contraction, path routing and sparse interpolation. The academic snapshot covers S2AG CS through 10 November 2026, arXiv changes through 25 December and July Crossref links. Historical local vectors and some public vectors were stale. Citation searches used both preprint and published identifiers. The local graph did not resolve the ITCS DOI, and the Cui record had no S2AG references in this snapshot. These are coverage limits. Priority and independent verification remain open.

## Verification

[Site.lean](Site.lean) proves `PermutedSite.support`, `compareRows` and `isolate` for fresh row lists, with at most one mismatch in the isolation lemma. Reported axioms are `propext` for the first and `propext`, `Classical.choice` and `Quot.sound` for the last two. [Boundary.lean](Boundary.lean) extends the pinned [parent simplex code](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/Average.lean). `Boundary.firstMiss` proves the exact omitted mixed difference for positive weights one unit past budget under stabilization. `Boundary.vanishes` specializes it to product factors with the values at zero, immediately below the weight and at or above the weight supplied by (17). Both report `propext` and `Quot.sound`. Lean 4.19.0 with `Std` was used. The filter interpretation, binomial identities, grid realization, band assignment, cost bounds and rank argument remain hand proofs.

The finite tests include small alphabets and rectangular grids outside the asymptotic range. They check the identities and the failure mechanism.

* [Local checks](rows.py) compare direct subset evaluations with 9,080 matrices, including 6,090 changed by the permutation. They check 19,390 entries at the design cap and 9,130 entries using cap isolation. Allowing a code to overlap the data row produces a false match.
* [Packing checks](packing.py) cover 46 layouts on a three-by-two grid, 701 on a three-by-three grid and larger seeded paths. They check 492,770 distinct ordered layout pairs via the two cases in the signature argument, 10,463 packing instances with 6,051 requiring corrections, groups up to 13, and 57 pairs of snake inputs at total weight $ad$ and $`ad+1`$.
* [Band replay](bands.py) packs Boolean evaluations for the Cartesian product of the local filter points. With $`a=1`$ it directly checks the two versions of each correction on its own test, for caps two and three, both coordinate orders and noncommuting permutations. It checks 398 entries, 101 requiring a change and 68 larger-cap cancellations between nonzero terms. This includes a shared table with two comparisons. The other-layout check is separate.
* [Mixed differences](mixture.py) test $`a=2`$ on a five-vertex strip. At cap three the only missing vector of internal caps is $`(3,3,3)`$. The strip compares the actual prefix selectors for the 26 retained vectors with the correction for the remaining one. Across both caps it checks 98 entries with three corrections, two on nondefault labels. The strip and two tiny band fixtures omit the reserved failure labels, which are unneeded for the comparison identities.

Run from the repository root. The temporary directory holds only the imported Lean module.

```sh
t=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-permuted
for name in rows packing bands mixture
do
    python3 -B "$t/$name.py"
done
(
    cd lean
    tmp=$(mktemp -d)
    ~/.elan/bin/lean "../$t/Site.lean"
    ~/.elan/bin/lean --root="../$t/../bt-bands" -o "$tmp/Average.olean" "../$t/../bt-bands/Average.lean"
    LEAN_PATH="$tmp" ~/.elan/bin/lean "../$t/Boundary.lean"
)
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```
