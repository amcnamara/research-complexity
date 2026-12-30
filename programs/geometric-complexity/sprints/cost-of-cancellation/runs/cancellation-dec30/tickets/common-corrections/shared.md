# Counting-order joint rank on the same support

**Author construction.** Use [the whole support with primary face K](private.md#the-face-in-all-coordinates), including its global guard. For each fixed matching and weights use the [common prefix orders with matched labels first](routing.md). For one homogeneous graph the minimum joint correction rank on **any** constant fraction of the secondary arrays is

```math
\Theta(D\log D).
```

The lower bound allows arbitrary compatible continuations, signs and sections. For the upper bound we choose continuations jointly, even one per word per array, and can use any one section. All ambient pair coordinates are kept. The graph has $`O(D\log D)`$ distinguished gates and separate selector computations costing $`O(b\,g(B_b)+b^3)`$ in total, where $`g(B_b)`$ is the least signed support cost for one complete McCormick body. In particular the **total** here is at least cubic with separate full copies. Only the joint rank attains counting order.

## 1. A strict alternative to a branch

Treat one free side of one selector $i$. With the selector single price taken out, write the corresponding support $H$ as the maximum on that side of

```math
c+\sum_u a_u t_u+\sum_{u\lt v} y_{uv} z_{uv}.
```

Here $`t_u,z_{uv}`$ are the unit singles and McCormick pairs. The matched left single, if present on the free side, is forced to one. The constant $c$ includes the other fixed entries and $`a_u=y_u+y_{iu}+\sum_v y_{uv}`$ with $v$ ranging over **included** labels of the fixed opposite side. These are all affine in the centered prices $y$. Keep the forced label in this expression even if a support subgraph eliminates it internally.

Call the prefix-target edges mixed. Use $`x_{kj}=[y_{kj}]_+`$, the shared reading $`R_{ij}`$ and its [private allocation](routing.md#an-allocation-for-each-selector) $`r_{ikj}`$. Define

```math
\alpha_j=a_j+R_{ij},\qquad \alpha_k=a_k+\sum_j(x_{kj}-r_{ikj}),\qquad U=c+\sum_u[\alpha_u]_++\sum_{uv\ \mathrm{other}}[y_{uv}]_+.                   \qquad (1)
```

The last sum is over all other pairs on the free side. Always $`H\le U`$, since

```math
y_{kj} z_{kj}\le r_{ikj}t_j+(x_{kj}-r_{ikj})t_k,
```

the allocations to $j$ sum to $`R_{ij}`$ and each other pair is in the unit interval. This uses the true common selector of both endpoints. The upper bound alone can overestimate the support. For one mixed edge of price $-1$ and both free unary prices one, $U=2$ while $H=1$.

We give a nonnegative, continuous piecewise linear margin $\rho$. Take the positive part of the minimum of the following tests, omitting absent conditions.

* Include all $`|\alpha_u|`$, all mixed prices $`y_{kj}`$ and also $`\alpha_u`$ for a forced single.
* For every other pair include $`\max(\min(y_{uv},\alpha_u,\alpha_v),\min(-y_{uv},\max(-\alpha_u,-\alpha_v)))`$.
* For each target $j$ use its $`\delta_j,T_{ij}=-y_{ij},P^i_l`$ from [the queries](routing.md#a-continuous-query), suppressing the target index on the prefix sums. Include the maximum over allowed $l$ of

```math
\min\left(\delta_j-|T_{ij}-P^i_l|,\ \min_{k\ \mathrm{through}\ l}\max(-\alpha_j,\alpha_k),\ \min_{k\ \mathrm{after}\ l}\max(\alpha_j,-\alpha_k)\right).          \qquad (2)
```

Each inner range refers to positions in the selector order. Prefix and suffix scans give all options in $`O(p)`$ maxima per target. The other tests and all private allocations cost $`O(b^2)`$ per selector including both sides.

If $`\rho\gt0`$, take the bits $`t_u={\bf1}_{\alpha_u\gt0}`$ and their products. They respect any forced bit and attain every other-pair upper bound. At each target a successful option in (2) gives the entire price of each mixed edge to its later endpoint. The sign tests ensure that inclusion of the later endpoint implies inclusion of the earlier one. Thus its product equals the later bit. The bits attain $U$ and are feasible. Consequently the following replacement computes **exactly** $H$ on all real inputs.

```math
\widetilde H=\min(U,H+\rho).                                                     \qquad (3)
```

For positive margin the minimum strictly chooses $U$. For zero margin it returns $H$. In particular the computation used at the tested vertices will not depend on a tie in (3).

## 2. Which gates are shared

Retain the maximum trees over branches and selectors, and the outside guard. Include these, (3)'s final comparisons, the shared queries with all their inputs $`x_{kj}`$, all target hinges $`[\alpha_j]_+`$ and the other-pair hinges in the distinguished list. Each target hinge uses (1) directly from $`R_{ij}`$, with no private predecessor.

At the prefix positions let $A$ be all prefixes on a free right side, and just the matched prefix if present, else empty, on a free left side. Implement the prefix sum as

```math
\sum_{k\in A}\alpha_k+\sum_{k\in A}[-\alpha_k]_++\sum_{k\notin A}[\alpha_k]_+.                  \qquad (4)
```

Compute the first term separately from shared gates only. On the right use $`\sum_k a_k+\sum_{kj}x_{kj}-\sum_j R_{ij}`$. On the left the possible single prefix comes first, and $`r_{ikj}=\min(x_{kj},R_{ij})`$ for it. Make these extra copies in the distinguished list at cost $`O(bq)`$ across selectors. Thus this list has size $`m=O(D\log D)`$. The remaining terms of (4), their individual allocations, the tests for $\rho$ and the supplied support computations are private to each selector. No sharing of these gates outside that selector is used. This specifies the graph, since even equivalent ways of summing the same values can give different backward coefficients.

## 3. Upper bound by actual open choices

Fix an array and any open patch of positive secondary weights realizing it. At $`W_\lambda X`$ every $`\alpha_u`$ is zero on **both** free sides for each selector. Indeed the selector prices charge exactly the later endpoints, and all other contributions to the unary prices vanish. Every mixed price is positive and each query is centered on its required plateau. Other same-side pair prices are zero.

For a requested word, perturb all singles by a small common step with sign positive on included bits and negative on excluded ones. Perturb every other same-side pair similarly according to its product, leaving the mixed prices and selector-payload prices fixed. These prices are allowed in the centered chart since no selector pair is changed. The word uniquely maximizes over $K$. It was a secondary winner, each perturbed coordinate favors its box endpoint and all singles together force that binary word, including all pairs. In the designated branch the signs of $`\alpha_u`$ now give exactly its bits. The order implications hold for the before and through words, and for every dummy subset in the question. On the left they also hold for the forced bit, including a matched target at length zero. Thus $`\rho\gt0`$. This persists on an open neighborhood. When the same word belongs to two branches, both attain the global value throughout a sufficiently small open neighborhood, since $K$ is polyhedral and the vertex wins strictly over the other vertices. A persistent choice is legal.

Take open executions there. The private allocation gates depend only on the mixed prices and selector-target prices. Use the **same** arbitrarily small generic perturbation of these coordinates for all requested words of this array before a final refinement. They vary freely in the chart. A finite piecewise linear graph has open regions of fixed choices off lower-dimensional walls, with persistent equalities resolved consistently. Hence all allocations may use identical choices throughout the list, since the strict tests above persist and the list is finite. Other gates may be refined separately for the words. Equivalently take successively smaller steps from the primary to the secondary price, the word and these refinements. This produces actual incident open executions of the original graph.

Only (4)'s last two sums can send any backward coefficients into the private gates of a selected branch. The supplied graph and the margin receive zero by strictness in (3). The passed coefficients at those prefix hinges depend just on the included prefix set, which is identical before and through a target, and identical in each dummy quadruple. Allocation choices agree, so all their private coefficients agree too. Every unselected branch receives zero.

One subtle case is a word requested in both free branches. That word must have $`L=S_i`$ and full $R$. On **each** side its selected prefixes equal $A$. Then all private hinges in (4) are off and all private backward coefficients vanish whichever branch one chooses. A coincidence with the empty branch can use the right branch whenever requested there. This gives one execution per word per array, even at such coincidences.

Consequently all actual comparison columns vanish on the entire private list. The chosen coefficients span at most $m$ dimensions on the primary ties over **all** arrays. A single arbitrary linear section subtracts a matrix of rank at most $D$. This proves the upper bound. We make no claim of this upper bound for the union of every possible continuation.

## 4. Lower bound after optimizing choices

For any open continuation of a required word, the selector single derivatives force its selector at the maximum tree, just as in [the private graph](private.md#physical-scope). The support replacements use no selector singles. A private gate in another selector receives zero total incoming coefficient and passes zero, by reverse substitution. In particular **both** linear slot differences at that gate vanish on every comparison in the other selectors, even if there are hidden changes of signs within those selectors. This also follows for arbitrary convex resolutions of persistent ties. The distinction between the two slots matters for gates with reuse.

In [the signed split](split.md#3-consequences) use the distinguished labels as common. All residual slots meet at most two groups on the same-cell changes, so $L=2$. Since $`m=O(D\log D)`$, that theorem forces $`r=\Omega(D\log D)`$ on every fixed positive fraction of the arrays. This survives unlimited extra private computation confined in the same way. Together with Section 3 this proves the stated minimum. The same split forces **independent active** readings spread across many selectors in this graph, since its optimized $r$ is small enough for the residual estimate.

## 5. Deletion and size

Delete the queries, alternative (1), tests and (3), restoring the original $H$ in every branch. This removes $`O(D\log D+b^3)`$ maxima, preserves the exact global function and raises the minimum joint rank to at least $`(1-o(1))b^3`$ by [the private theorem](private.md#what-the-unpriced-target-pairs-require). With the [specified parent graphs](private.md#attaining-the-leading-order) the resulting rank is asymptotic to $`b^3`$ and both versions cost $`O(b^7)`$. More generally the change costs at most a constant factor of an architecture with $b$ separate full free-side copies, since one full-dimensional block needs at least $`b+\binom b2`$ physical maxima by the raw gradient rank bound. For the explicit separate construction the deleted comparisons include alternative strict winners. They are functionally replaceable as a collection. Deleting identical zero tags alone does not explain the comparison.

These are graphs for one and the same tractable support. The rank need not decrease under an exact simplification. No lower bound beyond counting for unrestricted redesign follows from this example.

## Checks

[Shared.lean](Shared.lean) checks the mixed inequality, order implication, other-pair equality, prefix recentering and exact strict replacement. All five report only `propext`, `Classical.choice` and `Quot.sound`. [shared.py](shared.py) compares 6,000 signed price tests with the half-grid optimum on three labels, including 4,566 strict fallbacks and 94 strict alternatives. On six labels it checks 1,896 strict endpoints, 918 increments, 15 dummy quadruples and 480 instances with prefix set $A$, recording private hinge coefficients. The allocation calculation uses [routing.py](routing.py). The full graph argument and asymptotic bounds are by hand.
