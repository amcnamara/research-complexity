# Which labels does a fixed linear test at one vertex need?

**Author candidate for [transfer](../../../../../../OBLIGATIONS.md).** Use a nonempty polytope $C$, a vertex $z$ chosen first and one correct pair $`R=C+Q`$ for all signed real objectives with all ties. Give $`R,Q`$ real affine lifts $`U(A),W(B)`$ with $`b,a`$ inequalities respectively, counting both. Equations are free and fibers may be unbounded. The following statements hold afresh after any common addition and full redesign.

Keep $k$ actual indices $K$ of the negative lift for forming sublists. All other inequalities still constrain $B$. For a feasible sublist $`I\subseteq K`$ let $`B_I`$ be the nonempty tight face, $`P_I=W(B_I)`$ its image and $`T_I=R+(-P_I)`$. All are polyhedra and the two images $`P_I,T_I`$ are compact. Use a fixed vector of real weights $`w_I`$ on these labels, zero allowed. The test is

```math
 \sum_I w_I\,1_{T_I}=1_C
 \quad\text{on some open neighborhood of }z .
 \qquad (1)
```

The neighborhood, rows and coefficients may depend on the vertex and on the presentation. The equality is pointwise with no approximation. It need not hold at other vertices.

## Statement

Write $`N=N_C(z)`$ for the closed outward normal cone. Its interior in the full price space is nonempty. Use $`Q^u`$ for the **whole** maximizing face at price $u$. Call a nonempty face $G$ of $Q$ accessible if $`G=Q^u`$ for some $`u\in N`$, and interior-visible if this is possible with $`u\in\mathrm{int}\,N`$. Denote the two families by $`\mathcal A`$ and $`\mathcal V`$, respectively. Include $`u=0`$ in the closed-cone test.

For each $I$, let $`\tau(I)`$ be the smallest face of $Q$ containing $`P_I`$ and let $`\sigma(I)`$ be the smallest **accessible** one containing it. These exist since $Q$ belongs to both the full face list and $`\mathcal A`$. A finite intersection of exposed faces with a common point is exposed by adding their prices, so accessibility persists under nonempty intersection. The criterion for (1) is exactly

```math
 \sum_{\sigma(I)=G} w_I =
 \begin{cases}
 (-1)^{\dim G} & G\in\mathcal V,\\[0pt]
 0 & G\in\mathcal A\setminus\mathcal V .
 \end{cases}
 \qquad (G\in\mathcal A)
 \qquad (2)
```

For $`G\in\mathcal V`$ the class $`\sigma(I)=G`$ is precisely $`\tau(I)=G`$. For a boundary-only class, zero total leaves individual weights free subject to the displayed sum.

In particular, given the marked rows, **some** fixed coefficients work exactly when each $`G\in\mathcal V`$ occurs as $`\tau(I)`$ for at least one available label. With completely unrestricted labels from the lift, such a label exists for every $G$ by pulling back its entire supporting face. This works with unbounded fibers by the tight-face argument of [exits.md, (2)](../cv-translate/exits.md) at `00eb0698031175440f45d71683aa99e186926eb5`. Thus the minimum number of nonzero terms for any sufficient row set is precisely $`|\mathcal V|`$. In particular

```math
 2^k \ \ge\ \#\{I:w_I\ne0\}\ \ge\ |\mathcal V|,\qquad
 \sum_I |w_I|\ \ge\ |\mathcal V| .
 \qquad (3)
```

The number of physical rows required may exceed the logarithmic lower bound. For example a single label can require many rows. The cost in question always counts named inequalities, even when a label can also be described another way.

## Proof

### Polarizing the local equality

For a cone $L$ use $`L^\circ=\{u:u\cdot x\le0\ \text{for all }x\in L\}`$. A polyhedron containing $z$ agrees near $z$ with $z$ plus its tangent cone, since all inequalities strict there stay strict locally. Finitely many domains allow a common neighborhood. The corresponding identity on tangent cones holds globally by positive rescaling. All $`T_I`$ contain $C$ by the sum identity.

