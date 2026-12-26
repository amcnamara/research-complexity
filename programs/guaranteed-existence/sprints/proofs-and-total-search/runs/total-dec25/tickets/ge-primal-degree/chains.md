# A linear map from overlapping rows to chains

This is the first step of the degree transfer. A term fixing two nearly complete outward rows can keep almost twice the target degree after restriction to a large set of leaders. Compressing the terms independently risks losing the cancellations that make a proof exact. We use **one linear map on all Boolean functions**. Different expansions of the same input therefore give the same output function.

Use $m$ labels, one bit per unordered pair, and $`x_{ab}=1`$ when $a$ beats $b$. Write $`x_{ba}=1-x_{ab}`$. A triangle term is a conjunction forcing a directed triangle, with arbitrary extra comparisons. A row at $a$ contains every comparison incident to $a$. A set $C$ of rows covers a conjunction when every comparison it fixes meets $C$. Charge every fixed pair in the degree, and charge the sum of absolute coefficients in a list. Drop contradictions, repeated literals and zero coefficients, and merge identical columns. We bound mass even if one delays the last merges.

## The map and its guarantees

For an integer $`K\ge1`$ put $`B=(8(K+1))^8`$. There is a rational linear map $T$ that fixes the constant one and every outgoing star, including every partial star. Let $W$ be an arbitrarily refined triangle term with a supplied cover $S$ of size $h$. Let $u$ count the labels outside $S$ that $W$ requires to beat at least one member of $S$.

* If $`h\le K`$, $`T(W)`$ is a signed list of triangle terms of degree at most $m$ and mass at most $`B^h2^u`$.
* For every $h$, $`T(W)`$ can be written as a sum of directed forests of degree at most $`m-1`$ and mass at most $`(2K)!\,2^{h+u}`$. Each component is a tree directed out of its root, with isolated labels allowed. This second representation can contain terms lacking any violation. We will use it only with an additional argument.

All bounds are for the same map, independent of $S$ and of how the original identity was written.

## Putting the cover in order

First take a set of centers $C$ and define $`P_C`$ on functions of the incident edges. For each permutation $`\pi=(a_1,\ldots,a_s)`$ of these centers put

```math
J_\pi=\prod_{j=1}^{s-1} x_{a_j a_{j+1}}.
```

When evaluating the **input** function, order all centers according to $`\pi`$. Place each outside label $v$ independently in a slot $`0\le j\le s`$, immediately after the first $j$ centers, with formal weight

```math
b_j-b_{j+1},\qquad
b_0=1,\quad b_i=x_{a_i v}\ (1\le i\le s),\quad b_{s+1}=0 . \qquad (1)
```

Thus in the input evaluation the first $j$ centers beat $v$ and the rest lose to it. No outside-outside comparison is used there. Multiply this input value by all slot weights and $`J_\pi`$, then sum over the placements and orders, with **no** normalization of $`J_\pi`$. The factors in (1) and $`J_\pi`$ are functions of the actual output bits. This defines a linear operator. In particular $`P_\varnothing(1)=1`$.

Any conjunction forcing a triangle and covered by $C$ evaluates to zero under $`P_C`$. Every evaluated assignment to its edges extends to a total order, by breaking any ties within a slot arbitrarily.

For a product of literals and signs $`2x_{ab}-1`$ on covered pairs, fix an order. An internal factor evaluates to a scalar in $`\{0,1,-1\}`$. At an outside label let $`f_j`$ be the product of the incident factors when that label occupies slot $j$. The contribution of that label after summation is

```math
f_0+\sum_{i=1}^s (f_i-f_{i-1})x_{a_i v} . \qquad (2)
```

The absolute sum of these coefficients is at most $`2s+1`$. For plain literal requirements the allowed slots form an interval, possibly empty. The bound then improves to two, and to one when the center labels are only required to beat $v$. A label with no requirements gives one. All resulting terms consist of the path of centers and at most one outgoing comparison from some center to each outside label. This proves the claimed forest structure for each such product.

## Changing the cover costs legal triangles

Suppose $z$ is outside $C$ and the input product $f$ is already covered by $C$. To calculate $`P_{C\cup\{z\}}(f)-P_C(f)`$, insert $z$ into each order $`\pi`$. Every other outside factor (2) stays unchanged, because its slot value on either side of $z$ is the same. Indeed there is no input edge between $z$ and that outside label. The two split slot weights add to the old weight. The input evaluations at the centers and $z$ agree in the two computations for the same slot.

For an endpoint insertion the new chain equals the old chain times the old slot weight. This includes the empty order. At an internal slot between $a$ and $b$ remove $`x_{ab}`$ from the old chain. The difference between the two factors for this position is

```math
x_{az}x_{zb}-x_{ab}(x_{az}-x_{bz})
=x_{ab}x_{bz}x_{za}+x_{ba}x_{az}x_{zb}. \qquad (3)
```

