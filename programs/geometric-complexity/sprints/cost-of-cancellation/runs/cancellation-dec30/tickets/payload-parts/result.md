# Hidden right totals in two payload parts

**RED · slack · author candidate.** The reverse enlargement at $`O(r_1+r_2+D)`$ under arbitrary redesign **remains open**. There is a sharp obstruction to two ways of proving it. Requiring a linear system to return only legal splits costs ordinary width up to quadratic terms and constant factors. Taking the minimum over legal splits can also cost ordinary width, even if one keeps just its tested values and replaces the entire output lift.

## Decision for the balanced continuous box

Use [the exact score and observations (1)–(3)](splits.md). Divide the left labels into equal halves, retaining all selectors and right labels on each side. Only the sum of the two right totals is visible at each selector and right label. The weights are independently variable in $[1-\delta,1+\delta]$ at fixed $0\lt\delta\le1/128$. Write $`r_s`$ for each local minimum over additions, $m$ for the full **zero-addition** one-selector width and $D=n(n+1)/2$ for $n=t+p+q$ labels. All results concern exact deterministic real factorizations or tested outer lifts. No negative lift budget is imposed.

| Test | Finding |
|---|---|
| [Unrestricted minimum, (4)–(6)](splits.md#the-exact-condition) | Finite equality of the positive and added minima at each visible price is equivalent to some **legal** split minimizing the added objective over all algebraic splits. At that split the two optimizing faces of the additions must admit matching evaluations on all hidden transfers. Success gives width at most $`r_1+r_2+pq+t(p+q)+4`$ for optimal locals. A lifted restriction containing all legal pairs adds its inequality count. |
| [Convex choice of fewer splits, (15)–(16)](selection.md) | Any one linear system with $b$ inequalities offering a nonempty set of splits and only legal ones on each price has $b\ge m-2tp$. Off the tests its outputs can be arbitrary. The test works independently of all additions. The full legal relation costs at most $2m+2pq+1$. |
| [Keeping the legal minimum, (7)–(14)](retention.md) | Start from any local optima. A single segment costing two inequalities per side can force $\Theta(m)$ as the worst cost of these heights. The lower bound survives arbitrary fixed translations and positive rescalings, with no demand for column containment or an explicit split in the final lift. It follows by recovering the smaller ordinary table from slacks at prices that cross a local cut while staying globally legal. |
| [Shifting unguarded products, (18)–(21)](products.md) | In the tiny example both unrestricted minima have the same illegal optimizer, yet the values are $0$ and $1/2$ and the legal value is $2$. In a separate balanced example $2b+2$ additional inequalities per local side can require $`2^b+1`$ trials, even for a sum of the actual sliced polytopes with a new global addition. This counts choices of slices, with no inference that their physical costs must add. |

Every positive width construction uses a single column for each visible sum across all rows, including losing translations. Ties permit all optimizers. Equations are free and fibers can be unbounded. Nothing prices randomness, numerical precision, running time, a scalar circuit or support on other objectives.

**What changes in the comparison.** In [the selector cover (8)](../overlapping-columns/overlap.md) at `7cdccc0a25df9dfc2cc158bef3ed1e6fe103e2ec` each participating local price is a visible restriction. One assignment of the active selector pays the whole word loss. Here the two losses add and the local right readings depend on a hidden split. In [the hidden-payments argument (2)–(3)](../../reports/2026-12-30-093827-hidden-payments.md) at `1c7abd7e9dd893c5ed20c993b38329caf076f9e7` a box with free equations describes valid completions at two factors per coordinate. In the reverse direction even a convex subset of legal completions that covers the tests must pay (15) if it is specified by one lifted linear system.

**Next decision.** To use this route below ordinary cost, test whether some near-optimal pair of local additions has matching hidden evaluations **at optimality**, allowing infeasible nonoptimal splits. One sufficient case is that both additions read each hidden direction constantly, with equal constants after translation. The claims here give no way to enforce that condition on near-optimal locals. Deleting the attached summands is allowed. The examples do not refute the existential enlargement or give a lower bound for arbitrary numerical width.

## How large the obstruction is

The geometric comparisons with $m$ are self-contained hand arguments using finite-dimensional LP duality. The numerical consequences use the following separate author inputs.

* [Dense mixtures (20)](../dense-mixtures/contrast.md) at `8428d611b26fd618c71e40b4fb462b3a318ca71e` gives $`m=\Omega(n^3/\log^3 n)`$ in balanced sizes. The argument uses the one-selector sign rows and columns with one common optimizing translation. The ordinary table has zero translation.
* On [a single finite list, (16)–(17)](selection.md#a-finite-family-meeting-the-local-neighborhood-requirement), [dense mixtures (28)](../dense-mixtures/contraction.md) at `a0c320a9119cef4bd00340f5f7f9a1380935db55` gives $`O(n^{(3+\log_2 7)/2}\log^2(2n))`$ for the global list and for each local family over **all** its legal splits. We use its relative neighborhoods before choosing the small transfers. Both obstructions can cost $`\Omega(n^3/\log^3 n)`$ there. This is a strict separation from the cheaper unrestricted witnesses on this finite test. The upper bound in (17) has not been established here for the full continuous box.

## Attribution and coverage

* [Conforti and Pashkovich, v2, Theorem 1](https://arxiv.org/pdf/1305.3782v2#page=3) ([journal](https://doi.org/10.1007/s10107-015-0882-5)) present Margot's composition using the three systems together under the projected faces property and a condition on the projected connector vertices. Their [Theorem 9](https://arxiv.org/pdf/1305.3782v2#page=12) characterizes the property via fibers generated by finitely many affine maps. Applied to the bounded legal relation over visible prices, the [four-row check](selection.md#a-simplex-that-tests-one-inequality-everywhere) rules out even one affine selection, so that property fails. The simplex argument goes further by charging arbitrary lifted convex relations at finitely many prices.
* [Kolman, Koutecký and Tiwary, v9, Lemma 4](https://arxiv.org/pdf/1507.04907v9#page=11) ([DMTCS](https://doi.org/10.23638/DMTCS-22-4-8)) credit Margot for additive extension cost on glued binary polytopes when each side has at most one active glued coordinate. That hypothesis does not hold for the shared readouts here. The slice itself still costs only the sum in (5). Exactness of its tested supports is the additional question.
* [Mordukhovich and Nam, v1, Theorem 4.1](https://arxiv.org/pdf/1608.07726v1#page=11) ([journal](https://doi.org/10.1007/s11590-016-1106-5)) give attained infimal convolution for support of an intersection of two convex sets under boundedness of one and the difference interiority hypothesis (3.6). We use the elementary polyhedral dual with free matching equations, so no such interior condition is assumed. The formula does not identify minimizing splits of two different objectives.
* [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) ([journal](https://doi.org/10.1287/moor.2014.0694)) relate nested polyhedral formulations and nonnegative rank within one inequality. Here tested optima remove the extra constant. The transfer from exterior local prices in (12)–(13) and the simplex validity test in (15) are the steps before using ordinary factorization. [The cyclic polygon lemma and earlier fold](products.md#the-summands) are prior. The shift count uses their grid in the two local hidden directions.

Searched the program, historical and paper indexes lexically and semantically for support intersections, infimal convolution, gluing, affine selection, projected faces and factorizations. Checked primary preprint statements, public search and both citation directions under the linked preprint and journal identifiers. [Graph coverage](../../../../../../../../graph/knowledge/README.md#academic-graph) includes S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref to arXiv links, arXiv 316 updated through 29 December and partial provider updates. Historical references are sparse. Requested missing preprints and citation records for the intersection and projected faces sources in the shared queue. The indexed editions, Margot's original thesis and later journal changes have incomplete coverage. **Priority remains open.**

## Reproduction and verification

The proof files and checks are pinned together at `e6462417ece3d544d6c145007de3fe329f3523e6`. From the repository root use

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/payload-parts
python3 -B "$d/replay.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Parts.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
node graph/github_math.cjs --check-links
```

[Exact replay](replay.py) verifies the small minimum values on a rational grid and the four local ties, a wall of dimension 12 with 14 anchors spanning dimension 13, 30 mixed-weight transfers and 1,024 ordinary cut pullbacks. [Lean 4.19](Parts.lean) proves convex propagation at a barycenter given the affine span and tied lifts, the cost gap in (10), the weighted transfer inequality and the symmetric-step estimate. Each axiom list contains only `propext`, `Classical.choice` and `Quot.sound`. The construction of the anchors, duality, limiting rank, polygon geometry, asymptotic estimates and cited inputs remain hand arguments. No independent verdict is claimed.
