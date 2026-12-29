# The filled triangulation and the two action maps

Use [the intact cap exchanges](exchange.md) with $b=n+3$ top pairs and $k=n+1$ moving items. We use the PL construction of [dense-loops/grid.md](../dense-loops/grid.md) and the [rotating cap](../hyperbolic-loops/cap.md) at `0b11c8d638ede05f612345783e455e955aa9975e`. The grid dimensions, rectangular readings and final sector replacements below specify the new instance. All choices are deterministic in unary $`n\ge1`$.

## Literal positions and levels

Use the [reviewed single-fibers diagram](../check-unique/review.md#exact-linear-diagram) at `30895ea5f5c0a4a4d557fba8d3638a9f98ff43c0`, with adjacent top and bottom caps starting down slot one. To reproduce its old crossing list use [the printer](../single-fibers/family.py) at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2`. More explicitly, for $`j=2,\ldots,n+1`$ concatenate

```math
        R_{j+1}^{-4}R_j^6 R_{j+1}^5 R_j^{-6} R_{j+1}R_j .
```

Append $`R_j^{-1}R_{j+1}^{-1}`$ in decreasing $j$, then $`(R_1R_2)^5`$. Convert each ordinary signed letter $`\epsilon i`$ to the signed plat letters $`-(2i-1),2\epsilon i,2i-1`$. Put a row of even indices and then a row of odd indices before this list, and another even row after it. Each row uses the indices from $1$ to $2b-1$ of its indicated parity in increasing order. Replace each added slot at index $i$ by $60$ copies with sign $`(-1)^i`$. Use one such letter for an agreeing plat letter, $59$ for a disagreeing one. The resulting **old** list has length $C=2401n+970$.

The added **reading** region goes immediately below the top caps, before this entire old list. At stage $t$ a match at current zero-based position $p$ uses first one-based slot $f=5+2p$. Every slot $j$ has resting center $`x_j=8j+4`$, $z=0$. The reading takes two idle units of $y$ across all strands. For a reading starting at height $`y_*`$ put its [local chart](triangle.md) at

```math
                      (8f+16,\ y_*+1,\ 0).
```

The four slots have offsets $-12,-4,4,12$. Two simultaneous centers differ by at least $32$ in $x$, whereas the replacement has total width $16$. Consecutive stages differ by $50$ in $y$, whereas the replacement spans only two. All the solid tori used for readings are therefore disjoint, including boundaries. Each stage has three crossing levels following the straight interval. The reverse stages use three levels apiece without readings. Include empty layers. The special case $n=1$ has one match and an empty stage. Use one level per old letter, with all inactive strands extended straight.

Each exchange uses four crossings and is undone with four more. If $`r=\binom{k}{2}`$, there are $C+8r$ literal crossings. The middle region has $C+7k$ levels including reads. Each crossing level takes $16$ units of $y$, independent of the number of simultaneous crossings. With $B$ the middle height and $W,H$ the entire width and height, the exact dimensions are

```math
\begin{aligned}
 B&=16(C+6k)+2k,\\[0pt]
 W&=8(2b+2)=16n+64,\\[0pt]
 H&=B+18=38514n+15636,\\[0pt]
 N&=16WH,\qquad m=2bB+6b.
\end{aligned}
```

Here $N$ counts unit cubes in one drawing ball of depth $`-8\le z\le8`$, and $m$ counts longitudinal chart intervals on the knot tube. Every one of the $2b$ slots costs one interval per middle unit, including up legs and all idle slots. Each of the $2b$ end caps costs three more intervals. Charging simultaneous crossings sequentially in the reading region would give the wrong area bound.

## Grid, filling and final flags

The precise [grid models](../dense-loops/grid.md#a-grid-carrying-the-exterior) apply with the above $W$ in place of their full width $8W$. Give the top cap row eight units starting at $y=1$, the middle region starting at $y=9$, then eight bottom cap units and one last idle unit. Thicken every straight lane to a transverse square of radius one. At an exchange of adjacent lanes use four steps moving over and under to depths $4,-4$, eight steps exchanging columns and four restoring depth. The square centers stay separated in $x$ or $z$ by at least eight. An end cap has two legs of length four joined by a bar of length eight, thickened by one in the page with square corners and by one in depth. The diagonal cuts across its bends give three products with square disks.

Cut each unit cube by both diagonals of the square of $y$ against the active coordinate, extended along the third direction. Use $z$ during depth changes and $x$ otherwise throughout the level. The four prisms match across adjacent cubes. Consecutive levels meet in uncut unit squares. The moving tube walls and the cap miters are in the cuts. Remove the open tube. Attach a second empty ball with the same cuts along the outside boundary. Fan each prism face and cone within each prism as in [the exterior count](../dense-loops/grid.md#turn-the-grid-into-tetrahedra), costing $72$ tetrahedra per cube before deletion and preserving the measurement grid edges.

Use the [preferred torus chart](../dense-loops/grid.md#a-preferred-boundary-chart). In the provisional chart $u$ is longitudinal with period $m$ and $v$ is the positive meridian coordinate with period one starting at the front midpoint. The front parallel has linking the oriented writhe $`\Omega`$, by rotation to the blackboard parallel. Mark one lateral unit of the physical underpass at each crossing. Give the piecewise linear function $F$ slope minus the oriented crossing sign on that unit and zero elsewhere, starting with $F(0)=0$. This uses the transported strand directions. It gives $`F(u+m)=F(u)-\Omega`$. In particular even the added canceling braid has its local signs charged. No large shear occurs in one cell.

Put $q=15$. In the [solid torus construction](../dense-loops/grid.md#fill-including-the-collars) rotate a disk of $qm$ boundary edges by $-m$ edges from top to bottom. There are $q$ equally triangulated sectors with alternating advances from the two ends of a sector chord and one central triangle per sector. Three time slabs with the product prism cuts cost $9qm$ tetrahedra. In perimeter and time coordinates $(s,h)$ the lattice periods are $(qm,0)$ and $(m,1)$. Glue to the provisional chart by

```math
          (u,v)=\left(s,\frac{s}{qm}-\frac hq+F(s)\right).
```

In the preferred basis $`(\lambda,\mu)`$ the periods are $(q,1)$ and $(1,0)$, so the meridian kills $`\mu+15\lambda`$. Over each longitudinal unit only $q$ strips of the side occur, each with bounded slope after subtracting the integral initial shift. The square or miter charts have bounded subdivision in each such unit. Intersect their lifted affine triangles with the two boundary triangulations, insert all induced rim vertices from adjacent intervals and extend the overlay by the two prism collars in the cited construction. This preserves the old meshes, costs $O(m)$ tetrahedra and has bounded stars. Take the face-poset subdivision to obtain an abstract simplicial complex. The [local replacements](triangle.md) go **last**.

For instance the following loose simultaneous bounds use the collar accounting in the cited grid and the direct charge $K$ in the local proof.

```math
\begin{aligned}
 E&=4\cdot72\cdot2048,\qquad P=16E\cdot7\cdot6q,\qquad A=270P^2+10,\\[0pt]
 K&=4\cdot160\cdot72\cdot24,\\[0pt]
 \#\text{ tetrahedra}&\le24(144N+9qm+(E+6q)mA)+Kr,\\[0pt]
 \#\text{ tetrahedra at a vertex}&\le24(16\cdot72+6q+2(E+6q)A)+K,\\[0pt]
 \#\text{ edges in each marked loop}&=3 .
\end{aligned}
```

All replacement interfaces are away from the knot torus and from the wall of the drawing ball. Each old vertex is incident to at most one replacement, even for an item involved in every stage. The only growing arithmetic in the torus overlay uses rational coordinates with $`O(\log(n+2))`$ bits and boundedly many local operations. The lists of simplices and marked cycles use $`O(n^2\log(n+2))`$ bits. The large constants are bounds on a uniform PL algorithm.

## Supplied actions in both directions

In the diagram presentations retain the top tuple and propagate on the printed letters, with geometric up labels inverse at a cap. Conversely take the tuple just below the inverse exchanges. These maps are inverse by [the exchange lemma](exchange.md), even on the trivial action. [actions.py](actions.py) uses the old down labels as input, returns all outgoing pairs on the new diagram, and recovers the input from the extended data. Its vector encoder uses the generating triple and a single relabeling. Its decoder identifies that relabeling from the triple and each bit by equality with the reference. It detects the disconnected trivial action separately.

For the simplex presentation use oriented edge transports, inverse on reversal and flat on each triangle, normalized to identity on a spanning tree rooted at one fixed front vertex. Products along paths are in travel order. Here are the details of the diagram-to-edge map, using the strip method in [unique-loops/actions.md](../unique-loops/actions.md) at `0b11c8d638ede05f612345783e455e955aa9975e`.

1. Work first in the original drawing ball exterior before the last sector replacements. Choose front paths and vertical approaches to generic nearby copies of its vertices. For an edge path sweep the vertical strip to its front projection. Intersections with the knot correspond to projected crossings where the path passes behind a diagram arc. Split the strip between consecutive crossings. An empty piece contributes identity and a once-punctured piece gives the signed based meridian of that arc, by a small circuit about the puncture. Thus the ordered product is the edge transport in these vertex coordinates. Signs can be calibrated by a transverse square, and in the present actions every meridian is its own inverse. Use the same displacement and short connector at every use of a vertex. Paths may be computed in the complement of the core, which retracts onto the exterior. The generic positions and breakpoints can be chosen in local rational charts avoiding diagram vertices and tangencies. Each local drawing pattern is bounded, and even testing every projected segment against every arc takes polynomial time.
2. In the empty ball use vertex potentials, obtained on the common sphere by integrating along a boundary tree and extended arbitrarily into the ball. On the filling torus the boundary holonomy kills its meridian by the filled action. Take the image $g$ of the time generator $(m,1)$ at a temporary boundary root. A boundary representative traverses $m$ perimeter steps and one time unit. Carry the time coordinate over the collars by projection and the attaching chart. Choose a lift of time at each vertex. For an edge let $`\ell`$ be the winding discrepancy of its lifted endpoint from the chosen lift there. The preliminary transports $`g^\ell`$ agree on based boundary holonomy with the exterior coordinates. Compare products on a boundary tree to get vertex changes fixing the temporary root and matching every boundary edge. Extend the changes inside the torus. This handles nontrivial core images.
3. In each changed ball integrate the old edge data of its unchanged boundary sphere along any boundary tree. If $`U_i`$ is the resulting potential at vertex $i$, assign $`U_i^{-1}U_j`$ to each new oriented edge $ij$. The rule agrees with every old boundary edge since the sphere is simply connected. Adjacent sectors match even in different vertex coordinates at different sites because the common disks are retained. No new interior vertices are needed. Normalize the entire output once on a rooted spanning tree.

In reverse one can integrate the same sector boundaries and use arbitrary potentials at deleted interior vertices to restore the old triangulation. More directly, read the down meridians at the initial cut $y=9$ by square paths of radius two reached from the common front basepoint. That cut is unchanged, since a replacement meeting it retains the entire boundary face there. These based paths stay in the grid after the flag subdivision. Their products recover the top tuple. It determines the action since top meridians generate by Wirtinger propagation, the filling is a quotient and the sector replacements preserve the group. Tree normalization is unique with the root coordinates fixed. Hence both composites on based actions are identities and simultaneous sheet relabeling commutes with the maps. All steps use polynomially many operations. A shared front tree can encode the auxiliary comparisons. No stem occurs in a marked cycle.
