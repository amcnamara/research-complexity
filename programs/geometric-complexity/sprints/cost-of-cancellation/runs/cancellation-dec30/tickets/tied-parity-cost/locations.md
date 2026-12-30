# Two optimizers in one refined face force a quadratic list price

**Author claim with a published input only.** For every sufficiently large $n$ there is a **single** layout in [the projected parity problem](occupied.md), with a connected simple graph of maximum degree three, one payload copy and $`t=\Theta(n)`$ selectors, chosen before either lift. At **every** parity menu, even just one prescribed in advance, suppose

```math
 \pi F_R(v)=T_w+\pi F_Q(v),\qquad
 \mathrm{xc}(R)=b\le 2^{c n/\log_2 n}                              \qquad (12)
```

for a sufficiently small absolute constant $`c\gt0`$. Here $`v=L u+\pi^\top w`$, $`L\ge n^2+1`$. No budget on $Q$ is assumed. Put $`A=\pi F_Q(v)`$. If a union of $J$ affine spaces of dimension at most $p$ meets every maximizing face of $A$, then

```math
 p+\log_2 J=\Omega(n^2).                                             \qquad (13)
```

Their directions may all be different. In particular $`\log_2|\mathrm{vert}(A)|=\Omega(n^2)`$ and $`\dim A=\Omega(n^2)`$. This uses [Göös, Jain and Watson](https://arxiv.org/pdf/1604.07062v1#page=8), without the stronger approximation preprint. The argument below gives the same lower bound on a much more specific list of locations. It counts actual points or affine spaces. It gives only a linear lower bound in $D$ on negative inequalities by itself.

### A stronger location statement

Fix half the slots, rounded down, as the reserved slots. Inside $`T_w`$ take the fully occupied face supported in the reserved slots. Call it $E$. Let $`U_E=\mathrm{span}(E-E)`$. Consider the vertices of the image of $A$ modulo $`U_E`$ whose whole fibers are exposed on $A$ by some price exposing exactly $E$ on $`T_w`$. These fibers are pairwise disjoint exposed faces. Their quotient vertices alone satisfy (13) in the quotient space. Every such fiber has dimension $`\Omega(n^2)`$ and itself satisfies (13) for covering its vertices. The **same** target winner $E$ persists for all these fibers. The graph, menu, slot division and $E$ can all be fixed before the pair.

A sequence of cross-coordinate refinements is equivalent to an arbitrarily small cross perturbation of the original price. For a finite sequence, refine in order by sufficiently small positive multiples, preserving strict losses on the finitely many vertices of both terms and the target. Thus (13) also holds if the list in the ambient space need only supply some negative optimizer at every sufficiently near cross price. In this case first project the list to the retained coordinates. Each of the selected faces is reached arbitrarily close, and a further generic refinement can force any required projected vertex. No lower bound on the radii of validity on the unknown real lifts is used.

## A hard local input and a layout

For all sufficiently large powers of two $m$, take a bounded-degree graph $H$ on $m$ vertices and a family $`\mathcal W`$ of distinct binary weights on it with common positive valid bound $B$ on all independent sets. We use

```math
 \rho=\mathrm{rank}_+\big[B-|W\cap I|\big]_{W\in\mathcal W,\ I\ \mathrm{independent}}
       \ \ge\ 2^{c_0 m/\log_2 m}.                                   \qquad (14)
```

This is the ordinary binary-row consequence of [Göös, Jain and Watson, Theorem 3 and sections 4.3–4.4, equation (2)](https://arxiv.org/pdf/1604.07062v1#page=10), [journal](https://doi.org/10.1137/16M109884X). More precisely, use the [routing observation](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/sparse.md#quantitative-regimes) at `2f62840508731f0164fc5c50ef87903676976cf5` with $s$ a sufficiently small constant times $`m/\log_2 m`$, rounded down. A bounded-degree permutation network on $`O(s)`$ wires with paired outputs gives an $s$-routable graph of size $`O(s\log s)`$ using the input terminals. The gadget reduction has constant alphabet and bounded degree. Its slack table at the number of constraint cliques minus one already has log rank $`\Omega(s)`$ on the designated columns. Adjoin all independent sets, remove duplicate rows, and pad the graph to $m$ by isolated vertices of zero price. These steps preserve the lower bound. This uses the published input in [the earlier comparison](../conflict-cover/flats.md#inputs-consequences-and-limits) at `3b757339d7d1d59a5ca1b50c1b714af9721ef767`.

Use $H$ on the inputs of [the real displacement lemma](spread.md), including the optional leaf at each output. This gives a connected simple graph $G$ of maximum degree three, of order $`\Theta(m)`$. Choose $`m=\Theta(n)`$ a power of two sufficiently small that $`r=\sum_a8^{\deg_G a}\le n/2`$, and $`t=\lfloor n/2\rfloor`$. This is possible with absolute constants, since $`r\le512|V(G)|`$. Unused labels do no harm. For large $n$ take $c$ in (12) small enough that

```math
 2mb/\rho \le 1/8 .                                                  \qquad (15)
```

For the next argument let $N$ be the number of tested slots, either all $t$ slots or just the complementary slots when reserving $E$. Both choices give $`N=\Theta(n)`$.

## Which face operations are available

Start at (12). Restrict the positive lift by an equation for its own optimal value. Now the equality is an exact sum in the retained coordinates. Any further exposed face and any linear map applied to both terms preserve an exact sum at no extra inequality cost. Work first on the fully occupied face in all slots. Leave each reserved slot as it is. Apply the following operations in all tested slots simultaneously, retaining the unprojected face until the measurements below are made.

1. Choose per slot a bit on each edge giving the prescribed parity equations except at one chosen vertex. Keep the assignment labels whose corresponding linear form on each triple has this fixed edge value, by penalizing all other entries. Every assignment of the last two edge bits extends uniquely to its first bits. Label consistency at the two ends is already enforced.
2. Orient each edge. Treat the second bit as a copy of the tail vertex bit and the third as a copy of the head vertex bit. Forbid any label disagreeing on its copies of the local vertex bit. All graph vertex bits are now independently selectable. Sum the local coordinates with vertex bit one to read that bit. Sum those with both endpoint bits one at a designated incident vertex to read each edge product. We obtain the graph correlation hull of $G$ in each tested slot, with all readings zero on inactive slots. This is the [projected face transfer](../expanded-probes/parity.md#a-face-of-the-projected-winners) at `578aa0872bdc7be8192688ebf1387a80a2811c2f`.
3. Expose the path equalities and homogeneous restrictions in [the graph construction](spread.md#converting-the-equations-into-a-graph-face). For each slot and each of its $2m$ output bits make an independent choice $`\sigma_{ij}\in\{0,1\}`$. Require its leaf bit to equal $`\sigma_{ij}`$ times the output. Thus the support equations on the target in slot $i$ include

```math
  Z_{ij}=\sigma_{ij}Y_{ij},\qquad
  X_i\ne0\ \Longrightarrow\ |\mathrm{supp}(Y_i)|\ge 2^{-60}m .        \qquad (16)
```

Here $`X_i`$ reads the input vector, $`Y_i`$ the designated outputs and $`Z_i`$ their leaves. The implication holds on the **entire real direction space** of this target face by homogeneity and the lemma. All three maps are fixed before the $`\sigma`$ choices. All the restrictions are exposed by maxima of zero in every slot, apart from full occupation which has the same positive value in all slots. Thus the target consists of the hull of the surviving slot faces together with $E$ when reserved. Its input image in each tested slot contains every independent-set indicator there. Let $`\lambda`$ be the sum of the slot masses over tested slots, read using one entire clique per slot. It is one on each tested generator and zero on $E$.

Call this target face $`S_\sigma`$. Use all the same exposing prices on $A$, taking its own maximizers and retaining **all** ties. Apply one further test constant on $`S_\sigma`$, uniquely exposing a vertex of the current negative image modulo $`\mathrm{span}(S_\sigma-S_\sigma)`$, as in [the restriction proof](occupied.md#what-any-one-projected-tie-costs). Denote the remaining negative face by $`A_\sigma`$. We have

```math
 \mathrm{xc}(S_\sigma+A_\sigma)\le b,\qquad
 A_\sigma-A_\sigma\ \subseteq\ \mathrm{span}(S_\sigma-S_\sigma).    \qquad (17)
```

All measurements in (16) therefore apply to differences within $`A_\sigma`$. They are linear and vanish on $E$, so they factor through the quotient by $`U_E`$. This step does not require an edge or a vertex of the target to lift uniquely.

## Why some two points must differ in many slots

For each menu of inner rows $`W_i\in\mathcal W`$ use the price on the restricted sum

```math
 \ell=\sum_{i=1}^N\mathbf1_{W_i}\cdot X_i-B\lambda .                \qquad (18)
```

Its target maximum is at most zero, and is zero when $E$ is present. Suppose a set of points in $`A_\sigma`$ meets the maximizing faces for all these prices. When reserving $E$, one can insist on representatives of the specified quotient vertices alone. Indeed $E$ still wins at (18). Next maximize $`-\lambda`$ to leave precisely $E$ on the target, then break remaining quotient ties by a generic price constant on $E$. Compose with the previous prices in order. The resulting negative maximizing face is a full fiber of $A$ modulo $`U_E`$ since the combined price is constant along $`U_E`$ and picks a unique quotient vertex. The entire fiber is inside $`A_\sigma`$ and wins at (18). Any representative works. Without reserved slots take one point of the covering set per needed face.

**Claim.** Some two of the chosen points differ under $`X_i`$ in at least $`N/2`$ slots.

Here is the row estimate used in the proof. Write $`f(V)`$ for the nonnegative rank of the local matrix restricted to row set $V$. On nonempty subfamilies maximize $`f(V)^m/|V|`$ and let $`\mathcal H`$ be one maximizer. Then $`f(\mathcal H)\ge\rho/2`$ since there are at most $`2^m`$ rows. A subfamily of $`\mathcal H`$ of rank at most $b$ occupies fraction at most $`2mb/\rho`$. Indeed the rank of its complement is at least $`f(\mathcal H)-b`$ by stacking factorizations. Maximality bounds the removed fraction by $`1-(1-b/f(\mathcal H))^m\le mb/f(\mathcal H)`$. Use (15). This is the [earlier row selection](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md#a-row-family-resistant-to-cheap-subfamilies) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de`.

For any one point $`q\in A_\sigma`$, all menus it serves use a subfamily of rank at most $b$ in **each** slot. To see this choose for each slot and independent set one surviving target column $p$ with that input. Give $p+q$ one lifted point across all tested rows. At a served menu its positive slack is exactly

```math
 h_{S_\sigma}(\ell)+B-|W_i\cap I|.
```

Add the same nonnegative correction $`-h_{S_\sigma}(\ell)`$ across the row. This is zero in the reserved case. By optimal LP multipliers the slack uses at most $b$ products on the lifted inequality slacks. A constant can use those same factors by adding the optimal multipliers at two opposite positive-width prices and dividing by the width. Width exists because of the distinct input columns. Restricting to one realizing menu per local row proves the rank assertion, also with unbounded fibers. No selection of a new column lift with the price is permitted or needed.

Now sample the $N$ rows independently uniformly from $`\mathcal H`$. Fix one chosen point $`q_0`$. For a subset $I$ of slots consider just points agreeing with $`q_0`$ under every $`X_i`$ outside $I$. **Condition on the rows in $I$**. Inside this group all outside terms in (18) are constant across points. One representative maximizing the remaining expression, including $`-B\lambda`$, serves every conditional menu served by this group. One can work with a finite set by choosing one point per menu. The group therefore serves conditional mass at most $`(2mb/\rho)^{N-|I|}`$ by the preceding rank assertion and independence of the remaining rows. No independence of optimizer choices was assumed.

If no two chosen points differed in at least $`N/2`$ slots, the groups with $`|I|\lt N/2`$ would cover the menu space. Their total mass is bounded by $`2^N(1/8)^{N/2}=2^{-N/2}\lt1`$, proving the claim. More generally this bounds the mass attainable by any such restricted list.

## Counting over the same list

There are $M=2mN$ independent binary choices in (16). For each of their $`2^M`$ settings, the claim gives a difference $v$ of two points from the list, in the same refined face. In the reserved case take differences of their quotient locations. By (16)–(17), the pair of support sets

```math
 \big(\mathrm{supp}(Yv),\mathrm{supp}(Zv)\big)
```

fixes at least $`2^{-62}M`$ choices. At every nonzero entry of $Yv$, the corresponding entry of $Zv$ is nonzero exactly for a kept bit. The linear maps used for this count are those **before** any of the choices.

Suppose the list is covered by $J$ affine spaces of dimension at most $p$. Differences between a specified pair of spaces lie in a linear space of dimension at most $2p+1$, by adjoining a difference of base points to the two direction spaces. On an $l$-dimensional linear space the zero sets of $2M$ linear forms number at most $`\sum_{j=0}^l\binom{2M}{j}`$. For any given vector choose a basis from the forms vanishing on it. The other vanishing forms are exactly the forms in their span. Thus

```math
 J^2\sum_{j=0}^{\min(2p+1,2M)}\binom{2M}{j}\ \ge\ 2^{2^{-62}M}.       \qquad (19)
```

For a sufficiently small fixed $`\delta\gt0`$, $`2H_2(2\delta)\lt 2^{-63}`$ with $`H_2`$ binary entropy. If $`p\le\delta M`$, the log of the sum is at most $`2^{-63}M`$ for large $M$, by the binomial tail bound. This proves (13). In fact for a list of points the support is fixed by each pair and the binomial factor can be omitted.

For the assertion about each retained fiber, the positive winner at its exposing price is $E$ plus that whole fiber. Use the very same proof without reservations on the slots of $E$, which are already fully occupied. Their number is still $`\Theta(n)`$. Thus each fiber satisfies (13), including its dimension consequence by taking one affine space. If the original covering set need only meet every exposed face of $A$, it meets every such fiber. Its projected affine spaces cover their quotient vertices. This proves all assertions above.

### A local edge consequence

Use just one chosen slot, maximizing its mass first. In (17) every remaining negative difference then lies wholly in that slot. For each $`\sigma`$ at least one edge of this face has a nonzero input image, by the claim with $N=1$ and edge connectivity of the graph of a polytope. It is an edge of $A$. For a cover of the edge directions of $A$ by linear subspaces, intersect each space with the chosen slot. If these intersections all have dimension at most $p$, (19) holds with $J$ in place of $`J^2`$, $p$ in place of $2p+1$ and $M=2m$. Even the cover of just these eligible edges suffices. Thus every slot needs a space of intersection dimension $`\Omega(n)`$, or the list has size $`2^{\Omega(n)}`$. In particular polynomial lists of lines, including fixed zonotope generators, cannot suffice on the projected negative winner at budget (12). This is a restriction on edge directions after projection. Edges of an image have parallel preimages in the sense that some edge of their pulled-back face projects nontrivially along the edge. This follows again by connectivity.

This complements [the signed partition test](../shallow-image/result.md) at `37233857fb2b6042156a4a0c83043bba41fc68e9`. That argument can demand much larger relative intersection dimension for polynomial lists on its cut subspaces. Here the graph itself carries the spread equations, and the count across **pairs of optimizers** works even for affine spaces of unrelated directions. A small lift can still have many edge directions.
