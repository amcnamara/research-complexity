# A fixed boundary on the reviewed marked space

**FILL · Candidate.** On the [reviewed host](https://github.com/amcnamara/research-complexity/blob/bd8ae21306fee3b65393bfeaf35a3c0badacad3c/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/review.md) there is a single binary triangle filling model with the same observations, including all ties. One bounded subdivision and one selection of allowed triangles suffice for the entire dictionary. There is a **single simple prescribed boundary**, disjoint from the marks. Every filling has the same number of triangles. Each short mark reads one incident sheet. The full hull of fillings and the hull of normalized readings are affinely isomorphic. The inverse on fillings does not select a cover.

This is an installation on the same PL space. The reviewed assertion alone concerns the set of monodromy readings. It does not specify a two-complex, nor does it assert that those readings are boundaries of chains.

## Two different operations called filling

Use the triangular measurement graph $G=(V,E)$ at even order $a\ge4$. Its vertices are the $a(2a-1)$ directed and prefix bits. Each row interleaves the initial prefix, first directed bit, next prefix, and so on. Join positions at distance one or two in that list, and join reciprocal directed bits. Use the [ordered host at the review pin](https://github.com/amcnamara/research-complexity/blob/eca5e7aa56541d42eb81ceb28dd0161524b70ca7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/routing.md). It has $`M=|V|+|E|=13\binom a2`$ marks. Write $`L_i`$ for these curves. They are disjoint, short, embedded and fixed.

1. **Dehn filling.** In the common exterior step any five-letter action kills the meridian exactly when it kills the meridian times the sixtieth power of the longitude. The *same* exterior action reads all words under either condition. The host review supplies the rest, including the geometry, the parity cap and realization of all assignments. Normalizing the number of moved letters by four gives exactly
```math
z_v=x_v,\qquad z_{uv}=x_u\oplus x_v,\qquad x\in\{0,1\}^V .
```
2. **Binary filling.** Below we specify a subcomplex $K$ of one refinement and a simple cycle $b$ in it. A filling is a subset $f$ of its triangles with $\partial f=b$ over $`\mathbb F_2`$. We observe the coefficient on one specified side of each mark. Equivalently restrict to that side in a narrow collar and read its contribution to the boundary along the mark. We never vary the *total* boundary to select an assignment. All marks, triangles, side choices and $b$ precede all prices.

Two immediate adverse tests explain the distinction. A fixed total boundary has a constant restriction to the marks. If instead arbitrary sums of marks are allowed as boundaries in the **entire** two-skeleton, they all bound by vanishing first mod-two homology. The sum consisting of just one pair mark would then be feasible with its two singleton coordinates zero. This violates the XOR equation. Neither interpretation gives the desired readings for free.

## Mount the sheets on the old curves

Take disjoint small PL solid torus neighborhoods of the marks, each with core the original loop. The normal disk bundle here is trivial by orientation. Use a disk cross-section with center on the core.

* At $`L_v`$ reserve one closed angular sector for $v$, leaving an open sector outside. Its boundary in the three-manifold is a torus containing $`L_v`$ as a longitude. Designate one side along the core.
* At $`L_{uv}`$ reserve consecutive sectors for $u,v$ with a third sector outside. The two closed reserved sectors meet in a radial segment, from the center to a point on the rim. Its product with the loop is the annulus $`A_{uv}`$. The two boundary circles of this annulus are the **actual** mark and a parallel. Take the annulus side at the mark.
* For each incidence join the singleton sector to its own sector at the pair by a thin three-dimensional tube attached on small outer disks, away from marks, annuli and their rims. All these tubes have disjoint interiors and avoid the other sectors. Keep the annuli and all the exterior surfaces of the resulting regions. The exterior surface $`S_v`$ of region $v$ is connected. Before joining, its singleton piece is a torus and each pair piece is an annulus, the complementary part of the sector boundary after omitting the shared radial page. Removing attachment disks and joining by tubes connects them. Cutting along the singleton longitude still leaves this surface connected, since cutting the original torus there gives an annulus.

Thus the only three-sheet edges are on the two rims of each $`A_{uv}`$, where the other sheets are $`S_u,S_v`$. At a singleton mark the two sides belong to $`S_v`$. Each sheet has connected triangle adjacency through its interior, even avoiding marked edges. The adjacency of all triangles through edges **other than marks** is connected, since the far rim of each pair still joins its three sheets and $G$ is connected. At this stage call the resulting triangles the coarse triangles.

**Why these particular tubes have bounded cost.** This uses more than a list of disjoint loops in an unspecified metric. In the [local construction, `2](https://github.com/amcnamara/research-complexity/blob/2e5b175566e938b4b69abae7ea8fb992f900951a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops/routing.md) the end of each pair mark and the corresponding singleton visit the same bounded vertex block. There is a path between them of bounded edge length within the triangulated block, which can use the whole block. The [replacement](https://github.com/amcnamara/research-complexity/blob/16cd85328599ac402bc801c2a307602262507ed1/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops/transfer.md) retains the old one-skeleton with bounded subdivision. Thus these distance bounds hold after the replacement. This argument would fail for arbitrarily permuted, remote singleton marks.

For detail on simultaneous refinement, route one core arc per incidence along such a path, first taking its ends on the marked curves at distinct points. Work in vertex balls and edge tubes of a thin neighborhood of the one-skeleton. Use distinct parallel strands in each edge tube, including through repeated visits. In each vertex ball join the prescribed ends by PL arcs missing the old graph and other arcs, except at assigned ends. General position relative to collars suffices since two arcs have total dimension two in dimension three. At each attaching point choose a short radial exit in the required sector, using distinct points for different attachments. Shrink the tubular neighborhoods of the marks so the arcs outside the radial exits miss them. Thicken those outside arcs to the desired tubes. The orientation of the normal disk can be continued around each mark, matching prescribed sectors at the finitely many exits.

Each path has bounded length, stars are bounded and at most five paths start at a singleton. Consequently even the number of visits to any ball or tube is bounded by a constant. This gives a finite template argument for sizes. Use standard simplex coordinates, small vertex cuts, straight product strands with ordered ports and a bounded triangulation for each ball pattern relative to those ports. The mark neighborhoods have bounded length and meet boundedly many such pieces. Relative to the fixed ports there are finitely many local patterns, for which rational PL choices with strictly separated disjoint parts suffice. Use common refinements on shared faces, then cut within each tetrahedron by the planes of the finitely many local pieces, refining their edges as well. Match boundary subdivisions on old faces before coning the resulting convex cells from interior points. The number of incident pieces and the subdivision factor remain bounded. This refinement preserves the host, mark images and all monodromies. The claim is a PL construction with fixed templates, not an implemented mesh generator.

## One disk balances every coarse triangle

Choose a spanning tree of the coarse triangle adjacencies just described. For each tree edge put a separate small closed interval in the interior of its common edge. Even at a three-sheet seam use **only the two selected sheets** for that interval. In each coarse triangle put a small central closed disk with disjoint thin arms ending in the assigned intervals, missing all vertices and all other intervals. Radial arms in cyclic order suffice. Their union with the central disk is a disk. Joining these disks along the intervals of the tree gives an embedded PL disk $B$ by successively adding leaves. Thus $b=\partial B$ is one simple closed curve missing all marks. No arm needs to run along the length of the tree.

Subdivide each old edge into an even number of segments accommodating all ports. Triangulate respecting the disk and its frontier. In each coarse triangle make the two numbers of small triangles inside and outside $B$ equal as follows. The total number is even by counting edge incidences modulo two. Both parts are nonempty. Inserting an interior point into one triangle on the smaller side and joining to its corners increases that count by two. Repeat until equal. This requires only bounded refinement per coarse triangle. The surface subdivisions extend over the ambient triangulation by matching edge subdivisions, triangulating remaining faces, then coning tetrahedron boundaries. Put $K$ equal to the refined sheets, with no other triangles allowed.

## Full affine inverse

For a filling subtract $B$ modulo two. This leaves a cycle. Inside a sheet every two adjacent triangle values of the cycle agree by the two-coface equation. Write its constant values on $`S_v`$ as $`x_v`$. At either annulus rim the three-coface equation forces the value on $`A_{uv}`$ to be $`x_u\oplus x_v`$. Conversely these values make every edge equation hold, including the second rim. No homology or uniqueness assertion about the covers enters this calculation.

Writing $i(t)$ for the sheet of a fine triangle and $`B_t`$ for its disk membership, the real affine formula on the hull is

```math
f_t=B_t+(1-2B_t)z_{i(t)}.
```

The designated triangle at each mark lies outside $B$ and gives the inverse coordinate selector. Indeed all triangles of that side along the mark give the same value. Each filling occupies exactly half the triangles in **each coarse triangle**, hence $`|K_2|/2`$ triangles in total. Each sheet and its complementary copy in this formula have nonempty support. This is a bijection of fillings with distinct readings and an isomorphism of their hulls, with no extra choices away from the marks.

**Prices.** Let $h$ be a real direction on the normalized marks. To minimize positive weights while maximizing $h\cdot z$, begin with all weights one. On each sheet add $`\max(h_i,0)`$ to one inside triangle and $`\max(-h_i,0)`$ to one outside triangle. The resulting cost on every filling is
```math
|K_2|/2+\sum_i\max(h_i,0)-h\cdot z .
```
This preserves every tied filling. In reverse, arbitrary triangle prices pull back by the affine formula with one signed sum per sheet and one constant. Uniform unit weights alone carry no varying objective. These are changes of score and observations, with no assumption about how an extremum is obtained.

For bounded-degree incidence the construction uses $`\Theta(a^2)`$ triangles and ambient tetrahedra, bounded stars, edge coface degree at most three in $K$, bounded mark lengths and $`O(a^2\log a)`$ indexed bits. All finite template choices, graph traversals and refinements take deterministic polynomial bit time. The lower order follows already from the disjoint marks. Both maps and score translations cost $`O(a^2)`$ copies and arithmetic operations, with at most $`O(a^2)`$ binary maxima if using the positive-price convention. Inputs with $q$-bit integer coefficients need $O(q+\log a)$ bits per intermediate. Exact real scores have no bit-time claim.

## Why a long boundary appears here

In this particular complex take **any** feasible boundary and any reference filling $D$ of it. The cycle argument still works with $D$ in place of $B$. Suppose the correlation assignments with zero prefixes and common directed bit $`y_i`$ in row $i$ all have the same cost under strictly positive weights. Here the assignments refer to the residual cycle after subtracting $D$. The same argument permits fixed bit complements.

Only the reciprocal annulus for $i,j$ can contribute a nonzero multiple of $`y_i y_j`$ to the resulting multilinear polynomial. With no bit complements its coefficient is $-2$ times the difference of the outside and inside weights on that annulus relative to $D$. Evaluating at zero, the two unit vectors and their sum shows the coefficient must vanish. Positivity requires both types of triangle. Since the annulus interior is connected by triangle adjacency, an interior edge separates these types. That edge lies on $\partial D$. Distinct reciprocal annuli give different edges. Therefore
```math
|\partial D|\ge \binom a2 .
```
The disk construction attains this order. The bound concerns the stated connected annuli with no duplicate pair readings. Dropping strict positivity would allow zero weight throughout an annulus. Changing the representation requires a new argument.

## Closest comparison

[Borradaile, Maxwell and Nayyeri, v2, Lemmas 3.2 and 4.1](https://arxiv.org/pdf/2003.02801v2#page=9) already relate binary fillings to cut completion and thicken graphs with edge disks. In their reverse comparison the scaled unit area differs from the disagreement count by at most one with scale $58m+2$ for $m$ graph edges. The outside region here represents the singleton reference. We require prescribed short cores, a single disk, equal area for every reading and exact positive repricing after a linear number of cells. [Blaser et al., v2, Theorem 4.6](https://arxiv.org/pdf/2108.04563v2#page=14) treats unweighted spherical minimum bounded chains at coface degree three. In the present family every feasible unit cost is identical. No decision hardness, unrestricted cancellation cost or literature priority follows.

[Pages.lean](Pages.lean) verifies the residual equations, inverse and uniqueness given the sheet decomposition. The geometric construction, connectedness and cost accounting are hand proofs. Replay from the repository root with the pinned toolchain.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/common-filling
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Pages.lean")
```

Lean 4.19.0 reports only `Quot.sound` for `exact_image` and `unique`, and no axioms for `trace`.
