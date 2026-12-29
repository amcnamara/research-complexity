# Two circuits for the same group lists

Use the [erasure test and full physical model](erasure.md). There are $m=\Theta(P)$ disjoint stars where both implementations hide the chosen two symbols on the matches. The first has just one actual NOT word throughout the test, even on all deletions. The second keeps the choices hidden through the blank queries as well. It realizes exactly $m+1$ actual words on the test and a different sign fall in each of the $m$ gaps. Both compute the same total decision at size $O(P^6)$ with at most $`\lceil\log_2 P\rceil-17`$ NOTs. This proves sharpness on these tests. It leaves open the price of an optimal decision on the full promise.

## The common decision

Pin the [64-cycle grouping](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets), [width-seven construction](../l3-window/proof.md#price-including-selection), [review](../l3-review-windows/review.md) and [earlier star implementation](../l3-mixed-cuts/stars.md) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736`. At each group list the boundary strings admitting a choice of all its internal edge bits using enabled tuples. Demand live lists and a common crossing assignment in their binary affine hulls. A coherent row suffices. Each two-entry table is affine. Summing covering equations in a group cancels the internal contributions, giving an affine equation throughout each hull. A common crossing solution would cancel the other contributions too, contradicting the odd total charge. Both full closures are covered.

Let group sizes be at most a fixed $b$, group boundary sizes $d_i\le4b$, and $D=\sum_i d_i$ so $D+1\le P/19200$ eventually. Let $r_i$ be the affine dimension of the list, zero for the empty list, and $R=\sum_i r_i$. All rank thresholds are monotone by enumeration of affinely independent subsets and counting. An empty list is always rejected separately. The reviewed positive circuit uses the lists and selected start flags for any integer $a$ with $a\le R\le a+6$. Indeed, it evaluates one copy per offset from zero through six, gating by $[R\ge a+j]$ at offset $j$. The offset attaining $R$ suffices for a yes, and no enabled offset accepts a no. Its root index tests can use the flags for **all** possible starts instead of just multiples of seven. Prefix ORs and the final gates cost $O(D+1)$ per offset and the shared work still costs $O(P^6)$ in all.

## Choice of stars and tests

Exclude vertices within distance two of the crossing endpoints. This excludes at most $17D$. Take one center from each of $m$ distinct remaining groups, meaning groups with a remaining vertex. Its four neighbors lie in the same group. Designate one neighbor as query. Write

```math
 \delta=\frac1{131072}-\frac1{134400}\gt0,\qquad
 m=\min\left\{\left\lfloor\frac{v-17D}{b}\right\rfloor,
              \left\lfloor\frac{\delta P}{2(8b+2)}\right\rfloor\right\}.
```

Pin every crossing address to zero at both ends for the tests. Elsewhere allow all tuples except for the following independent choices at the stars.

* Leave a star open, or choose either of two matches. The center symbol is all zero except for the designated edge, with that bit equal to the chosen bit. Each neighbor pins only its bit towards the center to agree.
* For a blank, erase the query row of a match. For a crossing of the two choices, give that row the opposite bit instead. The blank and the crossing each force rejection by [the witnesses](erasure.md#the-two-comparisons).

Test a fresh open star with other stars open or matched, then retain one match and continue in any order. All open or matched combinations are positive. Call the inputs in this experiment, including the intermediate blanks and crossings, the test set. The circuits get no indicator of this set. Their designs are fixed before the choices.

## First circuit, visible after a deletion

Use the [positive star tables](../l3-mixed-cuts/stars.md#a-local-circuit-whose-mixed-outputs-also-agree) with the prescribed pair. Per assignment of at most twelve other edges at the four neighbors, require their four two-bit sets live. For every product of nonempty subsets of the two addresses, require a center symbol in the product or an allowed neighbor bit outside it. Taking the product of the actual neighbor sets proves exactness. Start each OR with one true witness from each match, putting a common witness first if possible. This costs 479 gates per assignment. All mixed signals agree on the two matches, and the table can replace the five rows in the group enumeration on every input.

Take the usual selector with actual NOT word $`\lfloor R/7\rfloor`$. On the entire test set, and **every subset of any of these words**, each boundary list is empty or a singleton. Thus $T=0$. Both choices are hidden jointly at the mixed gates on matched products. Their crossed inputs still reject. The [OR alternative](erasure.md#a-physical-gate-or-a-strict-rise) shows that the blank comparison necessarily distinguishes them. This design has no pure NOTs, auxiliary messages or need to compute an address report. It defeats any inference of a charged level from the matched pairs alone, even allowing arbitrary deletions below the common crossing pins. The earlier [deletion tests](../l3-mixed-cuts/stars.md#deleting-redundant-messages) show why individual literals and clauses cannot simply be pruned.

## Second circuit, hidden after a deletion

For the chosen group $i$ let $c_i$ indicate that some enabled center tuple and some enabled query tuple **disagree** on the designated edge. For each row OR together its tuple ports for each bit, then AND opposite indications in both orientations and OR the results. The first two mixed products are zero on both matches and both blanks. The pure row ORs may distinguish the matches.

Calculate two lists in a positive front circuit.

* $`L_i^*`$ relaxes equality on this one internal edge. Project the port pairs of each endpoint over the bit, by pure ORs before any other use. Enumerate with the other incidences unchanged.
* $`L_i^1`$ is the exact list gated by $c_i$. **First** AND each raw port at either endpoint with $c_i$, then enumerate the exact list with these gated ports. Do not first form any product using an ungated endpoint port.

There are no other uses of the raw endpoint ports. If $c_i=0$ every feasible relaxed choice is coherent on the edge, including the vacuous case of no choices. If $c_i=1$ use $L_i^1$. Denote the ranks of these two lists by $u_i,z_i$ respectively. We have $0\le z_i\le u_i\le d_i$ and $z_i=0$ when $c_i=0$.

The front supplies the lists and all unary thresholds of a local integer $s_i$ defined by

```math
 s_i=\begin{cases}\space
 c_i & u_i=0,\\[0pt]
 u_i+1 & u_i\gt0,\ c_i=0,\\[0pt]
 d_i+2+z_i & u_i\gt0,\ c_i=1.\space
 \end{cases}
```

Indeed take the maximum of $c_i$, the value $u_i+1$ enabled by $u_i\gt0$, and $d_i+2+z_i$ enabled by $u_i\gt0$ and $c_i=1$. Disabled values are zero. Thus each threshold is a monotone function of the available thresholds. The label determines both $c_i$ and the true rank $r_i$. In particular for labels zero or one the true rank is zero.

At ordinary groups just produce the exact lists. Write $R_0$ for their rank sum, $D_0$ for their boundary sum, and $p=\lfloor R_0/7\rfloor$. Produce one scalar

```math
 T=p+\sum_{i\text{ chosen}}s_i,\qquad
 L=1+\lfloor D_0/7\rfloor+\sum_{i\text{ chosen}}(2d_i+2).
```

All its thresholds use one unary count of $O(P)$ bits, costing $O(P^2)$ gates by successive insertion. Since $`L\le 1+P/134400+(8b+2)m\le P/131072`$ eventually, the [balanced selector](erasure.md#a-decoder-that-sees-a-mixed-vector-and-one-scalar) has the claimed NOT count. Its sole NOT inputs are exactly the bits of $T$.

## Recover the decision with only positive gates

Let $F_t$ be the selected flags. For each summand $x$ of $T$, including $p$, compute all thresholds of the sum $`T_{-x}`$ of the **other** summands. Use

```math
 [x\le j]=\bigvee_{0\le t\lt L}\left(F_t\land [T_{-x}\ge t-j]\right).
```

Use constants outside the count range. Conjoin with $[x\ge j]$ for an exact flag. This costs $O(P^3)$ for all omitted sums by separate unary counts and $O(P^2)$ for the flags since there are $O(P)$ summand thresholds in all. OR together the appropriate exact flags to obtain the labels' decoded ranks and the two polarities of each $c_i$. Select the true lists. By ordinary convolution of exact flags compute the one active start

```math
 a=7p+\sum_{i\text{ chosen}}r_i .
```

At each addition of a bounded summand there are $O(P)$ products and ORs. Initialize with the flags of $7p$. Now $R-a=R_0-7p$ is between zero and six. Supply these start flags and the decoded lists to the one shared width-seven decision. Every gate after selection is positive on its supplied inputs. The bounded local enumerations cost $O(P)$ with fixed constants. The selector costs $4(2^{\lceil\log_2 L\rceil}-1)$ including its NOTs. The total is $O(P^6)=o(P^8)$ counting all work, with only one selected window.

## Actual values

On the two matches of a star the pure projections onto the other three bits agree. They also agree between the two blanks. All opposite products and all gated endpoint ports are zero in each comparison. Consequently every mixed signal agrees across each pair, even including the continuation. This holds simultaneously for any choices at the other stars held fixed. No varying pure wire bypasses the front.

With the crossing pins, relaxed ranks are zero too. Thus $s_i=c_i$ on the test set, one on an open or crossed star and zero on a match or blank. The actual NOT word is exactly the number of open or crossed sites. There are $m+1$ values. At each stage a retained match lowers it by one, and the crossed negative has the old value. This realizes (2) of [the erasure bound](erasure.md#count-paid-comparisons) with unit gaps in every order.

The first failed premise was that hiding both diagonal points also hid the effect of changing a query. The second construction makes that extra equality hold on the blanks and pays the resulting threshold cost. Its open word is **not** terminal under pinning. Treating that word as a common stable context would contradict the strict rise just proved. Neither construction has $2^k=o(P)$.

[Selector.lean](Selector.lean) checks the monotonicity, range and decoding of the labels, the omitted-sum comparison and the start interval. [selector.py](selector.py) tests 65,536 input pairs on two endpoints with two free off-edge bits each, all eight off-edge positions on the four-regular matched test, 1,617 simultaneous label decodes, 5,832 open-site transitions and 1,161 capacity cases. The full physical embedding and growth estimates are hand arguments.
