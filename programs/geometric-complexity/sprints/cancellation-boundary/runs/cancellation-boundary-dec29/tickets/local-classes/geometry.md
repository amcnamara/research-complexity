# One contour for every triangular reading

**Candidate for the locality obligation.** For even $n\ge4$, one deterministic marked closed hyperbolic integral homology three-sphere has exactly one connected five-sheeted isomorphism class over the fixed base for every assignment in the [experiment](../../../../EXPERIMENT.md). All singleton and XOR loops are simple, disjoint and of bounded combinatorial length, including the prefix triples. There are $`13\binom n2`$ loops, $`\Theta(n^2)`$ tetrahedra, bounded vertex stars and $`O(n^2\log n)`$ indexed bits. No direction, graph of port assignments or choice of face enters the construction.

This specializes the general [contour argument](../../../../../marked-covers/runs/marked-covers-dec29/tickets/unique-loops/result.md) at `0b11c8d638ede05f612345783e455e955aa9975e`. I use its local PL templates and spell out how the orbit argument and cost interact here. The earlier [word review](../../../../../marked-covers/runs/marked-covers-dec29/tickets/check-unique/review.md) at `30895ea5f5c0a4a4d557fba8d3638a9f98ff43c0` does not itself certify a contour. This is an application and stress test, without independent review of the combination. The experiment is pinned at `d3e8bf007d295f201c6dd7126941b1b8586c5724`.

## Where the traffic goes

Number the rows from zero. Keep every grid hub, even below and on the diagonal. Make one **leaf of the tree** for each bit. Attach $a_{ij}$ and the prefix just after it to the hub $`(\min(i,j),\max(i,j))`$. Attach the initial prefix to the first such hub in its row. The dictionary has

```math
B=n(2n-1),\qquad E=\binom n2+n(n-2)+3n(n-1)=n(9n-11)/2
```

bits and pair readings respectively. The three terms count reciprocal, successive and triple pairs. Consecutive triples share only a prefix and no pair. The other two types have distinct positions in one row or opposite directions in different rows. Thus all pairs are distinct. There are $`s=n^2+B`$ host vertices. A bit has at most five incident readings besides its singleton, attained by an interior position. A prefix has at most four. Hubs have up to four grid neighbors and four regular leaves, with initial prefixes only in row zero of the grid. Hub $(0,1)$ gets two initial prefixes and three grid neighbors. Maximum host degree is nine.

Take all horizontal edges, the first column and the stems as the tree. Each further vertical edge uses the square to its left in increasing column order. Add the $E$ direct measurement edges last. Their earlier paths go up a stem, between hubs and down another stem. The hub sequence for row $i$ runs down column $i$ until $(i-1,i)$, then through $(i,i)$ to $(i,i+1)$ and across. Omit the absent parts at either end. The only intercell pairs at a transition are the two consecutive positions, the preceding prefix with the new position, and that prefix with the new prefix. All three use the diagonal when turning. Their path length is four there, three on straight transitions. Intracell pairs use two steps. The respective counts are

```math
3(n-2),\qquad 3(n-1)(n-2),\qquad E-3n(n-2).
```

Each added edge is the pivot of one surgery circle returning on its **actual earlier path**. This gives the following bounds on simultaneous passages in each cylinder.

| Cylinder | Surgery passages | Other contents |
|---|---:|---|
| Stem of a bit | At most five, one per incident pair | One tree tube |
| Grid | At most two square boundaries and three transition paths | At most one tree tube |
| Direct measurement edge | Just its pivot | Two distinct mark arcs |

Each horizontal grid step belongs to at most one row transition, and each vertical step to at most one, also at the bend. A sphere at a busy cylinder thus sees at most six reserved passages counting the tree tube. A vertex has at most nine incident cylinders. Distinct ports and disjoint PL strands realize any of the bounded local matchings in three dimensions by general position outside the reserved tree star. In particular, a turn between nonconsecutive apertures need not respect planar cyclic order. No printed mark traverses a grid or bit stem.

Recursively replacing every vertical edge of column $j\ge1$ by a tree walk would take $2j+1$ steps per edge, $`(n-1)(n^2-1)`$ steps in total for just those return paths, and $n-1$ uses of a first-column edge. The group elimination below avoids that blowup.

## The same frame at all ports

Use the punctured three-spheres, spherical cylinders and tree ball of [the checked routing construction, §1](../../../../../marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md) at `2a9097e08b82d3d3de73ddb2f8b922aea2abc38a`. Before drilling the circles the group is free on non-tree edges by van Kampen. After drilling, each pivot mid-sphere has one hole for its own meridian and possibly holes for later meridians. Mark arcs stay inside the space. In decreasing order the punctured sphere relations kill all meridians, even with conjugations. Restoring the tubes therefore induces an isomorphism on groups. Filling instead on product parallels sets each pivot equal to its earlier path in this same group. In ascending order all generators die. Removing the reserved tree ball leaves a simply connected piece $W$ with sphere boundary.

