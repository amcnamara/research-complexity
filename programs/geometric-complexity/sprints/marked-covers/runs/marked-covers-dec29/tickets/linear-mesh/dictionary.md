# Based paths, words and given actions

Use the [actual mesh](mesh.md) at `646de097f80dca3a5f8c02b9c7e16bf813d93236`. This comparison is between two presentations of the **same filled manifold**. No exponent assumption is needed here. The [framed-period comparison](../framed-period/period.md) at `2b29420068b3e31b2ef0ba2055c2c34a4cb19919` is the separate step from the old plat to the three-row one.

## From ports to edge words

Place the common point on the front disk. Use its spanning tree for all initial paths. For a crossing or cap end, descend at the projected first corner of its rim to the front of the tube, follow the four edges in positive meridian order, then reverse the approach. This gives the ordinary meridian. Invert the loop for a geometric downward label on a strand traveling up. These are the common viewing-side Wirtinger paths since the vertical approach to the front of each exposed rim meets no intervening band. Moving along the front of a crossing-free strip preserves the based label. At the two ends of a cap this identifies the ordinary labels and makes the geometric labels inverse.

For each position record the successive lane intervals from one event to the next. Consecutive cuts are numbered by the count of crossings already passed. A position's interval after crossing $i$ and before crossing $j$, with crossings numbered from zero, has inclusive cut range $[i+1,j]$. At the top use lower endpoint zero, at the bottom upper endpoint $C$. Thus every cut including every original slot boundary supplied by the diagram printer can be read in every position. Take the incident rim for an active letter or cap and use the upper end of the interval for an idle reading. Either end gives the same based geometric word in the group. Adjacent active uses have both physical rims available even if they name the same cut.

There are $d$ intervals and $2d$ active ends. Storing parent pointers, lane intervals and rim identifiers takes $O(C+b)$ indices. Each explicit stem length is $O(C+b)$ and the local loop length is four. All active stems can also be expanded in quadratic space. Listing every position separately at every cut can take quadratically many entries before expanding the stems. There is no disjointness demand among paths, nor a separate embedded loop for every idle occurrence. For example a long word on few active indices at large width could have order $bC$ such occurrences. Pairwise disjoint loops for all of them would already cost order $bC$ vertices.

## From edge words back to the diagram

Use products in travel order. Choose an approach $`b_x`$ from the common point to every vertex $x$, constant at the basepoint. Label a directed edge $e=xy$ by the based word for $`b_x e b_y^{-1}`$. Reversal inverts, products telescope and every triangle product is the identity. We give explicit labels of polynomial length on a Wirtinger alphabet, including when the filling acts nontrivially on the attached core.

**Grid skeleton in the drilled ball.** For a vertex over a page grid point use its front path and vertical descent. Such a column misses every core, since the strands run through widths at the midpoint. It may lie on the boundary of the neighborhood. Compute in the complement of the core, which retracts onto the exterior fixing it. On a vertical unit edge the word is empty. For a polygon perimeter edge projecting across a page edge, sweep that edge to the front, using the vertical approaches at both ends. At most one core meets the sweep. A meeting occurs exactly when the starting edge projects across a transverse rim and lies below that rim’s centerline. The two endpoint heights are then at most the rim floor. An edge at or above the rim ceiling crosses nothing. The panel cuts exclude intermediate cases. In particular a longitudinal edge below a transverse overpass must count the overpass.

With no meeting the based word is trivial. Otherwise the sweep rectangle, punctured once, reads the local meridian based straight from the front. Its sign is positive for passage along the transverse edge from the first page endpoint to the second in the rim convention of the mesh proof. This traverses the back edge of the positive meridian. Reverse passage gives the inverse. Read the ordinary label at that rim, using the incoming port before the center square and the outgoing port after it. At a crossing this keeps the two underpass labels distinct. For instance on a positive crossing the geometric downward underpass travels below the right strand, with transport $y$. Its new label is $`y^{-1}xy`$ as required. This argument also gives the inverse transport on upward travel.

**Added edges.** Inside each face or gap, use a path from a chosen perimeter vertex for any private center, with the same face choice in both adjacent gaps. A diagonal can be replaced by a boundary path. More generally integrate the perimeter words along a tree on the boundary skeleton of the gap, giving each center its anchor potential. Use potential differences for every edge of the cone. These words represent the required based classes because each face and gap is a disk or ball. A gap has bounded size. Different choices on a shared edge give equal elements by the based-path construction.

