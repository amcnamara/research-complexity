# One repeated walk as a simple edge cycle

**Candidate theorem.** Let $K$ be a finite simplicial triangulation of a closed oriented PL three-manifold, with $N$ tetrahedra and at most $B$ tetrahedra at any vertex. Supply one oriented closed edge walk. Delete stationary steps and write $W$ for its remaining length and $E$ for the number of distinct unoriented edges traversed. There is a deterministic polynomial construction of a simplicial triangulation $K'$ of the same oriented PL manifold, a simple oriented edge cycle $J$ in it, and a simplicial map $`p:K'\to K`$ homotopic to the PL identification. Its bounds are

```math
\begin{aligned}
\#\text{tetrahedra of }K'&=O_B(N+W),\\[0pt]
\max_{x\in K'^{(0)}}\#\text{tetrahedra at }x&=O_B(1),\\[0pt]
|J|&=8W-2E\quad (W\gt 0).
\end{aligned}
```

For $`W\gt0`$, applying $p$ to the printed cyclic walk, including its chosen start and final repeated vertex, and suppressing consecutive repetitions gives the supplied walk in order. Thus $J$ has the requested free homotopy class under the PL identification. For a stationary walk use a face boundary of length three at its vertex, with $K'=K$ and $p$ the identity. The statements apply componentwise if the manifold is disconnected.

The mesh may depend on the walk. There is no auxiliary action, oracle, randomness or approximation. This construction is a retriangulation. It need not subdivide every old simplex, bound the complexity of an explicit common subdivision, or realize a prescribed knot type within the free homotopy class. [The executable](simple.py) prints the tetrahedra, cycle and projection. [Replays](checks.md) and [comparison](scope.md) cover evidence, qualifications and the single-contact application.

## 1. Cut the input into fixed-size pieces

Use barycentric coordinates scaled to sum to $16$ in each tetrahedron. Cut off the ball at every old vertex $a$ where $`x_a\ge12`$. In what remains, cut out one tube per **used** edge $ab$ where $`x_a+x_b\ge15`$. Tubes are disjoint there. Two adjacent edge sums of at least $15$ would give a common coordinate at least $14$, and two disjoint pairs cannot fit.

The vertex balls are cones on the old sphere links. An edge tube is a disk times an interval. Its transverse disk is the cone on the cyclic edge link, with radial coordinate $`16-x_a-x_b\in[0,1]`$. For a given radius $t$ the longitudinal coordinate $`x_a`$ ranges from $4-t$ to $12$ and the two ends are the cuts at the two vertices. This is PL a product by triangulating the trapezoids over each link sector consistently. Equivalently the end disks have matching radial triangles and corresponding vertices joined by longitudinal segments. The outside of the tube has one quadrilateral over each edge of its link. Its two end circles have the same cyclic order in these product coordinates.

On the remaining truncated tetrahedron fan each polygon to its own center and cone the boundary to a private interior vertex. The corners near $a$ toward $b$ have weights $(12,4)$ when $ab$ is unused. If used, the corners have weights $(12,3,1)$ on $a,b,c$ for either other vertex $c$. These are all the corners by the separation above. This is `Outside` in [simple.py](simple.py). The shared names come from the old faces. The cost is $O(N)$, with bounded local incidence in terms of $B$. Cone back any vertex ball without visits.

For each used edge put one station per traversal, ordered by time in the walk **at both ends**, regardless of direction. At a visited vertex every arrival is paired with the very next departure, cyclically. This is a perfect matching of its stations, including immediate reversals at the same opening. A step in a simplicial graph has distinct ends, so each station participates exactly once. The sum of the station counts is $2W$.

## 2. A graph for one vertex ball

Suppose there are $r$ stations over $d$ used incident edges. Form a tree $S$ with one hub and $d$ arms, each consisting of the corresponding nonempty list of stations in order. Join every matched pair by an edge. Allow a matching edge to use an existing tree edge, recording both roles. The underlying graph $G$ is simple of degree at most $`\delta=\max(d,3)`$, where $`d\le3B`$.

The [earlier-path idea](../local-loops/scope.md) at `3d808acbe9b1b955a665953ad40fc398df369b07` asks for $G$ as an actual subgraph of a simple host $H$ of bounded degree. Supply a spanning tree $T$ of $H$ and a list of remaining edges $`e_i`$. Each $`e_i`$ must close a simple path $`P_i`$ of bounded length in the tree and earlier edges. Importantly, **the marked tree $S$ need not lie in $T$**.

### Linear construction by time order

There is a choice the general pairing problem does not supply. At every edge we are free to order the parallel tracks by the global step number. At each vertex order its $r$ stations by these same numbers, skipping all nonincident steps. Use the path from the hub through the resulting ranks $1,\ldots,r$ as $T$. Its hub has rank zero. These are the only host vertices.

* A turn from step $i-1$ into step $i$ has consecutive ranks in this local order. Thus it is a tree edge, regardless of which arms are involved. The turn from the last step to the first at the walk's starting vertex is the only possible exception. Request the chord between the last and first ranks there.
* For any requested interval on the path, shorten the interval alternately from the left and right until one edge remains. Restore the intervals in reverse order, adding each missing endpoint edge via the next shorter edge and the released path edge. Every added edge closes a two-edge earlier path. A given rank appears as endpoint of at most two of the intervals being restored, since after being exposed it is removed within two peels. This includes the outer endpoints. Reuse any edges already present.
* On an arm write the ranks in order, starting with rank zero at the hub. The list is strictly increasing. Request each interval between consecutive entries using the same rule. These intervals have disjoint interiors. Their total length is at most $r$, and a rank belongs to at most two closed intervals of this arm.

Thus at most $`(d+1)r`$ path steps are charged for all arms and the possible closing interval. A host vertex sees at most two path edges, two additional edges from the closing interval and four from each arm. The degree is at most $4d+4$ and every earlier path has length two. [Intervals.lean](Intervals.lean) verifies the incidence and work estimates for the alternating rule. The actual tree and chords are computed by `chronological` in [network.py](network.py). Even when the walk runs backwards on an edge its position in both arm lists is fixed by the same global number. The construction never has to reverse the chronological order on one end to account for this change of direction.

The two roles of the host are essential. The time path makes the matching and its one closing edge cheap. The arm edges ensure that the ports for each tube form one disk in section 3. Only the matching edge itself is used for the eventual turn. Its earlier justification may be discarded after the construction.

### Arbitrary pairings as a separate control

For a perfect matching unrelated to the order of the stations, the linear argument need not apply. One still gets a local ball of cost $`O_d((1+r)\log(2+r))`$ and the same four-edge turns. We include this stronger interface test from [local-loops, section 2](../local-loops/scope.md#2-every-bounded-degree-graph-with-a-logarithmic-overhead) at the revision above. The extra network is unnecessary on actual walks.

Here are the details used by [network.py](network.py). With $`h=\lceil\log_2(1+r)\rceil`$, use stages zero through $2h$ on each level $`t=0,\ldots,h`$. Each stage on level $t$ has all $t$-bit labels. At level zero use the stage path. At all other levels join each label down to its prefix at the same stage. This gives $T$. Within each level join consecutive stages by keeping the label or flipping the designated bit if present. The bit numbers in order are

```math
1,\ldots,h,h,\ldots,1 .
```

Also return from the final to the first stage with label fixed. Close the level-zero return by the path rule below. Proceed upwards, since the endpoints of a new horizontal or return edge project to adjacent parents. Thus its earlier path has length three. There are $`(2h+1)(2^{h+1}-1)`$ vertices.

Place the vertices of $G$ at distinct top-level inputs. Greedy edge coloring uses at most $`2\delta-1`$ matchings. For each matching exchange the two ends of each pair in a permutation fixing unused inputs. Route the permutation disjointly through the top stages. Indeed pair the inputs and the outputs by forgetting bit one. The bipartite graph of requests between pairs is two-regular, so alternate two colors along each even cycle, including parallel pairs. Set the first bit to that color in the first stage, route recursively on the remaining bits within each color, then restore the output bit. Use only one direction of each requested pair and append the return edge. Those paths within a matching are vertex-disjoint, including at the ends.

Use the alternating interval rule on these paths, reusing present edges. Three vertical incidences and four horizontal incidences, the level-zero chords and at most two added chords per matching at any vertex fit the bound $`9+4\delta`$. Each earlier path has length at most three. The host can be pruned. Retain $G$ and recursively the earlier paths of its retained chords by scanning the list backwards. This preserves connectivity of the selected subgraph, since each additional path joins existing endpoints. Deleting the retained chords in reverse order would preserve that connectivity. Thus the retained tree edges already span the retained vertices. No cost increases.

## 3. A relative PL ball for the matching

This step strengthens the [surgery argument for short routes](../local-loops/routing.md#1-a-simply-connected-space-with-short-routes) at `0dfaa7c8ca4fcf1fe43952b2496270b08e7548c8`. We prove the needed PL type directly.

Take a PL three-sphere per vertex of $H$, delete disjoint open balls for its incident edges, and identify paired boundary spheres by orientation-reversing maps. One may insert a sphere times an interval at every seam for the proof. In the printer the spheres are identified directly. Use the following simultaneous disjoint decorations, constructed explicitly in [the block description](blocks.md).

1. For each chord take an embedded surgery circle along $`e_i P_i^{-1}`$, with one straight passage in each traversed cylinder. Take its own disk tube and a section along its boundary. Surgery replaces that tube by a solid torus with meridian the chosen section.
2. Thicken $S$ by a small ball in each of its vertex pieces and one disk tube across each of its edges. Write $U$ for this neighborhood. It is a PL ball. Attaching one leaf with its tube joins balls along boundary disks.
3. For each matched pair take a proper arc from the first station ball to the second across the matching edge. Its terminal points are away from the tree tubes. In the shared-edge case use two distinct passages, one for the tree tube and one for the matching arc. Neither is part of the surgery link.

**Why surgery gives a PL three-sphere.** Start with just the tree identifications, temporarily capping all other openings. Successively joining along the tree gives a PL three-sphere. For this topological check ignore the markings in items 2 and 3, leaving their material in place.

Introduce the chords in order, at each introduction performing that chord's surgery. All earlier surgery curves avoid the two openings at the new chord. Apart from its one passage through that new seam the curve follows a single arc in the space built so far. The arc joins the two reserved cap balls and avoids all earlier surgery tubes. Take the two balls together with a small closed disk tube of this joining arc. This union $A$ is a PL three-ball regardless of how the arc travels in the earlier space. Its outside boundary consists of a punctured sphere at each end and the lateral annulus of the arc tube.

Remove the reserved caps, insert the chord cylinder and drill the surgery curve. Inside the old support the remaining piece is

```math
(S^2\setminus\mathrm{int}\,D^2)\times I \ \simeq_{\rm PL}\ D^2\times I .
```

The part of the drilled torus on this piece is its side $`\partial D^2\times I`$. The other annulus is the lateral surface of the old arc tube, facing the fixed outside. The filling is $`D^2_f\times S^1`$ with the boundary of the first factor following the chosen section. The original normal circle runs in the second factor. Take the interval on $`\partial D^2_f`$ corresponding to the chord passage to be one side of a square. Thus the filling attaches to the remaining piece along a longitudinal annulus. The union in place of $A$ is explicitly

```math
I\times\big(D^2\ \cup_{\partial D^2}\ (S^1\times I)\big),
```

a disk with a collar times an interval. The section can twist on the old arc part. On the chord cylinder we take its product coordinates, as justified in [the block description](blocks.md). Hence this is another PL ball with exactly the old outside boundary. A PL boundary identification between balls extends by coning in ball charts. This proves the induction. It does not ask the successive homeomorphisms to fix the future marked tree. The induction only identifies the current ambient PL type. All not-yet-used curves, openings and markings survive as disjoint PL objects. Equivalently one can undo the pairs in reverse order. Surgeries and identifications on these disjoint reserved regions have the same result in the simultaneous print.

The marked neighborhood $U$ is still embedded in that PL sphere. **Newman's theorem** for a full-dimensional PL ball embedded in a PL sphere says that the closure of its complement is a PL ball. See [Celaya, Loho and Yuen, Proposition 5.8(1)–(3), pp. 19–20](https://arxiv.org/pdf/2010.12018#page=19) for this and the ball gluing facts. Both sets here are actual PL objects obtained by gluing explicit balls and products along subpolyhedra. In particular we have not inferred a ball from integral homology. Delete the interior of $U$ and keep the matching arcs. This is our routing ball.

**Its exposed surface.** At the hub there is a sphere with $d$ holes. Along each arm the outer wall of its first tube and the punctured sphere of its first station give an annulus ending at the next tube, or a disk if the arm stops. Repeat, obtaining one annulus per nonfinal station and a disk at the last one. A station contains one marked terminal in its interior. Each arm is consequently one disk with a fixed four-edge outside rim. All the extra area for its many stations lies *inside* that rim. This choice of $U$ is the reason a long list of traversal ports fits a fixed-size outside interface.

## 4. Match the old pieces

At vertex $a$, keep the truncated vertex link from section 1. Its open edge-tube ports have outside circles of length the corresponding edge degrees. In each of those end disks put an annulus reducing its outer perimeter to four. The truncated link plus these annuli gives a sphere $X$ with $d$ holes. Join $X$ to the hub surface by a product, pairing corresponding holes. Each remaining side of this product is an annulus, one per hole. The [contour construction](blocks.md) spends linear cost in these small surfaces, letting their triangulations differ. The adjoining surface in the routing ball is a sphere with the prescribed arm disks removed. A collar on that punctured sphere, attached to the ball, again gives a PL ball. One can see this by using the boundary collar of a ball and pushing this subsurface out one level, tapering in disjoint collars of its boundary circles. The resulting sphere consists of the old truncated link and the following disk per used edge, from outside to inside.

1. The perimeter change annulus.
2. The side annulus of the product to the hub.
3. The annular stations ending in the terminal disk of the corresponding arm.

Identify this vertex ball with the old one, fixing the truncated link and mapping each listed disk to its old edge-tube end disk, by extension of the boundary identification.

Over each used old edge match the two lists in order. Starting at the old outer quadrilateral wall, realize one annulus times an interval per pair of annuli, giving the two inner rims a new common side wall. Choose its correspondence in cyclic order transported from the outer wall. Finish with a disk times an interval coned as one ball. These products together are a disk times an interval relative to the **entire prescribed** outer wall and the two subdivided end disks. This also follows by extending their boundary identification with the old tube across a ball. The orientations agree because the original outside wall fixes which end-circle orders correspond. [The product rules](blocks.md) describe this check in the presence of arbitrary orders on the other ends. In particular there is no simultaneous untangling of many strings inside a single coned cell.

The station with step index $i$ runs to the station with that same index at the opposite end. For a nonfinal station use two edges from its terminal to the central vertex of the cut product and two edges out. For the terminal disk use two edges total through its cone vertex. The two adapters in the list have no tracks. All station paths are interior except for their endpoints, and different stations have distinct internal vertices.

## 5. Simplicity and the actual homotopy class

Starting at the departure port of step zero, traverse the track of each successive step in the specified direction, then the matching arc for its arrival. That arc consists of four edges, two inside each of the two vertex blocks on the matching edge, meeting at the center of a common disk. Ports are distinct, every port has one track and one turn, and all interiors are disjoint. The order is one cycle, since the matching joins each step to its cyclic successor. Even traversing an edge and immediately reversing it uses two different stations and a proper turn arc. There are $E$ tracks of length two and $W-E$ of length four, and $W$ turns of length four. This gives the stated length.

For a certificate of the class, assign the following old vertices as labels on the new triangulation.

* Label an original truncation point of weights $(12,4)$ or $(12,3,1)$ by its heavy vertex. Give original face centers any vertex of that face, vertex-cut centers the cut vertex and tube-wall centers one endpoint of that edge. At a truncated tetrahedron center use one of its four vertices.
* Label everything newly inserted at a vertex by that vertex. On a used edge $ab$, give every new interior vertex of the edge-tube construction the lesser of $a,b$ in the input order. Its outer and end vertices already have labels on $ab$.

Every simplex maps into an old simplex under the labels. Extend linearly to get $p$. Choose the PL identifications above to fix the truncated outside. On the outside each point and its image under $p$ belong to the same original tetrahedron, compatibly on faces. In each vertex ball $p$ is constant at its old vertex, which belongs to every old tetrahedron there. In each edge tube $p$ takes values on the old edge, again contained in every old tetrahedron there. Thus the straight segment in the standard barycentric realization from each identified point to its image stays in the manifold, continuously across the seams. This gives a homotopy to an orientation-preserving PL homeomorphism, with the inherited orientation. In particular $p$ is a homotopy equivalence of degree one on the affected component.

Projecting a track records just its directed edge with possible repeated endpoints. An entire turn projects to the common vertex. This proves the walk certificate without a group calculation or a choice of new basings. In particular for every finite cover pulled back along $p$ the marked cycle sees exactly the old permutation after the fiber identification at its printed starting vertex. Without an identification, the conjugacy class is determined.

## 6. Global cost

Let $D$ bound the degree of $H$ and put $`A=D(1+D+D^2+D^3)+3`$. We may take $`D=9+4\max(3,3B)`$. At any graph opening there is at most one passage of its own surgery circle. Every other surgery passage comes from a path of at most three edges starting within distance three of a fixed endpoint, with at most $D$ starting chords per possible start. Simple paths do not repeat an opening. One arm tube and one turn can also use it. Thus $A$ slots suffice. An extra sphere for the marked tree has at most $D+1$ slots. A graph vertex uses $`O(DA)`$ slots total. In the [explicit block](blocks.md) this gives width and height $`O(DA)`$ and constant depth. In particular each vertex block, including all decorations, has $`O((DA)^2)`$ cells. Each surgery travels through at most four blocks. Its entire attachment is bounded in terms of $B$, with constant output per boundary triangle. A station consists of parts of just two blocks. Its product costs $O_B(1)$ simplices.

No vertex accumulates unbounded incidence under gluing. A graph aperture meets one partner, the apertures of a block are disjoint, and the closed slot disks are disjoint. A vertex of a surgery torus or of a marked interface meets only the bounded collection of blocks at that interface. Different arm disks are disjoint, and in a disk at most two consecutive stations meet at any vertex. Each new inside wall uses fresh vertices or the specified two rims. On the old side, at most $B$ old tetrahedra and $3B$ incident edges per vertex contribute local data. A whole link-to-hub product costs $O_B(1)$, since neither end includes any long arm. All large-region statements concern sums of bounded blocks. The printer never cones the full boundary of a large routing ball or an edge tube with many stations.

Writing $`r_a`$ for the station count at $a$, the time-order construction charges at most a constant depending on $B$ times

```math
\sum_{a:r_a\gt0}(1+r_a) \le 4W .
```

This gives the linear total. The independently prescribed matching control would instead have an additional factor $`O(\log(2+W))`$ on this sum.

The vertex names, tetrahedra, projection and loop use $`O_B((N+W)\log(2+N+W))`$ bits with ordinary consecutive input indices. The construction uses graph searches, sorting, fixed grid operations, subdivisions and lists with polynomially bounded sizes. In fact the local bounds above are polynomial even in $B$ and the link-to-hub contour uses one refinement. There is no recognition or simplification algorithm for a three-manifold hidden in the printer.

## 7. A computable inverse on based words

For the contact application one can go back from any old edge walk, using just the printed data. The cases of constant walks in the input use the identity. In the nonconstant case the subgraph induced on vertices of each label $a$ is connected.

* The reconstructed vertex ball is entirely labeled $a$ and connected. All truncation points with heavy coordinate at $a$ and all its vertex-cut centers lie there. A center on an old face joins a corner carrying its chosen label, as does a center on an outer tube wall. Every tetrahedron's remaining interior cone point joins a heavy corner with its label.
* In a used edge tube with smaller endpoint $a$, all newly introduced interior vertices carry $a$. Each filled station or adapter block joins those vertices to its $a$ end. In a cut block the lifted sphere is coned and its lifts join their original vertices, including the extra cap center. Every cut block has vertices on the $a$ end. In the final disk product this holds directly at the cone point. No new tube-interior vertex carries the other label.

Each unused old edge has its shortened central segment. Each used old edge has a track whose projected walk crosses that edge. Thus every old edge occurs as the image of at least one new edge. [Section](section.py) takes a spanning tree in each induced graph, with one representative per old vertex. Choose the representative of the base vertex to be the initial vertex of the printed cycle when comparing the marked walks. Lift a directed edge by going in the first tree to a chosen crossing edge, traversing it and returning through the second tree to its representative. Use the inverse choice in reverse. Applying $p$ then erasing stays returns the old edge by construction. The induced homomorphism on based loops is the inverse of the isomorphism induced by $p$, since that map is a homotopy equivalence. This inverse can also be seen by lifting words in the free edge alphabet. Relations go to the identity by injectivity after applying $p$.

The lifted words have length at most linear in the output size per old letter. Together with the simplicial map this gives two polynomial substitutions on edge words and on given actions, using a rooted maximal tree for normalization if needed. There is no choice of preferred sheets built into the triangulation. If oriented tetrahedra are desired, propagate compatible orientations across the faces of each component and choose the sign with positive degree under $p$. The degree is the signed count over one oriented old tetrahedron. The printed abstract simplices themselves use no ordering convention for orientation.
