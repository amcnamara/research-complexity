# Many witnesses on every single correlation wall

**Claim.** Write $`C_n`$ for the convex hull of the singles and pair products $`p(x)`$ of all binary words, $`D=n(n+1)/2`$. Fix an edge $e$ and a positive integer budget $b$. Define its open wall $`U_e=\{w:F_{C_n}(w)=e\}`$, relatively open in the hyperplane $`W_e`$ perpendicular to the edge. Choose $`2\le m\le (n-2)/2`$, $`g=\lfloor(n-2)/(2m)\rfloor`$. There is a family of integer prices in $`U_e`$, chosen **before** either summand or lift, with the following property.

Suppose $`C_n+Q=R`$ for nonempty real polytopes and one ordinary polyhedron with at most $b$ inequalities maps affinely onto $R$. Equations, auxiliary dimensions and unbounded fibers are allowed. For a single list of $J$ arbitrary points of $Q$, require at every test price $w$ at least one listed $q$ with $`h_Q(w)-w\cdot q\le 1`$. Then

```math
 J\ \ge\ \left(\frac{(3/2)^m-1}{b}\right)^{g^2}.                 \qquad (1)
```

For $`b\le n^p`$ with fixed $p$, take $`m=\lceil4\log_2(2b)\rceil`$. For large $n$ the binary logarithm is $`\Omega_p(n^2/\log n)`$. The price entries have polynomial magnitude and the two endpoints of $e$ are the **only** target winners at every test, with gap at least one to all other words. The result holds for every edge of the same pair simultaneously. It lower-bounds, separately at each edge, all of the following counts.

* The number of distinct exposed negative faces at the integer prices.
* The number of vertices of the orthogonal projection of $Q$ onto $`W_e`$ that are uniquely exposed somewhere in $`U_e`$.
* The number of edges of $R$ witnessing that *one* adjacency after contraction to $`C_n`$.

The first assertion follows by listing one point per face. The other two counts are equal by the argument below. They need not be realized uniquely on the grid. No negative lift assumption is needed.

**Attribution.** The product menus and the rate in (1) come from [the earlier independent intersection tests](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/menus.md) at `171280db2ffd8a31d1fd7c370c592a261d325e91`. Those test many target faces with ties across blocks. Here we force a prescribed two-way tie alone, including on a finite integer family, and count actual wall pieces. The fixed margin erases the zeros used in that rectangle argument. The proof below restores rectangles by thresholding. The stronger real-price comparison at the end has a separate input.

## An exposed join at any two words

For $`n\ge2`$ any two distinct words can be recoded to $`(1,0,a)`$ and $`(0,1,c)`$. Choose two positions where they differ and complement as needed. If they differ only at $k$, first keep bit $k$ and replace every other bit by its XOR with bit $k$. This makes them differ everywhere. These changes are invertible affine maps on the displayed vectors. For the XOR change the new products away from $k$ are $`x_ix_j+x_k-x_ix_k-x_jx_k`$, and those involving $k$ are $`x_k-x_kx_i`$. The operation is its own inverse. Permutations and complements are likewise affine. Transport the whole identity by the linear part, placing the translation on the target and positive side. Pulling back a price omits a constant and preserves every gap.

In these coordinates write words as $`(s,t,z)`$ and let $`d_H`$ be Hamming distance. The penalty

```math
 \Delta=st+s\,d_H(z,a)+t\,d_H(z,c)
```

is a nonnegative integer and linear on the display. Its zero words are the two endpoints and the whole base $`(0,0,z)`$. Thus $`-\Delta`$ exposes the join of $e$ and a copy of $`C_{n-2}`$. The two selector coordinates show the affine independence of the endpoint pair from the base. Pricing $`s+t`$ second selects exactly $e$, proving adjacency as well.

Take any score $`v\cdot p(z)`$ with known upper bound $B$ on the base. Set $`L\gt0`$, $`H=LB+\eta`$, and define the ambient price by its scores

