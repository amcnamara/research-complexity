# A Myers knot with a controlled preferred longitude

**Lemma.** Let $W$ be a connected closed oriented simplicial PL 3-manifold with $t$ tetrahedra and at most $B$ tetrahedra at a vertex. In deterministic polynomial time one can drill one oriented knot $J$ disjoint from the input 1-skeleton with these properties.

* Its exterior $X$ has complete finite-volume hyperbolic interior. The knot bounds an integral PL 2-chain in $W$.
* The triangulated exterior uses $`O_B(t)`$ tetrahedra, bounded vertex stars and bounded subdivisions per old edge. A torus chart on the boundary has $`m=\Theta(t)`$ longitudinal intervals and constant meridional circumference. In this chart a constant transverse coordinate gives a preferred longitude $`\lambda`$ with $`[\lambda]=0`$ in $`H_1(X;\mathbb Z)`$. Both the chart and its inverse have boundedly many affine pieces per local tile, with the bounded geometry specified below.

This realizes the opposite-color suggestion in the assignment. The key choice is the *direction* of the traverse of each dual edge. Pairings can then change without changing a bounding chain outside the zero-handles.

## 1. Color and orient before inserting the tangles

Let $K$ be the second barycentric subdivision. Write $`T=24^2t`$ for its number of tetrahedra. Color each vertex by the dimension of its carrier simplex in the **first** subdivision. Every tetrahedron has one vertex of each color $0,1,2,3$. Draw its four radial segments from the tetrahedral center to the face centers. Paired segments constitute the edges of the connected dual graph.

Select all primal edges of $K$ colored $01$ or $23$. Each face contains exactly one selected edge, since any three colors contain exactly one of these pairs. A tetrahedron contains two, opposite each other. Take the closed barycentric dual disk $`D_e`$ of each selected edge $e$. Its triangles are the flags of nested simplices $`e\subset f\subset \sigma`$, with $f$ a triangle and $`\sigma`$ a tetrahedron, represented by their barycenters. Its boundary runs along the dual edges through the faces containing $e$. It is a disk because the link of $e$ is a circle. Orient each disk consistently around its boundary, choosing the initial direction by labels. Write $`C_0=\sum_e D_e`$ with these orientations.

There are exactly $4T$ triangles with multiplicity in $`C_0`$, one per tetrahedron-face flag. Each dual edge occurs *once*, in one oriented boundary. At each tetrahedron the two disk circuits supply two incoming and two outgoing ends. The circuits meet only at dual vertices. Their contact graph, with a node per circuit and one edge for each tetrahedron joining its two circuits, is connected. Indeed each dual edge joins consecutive tetrahedra on one circuit, and the dual graph is connected.

Take a spanning tree of this contact graph. At the tetrahedron for each tree edge, interchange the two outgoing successors of the incoming ends. Every switch merges two circuits. After any subset of tree edges has been processed, there is one directed cycle per component of that forest, since the next tree edge always joins different components. This proves the assertion by induction, including parallel edges in the contact graph. The result is one directed Euler tour. Equivalently one may run a directed Euler algorithm on the already oriented edges. In either description the directed chain remains $`\partial C_0`$.

## 2. Use exactly the local construction in Myers

