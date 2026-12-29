# Charging an arbitrary residual answer on the common comparisons

Keep [the common selection](signed.md) for one pair $`(A,B)`$ of screens. They may be unate in neither variable, share all available gates and change arbitrarily along the lines. Let $G$ be any raw circuit correct whenever $`A=0`$ and $`B=1`$ inside the earlier disagreement. Require correctness only on promised signs. Use at most $`P^8`$ physical gates in each circuit. The theorem applies in particular if their union, including any reused producers, has that size. We also allow the more generous separate budgets as an obstruction. Choose any order of the actual NOTs of $G$. The auxiliary choices in (5) precede $G$.

**Claim.** There is a single descending data chain of $s$ steps from top, lowering one data task to a coherent row at a time, and one opposing data column per step, such that at every step $i$

```math
 \frac{d_i}{m^2}
 +\frac{\sum_{b=1}^m r_A(X_i,b)+\sum_{a=1}^m r_B(C_i,a)}{m^2}
 +\frac{2e}{m}\ \ge\ 1 .                                         \qquad (7)
```

Here $`X_i`$ is the new positive data word. The negative $`C_i`$ uses the opposing column instead of that row. Every earlier and later data task has exactly the same exterior assignment for both signs at this step. The term $`d_i`$ counts interior grid points at which $G$ has a strict record drop **and** $`x_{ab}(X_i)`$ belongs to the new disagreement. This last word is a genuine positive on which $G$ must answer one. The previous positive need not lie in the new disagreement.

## Proof with all copies charged

At step $i$ fix the current exterior, with the fresh data task still at top. For every interior grid point $`(a,b)`$ take the [positive guard](signed.md#proof) of $G$ at its actual record on this current input. Use the same record threshold for all local permissions at this grid point. All these inputs are below or equal to the current word for that point. Thus the guard can accept only at record equality and with $`G=1`$.

Among the finitely many columns of the current task choose $`C_i`$ maximizing the number $`q_i`$ of interior points with $`B=0`$. For **every** column, $`A=0`$ by soundness. Where $`B=1`$ the actual $G$ must reject, and so does its guard. Consequently at most $`q_i`$ guards accept on any column. Count the guards with a positive threshold for at least $`q_i+1`$ successes, using constant zero if $`q_i=m^2`$. This is one auxiliary positive circuit on the current data permissions. Its binary cost is bounded by

```math
 m^2 P^8+O(m^4)\lt P^{14}
```

eventually. Indeed each guard substitutes constants and wires in one complete copy at cost at most $`P^8`$, and sequential unary thresholds need $`O(m^4)`$ gates even without sorting. This is a hardness comparison on one local task. These copies are **not** extra uncharged gates in $G$ or in a proposed full implementation.

Since this threshold rejects every column, it misses some coherent row by [the task bound](banks.md#geometry). Choose that row for $`X_i`$. At most $`q_i`$ guards accept. Where $`A=0`$ on $`X_i`$, one has $`B=1`$ and $`G=1`$. Every such point with no strict drop contributes an accepting guard. Hence

```math
 d_i\ \ge\ m^2-\#\{(a,b): A(x_{ab}(X_i))=1\}-q_i .
```

Apply (5) to $`X_i`$ and $`C_i`$ respectively and add over the other index. This gives (7), allowing the next choice with this updated data word. No independent choice of a data row for each grid point was made.

## What transfers

Let $`R_A`$ be the maximum over positive data words of the average of $`r_A(X,b)`$ in $`b=1,\ldots,m`$. Define $`R_B`$ analogously on negative data words, averaging $`r_B(X,a)`$ in $a$. These are actual record counts on the selected comparisons. Put

```math
 \zeta=1-\frac{R_A+R_B+2e}{m}.
```

If $`\zeta\gt0`$, some **one** grid point has at least $`\lceil\zeta s\rceil`$ strict drops ending on true positives of the new disagreement. Sum (7) over steps and average over the grid. The records at those endpoints are distinct since the whole data chain is descending at that fixed point. Including the initial record for the numerical bound,

```math
 2^{k_G}\ \ge\ 1+\lceil\zeta s\rceil .                          \qquad (8)
```

Thus even a constant surviving proportion gives $`k_G\ge\ell-L-O(1)`$ under the three lower premises. A vanishing proportion loses $`\log_2(1/\zeta)`$ up to rounding. If $`2^{k_G}=o(P/\ell)`$, the two screens must spend at least $`(1-2\tau-o(1))m`$ changes in the combined sense above. This is a necessity on **these** placements, irrespective of the total number of NOT gates in the screens. It applies as well after physical minimization so long as one has the stated outputs. One may take the original pair plus the positive tests as the earlier disagreement throughout.

A direct sufficient condition for a constant surviving proportion is $`2^{k_A}+2^{k_B}\le(1-3\tau)m`$ for the numbers of physical NOTs used for the two screens. A less restrictive condition for circuits with many inversions is the corresponding bound on actual average changes. There is **no** claim that a large number of changes in a record gives useful decisions. The estimates are one-way. If outputs are monotone along the relevant lines and (6) holds, one has the stronger [entire product at the same corner](signed.md#when-one-entire-product-survives), even when the two separate bounds would sum to more than $m$.

For a single decision with no exposed tests one may take constant $`A=0,B=1`$. This recovers only the ordinary order of the lower bound. Both $`P/\sqrt{\ell}`$ and $P$ exceed the number of steps available. Even the rival upper value $`\ell-L+O(1)`$ permits an arbitrary constant multiple of $`P/\ell`$ records. These estimates do not yield either midpoint or exclude a raw solution at the rival upper cost.
