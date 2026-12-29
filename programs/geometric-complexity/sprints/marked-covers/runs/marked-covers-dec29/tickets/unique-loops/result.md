# One cover per vector on short disjoint loops

**Candidate theorem.** Let the simple graph $G$ on $`n\ge1`$ marked vertices be a specified subgraph of a connected simple graph $H$ on $s$ vertices of maximum degree at most $D$. Supply a spanning tree and an order of the remaining host edges. For each such edge supply a path of length at most $L$ between its ends using only tree and earlier edges. Fix $D,L$.

One can print in deterministic polynomial time a single closed hyperbolic integral homology three-sphere with $`O_{D,L}(s)`$ tetrahedra, bounded vertex stars and $`n+|E(G)|`$ pairwise disjoint simple marked edge loops of bounded length. The data use $`O_{D,L}(s\log(2s))`$ bits with ordinary indices and are fixed before scores. For each connected five-sheeted cover write $`d=(5-\mathrm{tr})/4`$ on each mark, where trace counts fixed sheets. Its vertex readings define a **bijection**

```math
 \{\text{connected five-sheeted covers up to isomorphism over the base}\}
    \ \longrightarrow\ \{0,1\}^{V(G)},\qquad
 [\rho]\longmapsto a=(d_v)_{v\in V(G)}.
```

On the same cover, simultaneously at every edge,

```math
 d_{vw}=a_v\oplus a_w,\qquad
 \frac{d_v+d_w-d_{vw}}2=a_v a_w.
```

This includes one connected class for the all-zero vector. The only additional labeled action outside the $120$ relabelings per vector is the disconnected trivial action.

## Why the count survives locality

* [The contour proof](contour.md) sends one generating triple around the boundary of a tree disk. A two-choice insertion closes its auxiliary lane locally and restores both through labels. The return contributes to the physical path on the third lane. Its multiplier cancels against the added writhe in the preferred longitude. This gives $21n+10$ crossings before filling. A single simply connected exterior provides both routes for each requested edge and one consistent frame for all labels.
* [The assembly](assembly.md) uses a collar of constant width. Each singleton uses $96$ grid steps, each edge uses $44$ at each end plus two direct arcs, all before bounded subdivision. The cap distributes the writhe correction over the underpasses. The [reviewed hyperbolic transfer](../check-hyperbolic/review.md) preserves the entire old graph and all five-sheet actions with bounded cost.
* [The action dictionary](actions.md) gives polynomial conversion in both directions on supplied actions. Reordering the fourth-lane labels by vertex gives exactly the tuple from [single-fibers](../single-fibers/construction.md) at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2`. Only the requested probes are needed. Neither the identity of the old manifold nor an independent sheet frame at each port is assumed.

## Consequences and limits

For any score linear in the singles and pair products on $G$, substitute the displayed expressions. All values agree pointwise, so the set of maximizing cover classes is in bijection with the full set of maximizing vectors, with every tie preserved. This is exact, with no random choices or approximation. The transformed hull is the graph correlation polytope. Each listed binary point is extreme already on the single coordinates. Intersecting with zero total pair-product exposes exactly the independent-set vectors because every product is nonnegative. Projection to the singles gives the stable-set polytope of $G$. These statements require no formulation lower bound.

Disjointness alone requires at least $`3(n+|E(G)|)`$ vertices in an abstract simplicial triangulation, hence at least $`3(n+|E(G)|)/4`$ tetrahedra. The linear order is sharp when $s=O(n)$, including the [expanding tower example](checks.md#why-the-tower-is-an-expanding-test). The theorem needs the host and short earlier paths. It gives combinatorial loop lengths and makes no assertion about geodesic lengths or shortening arbitrary based paths.

## Verification and decision

[Checks and replay](checks.md) cover the [layout printer](layout.py), [grid and routing tests](stress.py), [physical action comparison](verify.py) and [Lean composition lemmas](Contour.lean). The two-vertex enumeration gave $480$ labeled actions after filling. The three-vertex branch with one meridian fixed gave $64$ across the eight vectors. The long path and expanding graphs exercised actual grid paths and knot traversals. The polynomial triangulation algorithm is given as a PL construction. The executable stops at templates and paths. The topology, its implementation by local subdivisions and the link between the separate Lean statements are hand arguments.

[Dependencies and primary comparisons](prior.md) separate the reviewed routing and hyperbolic replacement from this new source. Priority and independent review of the combined theorem remain open. The next independent test should reconstruct the third physical path through its two caps at several windows, then compare the two ends of a non-tree edge after gluing the drawing ball. A hidden conjugation or an uncharged twist at the seam would invalidate the dictionary or its local cost.