[Myers, *Simple knots in compact, orientable 3-manifolds*, Trans. AMS 273 (1982)](https://doi.org/10.1090/S0002-9947-1982-0664030-0) gives the relevant facts. Use the special handle decomposition of Lemma 5.1, p. 85, obtained by dualizing this second subdivision. Here the ambient manifold has empty boundary, so the boundary collar in the proof of Theorem 6.1 is empty. The zero-handles are small balls about dual vertices and the one-handles have the truncated dual edges as cores.

Use one copy of the true lover's tangle from Figure 1 in each zero-handle. Identify its four endpoints with the four core ends to realize the chosen two connections. Even permutations already act transitively on the three pairings, so one can use fixed orientation-preserving PL identifications. Orient each string by the tour. It is not necessary to prescribe an orientation of the tangle in advance. Retain all the intervening one-handle cores. Exactly one simple closed curve results. This is the choice required in the proof of Theorem 6.1, p. 87. Its simplicity conclusion for the exterior uses Proposition 4.1 and Lemmas 5.3 and 3.3 there, with no further order constraint on this tour. By Corollary 6.3 with the hyperbolization in that proof, this particular knot has hyperbolic exterior. This uses a closed orientable ambient manifold with no assumption of irreducibility.

All the handles used for the curve lie away from the primal 1-skeleton. For example the balls can be scaled copies at the tetrahedral centers and the cores can be the specified broken straight segments along the dual edges. Choose collars with fixed port cross sections in the standard simplex. The one fixed tangle diagram can be drawn polygonally by separating the two heights at crossings and joining along the planar arcs. These choices, their image under the port permutations, and sufficiently small polygonal tubes need only fixed rational models. Regular neighborhoods in the handle construction can be shrunk to these choices. Neither the curve nor its thin tube touches a marked edge.

## 3. A local bounding chain controls the integral framing

In each zero-ball $A$, the two new oriented strings and the old oriented radial portions have identical signed endpoint chains. Their difference is an integral cycle *in that ball*. Cone it to a generic interior point in the convex ball, using a common subdivision at the endpoints. Add this cone chain to $`C_0`$ for every ball. With compatible subdivisions and ordinary oriented PL chains the result satisfies

```math
C=C_0+\sum_A \mathrm{cone}_A(\text{strings}-\text{radial portions}),
\qquad \partial C=J .
```

Self-intersections of this chain are harmless. Each tetrahedron of $K$ contains a bounded number of triangles of the chain counted with multiplicity. The construction needs no global Seifert surface algorithm.

Choose a thin oriented disk tube along $J$. Cut the curve into one piece per tangle string and one per intervening dual edge core, thus $m=4T$ pieces. Each piece admits a fixed product tube relative to prescribed disk frames at its ends. Choose the same oriented frames at a common cut. This is possible by oriented disk triviality over an interval, or by interpolating the endpoint frames in a small collar of each fixed model. In the resulting provisional boundary chart write $`u\in\mathbb R/m\mathbb Z`$ for the longitudinal coordinate with unit intervals and $`v\in\mathbb R/\mathbb Z`$ for the transverse coordinate. Increasing $v$ is a positive meridian $`\mu`$ with linking number one. The curve $v=0$ gives a degree-one parallel $`\lambda_0`$.

Compute $`k=C\cdot\lambda_0`$ by signed intersections. To avoid degeneracies use a small general-position displacement of the parallel in the complement of $J$ within its local collars. It leaves the homology class unchanged. Each segment in a unit interval lies in a bounded number of tetrahedra and meets only boundedly many chain triangles, counting adjacent pieces along cuts. The displacement can be made small enough to stay in those closed stars. Thus

```math
k=\sum_{r=0}^{m-1} k_r,\qquad |k_r|\le c(B),\qquad |k|\le c(B)m .
```

Here $`k_r`$ is the signed count charged to the segment pieces of interval $r$. This is constructive. For instance, first cut the parallel into segments in simplex charts with crossing points in face interiors and no runs in faces. Vary crossing points in their faces and interior breakpoints in small rational neighborhoods, adding interior breakpoints to separate consecutive face constraints. Avoid the loci of hitting a chain edge or vertex, tangency in a triangle plane or landing on the chain at a segment end. The chain has no two-dimensional pieces in the tetrahedron interfaces by the flag and interior cone description. The bad coincidences are a bounded list of proper polynomial conditions of bounded degree per segment in these local coordinates. One can choose coordinates successively from a sufficiently fine fixed grid, avoiding values that make any incident nonzero condition identically zero in the remaining variables. A nonzero polynomial excludes at most its degree many such values in one variable, by considering a nonzero coefficient. Initial neighborhoods and bounded multiplicities follow from the fixed local models. Equivalently tabulate the transverse choices in collars first and then inside the tetrahedra. Count using the orientation of $W$, with the boundary of a positive transverse disk having intersection $+1$ with $C$.

Here is why this computes the *preferred* slope even in arbitrary $W$. The map $`H_1(X;\mathbb Z)\to H_1(W;\mathbb Z)`$ is onto and has kernel generated by $`[\mu]`$, by restoring the meridional filling. Intersection with $C$ on disjoint cycles defines a homomorphism on $`H_1(X;\mathbb Z)`$, since its boundary $J$ misses $X$. The local transverse disk calculation gives value one on $`[\mu]`$. The parallel maps to $[J]=0$ in $W$, hence $`[\lambda_0]=k[\mu]`$ in $X$. In particular

```math
\lambda=\lambda_0-k\mu
```

is the null-homologous degree-one parallel, with the indicated sign. One needs a chain in the ambient space for this computation. Meridian and parallel are being compared in the *exterior*.

## 4. Keep the correction local

Let $f$ be linear on each unit interval, starting at zero and changing by $`-k_r`$ on interval $r$. Extend by $f(u+m)=f(u)-k$. Use the preferred boundary coordinates $(u,v)$ by sending them to the provisional coordinates $(u,v+f(u))$ modulo their periods. This is a PL torus homeomorphism. The horizontal circle maps to $`\lambda`$. Every interval starts with an integral displacement, so its shear and inverse require only bounded subdivisions. In particular we have avoided winding a single tile $`|k|`$ times.

For the triangulation, the second subdivision costs a fixed factor and bounds vertex stars in terms of $B$. Cut out the rational product tubes, using matching disk cross sections at shared cuts and identical models on common primal faces. On each resulting unit annulus of the tube boundary use a fixed polygonal mesh, in the preferred chart, with fixed partitions at its ends. Transfer it to the provisional model by the above bounded shears. Intersect with the existing boundary cells and triangulate the resulting polygons. This gives a common refinement in which each original tile meets a bounded number of pieces, all drawn from finitely many configurations. On old simplex interfaces prescribe the common subdivisions first, with agreed rims. Triangulate the remaining fixed PL pieces relative to those boundaries, for example by cutting into convex cells and coning compatible subdivisions of their faces inside each cell. Alternatively use a thin collar to extend any boundary refinement. No cone spans a macroscopic boundary. The finite choices can be fixed once for each bound, or generated by the local construction.

Thus there are $`O_B(t)`$ tetrahedra and bounded stars. Each point belongs to boundedly many pieces by the input star bound and the disjoint tube charts. All old edges survive as paths of uniformly bounded length along the same embedded edges. Subsequent boundary overlays of bounded complexity per tile can be absorbed in a collar with the same bounds. This last property is needed for the solid torus, since a count of triangles on a boundary alone would not control vertex stars.

**Scope.** This is an author proof using Myers as an established input. The directed disk decomposition and the bounded intersection calculation are what allow the filling cost to be charged to individual intervals. Neither the sparse-family theorem nor any formulation premise is used.
