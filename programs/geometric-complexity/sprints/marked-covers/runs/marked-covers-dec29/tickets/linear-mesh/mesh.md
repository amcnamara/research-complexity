# A bounded triangulation of the actual plat filling

**Claim.** Take the one-component oriented diagram with $C$ literal crossings and $b$ consecutive pairs of caps at either end from [the three-row construction](../linear-diagram/proof.md), revision `912c873f5e6557afeb3eaea8ba533cd498e55231`. Set

```math
d=2C+2b,\qquad m=5d,\qquad F_*=37C+70b .
```

There is a deterministic polynomial printer of an abstract simplicial triangulation of **that diagram's** preferred $1/15$ filling. For writhe $w$ the bounds are

```math
\begin{aligned}
\#\text{tetrahedra}&\le 232F_*+64m+192(15+|w|),\qquad |w|\le C,\\[0pt]
\#\text{tetrahedra at any vertex}&\le1552 .
\end{aligned}
```

All crossing and cap ends have simultaneous disjoint four-edge meridians, with explicit viewing-side paths from a common point. Reports at idle positions can reuse the same path and loop along a strand. The triangulation, loops and paths are chosen before seeing any marks or actions. The based dictionary is described separately. Hyperbolicity and integral homology follow from the pinned filling result. No new knot, degree-one substitute, or assumption on the shapes of the tetrahedra is involved.

## 1. Spend the projection size

Give each crossing a square tile of three by three unit squares. Identify the upper left, upper right, lower right and lower left ports with the north, east, south and west sides, respectively. The passage from north to south and that from east to west cross in the center square. A positive letter raises the latter. Give each of the $2b$ caps the same tile with just one passage from north to south, using the two opposite sides for its two ends. These are abstract charts in the oriented projection surface. Bending a cap back into a U in the drawing makes no change in the cyclic order. Use one edge of the projection graph per interval between consecutive tile ends, including a lane going all the way from one cap to the other. There are $d$ such edges by counting half-edges. A scan maintaining the last end at each position finds them without creating a vertex at every height in every lane.

Join the sides for each such edge by a strip of width three squares and length two squares, with a fresh middle row of vertices. Match entire sides in the untwisted sense given by the plane orientation. For travel along a strip, read the exit side of the old tile in reverse clockwise order and the entry side of the new tile in clockwise order. At a tile corner the two attaching sides can share that corner. Their interiors are disjoint. The local link there is an interval consisting of the tile sector and at most two strip sectors. Rounding those corners gives exactly a regular neighborhood of the plane graph. In particular this surface embeds in the projection sphere with the original rotation system. Its complementary regions are disks since the graph is connected. The boundary cycles of the neighborhood are simple even if a face walk of the original graph revisits a vertex. The fresh middle rows and disjoint tile grids give distinct edges and at least three edges per cycle. No strip joins two sides of the same tile in a literal plat.

The sum of the cycle lengths is $4d+12b$ from the two long sides of each strip and the two unused sides of each cap. On an $r$-cycle put a new inner $r$-cycle with a ring of $r$ quadrilaterals between. Triangulate the inner polygon from an initial edge by moving the two endpoints alternately inwards along the remaining boundary. Take a triangle at each step until one edge remains. Each vertex is introduced at most once and stays for at most two more triangles. Fill every cycle this way, then remove the open interior of one inner triangle. Any such choice works. This gives a disk $D$ with at most

```math
9(C+2b)+6d+2(4d+12b)=F_*
```

triangles and squares in all. A vertex is incident to at most six cells, since the original grids give at most four, a ring adds at most two, and each new vertex has two ring cells and at most three triangles. The fresh ring prevents chords duplicating old edges. Individual cells have embedded closures and intersections are common faces or empty. The deleted triangle is away from all passages. Thus even the outside face of an arbitrarily long twist has bounded local costs. The disk is a combinatorial surface with unit charts on the tiles and strips. No small straight-line grid realization in the plane is required.

## 2. A square tube and its exact grid

Work in $`D\times[0,5]`$ with height $z$ increasing toward the viewer. Take the center unit of the width in each passage and strip. Over that band the tube fills the interval $[h,h+1]$. In a crossing tile take $h=3$ on the overpass and $h=1$ on the underpass. Use $h=2$ through a cap. On a strip interpolate linearly from the old height to $2$ on its middle row and then to the new height. At the only overlap in projection, the two boxes are disjoint in height. A passage continues exactly at its prescribed end and is separated from unrelated ones. The knot runs through the centers. In particular the lifted crossing has the correct overpass. These are disk products glued in the same cyclic order as the physical oriented knot, lying in the ball interior. Their union is a regular solid torus neighborhood, and its exterior has the specified diagram. Doubling the ball with a second empty ball gives $`S^3`$ with this knot.

Follow the knot, taking three intervals per tile passage and two per strip, giving $m$ in all. At each transverse rim read the two page endpoints $a,b'$ in the order determined by positive entry into the next square, clockwise on that square's boundary. For downward travel this runs from left to right. The four corners in **positive meridian** order are

```math
 (a,h+1),\quad(a,h),\quad(b',h),\quad(b',h+1).
```

The transverse page coordinate in this order followed by the viewing coordinate is the positive normal frame for the direction of travel. In particular the ordinary positive meridian has the inverse geometric label on an upward strand. Use these as rows $0,1,2,3$ on each rim. The four lateral squares or parallelograms of every interval receive negative diagonals in (travel, row) coordinates. In a square with lower corner $(i,j)$ this joins $(i+1,j)$ to $(i,j+1)$, with indices periodic. Call the resulting boundary $`T_m`$.

