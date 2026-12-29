# Independent check of the graph-preserving hyperbolic replacement

**Confirmed for the statement assigned to `check-hyperbolic`.** At the [pinned revision of `hyperbolic-loops`](https://github.com/amcnamara/research-complexity/tree/16cd85328599ac402bc801c2a307602262507ed1/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops), use the **tree switches** in `transfer.md`. For fixed $B$ and integer $`q\gt 8`$, one deterministic construction on a connected closed oriented simplicially triangulated PL three-manifold $M$ with $n$ tetrahedra and vertex stars of size at most $B$ gives one closed hyperbolic $P$. It uses $`O_{B,q}(n)`$ tetrahedra, with bounded stars and bounded subdivision of each old edge. The degree-one integral homology equivalence $`p:P\to M`$ fixes that embedded graph in its original coordinates. It realizes the claimed natural bijection on based homomorphisms for every group of exponent dividing $q$, including infinite groups. Both directions on supplied actions take polynomial time for fixed finite targets of the given exponent bound.

The distinction that mattered in testing was between an integral boundary and a contracting loop. A general directed Euler algorithm in §1 of `framing.md` works for the boundary assertion there. It can fail for the map to the old manifold. The pinned transfer explicitly makes the stronger choice and warns of this issue.

## Review boundary and adverse example

I froze the test and exposure before the default pin `16cd85328599ac402bc801c2a307602262507ed1`. The [review record](../../results/check-hyperbolic.json) gives both verbatim. This was a statement-first review with prior route exposure. I had checked the fibers, filling, period and planted tickets and seen the padding and exceptional-slope idea in earlier material. I tested free and torsion homology together, the extension across the cap, the actual cusp count and the local cost at high incidence and long seams. I read the pinned result and eight ticket files with `git show`. The verdict covers the general replacement in `transfer.md`. It does not review the source family in `local-loops`, S1, optimization consequences or priority.

### Same arrows, different homotopy classes

[The tour test](tour.py) uses $`W=\mathbb{RP}^3\mathbin{\#}(S^1\times S^2)`$ directly as input to the drilling lemma. It has $`H_1(W)=\mathbb Z/2\oplus\mathbb Z`$. This is an instance of the general drilling lemma, independent of the padding step. It is a counterexample to substituting an arbitrary directed tour in the contraction argument.

* Take the barycentric subdivision of the boundary of the four-dimensional cross-polytope modulo antipodes. A simplex is a flag of nonempty faces. Fixing a lift of the largest face determines the lifts of all its subfaces, so the orbit flags give a simplicial quotient. There are $`8\cdot24=192`$ tetrahedra. For the product use three layers of triangular prisms on the tetrahedral sphere, ordered compatibly, with the ends identified. This gives $36$ tetrahedra. Remove an open tetrahedron in each and match boundaries, choosing orientations so the gluing reverses boundary orientation.
* For flat transports use the free product $`F=\langle a,z\mid a^2=1\rangle`$. A local potential records the antipodal lift relative to the canonical signed face, or the jump by $z$ on the last product layer. Both removed tetrahedra have constant trivial potentials. The script checks that $`U(i)^{-1}U(j)`$ agrees on every copy of an oriented edge. For neighboring old tetrahedra with potentials $U,V$ the dual crossing reads $`U(i)V(i)^{-1}`$ independently of the shared vertex $i$. This is transport from one center to the other via $i$, taking both center potentials to be one. Within an old tetrahedron use identity crossings. Flatness makes these labels a homotopy test, without needing faithfulness.
* Twice subdivide. The two face colors omitted successively around a selected edge alternate. Orient each circuit by choosing its first crossing, and check its reduced word. Keep the directed arrows fixed. Compare a breadth-first tree splice with Hierholzer traversal, choosing first exits in alternating blocks of $23$ vertices. This latter order was selected after trying alternatives. Both walks are checked for closure, continuity and use of every arrow exactly once.

The input has $226$ tetrahedra and maximum star $58$. The test visits $130176$ small tetrahedra, $34544$ disk circuits and $260352$ arrows. The largest disk boundary has $40$ arrows. The tree word reduces to the identity. The other word reduces to

```math
a z a z^{-1}.
```

Its abelianization vanishes, but the word is cyclically reduced in the free product and every positive power is nonidentity. Even $a=(12),z=(123)$ detect the word itself as a three-cycle. Replacing radial paths by strings in balls does not affect that calculation. Under the inclusion of the exterior in $W$, a parallel represents the knot up to base path and a meridian dies. Thus for this second tour the proposed attaching meridian maps to a nontrivial $q$-th power in $`\pi_1 W`$. No map extending that inclusion over the cap exists. The exponent-target calculation alone would miss this failure.

## Why the specified knot and filling work

**Two uses of the distance bound.** The figure-eight exterior is orientable with one torus and complete finite-volume hyperbolic interior [by the two-tetrahedron calculation in Purcell, Examples 4.14 and 4.16](https://arxiv.org/pdf/2002.12652v1#page=90). Restoring the meridian gives $`S^3`$. In the meridian and preferred longitude basis the distance between $(1,0)$ and $(1,q)$ is $q$. [Lackenby and Meyerhoff, v1, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1) bounds the distance of two exceptional slopes on such a manifold by eight. The specified second filling $Y$ is therefore hyperbolic and has nontrivial fundamental group. It has trivial integral first homology by the numerator. In an exponent target the two relators have identical values, so every representation from $Y$ factors on the exterior through the trivial group of $`S^3`$.

Take $`W=M\mathbin{\#}Y\mathbin{\#}Y`$ using two balls strictly inside a single old tetrahedron. This is fixed work at fixed $q$. A triangulated polygonal knot exterior, fixed slope gluing and a boundary collar give finite PL pieces and allow the old tetrahedron boundary to stay unchanged. Each side of the sphere separating one $Y$ has nontrivial fundamental group, even for $`M=S^3`$. Hence $W$ is reducible and cannot be closed hyperbolic. This argument also handles a previously hyperbolic or reducible input.

**Constructing the knot.** In the second barycentric subdivision with $`T=24^2(n+O_q(1))`$ tetrahedra, color by the dimension of the carrier in the first. Every face contains one of the selected edges of colors $01$ or $23$. Each chosen edge has a circular link. Its oriented dual disk uses the flags through that edge. Thus there are $4T$ triangles in the chain, and each dual edge belongs to exactly one disk boundary. Each tetrahedron gives a contact between two circuits. Since neighboring tetrahedra share a circuit and the dual graph is connected, the contact multigraph is connected. Every successive tree switch joins two different current components. At the common center it concatenates two null loops, preserving null-homotopy. This holds for any spanning tree and any initial disk orientations, even with parallel contacts.

For an explicit size check use separate copies of the disk domains, one band per tree edge and one replacement disk per string. Attach each band on the two short intervals through the relevant center. Each original disk visits that center only once, so band intervals on its boundary are disjoint. The oriented joins give one disk by induction. The boundary of each band maps into one ball and can be coned there. Replacing a radial path by a tangle string likewise costs a cone in a ball. The total is linear with bounded multiplicity in each small tetrahedron. Self-intersections of the disk are allowed. Its homotopy need not miss the old graph.

**Checking the source at the ports.** [Myers, 1982](https://doi.org/10.1090/S0002-9947-1982-0664030-0), [Lemma 5.1, p. 85](https://artefacts-discovery.researcher.life/full_text/DA-2/8f/8f67b9d0d8cb3d49a7b16c597e1d4993/full_text/5dbbcba778895c376a91077cc30dfce6.pdf#page=11), uses dual handles of precisely the second subdivision. In the [proof of Theorem 6.1, p. 87](https://artefacts-discovery.researcher.life/full_text/DA-2/8f/8f67b9d0d8cb3d49a7b16c597e1d4993/full_text/5dbbcba778895c376a91077cc30dfce6.pdf#page=13), the boundary collar is empty here. All four ends are matched to the four cores, with connectedness of the curve required. The even permutations already act transitively on pairings and each string can be oriented afterwards. The simplicity proof via Proposition 4.1 and Lemmas 5.3 and 3.3 uses the tangle space and the attaching surfaces independently of this ordering. It requires no irreducibility of $W$. The result has **one** torus boundary. It is sufficiently large, for example by compressing an orientable spanning surface of the null-homologous knot in its exterior, discarding closed components. The one essential longitude boundary excludes a boundary-parallel surface and boundary-irreducibility excludes a disk. Hence Theorem 6.2 and Corollary 6.3 there give a complete finite-volume hyperbolic interior for this very exterior $X$.

Now the exceptional meridian of $X$ restores $W$. The preferred slope $`\mu+q\lambda`$ again has distance $q$ from it. The same one-torus theorem proves hyperbolicity of this exact $P$. No threshold depending on the knot, search among outputs, or simultaneous filling theorem is needed.

## Integral sign and cost of the gluing

### A second way to recover the correction

Cut the bounding chain at the tube instead of perturbing a parallel. Start with the sum of oriented dual disks. In each central ball add the cone on the new strings minus the radial paths, with signs from the tour. Endpoint terms cancel, giving $`\partial C=J`$. Write $U$ for the closed old tube of the knot, $X$ for its exterior. After subdivision split $`C=C_X+C_U`$ along the common torus. Assign triangles supported on the interface to either side once. Then

```math
\eta=\partial C_X\in C_1(\partial X;\mathbb Z),\qquad \partial C_U=J-\eta .
```

Consequently the class of $`\eta`$ vanishes in $`H_1(X;\mathbb Z)`$ and has degree $+1$ in $U$. Write $`\lambda_0`$ for the uncorrected oriented parallel. In the provisional torus basis we have $`[\eta]=\lambda_0+d\mu`$ for an integer $d$. The meridian generates the kernel of $`H_1(X)\to H_1(W)`$ by filling. Intersection with $C$ on exterior cycles is well-defined since $`\partial C`$ misses $X$. It sends the positive meridian to one. Locally take the oriented knot along the first coordinate axis and a spanning half-plane in the first two coordinates, on the positive side of the second coordinate. At that half-plane the meridian points along the positive third coordinate. Equivalently, the transverse disk meets $`\partial C`$ once positively. Thus this kernel splits off as a copy of $`\mathbb Z`$ even with torsion in $`H_1(W)`$. Pairing with $C$ gives

```math
0=C\cdot\lambda_0+d,\qquad d=-k,\qquad \lambda=\lambda_0-k\mu .
```

This also provides an integer algorithm without a general-position convention. In the provisional chart choose for each boundary vertex a meridional coordinate lift in $[0,1)$. For each oriented edge of $`\eta`$ lift the coordinate starting from the chosen value. Its endpoint minus the chosen terminal value is an integer. The sum with chain multiplicities is $d$ by cancellation at vertices. Charge each edge to its interval, assigning a rim edge to just one side. There are $m=4T$ intervals, two strings per tetrahedron and $2T$ intervening cores in total. There are boundedly many bounded summands per interval, yielding $`d=\sum_i d_i`$. A PL shear $f$ starting at zero with increment $`d_i`$ on interval $i$ satisfies $f(u+m)=f(u)+d$. This need not distribute the individual contributions just as in the parent. Equal total winding gives isotopic corrections by linear interpolation of lifts.

The local bounds used here precede the shear. The four central ports, polygonal tangle from the fixed diagram, and the truncated dual edges are in fixed simplex models. Choose oriented polygonal frames once at each common cut. Over each string or core, a product tube can interpolate its two frames in short collars. Only finitely many frame choices occur. No terminal tile must absorb a globally accumulated rotation. The dual flags and cone triangles have bounded multiplicity there. Rational PL pieces can be cut together by the supporting planes and planes through the edges of their facets, retaining multiplicity of chains in coincident pieces. Subdivide the shared edge and face arrangements compatibly and cone triangulated boundaries of individual convex cells. This implements the split above even for coplanar intersections. In particular no growing spanning-surface search is hidden in the sign computation.

At a busy old edge, each incident original tetrahedron produces only a bounded number of small tetrahedra and each has only boundedly many boundary cuts. Take the union on that edge first, then refine the two-dimensional faces relative to those cuts, using local coning to extend refinements. At most $B$ original tetrahedra contribute, up to the fixed padding cost. The same counting around an original vertex bounds its star. The tube and central balls avoid the primal edges. Even if the tour returns many times to a region it uses each directed edge only once. No old edge receives a number of cuts proportional to the tour length.

### Long attaching curve and both seams

Use the disk with $q$ equal sectors of $m$ edges. In each sector only the triangle with the long chord meets the center. Alternately advancing the two chord ends triangulates the remaining polygon. A boundary vertex survives at most two advances as a retained endpoint per sector and belongs to at most two sectors. Even at the end of a long chord the count is bounded. The disk has $qm$ triangles. Backward rotation through one sector preserves it. The mapping torus is solid since the rotation is isotopic to the identity. Three triangular prism layers with compatible ordering use $9qm$ tetrahedra. Only adjacent layers contribute to any star, including on the seam. The three distinct time layers prevent vertex identifications inside a slab. The center has at most $6q$ incident tetrahedra at each level.

Let $s$ count polygon edges and $h$ be time from zero to one. The relation $`(s,1)\sim(s-m,0)`$ makes $(qm,0)$ and $(m,1)$ a basis of the side periods. In provisional coordinates the parent map and its matrix in longitude, meridian order are

```math
(u,v)=\left(s,\frac{s}{qm}-\frac{h}{q}+f(s)\right),
\qquad
\begin{pmatrix}q&1\\1+qd&d\end{pmatrix}.
```

The determinant is $-1$ in boundary orientations. The first column is $`q\lambda+\mu`$, the second $`\lambda`$. Forgetting the correction would kill $`(1+qk)[\mu]`$ in exterior homology and generally introduce torsion. At fixed $u$, the $q$ lifts $s=u+jm$ give intervals of width $1/q$ that tile the meridian exactly. At $u=m$ the shift by $1/q$ advances the sector and all the integer shear vanishes modulo one. On each unit interval the slope is bounded by $`1/(qm)+\max_i |d_i|`$. There are $6q$ side triangles and boundedly many exterior triangles per interval. Thus both directions of the overlay involve boundedly many lifted triangles per triangle, including crossings of the meridional seam. Integral translations can be dropped before local rational arithmetic, which uses $`O_{B,q}(\log(2m))`$ bits per coordinate.

As a separate check on uniformity, replace $s/(qm)$ by a PL function $D$ with

```math
D(r)=\frac{\max(0,r-m+1)}{q}\quad(0\le r\le m),\qquad
D(s+m)=D(s)+1/q .
```

The interpolation to the affine function through this same period rule gives homeomorphisms throughout, by the same strip tiling and strictly decreasing dependence on $h$. After an integer translation the endpoint heights on time cuts lie in $`(3q)^{-1}\mathbb Z`$ and each unit increment is bounded. Only finitely many local patterns remain, including the last interval. This concentrates only the fractional offset. An integral correction of unbounded magnitude still has to be distributed.

[The exact overlay test](overlay.py) clips lifted side triangles against a model exterior with four meridional subdivisions. It accounts for the reversed prism diagonal at the last polygon edge. It checks rational area separately on every source and target triangle, cones each positive-area intersection polygon, reduces vertices by the two periods and checks opposite edge pairing, one cycle per vertex link and Euler characteristic zero. The table uses $`k_i=-d_i`$ as in the script. Entries give affine and ramp results in that order. Piece counts refer to intersection polygons before coning.

| $m$ | $q$ | $k$ | Triangles | Maximum pieces per side triangle | Maximum pieces per exterior triangle | Maximum surface star |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 9 | 0 | 1564 / 1634 | 3 / 4 | 15 / 16 | 22 / 20 |
| 5 | 60 | 1 | 44272 / 43952 | 10 / 10 | 450 / 450 | 22 / 20 |
| 8 | 9 | 24 | 44672 / 44600 | 28 / 28 | 178 / 178 | 22 / 22 |
| 16 | 9 | −32 | 54424 / 54208 | 18 / 18 | 110 / 114 | 22 / 22 |
| 32 | 9 | 96 | 179504 / 179000 | 28 / 28 | 178 / 178 | 22 / 22 |
| 64 | 9 | −128 | 217336 / 216256 | 18 / 18 | 110 / 114 | 22 / 22 |

For the general gluing, split overlaps at all endpoints, identify coincident intervals and take the union of cuts on shared rims. Each coarse triangle on either side gets one collar prism with its original bottom and commonly refined top. Subdivide the lateral rectangles by shared edge rules and cone only within each prism. Boundedly many adjacent prisms each have bounded complexity even above a seam vertex. A final face-poset subdivision, if needed, has a constant factor on tetrahedra and old edges since cell closures are embedded. The resulting triangulation is simplicial. All of these decisions can use simplex indices to break ties. The tetrahedron and old-path lists need $`O_{B,q}(n\log(2n))`$ bits and polynomial bit time. Neither particular marks nor any group action enters the construction.

## Map, integral groups and based data

Map $X$ by inclusion into $W$. On a collar inside the new torus use the attaching map followed first by retraction in the old tube to $J$, then by the contraction through the tree disk. Map the remaining solid torus constantly. This gives a continuous extension. A point in the open exterior off the PL disk image has precisely one preimage with positive local degree, since the first retraction stays in the old tube. Pinching the two punctured summands into their old balls likewise has degree one and is the identity away from the replacements. Both maps fix the old graph. Orient the new solid torus by the gluing so the exterior retains its orientation. Their composition is $p$. This does not require the old two-simplices to survive drilling.

The comparison induces the identity on the common description $`H_1(X;\mathbb Z)/\langle [\mu]\rangle`$ since $`[\lambda]=0`$. The pinch also induces an integral first homology isomorphism. For each $`\alpha\in H^1(M;\mathbb Z)`$,

```math
p_*(p^*\alpha\frown[P])=\alpha\frown[M].
```

The first homology result gives an isomorphism on $`H^1`$. By integral duality the displayed identity proves the isomorphism on $`H_2`$. Connectedness and degree settle the remaining groups.

Choose one basepoint on the old graph and a common path to the boundary. Write $`\Gamma=\pi_1(X)`$ and $`Q(r)=\Gamma/\langle\!\langle r\rangle\!\rangle`$. Van Kampen gives $`Q(\mu)`$ for $W$ and $`Q(\mu\lambda^q)`$ for $P$. Since a parallel contracts in $W$, the identity on the common generators descends to a surjection from the latter quotient onto the former. This is exactly the induced map before the pinch. For any $`\rho:\Gamma\to G`$ with $`g^q=1`$ throughout $G$,

```math
\rho(\mu\lambda^q)=\rho(\mu).
```

Thus restriction to $`\Gamma`$ is injective on each set of representations and the two images coincide. The pinch projects a free product with two factors having only the trivial representation. It too gives a surjection on groups and a bijection by pullback. These arguments preserve images and are natural under target homomorphisms. The same basepoint and the identity on the graph fix all based edge-word evaluations simultaneously. Disjoint simple edge loops stay embedded and disjoint, with length multiplied by at most a constant depending on $B,q$.

For fixed finite targets I checked the algorithms in the vertex labels of a flat connection. Use the convention $`U(i)^{-1}U(j)`$ locally and normalize transports on a rooted spanning tree by vertex changes fixing the root. This gives exactly one representative for each based action.

1. Extend the local vertex potentials of the modified old tetrahedron over its replacement. This gives trivial holonomy on the punctured summands. Elsewhere anchor new vertices in their smallest containing old faces. Use transports between anchors in a common simplex. Flatness agrees on overlaps and old paths telescope. Repeat on simplices of $W$ for the exterior and use projection on refinement collars.
2. On the boundary torus both generators have trivial transport in these data, by the meridian disk and the contracting longitude in $W$. Integrate along a boundary tree, extend the resulting potentials over cap vertices and normalize on the output tree. This is the unique pullback since exterior loops generate the filled group.
3. From any allowed output action read off the products on the embedded old paths and normalize on the old tree. The proved descent ensures the old triangle relations even for pierced triangles. The old graph generates the based group of $M$, giving the inverse without any representation search or independent conjugations.

These use polynomially many table operations. There is no randomness, approximation, transitivity assumption, metric length guarantee or claim of homology equivalence on all covering spaces.

## Replay and formal scope

[Comparison.lean](Comparison.lean) proves surjectivity of the comparison from the null-longitude hypothesis and bijectivity of pullback for a map commuting with both quotient projections. The latter proof uses only the exponent law in the target. It treats arbitrary normal closures of single relators in arbitrary groups, without finiteness or a peripheral commutation axiom. Both `#print axioms` outputs are `[propext, Classical.choice, Quot.sound]`. The group presentations, topological hypotheses, induced maps, placement, size and algorithms are mathematical arguments outside Lean.

Run from the checkout root with Python assertions enabled, Lean `4.19.0` (commit `6caaee842e94`) and the built sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its dependencies.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-hyperbolic
source_dir=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops
pin=16cd85328599ac402bc801c2a307602262507ed1
python3 -B "$d/tour.py"
python3 -B "$d/overlay.py"
git show "$pin:$source_dir/check.py" | python3 -B -
git show "$pin:$source_dir/Slope.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --stdin)
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Comparison.lean"
)
```

The pinned parent replay passed the three source cases, twelve cap triangulations and 48 slope checks. Its Lean replay passed the signed period and lattice arithmetic. The two additional scripts above test homotopy via flat labels and exact overlays of synthetic charges with a model mesh. They do not extract a tangle triangulation, compute real tangle charges or print an entire closed example. A separate implementation check could generate the local tangle and tube templates, compare the cut-chain integer against direct intersection, and glue the resulting torus while recording all final vertex links and old paths. That would test a printer against the construction proved here.

## Attribution and remaining scope

* The [startup report at the original revision](https://github.com/amcnamara/research-complexity/blob/6bfdbd66982430fca1f0c2d8984f2125106141f2/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/reports/2026-12-29-153405-startup.md) proposed the padding and comparison through a common exterior. The [earlier plat transfer](https://github.com/amcnamara/research-complexity/blob/9bc1a91547507683f532e3f278b0e4b334102cbb/branches/high-distance-cover-transfer.md) uses a high-distance branched cover and a rational homology guarantee.
* [Boileau and Wang, Definition 4.1 and Proposition 4.2, p. 800](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-43/issue-4/Non-zero-degree-maps-and-surface-bundles-over-Ssp-1/10.4310/jdg/1214458532.pdf#page=12) already obtain a hyperbolic knot under a stronger condition on a neighborhood of its contracting disk. [Baker, Boileau and Wang, Propositions 2.3 and 2.4, pp. 37–38](https://rendiconti.dmi.units.it/volumi/32s1/02.pdf#page=3) discuss surgery and degree-one integral homology equivalences in towers. [Auckly, Kim, Melvin and Ruberman, v2, Theorem A](https://arxiv.org/pdf/1804.03777v2#page=2) give equivariant hyperbolization by invertible homology cobordism with twisted coefficients. Equivariance of a manifold under a finite group and bijectivity on all based representations into exponent targets are different requirements.
* [Gilmer, Definition 2.2 and Proposition 2.8](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=6) gives the exponent quotient invariant for weak congruence. Here the common generators identify the actual actions and evaluations. [Kegel and collaborators, v2, Proposition 3.5 and proof](https://arxiv.org/pdf/2402.04839v2#page=10) bound topological volume via Myers and size of an ideal exterior triangulation. Here one must price the prescribed preferred filling, the largest closed star and the subdivision of each original edge simultaneously.

I checked the program and historical indexes, semantic and academic searches, bibliographies and available incoming records for simple and totally null-homotopic knots, quantitative hyperbolization, surgery, exponent quotients and homology cobordisms. The local snapshots were arXiv release 316 updated through 29 December 2026, S2AG CS v2 of 10 November 2026 and Crossref-to-arXiv of July 2026. The CS subset excludes many topology papers and restricts citing years to 2020 onward. Comparisons included the published and preprint identifiers where available, including [Gilmer's preprint](https://arxiv.org/abs/math/0612282), the [distance theorem](https://doi.org/10.1007/s00222-012-0395-2) and [equivariant hyperbolization](https://doi.org/10.1016/j.topol.2023.108485). For example the latter DOI had two local OpenAlex citing records while its preprint had no Crossref matches. Citation directions are incomplete and editions were not compared line by line. I checked Myers in a scan and Boileau–Wang through the indexed page of the original, using Baker–Boileau–Wang for the tower comparison. Priority for the simultaneous quantitative construction remains open. The next scientific decision for `sparse` is whether the separate input delivers the claimed family within the same resource bounds.
