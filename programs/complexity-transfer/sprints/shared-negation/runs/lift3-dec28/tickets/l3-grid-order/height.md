# How a short positive chain limits the number of missing ranks

**SPREAD · conditional deduction for reuse.** Suppose the [three Lift2 lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) hold. Use the [same selector and experiment](rows.md#fixed-inputs-and-count), with $D$ crossing incidences, $R$ the sum of local affine dimensions and $`p=\lfloor R/7\rfloor`$. In particular keep the singleton charge, exact closures, fixed split order and physical gates of the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Nothing here depends on Logic3.

Let the monotone side observation $A$ be determined by $`(B,R)`$ for another monotone vector $B$, allowing $B=A$. Use two parameters.

* $H$ is the largest number of distinct $B$ values on one nested chain of **positive host words**.
* $G$ bounds the cost of one monotone test $`[B\ge a]`$ at any fixed required positive value $a$, using raw ports. Take the maximum over $a$, with a separate choice of circuit allowed at each. A joint threshold implementation of size $S$ on $d$ coordinates suffices with $`G=S+d`$. Deduplicating the wires needed for one conjunction also gives $`G\le 2S+P+2`$.

There is a constant $c$ depending only on the fixed construction and lower inputs such that for every sufficiently large order

```math
 7F(A)\ \ge\ D+1-cH\left\lceil\log_2(P+G+2)\right\rceil . \qquad (8)
```

Thus for polynomial $G$ the loss from $`F_0=\lceil(D-1)/7\rceil`$ is $`O(H\log_2 P)`$. This applies with **no restriction on the number of one-way rows**. In particular $`o(P/\log_2 P)`$ arbitrary polynomial-cost monotone Boolean wires give $`F=F_0-o(P)`$ even with rank postprocessing, since each bit can rise only once. The same holds for a joint image of that size, or any image with that positive chain height. At the literal producer cap $`S\le P^8`$ use $`G\le 2P^8+P+2`$ in (8). This changes the individual block hardness used in the proof, without enlarging the circuit cap. Any required final decoder still costs gates as in [(2)](scalar.md#pay-for-the-supplied-code).

In the reverse direction, any constant fractional improvement in levels together with $`G=P^{O(1)}`$ forces $`H=\Omega(P/\log_2 P)`$. The [width-eight scalar](scalar.md#an-exact-contrast-on-the-original-selector) has linear height, compatible with (8). The logarithmic factor here comes from the size of each hard piece.

## Reserve blocks and padding together

All Lift2 files in this argument use the brief revision above. By the [uniform check](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) and its [simultaneous witnesses](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/independent.md#simultaneous-witnesses) the following choices are possible. Write $`L=\lceil\log_2(P+G+2)\rceil`$. At a scale $`t=\lceil C L\rceil`$ for a sufficiently large fixed $C$, pack $H$ disjoint blocks of $O(t)$ host vertices, each with monotone separation cost above $G$. This requires $`HL\le\eta P`$ for a sufficiently small fixed $`\eta\gt0`$. Outside that case (8) is automatic on increasing $c$.

Indeed the skeleton order is $`n=\Theta(P)`$. The induced packing gives at least $`\rho n/t`$ pieces at integer $`\lceil\log_2 n\rceil\le t\le n`$. Each uses all tuples, anchors, unit trees and retained cell trees on its owners, of bounded order per owner since the alphabet and degree were fixed first. Different pieces use disjoint vertices even for omitted links. The socket middle boundary is at least $`\lambda t`$ for a fixed positive $`\lambda`$. Take $C$ so this is greater than $`768\lceil\log_2(4G+2)\rceil`$. A binary monotone separator of size $G$ would give a rectangle DAG with at most $2G+1$ nodes including sinks, contradicting fixed-alphabet Index lifting and the connected rational Tseitin degree premise. The tuple and tree count is in [the original construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set). Splitting a link tree into two halves joined at the roots changes only a bounded count per owner and preserves the path test.

Use full tuple ports on each block. A block positive contains a row with ones in its edge-address vector only on internal edges. The all-ones **port** word is a block positive. A negative lies below a column with binary slopes supported on internal edges and right side one just at a marked anchor. These are precisely the local promises in the simultaneous witness argument. A row of each positive combines with all-zero addresses elsewhere. For a negative block, add constant offsets on any path from the physical charge to its anchor and use its slopes, zero outside the block. This covers all exterior tuples. Thus any exterior words containing the all-zero tuple at each vertex work for **all** completions. No such exterior ports have to change when the sign changes.

Mark all 64-cycle groups meeting the chosen blocks. For block $i$ let $`e_i`$ count the crossing incidences of all groups it meets, with $`e_i=O(t)`$ by bounded group size. Different blocks may meet the same group. The marked groups have total crossing count $`E\le\sum_i e_i`$. Put the nonblock vertices of marked groups at all ports enabled. In unmarked groups all internal addresses are free. Pin every crossing incidence to zero, then release the first $r$ in a fixed order. Every $`0\le r\le T=D-E`$ gives legal exterior words. Their unmarked rank is exactly $r$, with no effect on the lists in marked groups. This remains true across an edge with only one unmarked endpoint. The rank counts incidences before imposing equality across groups. For fixed $r$ the map is just wires and constants.

## Descend through the padding

Start with all blocks at top and $u=T+1$ remaining padding values $`0,\ldots,u-1`$. The already frozen blocks, if any, are positive. Use one fresh block $i$ per stage. Let $a$ be $B$ at the current word with padding $u-1$, and let $g$ be the rank on marked groups alone at that word.

Find the longest final interval $`[u-l,u-1]`$ of the remaining padding values on which **every** positive setting of block $i$ keeps $B=a$, with all other blocks unchanged. Its length $l$ may be zero. All these settings and indeed all settings at remaining padding values give $`B\le a`$, by monotonicity.

When $l\gt0$, some negative setting gives $B=a$ at the lowest successful padding $u-l$. Otherwise the single test $`[B\ge a]`$ at that fixed exterior separates the fresh block in cost at most $G$. This negative then has $B=a$ on the entire interval by monotonicity. Keep the top as the positive. Let $`\delta`$ be the loss in marked rank from top to that negative. It lies between zero and $`e_i`$ since only the groups touching the fresh block can change.

For every $`u-l\le r\lt u-\delta`$ pair the positive at padding $r$ with the negative at padding $`r+\delta`$. They have the same $B$ and the same exact rank

```math
 g+r=(g-\delta)+(r+\delta).
```

They therefore agree on $A$. This accounts for at least $`l-e_i`$ distinct ranks even if the interval is too short or empty.

If $l=u$ stop. Otherwise at padding $u-l-1$ choose a positive setting giving a strict decrease in $B$, which exists by maximality. Freeze it. Set $u$ to $u-l$ and try the next block. An empty interval still costs a strict decrease, even at unchanged padding. The current top words form a nested positive chain. Thus at most $H-1$ failures occur and at most $H$ blocks are used.

Each new marked rank at the top can only decrease, while its greatest remaining padding is strictly below the previous successful interval. Therefore the retained ranks across stages are disjoint and ordered. All retained positives are nested. In the reverse direction their side observations are nondecreasing. The lengths sum to $T+1$, so the number of paired ranks is at least

```math
 T+1-\sum_i e_i\ \ge\ D+1-2\sum_i e_i .
```

Take one pair for each distinct selector value reached. A value covers at most seven ranks. Every chosen cell supports both signs, forcing a charge at every step in increasing order. This proves (8). No smaller rank or side value is required of a single negative across different stages.

## Scope and verification

The proof prices just one fixed comparison in the contradiction. It uses no free side information at execution. In contrast with [the decoder result](../l3-interfaces/order.md) at `1302e010cb4458c00bb747385b5864fb7fd52081`, $B$ can be wholly insufficient to decide either sign. Padding compensation counts how much the **combined** observation can remove from the old rank grid. The distinction from [PRODUCT](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a` is the use of the remaining host vertices as a chain of freely adjustable ranks. No new packing or lifting claim is made.

[Plateaus.lean](Plateaus.lean) checks the rank shift, strict ordering and total loss bound assuming the interval lengths and nonincreasing bases. The existence and cost of the intervals, graph construction and passage to cells are hand arguments. [The replay](plateaus.py) tests 368,896 abstract interval cases, including 17,792 with two immediate changes and 323,180 with only part of the padding retained. It also checks 630 paths with 2,427 changes in the stated small ring model using Boolean features that cannot distinguish a particular pair. These model tests do not certify block hardness.
