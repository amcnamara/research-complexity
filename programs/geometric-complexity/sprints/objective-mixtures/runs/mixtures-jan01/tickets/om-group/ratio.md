# A shared near optimizer can force one approximate order on all words

**GROUP · Adverse case for [slack](../../../../../../OBLIGATIONS.md).** Start with **any** negative polytope $Q$ and a nonnegative joint width $b$ on the entire [mixture family](../../../../MODEL.md), with all words and vertices. This result is conditional on that input. It does not produce a cheap starting table.

Normalize each nonzero column function of the factorization to have maximum one over all word and vertex pairs. Let $`\eta`$ be the smallest strictly positive value after normalization. For $`0<\delta\le1/16`$ and any finite $`W\ge0`$ one common addition $H$ gives $`Q'=Q+H`$ at extra price per side

```math
 p=O\left(b\left[\log(2b)+\log(1/\delta)+\log(2+\log(1/\eta))\right]\right).       \qquad (27)
```

The two bills are at most $`a+p,b+p`$, where $`a=\mathrm{xc}(Q)`$. If there was a full positive lift of cost $c$, its price after addition is at most $`c+p`$ as well. These are [the common addition bounds](model.md#three-different-changes-of-body) for every column and tie. In particular for fixed tolerance and normalized positive entries at least $`2^{-\mathrm{poly}(b)}`$, the overhead is $`O(b\log(2b))`$. Arbitrary real factors are allowed with the cost as written. The threshold $W$ changes only the scale. The test may exceed a counting-order budget.

**Claim.** Take any list of mixtures $w$ with arbitrary positive scales $`\alpha_w`$. If they share **one point** of $`Q'`$ of negative loss at most $`W\alpha_w`$ in each row, then there is a total order on the binary target words such that for every row

```math
 x\preceq y\quad\Longrightarrow\quad
 G_w(x)\le(1+\delta)^3 G_w(y)+\delta\alpha_w.                                 \qquad (28)
```

The order can change with the point and the list. It need not agree with either the label order or column inclusion. The prescribed word can be any function of the logical column and group, with collisions, modes and arbitrarily many helper bits within the original display. The common point can be nonextreme, with all optimizer choices made after seeing $H$. For arbitrary convex combinations of target words the result requires including a **finite specified list** of such combinations in the normalization and in $`\eta`$. The binary theorem needs no such extra charge.

## Immediate consequence

Consider a cover of all nonempty logical rows $`A\subseteq[m]`$ by $L$ groups, with words and translations fixed per column within each group. Suppose normalized target loss is at least one at every miss and at most $`1-\epsilon`$ at every single hit. At those hits suppose the normalized negative loss is at most $W$. There is no upper bound on misses. Take $`0<\epsilon\le1`$ and $`\delta\le\epsilon/16`$.

No group can contain two intersecting incomparable rows $`A,B`$. A singleton in the intersection gives the shared near optimizer. The singleton columns at one label in each difference give opposite strict orders by (28), since $`(1+\delta)^3(1-\epsilon)+\delta\le1-\epsilon/2`$. Thus at any fixed row size $h$ a group has at most $`\lfloor m/h\rfloor`$ rows. In particular

```math
                  L\ge\binom m{\lfloor m/2\rfloor+1}.                          \qquad (29)
```

This exceeds the reviewed $`2^{m/(8\rho)}`$ threshold for every $`\rho\ge1`$ on growing cubes, before paying even one factor per group. It applies to any positive tolerance bounded away from one on the **target** side. If only the sum is specified, a translation may pay the miss instead. We price that distinction below.

## The relative scales needed for one multiplier list

Consider $l$ inequalities with $`1\le l\le b+1`$. We want any list of nonnegative multipliers minimizing at the same point of a small polytope to order the values of prescribed nonnegative vectors almost the same way. Every vector entry is zero or in $`[\eta,1]`$. Put

```math
 \beta=(1+\delta)^{1/l},\qquad
 d=\min\{j\ge1:\beta^{2j-1}\ge l/(\eta\delta)\},\qquad
 P_d=\mathrm{conv}\{(\beta^{-j},\beta^j):0\le j\le d,\ j\in\mathbb Z\}.
```

The minimum uses positive integers. For each consecutive pair of positions take an independent copy of $`P_d`$, adding its first coordinate at the earlier position and its second at the later position. Start from the vector $`(iB)_{i=1}^l`$ with $`B=3\beta^d`$. Thus every resulting vector has strictly increasing entries. Let $K$ be the convex hull of all permutations of these vectors.

**Price.** The polygon for the first $N$ knots costs at most $`2\lceil\log_2 N\rceil`$ inequalities. From the first $`\lceil N/2\rceil`$ knots with coordinates $`(u,v)`$ append the reflection $`(v/c,cu)`$ where $`c=\beta^{N-1}`$. They satisfy $`cu\ge v`$. The segment between each point and its reflection has the affine description

```math
                            (u-t/c,v+t),\qquad 0\le t\le cu-v .
```

The projection is convex and equals the convex hull of the two copies. This is the two-inequality principle of [Kaibel and Pashkovich, Remark 2 and Proposition 2](https://arxiv.org/pdf/1011.3597#page=5), here by direct calculation. Recursion starts at one point. Use a sorting network in reverse to permit every permutation of a sorted vector, with two inequalities per comparator as in [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). For sorted outputs $`u\le v`$ the two inputs sum to $`u+v`$ and the first lies between them, a convex combination of the two possibilities. Thus every feasible input is in the convex hull of permutations, and every permutation is feasible by ordinary sorting. This works with the variable sorted outputs above. Using the stated $`O(l\log(2l))`$ comparator bound gives (27) for $K$ since $`d=O(1+(l/\delta)\log(l/(\eta\delta)))`$.

## What one minimizer enforces

Let several vectors of nonnegative multipliers minimize their dot product at the same point of $K$. Decompose that point into permutations of knot choices. Any one with positive weight is a minimizer for every list. Its permutation puts every multiplier list in nonincreasing order $`\lambda_1\ge\cdots\ge\lambda_l`$ by swapping inverted positions. The common adjacent knots $`t_i`$ minimize $`\beta^{-t_i}\lambda_i+\beta^{t_i}\lambda_{i+1}`$. Hence

```math
 \beta^{2t_i-1}\lambda_{i+1}\le\lambda_i,\qquad
 \lambda_i\le\beta^{2t_i+1}\lambda_{i+1}\quad(t_i\lt d).
```

Compare each available neighbor, using the sorted order at zero. Cut after every $`t_i=d`$. Within each block define reference weights starting at one, multiplying by $`\beta^{-2t_i}`$ at each step. In a row whose first block entry there is $s$, the multipliers on that block lie between $`1/(1+\delta)`$ and $`1+\delta`$ times $s$ times those weights, by chaining at most $l$ comparisons. This holds when $`s=0`$ too.

Order the prescribed vectors by their first block containing a positive coordinate, **later blocks first**. All-zero vectors come first of all. Within each class sort by increasing dot product on this block against the reference weights, breaking ties arbitrarily. For a vector with first occupied block ending at $e$ its contribution there is at least $`\eta\lambda_e`$. The remaining contribution, if any, is at most

```math
                         l\lambda_{e+1}\le\delta\eta\lambda_e .
```

A vector starting strictly later therefore costs at most $`\delta`$ times the value of this vector. For two starting together, their leading contributions are each within a factor $`1+\delta`$ of the common reference score times $s$, with tail at most $`\delta`$ times the leading contribution. So each earlier vector has full cost at most $`(1+\delta)^3`$ times the later one, simultaneously in every row. This is the multiplicative part of (28). No ratio with a zero denominator is used.

## From any joint dictionary to the common addition

The following use of perturbed right sides follows [SF-PIN, Sections 1–2](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-pin/faces.md), `c196584f8e55e25da36f050f5be18122e70b62f2`. The differences are the input hypothesis, the polytope $K$ and the comparison of **positive** losses.

Let $`f(x,z)`$ be the normalized vectors of column entries for every word $x$ and vertex $z$ of $Q$. Drop all unused coordinates. Use their affine hull intersected with the nonnegative orthant and with the inequality $`\sum_i f_i\le 2b`$. Divide the last inequality by $`2b`$ so its sampled slacks lie in $`[1/2,1]`$. Use $`\min(\eta,1/2)`$ throughout the ratio argument, changing only constants in the bill. The affine hull has a strictly feasible point by averaging. An affine map on it gives the readings of $`p(x)+z`$ in the price span, taking each vector to its corresponding projected sum. Indeed any affine dependence of the vectors gives the same dependence of the readings, since at every original column

```math
                 u_w(p(x)+z)=h_Q(u_w)-c_w^\top f(x,z).
```

Use orthogonal projection onto the span of the direct prices, where equality of those readings determines the point. On the bounded slice the same identity gives an upper bound $`h_Q(u_w)`$, attained by an original column using the zero word and any winner. There is no assumption of common multipliers at different mixtures. In particular any signed kernel corrections already used to make the original row vectors nonnegative are allowed.

Parametrize that affine hull. Omit constant inequalities, writing the system as $`Ay\le g`$ with $l$ inequalities and output $`Py+p_0`$. The slice is full dimensional in these coordinates, bounded and of positive dimension since word readings vary. For a generic vector $`d'`$ and sufficiently small $`t>0`$ define

```math
 H_0=\{Py+p_0:\ \exists r\in K,\ Ay\le g+t d'-t^2 r\}.
```

It costs at most $`l+\mathrm{xc}(K)`$. For each row basis $J$ the prospective vertex is affine in the new right side. At a row outside $J$ its slack's first-order coefficient is nonzero generically, since the outside coordinate of $`d'`$ has coefficient one. The second-order terms are bounded on $K$. Finiteness gives a common positive $t$ preserving strict feasibility and fixing each outside slack sign for every $r$. Every surviving basis works throughout $K$, has no extra tight rows and was feasible at zero. The recession directions are unchanged, so all these sets are bounded.

If several mixtures have a common maximizer on $`H_0`$, take one preimage with its $r$. In that fiber their common maximizing face contains a vertex with a surviving basis $J$. By the normal cone formula the multipliers $`\lambda`$ on $J$ are nonnegative and represent $`P^\top u_w=A^\top\lambda`$, with zeros off $J$. At any other $`r'\in K`$ the same basis is feasible with value

```math
             u_w(p_0)+\lambda^\top(g+t d')-t^2\lambda^\top r' .
```

Thus $r$ minimizes every multiplier list on $K$. The same old vertex at $`t=0`$ maximizes every corresponding original objective on the slice. This forces a common winning vertex $z$ of $Q$. For a finite list, take the average of the mixtures. Support on the slice equals support on $Q$ there too, so any vertex winning at the average has zero deficit on every row by nonnegativity. For an infinite list use the finite intersection property on the finite vertex set.

At each word $x$, take the sampled point for $`f(x,z)`$ in the **old** slice. The vector of inequality slacks there has exactly the entry bounds used above. Its dot product with each multiplier list is the actual loss $`G_w(x)`$, because $z$ wins. The preceding order argument gives (28) without the additive error at exact common winners on $`H_0`$. No lift of the full sum and no private list of proposed words were used.

## Uniform passage to near winners

Take $`H=M H_0`$ for a sufficiently large $M$. In any common point of $`Q+H`$ choose a decomposition once. From the unscaled $`H_0`$ component choose a vertex $v$ with weight at least $`1/(D+1)`$. All deficits are nonnegative, so its $`H_0`$ deficit is at most $`(D+1)W\alpha_w/M`$ at each row.

Subdivide the mixture simplex into closed optimizer cells of $`H_0`$. At their finitely many vertices, over all choices of $v$, let $`\mu>0`$ be the smallest **positive** deficit, or one if none exists. Express each mixture as a convex combination of vertices of one of its cells. Its deficit at $v$ is affine there. Drop the terms where $v$ loses. Their weight is at most $`(D+1)W\alpha_w/(M\mu)`$. Since every target loss is between zero and $`(n+1)^2`$, choose

```math
                         M\ge 1+(n+1)^2(D+1)W/(\delta\mu).
```

At every word this drops at most $`\delta\alpha_w`$ loss. The surviving combinations, normalized when nonzero, have $v$ as common optimizer. They inherit one multiplicative order and scaling back does not change it. Rows with no surviving weight have zero remaining loss throughout. This proves (28) with the claimed uniformity over the scales and mixtures.

## When only the mean hit loss is small

Use the miss and hit laws of [the sparse calculation](cap.md), with $`q=\lfloor m/h\rfloor`$, $`C=2(2+h\log_2 q)^3`$. Within a group assume one shared negative point of normalized loss at most $W$ for all its rows. Suppose normalized target loss is at least one on misses and has hit mean at most $`1-\epsilon`$ over all rows. Put

```math
 \epsilon'=1-(1+\delta)^3(1-\epsilon)-\delta\ge\epsilon/2
 \quad\text{for}\quad\delta\le\epsilon/16 .
```

For $`q\epsilon'\ge128`$, the **group count alone** satisfies

```math
                \ln(C L)\ge h\epsilon'\left(\ln(q\epsilon'/128)+1/2\right).        \qquad (30)
```

To see this, in each group sort the columns by (28). Replace the row of normalized target losses by its successive prefix maxima. It still pays one on misses. It costs at most $`(1+\delta)^3`$ times the old value plus $`\delta`$ at every entry. Thus its hit mean is at most $`1-\epsilon'`$. Each positive threshold now gives a comparison as in [equation (25)](cap.md), since the successful columns of each row are a suffix in one order. Equivalently use the column position as score and let the row select its first successful position, taking no positions outside the group. Assign each row to just one of its groups. The proof summing comparisons up to threshold one applies with $L$ in place of the width, since the resulting sum of clipped values is at least one on misses and its hit mean is at most $`1-\epsilon'`$. This proves (30).

Two variants locate the cost.

1. If translations are near only on hits, split each group by a chosen member of the row. The singleton column of that member supplies the anchor, even with different translations for other columns. This replaces $L$ by $`mL`$. A bound on the overall mean of the negative hit losses also supplies a finite $W$ for fixed $`m,h`$ by the positive probability of every hit. Choose it before scaling $H$, taking a maximum over any finite menu of proposed sizes if necessary.
2. If the **sum** of target and translation pays the miss and satisfies the hit mean bound, the prefix replacement works on the target part as above. Keep the translation unchanged. It costs $`a'=\mathrm{xc}(Q')\le a+p`$ nonnegative products per group by the actual lift. Clip those products separately as in [the comparison proof](cap.md#summing-over-the-factors). The sum of clips still pays the misses and the new hit mean is at most $`1-\epsilon'`$. Replace $L$ by $`L(1+a')`$, with the additional factor $m$ only if a split for anchors is needed. This does **not** establish (29) when the translation itself can carry the gap.

## Scope and verification

[SF-PIN](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-pin/faces.md) separates incomparable zero faces using a full positive lift and a permutation, even after certain restrictions. For zero target hits its multiplier order also works on the bounded slice above, with no ratio knots or precision charge. Here adjacent ratios address **positive** target hits using only an initial mixture dictionary. The change from exposed faces to approximate order uses the fixed finite word list. No analogous bound on all convex word combinations at once, or on simultaneous tightening and recomputed supports, is claimed. Even the conditional claim with positive hits has a double logarithm of the inverse minimum entry. A uniform cheap joint table for this family is unknown. This obstruction preserves polynomial size for polynomial precision, possibly losing a logarithm at counting order. It neither excludes a witness on a different representative nor supplies an unconditional upper bound for the minimum.

[Ratio.lean](Ratio.lean) checks neighboring cost comparisons after clearing denominators, the tail estimate, same-block order and gap arithmetic. All five reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact examples](test_ratio.py) check reflected chains of lengths one through 36, 66 knot lists of which 35 serve multiple rows, 92,988 ordered comparisons including zeros and ties, and 132,006 crossed singleton tests. Geometry, the global ordering, the entropy application and asymptotics are hand arguments. The program and academic comparisons for face ordering and reflection relations supplemented [the earlier coverage](model.md#sources-and-checks). I checked the primary reflection and sorting statements cited above. The local full-text search for reflection relations gave incomplete coverage. No priority or independent review claimed.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group
python3 -B "$d/test_ratio.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME"/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$d/Ratio.lean")
```
