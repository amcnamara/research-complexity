# One interior interval of one connected permission graph

**PRODUCT · circuit · candidate.** Write $w$ for the **number of weights**, so the endpoint difference is $`w-1`$. On the full free permission cube a monotone decision on **one** suitably interior interval per order would suffice for a growing saving on the full physical host at some fixed polynomial degree. The implication preserves the number of weights, uses one copy of that circuit and changes the order. Existence of the required circuits stays open.

## Model and placement

Use the [brief](../../../../SPRINT.md) and [fixed family](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. All Lift2 links below use this pin. The labelled graph, requests, matching, split trees and singleton charge at the first core vertex precede every circuit choice. On $`P=16v`$ physical bits with $`\ell=\log_2 P`$, accept the whole upward closure $U$ of coherent binary rows and reject the whole downward closure $V$ of common two-entry table words satisfying the charge equations. Error is zero, with other answers free. Count physical binary AND and OR and unary NOT once each including shared producers and any input complements. Constants, inputs, wires, fan-out and depth are free. Circuits are nonuniform.

Take a connected expanding induced set of $`T=\Theta(P)`$ skeleton owners from the packing. Let $G$ be its socket graph, retaining cycles and internal links. Write $J$ for the socket count and $`M=\sum_u q^{\deg_G u}`$ for the number of tuple permissions at the original $`q=2^{32784}`$. Both counts are $`\Theta(P)`$. The graph is subcubic with constant positive edge expansion. Indeed, for a smaller side of size $s$ with boundary $b$, at most $`b/2`$ owner cycles split. Rounding by one representative per cycle leaves at least $`s/L-b/2`$ owners on each side for cycle length $L$. At most $`b+\Delta b/2`$ owner links cross after rounding, for skeleton degree bound $`\Delta`$. Apply owner expansion.

The [direct test](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a` defines $`F_G`$ on **all** $M$ bits. Choose binary coefficients on allowed tuples, matching the two endpoint sums for each edge and each label. Require odd total at one socket. Summing over labels propagates odd totals to every socket. Accept exactly when feasible. This is single-column binary span, with at most four ones in each column and a unit target. Its positive weights run from $J$ to $M$, since one coherent choice attains $J$ and additions preserve feasibility.

Use the [core placement](../../reports/2026-12-29-003129-core.md#what-each-permission-word-means) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. For any fixed physical margin $`\epsilon\gt0`$ with nonempty interior, take the core path constant and then the positive fraction $`T/P`$ small enough. Keep **one** piece from the winning set, fixed for all locations. With $z$ used physical vertices we can require $`15z+M\le\epsilon P`$. One source forces the unit through the existing core path. The direct equations give $U$ on success and affine inconsistency gives $V$ on failure even with unrestricted exterior padding. All images satisfy the [residual condition](../../reports/2026-12-29-000129-remaining.md) at `650a92ed60cd5d5a827a8dcf55d6049786919779`. A missing path equality gives feasibility in every tested region, while no allowed source response fits a region.

At zero permissions and minimum exterior padding the physical weight is $`v+e`$, with $`0\le e\le15z`$. Exterior increments range from zero to $`15(v-z)`$. To send a permission band $`[a,a+w-1]`$ into any given band $`[b,b+w-1]\subseteq[v+\epsilon P,P-\epsilon P]`$, choose increment $`b-a-v-e`$. The margins give both inequalities. Each permission changes one port once. Hence one physical monotone test on that band gives one permission test at no extra cost. This use of the core needs no modified sampler.

## Finite comparison

Let $`S_G(a,w)`$ be the minimum monotone size agreeing with $`F_G`$ throughout the indicated band. Use [the span convention](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md#precise-quantifiers) for $`H(n,w)`$, the worst such minimum over targets, $n$ binary columns with one independent input each and intervals of at most $w$ consecutive weights anywhere. Let $`H_h(n,w)`$ restrict to at most $h$ nonzero column entries. For fixed $`\delta\gt0`$ and

```math
 J+\delta M\le a\le a+w-1\le M-\delta M,
```

there is a family constant $`c\gt0`$ such that, at all large orders,

```math
\begin{aligned}
 S_G(a,w)&\le H_{4M}(M,w),\\[0pt]
 H_h(n,w)&\le S_G(a,w) &&\text{if } n+h\le cM/\log_2^2 M,\\[0pt]
 H(n,w)&\le S_G(a,w) &&\text{if } n^2/\log_2(2n)\le cM/\log_2^2 M .
\end{aligned}
\qquad (1)
```

The first inequality holds even without the margins. In the reverse direction the same circuit covers every source and interval separately by wire substitutions. This does not make the matrix an input.

**Proof.** The first inequality follows from the direct equations. For a nonconstant source write $`\sum_i A_i y_i=t`$ with $`y_i=1`$ allowed only if $`x_i=1`$. Use the [affine graph and elementary routing lemma](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#from-columns-to-a-graph-of-local-affine-relations). A unary leaf for each $i$ always allows zero and has its one entry controlled by $`x_i`$. Give unused variables an unconstrained partner. Equality trees split repeated uses. Ternary parity trees impose the equations. Empty true rows can be dropped, and an empty false row makes the task constant. Subdivision removes parallel edges. The cost in vertices plus edges is $`O(n+h)`$. Alternatively compress dimension to at most $`n+1`$, share all subset sums within groups of $`\lfloor\log_2 n\rfloor`$ variables for $`n\ge2`$ and use one sum per group per output. Including occurrence splitting this costs $`O(n^2/\log_2(2n))`$.

Embed this simple subcubic graph by subdivision in $G$. In the elementary proof the used sets lie in the terminals and the walks of length $`O(\log J)`$ per edge. Thus only $`O(J/\log J)=o(J)`$ sockets are used, taking $c$ small enough since $`J=\Theta(M)`$. Label participating edges with just zero and one. At used sockets permit exactly the listed affine binary relation, putting zero on every unused incidence. Subdivision sockets impose equality. At every unused socket require the zero tuple to be enabled and leave **every other permission** there freely adjustable.

A solution gives a coherent row with zero elsewhere. Conversely a feasible coefficient choice has odd total at every used socket. Taking the label-one marginal of each participating edge therefore produces a single common binary value satisfying each local affine list. Indeed an odd binary sum of its tuples satisfies every defining equation. Unused sockets cannot repair a contradiction in those lists. This last step is essential because a general positive permission word need not contain a coherent logical row.

Thus the substitution has weight

```math
 B+|x|+|Y|,\qquad B=J+o(M),\quad N=|\,\text{padding positions}\,|=M-J-o(M).
```

Here $Y$ is any subset of those $N$ positions, independently of $x$. Each source wire occurs once. For an interval starting at $r$ fix $`|Y|=a-B-r`$. Both margins hold since $`n=o(M)`$. Constant predicates need only constant output. This proves (1).

**Quantifiers.** Along all sufficiently large host orders, a fixed exponent at one such band per order with $`w\to\infty`$ is equivalent to a fixed exponent for **all** binary span intervals of some diverging width, hence also for all permission intervals. For example choose a host with $`P=\Theta(n^2\log_2(2n))`$ sufficiently large in (1), and in the reverse direction take $`n=M`$. Along a subsequence take $`n=\lfloor c'\sqrt{M/\log_2 M}\rfloor`$ for small $`c'\gt0`$. In returning from a span subsequence use any large allowed host with $`M=\Theta(n)`$ and $`M\le n`$, adjoining zero columns pinned off. In either direction widths can be shortened to $`o(\log n)`$ while still diverging. These are existence statements. A specified growth law uses the actual rescaling in (1).

## One copy back on the whole host

Now $P$ denotes the **receiving** host length. Choose a supplying graph of the stated kind at a larger order with $`M=\Theta(P\ell^2)`$, taking the multiplier large enough for $`6P\le cM/\log_2^2 M`$. On the receiving host give port $z$ of vertex $u$ the column

```math
 c_u e_*+\sum_{e\ni u} e_{e,z_e}
```

and use target $`e_*`$, where $`c_u`$ is the fixed charge. There are at most $`5P`$ entries equal to one. A coherent row sums to the target. A linear functional with value one there and annihilating the enabled columns is exactly a covering collection of two-entry tables. Basis extension gives such a functional precisely when the target is outside the span. This is the [total extension](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md#removing-and-reinstating-the-cuts) agreeing with both full closures.

Apply the sparse construction once. Unlike a fixed wire substitution on one band, the following step computes the padding from the **actual** input. Put

```math
 R=\left\lceil\frac{P-v+1}{w}\right\rceil,\qquad
 k=\lceil\log_2 R\rceil,\qquad K=2^k.
```

Below weight $v$ return zero by an AND with the positive threshold at $v$. On all other inputs take $`r=\lfloor(|x|-v)/w\rfloor`$, from zero through $`R-1`$. Choose the padding weight $`a-B-v-rw`$. Thus the one circuit sees weight $`a+((|x|-v)\bmod w)`$, including the last partial interval.

Here is the separate physical price, with $`1\le w\le P`$.

* All raw thresholds cost at most $`P(P+1)`$ binary gates by the prefix recurrence. Use a complete binary search tree with $K$ leaves and constant false comparisons for nonexistent ranks. At each depth AND each live-node flag with the raw threshold at $`v+w j`$ for the start $j$ of the right half. OR these terms to obtain the next digit, then negate **once**. AND the two signs separately with each parent flag to obtain child flags. Exactly one node is live, starting at the root. This costs at most $`4(K-1)`$ binary gates and $k$ NOTs. The search is immaterial below $v$.
* Feed the complement of digit $i$ of $r$ to $`w2^i`$ distinct padding positions, counting from the low bit. Set $`a-B-v-w(K-1)`$ others high and the rest low. The total number high is exactly as required. Both ends fit by the margins, since $`wK=O(P)`$ and $`P=o(M)`$. Repetitions cost only fan-out.
* With the final guard, total physical size is at most

```math
 S_G(a,w)+P(P+1)+4(K-1)+k+1 . \qquad (2)
```

Consequently a polynomial answer for these widths gives $`k=\ell-\log_2 w+O(1)`$ at one fixed degree. On a subsequence of suppliers choose $`P=\Theta(M/\log_2^2 M)`$ sufficiently small, rounded to an available multiple of sixteen. The result then holds along a subsequence. For the literal $`P^8`$ cap, (2) must fit in it. A fixed supplying exponent strictly below eight suffices eventually. A bare $`M^8`$ guarantee does not imply that slack. Nor would a single arbitrary unrestricted separator with a growing saving give monotone circuits on raw weight bands by this proof.

## What the comparison uses

[Earlier central padding](https://github.com/amcnamara/research-complexity/blob/0973310e48aeda02d2b3d6c5df159930118f523f/metrics/2026-12-25-circuits/central-bands.md), [the global comparison equivalence](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md) and [programmable selection](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-bin-phases/converse.md) already relate intervals to saving NOTs. The extra step here is that the free positions of **one fixed connected permission instance** simulate all the required sparse configurations while retaining a linear number of independently usable padding positions. The complemented digits alone drive that padding. No family of separate tests for the different starting weights is assumed.

The first failed premise for designated rows and columns alone is completeness on padded words. Coherent permission rows have weight exactly $J$ and can be absent throughout the band. Even if one imposes all the original table-column rejections there, constant zero then suffices on that restricted comparison. The core transfer in the other direction is valid precisely because it labels every completion. All reductions here are hand proofs subject to the graph and placement assumptions.
