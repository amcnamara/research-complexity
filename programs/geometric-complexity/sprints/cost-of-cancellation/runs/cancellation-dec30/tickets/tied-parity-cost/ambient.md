# What changes when all prices are available

Here are two consequences of [the location bound](locations.md) and [the single-winner reduction](occupied.md). They concern different quantifiers on prices.

## One fixed original target face

Write $`D_s=s(s+1)/2`$. For $n=q+h+1$ with $`q,h=\Theta(n)`$, fix **any** partition of the $n$ bits into $q$ nonempty groups. Let $E$ be the face of $`C_n`$ of words constant within each group. It is affinely isomorphic to $`C_q`$. Write $`U=\mathrm{span}(E-E)`$. Suppose

```math
 C_n+Q=R,\qquad \mathrm{xc}(R)=b\le 2^{c n/\log_2 n}
```

for sufficiently small $`c\gt0`$ depending on the split. There is **one price fixed before the pair** whose negative face contains $`2^{\Omega(n^2)}`$ pairwise disjoint exposed faces of $Q$. Each is the **entire** optimum at a price exposing exactly $E$ on $`C_n`$. Each has all directions in $U$, and dimension $`\Omega(q^2)`$. No hypothesis on $`\mathrm{xc}(Q)`$ is needed.

More precisely, in the quotient by $U$, the locations of these faces require

```math
 p+\log_2 J=\Omega(n^2)                                               \qquad (20)
```

for a cover by $J$ affine spaces of dimension at most $p$, with **unrelated** directions. This holds even after the fixed base readout below. Independently, the vertices within **each** such face obey the same bound with $`q^2`$ on the right. At polynomial $b$ one can also keep the earlier sharper dimension estimate $`D_q-O(q\log q\log\log q)`$.

