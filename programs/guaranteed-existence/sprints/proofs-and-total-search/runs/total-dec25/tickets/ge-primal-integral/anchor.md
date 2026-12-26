# One Boolean anchor for the entire list

Work on all tournaments on $m$ labels, with $`x_{ab}=1`$ when $a$ beats $b$ and $`x_{ba}=1-x_{ab}`$. A column is a conjunction of comparison literals. A row consists of all pairs incident to one label, and a cover meets every fixed pair. Pay for all fixed pairs, including those of any specified violation.

Fix an order of the pairs. Sample one tournament $A$ by independent fair orientations, once for the entire identity. There is a linear map $`T_A`$ on functions of the tournament which fixes every function of one row, including constants. For a column $W$ specifying a directed triangle with a supplied cover $S$ of size $h$, let $u$ count the labels outside $S$ required by $W$ to beat a member of $S$. For every $A$, the image has a list using **signed unit occurrences** of triangle columns. Each has just one undirected cycle, degree at most $m$, and a cover of at most $`2h`$ rows. If $`h\le K`$, the expected number of occurrences is at most

```math
B^h2^u,\qquad B=(8(K+1))^8. \qquad (1)
```

Expectation prices the list. At a fixed $A$ there is no division of coefficients. We will choose one realization.

## How the basis determines a common map

Use the [chain operators](../ge-primal-degree/chains.md) at `4d5c3abc1420e8e14105880657d43e874d532501`. For a function of comparisons covered by $C$, evaluate it with the centers in an order $`\pi=(a_1,\ldots,a_s)`$, and every other label $v$ placed in a slot after $j$ centers. The weight for this label and slot is $`b_j-b_{j+1}`$, where $`b_0=1`$, $`b_{s+1}=0`$ and $`b_i=x_{a_i v}`$ for the internal indices. Multiply by the product of all slot weights and by the path $`\prod_{i=1}^{s-1}x_{a_i a_{i+1}}`$. Sum over all orders and slots to get $`P_C`$. In particular $`P_S(W)=0`$, because every evaluation extends to a total order.

For each pair $e$ let $`z_e`$ be its indicator of disagreement with $A$. The products $`z_E=\prod_{e\in E} z_e`$ form a basis by Boolean interpolation. Greedily match the pairs of $E$ in the fixed order when both endpoints are still unmatched. Its matched endpoints $D$ cover $E$. Define

```math
T_A(z_E)=P_D(z_E). \qquad (2)
```

There is no cutoff on this definition. For $`E=\varnothing`$ it returns one. For nonempty $E$ entirely incident to $a$, there is just one matched edge $`\{a,b\}`$. In either order of these two centers each comparison between $a$ and an outsider is reproduced by telescoping the slot weights, also for the opposite orientation. Summing the two orders with weights $`x_{ab}`$ and $`x_{ba}`$ reproduces the internal factor as well. This proves the row assertion by linearity.

## Expose only the pairs queried by the matching

Scan the fixed pairs of $W$ in order. If either endpoint is matched, keep the literal unchanged. Otherwise query membership in the basis product. There are two cases.

* If the required direction differs from $A$, the factor is $`z_e`$. Match the edge and keep this factor.
* If it agrees with $A$, the factor is $`1-z_e`$. Make a match branch with factor $`-z_e`$ and a skip branch with factor one and no match.

A record at the end consists of a sign $`\epsilon`$, a product $f$ of ordinary literals and the matched endpoints $D$. The signed records sum to $W$. Every remaining unqueried literal touches an earlier match. Expanding it into basis factors could never change the sequence of matches. Thus both $S$ and $D$ cover $f$ and

```math
T_A(W)=\sum_{\text{records}}\epsilon P_D(f).
```

All possible covers here can depend on the column. Only the operator (2) must be common.

At each query a match branch occurs for sure and consumes at least one previously unmatched vertex of $S$. A skip branch occurs half the time. With $r$ unmatched members left, induction on the number of pairs left bounds the expected record count by

