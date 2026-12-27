# Evidence for the edited-tree witness

[Proof and maps](witness.md) · [Lean](Factor.lean) · [Finite checks](check.py) · [Rank obligation](../../../../../../OBLIGATIONS.md)

## What is checked

The [proof](witness.md) is a candidate obstruction to obtaining superlinear rank from these rows on the exact quadratic MCSP slice. It is a hand derivation with the following partial formal and finite checks. Priority and independent review remain open.

From the repository root with the pinned sibling math checkout, run

```sh
p=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target
file="$PWD/$p/Factor.lean"
(cd ../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$file")
python3 -B "$p/check.py"
node graph/github_math.cjs "$p/witness.md" "$p/checks.md"
node --test graph/test_markdown_math.cjs
```

Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` accepted both declarations. Each `#print axioms` reported only `propext`, `Classical.choice` and `Quot.sound`.

* `EditedTrees.shifted` proves a real nonnegative factorization, including the telescoping sum over an inductive trace of actions. The index type has one copy of the action set, two singletons and two copies of the coordinate set. The hypotheses require the trace for each center, nonnegative action costs at each column, a bound on the row edit distance, and a root price at least one above that bound. It covers all $`\epsilon\le1`$. The proof does not presume nonnegativity of the desired shifted matrix. The extension to larger shifts available on a submatrix is a hand deduction.
* `EditedTrees.budget` checks the arithmetic in the gate budget given the inequalities for the five integer parameters. The address partitions, child compatibility, instantiation of the price function by minima, count of actions, actual circuit construction, residual comparison, mask union, and lower bound by a minor are hand arguments. Neither the MCSP endpoint nor the external CSLib project was compiled here.

The toy labels in `check.py` are defined by the edited-tree family itself. They exercise the factors independently of the MCSP application for large $n$. The test uses three address bits, two levels, at most three splits and one edit. It prices each state directly by comparing the listed trees and computes the factor products at $`1,1/2,2^{-80}`$ with integer scaling.

| Allowed translations | Distinct rows | Columns | All entries per shift | Pairs checked over shifts including repeated descriptions |
|---|---:|---:|---:|---:|
| Zero | 174 | 82 | 14,268 | 1,146,852 |
| Zero or address parity | 216 | 40 | 8,640 | 1,118,880 |

The 518 tree descriptions include distinct budget allocations. All 131 reached action factors were nonnegative on each tested column. Both runs encounter distance-one pairs and all four combinations of the pre-edit and column bits. A separate check covers 76,455 sparse pairs including shifts for radii one through three. Integer gate and action bounds were checked at $`n\in\{65536,65537,99991,131071,131072\}`$ without constructing any large table.

## Source comparison

* [Hrubeš, Computational Complexity 29, 6 (2020), Theorems 2.3 and 2.5, Observations 3.7 and 3.8](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) is the published circuit and separation comparison. The [program strategy](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/algebraic-complexity/STRATEGY.md) already records the small-shift requirement. The standard $2N$ unshifted disagreement factors do not handle subtracting a constant. Here the root price absorbs that subtraction at every shift in range. [Ashburn, v2, 18 December 2026](https://doi.org/10.5281/zenodo.25365350) studies both sides of the full cube without a shift, including diagonal zeros. Its lower bound cannot be inherited by restriction.
* [Demirović et al., MurTree, JMLR 23 (2022), section 4.1, equation 1](https://jmlr.org/papers/volume23/20-520/20-520.pdf#page=9) minimize classification errors with node and depth budgets. [Martin, Rardin and Campbell, Operations Research 38 (1990), pp. 127–138](https://doi.org/10.1287/opre.38.1.127) give the polyhedral dynamic programming precedent. The subtree optimization and cancellation of state prices are standard techniques. The argument here writes the factors directly. It charges the joint set of actions, arbitrary point edits and shared translations on the same exact decision slice.
* [Hrubeš and Talebanfard, Discrete & Computational Geometry 70 (2023)](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf) allow arbitrary separating polytopes. [Hrubeš, Computational Complexity 34, 9 (2025)](https://doi.org/10.1007/s00037-025-00269-4) extracts small witnesses of approximate strength from an existing rank lower bound. Neither of those comparisons supplies a lower bound on these specific rows. None is used to certify the displayed factors.
* The fixed model and target follow the [scoped state at the starting revision](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/hardness-magnification/STATE.md) and the versioned sources linked in the proof. The full implication remains a comparison only.

Local searches for shifted Hamming matrices, separation complexity and nonnegative rank included lexical and semantic program and paper results. The historical local index flagged staleness. The offline academic index included S2AG CS v2 dated 10 November 2026, arXiv changes through 25 December and Crossref to arXiv through July. The citation check for `10.1007/s00037-020-00196-6` found the two published comparisons above. Scope, version and citation coverage are incomplete. A missing match cannot establish novelty.

**Decision.** Remove these rows when testing the superlinear rank route. Reopen it on residual rows only with a mechanism that survives the minimum over shifts and the ability to reassign shared choices. The negative split factor is evidence against one pricing rule. It does not yield a lower bound on the best factorization.
