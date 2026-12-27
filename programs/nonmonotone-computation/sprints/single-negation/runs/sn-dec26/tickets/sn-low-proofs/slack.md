# Removing crossing records where many rectangles are concentrated

This gives an all-producer test on the **original orientation** of [the hard splits](separation.md). It pays for omitted information from the slack of the actual minimum. In particular it separates the question about a single rich rectangle from the question about a gate with many rectangles.

Take any exact producer of $L$ of binary size $b$ with any valid low rule and any simultaneous choice of accepting covers. Write $r_v$ for the number of rectangles at $v$ and $`R=\sum_v r_v`$. We can choose minimum covers, but need not. An occurrence has subproof support $S$, exterior $T$ and **crossing set** $`D=S\cap T`$. Choose one enabled proof per missed minimum $M$. Its support equals $M$, and all of its cells are compulsory ones at their respective physical nodes.

Fix an integer $`u\ge1`$. Call a node heavy if $`r_v\gt u`$. At every other node let $w_v$ be the number of distinct crossing sets on the selected proofs. Let $h$ be the maximum of one and the number of distinct such sets in any **one** rectangle of a nonheavy node. Thus $`w_v\le h r_v`$ for those nodes. Write $`t_M=p-1-|M|`$.

## A sufficient condition and its price

On a selected proof charge the size of the actual crossing set at each heavy occurrence with at least one nonheavy child occurrence. Also charge at a heavy leaf, if present. Call the sum $B_M$. All occurrences count in $B_M$, but all gates count only once in the size estimate. If $`B_M\le t_M`$ for every chosen proof then

```math
 S_0(f)\le s+O(1+p^2 R u h^2),\qquad
 C_{\mathrm{low}}\le O(np+1+p^2 R u h^2). \qquad (6)
```

In the second bound a new producer works with the **default** rule and at most one rectangle per node. More precisely the bill may use just the labels shared with the exterior and still credited at a retained child. We prove this below.

