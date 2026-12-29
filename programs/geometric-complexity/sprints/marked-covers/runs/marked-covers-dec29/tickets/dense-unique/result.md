# Every pair on three edges with one cover per vector

**Candidate theorem.** For each unary $`n\ge1`$, one can deterministically print a simplicial triangulation of one closed hyperbolic integral homology three-sphere and $r=n(n+1)/2$ pairwise disjoint simple marked edge cycles. Each cycle has **three edges**. The triangulation has $`\Theta(n^2)`$ tetrahedra and an absolute bound on tetrahedra at any vertex. It uses the same underlying preferred $1/15$ filling as [single-fibers](../single-fibers/construction.md). The construction and both action directions take polynomial time. The space, triangulation and marks depend only on $n$.

For each connected five-sheeted cover put $`d(g)=(5-\mathrm{tr}(g))/4`$, where the trace counts fixed sheets. Write $`x_i`$ for the reading of singleton $i$ and $`d_{ij}`$ for the reading of pair $i,j$. The map $`[\rho]\mapsto x`$ from isomorphism classes over this base to $`\{0,1\}^n`$ is a **bijection**, including the zero vector. On that same cover every pair satisfies

```math
       d_{ij}=x_i\oplus x_j,\qquad
       \frac{x_i+x_j-d_{ij}}{2}=x_ix_j .
```

This gives the full correlation polytope after linear conversion and convex hull. For any linear score on the singles and pair products the substitution preserves every value pointwise. Thus all maximizing vectors survive every tie, each on exactly one connected class. No scores, random choices or approximations enter the construction.

## How one label serves all its readings

Take the independently reviewed top tuple $`(D,X,Y,z_1,\ldots,z_n)`$. Each entry is carried by an intact cap with two opposite geometric meridians. Pass the $n+1$ items $`Y,z_1,\ldots,z_n`$ through an odd-even reversal, then undo the entire braid. The two conjugating transports from any overpassing cap cancel exactly. An item's $n$ meetings therefore use its original label with no copies to constrain. Before each exchange a rectangle enclosing just the two inner legs reads either $`z_iY^{-1}`$ or $`z_i z_j^{-1}`$ with the correct basing. There is no new freedom at the inserted cuts. The [exchange proof](exchange.md) establishes these words in the exterior group, without assuming commutativity.

The [grid and action maps](mesh.md) use $2401n+970+4n(n+1)$ literal crossings in linear height and linear width. The isotopy canceling the inserted braid is a statement about the underlying knot. The marks are made in the enlarged drawing. Before the last local replacement the cycles have $64$ edges. The [three-ball construction](triangle.md) retains all interfaces and replaces each cycle by three chords. The lists use $`O(n^2\log(n+2))`$ bits. The length bound is combinatorial and concerns the cycles themselves. Auxiliary paths from a common basepoint are used only to compare words.

**Optimal orders.** A simple cycle in an abstract simplicial complex uses at least three distinct vertices and three edges. Disjointness thus requires at least $3r$ vertices. Every vertex link in a closed simplicial three-manifold is a triangulated two-sphere with at least four triangles. Counting incidences of vertices with tetrahedra gives at least as many tetrahedra as vertices. In particular the quadratic order in $n$ is necessary. The three-edge minimum uses the simplicial convention.

## Status and next check

* The [prior comparison](prior.md) distinguishes the weight-dependent multiplicities of the earlier dense construction and the bounded degree required by the sparse construction at `0b11c8d638ede05f612345783e455e955aa9975e`. [The independent review](../check-unique/review.md) at `30895ea5f5c0a4a4d557fba8d3638a9f98ff43c0` covers the original hyperbolic filled knot, tuple classification and top words. The added geometry and edge conversion await independent review. Priority is open.
* The [replay](checks.md) covers arbitrary-group exchange in Lean, all $14400$ ordered pairs of five-sheet permutations, the signed knot traversal on all legal labelings for one and two bits and samples at larger sizes. The local replacement was built and tested as an actual simplicial mesh. The executable prints the diagram schedule and a reusable complete local template. The full grid, surgery overlays and action maps in a triangulation presentation are given as constructive hand arguments.
* A useful independent test is to base the positive rectangle first at the front, then at the back, using noncommuting input labels. Check the resulting ordered words, then check the common disk of two consecutive coned sectors after the last subdivision. A missing conjugator would affect the based claim. A duplicate simplex would affect the three-edge improvement even if the $64$-edge version survived.
