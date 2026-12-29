# Closed ladder triangulations and lifted edge checks

This is an independent finite test of the long tree seam, the filling slopes and the actual marked edge walks in [the pinned construction](https://github.com/amcnamara/research-complexity/blob/2e5b175566e938b4b69abae7ea8fb992f900951a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops/routing.md). It specializes to planar ladders. It triangulates the space **after** the routing fillings using a product description of that surgery. No recognition of a three-sphere, drawing program or topology library is used.

## A family with a long tree detour

Take both rails of a ladder of width $b$ squares and its leftmost rung as the tree. Mark the entire graph. Rung $i$ for $`1\le i\le b`$ uses the two incident rail steps to the left and rung $i-1$. All replacement paths have length three. Contract the tree and orient rungs alike. The abelianized relations are $`r_i-r_{i-1}`$ with $`r_0=0`$, a triangular system with determinant one. The last path would cost $2b+1$ steps after complete expansion. The sum for the new rungs would be $b(b+2)$. In actual passages an interior non-tree rung carries two surgery strands and two mark strands. The initial rung carries a tree tube, at most one surgery strand and two mark strands. Rail loads are at most four as well.

Here is a way to see the routing surgery before meshing. Thicken the planar ladder to a disk $S$ with $b$ holes. The space $`\partial(S\times D^2)`$ is the starting graph of three-dimensional pieces. Cutting across a band of $S$ by a spanning interval $I$ gives the sphere $`\partial(I\times D^2)`$. Cutting all bands leaves vertex disks thickened in the same way, each giving a three-sphere with one ball removed per incident band. The inner binding circles $`\partial_i S\times\{0\}`$ follow exactly the square words. Their tubes are $`\partial_i S\times D^2`$. Remove these tubes and kill the parallel by attaching $`D_i^2\times S^1`$ at each inner rim. This just fills the holes in $`S\times S^1`$. The outer binding stays. Thus the filled closed routing side is

```math
(D^2\times S^1)\ \cup_{\partial D^2\times S^1}\ (\partial D^2\times D^2).
```

The two ports per incidence, the tree and its small ball can all be chosen away from the inner bindings. In the grid used by [ladder.py](ladder.py) the columns of ladder vertices have abscissae $5+10i$, and the two heights are $5,15$. One could take a small square hole around each face center, disjoint from the tree strip and the center lines of the rails and rungs. The code starts with those holes already filled. The outer binding disk is fanned separately over each point of the subdivided outer polygon, so its long boundary is never coned to one vertex.

## The cut and the replacement

Let $R$ be the union of the eight-by-eight vertex squares and the two-unit-wide strips along the tree, a disk. Remove the interior of $`R\times[0,1]`$ from the first product, with the second coordinate one of eight circle steps. This is the tree ball. On the other side double a copy of $R$ along its boundary, cut one unit hole per vertex and two more at the root out of its back disk, and multiply by a four-step circle. Remove the same ball using the front disk. Identify boundary vertex indices on both copies of $R$ at heights zero and one and along the intervening side. Choose opposite orientations there. This realizes the exchange over the full length of the tree.

Alternating rail edges use colors zero and one, and the rungs use color two. These are matchings. Each color has two separate routing heights. At each end climb at a separate port on the exposed rim, then turn one row inward before moving to the central rail or rung. This avoids all other vertical port columns. On the receiving side each color has one height in the back disk product. A pair of ports runs around its hole once along a rectangle missing a single step. A singleton uses the whole rectangle at height zero. The port columns on this side are different from the routing columns beyond their common endpoints. The program checks every resulting cycle against the final tetrahedra.

## A direct model of the cap

Use a three-holed sphere times a circle with oriented boundary words $x,y,z$, relation $xyz=1$ and fiber $h$. Attach solid tori along $(3,1)$ and $(5,-2)$ in boundary and fiber order at the first two holes. Thus $`x^3=h^{-1}`$ and $`y^5=h^2`$. For $`a=x^{-1}`$ and $`b'=y^3h^{-1}`$ one obtains

```math
a^3=h=(b')^5,\qquad (b')^2=y,\qquad z^{-1}=xy=a^{-1}(b')^2.
```

The substitution is reversible. This is a direct Seifert model of the required **peripheral presentation**. To test the readings it suffices to establish these relations and the boundary identification. No knot recognition is assumed. Match $z$ to the inverse common fiber and $h$ to the base hole times the fifteenth power of the common fiber. The base hole reads the preferred longitude. One additional cap adjusts parity. At the final base hole kill the slope $(15,1)$ in hole and common fiber order.

All small boundary grids have four steps in each direction. The code checks the following matrices on the full integer lattice before reducing any vertex indices modulo four. Columns are images of the two source periods.

```math
\begin{pmatrix}3&2\\1&1\end{pmatrix},\quad
\begin{pmatrix}5&-2\\-2&1\end{pmatrix},\quad
\begin{pmatrix}0&1\\-1&15\end{pmatrix},\quad
\begin{pmatrix}15&14\\1&1\end{pmatrix}.
```

Each operation adds one coordinate to the other or reverses such an addition. For a positive step take a square prism with the positive diagonal on its base and negative on its top. Under the shear the latter maps to a unit grid edge and the other edges map to unit steps or positive diagonals. This realizes the map on triangles, including at period cuts. Negative steps traverse the same block backwards. All conings occur within individual prisms. The separate face centers in the back disk prevent accidental identifications across a doubled corner.

## Checks on the lists

* Each tetrahedron has four distinct vertices. The sorted tetrahedra are distinct. Face multiplicity is two. Opposite face orientations propagate consistently over one connected dual graph.
* At every vertex the link triangles are connected **through edges** and the Euler characteristic is two. Indeed the link has one vertex per neighbor and three halves as many edges as triangles. These tests suffice here. Splitting any singular link vertex along different cycles of its own link leaves a connected closed surface by edge connectivity, and each split would increase Euler characteristic beyond two. Thus each link is already a two-sphere.
* Collapse a spanning tree in the edge graph. The remaining edges form the free integral cycle coordinates, and the signed triangle rows give all relations. Euclidean swaps, sign changes and integer row subtractions triangularize those rows. Every pivot is a unit and there is one per remaining edge, proving integral first homology zero. Together with orientation and duality this tests the homology-sphere condition.
* [actions.py](actions.py) constructs actual edge transports. On the back disk, cuts dual to paths from the active holes to the last one carry the common double transposition modulo two. The common circle carries that element on its wrap. On the routing side use identity. On cap pieces use the two cuts from the first two holes to the third with the prescribed local values of $x,y$. For an active cap take $m=(12)(34)$, $q=(12345)$, $`x=(qm)^{-1}`$, $y=q$ and $h=1$. For an inactive cap use $x=h=m$ and $y=1$.
* At each shear, compare coordinate-path products from the origin to the two corresponding vertices, retaining all wraps. Their difference gives the transport across the layer. Extend over each prism by vertex potentials. Every oriented edge receives consistent values in every incident tetrahedron and the domain is checked against the actual edge list. A traversal of the lifted graph must reach all five sheets above every vertex. Finally multiply around the printed cycles and test every moved-sheet count.

| Squares | Vertices | Tetrahedra | Integral unit pivots | Largest star | Marks | Longest mark | Tested actions |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 9,858 | 57,136 | 57,137 | 80 | 3 | 114 | 4 |
| 1 | 17,646 | 102,608 | 102,609 | 80 | 8 | 114 | 16 |
| 3 | 33,222 | 193,552 | 193,553 | 80 | 18 | 114 | 4 |

All tests passed. The first two rows cover every binary assignment with one witness each. The last uses masks $0,85,137,255$ in column order, lower vertex first. These examples test construction and realization. Exclusion of extra readings and uniform bounds for arbitrary admissible layouts are separate arguments in the general review.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-local
python3 -B "$d/ladder.py"
python3 -B "$d/actions.py"
```
