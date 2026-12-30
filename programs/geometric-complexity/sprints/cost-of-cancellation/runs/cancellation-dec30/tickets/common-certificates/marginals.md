# Full continuous restrictions on any logarithmic set of selectors

There is a stronger domain control at the same cost as (14)–(15). At **every** independent weight matrix include every feasible tuple whose totals are unrestricted at any $k=\lceil\log_2 n\rceil$ selectors, with the other selectors in the inner half of the central region. The set of exceptional selectors is allowed to change at each price, with no labels supplied to the representation. In particular **every** projection onto the weight matrix and any $k$ selectors agrees exactly with that of the full continuous box. This includes full walls, their incompatible orientations and all ties on those selectors when the others are central. The extra region requires only $O(D\log n)$ inequalities for one common addition and table. This assertion is about continuous fractional assignments on the tractable bipartite graph.

## Disjoint intervals

Use the global equal part size $p$ and $r=lp/16$ with $l$ the common positive lower weight bound as in [the central region](control.md). At each selector let $d_i$ be the maximum absolute deviation of a total from half its incident weight. Require balance. Impose the following conditions on an extended cone at exact values of homogeneous binary maximum gates. We write them at unit scale. All constants multiply $\lambda$ at general scale. Only observed prices enter these gates.

```math
 \begin{aligned}
 a_i&=\min(1,(2d_i/r-1)_+),\qquad u_i=\sum_{i'\lt i}a_{i'},\qquad \sum_i a_i\le k ,\\[0pt]
 c_{ij}&=\min\big(1,\ 4(j/2-u_i)_+,\ 4(u_i+a_i-j/2)_+\big),\space
                  \qquad 1\le j\le 2k .
 \end{aligned}                                                       \qquad (23)
```
Use $2k$ ordinary full assignment witnesses at the same $X$. Denote their totals by $b'_j$. With a fixed bound $M$ on all coordinate differences require
```math
                  |b_{iv}-b'_{jv}|\le M(1-c_{ij})
                   \quad\text{for every }i,j,v.                      \qquad (24)
```
A bound such as twice the largest total at unit scale suffices. All statements are homogeneous linear requirements on the witnesses and exact gate values.

* For a requested price, at most $k$ loads $a_i$ are nonzero. Positive $`c_{ij}`$ requires $j/2$ strictly inside $(u_i,u_i+a_i)$. These open intervals are disjoint, even if endpoints coincide. Thus each slot with a positive requirement may take the actual assignment of its unique selector. An unused slot can take any assignment. This proves completeness including all boundary cases.
* Conversely, if $d_i\le r$, the central proof certifies all cuts there. Otherwise $a_i=1$, and some $j/2$ is in $[u_i+1/4,u_i+3/4]$ since this interval has length $1/2$, lies within $[0,k]$ and avoids zero. Then $`c_{ij}=1`$, so this selector has the exact totals of a feasible witness by (24). This proves soundness. No integral choice or tie-breaking assumption is made on a partially positive load.

There are $O(tm+tk)$ binary maxima, $O(kpq)$ payment inequalities and $O(ktm+D)$ other inequalities. Each maximum is charged once under reuse. Homogenize the price constraints including bounds and zero prices at scale zero. The [exact-height and scale arguments](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` give the stated cost. This identifies a sufficient common representation by a polyhedral witness on the specified family, without requiring an oracle for any of the uncovered prices.

## One common table

Add this region to $W_s$ using the sum rule in [the cone proof](../paired-slack/cone.md). This is one more family regardless of the number of possible sets of exceptional selectors. The lower bound from uniform weights and the information bound (14) survive. The same enlarged family retains the near-full probability for independent fractional payments in [the earlier control](control.md).

To include the [actual winning grid](fixed.md) as well, use $k+1$ untested marker selectors instead of one there, making the specified first left total zero at all of them. Use the sum of those $k+1$ totals in place of $`b_{i_0v}`$ in $g$. For large $n$ there are enough untested selectors. At least one marker is central in the additional region, so the same strict separation holds. All changed payments at the marker selectors are still prescribed fractions of the weights. Their costs still use one weight feature per edge. Apply the separated hull construction to the enlarged family and this grid. There is no increase in the asymptotic cost, and (15) still holds on that grid with actual fixed columns.

This shows the limitation of using complete small projections, small marginal exceptions or typical independent assignments as a substitute for the full simultaneous box. Prices with many unrestricted selectors at the same nonuniform matrix are the omitted case. The lower and upper statements concern one lift on the union, with no summation over subsets of selectors.
