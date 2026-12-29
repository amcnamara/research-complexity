# A sequential upper bound with changing image coordinates

**PRIOR · compare · candidate.** Use the same input model as [the reviewed interval proof](https://github.com/amcnamara/research-complexity/blob/ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-images/review.md). Fix $n$ binary columns $`A_i`$ of height $`O(n)`$ and one mark $v$. On the raw permission bits alone require exact span membership on the entire weight interval $`[a,a+g)`$ with $`1\le g=O(\log_2 n)`$. Permit arbitrary nullity and no validity inputs. Fix a column order. Define

```math
 L_i=\mathrm{span}(A_1,\ldots,A_i),\qquad
 R_i=\mathrm{span}(A_{i+1},\ldots,A_n,v),\qquad
 B=\max_{0\le i\le n}\dim(L_i\cap R_i).
```

Then one **complete** binary positive trial with error at most $`2^{-16u}`$ at each required mask, $`u=\lceil\log_2(n+2)\rceil`$, costs at most

```math
             n(B+1)^2 2^{2g+O(\sqrt u)} .                            \qquad (6)
```

One outer majority gives a deterministic circuit of size $`n^2(B+1)^2 2^{2g+O(\sqrt u)}`$. This gives a power saving on orders with $`B\le n^{1-\eta}`$ for any fixed $`0\lt\eta\le1`$. For example the trial exponent before the width factor is at most $`3-2\eta`$. The restriction is on the matrix and scan, independent of the masks. The bound remains polynomial for growing polynomial $B$ where listing the boundary vectors would be exponential.

## What the prefix actually has to retain

For the actual permission word let $P_i$ be the span of its permitted columns through $i$. Keep the mathematical space $`W_i=P_i\cap R_i`$. At a step let $J$ be zero if the column is disabled and its span otherwise. Then

```math
        W_i=(W_{i-1}+J)\cap R_i .
```

Indeed $`J\subseteq R_{i-1}`$ and $`R_i\subseteq R_{i-1}`$, so subtracting the new contribution from any desired member leaves an old member in $`R_{i-1}`$. Finally $`v\in W_n`$ is precisely the required bit, also for a zero mark. If the mark is outside the full span one can output zero immediately.

Use a fixed basis simultaneously adapted to the increasing $L$ and decreasing $R$ chains. To see existence, reverse the latter chain and add zero and the whole ambient space as endpoints of both chains. For each intersection of a member of each increasing chain choose a complement to the sum of the two intersections with just one index decreased. Take bases of these complements. They span each intersection by induction. Their cardinalities add to its dimension by telescoping, since the two smaller spaces intersect in the space with both indices decreased. Hence the resulting vectors give the asserted basis.

Write $`E_i=L_i\cap R_{i-1}`$. The active coordinates of $`W_{i-1}`$ lie in $`L_{i-1}\cap R_{i-1}`$, a coordinate subspace of $E_i$ with codimension at most one. Opening a new coordinate uses a zero in the old vectors. Add the current column inside $E_i$, whose dimension is at most $`B+1`$. Then $`L_i\cap R_i`$ is a coordinate subspace of $E_i$, again with codimension at most one. Thus after the addition we may have to intersect with the kernel of **one known coordinate** and discard it forever. All coordinate changes are wiring, insertion of a known zero or discarding a verified zero. Use the same underlying random maps on this fixed basis throughout, simply omitting inactive zero coordinates.

The deletion is a **constraint**. Just projecting away a coordinate would identify a vector with a nonzero deleted bit with its truncation, which could create a later false hit.

## States at the two stages

Use the rank argument and full destination tables of [the basic construction](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#invariant-before-compression) pinned for [review](https://github.com/amcnamara/research-complexity/blob/ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-images/review.md). We give the changes explicitly. Let

```math
    k=B+1,\quad f=\lceil\sqrt{40u}\rceil,\quad
    t=f+6,\quad q=g+t+f+6,\quad b_0=16u+1.
```

Use one random linear map $C$ from image vectors to $k$ bits and $`b_0`$ auxiliary lists $`D_j`$ from $t$ to $k$ bits. Use $`b_0`$ independent linear label maps on image and auxiliary pairs to $q$ bits. In each stage let $W$ be the actual current space, $`\rho=\dim W`$, $p$ the actual count of permissions so far, and $`w,r`$ the count and rank indices. At an active slot require

```math
         0\le p-w\lt g,\quad \rho\le r+p-w,\quad r\le\rho+t.
```

The true slot $`(p,\rho)`$ must remain active. In each slot store the zero and $k$ unit names $R$. At list $j$ their fibers are

```math
        \{(Y,z): Y\in W,\ (CY+D_j z)_{[r]}=R_{[r]}\}.
```

Use [the two flag guarantees](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#data-and-two-guarantees) on all maps and lists. At a label, presence and both possible values of each coordinate are bounded by the true table individually. At the true slot the table equals the true table. Inactive sources contribute nothing. [The live residues](counts.md) suffice in place of all unary prefix and suffix tables. The count guard applies at the addition. The deletion keeps its count unchanged.

For a fixed mask the trial needs the following events on both stages for every position. The projected rank on a true space is at least $`\min(r,\rho)-f`$ at every row count. At $`r=\rho`$ some list is onto. For every candidate $`\rho\le r+g-1`$ and every list, a strict majority of label maps are injective on the homogeneous fiber. The latter's dimension is at most $`g-1+t+f`$. By [the rectangular and label bounds](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#simultaneous-events) the combined error probability is at most

```math
      4\cdot 2^{2u}(4\cdot2^{-40u}+2^{-6b_0}+b_0 2^{-2b_0})
                      \le 2^{-16u}
```

for sufficiently large $n$. All spaces used in these events depend only on the fixed mask. Neither a count nor a good map is supplied.

At the empty prefix use the exact tables with $`Y=0`$ and arbitrary $z$. In the open coordinate space perform [the original addition](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#a-step-of-the-circuit) on vectors of length at most $k$. Skip is free to try. Inclusion needs permission. Holding rank upon inclusion requires the old membership test for $`A_i`$, and increasing rank by one uses the shared correction for $`\lambda CA_i+D_j c`$ and the extra projected equation. Disallow rank above $k$. Membership of a fixed vector $V$ uses addition of unit tables from zero to $CV$, testing the full active coordinates for $`(V,0)`$, voting over label maps for each list, then OR over lists. This is sound on **all** active slots and complete at the true one. Recompute activation including the single-list unit coverage guard before the deletion. If there is no deletion use the resulting state directly.

## Detect and implement a rank decrease

Let $`\phi`$ read the coordinate to delete. At every active intermediate slot, for each list test if any stored name has a complete row with $`\phi(Y)=1`$. Vote over maps within a list and take OR over lists. A good old map can report such a row only for an actual member of $W$. Hence success proves that intersection with the kernel of $`\phi`$ decreases the true rank by one.

At the true slot this test is exact. Indeed for an onto list the union of the fibers of zero and the units spans the whole domain $`W\times\mathbb F_2^t`$. Lift the units, subtract a matching sum of their lifts from any point and use the zero fiber for the remainder. Thus a nonvanishing coordinate must appear somewhere and every good map sees it. This proof would not justify testing the zero name alone.

Try keeping rank unconditionally, and also decreasing $r$ by one if $`r\ge1`$ and the test passed. In both branches the new lower bound $`\rho'\le r'+p-w`$ holds. For a fixed true destination rank $`\rho'`$ all candidates before the coverage guard lie in $`[\rho'-g,\rho'+t+1]`$. Thus the same modulus $`g+t+2`$ as at addition separates all distinct rank meanings even before the guard. Shift one-hot rank flags on the decrease branch. The true path uses the decrease exactly when needed, and needs no positive test of vanishing.

To update the entries, fix a destination list $j$, a new auxiliary value $c$, an old list $l$, and the old index $r$. The correction for all names is

```math
                        D_j c+\lambda e_r .
```

On the decrease branch try both bits $`\lambda`$. On the other branch just use $`D_j c`$, also at zero rank. Select the two possible signs of the unit $e_r$ using the old one-hot rank flags. Form the correction once from the old zero and unit tables by the positive addition rule. Add it to each destination name $R$. Require an old complete row with auxiliary part zero and with $`\phi(Y)=0`$. Drop the zero coordinate, attach $c$ and route to each destination label. Take OR over the two choices and the new auxiliary values, then strict majority **per output bit** over old maps before taking OR over old lists.

Every genuine contribution obeys the first $`r'`$ equations of the desired fiber and lies in the restricted space. Conversely at a true predecessor take an onto old list. Every desired new pair comes from $`(Y,0)`$ in the old domain. On a decrease the discrepancy in row $r$ specifies which $`\lambda`$ to use. On a hold all projected equations still agree. The onto old list supplies every required partial sum, so every good old map supplies the destination pair even if its new label collides. The vote proves both guarantees for every list. This change of lists is important. At the new width a list can become onto even if it did not cover all the old names.

OR allowed contributions per slot. Require some incoming branch and one destination list covering all units before releasing the tables. This bounds $`r'\le\rho'+t`$ because the first $`r'`$ rows are then attained on a space of dimension $`\rho'+t`$. The true pair survives. The final OR of mark tests includes every active slot. Only the true slot needs completeness.

## Physical price

There are $`O(g(g+t+2))`$ slots per stage. In one slot selecting row coefficients, the rank unit and two signs of every moving constant costs $`O((k+b_0 t+1)^2)`$ by OR over the one-hot rank flags, once before using the names. For each fixed choice of lists, maps, branch and auxiliary value, building a shared correction takes $`O(k)`$ table additions, and joining it to all the names takes $`O(k)`$ more. Each costs $`O((k+t)2^{2q})`$, by scanning pairs of labels and sending each possible sum bit to its predetermined destination. Routing the filtered rows to all new labels, with labels recomputed from the active coordinates, costs $`O(b_0(q+1)(k+t)2^{2q})`$ per name. The violation test scans all names once per map and list. Activation, rank flags, label votes by binary threshold gates, final membership and all input guards fit these counts.

Thus the trial costs $`O(nk^2 u^{O(1)}2^{t+2q})`$, including [count control](counts.md). Since $`t+2q=2g+5f+30`$, this proves (6). Majority over $`2n+1`$ trials permits union over all masks. Its own triangular table costs $`O(n^2)`$. These prices include all gates, with no charged complements because only positive gates were used.

[Roll.lean](Roll.lean) checks the state identity, nonzero detection from a spanning set, spanning by fibers, the dimension loss and bounds on pre-activation indices. [forget.py](forget.py) tests the change of auxiliary list and both possible last-row values on exact sets. The statistics and scope are in the handback.

## Guards and tests at short coordinates

For precision, the maps $C,D_j$ have $k$ **output** bits even when their input coordinates in the ambient basis have a larger range. Only $k$ coordinates of an input image can be nonzero at a given step. When testing the next column we use the **open** space $E_i$, padding old vectors with zero there. Even an impossible incoming column outside the previous boundary is compared on every one of these coordinates. For copying and rank increments gate every bit by source activity and branch permission. In particular a rank selector has both signs of all coefficients available on an active source from the one-hot index. A destination with no incoming branch has no one-hot index and contributes nothing.

The [packed addition bounds](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#pack-the-rank-axis-without-circularity) use that the true rank goes up by zero or one, and the new index by zero or one, before the guard. At deletion the rank goes down by zero or one. By the successful decrease check a lower index is used only when the true rank goes down, so $`\rho'\le r'+p-w`$ and $`r'\le\rho'+t+1`$. In either operation the pre-guard range has diameter at most $`g+t+1`$. The corresponding modulus separates all possible indices without assuming successful activation. The true paths use the unchanged rank also at zero. At an onto predecessor, any repeated or zero unit in a correction sum still has a preimage. On another list, a missing summand may give a strict subtable. This is compatible with soundness.

[forget.py](forget.py) uses all sixteen subspaces of three bits, eight projections to three bits, all four rank indices, each deleted position and a one-bit auxiliary space with four possible maps. It tries both exact and selected partial tables when they pass the predecessor coverage guard. Of 3,265 tested branches, eight gave strict subtables and 269 failed destination coverage. Among 354 exact true-rank transitions with a passing true destination, 93 enabled a formerly noncovering list. Freezing each list as its own predecessor lost entries in 104 cases. Fixing the discarded right-side bit by forbidding the unit shift lost entries in 237. Testing violation on the zero name alone missed eleven true drops at exact true sources. These comparisons concern local guarantees. They do not assert that the modified rules would fail on the final mark on all possible implementations.
