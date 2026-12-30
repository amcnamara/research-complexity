# One scalar on fully read prices

**QUERY · [transfer](../../../../../../OBLIGATIONS.md) · candidate, 30 December 2026.** Full input rank does not force extra work if every operation after reading is free. With all inputs available directly to one signed affine and binary maximum graph, there is a sharp obstruction even for ordinary matching. Count physical maxima, allow arbitrary depth, real coefficients, biases, bypass, reuse and any finite uniform absolute error on all real prices. The graph owes only the scalar. It may be redesigned completely.

## Results

| Test | What one graph must pay |
|---|---|
| [Independent price blocks](strict.md) | The minimum worst number of simultaneous strict comparisons adds exactly on one scalar sum, including mixed linear tests. The graph must also leave enough **physical** gates for the last block in any order. The proof charges one input by a sufficiently small perturbation. |
| [Few extra strict gates](surplus.md) | If the minimum worst strict count is $d+j$ in dimension $d$, the minimum physical count is at most $`d+2^j(2^j-1)`$. The two minima agree for $`j\le1`$. This gives a physical direct sum for these blocks together with at most one arbitrary additional block. |
| [Ordinary matching](matching.md) | For $m$ raw prices, $m$ maxima suffice exactly when a simple graph has no simple cycle of length at least four. Each vertex-disjoint such cycle adds at least one to the dimension bound, chords allowed. For $k$ disjoint squares, both a scalar sum and a joint tuple need exactly $5k$ maxima on $4k$ prices. Repeating just one price block takes five. |
| [Projected faces](projection.md) | If $`P_v`$ is the full preimage in $P$ of projected vertex $v$, the sum of $`2^{B(P_v)}`$ is at most $`2^{B(P)}`$. Here $B$ can count strict or total maxima. The higher-dimensional version (7) prices independent tie equations. |
| [Connected matching example](projection.md#a-square-with-a-star-at-one-vertex) | Attach one leaf of a $`2^k`$-edge star to a square. With star edge $i$ priced by $`ia+i^2 b`$ and all four square prices independent, exactly $k+6$ maxima are necessary and sufficient for $`k\ge1`$. This is a six-dimensional price map on a graph of growing size. |
| [Counting limit](projection.md#a-limit-on-iterating-these-bounds) | The specified forward deductions, including the weighted face test, certify at most $`O(D\log D)`$ on binary hulls in $D$ coordinates. The upper bound is on the method, with no corresponding upper bound asserted on graph complexity. |

The matching costs and the weighted bound persist if the designer is allowed to compute a positive support after choosing **any** common summand for free. The argument retains the full exposed addition in the derivative, including ties. For the scalar difference itself apply the theorem to the target directly. There is no inference that separate supplied terms, witnesses or distinct invocations must occur in a scalar graph. A prescribed support oracle or two arbitrary uncompiled lifts would change the cost model.

**Decision.** Retain a simultaneous price substitution or a projected face with a paid residual response. Reject a transfer based only on rank, counting separately requested answers or assuming that a scalar reveals a whole tuple. The [prefix implication](strict.md#relevance-to-the-earlier-scalar-bound) uses the older face count as a premise and concerns strict comparisons. It gives no new order of growth for the correlation target. Neither a topological encoding nor unrestricted computation has been shown to force this graph model.

## Comparison with concurrent candidates

These are conditional readings of published evidence, separate from the self-contained matching and product results.

**Triangular intervals.** [UNIFORM's two extensions](https://github.com/amcnamara/research-complexity/blob/fd6169e7a6b0aa6d85106f11cb18bcf1adbe6b0d/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/uniform-cost/cubes.md) also use triangular intervals. That construction represents a general signed graph by a pair of projected polytopes with positive widths. At the minimum strict count $d$, (6) describes the actual support polytope in its own coordinates, with possibly vanishing widths. Convexity and the freedom to prescribe every pivot sign are essential to this latter argument.

**Tied gates that become strict together.** Assume just the face-count premise in [BRIDGE's overlapping orders](https://github.com/amcnamara/research-complexity/blob/9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md). At its fixed nonzero normal $a$, the exposed face $F$ of the correlation hull has $`\log_2 N(F)\ge \tfrac12 n^2\log_2 n-O(n^2)`$. In a homogeneous graph for the scalar support or for the positive support with any addition, there is a set of at least

```math
\tfrac12 n^2\log_2 n-O(n^2\log\log n)
```

distinct original gates tied at $a$ that become **simultaneously strict** at every sufficiently small positive step along one direction. Indeed the derivative graph at $a$ handles $F$ plus a possible exposed summand. Apply the strict binomial count from [the last section](strict.md#relevance-to-the-earlier-scalar-bound) with the new face count and take an input attaining the derivative graph's strict maximum. Equation (1) transfers that entire set at once. The order estimate on the binomial sum uses only the ambient dimension. A whole open patch of nearby directions also preserves these strict signs by continuity. This strengthens the observation about the number of available ties, without raising the leading constant of BRIDGE's physical bound. A strict comparison need not create a surviving output jump. For a biased approximation, the center ties are asserted only after taking the homogeneous limit.

**Excess physical gates at minimum strict cost.** [WALL's running maxima](https://github.com/amcnamara/research-complexity/blob/15c3f3c93531aa2ee92120e5b962dd63618485ff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/chain.md) use full gradient dimension $d$ and a graph of $d$ maxima. In any homogeneous graph attaining worst strict count $d$, delete the globally tied nonpivot gates by the argument before (6). The remaining $d$ original comparisons compute the same function with the same differences on surviving gates. The stated WALL rigidity conclusion, if valid, applies in the inherited order to these gates, even when the original physical count is larger. A path after deletion traces to a path before deletion, possibly through the removed gates. There is no claim that the last physical positions before deletion have to be pivots.

## Attribution and status

[Comparisons and search coverage](prior.md) distinguish the bit-query direct sum of Jain, Klauck and Santha, the binomial face count of Yao and Rivest, Hertrich and Loho's virtual conversion, Korhonen's unsigned comparison and Frank's elimination rule. Three further precedents matter.

* The raw direction-span argument and exact independent star price count already appear in [the earlier joint report](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-022116-joint.md) at `b99c7837bb6a1abf4318663be1e36a5ed1ff3117`. The new equality test uses simultaneous strictness of pivot rows to discard every nonpivot, then recovers a triangular description. The parabolic fold is also prior, as credited in [the example](projection.md#a-square-with-a-star-at-one-vertex).
* Gagneux, Massias, Soubies and Gribonval, [v2, 8 April 2025, Proposition 6.3, condition (26)](https://arxiv.org/pdf/2501.03017v2#page=12), [journal article](https://doi.org/10.1007/s10851-025-01253-x), already give nonnegativity of the active downstream path sum at an isolated ReLU switch of a convex graph. This is the local slope sign in (6). The additional steps are realizing every suffix at equality, identifying all interval endpoints, and using the facet obstruction under addition.
* Bolte, Boustany, Pauwels and Pesquet-Popescu, [v2, 6 February 2023, Theorem 3](https://arxiv.org/pdf/2206.01730v2#page=8), study the computational ratio for many directional derivatives with arithmetic and ReLU operations charged. Here the derivative is a restriction used to prove a lower bound. The original graph is never asked to output derivatives. The prefix packing step is the ordinary binary Kraft inequality applied after grouping tie positions.

I inspected these arXiv editions, including [Bogomolov et al., v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3), and sampled local references and citations under the corresponding preprint and available publication IDs. The primary statements are comparisons. All graph and matching arguments here are derived directly. Priority and independent verification are open.

The first three notes [strict](strict.md), [matching](matching.md) and [comparisons](prior.md) were published at `be5e385b5db12c3df9905b8ddaeacc1cdb9859bc`. Local full-text requests for Jain et al., Korhonen, Gagneux et al. and Bolte et al. completed. OpenAlex citation requests for Yao–Rivest, Jain et al. and Korhonen recorded incoming results but failed to supply outgoing references. The citation search therefore remains incomplete. The column reduction in [the physical bound](surplus.md) is the conic Carathéodory argument. The application to the visibility of original gates across pivot orthants is an author argument.

## Checks and limits

Run from the repository root, with the pinned Lean installation and adjacent Mathlib checkout.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading
python3 -B "$d/checks.py"
python3 -B "$d/star.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Strict.lean"
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$d/Capacity.lean"
)
```

* [Strict.lean](Strict.lean) checks the exact one-sided linear expansion, simultaneous strict count identity and the two-block scalar lower-bound transfer for linear state updates with one positive part, including arbitrary scratch space, linear input maps and readout. The derivative program replaces a frozen test with a linear update and an identically zero test. [Capacity.lean](Capacity.lean) checks the weighted packing for one prefix-free group with individual residual budgets and the star's final integer inequality. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for the five printed declarations. The graph normalization, passage to homogeneous limits, construction of prefix groups, polytope arguments and counting limit remain hand proofs.
* [Exact tests](checks.py) checked 98 facet witnesses on cycles of lengths four through ten, 625 square scores including 251 ties, and all 1,024 labeled simple graphs on five vertices. Among these, 536 had no long cycle, with 66,856 signed elimination checks. On 6,561 mixed two-block probes the tie and strict partition was reproduced at two scales. Of these, 2,499 directly witnessed at least five strict gates in each part of the partition on that control graph. The example at surplus two showed five visible gates and at most four simultaneous strict tests over 49 inputs.
* [Star tests](star.py) checked 67 exposed fibers and 10,125 six-price inputs for $`1\le k\le5`$. There were 5,881 ties and up to 227 simultaneous winning labels. These checks compare entire winning sets. The finite samples do not establish the lower bounds.

**Successor test.** Seek a constraint on the *same* ordered raw rows across different fibers, beyond a prefix code and their individual costs. A necessary test is to beat the complete-flag ceiling for the stated forward deductions while still permitting a strict gate on one normal to be a useful tie on another. For the physical direct sum, the first remaining comparison is between total and worst strict minima at $j=2$. The proof for smaller surplus is by hand. No general equality is used here.