```math
2^{r-1}+\tfrac12\,2^r=2^r .
```

When $`r=0`$ there can be no further query and there is one record. The future independent anchor bits are fair on each branch. The two branches use the very same future bits. Linearity of expectation suffices. [Anchor.lean](Anchor.lean) proves the bound by summing over actual Boolean vectors for scans with this match budget. It also sums over any family of scans with nonnegative integer weights.

This dependence on $h$ is sharp for record counts. Take $h$ disjoint stars of $b$ edges each. One star has $`b+1`$ records if all directions agree with the anchor. The expected count is $`2-2^{-b}`$ by the same recursion starting at one. The counts multiply across the stars, so a fixed unfavorable anchor can cost $`(b+1)^h`$ and the mean tends to $`2^h`$ for fixed $h$. This example is for the scan on conjunctions. A disjoint triangle can be appended to make every input a violation.

## Realize each record by legal columns

Use $`P_S(W)=0`$ to subtract $`P_S(f)`$ at each record with its sign. For $`R=S\cup D`$ expand

```math
P_D(f)-P_S(f)=(P_R(f)-P_S(f))-(P_R(f)-P_D(f)) . \qquad (3)
```

Insert one center at a time. Each match used a distinct member of $S$ and added at most one label outside $S$. Hence $`|R|\le 2h`$ and there are at most $`2h`$ insertions in all. For clarity, the [insertion identity](../ge-primal-degree/Chain.lean) replaces $`x_{ab}`$ at an internal slot of the old path when inserting $z$ by the difference

```math
x_{az}x_{zb}-x_{ab}(x_{az}-x_{bz})
=x_{ab}x_{bz}x_{za}+x_{ba}x_{az}x_{zb}.
```

The endpoint differences vanish. Other outside placements are unchanged after summing over the two new slots, since the old cover excludes any input edge between two outsiders. For each such outside label $v$, writing $`f_j`$ for its zero or one slot value gives

```math
f_0+\sum_{i=1}^s(f_i-f_{i-1})x_{a_i v}.
```

Allowed slots form an interval, giving at most two signed summands. There is at most one if all required directions point from a center to $v$. For $`v\notin R`$ any requirement on $v$ touches $S$ and was never reversed since only matched pairs can reverse. Thus at most $u$ such labels need two. The other labels costing two number at most $`2h`$.

Each emitted column consists of a directed triangle, the remaining path segments each attached at one of its vertices, and at most one edge per remaining outside label. It has one undirected cycle, at most $m$ fixed pairs, and is covered by $R$. Counting all signed copies, allowing every order, internal position and triangle direction, and then using the expected number of records gives at most

```math
2^h\cdot (2h)\cdot 2(2h)!\,(2h)\cdot 2^{2h+u}
\le B^h 2^u .
```

Here $`2\le h\le K`$, and $`(2h)!\le(2h)^{2h}`$ suffices. This proves (1) even before cancellations within or between records.

## Exact controls

[Replay](anchor.py) imports the earlier chain code from `9318f471a171c8acfdc23f81676d5007264b76a6`. For all 216 and 46,656 pairs of partial assignments and anchors on three and four labels it compares grouped evaluation with the full basis expansion. It checks the fixed row functions on the 152 and 5,952 row cases, the triangle realization on all 16 and 11,520 triangle cases using one minimum cover each, and the expected record bound on every pattern.

On seven labels require $`0\to1\to2\to0`$ and both zero and one to beat all other labels outside this triangle. Reverse the comparison of zero and three for the second test. Both use eleven fixed comparisons and two covering rows. Both give worst record count 32 and mean $`5955/2048`$. With the agreeing anchor their merged triangle lists have respectively 38 and 50 unit terms of maximum degree seven. Three disjoint four-edge stars give worst count 125 and mean $`29791/4096`$. These are counts for this construction, without optimality claims.
