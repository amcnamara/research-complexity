# Comparisons and reproducible checks

## Dependence on earlier arguments

* The [assigned comparison](../scalar-records/simultaneous.md) at `7ce332f5fdd2130bc2e51df230e785a7337a5921` proves a necessary condition for correlation support and already gives a sum of hinges with many slopes on both sides. Its nonzero common tying price uses a spare coordinate. Its calculation exhibits labels of one graph. Our example has full dimension, forces the count on one execution after arbitrary redesign, and in every minimum graph fixes the same labels across the choices of list.
* The [later paired modes](../scalar-records/pairs.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` increase the admissible list length. The larger list in [our test](escape.md) covers this regime as well. The [one-execution incidence test](../scalar-records/execution.md) at the same revision also asks how many ancestral raw rows are needed to represent **every** nonzero combination. The [ancestor extension](ancestors.md) derives this joint condition by selecting an entire escaping span and counting all small subsets of input rows. It reuses the tight-row and stopped-substitution arguments from that test.
* The [polygon recursion](../path-overlap/chain.md) at `31334b76b48a81bc975402d7b1da71891239b2e1` supplies the back end. The [concentration argument](../surviving-jumps/concentration.md) at `dad4c31cace66934cc2ac8824d8dfb26b0b2b414` explains the different conclusion for scalar attribution under padding. Only its single-tie case is used, with the argument recalled in the [handback](result.md). These are same-run research records. This ticket gives no independent verdict on them.

## Primary comparisons

The [sprint comparison](../../../../PRIOR-ART.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb` highlights the difference between regions of a supplying graph and faces of the target. The useful external ingredients here are classical.

* [Bogomolov, Fiorini, Maksimenko and Pashkovich, arXiv:1401.8138v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) give logarithmic extension size for the cyclic polygon via reflection. [Journal record](https://doi.org/10.1007/s00454-015-9682-1). Their priced objects are inequalities. We use a scalar version with one maximum for two alternatives and account for every downstream use in the same graph.
* [Telgarsky, arXiv:1602.04485v2, Definition 3.7 and Lemma 3.8](https://arxiv.org/pdf/1602.04485v2#page=8) count intervals under composition of triangle functions. [Proceedings](https://proceedings.mlr.press/v49/telgarsky16.html). We need distinct slopes as well as intervals, and every combined pattern must survive in a single convex output.
* [Montúfar, Ren and Zhang, arXiv:2104.08135v2, Theorems 3.6 and 3.12](https://arxiv.org/pdf/2104.08135v2#page=8) treat numbers of regions for shallow and deep maxout networks. Region upper bounds alone do not identify labels in every optimum. The proof here saturates the elementary mask bound in an unrestricted acyclic graph, then uses the named faces of that same support to propagate labels.
* [Alexeev, Cahill and Mixon, arXiv:1110.3548v2, Lemma 2](https://arxiv.org/pdf/1110.3548v2#page=5) record the Vandermonde full-spark property. [Journal record](https://doi.org/10.1007/s00041-012-9235-4). [Geil and Martínez-Peñas, arXiv:1707.01354v1, Corollary 1](https://arxiv.org/pdf/1707.01354v1#page=6) state the classical grid footprint bound. [Journal record](https://doi.org/10.1017/S0963548318000342). We give the reduction directly for maximal minors after a quotient, including the residual fixed rows for the price-first variant.

Local searches included simultaneous slopes, diagonal perturbations, footprint bounds, full spark Vandermonde matrices, deformed cubes, cyclic polygons and maxout regions. Coverage on 30 December 2026 used local lexical and semantic matches, arXiv snapshot 316 with changes through 29 December, S2AG CS v2 of 10 November 2026 (CS to CS, citing years from 2020 and abstracts from 2018) and Crossref to arXiv of July 2026. We checked the primary preprints and consulted reference and citation records by the five arXiv identifiers and the three journal DOIs above. Published pagination and all version changes were not audited. Some directions have no indexed edges. At the check, the shared queue still had pending PDF jobs for the grid, frames and maxout preprints and pending citation jobs. A Telgarsky citation refresh was throttled and an OpenAlex cyclic polygon request showed partial coverage. These searches establish no priority claim.

## Reproduction

From this directory run

```sh
python3 -B cube.py
python3 -B selection.py
python3 -B ../scalar-records/execution.py
```

[The construction replay](cube.py) uses exact fractions. All 4,096 twelve-bit masks give different gradients. Forward substitution agrees with reverse projection. All 256 full polygon centers have 16 winners. The 34 all-vertex checks include the origin and front turns. Scores agree with an independent maximum over the paths by stages. Multiplicities of matching paths can exceed the number of image vertices on a front tie.

[The selection replay](selection.py) reaches 106 failures out of 1,024 on a sharp four-slope grid and 16 with a mixed offset. Eight binary cases test the fixed row argument with zero to three fixed rows. All 800 row and block choices at $m=40$ give exact interpolation within the margin. For $m=16$ the program constructs a price with all coordinates at turns and the first four mixed coordinates zero. It takes 16 incident four-dimensional slope spaces as the list and finds a different incident tuple escaping all of them. The dimensions in these finite checks test the identities directly, independently of the asymptotic cutoffs.

The last command replays [the source checks](../scalar-records/execution.py) at the pinned paired-modes revision. It returned reading rank 16, 128 substitutions and 923 nonempty square minors. The substitution check covers the expansion identity used in the ancestor argument. The asymptotic count here is a deduction.

For this checkout run the following from the repository root, using its pinned Lean 4.19.0 and matching Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/slope-cover-control
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Slopes.lean Facets.lean
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file" || exit 1
  done
)
```

[Slopes.lean](Slopes.lean) checks the slack identity, the equality rule at one hinge and the complete equality criterion given feasible reverse intervals and the forward equations. The three axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. [Facets.lean](Facets.lean) checks flip closure for masks with fixed coordinates and propagation of free coordinates through a two-part subcube partition. The first uses `propext`, the second `propext` and `Quot.sound`. The construction of the support, geometry of its faces, rank estimates, selection, incidence, global minimality and transfer limitations are human arguments. All tests are author checks.