```math
 L v\cdot p(z)
 +s(H-Lv\cdot p(a))+t(H-Lv\cdot p(c))-(3K+1)\Delta ,
 \qquad K=|H|+L\lVert v\rVert_1.                                  \qquad (2)
```

Each of the first three terms has absolute value at most $K$. A penalty of at least one makes their combination strictly negative. For $`B\ge0`$ and $`\eta\gt0`$, the two endpoints both score $H$, all base words score at most $`H-\eta`$, and no other word ties. At $`\eta=0`$ all tight base words also win. This distinction will matter twice.

## Strict integer tests and the lost zeros

Use $g$ groups of $m$ bits on the left and $g$ such groups on the right of the base. Ignore spare bits. Independently at every group pair $`(i,j)`$ choose a nonempty subset $`A_{ij}\subseteq[m]`$. For the base score $v$, each cross pair of positions in $`A_{ij}`$ gets coefficient $1$ at equal positions and $-1$ otherwise. Within the same side, pairs in different groups get $-2$. All remaining coefficients are zero.

Each cross block contributes $`2|X\cap Y|-|X||Y|\le1`$ for its two active position sets restricted to its chosen subset. If $u$ left groups and $l$ right groups are active, the total is at most $`ul-u(u-1)-l(l-1)\le1`$, since twice the difference from one is $`(u-l)^2+(u-1)^2+(l-1)^2`$. Hence take $`B=1`$. In slot $`(i,j)`$ use as a column the base word with precisely $S$ active on both those groups and no other ones. Its base slack is $`(1-|A_{ij}\cap S|)^2`$.

Choose $`\eta=1`$ and $`L=4b^2(m^2+1)`$ in (2). Fix $`q\in Q`$ and collect all menus it serves within defect one. Project these menus to one slot. For each resulting subset $A$ pick any realizing menu, retaining all other coordinates of that price. On the columns just specified translated by this **same** $q$, the positive support slack divided by $L$ equals

```math
 M(A,S)=(1-|A\cap S|)^2+(1+d_A)/L,\qquad 0\le d_A\le 1,             \qquad (3)
```

where $`d_A`$ is its negative defect. Lift each translated column just once for all these rows. By affine Farkas each positive support slack is a nonnegative combination of the lift slacks. A possible nonnegative constant vanishes at an attained optimum. Thus (3) is a sum of at most $b$ nonnegative rank-one tables. This uses no bound on the number of lift vertices or unique choices in a fiber.

For every disjoint entry choose one factor contributing at least $`1/b`$. For each factor take the rectangle of all rows and columns occurring in the entries assigned to it. A cross entry in that rectangle has factor value at least $`1/(b^2(m^2+1))`$. Indeed the product of the two cross values equals the product of the two assigned values, and the other cross value is at most the full entry, at most $`m^2+1`$. No singleton intersection is possible there since $`2/L\lt1/(b^2(m^2+1))`$. The strict inequality is essential. Thresholding by positive support alone would give the wrong rectangles.

