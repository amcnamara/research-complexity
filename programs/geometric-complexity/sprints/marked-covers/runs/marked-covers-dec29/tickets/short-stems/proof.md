# Short common stems for the preferred filling

**Claim for review.** Take the oriented one-component plat in [the linear mesh](../linear-mesh/mesh.md) at `4ae31a05ef45223dfc63b176b84db26407ce3095`. Write $C$ for the number of literal crossings, $b$ for the number of consecutive cap pairs at each end, $w$ for the writhe, $F$ for the number of cells in its page disk $D$, and put

```math
N=2+C+b,\qquad m=10(C+b),\qquad F\le 37C+70b,\qquad k=\lceil\log_2 F\rceil .
```

There is one deterministic polynomial construction of a simplicial triangulation of **the same preferred $1/15$ filling** with the following simultaneous bounds.

| Item | Upper bound |
| --- | --- |
| Tetrahedra | $`2560F+64+64m+192(15+\lvert w\rvert)`$ |
| Tetrahedra at a vertex | $2080$ |
| Stem from the old basepoint to each active rim | $28k+14$ edges |
| Based walk per signed geometric port letter | $56k+32$ edges |

All $4(C+b)$ active rims are still pairwise vertex-disjoint embedded four-edge meridians. The stems can share edges. The choice of the complex, ports, stems and both word maps precedes all marked words and supplied actions. It uses no randomness or approximation. The guarantees concern the abstract simplicial metric on the graph of edges. [Checks](checks.md) and [scope](scope.md) separate finite and formal coverage, inherited hypotheses and prior work.

The idea is to leave the knot side alone. Inside the **empty** ball opposite the diagram, join small disks through the sides of a dual spanning tree. Doubling this disk gives a sphere which can lose a constant fraction of its patches in each layer. Every front vertex is close to that sphere. No knot strand separates the new paths from the old ones.

## 1. Keep the whole outside interface

Retain the drilled copy of $`D\times[0,5]`$, its viewing disk at height $5$, the oriented square tube, every rim and the signed solid torus from [the parent, sections 3–4](../linear-mesh/mesh.md) at the revision above. Here and below section numbers refer to the parent where indicated. Its meridian is $`\mu+15\lambda`$ with $`\lambda=\lambda_0-w\mu`$. The retained parts cost at most $`176F+64m+192(15+|w|)`$ tetrahedra. Each page vertex belongs to at most six cells. The cells are triangles and squares with cyclic orders agreeing with the page orientation.

The second copy is a ball with **no** tube. Fix its entire spherical boundary, including names and triangles. Each end polygon has its center fan. A side panel over a boundary edge has vertices at the six integer heights on each end line, and one fan from an interior point. We may choose that fan point at height $2$ when realizing the panel. Its name and incidences stay fixed. In the interior of the ball we now change the triangulation.

## 2. Make an inner boundary from a tree

Choose a spanning tree of the edge dual of $D$ by breadth-first search in cell order. The dual is connected by moving paths off page vertices, and has maximum degree four. Call a side selected when it corresponds to a tree edge. Work first in the page at height $2$. For each cell $f$ take a private copy of its corners inset halfway toward the cell center in a convex regular chart. Denote the inset at $a$ by $`t_a`$ within this cell, and the old column vertex by $`a_2`$. Join each $`a_2`$ to $`t_a`$. Use the following rule from $a$ to $b'$ around $f$, writing $x,y$ for their respective insets and $A,B$ for their column vertices at height $2$.

* At an unselected side, take $xy$ for the edge of the central tile. Put the side fan point $d$ at the midpoint of $AB$. Fill the remaining band with triangles $Adx$, $xdy$, $dBy$.
* At a selected side, put $l,r$ at the first and second thirds of $AB$ and $u$ halfway between. Take $`x,l,u,r,y`$ as the tile path. Fill the two remaining triangles $Alx$ and $Byr$. The adjacent cell uses the same $l,u,r$ in reverse order. Call the two-edge path through $u$ a **seam**.