Row zero is the provisional parallel $`\lambda_0`$. Slide the corner to the middle of the front edge in every cross-section. This is the viewing-direction push-off of the centerline up to shrinking inside the tube. After smoothing the projected bends locally the viewing vector and the page normal to the projected tangent are independent modulo the space tangent. Interpolation identifies the framing with the blackboard framing. Two mixed crossings of the original oriented sign occur in a small blackboard parallel at each original crossing. Thus $`[\lambda_0]=w[\mu]`$ in the exterior. Here $w$ sums the geometric letter sign times the two travel signs relative to downward passage. This is the front framing calculation in [the earlier grid](../dense-loops/grid.md#a-preferred-boundary-chart) at `c13948c29b0d1253ae4b1a00a89fd039ba927af6`. The preferred class is $`\lambda=\lambda_0-w\mu`$.

## 3. Triangulate each height gap

Use the following relative rules. In each triangle or square of $D$ the closed gaps between the bands and the end heights are convex polyhedra with affine bottom and top. There are at most three gaps. A band occupies a whole base square in its tile or strip. Each gap has positive thickness.

* On a common vertical panel over a base edge, mark the lower and upper levels of all incident bands on **either** side. A band across a transverse seam is common to the two sides. Its open panel is inside the tube and omitted. A band present on only one side leaves a longitudinal tube wall with the prescribed two triangles. The only panel with two different band heights is at a central crossing, with disjoint intervals $[1,2]$ and $[3,4]$. In particular no other level splits a wall.
* In the free parts of that panel, keep every integer height on the two vertical end lines. Fan each remaining polygon from its own interior point. All level endpoints are integral and wall vertical edges have unit length. This agrees at panel boundaries, including when the panels have different cuts. There are at most three free polygons, each of at most twelve sides, and at most two walls. Thus at most $40$ triangles suffice over a base edge.
* Over an entire base cell fan the front and back faces to private face centers. At each band the lower and upper faces are tube walls, with the previously specified diagonals. These horizontal or sloping faces use at most $`2\cdot4+4\cdot2=16`$ triangles in all. Cone the triangulated boundary **of each individual gap** to a fresh interior point. The cost per base cell, summed over gaps, is at most $`4\cdot40+16=176`$ tetrahedra.
* For the empty ball take the same disk product with no bands. Use the same front and back fans, integer cuts at the column vertices and one fan per vertical panel. Cone each cell product separately. This costs at most $`4\cdot12+8=56`$ tetrahedra per base cell. Both copies agree on their entire common sphere. In particular the three side panels over $`\partial D`$ are free of bands.

The resulting exterior is simplicial. Within each cell the triangulated panels agree on their edge subdivisions and each gap cone has a private apex. Across cells the common panels and columns are the only intersections. For a direct check on vertex names, the edges before the fans are vertical unit segments or projected base edges with specified endpoint heights. Two distinct such edges cannot share the same two vertices. The added tube diagonals have both ends on the tube and occur solely on its square grid. They are distinct from the old edges. All other new edges through a private center occur just in its fan or cone. In the empty copy every simplex whose vertices all lie on the outside sphere belongs to that sphere. Indeed interior panel and cell centers are private, vertical edges have unit length, and the only edges projecting across a base edge without a center are on the two end disks. This full-boundary property prevents duplicate interior simplices when doubling. A vertex on the doubled exterior is incident to at most $6(176+56)$ tetrahedra, charging the incident base cells in both copies.

## 4. Attach the preferred slope

Apply [the solid torus attachment lemma](../uniform-slope/collar.md) at `a816fc0eefde3144e9b0653c666e830f547497c4` with $`m=5d\gt4`$, $q=15$, $k=w$. Its hypothesis is exactly the cyclic grid of width $m$ with **four** meridional steps, negative diagonals and ordered periods $`(\lambda_0,\mu)`$. The overlay is the identity on all $8m$ triangles. There is no preliminary writhe shear. The cap first reduces width through fresh levels, then stacks the signed shear blocks and closes with the swapped core. Its meridian and parallel have outer columns

```math
\begin{pmatrix}15&1\\1-15w&-w\end{pmatrix}.
```

The determinant is $-1$, and the columns are $`\mu+15\lambda`$ and $`\lambda`$. Its cost is at most $`64m+192(15+|w|)`$ tetrahedra, adding at most $160$ to a star.

Here even the [literal cap](../uniform-slope/cap.py) at `df16f06d36575118e9a11cff920f87a93055e678` can be used without a final subdivision. Each annular layer has a cyclic grid of at least four blocks in either direction. Two blocks in a layer meet in at most a common face or edge or vertex, with the same triangulation. This follows also for unequal runs because runs are identical across rows. The shear markings are simplicial bijections. In a layer, every simplex with all its vertices on one end lies in that end grid. In particular the side fans from the coarse end include only consecutive pairs of fine vertices. Distinct layers have fresh vertices except at the matched grid. The four core cubes meet cyclically along entire disks. The additional disk diagonals there join opposite meridian vertices, absent in the side grid and absent in the last layer. The core centers are private. Since there is a genuine first layer, the outer grid is full in the whole cap, preventing any additional identifications with the exterior. This proves simpliciality and the claimed counts simultaneously.

All choices can use the first available index in the construction order. Face cycles are found by walking exposed edges. Fans and gap centers may use averages of corners in local charts. The output tetrahedron list uses $`O((C+b)\log(2+C+b))`$ bits. Every cap and crossing end has its own rim. Its front corner is reached from the front disk by descending one column of at most four unit edges. A spanning tree of the front disk supplies the common initial paths. The rims remain embedded after filling. Long runs share no vertex of their distinct end rims, and no unoccupied height of a lane is charged a new strip.