By [Kaibel and Weltge, v6, proof of Theorem 1, pp. 3–4](https://arxiv.org/pdf/1307.3543v6#page=3) ([published paper](https://doi.org/10.1007/s00454-014-9655-9)), each such rectangle contains at most $`2^m`$ disjoint pairs. Hence the slot projection $`\mathcal A`$ has $`\sum_{A\in\mathcal A}2^{m-|A|}\le b2^m`$. Give each slot the distribution proportional to $`2^{m-|A|}`$ on nonempty sets, total weight $`3^m-2^m`$. The family served by $q$ lies inside the product of its projections. Under the product distribution its mass is at most $`(b/((3/2)^m-1))^{g^2}`$. Summing over the list proves (1). With the stated $m$, each factor in (1) has log at least $`m/2-\log_2(2b)\ge m/4`$ and $`g\ge(n-2)/(4m)`$.

The family is not enumerated in polynomial time. One specified menu has $`g^2m`$ bits and gives $`O(n^2)`$ integer coefficients. Before recoding, magnitudes are $`O(Ln^3)`$ by expanding the penalty. The pullback has bounded integer entries, so even the crude $`O(Ln^5)`$ suffices. Indexed binary length is $`O(n^2\log(2nb))`$ and forming one price costs polynomial bit time. The bound uses the supplied budget ceiling and an unscaled defect of one. Each term is tested on the same prices.

## From a list to adjacencies

Let $T$ project orthogonally onto $`W_e`$. At $`w\in U_e`$ we have $`TF_Q(w)=F_{TQ}(w)`$. List one preimage per projected vertex that wins uniquely somewhere in $`U_e`$. This list meets every tested face. At a tie perturb within $`U_e`$ to avoid the finitely many hyperplanes between distinct projected vertices, then pass to a constant subsequence of winners. Equivalently, a strictly losing projected vertex stays out under a sufficiently small perturbation.

Whenever a projected vertex wins uniquely, the full negative face is its entire fiber, a point or a segment parallel to $e$. Adding $e$ gives an edge of $R$ with the required summand. Different projected vertices give different edges, since the projected edge is a single translated point. Conversely every edge of $R$ with summand $e$ arises this way, since its other summand must lie in a line parallel to $e$. These are precisely the crossing edges of the two connected label classes in the [contraction](adjacency.md). No switching claim about a chosen hidden implementation is needed.

## Stronger rate on real prices, conditional on the conflict rows

The [conflict-row argument, (4)–(6)](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de` gives a second comparison. Use its **ambient** menus on the $`n-2`$ base bits. They have support at most $B$ and slot columns whose scores are $`|W\cap S|`$ for the chosen local row and independent set. Apply (2) with $`L=1`$. A finite list exactly meeting every negative face for $`w\in U_e`$ also meets the face at $`\eta=0`$ for each menu. Let $`\eta\downarrow0`$ and use finiteness and continuity, one menu at a time.

For each listed $q$ and each represented local row choose such a menu on which $q$ wins at the limit. The translated columns have **exact** surplus $`B-|W\cap S|`$. Thus the local table on these rows has nonnegative rank at most $b$. In the notation there, (4) bounds its uniform row fraction by $`2rb/\rho`$. Taking the product over the $`gt`$ slots gives $`J\ge(\rho/(2rb))^{gt}`$. With the graph input and sizes of that note, based on [Göös, Jain and Watson, ``4.3–4.4](https://arxiv.org/pdf/1604.07062v1#page=10), this gives $`\log_2 J=\Omega_p(n^2/\log\log n)`$ for polynomial $b$ on **each** open wall. This application takes the earlier local matrix and subfamily estimates as premises. No independent verdict on them or finite integer bound at this stronger rate is claimed. It uses no further preprint strengthening.

## Boundary and replay

An edge with many positive witnesses still merges to **one** edge. A product of short intervals can have exponentially many vertices with a linear lift. The [polygon test](adjacency.md#one-matching-wall-many-witnesses) realizes many such witnesses even for a scalar of cost one. Neither the counts on different edges nor the costs of separate optimizer lists may be added without controlling overlap in the same representation. The new necessity holds for every small positive lift, including after changing the pair. It leaves the unrestricted price open.

Run `python3 -B edge_check.py` here. The [exact checks](edge_check.py) cover all 2,666 word pairs for two through six bits, 98,304 evaluations of the strict price and 1,536 column identities. They test the geometry and arithmetic, without solving a rank minimization. [Walls.lean](Walls.lean) proves the rank-one crossing estimate, the strict base gap and the penalty bound. Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walls.lean")
```

Each printed axiom list contains only `propext`, `Classical.choice` and `Quot.sound`. The geometric, lifting, combinatorial and asymptotic arguments are human proofs. Priority remains open.