In its place use **one** diagram ball. Thicken the same tree by disks and bands to a disk, add a boundary collar, and cross the whole disk with a depth interval. The collar visits a hub many times. Place the seed once at the root and one window at each bit leaf. There are no windows on the $n^2$ hubs. Contour order may have no relation to row order. The collar carries three parallel lanes with a common seam and no crossings at corners or bands. Match the entire boundary sphere to $W$ by matching punctured spheres, rims, annuli and distinct front ports. The front disk is simply connected. Replacing any of the exterior arcs by a front path with its own endpoints is valid relative to those endpoints in $W$. This is a homotopy for computing the group element, allowed to cross other marks. It costs no edges of the mark. Both directions of a pair can therefore be based in the same front frame. Neither separate conjugators for the ends nor independent seeds at different leaves are allowed by this gluing.

Here is the action check using the [local relation](../../../../../marked-covers/runs/marked-covers-dec29/tickets/single-fibers/block.md) at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2` and the seed calculation in the word review. On the three through lanes take labels $(M,X,Y)$ in order. In each window the extra fourth downward lane has label $z$ above the braid. Lane five returns it locally via the two caps without crossings. The braid on all but the first and last lane is $`R_3^{-4}R_2^6R_3^5R_2^{-6}`$, with the right over the left positive, in travel order. Its permutation exchanges three and four. From input three continue through output four, the up lane, input four and output three. Thus no local circle splits off. The seed $`(R_1R_2)^5`$ cycles the three paths, giving one knot. Gluing $W$ preserves the knot group and peripheral data of the ball model by the common simply connected sphere. Filling on the meridian plus fifteen preferred longitudes kills the exterior first homology generator, so the closed orientable source has integral sphere homology.

All actions land in $A_5$ by sign. The filling gives $`M^2=\lambda^{-30}=1`$, where $\lambda$ is the preferred longitude. A trivial meridian forces the trivial action. Otherwise all meridians are double transpositions. Closing lane four tests equality of its outgoing and incoming labels. For every closing label the through labels return unchanged and the physical path multipliers are $1,1,Y$, including the capped detour. The choices are $z=Y$ and, only for $XY$ of order five, the unique other double transposition $Z$ commuting with $Y$ for which $XZ$ has order five.

The seed has ten positive crossings and the windows contribute one writhe each. With the raw seed multiplier split as $UV$ at arrival on the third lane, $MU=UY$ and $M$ commutes with $UV$. Every extra multiplier is encountered on this same pass, even when successive windows are far apart. Thus the preferred longitude is

```math
U Y^B V M^{-(10+B)}=U V M^{-10}.
```

This uses the signed underpass rule of [Eisermann, Theorem 3.1, p. 319](https://msp.org/pjm/2007/231-2/pjm-v231-n2-p04-s.pdf#page=16). In particular, no winding around the central disk is to be added to the writhe.

The closed constant seed triples have longitude one and fail the slope. The others form the free orbit of

```math
 M=(12)(34),\quad X=(13)(25),\quad Y=(12)(45),\quad Z=(15)(24)
```

where $Z$ is the second choice. Their longitude is $M$. The seed action is transitive and every list of the two choices is permitted. All remaining arc labels are forced. Simultaneous relabeling cannot change which choices equal $Y$ and is free on the seed. Therefore there are $`120\cdot 2^B`$ based transitive actions, $`2^B`$ connected classes over the base and just one further based action, the disconnected trivial one. This includes a transitive class with every bit zero. The map to the earlier word family uses the fourth labels in **bit index order**. Neither triangulations nor visit orders need coincide.

For bit $v$ write $z_v=Y,Z$ according as $b_v=0,1$. At its straight window use the fourth and inverse third meridian for a singleton. Use the fourth at one end and its counterpart inverted at the other for a pair, via the two distinct direct arcs. With $`h=ZY^{-1}=(14)(25)`$ the resulting words evaluate to $`h^{b_v}`$ and $`h^{b_v-b_w}`$ in the one frame. Moved sheets divided by four read each bit and each XOR. All labels agree simultaneously. Introducing windows at $k$ additional unobserved hubs instead would multiply the number of classes over **every** assignment by $2^k$, without changing a single measured value. This latter variant is an adverse control only.

## Mesh, lengths and encoding

Apply the [contour mesh](../../../../../marked-covers/runs/marked-covers-dec29/tickets/unique-loops/assembly.md) at the contour pin. Its collar period and number of longitudinal intervals are

```math
 P=16(s-1)+160+374B+40E,\qquad L=3P+718B+80E.
