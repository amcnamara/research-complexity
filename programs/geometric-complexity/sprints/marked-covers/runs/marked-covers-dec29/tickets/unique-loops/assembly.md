# A bounded mesh and its hyperbolic replacement

Use the hypotheses and notation of [the contour proof](contour.md). Write $`\delta_v`$ for degree in $G$. All size constants here may depend on $D,L$. For the grid and slope we use [dense-loops/grid.md](../dense-loops/grid.md) and [hyperbolic-loops/cap.md](../hyperbolic-loops/cap.md) at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2`. We specify the changes needed for the contour, in particular the long seam and the move from an empty outside ball to the routing piece $W$.

## Time around the collar

Use $`0\le x\le40`$ across the collar and $`-8\le z\le8`$ in depth. Put strand centers at $x=4,12,20,28,36$ with resting depth zero. Use the following period in the $y$ direction.

```math
\begin{aligned}
 c&=\max(1,4s-4),\qquad t_v=20(1+\delta_v),\\[0pt]
 P&=4c+160+\sum_{v\in V(G)} (354+t_v).
\end{aligned}
```

Indeed there are $2s-2$ band sides and as many corners for $`s\gt1`$. For the isolated disk count one corner. Give each piece four idle units, two on either side of its contents. In the distinguished root corner place the seed, then the seam $`y=0\bmod P`$, then the root window if applicable. A corner with a window adds in order one idle unit, an eight-unit top cap, $`t_v`$ straight reading units, $`21\cdot16`$ crossing units, an eight-unit bottom cap and one idle unit. The seed alone adds $`10\cdot16`$ crossing units. Thus every corner has bounded length and there is no long seam identification besides the prescribed circle coordinate.

Use square tubes of radius one in $(x,z)$ on down and up legs. At each crossing spend four steps separating depths to $4,-4$ for over and under, eight steps exchanging adjacent columns, and four restoring depths. Use unit translations interpolated linearly. All other centers stay fixed. The active tubes are separated in $x$ or $z$ by center distance eight, and stay at least that far in $x$ from inactive neighbors. At a top cap join the two centers $28,36$ at level four by a horizontal bar, with legs from level four to eight. Use the page strip of radius one with square corners times $[-1,1]$ in depth. Split at each bend by the diagonal from outer to inner corner. This gives three disk products joined on miter cuts. Reflect for the bottom. These are exactly the local grid models in [the grid proof](../dense-loops/grid.md#a-grid-carrying-the-exterior). The seam has three aligned square ports. No extra tube follows the boundary of $`F_0`$.

## Literal disjoint paths

Give the singleton and the $`\delta_v`$ incidences separate twenty-unit intervals at the vertex, in index order. Within each use levels starting at one. In $(x,z)$ let $f=(24,5)$ and $f'=(24,6)$. For a letter at center $b$, use nine planar segments.

* Approach from $f$ via $(b,5)$ to $(b,2)$.
* Traverse the square of radius two about $(b,0)$ from that midpoint through all four corners back to the midpoint. Go left first for the positive meridian, right first for its inverse.
* Reverse the approach.

Here $b=28$ for $`m_v`$ and $b=20$ for $`r_v`$. Both lanes point down. For a word of length $k$ place segment $j$ in its own plane $y=j$, for $`1\le j\le9k`$, with unit $y$ steps between consecutive segments. Use the following ends.

| Reading | Word | Extra path | Unit edges inside the ball |
|---|---|---|---|
| Vertex | $`m_v r_v^{-1}`$ | Unit stems to $f'$ and a return there from level $18$ to $1$ | $60+17+2+17=96$ |
| First edge end | $`m_v`$ | Stems at $x=24$ from depth eight to five and back at levels $1,9$ | $30+8+6=44$ |
| Second edge end | $`m_w^{-1}`$ | Same stems at $w$ | $44$ |

One letter costs $2(4+3)+16=30$ planar steps. All these paths avoid the tubes, since the square is at distance two in the maximum norm from its center, the nearest other center is eight away and all approaches have depth at least two. Each level has just one straight segment. The connecting steps meet only their intended ends, and the closing line and stems stay above the planar drawing except at their attachments. Thus all paths are simple. They are disjoint between readings and meet the outside boundary only at edge ports. Forgetting the level in this product of a punctured rectangle and an interval recovers exactly the stated meridian words, using the front paths in [the basing argument](contour.md#common-frames-at-the-short-marks). Each edge uses the two distinct arcs of $W$ through its direct cylinder. In particular the cost before fixed subdivisions is $88$ internal steps plus two bounded arcs regardless of distance along $T$.

## Triangulating all the interfaces

Use the grid on the collar only. Its $`40\cdot16P`$ unit cubes have four prisms each by cutting the square of $y$ against the active coordinate along both diagonals, taking $z$ active during depth change and $x$ otherwise. Cut the whole level uniformly. Consecutive levels match on whole squares, including at $y=0$. This contains every tube wall and cap miter in the cuts. Delete the open tube, fan faces and cone within each prism, costing at most $18$ tetrahedra per prism before any seam refinements. All mark segments are unions of original grid edges.

There are three other interfaces to check.

1. The inside of the collar touches $`F_0\times[-8,8]`$. Use one disk block per vertex and one rectangle block per tree edge, split over the prescribed attachment arcs with disjoint end cuts. Each has bounded boundary data, including the cut patterns on $x=0$. One can take polygonal disks with the corner arcs subdivided according to the collar, at least three sides even for $s=1$. Triangulate the core blocks relative to their faces. At an attachment the extended end disk across the two side collars may be treated as a rectangular strip added at either end of the original attaching disk. Distinct attachments have disjoint closures.
2. The outside sphere has a bounded pattern per punctured sphere and per annulus, including both the front and back faces of the disks and bands. Match its rims first to those of $W$, then match the surfaces with their ordered ports as in [local-loops, §4](../local-loops/routing.md#4-cell-and-output-accounting). Indeed a host edge lies on at most $`D\sum_{j=0}^{L+1}D^j`$ earlier-path requests, by counting possible starting edges nearby and using simple paths. Add one own surgery passage if present, two direct arcs and the possible tree tube. Vertex bounds follow by summing over incidences. Each surgery tube of $W$ touches at most $L+1$ edge passages, so filling along its product parallel has bounded cost. The remaining pieces, including the disjoint arcs, have finitely many patterns at fixed $D,L$.
3. In both gluings take common subdivisions on the boundary faces first and extend on bounded cells relative to these subdivisions. Equivalently use the grid triangulation to prescribe boundary data on the matching pieces, including the front ports as vertices. The arcs can be extended from the ports inside their vertex blocks by disjoint PL paths, as in the routing proof. Subdivisions required just on a shared rim extend by a collar or by coning a subdivided boundary inside each affected simplex. The knot tube misses these seams. No point passes down a chain of vertices of $T$ by identification, since opposite ends of a band are disjoint and a rim is incident only to the local pieces. Thus these operations cost $O(s)$ tetrahedra, preserving bounded incidence and bounded mark lengths. In particular there is no cone on the whole front disk.

## The growing knot torus

Use one longitudinal interval per straight or translating unit of travel and three per cap. Counting both directions, this gives

```math
                   m=3P+\sum_{v\in V(G)}\big(2(t_v+336)+6\big).
