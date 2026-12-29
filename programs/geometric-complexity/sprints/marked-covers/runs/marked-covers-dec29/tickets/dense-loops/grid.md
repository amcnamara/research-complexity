# From the windows to a bounded triangulation

**Claim.** Take the diagram and readings of [the network lemma](network.md), for $n\ge1$. There is an explicit PL triangulation of the same $1/15$ filling with $\Theta(n^2)$ tetrahedra, bounded vertex stars and $n+\binom n2$ pairwise disjoint simple marked edge loops of bounded length. All constants below are absolute. Hyperbolicity concerns the underlying closed manifold. The tetrahedra need no hyperbolic shapes.

## A grid carrying the exterior

Use coordinates $(x,y,z)$ pointing right, down the diagram, and towards the viewer. Recall $k=n+1$, $b=2k+1$, $R=4(30k+b)-1$ and $W=2b+2$. Use a rectangular ball of width $8W$, depth $-8\le z\le 8$ and height $B+18$, where

```math
             D=9\cdot254+1,\qquad
             B=16(360R+32n)+D(n+1).
```

The $2b$ strand columns have width eight each, with eight unused units at either end and centers $x_a=8a+4$ for one-based slots $a$. From top to bottom use an empty unit, eight units for caps, the $B$ units described below, eight for caps and one empty unit. Initially the strands are at $z=0$. Thicken each to the closed square of radius one in the maximum norm of the $(x,z)$ plane.

* One level of disjoint crossings uses $16$ units of $y$. The overpass moves four steps towards the viewer and the underpass four away, simultaneously. Exchange the two $x$ coordinates in eight steps. Restore both depths in four steps. Interpolate linearly in each step, translating the entire square. Move the right strand over for a positive letter. The projected arcs have one transverse crossing in the middle. All other strands stay straight. During depth changes the centers are separated in $x$ by at least eight. During lateral motion the two strands have depth difference eight, and different matches stay at least eight apart horizontally.
* Each of the $n+1$ reading levels uses $D$ units with every strand straight. This includes any empty matching.
* At a top cap, use local $0\le y\le8$ with the ports on $y=8$. For centers $c,c+8$ draw the two legs to $y=4$ and the horizontal segment between them. In the page thicken the legs and crossbar by one with square corners, then take the product with $[-1,1]$ in depth. More explicitly use the rectangle $[c-1,c+9]\times[3,5]$ together with the two leg strips of half-width one on $4\le y\le8$. Cut at each turn by the miter from the outside corner to the inside corner, joining $(c-1,3)$ to $(c+1,5)$ and $(c+9,3)$ to $(c+7,5)$ respectively, extended through the depth of the tube. Reflect for bottom caps.

The miter cuts give three disk products per cap. For instance straighten the planar trapezoid of each piece to a rectangle by mapping two triangles affinely, matching the transverse coordinate on the cuts, then take the depth product. One can split at the central line first to preserve the core. The pieces fit the straight port squares. All tubes lie inside the ball, separated except at their prescribed ends. They form one regular neighborhood of the knot, with no global identification across the outer box.

## A word as a simple polygon

Work inside each width-four or width-eight window in **strand units**, resetting $x=0$ to its left edge and $y=0$ to the start of the reading level. A local port $j$ has center $c=8j-4$. Use $F=(1,5)$ and $F'=(1,6)$ in $(x,z)$ coordinates. For each letter take the following nine planar segments.

1. Go from $F$ through $(c,5)$ to $(c,2)$.
2. Follow the square of radius two about $(c,0)$, from the top midpoint via all four corners and back to that midpoint, going left first for a positive geometric meridian and right first for its inverse. The $(x,z)$ orientation is positive for downward travel.
3. Retrace the two approach segments.

The sign for the **first** port of each four-strand block is reversed when extracting $X$. Spell the literal local word, reversing the order and every sign for an inverse. The square avoids the tube and other ports. The front path is in $z\ge2$.

For word length $L$, put planar segment $h$ at height $y=h$ for $1\le h\le9L$, joining consecutive segments by one edge in $y$. Close at the two ends using the unit stems $FF'$ and the line above $F'$ between heights $1$ and $9L$. The intervening height edges have disjoint interiors and each plane has only one straight segment of the word. The closing line avoids the entire projection of the word, with the stems meeting it only at the intended ends. Thus the polygon is embedded, even for repeated or inverse letters. All vertices are in the open window and $9L\lt D$. Distinct windows give disjoint polygons. Projection in this straight product of a punctured rectangle and an interval is a homotopy equivalence. The projected closing detour cancels, so the polygon represents the required free loop.

Here $c\le60$, so one letter uses at most $2(59+3)+16=140$ planar unit edges. Including the two sets of $9L-1$ height edges and the two stems gives at most $158L$ grid edges. This charges even the return journeys. No path to a remote common point is printed or needed.