This strengthens the location exponent in [the disjoint-fiber argument](../../reports/2026-12-30-062327-disjoint-fibers.md) at `d54c0b613be1c1006d164db92f84626e45b42dcb` and allows different directions. We use its join and residual problem. The only external rank input for (20) is [the published bound used in (14)](locations.md#a-hard-local-input-and-a-layout).

### Keep the original winner throughout the test

Use [the exposed join](../wall-reversals/common.md#an-exposed-join-through-the-specified-words) at `5db491d41715f366ace6b3a2d2549f4790895f11`. Choose one anchor bit in each group, with sum $a$. Subtract the corresponding anchor from each other bit. Call the differences $`z,d_1,\dots,d_h`$. The fixed first price is the negative of

```math
 (q+1)z(z-1)/2+za+\sum_{i=1}^h d_i(d_i-z) .
```

Expand in moment coordinates. Every last summand is nonnegative. At $z=-1$ the first two terms cost at least one together. At zero the zeros are precisely $E$. At one all anchors must vanish and the other $h$ differences are free bits. Thus the exposed hull is a join of $E$ and a copy of $`C_h`$. Let $`\beta`$ read the $h$ differences and their pair products linearly. It vanishes on $E$ and reads all base coordinates on the other part. The tag $z$ is zero on $E$ and one on that part.

Place the hard layout from (12) on $`C_h`$, using **all** its slots for testing. Make each successive restriction there, starting with its parity price and full occupation, then the tests through (16). If $`\alpha`$ is the next base price and $H$ the current base hull, use the original price increment

```math
 \alpha\cdot\beta-h_H(\alpha)z .
```

This keeps all of $E$ and exactly the desired part of the base. As always, compose by sufficiently small positive perturbations on all polytopes. Restrict the original positive and negative faces at each step. Use the final generic test of (17) modulo the direction space of the **whole remaining join** in original coordinates. Denote the target and negative faces then obtained by $S$ and $A$. Thus $`\mathrm{xc}(S+A)\le b`$ and $`A-A\subseteq\mathrm{span}(S-S)`$. The linear forms $`X_i,Y_{ij},Z_{ij}`$ in (16), now composed with the retained projection and $`\beta`$, vanish on $E$. Every vector in $A-A$ therefore obeys the same homogeneous equations. This includes differences with unequal base mass.

For each row menu use

```math
 \sum_i \mathbf1_{W_i}\cdot X_i-Bz .
```

The maximum on $S$ is zero, attained throughout $E$. In a tested slot each original base column chosen for an independent set $I$ has slack exactly $`B-|W_i\cap I|`$. The column exists because all base restrictions were taken before projection and preserve the required input image. Refine by $-z$ to keep exactly $E$, then generically modulo $U$ to choose a unique negative quotient vertex. The resulting **combined** price is constant on $E$, hence on translates of $U$. Its negative face is a full fiber in $Q$, inside the first fixed-price face. It wins throughout the preceding tests, including on $A$ at the row menu.

Take one representative of each such fiber, over all settings of the leaf tests and menus. The proof [from (18) to (19)](locations.md#why-some-two-points-must-differ-in-many-slots) applies directly. For any representative serving several menus in one leaf setting the same lifts of the original sums give their local row rank bound. Conditional on rows in a subset of slots, points agreeing on the outside inputs compare by the inside scores and the fixed term $-Bz$. Thus for each setting two representatives in $A$ differ on at least half the inputs counted by slots. The support pairs of their differences determine a fixed positive fraction of the $2mN$ choices, with $`m,N=\Theta(h)`$ in the layout notation. These support pairs are read from $`\pi\beta`$ alone. Apply (19) to the finite list in that image. This proves (20) there and hence also before this projection. Distinct quotient vertices have disjoint fibers.

At the final price for any one retained fiber $`A_j`$ the positive face is $`E+A_j`$. Translate $`A_j`$ into $U$ and use anchor moments to identify the residual pair with one for $`C_q`$. The identification is injective on $U$ since group equality determines all repeated bit and product readings. Use the projected layout theorem (12)–(13) on this pair, reducing $c$ for the fixed split. The resulting cover bound for projected vertices implies it for vertices of $`A_j`$, since vertices of a projected face are images of vertices of that face. For the sharper dimension assertion at polynomial $b$ use separately [the one-space estimate for cuts](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/rank.md) at `5165194a19e0aab44348d9392703b0d0cb44509c` in the invertible cut coordinates on $q+1$ labels, as in the cited disjoint-fiber argument. The count (20) does not rely on that estimate.

## All prices on the retained coordinates

The exact identity $P+A=S$ for [one projected dictionary](occupied.md#the-common-layout) gives $`T_w+F_A(w)=F_S(w)`$ at every menu. In particular this applies after observing $`\pi F_R(u)=P+\pi F_Q(u)`$ at the primary price of an ambient pair. A further exposed restriction is taken **inside** that identity. There need be no specified finite primary penalty that implements the restriction on arbitrary unknown lifts. By contrast, (3) supplies a specified range of penalties for its tested neighborhoods. It does not imply the primary identity.

For a worst case over layouts one can relate even the all-price cost of $P$ to that of a single fully occupied face on a **different** layout. From $P$ one gets $F$ by restrictions. Conversely, take the conflict graph $`K(G)`$ on the $r$ labels. It has degree bounded in terms of $`\Delta`$ since a label sees only its own and neighboring cliques. Replace high degrees by incidence paths as in [the graph face construction](spread.md#converting-the-equations-into-a-graph-face), obtaining a connected degree-three graph $`G'`$ with $`O_\Delta(r)`$ vertices. Connectivity follows from the cliques and the existence of disagreeing labels on every shared edge.

Keep the same numbers of copies and selectors. On $`F(G')`$ use steps 1 and 2 of [the face operations](locations.md#which-face-operations-are-available) in every slot. The image is the convex hull of the separate slot copies of $`\mathrm{COR}(G')`$. Equate incidence copies along the paths, then force all original conflict edge products to vanish. Both restrictions have maximum zero in **every** slot. Reading just the original bits gives precisely $`P(G)`$ including its empty generator. Applying these restrictions and maps to a supplied exact sum preserves both lift budgets, so

```math
 b_{F(G)}(c)\le b_{P(G)}(c)\le b_{F(G')}(c),\qquad
 n'=O_\Delta(n).                                                     \qquad (21)
```

The length bound follows since each vertex of $`G'`$ has at most $512$ labels. One may pad to an integer constant times $n$. Thus linear rescaling suffices for comparing worst cases. Equation (21) supplies no converse for arbitrary prices on the **same** layout. For degree at most two the [tree construction](boundary.md#many-optimizing-points-on-a-small-exact-pair) also covers cycles at linear cost by conditioning on one edge triple. In each of the eight branches, pin that triple at both ends, apply tree marginal matching on the remaining path and use a nonnegative mixture weight for each branch as for slots. A zero branch weight forces all its readings to zero.

An observation of projected winners keeps less information than a whole original winner. Even on a long path, restrict one full original winning slot and use the last two bits of each edge. Read them by summing all labels with the relevant bit at a designated endpoint. Products of these sums expand linearly in the original moment coordinates. Every choice extends to a winner by solving the incidence equations after toggling a fixed charge. This gives $`C_{2|E(G)|}`$ as an image, as in [the ambient test](../conflict-cover/parity.md#what-the-ambient-ties-still-force) at `3b757339d7d1d59a5ca1b50c1b714af9721ef767`. Its products need not be visible in projected prices. The [linear projected control](example.md) and the original lower bound (20) are consistent.