Join each tile boundary to its own center. These are embedded fans. The successive boundary vertices occur in radial order from the center with successive angles strictly between zero and $`\pi`$, also on the detours to selected sides. Thus the sectors partition each cell with the stated complementary triangles. The union $U$ of tiles lies in the interior of $D$. Distinct tiles meet exactly along the selected seams. The closed seams are disjoint from one another and successive seams in a tile are separated by nonempty exposed paths. Adding the tiles in rooted tree order glues a disk along a single boundary interval at each step. So $U$ is a disk.

Use two copies of this middle page, one for the half toward height $5$ and one for the half toward height $0$. Identify the copies precisely on $`D\setminus\mathrm{int}U`$. In particular the insets and seam endpoints are common and the two seam midpoints are **different**. The exposed inner boundary $`S_0`$ is the double of $U$ along its contour. Its two hemispheres have separate tile centers. A tile has at most sixteen boundary edges in either hemisphere.

For the topology, put a piecewise linear function $g$ on the middle triangulation, zero except for a small positive value at each tile center and seam midpoint. It is positive exactly on the interior of $U$, since every edge internal to $U$ meets one of those vertices. Realize the two middle sheets at heights $`2\pm g`$. The region between them over $U$ is a ball. For instance map the triangulated disk piecewise linearly to a polygonal disk and compare the two graphs there with the upper and lower graphs of a bipyramid. Subdivide the bases in common, then identify corresponding vertical prisms, allowing collapsed fibers on the boundary. A consistent vertex order gives the same staircase triangulation of corresponding prisms after deleting degenerate simplices. This gives a PL identification. The two retained halves fill the original product outside this open ball.

To triangulate each retained cell half use the original end fan. On an unselected side split its twelve-triangle panel fan along $A,d,B$, keeping seven triangles toward the front and five toward the back. On a selected side fan each half-panel privately, with lower or upper path $A,l,u,r,B$ as appropriate to its sheet. Retain the integer cuts on the two end lines. These panels have at most eleven sides. Use the middle triangulation just given. Cone the entire resulting boundary of each cell half to a fresh apex. This is a PL ball construction, since each half is a product up to the graph displacement and each side a disk. It requires no straight Euclidean realization of the cone in the displaced chart.

Each half costs at most $`4+4\cdot11+4\cdot6=72`$ tetrahedra. On the middle page a side accounts for either one fan triangle and three complementary triangles or four and two. Adjacent cells use identical panels and the two halves agree exactly off the open tiles and open seams. The distinct midpoints prevent doubled edges with coincident ends. Every new simplex with all vertices on the **original** boundary belongs to it. Indeed the side fans there are unchanged, the end disks are unchanged, interior panel centers are private, and all middle triangles off the tiles meet an inset. Their edges with both ends on the outer boundary can only be original side fan edges. This last check matters even for an interior side joining two boundary vertices.

## 3. Reduce the tile tree, paying for both sides

Maintain a sphere doubled from a tree of $n$ polygonal tiles of at most sixteen edges each, with the fan and separated seam conventions above. Each seam has one midpoint per hemisphere and distinct endpoints on the contour. Each tile touches at most four others.

