# One small addition covers all row switches and all their exposing prices

RED · [Redesign](../../../../../../OBLIGATIONS.md) · Candidate counterexample for BRIDGE · [Plane lemma](planes.md)

## Claim

Use the [supervisor's mixed dictionary and switched copies](../../reports/2026-12-30-015116-rows.md) at `852994d9c6557baa4041336cc4929bfba6617723`. There are $m$ labels, $s=9m/2$ rows, disjoint triples of ports, $k$ labels with a third product and $`D=3m+k+\binom{s}{2}+sm`$ outputs. Write $P$ for the mixed hull. Fix

```math
n\ge3,\quad a=2(n-1),\quad q=\binom{n+1}2,\quad k_0=(n+1)a+2q\le k.
```

Choose **one allocation rule** for the unspecified paths and ports below. It is fixed before the tests. It admits every ordered choice of $q$ disjoint external row pairs, every assignment to the edges of the complete graph, all fallback labels including repeats, and every one of the $`2^q`$ independent switches. Nothing in the addition depends on which of these tests is applied. The result is simultaneous for all of them.

There is a full-dimensional Minkowski indecomposable rational addition $Q$ of polynomial lift size and bit length in each of two regimes.

* At the stated threshold use the balanced rule when $`n=O(\log(2m))`$, with any fixed implied constant.
* For $`k\ge(2q+1)(n+1)a`$ use the disjoint pools below, with no logarithmic restriction.

For every such copy $F$ and **every** real price $u$ exposing exactly $F$ in $P$,

```math
L(F)\ \subseteq\ L(F_Q(u)),\qquad L(X)=\mathrm{span}(X-X).
```

This includes the columns of all the singles as well as the distinct products. More strongly, let $A$ be an arbitrary linear map with $`\dim A L(F)\ge2`$. Add any terminal polytope $Y$. For **every** decomposition

```math
A F_Q(u)+Y=R+\sum_\nu S_\nu
```

within the [shallow removal budget](planes.md) with $`M=2^p`$, one has $`A L(F)\subseteq L(R)`$. Take $p=m$ for polynomial comparison budgets at fixed maximum depth. Components may be chosen after the price and readout. The same holds for aligned faces when removal occurs before exposure. For a boundary normal whose maximizing face contains $F$, expose $F$ further before the readout. This proves containment of $L(F)$ already at the boundary face, including after shallow removal, by nested maximization. We do not assert coverage of additional directions created on that boundary.

This retires the inference from matching the entire family of aligned spaces, even after the removals, to large ordinary cost **of the supplied addition**. The construction gives no small lift of $P+Q$. It does not challenge the supervisor's necessity theorem. The paths used here are a legal fixed choice in that theorem. We distinguish other path allocations separately.

## Only a few configurations are needed per copy

Label the root by $0$ and write $`x_0=1`$. A path of $a$ distinct active labels carries each $`x_i`$. Each of its consecutive links spends two ports. It leaves $2n$ ports, one for a reader link and one for an external connection at each incident edge. Bind both ends of path links, only the source of each reader link, and both ports going to the external pair, as in the cited construction. Unused labels have bit zero. At an edge $ij$ with $`i\lt j`$ the reader on path $i$ records $`x_i x_j`$. The two external rows are free exactly when their respective bits are one. They use the pair precisely at $`\epsilon_{ij}x_i x_j=1`$ and otherwise take their prescribed exits when free.

For clarity, the primary rewards legal coverage and penalizes each pin or binding violation by at least one. Taking weight $q+1$ on it dominates the secondary gain, which is at most $q$. On legal configurations with bindings respected the secondary terms are either the pair minus the reader or minus the pair. Their simultaneous maximum is zero with exactly the stated choices. Every bit word has one completion. Conversely all coordinates are affine in the singles and products, and the reader coordinates give their inverse. Thus the $q+1$ words of free Hamming weight at most two already span the face. Indeed the singletons minus the zero word yield all single columns, then subtract both singleton contributions from each doubleton difference to recover its product column.

We need a polynomial menu of **tractable slices inside $P$** containing these few witnesses for every layout. Their supports must not exceed $`h_P`$ on any score. This is why arbitrary normals are allowed.

## Balancing the rows

Number the first $`k_0`$ active labels starting at zero, with ports numbered one to three. This numbering of physical labels is independent of the logical root. Color every first port left, every second port right, all other rows right initially. Successively make the third ports of the $`k_0`$ labels left in order. These $`k_0+1`$ colorings are the entire list.

For a chosen external list avoid its labels, meaning any whose port is external. Select the first $(n+1)a$ remaining labels among the $`k_0`$. This is possible even if every external row excludes a different label. Call a selected label rich if it has two left ports. On each path put its outgoing link on port one, incoming on port two. The first physical label, if selected, will be first on its path, so its first port is bound.

Prescribe which end of each interpath reader link is left by a balanced tournament. In cyclic order use the first half of the forward distances, resolving diametric ties by index. Thus the number $`d_i`$ of these left ends at path $i$ is a floor or ceiling of $n/2$. The actual reader stays on the smaller logical index, regardless of color. Let $`e_i`$ count the right external rows assigned to path $i$. The other $n$ incident connections require $`e_i`$ left ports. A path with $`h_i`$ rich labels has $`a+h_i-(a-1)=h_i+1`$ left ports free. We need exactly

```math
h_i=d_i+e_i-1,\qquad \sum_i h_i=q+\#\{\text{right external rows}\}-(n+1).
```

Both $`h_i`$ and $`a-h_i`$ are at least $`\lfloor n/2\rfloor-1`$. As the coloring advances, the number of rich selected labels minus this total requirement goes from nonpositive to nonnegative. It increases by at most one per step. A switched third port can belong to a selected label or be an external row, never both. Take the first exact balance. Assign each path the requested counts of both types, using the packing below. Allocate its free ports of each color in order, with one per prescribed role. Every link and every external attachment crosses the coloring. Only pairs of external rows can violate it.


## Keeping the list of true labels short

Partition the first $`k_0`$ indices into consecutive chunks of $4n$ or fewer. There are at most $n+1$ chunks. For $`n\ge6`$ each path requests at least $n/4$ labels of each type. Pack the two types separately.

For a given type, privately give each nonempty chunk supplying fewer than $n/4$ selected labels of this type to a different path, distributing only those labels. Meet the remaining requests consecutively from the concatenation of the other chunks' selected labels of that type. Each request uses fewer than $2n$ labels. It meets at most two partially used chunks and at most seven completely used chunks, plus its private chunk. Thus **each path uses at most twenty chunks** in total. Sorting the labels within a path makes the first physical label first whenever present. For $`3\le n\le5`$ use any packing. The entire set already meets the chunk bound.

At weight at most two, the support of true physical labels has size $a,2a$ or $3a$ inside at most sixty chunks. A fixed list of at most

```math
G=(n+2)^{60}2^{240n}
```

sets suffices. Enumerate the chunk indices with padding and all subsets within their union, retaining the three sizes. These deliberately loose bounds avoid a factor $`m^{\Theta(n)}`$. They give a polynomial in $m$ at the claimed logarithmic scale.

**Disjoint pools instead.** If enough active labels exist, prepare $2q+1$ disjoint ordered pools of $(n+1)a$ labels with fixed path layouts, reserving the first physical label's first port as before. Create all the links and mark the $2q$ external attachment ports in advance. Take the first pool untouched by the external rows. A pool's potential row edges consist of disjoint internal links and a complete bipartite graph between attachment ports and rows outside the pool's port triples. This union is bipartite, since the link endpoints are separate from the attachment graph. Use the list of at most $`(2q+1)(1+n+\binom n2)`$ true sets with the corresponding graphs. No color balancing is needed.

## The slice lifts

For the balanced rule enumerate the preceding true sets and colorings and allow every cross-color row pair. For either rule, add the following options.

1. Fix up to three disjoint exceptional row pairs, deleting their endpoints from the ordinary graph and setting their pair indicators to one. Include the empty choice. On a word of weight at most two, at most three external pairs can be used since at most three logical vertices, including the root, are true.
2. On all remaining rows use pair variables on the allowed bipartite graph and all exit choices. Impose nonnegativity and one equation per row that its incident pairs plus exits sum to one. A column for a pair has one coefficient at each opposite color, and an exit column has one. Negate the right equations. Every square minor is zero or a signed unit by expansion on a sparse column or summing the rows when every column has two entries. Thus every basic feasible solution is integral. The fixed true set makes every port product either zero or its exit, a linear observation. This gives only genuine mixed configurations and their mixtures.
3. Require the first physical label's first port product to equal that bit. This is a face because the product never exceeds the bit. In the copies this holds by binding or by inactivity. Retain feasible options only. If the first label is true, the only possible conflict comes from an exceptional pair taking that port. Otherwise assigning exits everywhere else is feasible.

For $J$ a set of at most two physical labels, form $`T_J`$ as the convex hull of options with exactly $`(1+\lvert J\rvert)a`$ true labels including $J$. Ignore empty slices. The list uses bounded lifts. Take a copy per option, scale constants by its own nonnegative mass, sum the masses to one and sum their outputs. This is exact by division at positive mass and zero recession at zero mass.

**Isolation.** On any chosen copy select one physical representative on each nonroot path. For each free subset of size at most two take its set $J$ of representatives. The designated completion belongs to $`T_J`$ by construction. Every maximizing point of this slice is a mixture of maximizing configurations of $P$, since it reaches $`h_P(u)`$ and is made from configurations of $P$. The true count and pins $J$ then force exactly the designated word inside that copy. Hence each of these slices exposes a singleton, with common price $`h_P(u)`$. Extra completions elsewhere in the menu cannot interfere. The argument needs only the maximizing face, with all its ties, and uses no numerical margin.


## An indecomposable addition

For every unordered pair of distinct nonempty tags $J,K$ with available slices, use the [three-slice construction](planes.md#installing-planes-whose-coordinates-depend-on-the-face) with $`T_\emptyset,T_J,T_K`$. Translate this term by minus $Cz$ for one fixed $`z\in T_\emptyset`$ taken from an all-exit option. It now contains zero. Every point of every slice belongs to the kernel of $`\ell`$, the first bit minus its first product.

Take the Minkowski sum of all translated terms, one copy of $`T_\emptyset`$ and a box spanning $`\ker\ell`$ and containing zero. For example use the standard units except at the two coordinates of $`\ell`$, where one uses their sum instead. This is the base. Take the convex hull of the base and one mixed vertex $`z^*`$ with $`\ell(z^*)=1`$. Set the first bit to one and have its first port exit to another label, with every other row also exiting.

At every exact exposing normal under consideration, the anchor $`T_\emptyset`$ already reaches $`h_P(u)`$. All other terms have nonnegative support, and the apex scores strictly less since the entire copy lies in $`\ker\ell`$. Thus the maximizing face in the addition is a sum of the individual maximizing faces. Among its summands, [isolation](#the-slice-lifts) supplies a polygon on **every pair** of the $q$ differences of singleton or doubleton records from the zero record. These differences form a basis of $L(F)$. Apply the [residual claim](planes.md). This realizes the claimed simultaneous coverage.

The pyramid is indecomposable up to translation and homothety, as in [Wang and Yost, Theorem 2(i)](https://doi.org/10.1515/advgeom-2026-0006). Indeed, each pyramid edge splits in fixed nonnegative proportions between any two summands. The vertex decompositions are unique, by exposing the vertices and adding the maximizing faces. The three directed edges of any triangular face must use the same proportions by summing their endpoint differences around the triangle. Triangles through the apex connect the base edges and all apex edges since the base graph is connected. Thus one proportion holds everywhere. Integrating along the graph gives homothetic copies up to translation. Whole-body indecomposability by itself would say nothing about decompositions of an exposed face.

## Price

Take $G$ as above for the balanced rule and $`G=(2q+1)(1+n+\binom n2)`$ for the pools. There are $`O(m^2)`$ tags, $`O(m^4)`$ pairs of tags and $`O(m^6)`$ lists of exceptional row pairs. At most $O(mG)$ graph and true-set choices per exceptional list cover either rule. One graph uses $O(m)$ vertices, $`O(m^2)`$ pair and exit choices, $`O(m^2)`$ inequalities and $`O(m^2)`$ sparse entries including output wiring. Therefore even making a fresh copy for each occurrence of a slice uses

```math
O(m^{13}G+m^4(p+1))
```

inequalities, variables, equations and sparse entries. This counts the entire addition, without sharing between different planes. The perspective constructions use the bounded interval or flow lifts with constants multiplied by their weights. For the outer pyramid use one more mass for the base and the complementary mass on the apex. Each homogenization is linear because weights multiply constants only. At zero mass all inner variables vanish by boundedness. Coefficients including $C$ take $O(p+1)$ bits. Multiply the entry bound by $`O(p+\log(m+G+2))`$ for a sparse binary description with indices. Enumeration, checking membership of true sets and printing take polynomial time in this bound. The balanced list can be printed deterministically, even though it would be very large.

All terms are fixed before any test price. Scoring with signed $b$-bit integral prices costs one multiplication and addition per sparse readout entry, with bit length $`O(b+p+\log(m+G+2))`$ including summation. This prices objective substitution only. Every maximizing face of a Minkowski sum is the sum of the two maximizing faces, so ties and signs are unrestricted. No oracle for the mixed target is used.

**Quantitative depth.** With $p=m$ and polynomial final list and comparisons, the directional derivative at an exposing price and [the line test](planes.md) require maximum depth $`\Omega(m/\log(2m))`$ on the supplied support, even plus any other convex polytope's support. All nonpoint homothetic components have the same exact depth obstruction by rescaling and translating. For a finite-error test on an exposed face, its differences are integral in $`\{0,\pm1\}^D`$. The [integer line](planes.md#support-and-cost-controls) has radius $6M+3$ for any surviving pair before further projection. Projection onto reader coordinates also retains rank $q$. This finite-error statement concerns the restricted supports.

For the original addition the printed normal is integral. Its vertices are integral too. Indeed the slices have integral generators, the three-slice weights at polygon vertices are integral, and the translation, box and apex can be integral. If $`H_0`$ is the number of installed planes, $`R_0=2+(H_0+1)C`$ bounds absolute entries of all generators. Prepend $`(1+4R_0(6M+3))u`$ to the two-coordinate integer probe line. The unit gap at $u$ then dominates all perturbation differences between generators. Thus the same lower bound holds at error one on an original integer box of radius $`(1+4R_0(6M+3))\|u\|_\infty+6M+3`$. Other added polytopes contribute a convex term along the shifted line and need no height bound. No differentiation of an approximate circuit is used.

## Checks and limits

Run `python3 -B records.py` here. [The layout code](layout.py) uses zero-based physical indices and a balanced coloring sweep. [The checks](records.py) test 260 balanced layouts through $n=50$, 373 whole switch selections including all 64 in one three-bit copy, 10,316 configuration records and 34 last-pool tests. They verify the pins, pair and exit formulas, reconstruction from the small set of records and the sparse nonroot columns. The lift, allocation and simultaneous claims are author proofs, without independent review.

The choice of layout is substantive. No claim here covers every arbitrary assignment of labels to paths with all normals at the same cost. This is enough to realize the **whole disjoint contrast experiment**. For each contrast place it on a nonroot edge and toggle only its switch, keeping the rest of the layout fixed. The corresponding product direction changes from $Z$ to $Z+v$ by the [supervisor's formula](../../reports/2026-12-30-015116-rows.md#independently-changing-the-embedding-of-every-monomial). Both are contained in the respective aligned intersections. Thus the sum contains every contrast, even though the addition is small and the direction inclusion holds before summing.