More precisely a letter at local port $j$ costs $2(c+2)+16+18=16j+30$ edges, distributing the height and stem costs equally. The singleton uses ports $(1,2,4)$ with absolute multiplicities $(6,5,5)$. The extra inverse word for a pair uses $(1,5,6,8)$ with multiplicities $(46,93,51,48)$. Thus the grid lengths are exactly $1056$ and $27412$.

## Turn the grid into tetrahedra

At each integer step in $y$ choose one active coordinate across the **whole** level, $z$ during a depth change and $x$ otherwise. On every unit cube cut the active coordinate versus $y$ square by **both** diagonals, extended parallel to the remaining coordinate. This gives four triangular prisms. Identical cuts match within a step, and both ends of every step retain whole unit squares. Each moving side of a tube lies either on a grid plane or on one of these diagonal cuts. The miter cuts are included in the cap levels. Hence the tube is a subcomplex, including all its transverse rims. Its lateral lines through the square corners and side midpoints are also unions of edges. Delete the tube interior.

Double the outer ball by a second, empty copy with identical grid and cuts, matching just the outer boundary. This is the exterior in $S^3$. On both sides fan each polygonal face to its own center, then cone each prism boundary to a separate interior point. This retains the original unit edges. The costs are

```math
\begin{aligned}
 N&=8W\cdot16\cdot(B+18) &&\text{cubes per ball},\\[0pt]
 2\cdot3+3\cdot4&=18 &&\text{tetrahedra per prism},\\[0pt]
 2\cdot4\cdot18N&=144N &&\text{tetrahedra at most for the exterior}.
\end{aligned}
```

At most sixteen cubes before cutting can meet a point in the double. The star bound here is $16\cdot72$ tetrahedra. In particular no cone goes from all outer faces to one vertex.

## A preferred boundary chart

For this section $m$ counts longitudinal intervals. It is independent of any meridian image. Follow the oriented knot, giving one interval to each strand step in the $B$ middle levels and three to each cap. Thus

```math
                   m=2bB+6b.
```

Use $u$ modulo $m$ in this direction and $v$ modulo one around the disk boundary, starting at its front midpoint and increasing by $1/8$ per half-side in the positive meridian direction. This gives an explicit provisional torus chart. On straight and translating squares interpolate affinely. On a cap use the three trapezoids above, cutting at the centerline, with the transverse endpoints matched in order around each bend. Each lateral half-side sweeps a rectangle or planar trapezoid. Map it from a rectangle by cutting both along corresponding diagonals and mapping the triangles affinely. This needs at most sixteen chart triangles per longitudinal interval and agrees at the rims. The lines $v=0$ and $u$ integral are mesh lines. The same front midpoint convention works on returns, with the meridian direction reversed.

The section $v=0$ is the front push-off. Its linking with the knot is the oriented diagram writhe $\Omega$. Indeed shrink it and round corners in tiny regular neighborhoods. The front vector and an in-page transverse vector obtained by rotating the projected tangent are independent modulo the tangent, since the projected tangent never vanishes on the rounded arcs. Interpolate to this blackboard direction. A small blackboard parallel gives two mixed crossings of the original sign at each crossing and none elsewhere. Half the signed sum gives the asserted linking.

Give one underpass step per crossing its oriented sign $\epsilon$, and all other steps zero. For example take the first lateral step of the underpass in diagram order. In the convention of the source $\epsilon$ is the letter sign times the two strand directions, with down positive. Let $f(0)=0$ and give $f$ derivative $-\epsilon$ on that unit of oriented travel. Then $f$ is integral at every cut and $f(u+m)=f(u)-\Omega$. Preferred coordinates map to the provisional chart by $(u,v)\mapsto(u,v+f(u))$. The preferred section is $\lambda=\lambda_0-\Omega\mu$, where $\lambda_0$ is the provisional section. The slope has provisional coordinates $15\lambda_0+(1-15\Omega)\mu$, with homology class $[\mu]$ in the exterior. A single large shear on one interval could defeat the local cost bound.

## Fill, including the collars

Use the [rotating disk construction](../hyperbolic-loops/cap.md) at revision `b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1` with $q=15$. Here are the data and the subdivision charges for this grid.

Take a regular disk polygon of $qm$ sides in identical sectors of $m$ edges. In each sector join its two endpoints to the center and to each other. Triangulate the remaining sector polygon by advancing one endpoint of its chord at a time, alternating the two ends, using the triangle on the old chord and the advanced point. Stop at a single edge. Each sector has $m$ triangles. A boundary vertex is new at most once per incident sector and retained for at most two steps there. Including the central triangles the valence in triangles is at most $\max(q,8)=q$.

Let $s$ count boundary edges and $h$ be time. Identify the top disk of the cylinder with the bottom by rotation $s\mapsto s-m$. The result is a solid torus as the rotation is isotopic to the identity. Use three time slabs, and split each triangle prism into three tetrahedra by one ordering of disk vertices. Adjacent prisms have matching diagonals. At the time gluing only entire disk triangulations must agree, which they do by the repeated sector pattern. The three time levels keep simplex closures embedded. This gives $9qm$ tetrahedra and at most $6q$ at a vertex.

