# Exact lift transfer and the limit of the pointwise test

**Supervisor verification · queries-dec31 · 31 December 2026.** The positive lift by itself pays $`bT(u)`$. [SlqNative.lean](SlqNative.lean) proves this on the original single and pair coordinates, starting from explicit equations and inequalities. It proves the transfer for the minimum combined price $`V(n)`$ as well. The query minimum here is exactly [the one in the real recovery theorem](2026-12-31-query-proof.md). The new verification concerns the faces obligation. The separate signed graph proof still has hand steps.

## Result and scope

For $`u=\lfloor n/5\rfloor\ge128`$, define $`r=\lceil\log_2(u^5)\rceil`$ and $`b=\lfloor n/(2r)\rfloor`$. The code uses the integer ceiling logarithm and natural division. Let $Q$ be any nonempty polytope. Write $p$ for the printed inequalities of a lift of $`C_n+Q`$, and $q$ for those of a separately supplied lift of $Q$.

```math
 p\ge bT(u),\qquad V(n)=\min(p+q)\ge bT(u).
```

The first conclusion needs only the positive lift. The real domain may have lines and unbounded fibers. The two systems may use different domains. Every affine equation is free, the output is affine and every inequality index counts once. `SlqNative.Presents` spells out the system and exact image. `positive` bounds $p$, `pair` handles every feasible combined bill, `simplex` and `feasible` show the set of bills is nonempty, and `transfer` takes the natural minimum. This formalizes [TRANSFER's stronger statement](../tickets/slq-transfer/transfer.md) at `fd22a0dc285161cc5b7536322fb54bbb0212f3d4`.

For the signed obligation the independent [opening review](../tickets/slq-check/review.md) at `bdbe4b7ebf9e985aafd91182e8954164729638d0` confirmed $`G(n)\ge bT(u)`$, also under uniform bounded absolute error on the entire price space. It separately confirmed the original two-lift claim. Its sole source was the [pre-launch transfer](../../../TRANSFER.md) at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. That review did not cover the stronger positive-only claim or this implementation. This work adds no independent verdict.

## Exactly what the query test charges

[SlqStep.lean](SlqStep.lean) links CHECK's [selection argument](../tickets/slq-check/Selection.lean) to [the attained minimum](SlqQuery.lean) at `009486c3fcd50b7d779f8bcbc55baa76b5d256d7`. If every request had a strictly cheaper spanning list for one dictionary, choosing one per request would contradict minimality. After embedding any finite physical label set in the cubic index set, `force` chooses a request and a legal $z$ so **all** lists that span $`az^\top`$ have at least $`T(u)`$ entries. Thus the active list may be selected after both parameters. No stability patch is required.

In CHECK's `pointwise u M N` test the dictionary is fixed before both parameters. At each price some list of at most $`M-N`$ labels must span the one requested matrix and the child cost must fit. For positive $u$, `exactStep` proves this predicate equivalent to $`N+T(u)\le M`$. For sufficiency use the attained dictionary and its common lists. For necessity use CHECK's exclusion of the finitely many deficient inverse images.

There is a sharp limitation even with the large-cost escape. `sharp` minimizes the initial integer among sequences $`H_0,\ldots,H_b`$ satisfying the test at each step where $`2H_j\le u^3`$. The minimum is **exactly** $`bT(u)`$. The witness $`H_j=(b-j)T(u)`$ only witnesses the numerical test. Realizing it by signed graphs or lifts would impose additional conditions.

For $`L=\lfloor\log_2 u\rfloor\gt 2^{20}`$, `ceiling` combines the fully verified query upper bound with $`5L\le r`$ and $`2rb\le n`$ to give

```math
 10 L^2\, bT(u)\le 2^{20}n u^2.
```

The lower-bound term is therefore $`O(n^3/\log^2 n)`$ separately for the graph argument and the lift argument. This gives no upper bound on $G$ or $V$. The quadratic query target is refuted. Both smaller unrestricted lower targets and a strict improvement over $`O(u^2/\log u)`$ remain open. There is no class consequence.

## How the physical proof works

1. `SlqNative.embedded` expands the singles to the diagonal and each pair to both orders, as permitted by [the model](../../../../../CONTROL.md). `eliminate` translates by a feasible point, then restricts to the common equation kernel. It proves equality of images in both directions.
2. [SlqExposure.lean](SlqExposure.lean) evaluates $`d(z^\top y-d)`$, with $`d=a^\top x-U`$. For $`\|z\|_1\lt1`$, integrality makes every nonzero discrepancy strictly lose. Binary expansion extends every retained word to a winner. Taking the two marginal words away from the joint word and adding the zero word extracts exactly $`a_i z_j`$. A single copy of each mixed coefficient is counted.
3. `face_hull` carries the maximizing generators through convexification using strictness of a positive convex combination if either component loses. `restrict` projects onto the smaller correlation hull plus the projected maximizing summand. All retained pairs and all winning ties survive.
4. [SlqLift.lean](SlqLift.lean) chooses a fixed point of the summand and lifts each translated word once. The four-point differences of those preimages give the direction array used to evaluate all row normals. The bias and fixed summand cancel. This avoids choosing a global inverse on the redundant display. CHECK already uses mixed word differences in its [finite test](../tickets/slq-check/stress.py). The proof applies this construction upstairs to an arbitrary positive lift.
5. `simultaneous` takes repeated midpoints of maximizing witnesses. Any row tight at the last point is tight on the entire preimage. TRANSFER's [tightSpan](../tickets/slq-transfer/Prices.lean) then places the pulled price in the tight row span. `paid` maps this inclusion through the direction array. The preselected legal price forces at least $`T(u)`$ tight rows.
6. `cut` restricts to the kernel of the objective and these rows, and proves the remaining inequalities give exactly the projected winning face. `drop` and `iterate` descend one path, allowing a fresh summand and presentation at every stage. `fit` verifies the banks and all deleted registers fit. If $`p\gt u^3`$, the coordinate bound alone suffices.

## Reproduction and adverse tests

```sh
r=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31
python3 -B "$r/reports/replay_lift.py"
python3 -B "$r/reports/check_lift.py"
```

[replay_lift.py](replay_lift.py) uses [the query replay](replay_query.py), pinning all eight input modules plus CHECK's selection and TRANSFER's prices at the revisions above. It builds the four new modules from source with Lean 4.19.0, warnings as errors and `--trust=0`. All 71 distinct printed reports use only `propext`, `Classical.choice` and `Quot.sound` or a subset.

[check_lift.py](check_lift.py) duplicates each word of a simplex lift, adds a nonnegative invisible ray and varies its coordinate between probes. Its row has a nonzero extracted column $`(-8,-16,-16,-32)`$. At the chosen representative 2,048 rows are tight. Only 1,984 are tight throughout the preimage. Fixing every row tight at the representative destroys the child maximum of the spare bit. Using the whole preimage recovers every mixed coefficient in 1,024 tests covering 1,048,576 word scores. At the unit-ball boundary there are 40 winning words instead of 32. Shortening the register by one bit leaves 24. These small cases exercise the reduction independently of the asymptotic length hypothesis.

The original CHECK and TRANSFER stress scripts were also replayed at their respective pins, including 400 child tests per model and 65,536 dense query/list comparisons. The proof uses RECURSE's historical weighted exposure, price columns and iteration credited in [the pre-launch argument](../../../TRANSFER.md) at the historical revision `be8ae202d2767d403717fbb980b57bfb49e5ab01`. The [query proof and attribution](2026-12-31-query-proof.md) cover CONSTRUCT, parallel TENSOR, Schönhage, Coppersmith and Lee v2. Priority remains open.
