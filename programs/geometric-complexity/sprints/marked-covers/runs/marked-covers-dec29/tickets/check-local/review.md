# Independent review of disjoint local five-sheet readings

**Confirmed for the assigned statement.** I checked [`local-loops` at `2e5b175566e938b4b69abae7ea8fb992f900951a`](https://github.com/amcnamara/research-complexity/tree/2e5b175566e938b4b69abae7ea8fb992f900951a/programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops) under the default pin. The input is a specified simple subgraph $G$ on $`n\ge1`$ vertices of a connected simple host $H$ on $s$ vertices of maximum degree at most $D$. A spanning tree and ordered remaining edges are supplied, each with an earlier path of length at most $L$. With $D,L$ fixed, one deterministic polynomial-time construction gives a closed oriented integral homology three-sphere with $`O_{D,L}(s)`$ tetrahedra and bounded vertex stars. It has $`n+|E(G)|`$ disjoint simple marked edge cycles of bounded length. The set of simultaneous moved-sheet readings divided by four on connected five-sheeted covers is exactly

```math
\big\{((x_v)_v,(x_v\oplus x_w)_{vw\in E(G)}): x\in\{0,1\}^{V(G)}\big\}.
```

The level-map hypothesis supplies such a host in linear size. The stable-set face and the **conditional** transfer for the specified common-representative LP and real SDP models both hold. None of the geometry requires a formulation lower bound. A maximum degree bound alone is insufficient information for the linear-size argument here. I give no verdict on the auxiliary worst-case results in `scope.md`, hyperbolicity, metric lengths or a class separation.

The [review record](../../results/check-local.json) contains the immutable test, prior exposure and pin. I knew the prior five reviews in this run, the marked control, sparse objective and the later hyperbolic application. I froze a new adverse test before opening the pinned material for this assignment. I read the result and all nine pinned files. My independent checks include a [closed three-dimensional replay](mesh.md), a proof by element orders [in Lean](Trace.lean) and [tests of transports, layouts and common scores](stress.py).

## 1. Audit of the surgery and the ball exchange

**Which group loses which generator?** Use the sphere-with-holes vertex pieces and spherical cylinders of `routing.md`. Cutting the graph of spaces along non-tree mid-spheres leaves a simply connected tree of simply connected spaces with simply connected interfaces. Rejoining each pair contributes one free generator. Thus $`\pi_1 Y`$ is free on the oriented non-tree edges after contracting the tree. No actual geometric contraction is needed.

Write $X$ for the exterior of all surgery circles $`K_i`$ before filling or removing the tree ball. Choose one path to each peripheral torus. The mid-sphere of edge $`e_i`$ sees exactly one strand of $`K_i`$, no earlier component and possibly later strands. The prescribed arcs for the marks have not been removed, so their intersections with the sphere add no boundary circles. The punctured sphere in $X$ gives a product of conjugates of signed meridians equal to one. The last pivot meridian is therefore trivial. Descending induction eliminates them all, including when other conjugating paths wind around components still under consideration. Van Kampen for restoring the tubes now gives an **isomorphism** $`\pi_1 X\to\pi_1Y`$.

Under that isomorphism any section on the torus of $`K_i`$ is the original core up to basing and orientation. Changing the section only multiplies by a meridian power. Hence the new filling imposes the word $`e_iP_i^{-1}`$ up to conjugacy and inversion. Here $`P_i`$ uses only tree and earlier edges. In ascending order the resulting relations kill all graph generators. No commutative elimination or assumption about a knot tying inside a block is needed. The empty link gives the same conclusion when the host is a tree.

The reserved tree neighborhood is a ball by adding leaf balls with a single joining tube. Its removal from the filled manifold leaves a simply connected piece $W$, since gluing back a ball along a sphere preserves the fundamental group. The same argument applied on both sides of the exchange identifies the new group with that of the product and caps through their common complement. The identification is valid on paths with endpoints at the ports. This last point is essential to the readings.

**Cost at a shared cylinder.** Erase returns in every supplied walk first. A path using a specified cylinder starts in a ball of radius $L+1$ about one endpoint, with at most $`1+D+\cdots+D^{L+1}`$ vertices. At most $D$ pivot edges can start at each such vertex, and the path crosses the cylinder at most once. Add one possible pivot, two reserved strands and one possible tree tube. This bounds every cross section by a constant even with arbitrarily deep dependencies. The incident cross sections at a vertex cost at most a further factor of $D$, plus the fixed root and cap data. A surgery circle visits at most $L+1$ cylinders. Substituting earlier paths recursively into a long tree walk would give a different accounting. On the [ladder](mesh.md) this alternative uses quadratically many steps.

**Literal triangulation.** In a vertex piece use a thin regular neighborhood of the star relative to the incident apertures. Paths in its complement can be found by avoiding the one-dimensional core and pushing out to the collar of the neighborhood. In the product side the corresponding ball and tubes can be handled the same way. With endpoint collars fixed, general position of finitely many polygonal arcs in a three-manifold makes them embedded and mutually disjoint. This holds also for parallel copies of the same based excursion. Small perturbations fix ends and the required path classes.

The bounded data include the matchings of ports, orientations, all strand orders, all curve visits and whether a hole or either root cap is present. Each case can be built once by rational PL constructions in the fixed blocks, or by enumerating rational paths and tubes inside the specified neighborhoods. Clearance exists by the preceding argument. The enumeration has constant cost for each fixed pattern. Normal disks with specified frames can be joined over intervals. Around a surgery component choose the same frames at common cuts, giving a section of bounded complexity with no global framing search.

At the two tree balls match the vertices of the tree first. A sphere with holes admits an orientation-reversing map matching prescribed holes and a finite set of interior ports. The two boundary maps on the ends of a tube extend over its annulus since they have compatible degrees in product coordinates. Choose once per local case. In particular no single sphere with a growing set of ports has to be meshed from scratch. Prescribe common rim subdivisions first, then the face subdivisions, with ports as vertices. Extend across bounded blocks by relative triangulation, for instance by triangulating cut polyhedra and using boundary collars for common refinements. At a rim the incident blocks are those meeting one local cut and possibly the filling of that tube. Separate apertures, ends and cuts do not identify points through a whole chain. A simplex closure remains embedded and the star of every vertex meets boundedly many bounded pieces. An order-complex subdivision if needed costs at most $24$ tetrahedra per tetrahedron and two edges per old edge.

There are $`O_D(s)`$ pieces and each mark uses one local block or two end blocks and two one-cylinder paths. These paths can be printed directly, with at least three edges per cycle. Tree basings never enter the mark lists. Fixed choices and index tie breaks suffice. The lists cost $`O_{D,L}(s\log(2s))`$ bits. The case $s=n=1$ allows a single ball, no tree tubes, one singleton and the two extra holes.

## 2. The simultaneous reading test

Tree gluing of the punctured spheres in the product construction gives a genus-zero surface $F$ with $n+2$ holes. In the product write $m$ for the common oriented fiber, $c$ for the final boundary word of $F$. In integral first homology each knot exterior contributes only its meridian, identified with $m$, and its longitude is zero. The surface boundary sum kills $c$. The filling then kills $m$ with coefficient one. There is no cycle in the gluing graph of product and terminal pieces. The exchanged space therefore has zero integral first homology and is a homology sphere by orientation, connectedness and duality.

Every five-sheet representation lands in $`A_5`$ by sign. If $m=1$, on each cap the equations $`a^3=b^5`$, $`m=a^{-1}b^2`$ give $`b^6=b^5`$, so $a=b=1$. All surface boundaries then die by the surface relation and no transitive action results. For a connected cover $`m=c^{-15}\ne1`$. Even permutations on five letters have cycle types identity, two disjoint transpositions, a three-cycle or a five-cycle. Thus $m$ is a double transposition.

Here is a check avoiding any lookup of centralizers. Write $`h=a^3=b^5`$. Since the exponent of $`A_5`$ divides $30$, $`h^{10}=h^6=1`$, hence $`h^2=1`$. If $`h\ne1`$ both $a$ and $b$ have even order and therefore square to one. Then $a=b=h=m$. If $h=1$ the other possibility is immediate. In the [peripheral convention of Cornwell, v5, §5.1, p. 14](https://arxiv.org/pdf/1303.4943v5#page=14), take $p=3,q=5,s=-1,r=2$ in $rp+sq=1$. The longitude $`a^3m^{-15}`$ is therefore exactly $1$ or $m$, unchanged by inversion.

**The two routes must agree.** Join the two ports at each end to one local point in their small boundary disk. Because $W$ is simply connected the two between-end paths now agree up to homotopy relative to their ends. They can be replaced in a calculation by the same boundary path, and hence by a path through the old tree ball. In the product, transport along such a path carries the oriented fiber to the oriented fiber. Changes of access paths within a product piece fix that fiber under conjugation. If local frames see meridians $`m_v,m_w`$, there is thus a single transport $t$ with $`t m_w t^{-1}=m_v`$. The permutation whose support enters the pair reading is

```math
l_v(t l_w t^{-1})^{-1},\qquad l_i\in\{1,m_i\}.
```

The support size is four exactly when the two bits differ and zero otherwise. A test with two *different* transports isolates the issue. Use $t$ outbound and $`m_w t^{-1}`$ back. Both identify the meridians correctly, yet even two inactive readings now give $`m_v`$. Merely checking the conjugation of each meridian separately would admit this error. The sphere exchange excludes it.

**Realization.** For $m=(12)(34)$ and $u=(12345)$, using rightmost-first permutations, the active pair $`a=um,b=u^3`$ satisfies the cap equations and is transitive by the five-cycle. The inactive pair is $a=b=m$. All cap boundary images are powers of the same $m$, so the surface product and final filling are equivalent to odd parity across all caps. The unmarked cap supplies the unique extra bit making this hold. There is always a transitive cap, even when all marked bits vanish. The resulting homomorphisms give connected covers, and relabeling cannot change moved-sheet counts. This proves equality of the entire response set. No multiplicity assertion is needed.

## 3. Levels and limits of the application

Let $`\Delta`$ bound all horizontal degrees including $G$, let $f$ bound each projection fiber, and let $r$ bound the distance between images of adjacent vertices. Use disjoint levels with a separate copy of $G$ at the top. Even a non-surjective parent map gives a spanning tree of vertical edges. Every vertex has a unique chain down to the unique root, and each vertex other than the root has exactly one parent. Horizontal edges are inserted bottom up. Go down once, use a shortest path between the images, and go up once. Coincident images give just a two-edge path. Horizontal disconnection causes no problem because the promised distance is finite. Thus

```math
s=n+\frac{g^{i+1}-1}{g-1}\le n+\frac{g}{g-1}g^i,\quad
D\le\Delta+1+f,\quad L\le r+2 .
```

Breadth-first search with fixed ordering computes the paths in polynomial time. This also works for $i=0$. The constant in $s=O(n)$ uses the given size bound on $`g^i`$. No iteration of the distance bound across successive levels occurs.

For the particular application I compared [Pelleriti and Pokutta v1, Appendix E, pp. 61–62](https://arxiv.org/pdf/2612.35578v1#page=61) with [Definition B.6 and the construction on pp. 39–41](https://arxiv.org/pdf/2612.35578v1#page=39). The following uses only the printed incidence pattern.

* Keep the graphs before the final fixed number $j$ of squarings. There are $g$ children per cloud. The middle rotation of a zig-zag step projects to two parent steps and the two cloud steps project to stays. Forgetting loops and repeated edges for distances preserves the bound.
* With the Appendix E local parameter written as $a$, each left vertex has $6a$ blocks of $k$ rows. Project a block assignment to that left vertex. Separate left and right variable sets at each site imply that disagreement on a shared variable either gives equal projections or a common right endpoint. In the latter case the projections are within $`2\cdot 2^j`$ steps of one another in the unpowered level. Repeated ports add no distance. With at most $6k$ variables per block and $6k$ occurrences per variable, the degree is bounded by $`(6k)^2 2^{6k}`$.
* There are at most $`A=6a\,2^{6k}`$ assignments per site. For final order $N$ the largest-index rule gives $`A g^i\le N\lt A g^{i+1}`$. Distributing the isolated padding vertices cyclically leaves at most $A+Ag$ vertices per site. These isolated vertices carry marks and may be assigned arbitrary bits. The parity cap is separate.

This verifies the required layout for that choice of construction parameters. I did not reprove the lower bound or audit its claimed formalization. A theorem asserting hard graphs only existentially without linking them to this layout would leave a missing implication.

## 4. The exact face and a two-sided score check

At a response $`d_v=x_v`$ and $`d_{vw}=x_v\oplus x_w`$. Thus $`z_{vw}=(x_v+x_w-d_{vw})/2=x_vx_w`$ with inverse $`d_{vw}=x_v+x_w-2z_{vw}`$. All $z$ coordinates are nonnegative throughout the convex hull. Maximizing $`-\sum_e z_e`$ gives zero. Every positive-weight term in a maximizing convex combination must be supported on an independent set. Every independent set occurs. The face therefore projects onto precisely $`\mathrm{STAB}(G)`$, also for an edgeless graph where it is the whole polytope. This is the classical Boolean quadric face [described by Laurent, Poljak and Rendl, §4.2, pp. 235–236](https://pure.uvt.nl/ws/portalfiles/portal/1215879/Connections.pdf#page=11).

For the signed scores one can choose the **same repair for all weight sets**. For each binary support $U$, pick the lower-indexed endpoint of every induced edge and let $R$ be the union of the picks. Write $`I=U\setminus R`$ and $`b=|E(G[U])|-|R|`$. Then $I$ is independent and $`b\ge0`$. For every $W$ simultaneously,

```math
f_W(U)=|U\cap W|-|E(G[U])|
       = |I\cap W|-b-|R\setminus W| .
```

This proves equality of the two maxima, including the zero maximum for empty $W$. Maximizing supports need not all be independent. With one edge and both endpoints weighted, choosing both ties with choosing either endpoint.

Suppose one affine-score formulation for responses has factor $`\alpha\ge1`$ with exact scores at fixed representatives. Retain the entire region and the same affine functions, designating only the representatives of independent supports. This gives the stable-set formulation of the **same size**. The required upper bound carries over by equality of the maxima. No intersection of an approximate region with an exact face is used.

As an independent check of how much this particular score model retains, the implication also reverses with small overhead. Given stable-set representatives $`p_I`$ and affine objectives $`L_W`$, append $n+1$ nonnegative variables $`t_0,(t_v)_v`$. Use

```math
(p_I,b,\mathbf 1_R)\quad\text{for support }U,\qquad
L_W(p)-t_0-\sum_{v\notin W}t_v\quad\text{for the score}.
```

The identity gives exact representative values, and the subtractions preserve the upper bound on the entire product region. For the real SDP add a diagonal block and set off-block entries to zero. Under the stated conventions the signed-response cost lies between the stable-set cost and that cost plus $n+1$. This deduction is about the listed affine scores and their representatives. It gives no reverse bound for exact projection onto the entire hull. Compare the general slack correction in [Braun, Pokutta and Roy v3, Definition 3.1 and Theorem 3.2](https://arxiv.org/pdf/1512.04932v3#page=14).

**External implication.** [Pelleriti and Pokutta, arXiv:2612.35578v1, 21 December 2026, (B.1) and Theorem B.1](https://arxiv.org/pdf/2612.35578v1#page=38) is the external preprint S1. The stated lower bound for its deterministic family at each fixed factor gives $`\exp(\Omega_\alpha(N))`$ LP inequalities or real SDP order for the signed response scores. The number of tetrahedra is $`\Theta_\alpha(N)`$ by the upper bound and distinct singleton vertices, so the exponent also scales linearly in tetrahedra. At factor one an exact lift supplies the representatives by taking preimages and composing objectives with projection. There is no inference for score-dependent representatives, arbitrary additive shifts in ratios, virtual formulations or general algorithms.

## 5. Reproduction and attribution

Run from the repository root with assertions enabled. [The mesh notes](mesh.md) describe what is computed on the tetrahedra. Lean used the repository toolchain `4.19.0` at `6caaee842e94` and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with its built dependencies.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/check-local
python3 -B "$d/ladder.py"
python3 -B "$d/actions.py"
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Trace.lean"
)
```

* The three closed ladders passed the link, orientability, integral homology, incidence and simplicity tests. Twenty-four actions on these meshes passed edge consistency, connectivity and every simultaneous reading. This is a finite specialization of the ball exchange. I did not implement an arbitrary-host mesh generator.
* The independent frame test used all local permutations and all centralizing choices for the connector, giving $460800$ successful pair checks. All $115200$ deliberately mismatched return paths failed the zero reading. I checked both parity choices for each assignment on a triangle with pendant edge and isolate and on a singleton.
* Six level tests through $12287$ host vertices included collapsed edges, disconnected levels, unused parents and long projected steps. The largest sampled cross-section load was $48$ with maximum sampled degree $13$ and path length seven. All $1099$ labeled simple graphs of orders one through five passed $1065508$ score evaluations, with $29334$ non-independent maximizing triples of graph, weight set and support.
* [Trace.lean](Trace.lean) derives the even cycle possibilities from permutation sign, support size and cycle-type arithmetic. `filling`, `cap` and `pair` prove the nontrivial meridian conclusion, the longitude dichotomy and the support identity with one shared connector. Each `#print axioms` gave `[propext, Classical.choice, Quot.sound]`. The group presentations, common transport, topological and convex arguments and S1 are outside the formal statements.

For the pinned replays I used the following commands.

```sh
set -eo pipefail
pin=2e5b175566e938b4b69abae7ea8fb992f900951a
parent=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops
git show "$pin:$parent/check.py" | python3 -B -
for stem in Elimination Penalty; do
  git show "$pin:$parent/$stem.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --stdin)
done
git show a5aaee55e9f1cfc20e8d7f804727ce1673a881d6:programs/geometric-complexity/probes.py | python3 -B -
```

The parent graph, permutation-routing, projection and basing checks passed. Its two Lean files proved conditional elimination and penalty statements, with the same axiom list for all five declarations. The historical control reproduced $15$ cap tables, $254$ response vectors and $1099$ face checks.

**Prior work.** The [opening control](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/programs/geometric-complexity/PROBES.md) and [earlier cap computation](https://github.com/amcnamara/research-complexity/blob/a5aaee55e9f1cfc20e8d7f804727ce1673a881d6/branches/unmarked-icosahedral-fillings.md) already supply the parity and peripheral ideas. [Kuperberg and Samperton, Corollary 1.3](https://arxiv.org/pdf/1707.03811v1#page=2) treat existence of covers on varying input manifolds. [Adiprasito, Lackenby, Souto and Yashfe v1, Theorems 22 and 43](https://arxiv.org/pdf/2509.06275v1#page=28) give controlled thickenings and linear-size spheres from suitable collapsible complexes. [Claim 52](https://arxiv.org/pdf/2509.06275v1#page=33) concerns the graph telescope collapse. Here the disks attached to $`e_iP_i^{-1}`$ likewise admit reverse free-edge deletion after erasing returns. The check specific to this problem is the preservation of the two simultaneous routes at each pair through a labeled ball exchange with the cap dictionary.

I searched the program, history and semantic paper indexes and the wider academic graph for marked covers, torus-knot surgery, graph thickenings, homology spheres, Boolean quadrics and formulation reductions. The snapshots were arXiv release 316 through 29 December 2026, S2AG CS v2 of 10 November 2026 and Crossref-to-arXiv of July 2026. I checked primary passages, references and citing records under available preprint and publication identifiers, including [Cornwell](https://doi.org/10.1112/jtopol/jtu016), [Kuperberg and Samperton](https://doi.org/10.2140/gt.2018.22.3623), [Laurent and collaborators](https://doi.org/10.1007/BF02614436) and [strong reductions](https://doi.org/10.1007/s10107-018-1316-y). The stored Semantic Scholar records for S1 showed two citations and 74 references. For the thickening paper the Semantic Scholar cache had zero incoming items and OpenAlex had two. The CS subset has a citing-year cutoff of 2020, some identities including Cornwell lacked useful local citation coverage, and editions were not compared line by line. Priority remains open.

**Next test.** For the specific application, check that any later change of hard graph family still supplies bounded projection distance and fibers. For general bounded-degree graphs, a distinct question is whether a sufficient local routing condition can dispense with the ordered paths while still forcing equality of both connector transports.