**A round when $`n\gt2`$.** Call a tree edge eligible if at least one endpoint has degree at most two. There are at most $`(n-2)/2`$ vertices of degree at least three, by summing degrees with lower bound one elsewhere. The ineligible edges induce a forest on these high-degree vertices, so at least $n/2$ edges are eligible. Greedily take a maximal matching of eligible edges. Each chosen edge accounts for at most $4+2-1=5$ eligible edges meeting it, including itself. Hence there are at least $n/10$ pairs. Contracting the pairs preserves the tree and its degree bound, since the two degrees add and then drop by two. With $n'$ tiles remaining, $`10n'\le9n`$. No balancing condition on the starting tree is needed.

Group each pair into a disk in each hemisphere by erasing their seam from the *description of the boundary*. Keep all old triangles in that disk, including both subdivisions up to the seam. Each unmatched tile is a singleton disk. There are at least two groups. Each group boundary, of length at most $32$, alternates one to four surviving seams with as many nonempty contour paths. Indeed joining along a seam concatenates the exposed paths at its two ends. The interior of every such contour path has no incidence with another group in this hemisphere.

**Next sphere.** Make one fresh polygon per group with the same cyclic list of seams and intervening paths. Lift each surviving seam to fresh endpoints, common in both hemispheres and both neighbors, with one fresh midpoint per hemisphere common to the two neighbors there. Replace each intervening path by two edges through a new point common to the two hemispheres. Fan each polygon to a fresh center on its own side. Even a leaf has a quadrilateral with four distinct vertices. All polygons have at most sixteen edges, and their double again has the required structure.

**The layer between spheres.** For each group in each hemisphere take one block with the old triangulated disk as bottom and the corresponding new fan as top. For each seam or contour path join its endpoints vertically to their new copies. Fill the resulting side polygon by a fan to one fresh center per shared panel. The adjoining hemisphere uses exactly this panel along a contour path. Along a seam the neighboring block in the same hemisphere uses it. Cone the whole block boundary to a private vertex.

These blocks realize a sphere times an interval. On every seam or intervening path choose a PL homeomorphism to the corresponding new path only once, respecting endpoints. Each resulting boundary identification extends over its disk by coning in disk charts. They give a single homeomorphism of the spherical cellulations after subdivision. In the products of the disks, use the prescribed triangulations on the two ends and triangulate each side rectangle by its fan. Coning those boundary spheres gives the claimed blocks relative to the common panels. Around every surviving seam endpoint four sectors meet on the same vertical edge. At a disappeared seam its triangles occur only on the bottom and its endpoints have become interior points of the intervening paths.

For simpliciality, the two end complexes have disjoint vertex sets. Apart from panel and block centers the only edges crossing a layer are the endpoint lifts, one per surviving seam endpoint. New triangles off the ends contain a panel or block center. The sharing rule for panel centers identifies just the matching fans. The seam on each end has two edges, so the two copies on opposite hemispheres cannot create parallel edges even at a leaf. All other fan and cone centers are private. This argument allows two blocks to meet on several common simplices. Gluing layers creates no extra edge or simplex supported entirely on a shared end.

One block has at most $32+16$ end triangles and at most $`32+16+2\cdot8`$ side triangles by summing the two path perimeters and two vertical edges per panel. Thus $112$ tetrahedra suffice. When at most two tiles remain, cone the entire sphere to one vertex using at most $64$ tetrahedra. The layers together with this cone fill $`S_0`$ by a PL ball. Its boundary identification extends across the removed ball, giving the old empty ball relative to its original outside. In particular the identity on the drilled part and the entire surgery cap is preserved.

## 4. Counts and routes

Let $`n_i`$ be the successive tile counts, starting with $`n_0=F`$ and ending at $`n_h\in\{1,2\}`$. By the round inequality,

```math
\sum_{i=0}^h n_i\le 10F,\qquad
10^h\le 9^h F,\qquad
h\le 7k \quad\text{since}\quad 2\cdot 9^7\lt 10^7 .
```

Each round spends two blocks per **new** tile. Adding the two retained cell halves, the final cone, the drilled part and the cap gives the advertised total since $`176+144+2\cdot112\cdot10=2560`$. The outside stars cost at most $`6(176+144)+160=2080`$, including the cap allowance. A vertex on a tile sphere belongs to at most two tiles per hemisphere, hence at most four blocks in either neighboring layer. A panel center meets at most two blocks and a block apex belongs to one. Interior stars therefore cost at most $`8\cdot112+64`$ in the layered part, or $`6\cdot144+4\cdot112+64`$ where it meets the cell halves. The final cone introduces no large star.

At **each** front page vertex follow the empty-side column three edges to height $2$ and take the edge to an inset of an incident cell. From there in the front hemisphere go to that group's block apex and then to its new tile center. Repeat these two edges per layer. End with one step to the final cone point. The distance along this route is at most $2h+5$. Use the first available choice at a shared point. The selected parent edges form a tree toward the final center on the used vertices, since each vertex has one successor and all reach this center. Reverse the pointers on the branch from the old basepoint (vertex $5$) to that center. Now all front page vertices have routes of length at most $4h+10$ from the **same old point**.

For an active end take the route to the projection of the first rim corner on the viewing disk. Append the old descent of at most four unit edges in the **drilled** copy, in front of the strand. This proves the stem bound. Go around the rim in the prescribed direction and return on the reversed stem. This adds four edges to twice the stem length. Each prefix before descent and the old front-disk path have the same two endpoints in the closed empty ball. Contractibility gives a homotopy relative to those endpoints, simultaneously for the finite set of prefixes with common root fixed. The drilled descents stay put. Thus these are the same based meridians even when the empty-ball shortcut passes over the back side of the page. Contractibility would not justify an arbitrary path on the knot side.

## 5. Based substitutions in both directions

Use [the parent dictionary](../linear-mesh/dictionary.md) at `4ae31a05ef45223dfc63b176b84db26407ce3095`. Orient the four edges in positive meridian order for an ordinary letter. Invert for the geometric downward letter on an upward passage. Keep both physical ends at any active cut, and use the same lane-interval lookup as before for idle positions and original slots. A list of $L$ signed port letters now spells an explicit based walk of length at most $L(56k+32)$. Rims, lane records and the shared parent pointers use $O(N)$ indices.

For the reverse substitution retain the unnormalized words on the drilled copy and the filling, including the two endpoint corrections for the core winding. For each outside sphere vertex $x$ let $`B_x`$ be the product of the old based edge labels on a fixed sphere path from vertex $5$ to $x$. These are well-defined as group elements since the sphere is simply connected. In particular a boundary fan center can take the potential of its least perimeter vertex, its old anchor. Set $`B_x=1`$ at each interior vertex of the new empty ball. Label every directed empty edge $xy$ by

```math
B_x^{-1} B_y .
```

To see the based meaning, write $`b_x`$ for the existing basing path to a boundary vertex and $`a_x`$ for the chosen sphere path. Then $`B_x=[a_x b_x^{-1}]`$. At an interior vertex take both paths equal inside the empty ball. Since $`a_x(xy)a_y^{-1}`$ contracts there, the label represents $`[b_x(xy)b_y^{-1}]`$, also on shared edges. Equality here is in the filled group. Literal representatives need not coincide as freely reduced words. The printer keeps the old word on any shared edge. Products telescope along based walks. If a maximal tree presentation is wanted, take the tree product $`Q_x`$ from vertex $5$ to $x$ in the raw table and replace a label $g$ by $`Q_xgQ_y^{-1}`$. This fixes the root.

Consequently the two maps induce inverse based group maps and inverse transports of given actions in rooted tree normalization. This is identity on the identified filled space, preserving simultaneous based products, sheet relabelings, images and transitivity. It does not require a trivial core action. The new sphere potentials have length $O(N)$ on the port alphabet. The retained cap words have length $`O(N^2)`$ per edge by the parent winding bound. Tree normalization can add a further factor $O(N)$. All are polynomial even as literal words. The mesh and route descriptors together occupy $`O(N\log N)`$ bits. Enumerating all stems separately uses $`O(N\log N)`$ edge occurrences. Neither size estimate includes the user's list of marks.

## 6. A matching order bound

In **any** simplicial three-manifold triangulation with at most $B$ tetrahedra per vertex, graph degree is at most $3B$. For a common root the ball of radius $r$ therefore contains at most $`(3B)^{r+1}`$ vertices. Each reached rim uses at least one distinct vertex by disjointness. Hence for the $4(C+b)$ active rims the longest stem has length at least

```math
\log_{3B}(4(C+b))-1 .
```

In fact at most $`O(\sqrt N)`$ can be reached within half of $`\log_{3B}N`$ edges for fixed $B$. This lower bound concerns simultaneous access to those distinct rims. A presentation that only stores selected products, a free homotopy class, or a reading that can reuse an arbitrary equal group element has different requirements.
