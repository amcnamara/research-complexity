# Combining maxima and scalar envelope evaluations on the same input

BITS · Consequence of [the grouped probes](groups.md) and [the reflection count](reflection.md)

Suppose the graph may also call a fixed polyhedron with $`b_i`$ inequalities and free equations at call $i$. The call returns just the maximum of $`c_i(z)+v_i(z)\cdot y`$ over that polyhedron, with affine $`c_i,v_i`$ and arguments $y$ affine in the inputs and previous signals. All calls are in one fixed acyclic graph. Require finite values on actual tests. Charge a physical evaluation once even if it has many users, and charge repeated evaluations of one description separately. Put $`B=\sum b_i`$ and let $G$ count the usual physical binary maxima. For fixed $`0\lt\gamma\le1`$ in the unit-error integer test of [the grouped statement](groups.md#statement-for-review),

```math
G+(\log_2\varphi)B\ge(\gamma/2-o(1))n^2\log_2 n,\qquad
\varphi=(1+\sqrt5)/2 . \qquad (1)
```

For example, if one positive envelope minus an arbitrary convex function meets the test, then $`B\ge(\gamma/(2\log_2\varphi)-o(1))n^2\log_2 n`$ for that positive description alone. The convex function may be the support of any negative summand. Put it on the target side. At $`\gamma=1`$ this improves the elementary lift constant in [the grouped proof](groups.md#separating-two-centers) given the upper bound theorem.

**Comparison.** [The earlier value-call argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` uses vertex-face incidences and a factor $`3^{b_i}`$. [The sparse display argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/regions.md) at `b63ca8dd2a97f3987d300b82608e3486eb0328af` already supplies the perturbation method and a bound $`2\varphi^{b_i+1}`$ for one envelope after capping the lift. An extra constant per call can matter for many small descriptions. We use the hull of the normalized constraint normals directly to avoid that loss, and count on integer probes in the raw inputs after all substitutions.

## A cover for one call

For $b$ inequalities, at most $`\varphi^b`$ regions suffice, each specified by at most $b$ weak affine rows, with the **original** value affine there. Only directions of finite maximum need be covered.

Restrict the nonempty polyhedron to its affine hull. Quotient out the common kernel of the inequality normals by choosing an affine complement. All finite objectives annihilate this kernel. Drop redundant constant rows. In remaining dimension $`a\le b`$ the rows span and the polyhedron is full dimensional and pointed. If $`a=0`$, use one region. Otherwise move the origin to an interior point.

Write the inequalities as $`Ax\le c`$. Increase the right sides slightly and generically, so no $`a+1`$ boundaries meet and every basis infeasible at $c$ stays infeasible. This is possible by the finitely many strict violations and the finitely many proper affine subspaces to avoid. A finite objective remains bounded above, since the recession cone did not change. It attains its optimum at some perturbed vertex, by pointedness and ordinary polyhedral linear programming. Equivalently an original nonnegative dual multiplier bounds the perturbed objective, and an optimal face contains a vertex.

For the independent tight set $I$ of that vertex use the **old** feasible point $`A_I^{-1}c_I`$. The linear part $l$ of the objective is in the cone of the rows in $I$, so $`A_I^{-\top}l\ge0`$. Conversely those $a$ inequalities certify that the old point wins the old objective. Indeed the objective is then a nonnegative combination of tight inequalities up to an additive constant. Thus each perturbed vertex provides one weak region. Finiteness at untested arguments is unnecessary. On arguments with a component along the removed kernel, we may use the complement value as an extension, since those arguments cannot occur on a correctly evaluated test.

## Counting without a cap

Normalize the perturbed inequalities to right side one, and take the **bounded hull of their normals**. Since the normals span, this hull has dimension $a$ or $`a-1`$. In the latter case all constraints are tight at a common feasible apex, since the affine hull of the normals avoids zero. Every vertex would be the solution of $a$ independent tight equations, hence that same point. In the full-dimensional case each vertex of the perturbed polyhedron exposes a facet of the normals' hull. The active normals lie on its height-one hyperplane and include $a$ linearly independent points. Different vertices cannot produce the same facet, because these equations determine the vertex. For $`a=1`$ at most two endpoints occur, and having two requires $`b\ge2`$.

For $`2\le a\lt b`$, [McMullen's upper bound theorem](https://doi.org/10.1112/S0025579300002850), in the formula of [Burton, Theorem 2.3](https://arxiv.org/pdf/1004.2605#page=9), bounds the facet count for at most $b$ points as follows. Set $`p_b(j)=\binom{b-j}j`$ with value zero outside $`0\le2j\le b`$.

* In even dimension $`2j`$ the bound is $`p_b(j)+p_{b-2}(j-1)`$.
* In odd dimension $`2j+1`$ the bound is $`2p_{b-1}(j)`$.

Each expression is at most $`\varphi^b`$. Indeed $`p_b(j)=p_{b-1}(j)+p_{b-2}(j-1)`$ by Pascal. Thus both expressions satisfy the same recurrence in $`(b,j)`$ for $`b\ge4`$. For $`b=2,3`$ their maxima over $j$ are at most two and three respectively. Use $`\varphi^2=\varphi+1`$. The golden ratio as an asymptotic bound on lift vertices is prior work, see [Goucha, Gouveia and Silva, `2](https://arxiv.org/pdf/1610.09868v2#page=6).

## Composition

Substitute earlier affine choices in topological order. A test lying in the resulting weak region has the assigned true call values by induction. This includes any reflected test in that region, regardless of equalities, and no claim about arbitrary off-domain executions is needed. In particular, ties require no extra record. There are at most $`2^G\varphi^B`$ regions with at most $`G+B`$ rows each. Hence for the parameters of [the reflection bound](reflection.md#statement) applied to the rank chart of [the grouped construction](groups.md#parameters-and-coordinates),

```math
(m!)^M\le
2^G\varphi^B\binom{G+B+2d+1}{2d+1} A((G+B)L,d).
```

Here $L$ denotes the dyadic level count, not the coefficient in the grouped score. If $`G+B=O(n^2\log n)`$ the two combinatorial factors cost $`O(n^2\log\log n)`$ bits in total. Larger budgets already suffice, proving (1). The proof makes no assumption of a small ordinary lift for an arbitrary matching oracle. It also gives no such bound for an uncharged choice of a different description at each input or for a call returning arbitrary optimizing witnesses.
