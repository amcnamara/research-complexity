# Checks and attribution

Run from the checkout root with the Lean 4.19.0 project toolchain and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess
python3 -B "$d/boundary.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Boundary.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## Boundary calculation

[Boundary.lean](Boundary.lean) checks the universal boundary equations against the existential multiplier system over a field, hence also in characteristic two, and the numerical projection and minority bounds. `signedBoundary` prints `propext`, `Classical.choice` and `Quot.sound`. `separated` prints `propext` and `Quot.sound`. `minority` prints `propext`. The graph and path constructions, projection rank estimate, use of expansion and gate bounds are hand deductions. No independent review is claimed.

[boundary.py](boundary.py) compares both descriptions of the whole boundary relation with direct summation. It includes every affine space on up to four exposed bits, all pairs of affine spaces of dimension at most three on three coordinates in two different graphs with terminals, and 2,400 seeded triangle tests. There are 7,974 pieces with 1,492 empty relations and 6,235 proper nonempty ones. The dual odd-walk test triggered 1,492 times. The test directly checks every functional on the small boundary, with the passage to one system covered by the first Lean lemma. Separately it tests every join of one line and one affine hyperplane on four bits. Of the 3,600 joins, 616 are empty even though the individual bit projections intersect at every bit. These finite failures diagnose why terminal consistency requires the same joint assignment. The script does not implement the physical rank selector.

## Nearby arguments

The [earlier two separate tests](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/result.md) handle one entire graph at a time. The new construction gives an exact system on all terminals in each orientation, selects the orientations and joins them using the same boundary variables. The [earlier socket support calculation](https://github.com/amcnamara/research-complexity/blob/a975697560133ca097e5d33f171177ca603be2b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-independent-bins/dimensions.md) distinguishes support for rows from support on affine points. The new use of expansion concerns the two **opposite** local excesses after the projections agree.

The primary sources checked for pruning were [Mackworth, 1977, pp. 103–106](https://www.cs.ubc.ca/~mack/Publications/AI77.pdf#page=5) on arc consistency and [Bessiere, Katsirelos, Narodytska and Walsh, v1, Theorem 2](https://arxiv.org/pdf/0905.3757v1#page=4) on polynomial decompositions of consistency checkers and monotone circuits. The former is the support operation on finite domains. The latter is a representation theorem. Neither supplies the signed boundary computation here. Both are context, with the support construction and its cost given explicitly.

I searched the program and cumulative local semantic indexes for mixed polarity, dimension excess, support propagation and monotone consistency. The offline academic graph includes S2AG CS from 10 November 2026 with citations from 2020 and abstracts from 2018, Crossref to arXiv July 2026, and local arXiv changes through 25 December 2026 plus selected updates. Searches under `arXiv:0905.3757` and its arXiv DOI found 16 local S2AG citing records, with no resolved references. A separate proceedings DOI was unresolved. The [1977 journal DOI](https://doi.org/10.1016/0004-3702%2877%2990007-8) gave 132 local citing records and no resolved references. No preprint identifier was found for that paper. Edition and citation coverage are partial and local semantic results may lag. Priority remains open.

## Equation pruning, joins and the residual obstruction

With the same environment run

```sh
python3 -B "$d/trim.py"
(cd lean && for f in DualTrim Count; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
done)
```

[DualTrim.lean](DualTrim.lean) checks removal of a contribution-neutral pair over the binary field, narrowing a unary incidence at a neighbor offering at most one nonzero match, and the logical complementation of an exclusion test. The first prints `propext`, `Classical.choice` and `Quot.sound`, the second prints `propext` and `Quot.sound`, and the third reports no axioms. [Count.lean](Count.lean) checks the one guarded discrepancy at the actual rank, the bin test and the dimension alternative for the forced physical charge. The first prints `propext` and `Quot.sound`, the other two print `propext`, `Classical.choice` and `Quot.sound`.

[trim.py](trim.py) compares global affine feasibility before and after the two support rules and the isolated-pair test. It includes all 3,375 nonempty binary permission triples on a triangle, all odd charges and arbitrary three-label tables on a triangle, and seeded samples on a triangle with a leaf and a complete graph on four vertices. There are 13,023 words including 317 with an empty list and 3,248 odd columns. All comparisons passed. Among the nonempty words, 5,805 were infeasible and the separate check for an isolated contradiction was necessary in 1,102. The enlargement was strict at some site on 10,240 words. The script checks both signs of the relevant monotonicity on 3,200 permission additions. It also checks the four pairs of relay colors at three copies per pair, and the three-tuple counterexample in [the socket calculation](sockets.md#decision-and-price).

On 7,780 selected inputs passing the preliminary checks, the same script inspects 3,678 components of legal equations with matching nonzero edge vectors, compares excess with the actual span and compares failure of some component with the original answer. At widths one through four there are 9,551 word-width pairs with a large enough inconsistent component of excess zero. The guard count comparison rejected all of them. An input may contribute several such pairs. The script omits absent roots, which give identical increments to the two sums and cannot change either guaranteed comparison. The experiments do not establish any asymptotic price.

The [whole-block construction](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/whole.md), [hard interior product](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/residue.md), [earlier positive count comparison](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap), [projected clipping](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) and [connected-center bound](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/guest.md#growing-sets-of-centers) are antecedents. The additional arguments use free physical incidences, simultaneous pruning tests, existential projection, dual equation removal and a count over **all** possible starting equations. The previous clipping proof applies [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), examined in the [preceding source check](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/checks.md#nearby-results-and-source-scope). That lookup had no separate journal identifier or resolved S2AG record. We make no priority claim. The packing, counting, transfers, full size estimates and lower-bound applications here remain hand deductions under their stated inputs.
