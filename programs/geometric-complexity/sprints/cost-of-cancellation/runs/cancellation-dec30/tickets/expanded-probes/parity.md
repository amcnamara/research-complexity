# The old intersection fails every balanced parity menu

**Author deductions.** Use the binary parity menus from [the paired table](../paired-slack/conflict.md) at `b621d6fa7a62ce89ef536a48787dd8c8b16b14f1`. In the balanced layout a single point of **every** original split relaxation beats **every** such menu. Even after redesign, exact projected ties at **one** such price force a virtual pair for a free sum of stable-set polytopes. For a particular choice of the base graph this forces exponentially many vertices on that one projected negative winning face, under a polynomial positive budget. This last statement uses the published communication lower bound. It concerns the cost of a list of points, leaving the cost of lifting their convex hull open.

## The tests

Take a connected loopless simple graph $`G`$ of bounded degree with $`k\ge2`$ vertices. Write $`K(G)`$ for the conflict graph with a clique at each vertex $`a`$, indexed by assignments $`\alpha`$ of three bits to each incident edge. Between cliques put conflicts at disagreeing assignments of a shared edge. Thus $`r=|V(K(G))|=\sum_a 8^{\deg a}\ge8k`$. With fixed degree bound, $`K(G)`$ has bounded degree too.

Use $`g`$ copies of $`K(G)`$ and $`t`$ selector labels, $`gr+t\le n`$. In the singles and unordered pairs of $`C_n`$ give price $`u=-1`$ on conflicts, pairs in distinct copies and pairs of selectors, zero otherwise. Keep by $`\pi`$ only the $`grt`$ cross pairs between copies and selectors. A slot uses a particular copy and selector. At zero conflict a word occupies at most one slot, recording there an independent set of $`K(G)`$. The zero record can have other completions.

In **each** slot fix any odd-total vector $`b`$ of charges on $`G`$ and any two-bit vector $`\gamma_e`$ per edge, with the same coefficients on both ends. The mask $`w`$ has a one for label $`(a,\alpha)`$ in this slot exactly when

```math
 \sum_{e\ni a} f_e(\alpha_e)=b_a \pmod 2,\qquad
 f_e(c)=c_1+\gamma_{e1}c_2+\gamma_{e2}c_3 \pmod 2.
```