The side has lattice generators $(qm,0)$ and $(m,1)$. Glue to the exterior in the provisional chart by

```math
                (u,v)=\left(s,\frac{s}{qm}-\frac hq+f(s)\right).
```

In the preferred chart the images of the two generators are $(qm,1)$ and $(m,0)$. Their determinant in the $(\lambda,\mu)$ basis is $-1$, with the first image the required meridian $\mu+q\lambda$. The generator $(m,1)$ uses exactly the chosen sign of the rotation.

For a coarse numerical bound set

```math
 E=4\cdot72\cdot2048,\qquad
 P=16E\cdot 7\cdot6q,\qquad C=27P^2,\qquad A=10C+10 .
```

1. The old exterior torus has at most $E$ triangles per interval. A cap lies inside $16\cdot8\cdot16=2048$ cubes, and any single moving step needs fewer. Charge each boundary triangle to a tetrahedron on the exterior side. For the cap the one-unit space beyond the outside of the tube is inside the same cap box. A moving square likewise has room in its one or two columns. A face has at most four choices per tetrahedron. Rims respect chart intervals.
2. Over $r\le u\le r+1$ use $s=u+jm$ for $0\le j\lt q$. Before wrapping, these give $6q$ side triangles, projected affinely since $f$ is linear there. After subtracting the integer $f(r)$ their transverse coordinates lie in $[-1-1/q,2]$. It suffices to try translations by integers from $-3$ to $3$ to intersect $0\le v\le1$. The last rim at $m$ advances the strip index by one, compatible with the torus periods.
3. In this chart rectangle intersect one chart triangle, the affine preimage in that triangle of an old exterior triangle on its patch, and one lifted side triangle. Each positive-area intersection is convex, with at most nine corners. There are at most $P$ polygons. Include endpoints of overlapping edges and all vertices lying on a neighboring edge. For rim agreement use the union from both sides. Equivalently take the corners of the closed two-dimensional pieces, identifying periodic sides and keeping all induced cuts. The three intervals consisting of the present and its two neighbors have at most $27P$ such corners. A polygon lifts inside a chart triangle of transverse width $1/8$, so a point on the meridian seam contributes only once to that polygon. Fan each polygon to an interior point. This costs at most $C$ triangles per interval. All original triangle boundaries are respected, even for coincidences.
4. Insert two product collars, one on each torus, meeting at that subdivision. For each old triangle take a prism with the old triangle on the bottom and its computed refinement on top. A prism is parameterized over its original flat triangle, using the overlay pulled back by the piecewise affine maps. Each side rectangle has at most $3C$ edges along its refined rim and three others. Fan the sides compatibly and cone the resulting prism boundary to an interior point. This uses at most $1+C+3(3C+3)=A$ tetrahedra per prism, with at most $(E+6q)m$ prisms. No changes propagate to the old meshes. The resulting gluing differs from the indicated map only by inserting collars.

## Totals and sharpness in order

The only identifications are matching external faces of the two balls, matching disk ends on separate levels, and matching embedded collar surfaces. Every simplex closure is embedded. Take the face-poset subdivision of this regular gluing to ensure an abstract simplicial complex even if distinct simplices previously had the same vertex set. Each tetrahedron contributes $24$ tetrahedra and each marked edge becomes two. The following simultaneous bounds result.

```math
\begin{aligned}
 \#\text{ tetrahedra} &\le 24\big(144N+9qm+(E+6q)mA\big),\\[0pt]
 \#\text{ tetrahedra per vertex} &\le 24\big(16\cdot72+6q+2(E+6q)A\big),\\[0pt]
 \text{edges per mark} &= 2112\ \text{for a singleton or }54824\ \text{for a pair}.
\end{aligned}
```

For the middle bound any point of the collars belongs to prisms over at most two consecutive intervals. At a new vertex of the final subdivision charge the old tetrahedra incident to its old face to any one vertex of that face. The marks were away from the torus and each other throughout. This also bounds all lower-dimensional incidences. Both $N$ and $m$ are $O(n^2)$. Conversely disjoint simple loops in an abstract simplicial triangulation require at least $3(n+\binom n2)$ distinct vertices. Every vertex belongs to a tetrahedron, so at least $3(n+\binom n2)/4$ tetrahedra are necessary, even without a star bound.

The procedure is literal and polynomial in unary $n$. Grid primitives are integral, with rational face centers. The abstract disk only needs cyclic indices. Torus intersections use a bounded number of rational operations per local feature on $O(\log(n+2))$-bit data, subtracting integer translations first. Use vertex averages for interior fans and index orders to break choices. The face, incidence and mark lists require $O(n^2\log(n+2))$ bits, even with explicit vertex names. These loose constants describe a construction and are unsuitable for estimating practical mesh sizes.
