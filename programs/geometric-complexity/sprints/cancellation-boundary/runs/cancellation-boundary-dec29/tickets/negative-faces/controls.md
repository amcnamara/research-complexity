# What the many prefix orders cannot certify by themselves

There are two different statements here. [The negative face bound](rows.md) is for a full identity and uses a new family of simultaneous rows. On the [supervisor's ordered prefixes](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`, even **every whole winning face in the same coordinates and all nearby support values** admit a tractable outer control with just one negative point. The [audit](../../reports/2026-12-30-025116-audit.md) at `09b64bef1871e1a1f9d278a7c80f05f67efc3b2e` already gives a smaller nonnegative factorization of the table on the original columns. The comparison here also controls the extra columns of an outer polytope. It gives no such representation on all prices.

## One fixed control for all orders

Take $t\ge1$ selectors and $m\ge2$ payload bits, $n=t+m$. Denote the singles by $y,x$, the within-selector pairs by $Y$, the within-payload pairs by $X$, and the cross products by $Z$. Write $`P=m^2+1`$. Each selector $i$ has its own order with position $`a_i(j)`$ for payload label $j$. The linear prefix score is

```math
P\left(\sum_i y_i-2\sum_{i\lt k}Y_{ik}\right)
+\sum_j x_j+2\sum_{j\lt k}X_{jk}
-\sum_{i,j}(2a_i(j)-1)Z_{ij}.
```

Use the convex hull $T$ of the following $2t$ bounded pieces, all chosen before the orders.

* For each $i$ take $`y=e_i`$, $Y=0$, $`Z_{ij}=x_j`$ and every other cross row zero. Impose $`0\le x_j\le1`$ and $`0\le X_{jk}\le\min(x_j,x_k)`$. This is an order polytope. Complementing the singles gives the stable-set constraints on a bipartite incidence graph with one node per single and one per pair, two edges per pair. For an elementary integrality proof, threshold all $x,X$ at the same uniform level in $[0,1]$. Each resulting binary point obeys the order and their mean gives the original point. Compare [Stanley, Corollary 1.3](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf#page=3).
* For each $`l\in\{0,2,\ldots,t\}`$ put all coordinates in the unit cube and impose just $`\sum y_i=l`$ and $`\sum Y_{ik}=\binom l2`$, with the second sum over unordered pairs. These two independent hypersimplices have binary vertices, since two fractional entries would allow a two-sided perturbation and one fractional entry is impossible.

All original binary correlation points lie in these pieces according to the selector bits. Each branch has $`O(n^2)`$ inequalities, equations and nonzeros. Use nonnegative weights summing to one and a copy of each branch with all constants scaled by its weight. Sum the outputs. At zero weight the scaled coordinates are zero by boundedness. Division by positive weights proves exactness for this convex hull. This uses $`O(tn^2)`$ inequalities and nonzeros with $`O(\log(2n))`$ bits per coefficient or index. The graph and the cube pieces are fixed. No optimization over a general graph is part of this comparison.

## All ties and an open neighborhood

On a branch with count $l\ne1$ the selector term is $`P(1-(l-1)^2)\le0`$, and the remaining terms sum to at most $`m^2\lt P`$. On the branch indexed by $i$ the slack from $P$ equals

```math
2\sum_{a_i(j)\lt a_i(k)} (x_k-X_{\{j,k\}}) .
```

Each term is nonnegative. Equality forces $`x_j\ge x_k=X_{\{j,k\}}`$ for every earlier-later pair. Common thresholding therefore yields just prefixes and all their actual products. Conversely each prefix including the empty one wins. Across the union this proves equality of maximizing **faces** with the target, including all their coordinates, for every one of the $`(m!)^t`$ orders.

Every nonwinning vertex of $T$ has integer gap at least one. Any two points of the unit cube differ by at most one in each coordinate. A price perturbation of $`\ell_1`$ norm strictly below one cannot bring a losing vertex up to even a single previous winner. Hence all perturbed winning faces still agree with the target, and so do all support values. The same holds at positive scale $s$ with radius $s$.

The open radius is sharp for this control when $t\ge2$. Give $`Y_{12}`$ an extra unit. In the count-two branch take that selector pair, both its singles, every payload single and payload pair equal to one, and all cross coordinates zero. It scores $`m^2+1=P`$. It is an extra winner outside the true hull, since its fixed singles would force nonzero cross products. A true word with two selectors cannot tie there, because attaining the payload upper bound would require both a full payload and zero products with active selectors. A larger bonus separates the two support values. For every $t$ another separation is the price $`X_{12}-x_1`$, which reaches one in the count-zero control branch and at most zero on true words.

Thus on this entire collection of open tests one may take $`Q=\{0\}`$ and the positive control $T$. One negative optimizer passes every ordering, slack on all true columns and exact tie test in this collection. This comparison says nothing about the existence of a cheap unrestricted pair. It also does not assert that a point of a given true pair realizes all these orders.

## Matching, arbitrary additions and recoding

The opposite behavior is inexpensive too. In the dictionary of [the fixed-face test](rows.md#a-single-face-with-many-independent-choices-of-row), take $d=grt$ cross coordinates. Start with a product of $d$ disjoint four-cycles, each a bipartite perfect matching with one marked edge. The readings are a full binary cube and its convex hull has $2d$ inequalities. Other coordinates vanish. A zero price retains both local matchings. This target has a trivial identity with zero added term, regardless of the size of the menu.

Add to both sides a separate product of $d$ such switches with readings

```math
L\sum_{a=1}^{d}z_a\big((d+1)e_a-\mathbf1\big),\qquad 0\le z_a\le1 .
```

This is [the program's switch example](../../../../../../CONTROL.md) on the cross coordinates. The common exposing price $u$ vanishes there. At a nonempty binary mask $w$ the coefficient divided by $L$ is $`(d+1)w_a-|w|`$ where $`|w|`$ counts ones. Thus the unique maximizing pattern is exactly $w$. A point good at two distinct masks pays combined loss at least $L$ on any differing coordinate. Use $L\gt 2D$ to separate even approximate contacts. For each product charge $4d$ vertices and $4d$ edges, $2d$ inequalities and $O(d)$ wires using one shared sum and signed readout. Choosing integer $L$ gives $`O(\log(2d)+\log(2+L))`$ bits per indexed wire. Removing that common factor restores the one-point comparison. The matching cube has a different support from (5). Its independent choices do not enforce one slot and one independent set at a time.

For any common added polytope $K$, the maximizing face of a sum is the sum of the maximizing faces. At a fixed point of the sum choose one decomposition for all probes. Defects add and are nonnegative. Therefore a lower bound on point lists survives every further addition. Distinct exposed faces of a summand remain distinguished in the sum by the [supervisor's face identity](../../reports/2026-12-30-025116-prefix-faces.md#why-the-positive-lift-must-pay). Under arbitrary deletion or redesign apply the main theorem anew whenever the resulting pair still has the full identity and positive lift budget. Counts alone do not force high lift complexity beyond their logarithms.

An invertible affine recoding transports all of these faces by the corresponding map, using inverse transpose on the original prices. Translations give linear offsets that cancel in defects. Split them compatibly in a sum. Pay for the matrix, wiring and denominator clearing. The nearby-price statement uses the original norm or its transported ball. For the explicit integer XOR conversion see [the price accounting](menus.md#costs-and-checks).

## Replay

Run `python3 -B controls.py`. At sizes $(t,m)$ equal to $(2,2),(2,3),(3,2),(1,3)$, it checks 4, 36, 8 and 6 different winning faces on controls with 266, 8228, 5647 and 530 binary points. The first three cases have 4, 36 and 24 extra boundary winners counted across orders. It checks unique optima on all 127 nonempty masks for seven switches. Integrality and open neighborhoods are human proofs.