The [old triple estimate, (4)](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/controls.md#every-small-producer-needs-many-distinct-overlaps) charges a tuple of three crossing sets. [SYNTH, (6)–(7)](https://github.com/amcnamara/research-complexity/blob/51597226dc4dbe7db5cc4934343ecc575f7fe720/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-support-overlap/groups.md#data-and-bound) separates the two edge lists when both child remainders agree. It applies unchanged to a low-only language since the replacement language in that proof is already the default. Applying it without alteration gives a bound involving $`\sum_{v\to z}w_v w_z`$ on the unmodified lists. The maximum number of rectangles can be as large as the total. Simply replacing each $w_v$ by $`h r_v`$ gives dependence up to quadratic in $R$, even if $h$ is bounded. The loss is important in the linear price question.

## Keeping the low proof guarantee under suppression

At a heavy node replace every recorded set by the empty set. Keep only states seen on the selected proofs. If no miss exists, use $U$ and produce $H$ with the empty rule. Otherwise for each retained state $E$ at any node and each bill $`0\le i\lt p`$, make a positive wire. Each proof of the wire must have the support of a proof there with at most $i$ labels outside $E$. An input still tests its bit, at bill zero if in $E$ and one otherwise. Constant one has bill zero, constant zero no proofs.

At a chosen OR edge with modified parent and child sets $E,A$, pass the child proof at bill $j$ to bill $`j+|A\setminus E|`$. At an AND with modified sets $E,A,B$, use two child bills $j,l$ and route their product to

```math
 j+l+|(A\cup B)\setminus E|.
```

Drop bills at least $p$, use zero for absent routes and OR contributions to each wire. For arbitrary witnesses $X,Y$ on the children,

```math
 (X\cup Y)\setminus E\subseteq (X\setminus A)\cup(Y\setminus B)
       \cup ((A\cup B)\setminus E).
```

The unary case takes the other sets empty. Thus even a recombination of unrelated proofs is sound. A new proof needs no tag on its input support.

On the chosen proof **before suppression**, the three terms on the right partition the left and at OR the recorded sets are identical. This is [the exact cost identity](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/Budget.lean). Suppressing a child set can only lower the local extra charge. Suppressing a parent set $D$ can increase it by at most

```math
 |D\cap(A\cup B)|,
```

where $A,B$ are already modified. This vanishes if both child sets were suppressed. The same estimate holds at OR with the one selected child. At a leaf the increase is at most $`|D|`$. Summing the original local charges gives exactly $`|M|`$ since the root set is empty. The new bill at the root is at most $`|M|+B_M\le p-1`$. All local charges are nonnegative, so no intermediate bill on this proof was dropped.

Take the OR $J$ of root states at the empty set. Every proof has weight below $p$ and satisfies $L$. Every missed minimum enables $J$. Hence $`U\lor J=f`$, and $`H\lor J`$ produces $L$ with constant answers within each separate arm under the default rule. The root has a single context and shared raw leaves each have one row. This accounts also for leaf matrices.

## Charging physical gates

Let $v$ have nonempty records. The number of states ignoring bills at each child is at most $`uh`$, even at a suppressed child. There are three cases.

* For a retained parent with two retained children, group each edge list by $`(E,A\setminus E)`$. At an actual product the two child sets outside $E$ equal the shared child labels absent from the parent exterior. Hence the keys agree. For each key OR child alternatives separately at each bill, then take products and charge their common remainder once. The containment above holds for every pair matched this way. There are at most $`2w_v uh`$ edge pairs, so the cost including ORs is $`O(p^2w_v uh)`$.
* For a retained parent with at least one suppressed child, the suppressed child has one state. Taking the full triples costs at most $`O(p^2w_v uh)`$ again. ORs in either case use at most two lists with the same price bound.
* A heavy parent has only one modified set. Use the full triples, costing $`O(p^2 u^2 h^2)`$ even when the original common remainder has been lost. There are at most $`R/u`$ such physical parents.

Sum the first two cases using $`\sum_{\text{nonheavy }v} w_v\le Rh`$. This proves (6), including arbitrary fan-out. If all three lists had been multiplied at retained gates the resulting estimate could lose another factor $`uh`$. In particular the improvement from the edge grouping is needed here.

## What a cheap pair must exhibit

Use any sequence of the original price examples satisfying, for fixed $`\alpha\gt1`$,

```math
 S_0(f)\ge k^{\alpha-o(1)},\qquad n=k^{o(1)},\qquad s\le k^{1+o(1)} .
```

These include [the original splits](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md#selecting-a-parent-after-paying-for-the-witness) and [the reselected ones](separation.md#selecting-hard-parents-with-controlled-slack). For **every** pair with $`b+R\le k^{1+o(1)}`$ and every fixed $`0\lt\beta\lt\alpha-1`$, take $`u=\lfloor k^\beta\rfloor`$. Then one of the following holds.

1. Some missed minimum requires $`B_M\gt t_M`$ on **every** proof. All charges come from the boundary of at most $`R/u\le k^{1-\beta+o(1)}`$ physical nodes with more than $u$ rectangles, allowing repeated occurrences.
2. Otherwise choose any proofs satisfying the slack test. At one gate with at most $u$ rectangles, a **single accepting rectangle** contains at least $`k^{(\alpha-1-\beta)/2-o(1)}`$ distinct crossing sets of these minima.

Indeed in the second case (6) bounds the decision and rearranging gives the stated power. The same implication with $u$ equal to the maximum local cover count (at least one) holds with no charge for suppressed nodes. For example, if every local count is $`k^{o(1)}`$ the exponent on distinct sets in a rectangle is at least $`(\alpha-1)/2-o(1)`$. The old triple count alone yielded a third in place of a half even **before** dividing sets among rectangles. A low-price pair at that scale is itself a hypothesis in this test.

## What all the crossings inside a rectangle satisfy

For two selected cells $`(S_i,T_i)`$ with $`M_i=S_i\cup T_i`$, $`D_i=S_i\cap T_i`$ in the same rectangle, both crossed supports have weight at most $`p-1`$. Adding the two bounds gives

```math
 |D_1|+|D_2|\le t_{M_1}+t_{M_2}+|S_1\cap T_2|+|S_2\cap T_1|
 \le t_{M_1}+t_{M_2}+2|M_1\cap M_2|. \qquad (7)
```

Thus if the prescribed minima have pair intersections at most $d$, at most one distinct minimum per rectangle can contribute an occurrence with $`|D_i|\gt t_{M_i}+d`$. This prices actual excess over slack. It does not say that every such occurrence needs a separate rectangle.

Conversely even **zero** slack allows exponentially many different crossing sets in one rectangle. On $m$ disjoint blocks of four labels in a two-by-two array let $f$ require at least three labels in each block, $`p=3m+1`$. A gate chooses a row independently per block and takes all its labels, with an analogous gate for columns. Conjoin the two. In each block the proof uses three distinct labels with one common cell. All four three-element sets occur. This computes $f$ exactly. OR with a separate $H$ circuit and accept below $p$. At the row gate the entire matrix is accepting with all $`4^m`$ possible crossing sets. The diagonal and every cross have weight exactly $`p-1`$. Any cover with $z$ rectangles has one containing at least $`4^m/z`$ sets. All prices are polynomial. A direct per-block decision also avoids overlap, so this witness alone has no converse for the optimized price.

The remaining issue is to control the concentrated case in (6) and the cost of representing many compatible crossings without listing them. The cap on crossed weights by itself gives neither conclusion.