```

The $3P$ term includes the entire long closure. The front section of the tube has linking $`\Omega=10+n`$. To see this, round the page drawing after embedding its disk in the plane. Its projected tangent never vanishes. The front normal deforms to the in-page transverse normal through directions independent of the tangent, so the linking is the blackboard writhe. Neither the number of turns of the tree contour nor its winding around the central disk adds a twist.

Use the [preferred chart](../dense-loops/grid.md#a-preferred-boundary-chart) with longitudinal coordinate $u$ of period $m$ and positive meridian coordinate of period one measured from the front midpoint. Start $`f_0(0)=0`$ and put derivative $`-\epsilon`$ on one lateral step of the oriented underpass of every crossing of sign $`\epsilon`$, zero elsewhere. Thus $`f_0(u+m)=f_0(u)-\Omega`$. This adds the longitude correction locally, including on the seed.

For $q=15$ take the solid torus with disk boundary of $qm$ edges and top-to-bottom rotation by $-m$ edges from [the filling construction](../dense-loops/grid.md#fill-including-the-collars). Its side coordinates $(r,h)$ have periods $(qm,0),(m,1)$. Glue to the provisional front chart by

```math
             (u,v)=\left(r,\frac{r}{qm}-\frac hq+f_0(r)\right).
```

In turns in the preferred basis $`(\lambda,\mu)`$ the two periods give $(q,1),(1,0)$ respectively. This is unimodular with meridian $`\mu+15\lambda`$. The disk has $q$ equal sectors triangulated by alternating advances from the endpoints of each sector chord and one center triangle per sector. This bounds degree even at the center. Three slabs of triangulated prisms give $9qm$ tetrahedra. Over any longitudinal interval only $q$ strips occur, each with bounded slope after integer translation, and the old square or miter tube has boundedly many triangles there. The local affine overlays and two interpolating prism collars of the cited construction apply verbatim, using both neighboring intervals at each rim. This costs $O(m)$ with bounded incidence. Putting all the writhe correction at a single site would lose the local overlay estimate.

The gluings have embedded cell closures, with distinct time levels at the torus and disjoint seam ends. Use the face-poset subdivision to give an abstract simplicial complex, multiplying tetrahedra by at most $24$ and doubling edges. Since $P,m=O(s)$ this finishes the bounded-star source. Choices on bounded pieces can be fixed once using rational PL templates. The growing torus needs only indexed sectors and constant-size local arithmetic on $`O(\log(2s))`$-bit rationals. These instructions print the face and marking lists deterministically in polynomial time.

## Hyperbolic output

Apply the [graph-preserving theorem](../hyperbolic-loops/transfer.md) at `16cd85328599ac402bc801c2a307602262507ed1` with its **tree switches**, as [reviewed](../check-hyperbolic/review.md) at `17eaa83e6cf7de47538d2b19d5140864fed4e50d`. The input just constructed is connected, closed, oriented, simplicial and has bounded vertex stars. Use transfer parameter $`60\gt8`$, divisible by the order of every permutation of five letters. This parameter is separate from the coefficient $15$ in the source filling.

The resulting closed hyperbolic manifold is integrally homology equivalent to the source. It has $`O_{D,L}(s)`$ tetrahedra, bounded vertex stars and a bounded subdivision of each old edge with the old graph still embedded. Pullback bijects all based $`S_5`$ actions, preserving images and simultaneous graph evaluations and commuting with relabeling. To use one basing after the replacement, paths on the front face can be taken on its triangulated edges and the local stems on grid edges. Alternatively compute the free traces at each marked loop, which need no connecting paths. The hyperbolic output thus preserves the exact orbit dictionary and readings on disjoint simple bounded-length edge loops. Its lists with ordinary indices use $`O_{D,L}(s\log(2s))`$ bits. These are combinatorial lengths. No geodesic bound or preferred surgery description of the final manifold is claimed.