The polarity valuation on cone indicators preserves linear identities. Compare [Barvinok and Pommersheim, MSRI Publications 38 (1999), Theorem 2.7](https://library.slmath.org/books/Book38/files/barvinok.pdf#page=9), citing [Lawrence (1988)](https://doi.org/10.1007/BF02187915). Their dual convention has the opposite sign, removable by reflection. For a direct check with the [sprint Euler convention](../../../../TRANSFER.md), fix a test price $u$. In a closed unit cube about the origin, intersect each cone with $`u\cdot x\ge\epsilon`$. For sufficiently small common $`\epsilon\gt0`$ the section is empty precisely if $u$ belongs to the polar, by scaling a witness otherwise. Nonempty sections are compact convex. Subtract the Euler integral of the identity on this cap from its value at zero. This gives the polar identity. All cones are closed polyhedral so bipolarity proves the converse. No Euler weight of an unbounded fiber is used.

By the normal calculation in [local.md, (22)](../cv-translate/local.md) at `00eb0698031175440f45d71683aa99e186926eb5`, the polar of the tangent of $`T_I`$ at $z$ is $`N\cap N_Q(\tau(I))`$. In fact the two nonnegative support gaps are

```math
 h_C(u)-u\cdot z,\qquad h_Q(u)-\min_{p\in P_I}u\cdot p .
```

They vanish together precisely at $`u\in N`$ with $`P_I\subseteq Q^u`$. Outside $N$ no term contributes to the polar identity. Inside, containment is equivalent to $`\sigma(I)\subseteq Q^u`$. Hence (1) is equivalent to

```math
 \sum_{\sigma(I)\subseteq G} w_I=1
 \qquad (G\in\mathcal A).
 \qquad (4)
```

This step needs only the target sum and the closed cone at the prescribed vertex.

### Which groups have nonzero mass?

Every nonempty subface of an interior-visible face is interior-visible, by a sufficiently small perturbation of its exposing price. This proves the assertion comparing $`\tau`$ with $`\sigma`$ on $`\mathcal V`$. The key for boundary prices is the following sum for every $`G\in\mathcal A`$.

```math
 \sum_{\substack{F\in\mathcal V\\[0pt]F\subseteq G}} (-1)^{\dim F}=1 .
 \qquad (5)
```

Fix $`u\in N`$ exposing $G$. For $`t\in\mathrm{int}\,N`$, all sufficiently small perturbations $`u+\delta t`$, $`\delta\gt0`$, are interior and expose precisely $`G^t`$. Indeed all vertices outside $G$ continue to lose. Conversely if $`F\subseteq G`$ is interior-visible, a price exposing it on $Q$ also exposes it on $G$.

Take the convex hull $L$ of one such interior witness for each interior-visible subface of $G$. There is at least one by the perturbation argument. All of $L$ stays inside $`\mathrm{int}\,N`$. For each nonempty face $`F\le G`$ the set $`L_F=\{t\in L:F\subseteq G^t\}`$ is compact convex, possibly empty. It is nonempty precisely for $`F\in\mathcal V`$ by the preceding paragraph and downward closure. At every $`t\in L`$,

```math
 \sum_{\varnothing\ne F\le G}(-1)^{\dim F}1_{L_F}(t)
 =\sum_{\varnothing\ne F\le G^t}(-1)^{\dim F}=1 ,
```

by decomposing the compact nonempty face into its relatively open faces. Euler integration over $L$ therefore proves (5). Only finite polyhedral subdivisions and compact convex indicators are involved. This reasoning does not discard tied boundaries of the price cells.

The right sides of (2) now solve (4) by (5). Uniqueness follows by subtraction of proper accessible subfaces in increasing dimension. This proves (2) in both directions. Taking one available label for each nonzero group proves the minimum term assertion as a statement about the finite coefficient system. No procedural access to the faces or weights is assumed.

### The geometric quantity being counted

The interior-visible faces are exactly the bounded nonempty faces of the polyhedron $`Q+\mathrm{cone}(C-z)`$. A finite supporting direction lies in $N$. In its interior the cone term contributes only zero, while on the boundary some nonzero tangent vector ties at zero and the resulting face contains a ray. Thus (5) also measures the bounded faces remaining in a boundary trace. At a boundary price the weights of many proper subfaces may add to one in (4), with zero total in the boundary face's own group.

If $Q$ is a point the sole face is visible. If a price maximizing a desired face of $Q$ is in the interior of $N$, all its subfaces must be charged separately. For example, if the whole $Q$ is exposed there then every nonempty face contributes. In contrast, zero in the boundary of $N$ makes the whole $Q$ accessible even if it is never interior-visible.

## What the published comparisons imply

The [earlier coefficient test](../cv-translate/local.md) at `00eb0698031175440f45d71683aa99e186926eb5` uses the same coefficients at all vertices. Then every direction can be tested at some maximizing vertex. For one vertex only the closed cone in (4) is available. The [joining-price jump bound](../../reports/2027-01-01-local-jumps.md) at `fb0362434ea0d46fecdd0a225c9441b9b0bcccc8` uses an open price ball in the **whole** ambient space. This gives all subfaces of its central negative face by perturbation.

On an edge incident to $z$, the entire open edge wall and its closure lie in $N$ but outside its interior. The [visible-chain proof](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-100827-visible-chains.md) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee` counts distinct sets of selected wall vertices maximizing at **boundary** prices. These are traces of accessible faces. Their separate weights cannot be inferred from (4) by inverting over the full face lattice. A sufficient premise for an order $`D\log D`$ row charge by (3) would be $`2^{\Omega(D\log D)}`$ different interior-visible faces for every pair in the indicated budget. This is a sufficient counting premise, not a necessary condition on the number of marked indices.

## Verification

[Lean](Cone.lean) checks the finite double sum in `visible_sum` given the signed cell totals, aggregation by closed tags in `group` and inversion in `criterion` given (5). [Replay](replay.py) imports the published `LocalFaces.recover` from [Faces.lean](../cv-translate/Faces.lean) at `00eb0698031175440f45d71683aa99e186926eb5` without changing that ticket. Use `python3 -B replay.py` with Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The three new axiom reports use at most `propext`, `Classical.choice` and `Quot.sound` under `--trust=0`. The geometry, Euler hypotheses, minimality and application to the wall are hand arguments. This is an author result with no independent verification or priority claim.
