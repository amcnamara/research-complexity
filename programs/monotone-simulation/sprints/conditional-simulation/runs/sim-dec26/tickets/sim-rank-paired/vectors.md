# Keeping many labelled weights between fixed targets

At one vertex, let $`w_j\in\mathbb R_{\ge0}^s`$ list the contributions of edge $j$ to all weighted degrees being observed there. Assume their linear span has dimension at most $r$. The number $s$ and the ratios between positive weights are unrestricted. All vector inequalities below are coordinatewise.

We want common targets fixed *before* deciding which of many possible edges are initially present or will be inserted. Two different uses of the same target are essential. A deletion must cost at most its direct edge contribution measured at the target. An insertion must gain at least that contribution measured at the target. A one-sided bound on the observed weights would not supply both.

## Preparing disjoint sets of helpers

Take a maximum absolute determinant basis of the remaining vectors, in any coordinates of their current span. Remove its indices and repeat. Use an empty basis in dimension zero. Every later vector has an expansion in each earlier basis with coefficients of absolute value at most one. Indeed replacing a basis column by the vector multiplies the determinant by the corresponding coefficient. This is the [barycentric spanner argument of Awerbuch and Kleinberg, Proposition 2.2](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4), applied in successively smaller pools. In particular the sum of an earlier basis dominates every later vector since all entries are nonnegative.

Reserve a subsequence of these bases, using only available helper indices. The **data** indices are disjoint from all removed bases. Consume the reserved bases in **reverse** order. Thus every unused reserved basis can express any data vector and any vector already used. Greedily removing bases is just a finite existence proof. There is no demand for a circuit to find the bases or an expansion.

Two such unused bases absorb a discrepancy $`\alpha w`$ with $`0\le\alpha\le1`$ and $w$ a data or previously used vector. Starting with coefficient $`1/2`$ on each basis vector, subtract $`\alpha/2`$ times its expansion coefficient for $w$ in that basis. Each coefficient remains in $`[0,1]`$. The combined change is exactly $`-\alpha w`$. Separate pairs of bases handle separate discrepancies.

Given a fractional assignment on any new set of helper indices, preserve its vector sum while leaving at most $r$ coefficients strictly between zero and one. If there are more, take a nonzero linear dependence on those vectors. Move the coefficients along the dependence to the first boundary of the cube. This preserves the sum and reduces the fractional count. Repeat to termination. Only indices of coefficient one are actually inserted. Save the strictly fractional coefficients as pending. No fractional edge is present in the graph.

## One initial calibration and many advances

Fix an upper bound $M$ on the number of possibly present data edges, a nonnegative fixed offset $F$ from other edges, and $J$ advances. Preassign the following reserved bases in the specified reverse order.

* Initially use $`2M`$ bases, with union of indices $`B_0`$.
* For each advance $`i=1,\ldots,J`$ use one whole basis $`A_i`$ and $`2(r+1)`$ further bases with union $`B_i`$.

Writing $`w(S)=\sum_{j\in S}w_j`$, set

```math
T_0=F+\tfrac12 w(B_0),\qquad
T_i=T_{i-1}+w(A_i)+\tfrac12 w(B_i).
\qquad (6)
```

Let $`D_i`$ be the actual vector after $i$ advances, including all currently present data edges and inserted helpers. There is a response to **every** initial subset and to **any** sequence adding at most one fresh data edge per advance, including empty additions, such that

```math
D_i\le T_i,\qquad
D_{i+1}-w_e\ge T_i
\quad\text{for any one present data edge }e,\qquad
D_{i+1}\ge T_i.
\qquad (7)
```

The subtracted edge is a temporary deletion, restored for the next advance. The actual sequence with the edge retained only adds edges.

**Proof.** At initialization absorb each present data vector in two of the initial bases, leaving unused pairs half filled. Apply the fractional reduction on $`B_0`$. The invariant is

```math
T_i=D_i+\sum_{j\in P_i}\alpha_jw_j,\qquad
|P_i|\le r,\quad 0\lt\alpha_j\lt1,\qquad P_i\subseteq B_i.
```

At the next advance fully insert every pending helper and the whole basis $`A_{i+1}`$. This already dominates $`T_i`$ even after the temporary deletion because $`w(A_{i+1})\ge w_e`$. Include the new data edge if any. Relative to $`T_i+w(A_{i+1})`$, the excess is a sum of at most $`r+1`$ discrepancies, namely $`(1-\alpha_j)w_j`$ for the pending helpers and one new data vector if present. Absorb them using the paired bases in $`B_{i+1}`$ and reduce only the new fractional coefficients. This gives the invariant at $`i+1`$. No previous integral choice has been changed. This proves (7).

The initial helper count is at most $`2Mr`$. An advance uses at most

```math
C_r=r+r+2r(r+1)=2r^2+4r
```

new helpers, in addition to the possible data edge. The construction uses $`2M+J(2r+3)`$ bases. If the data vectors vanish, empty bases give exactly the same inequalities.