These are the [Göös, Jain and Watson rows, v1, sections 4.2–4.4 and 5](https://arxiv.org/pdf/1604.07062v1#page=9), [journal](https://doi.org/10.1137/16M109884X). The first bits of the price-side gadget inputs modify the fixed charges by incident sums. Every even modification is possible, since the two-endpoint indicators of edges span the even subspace on a connected graph. Indeed paths realize all two-vertex changes.

For $`v=(n^2+1)u+\pi^\top w`$ conflicts lose even against zero. Each independent set in one slot extends to a consistent edge assignment. At most $`k-1`$ equations hold since summing all equations gives a parity contradiction. To attain $`k-1`$, toggle any one charge, fix edge bits $`y_e`$ with those incident sums and let $`f_e(\alpha_e)=y_e`$. Every choice of the two remaining bits per edge extends uniquely. Use all $`k`$ labels, even the failing one. Each slot attains the same support. The identical description holds for the winners at $`w`$ on $`\pi F_{C_n}(u)`$.

## An adverse point on every actual row

Put all payload labels on one side and the selectors on the other, allocating unused labels arbitrarily. Use the point of [the all-splits test](intersection.md#a-point-in-every-split) with singles $`1/n`$, opposite pairs $`1/(2n)`$ and all other pairs zero. The decomposition there used only the two counts inside a split, so the sides can have unequal sizes. All charged conflicts vanish. Half of every local table scores one by the involution flipping one first bit. Thus on **all** these prices, including any rank-selected subfamily, the point scores

```math
 \frac{grt}{4n}\quad\text{against}\quad k-1 .
```

Already $`t=gr`$, $`n=2gr`$ gives $`gr/8\ge k`$. For $`t=\lfloor n/2\rfloor`$, $`g=\lfloor(n-t)/r\rfloor`$ and $`r=o(n)`$ the score grows as $`n/16`$ up to relative error tending to zero, while the target is $`o(n)`$. In these layouts the order of the erroneous support on the zero-conflict face is sharp. Taking the selector split forces the sum of selector singles to be at most one, as its internal pair sum vanishes. Every two-label split bounds the internal pair by either single, so the total cross score is at most $`gr`$. This uses the original control. No claim is needed about every strengthened intersection.

Every common addition preserves the support gap. Changing the pair can repair even all the scalar values at once. The [paired factorization](../paired-slack/conflict.md#one-or-many-slots) gives the price-family comparison at $`O(n^2)`$ inequalities for the conflict part by itself. One may introduce one nonnegative variable per factor and equate all tested slacks to their common row map on those variables. A bounding box containing all required sums costs another $`O(n^2)`$ inequalities. This argument relies on the cited author construction for the numerical table. The next deduction is independent of it.

## A face of the projected winners

For a polytope $`P`$ write $`J(P)=\mathrm{conv}\bigcup_{i,j}\iota_{ij}P`$ where $`\iota`$ places one copy in a slot with zeros elsewhere. Write $`\mathrm{COR}(G)`$ for the hull of vertex bits and their edge products. Put $`T=\pi F_{C_n}(v)`$. The following operations take faces and linear images only.

1. Maximize the sum of **all** coordinates of $`T`$. The value is $`k`$. The surviving generators occupy a slot and specify every local assignment, including one losing local entry.
2. In each slot choose the preceding $`y`$ for its own charges. Set to zero every coordinate with any $`f_e(\alpha_e)\ne y_e`$. This is a face by nonnegativity, simultaneously in all slots. Its generators in each slot are all assignments of two independent bits per edge. The first bit has been determined locally.
3. Orient edges arbitrarily. Regard the second bit as the bit of the tail and the third as the bit of the head. At each vertex forbid local labels in which its own copies of its bit disagree. Again this sets only nonnegative coordinates to zero. Consistency across the two ends was already enforced by conflicts. Now the remaining assignments in any slot are in bijection with arbitrary vertex bits $`x`$.
4. Sum local label coordinates at a vertex where its bit is one to read $`x_a`$. At one designated end of each edge sum the coordinates where both endpoint bits are one to read $`x_a x_b`$. All readings of an unoccupied slot are zero. Thus the image is exactly $`J(\mathrm{COR}(G))`$. Setting all product outputs to zero gives $`J(\mathrm{STAB}(G))`$ on deleting the products. In particular the common zero here is realized with **full** occupation of a slot.

At bounded degree these restrictions and maps use $`O(grt)`$ nonzeros. On the paired polytopes the face operations use exposed scores with the respective *own* optimal values. One must not set their coordinates to zero just because the target coordinate is zero.

Suppose that for this one $`v`$ nonempty polytopes $`R,Q`$ satisfy the projected equality

```math
 \pi F_R(v)=T+\pi F_Q(v).
```

Let their lifts have $`b_+,c_-`$ inequalities with equations free. Taking the corresponding faces of both terms and applying the maps proves

```math
 \mathrm{vxc}(J(\mathrm{STAB}(G)))
 \le \mathrm{vxc}(J(\mathrm{COR}(G)))\le b_++c_- .
```

Here $`\mathrm{vxc}`$ counts both sides as in [the contact proof](contacts.md). We need no global containment for this implication. Scalar correctness throughout any open set of cross perturbations about $`v`$ suffices by directional derivatives. The same proof applies if the equality is imposed at $`w`$ on the three projected primary faces instead. This is a **separate** hypothesis on a redesigned pair. The fixed ambient penalty need not expose a secondary face of $`Q`$ inside its primary face.

This result only uses the cross coordinates. In the whole ambient winning face one could also use pair products of arbitrary local readings from different vertices. Those products are discarded by $`\pi`$. A small factorization on all originally supplied columns certifies neither projected equality nor those extra readings.

## An unchanged routable graph

Even before choosing a special layout there is a direct consequence for **any** $`s`$-routable $`G`$ of maximum degree $`\Delta`$. Routability means some $`2s+1`$ terminals admit edge-disjoint paths for every partial pairing. For $`d\ge2`$ and

```math
 d(1+\Delta(d-1))\le2s+1
```

we have $`\mathrm{vxc}(C_d)\le b_++c_-`$. Use steps 1 and 2, and restrict to a single slot by maximizing the number of occupied coordinates there. Use the two free bits differently from step 3.

Take a rooted spanning tree. Remove the subtree at a deepest vertex having at least $`d`$ terminals below it, counting itself. Each child subtree has fewer than $`d`$, so at most $`1+\Delta(d-1)`$ terminals are removed. The remaining tree stays connected if nonempty. Repeat to get $`d`$ disjoint connected trees, each with at least $`d`$ terminals. Assign one distinct terminal in each tree to each other tree. The resulting partial pairing has $`\binom d2\le s`$ pairs. Take routing paths, one for each pair of trees.

Equate the second bits on the tree edges in tree $`i`$ to a common bit $`x_i`$ by requiring equality locally at every vertex. Every terminal in use has an incident tree edge. Propagate a constant **third** bit on each routing path by equality at its internal vertices. At the endpoint in the lower-indexed tree set that bit equal to its tree bit. At the other endpoint read the product of the incoming bit and that tree's own bit. These are sums of local coordinates as before. A path may use a tree edge and several paths may meet at a vertex. Each edge carries at most one instruction of each kind, and local restrictions on different incidences can all be imposed by forbidding labels. Every choice of $`x`$ extends, and the linear outputs are exactly its correlation coordinates on generating words.

This gives $`d=\Omega_\Delta(\sqrt{s})`$ at fixed degree. It gives only order $`\sqrt{\log n}`$ from this argument when $`s`$ has order $`\log n`$. The next construction uses all slots instead and counts vertices on the negative side.

## A single price with many surviving negative vertices

For every fixed $`p\ge1`$ choose the following layout before the pair. With $`b_+\le n^p`$, the projected equality at **any one** of its parity menus implies

```math
 \log_2|\mathrm{vert}(\pi F_Q(v))|
 \ \ge\ \Omega_p(n^2/\log\log n).
```

Use the [old negative-face proof, (4)–(6) and published input](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md#published-input-and-choice-of-sizes) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de`. Here is the precise substitution and dependence.

* Take its bounded-degree connected $`s`$-routable graph $`G_0`$ with $`O(s\log(2s))`$ vertices, $`s=\lceil C_p\log_2 n\rceil`$. Take $`G=K(G_0)`$. It contains a copy of $`G_0`$ by choosing at each vertex the local assignment giving opposite first bits at opposite ends of each oriented edge. Consequently $`G`$ is connected and $`s`$-routable too. The tested payload graph is $`K(K(G_0))`$. Both orders are $`O(s\log(2s))`$, since the degree bounds are absolute constants, potentially very large. Use $`t=\lfloor n/2\rfloor`$ and $`g=\lfloor(n-t)/r\rfloor`$ with this **outer** order $`r`$. This is a choice of allowed layout, without assuming an arbitrary original graph has the same property.
* [Göös, Jain and Watson, Theorem 3, Corollary 4 and section 4.4](https://arxiv.org/pdf/1604.07062v1#page=8) give binary rows on the **inner** graph $`G`$ of common bound $`B`$ and nonnegative rank $`\rho\ge 2^{c s}`$ on independent-set columns, for some absolute $`c\gt0`$ at large $`s`$. The satisfying tables in section 4.2 already have one consistent entry per vertex. They give the minterm columns in section 4.3. Enlarging the column family to all independent sets cannot reduce rank. This is the only deep input in this estimate. The polytope $`J(\mathrm{STAB}(G))`$ obtained above uses exactly these columns in each slot. The positive side still costs at most $`b_+`$. Its new negative partner $`A`$ is an image of a face of $`\pi F_Q(v)`$.
* For clarity let $`h=|V(G)|`$. For a subfamily $`U`$ of the inner rows let $`K_U`$ be their nonnegative rank. Maximize $`K_U^h/|U|`$ over nonempty subfamilies. Since there are at most $`2^h`$ rows, $`K_U\ge\rho/2`$. If $`L\subseteq U`$ has rank at most $`a`$, maximality gives $`1-|L|/|U|\ge(K_{U\setminus L}/K_U)^h`$. Using subadditivity and $`1-z^h\le h(1-z)`$ for $`0\le z\le1`$ yields $`|L|/|U|\le2ha/\rho`$.
* At a fixed point of $`A`$ consider menus of inner rows in $`U`$ for which that point wins. For each row appearing in one chosen slot pick one such menu. Use columns in that slot translated by the fixed point, with one positive preimage each. Farkas gives width $`b_++1`$ for their positive slacks. Padding the true menu support up to $`B`$ adds one nonnegative row term and gives exactly the inner table on those rows. Each slot therefore uses fraction at most $`2h(b_++2)/\rho`$. Under independent uniform inner rows, the fraction of menus covered by this point is at most that quantity to power $`gt`$. Vertices cover all menus, including ties.

Take $`C_p`$ large enough that $`\log_2(2h(b_++2))\le cs/2`$. Hence $`\log_2|\mathrm{vert}(A)|\ge csgt/2`$, which gives the bound since faces and projections do not increase the number of vertices. This recovers the original order of growth **inside a projected secondary winner**. A further consequence for a positive-only formulation of $`T`$ follows from the same proof by taking $`Q`$ a point. The estimate reapplies to any redesigned pair satisfying the hypothesis and budget. Common addition preserves the projected face identity and cannot reduce the vertex count of a Minkowski sum, since a generic exposing price in each original vertex cone singles out one summand vertex and every winning sum has a unique winning decomposition at that price. No inference to a superpolynomial lift for a general $`Q`$ follows.

## Checks and comparisons

Run `python3 -B parity.py` here. On paths with two, three and four vertices the script checks respectively 8, 64 and 512 masks, including every odd charge and every coefficient. It tests all 32, 1,024 and 32,768 assignments at the fixed edge parities, retaining 32, 512 and 8,192 after consistency. With one payload block and as many selectors as payload labels, the common point scores 2, 10 and 18 against 1, 2 and 3. These are finite local identities. The exposed-face, layout and count arguments are human proofs.

The published input gives a slack matrix lower bound. The earlier counting proof uses it on a primary projection. The new step here is to keep both endpoint bits free **after** an arbitrary mask is fixed, recovering another primary projection inside a projected secondary tie. Compare also [Aboulker et al., Observation 5](https://arxiv.org/pdf/1806.00541#page=3), [journal](https://doi.org/10.1016/j.orl.2018.12.001), on faces and projections for graph minors of correlation polytopes. Their edge contraction instead equates two vertex bits. No priority claim is made.