Both terms force a directed triangle. Keep the remaining chain factors, multiply by the common slot evaluation and the other outside factors (2), and sum over orders and internal slots. There are at most $`s-2`$ remaining chain pairs and at most $`m-s-1`$ outside factors of degree one. With the three triangle edges this is at most $m$. This gives an **exact** expansion of the difference. It has at most $`2s!\,s`$ contributions before expanding the other outside factors, each multiplied by a scalar of magnitude at most one. [Chain.lean](Chain.lean) proves the slot splitting, (3) and the summed insertion identity given the remaining chain products.

## Choosing a cover linearly

Use the sign characters $`\chi_E`$, products of $`2x_{ab}-1`$ over unordered pairs in $E$ in fixed reference directions. They are a basis of all functions, by independent sign orthogonality. For each character scan the pairs in a fixed order. Query membership in $E$ only when both endpoints are unmatched. On a positive answer match them. If more than $K$ pairs are matched, send this character to zero. Otherwise let $D$ be the matched endpoints and put

```math
T(\chi_E)=P_D(\chi_E). \qquad (4)
```

The greedy matching is maximal, so $D$ covers $E$. This is the first scan and character grouping of [the block averaging argument](../ge-order-peak/averaging.md) at `681b2b18a61e2b466c3f20fbffa7505ff2708d45`. Here the result for each accepted character is a polynomial on the same labels. There is no prescribed distribution on the orders of $D$.

The constant is fixed. For any nonempty set of edges meeting a common center $a$, the scan matches exactly one pair $`\{a,b\}`$. Each comparison of $a$ to an outside label is reproduced by (1), since the sum of the slot weights after $a$ telescopes to its input bit. This also works for the corresponding sign. The two orders of $a,b$ have chain weights $`x_{ab}`$ and $`x_{ba}`$, reproducing the internal sign. Thus (4) fixes each such character and hence **every function of a single row**.

To price a conjunction $W$, choose each of its fixed pairs independently with probability one half. On a chosen pair use the sign facing the direction required by $W$, and use one on any unchosen pair. The expectation of the product is $W$. A reversed reference direction merely negates the sign. During the scan expose only the queried coins. At an accepted record the unqueried coins are still independent and $D$ is fixed. Conditional expectation gives the product $f$ consisting of

* the required signs on the matched pairs,
* all **unqueried** literals from $W$.

Queried negative answers contribute one. Both $D$ and any cover $S$ of $W$ cover this product. Each unqueried pair was skipped because it met an earlier match. Consequently $`T(W)`$ is the sum of $`P_D(f)`$ over accepted records weighted by their actual probabilities. The sum of these probabilities is at most one.

## Pricing the records

For the forest bound all signs are internal to $D$. Any outside label that beats a center in a required literal is either in $S$, or is among the $u$ specified labels. Indeed the edge meets $S$, even when the center was selected by the scan. Formula (2) now gives at most $`2^{h+u}`$ per order. There are at most $`(2K)!`$ orders.

For the triangle bound suppose $`h\le K`$. There is no rejection, since each match uses a different member of $S$. In particular $`|D|\le2h`$. For each record expand

```math
P_D(f)-P_S(f)
=\big(P_{S\cup D}(f)-P_S(f)\big)
-\big(P_{S\cup D}(f)-P_D(f)\big). \qquad (5)
```

Use (3) one center at a time in each parenthesis. On summing, the average of $`P_S(f)`$ is $`P_S(W)=0`$. This cancellation uses the **same** $S$ on every record of the given term.

There are at most $`3h`$ insertion steps with $`s\le3h`$. At most $`3h`$ other outside factors from $`S\cup D`$ may require the general bound $`2s+1`$ in (2). All further outside factors are plain literals with a cost of one except for at most $u$ factors costing two. The total per record is bounded by

```math
3h\cdot 2(3h)!\,(3h)(6h+1)^{3h}\,2^u
\le (8(K+1))^{8h}2^u.
```

Here a triangle needs $`h\ge2`$. Bounding the factorial by $`(3h)^{3h}`$ suffices. This finishes both estimates without bounding the number of possible records. For an input fixing $d$ pairs, every coefficient produced in (4)–(5) has denominator dividing $`2^d`$ before multiplication by the supplied coefficient. The integral expansions inside each record use both signs and arbitrary literal refinements.

[Exact replay](chains.py) compares grouped and ungrouped character evaluation on every partial assignment at three and four labels, including rejections. It checks the triangle expansion on every supplied cover of each cyclic triple pattern, 8 and 1,104 cases respectively. On seven labels take $`0\to1\to2\to0`$ and require both zero and one to beat every remaining label. Reverse the edge from zero to three in a second test. Both patterns have eleven pairs. With $`K=2`$ and cover $`\{0,1\}`$, (5) gives respectively 182 and 200 triangle terms of maximum degree seven and mass $`279/64`$ and $`371/64`$. The code compares full multilinear expansions with the forest outputs on these tests.