```

Indeed there are $4(s-1)$ corners and band sides, four idle units each, and $160$ seed units. Each window adds $354$ cap, crossing and idle units and $20$ per singleton or end. The two extra lanes use twice that reading allowance plus $`2\cdot336+6`$ per window in the interval count. The crossing count is $21B+10$. Every leaf has at most six reading slots. Each singleton uses $96$ unit edges and a pair uses $44$ at each end plus the two bounded arcs before bounded subdivision. Different readings have separate slots and ports. The square paths avoid every tube, with their return lines at distinct depth. Nonconsecutive turns are handled entirely in the routing blocks.

The collar has $`40\cdot16P`$ cubes. Cutting four prisms per cube and using at most $18$ tetrahedra per prism costs $O(P)$ before refinements. Cone only inside bounded cells. Match cut rims before faces and use relative subdivisions of the local blocks. The disjoint ends of each band prevent identifications propagating along the tree. Each surgery circle has at most five edge passages, so its parallel filling has bounded cost. On the growing knot torus distribute the writhe correction as an integer turn of opposite sign on one step per underpass. In the rotating disk mesh with $15$ sectors, the meridional period maps to $15$ preferred longitudes plus one meridian. Its three layers use $`9\cdot15L`$ tetrahedra. The unit interval shear is bounded and strip multiplicity is $15$ even at the seam. Consequently both collar overlays and local stars cost a constant per interval. Final face-poset subdivision costs at most a factor $24$ on tetrahedra and two on old edges.

The [reviewed graph-preserving replacement](../../../../../marked-covers/runs/marked-covers-dec29/tickets/check-hyperbolic/review.md) at `17eaa83e6cf7de47538d2b19d5140864fed4e50d` applies to this closed, oriented, connected simplicial source with bounded stars. Use its **tree switches** with exponent parameter $60$, distinct from the first filling coefficient $15$. It preserves integral homology, the old graph up to bounded subdivision and all based $S_5$ actions, equivariantly and with images unchanged. The resulting space is hyperbolic. All choices use fixed templates, bounded slope arithmetic with $O(\log n)$ bits locally and polynomial bit time. The [action conversions](../../../../../marked-covers/runs/marked-covers-dec29/tickets/unique-loops/actions.md) use front paths and tree normalization on supplied actions. Such auxiliary basings do not bound geodesic length or enter the output loop lists.

For an abstract simplicial closed three-manifold each vertex link is a triangulated two-sphere with at least four triangles. Counting vertex-tetrahedron incidences gives at least as many tetrahedra as vertices. Each disjoint simple edge loop costs at least three distinct vertices, giving at least $3(B+E)$ tetrahedra already. Even without disjointness, $T$ tetrahedra have at most $6T$ distinct edges and at most $`120^{6T}`$ tree-normalized five-sheet actions. Thus $`T\ge B/(6\log_2 120)`$ follows just from representing the assignments by different classes. These bounds concern physical presentations.

## Checks

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/contour.py` from the root. The [script](contour.py) checks the pinned printer bytes, earlier paths, descending elimination loads, slit words, unit paths, disjointness, physical knot continuations and both writhe computations on three patterns per size. The odd order is a framing control since $B$ is even on every intended input.

| Order | Windows | Direct pairs | Period | Longitudinal intervals |
|---:|---:|---:|---:|---:|
| 4 | 28 | 50 | 13320 | 64064 |
| 5 | 45 | 85 | 21494 | 103592 |
| 6 | 66 | 129 | 31620 | 152568 |
| 12 | 276 | 582 | 133368 | 644832 |
| 22 | 946 | 2057 | 459108 | 2221112 |

At order $80$ the routing-only test gave $9640,18486,234$ paths of lengths $2,3,4$. The jump across the missing diagonal edge failed. Adding an unseen window at hub zero gave identical retained readings for both values. All $3375$ local input triples were tested. The earlier `Contour.lean` replayed under Lean 4.19.0 with `--trust=0 -DwarningAsError=true` and only `propext` in its three reported theorems. Its walk and framing statements assume the local rule or transport equations. No test here expands the tetrahedral mesh or formally establishes the topology.

**Prior comparison.** [Kuperberg and Samperton, Theorem 1.1 and pp. 3624–3625](https://msp.org/gt/2018/22-6/gt-v22-n6-p10-s.pdf#page=2) give parsimonious counts and solution correspondence for specified simple quotients of triangulated homology spheres. [Adiprasito, Lackenby, Souto and Yashfe, v1, Theorem 43](https://arxiv.org/pdf/2509.06275v1#page=28) give linear-size manifolds from bounded-degree two-complexes, including spheres on collapsible inputs. Here the extra requirements are simultaneous marked traces, bounded stars, hyperbolicity and their exact class fibers. The general contour result already proposed their conjunction under the ordered-host hypothesis. The present contribution in this part is the triangular specialization with explicit traffic, tests and adverse hidden choices. Priority remains open.