**Empty ball.** Take the paths already fixed on its boundary sphere. Integrate the spherical edge labels from the root to all boundary vertices along a tree. Denote those products by $`B_x`$. For interior vertices take $`B_x=1`$, choosing any approach inside the empty ball. The transport from $x$ to $y$ there is $`B_x^{-1} B_y`$ because the ball is simply connected. This accounts for edges on the back of the diagram without extending any strand across the second ball.

## Winding and basing in the filling

Take root $r$ at row zero, column zero on the provisional grid. Write $H$ for the based word obtained via $`b_r`$ by following row zero once, then following the positive meridian $-w$ times. This represents $`\lambda`$. Its length in port letters is $`O(m+|w|)`$. The grid outer basis is $`(\lambda_0,\mu)`$. In the solid torus the winding homomorphism taking the preferred parallel to $1$ has row

```math
(A,B)=(1-15w,-15).
```

It kills the meridian column $(15,1-15w)$ and takes $(1,-w)$ to one. We need a cocycle on every cap edge, including mixed-level edges.

* In a coarsening block of widths $a,a'$ use the integer potential $`\lfloor A i/a + B j/4\rfloor`$ on outer vertices and $`\lfloor A i'/a' + B j/4\rfloor`$ on inner vertices. Use grid indices in the local lift through the block, allowing an endpoint at the period. In the shear layers the widths are four. If the two markings from abstract grid to physical square grid are $`S_o,S_i`$, use physical grid indices and the row $`(A,B)S_o^{-1}`$ at both ends. Pass the row $`(A,B)S_o^{-1} S_i`$ to the next layer. These are precisely the markings in [the signed collar](../uniform-slope/collar.md) at `a816fc0eefde3144e9b0653c666e830f547497c4`.
* The row becomes $(1,-15)$ after the $`L^{-w}`$ blocks and $(1,0)$ after the $`U^{15}`$ blocks. On core slab $i$ to $i+1$ use $`\lfloor i/4\rfloor`$ and $`\lfloor(i+1)/4\rfloor`$ on the respective disks. Use zero potential at each private block center.
* On an edge take terminal minus initial potential, called $z(e)$. Shared lifts differ by period translations, adding a common integer to the two endpoint potentials. On end grids a change to physical coordinates takes a lifted grid triangle to a lifted grid triangle up to one common translation. Thus the differences agree there as well. They sum to zero on each triangle. The core circle has value one, so $z$ measures winding on **closed** paths by the fundamental group of the solid torus. During the entire computation both row entries and all local potentials are $`O(1+|w|)`$.

For a boundary vertex $x$ let $`P_x`$ follow the grid from $r$ to $x$ by increasing column then row without wrapping. Put $`s_x=z(P_x)`$ and $`D_x=b_r P_x b_x^{-1}`$. Compute the latter by multiplying the exterior labels on $`P_x`$. For an interior cap vertex take a path $`P_x`$ from $r$ of winding sum zero. Starting with a tree path, prepend the opposite number of preferred parallels, possible since $`z(\lambda)=1`$. Set $`b_x=b_r P_x`$, $`s_x=0`$, $`D_x=1`$. Then use the cap-edge word

```math
D_x^{-1} H^{s_x+z(e)-s_y} D_y .
```

Indeed the loop $`P_x e P_y^{-1}`$ is a power of the preferred parallel in the solid torus, with exponent given by its winding. The two end corrections restore the exterior basings. This proves agreement even on common boundary edges, where the exponent alone would miss those basings.

## Complexity and inverse

Set $N=1+C+b$. Each grid letter can use an end port, a Wirtinger generator with sign, even at an internal cut. Exterior cone words have bounded length and empty-ball labels have length $O(N)$. The paths for $`D_x`$ use $O(N)$ letters and $`s_x`$ on the boundary is the unwrapped endpoint floor, of magnitude $O(N)$. Thus the cap words above use $`O(N^2)`$ letters per edge even when expanded. Based edge walks can be translated by concatenation. For a fixed rooted maximal tree, let $`Q_x`$ be the raw product to $x$ on that tree. Replacing each raw $e=xy$ label $`g_e`$ by $`Q_xg_eQ_y^{-1}`$ makes tree edges trivial at cost at most one further factor $O(N)$ in literal length. The basepoint gauge is fixed.

This procedure gives the representation on the triangulation from any supplied action on the filled diagram. In reverse, multiply edge transports along the based meridians above. The two word maps are induced by identity on the based filled space, since each represents the indicated actual paths. They are inverse on based homomorphisms, in tree normalization on the mesh side. All rules commute with relabelings, preserve images and hence transitivity, and evaluate simultaneous based marks with the same basing paths. Computation is polynomial in the diagram, supplied words and group operations, including for explicit permutations with linear cost per product in array entries. No search for a homomorphism is involved.
