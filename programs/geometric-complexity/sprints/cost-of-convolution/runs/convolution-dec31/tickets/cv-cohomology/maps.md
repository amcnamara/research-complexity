# What the labeled restriction maps cost

**Author result for the transfer obligation.** Fix the row names across every point, segment, crossing, intersection and convex hull. For the relative face maps below, all labeled Euler tests already determine the whole diagram of cohomology groups and arrows. Requiring the arrows in addition to these data costs **zero** further rows. With only the full set of labels retained, a single hidden interval makes even the homotopy diagram depend, up to equivalence, on three cases and the boundary dimension. With variable subsets of labels, the matrix of ranks of restriction maps can be an identity of order $`2^r`$ on $`20r`$ genuine facets, with every group compared one-dimensional. This rules out charging an expanded matrix its rank, even for maps between groups of fixed size.

These are negative tests for a proposed inference. The cost of forcing specific labeled incidences in **every** redesigned pair for the correlation polytope remains open.

## Observations in the original product

Use [the audit notation](audit.md) and the [fixed model](../../../../TRANSFER.md) of `7c990686a1fd97d7e9d01037c810354f34c901fd`. Count $a$ rows on the negative lift $B$ and $b$ on the positive lift $A$, with arbitrary real coefficients and free equations. Let $J$ index the negative inequalities except those tight throughout. A mask $`S\subseteq J`$ selects a union of marked faces. A possibly empty set $`I\subseteq J`$ prescribes the common face $`B_I`$ of equality in all its rows. Keep $`B_\varnothing=B`$.

A window $P$ is a compact convex polytope in translation space. Allow points and the empty set. Work before projection with the following closed spaces.

```math
\begin{aligned}
 D_{P,I} &= (A\times B_I)\cap f^{-1}(P), \qquad f(a',b')=U(a')-W(b'),\\[0pt]
 L_{P,I,S} &= \bigcup_{j\in S}D_{P,I\cup\{j\}},\\[0pt]
 e_P(I) &= {\bf 1}_{D_{P,I}\ne\varnothing}
 ={\bf 1}_{P\cap T_I\ne\varnothing},\qquad T_I=U(A)+(-W(B_I)).
\end{aligned}
```

Use inclusion of pairs for $`P\subseteq P'`$, $`I\supseteq I'`$ and $`S\subseteq S'`$. Relative cohomology goes in reverse. When $I$ is omitted take it empty. A crossing gives actual arrows from the intersection into either segment and from each segment into the convex hull. Distinct point fibers have no automatic inclusion into each other. Nothing in this test assigns a new transport between them. All windows and sublists use one pair and the same labels.

## Simultaneous determination by the Euler data

For **any** bounded presentation, even one with the wrong sum, the following data determine one another, up to natural isomorphism for the groups and maps.

1. Every $`e_P(I)`$.
2. Every raw $`g_P(S)=\chi(D_P,L_{P,S})`$, with $S$ arbitrary.
3. The diagram of all $`H^*(D_{P,I},L_{P,I,S};k)`$ with the indicated arrows.

Indeed, (3) gives (2) directly. For (2) to (1), inclusion–exclusion and convexity give

```math
 g_P(S)=\sum_{I\subseteq S}(-1)^{|I|} e_P(I).
```

The empty mask detects the closed part. The final coefficient for each nonempty $S$ is a unit, so increasing cardinality determines all entries. This argument uses all labeled masks. The single signed indicator of the target does not supply them. If the data are available on all points, they also specify $`T_I`$ and hence the hits for every window. Knowing only data at the ends of two segments would omit intersections occurring in their interiors.

For (1) to (3) fix the order of the labels once. Use a cochain complex with term in degree $t$ given by

```math
 \bigoplus_{\substack{K\subseteq S,\ |K|=t\\ e_P(I\cup K)=1}} k .
```

The arrows in the differential insert one label with alternating sign, using the identity when the target is present. For restrictions to a smaller window, tighter face and smaller mask, discard indices outside the new mask or absent on the new face and window. Every remaining coordinate gets the identity. These rules commute on both routes around every square. Duplicated faces have distinct indices. If a selected row is already imposed on a nonempty face, the pair is equal on both sides and its complex is acyclic.

Here is why this computes the **maps**. On the original compact product use the augmented closed-cover complex, in degree zero the constant sheaf extended by zero from $`D_{P,I}`$, then the sum of the corresponding sheaves for the single marked faces, then the double intersections and so on. Its stalk on the removed part is the augmented simplex on the active labels and is exact. Away from that union only the degree-zero term can remain. Extension by zero from the complement in the face therefore maps quasi-isomorphically to the complex. Taking derived sections computes the relative pair. All terms are acyclic for sections by compact convexity or emptiness. Constants restrict to constants on every surviving intersection. The natural comparison to derived sections gives precisely the above cochain diagram, including all composites. This also treats inclusions into larger unions of faces using the usual closed-cover resolution.

Equivalently, leave the window variable free and use $`A\times B_{I\cup K}`$ for each term upstairs. Since $f$ on the compact product is proper, the constant-to-fiber map identifies the direct image of each term with $`k_{T_{I\cup K}}`$, with no higher image. These identifications commute with closed restrictions. Thus the sheaf complex uses the same signed restrictions on the domains, including boundary specializations. This proves more than equality of stalk dimensions. For a finite union of compact polyhedral windows one can also cover by convex pieces, using their common intersections as windows and the same closed-cover argument. No convexity is asserted for the union itself.

It follows that, for any realizable prescribed data with **fixed labels**, the set of achievable pairs of row counts for (1) equals that for (1) together with the induced maps. This is equality for each presentation, hence also under minimization. Incompatible arrows have no realization at any cost. This is a mathematical equivalence of observations. Expanding the complex can take exponentially many summands and yields no bound on representation size in the other direction. The argument also works with extra closed face labels on the positive side if the corresponding joint hits are included.

## Full boundary over crossing windows

Assume the sum identity $`R=C+Q`$. Write $`N_P`$ for the nerve of all marked faces in $`D_P`$ and $`N_B`$ for the nerve on $`\partial B`$.

**Trichotomy.** If $`P\cap T_\varnothing=\varnothing`$, the pair and nerve are empty. If $`P\cap C\ne\varnothing`$, the nerve equals $`N_B`$ since every $b'$ is available at a point of $`P\cap C`$. All other windows have a nonempty **contractible** nerve. The last claim strengthens the acyclicity in the audit.

To prove it, write $w$ for the linear part of $W$ on the direction space of $B$. In the last case put

```math
 V=(B-B)\cap w^{-1}(C-P), \qquad
 Z=\{(v,u):v\in V,\ u\in\partial B,\ u-v\in B\}.
```

Differences here are Minkowski sums with the reflected set. The set $V$ is compact convex, avoids zero, and is nonempty by $`P\cap(C+Q-Q)\ne\varnothing`$. Cover $Z$ according to the marked rows tight at $u$. The cover has nerve $`N_P`$. Indeed $`x+W(u)=c+W(u')`$ with $`x\in P`$, $`c\in C`$, $`u'\in B`$ is equivalent to the difference constraint with $`v=u-u'`$ and appropriate $x,c$. The left condition is exactly availability of $u$ since $`U(A)=C+Q`$. This holds with every sublist tight. All intersections in the new cover are compact convex when nonempty.

For a fixed $`v\in V`$, let $`K=B\cap(B+v)`$. It is nonempty. On each line parallel to $v$ through a point of $K$, the forward endpoint of the chord of $B$ lies in $K$. For $`u\in K`$ the time to this endpoint is

```math
 \tau(u)=\min_{i:\,n_i(v)\gt0}
 \frac{h_i-n_i(u)}{n_i(v)},\qquad B=\{u:n_i(u)\le h_i\}
```

in affine coordinates on its hull. There is a positive denominator by boundedness. The time is continuous for **fixed** $v$. The segment from $u$ to $`u+\tau(u)v`$ stays in $K$ because subtracting $v$ keeps it between $`u-v`$ and the endpoint. For $`u\in K\cap\partial B`$ with positive time, a tight proper row has $`n_i(v)\ge0`$ by $`u-v\in B`$, and $`n_i(v)\le0`$ by the forward move. It stays tight. Thus straight motion retracts $`K\cap\partial B`$ onto the forward endpoints. Their projection along $v$ is a homeomorphism onto the projection of $K$ by compactness and uniqueness on each line. This proves that all the fibers of $`Z\to V`$ are nonempty and contractible, including chords of length exactly one in $v$ units.

We need no continuous choice of exit time as $v$ varies. This is a PL map of compact finite polyhedra. The contractible point inverse theorem gives a homotopy equivalence. Specifically, [Waldhausen, Jahren and Rognes, Spaces of PL Manifolds and Categories of Simple Maps, Definition 2.1.1 and Proposition 2.1.2](https://www.mn.uio.no/math/personer/vit/rognes/papers/plmf.pdf#page=26) gives weak equivalence for a map of finite simplicial sets with contractible point inverses. For applicability, take a polyhedral complex on the source, triangulate the target compatibly with the projected faces, and cut the source by inverse images of the target simplices. A new vertex must project to a target vertex. Otherwise in the minimal original face containing it a short two-sided segment along the minimal image simplex lifts through it, since the point is relatively interior to that original face. Triangulate the cut cells by a common pulling order with no new vertices and order vertices compatibly with projection. The resulting finite ordered complexes give the simplicial map. Finite polyhedra have CW type, so weak equivalence suffices. Now $Z$ is contractible since $V$ is. Apply the [closed convex nerve comparison](audit.md#removed-part) to $Z$ and then to the removed part upstairs. This proves the trichotomy. For $`d=0`$, the third case never occurs and $`N_B`$ is empty.

**All inclusions at once.** Full relative groups on the third case vanish. On the second case the restriction from the pair over $B$ with its boundary, by projection to $B$, is an isomorphism. On the closed spaces both sides are contractible, and on the boundaries the projection induces the identity on the full nerve by the natural two-arrow comparison. For a point $B$ use the empty boundary directly. Hence every map between windows meeting $C$ identifies the same orientation class in degree $d$.

There is also a statement about the diagram of spaces beyond these groups. Replace $B$ by $`B\times[0,1]`$ and forget the new coordinate under $W$. This costs two rows, preserves both visible bodies and $`T_\varnothing`$, and raises $d$ by one. A fixed new endpoint label now belongs to every nonempty window nerve. Compare the full nerve diagram to the diagram sending windows in the first case to the empty space, exterior windows in the third case to that one vertex, and windows meeting $C$ to the entire new boundary nerve. The inclusions give a **single natural transformation** into the true diagram. It is an objectwise homotopy equivalence by the trichotomy. The entire new boundary nerve can in turn be replaced by a fixed pointed sphere $`S^d`$ using one homotopy equivalence and the image of the chosen vertex.

This models the full diagram of arrows from removed part to closed part, up to zigzags of objectwise homotopy equivalences. Collapse each nonempty closed part to a point and use the natural nerve blowup on the removed parts. The inclusion of the removed part is a polyhedral cofibration, so homotopy cofibers also preserve this comparison. In particular the hidden interval removes any extra attachment to the inside sphere from the **full** exterior diagram, apart from the stated data. It gives no labeled contraction of every submask. For example, masks ignoring both new endpoints retain all old maps by projection off a closed interval.

**A check on coherence.** The attachment can be nontrivial before this change. Take $`R=Q=B=A=[0,1]^2`$ with identity maps and $`C=\{0\}`$ (eight rows). Use the four edges and corners of $`[-1,1]^2`$ as exterior windows, with the entire square as upper window. In the boundary nerve, a four-cycle, an edge window gives the closed star of the opposite side label, and a corner window gives the edge joining the two corresponding labels. For instance, a displacement with first coordinate one forces the first negative coordinate to zero, and displacement $`(1,0)`$ allows that whole side.

Glue the four stars with a cylinder on each corner edge joining its copies in the two neighboring stars. This is the homotopy colimit of the corner-to-edge arrows. Projection to the full nerve sends each cylinder constantly in its time coordinate. Travel between the two incident edge midpoints through the central vertex of each star and traverse each connecting cylinder at its midpoint in the edge coordinate. The resulting loop maps once around the four-cycle. Thus the exterior-to-interior map on this gluing is not null-homotopic, despite the contractibility of each exterior term. After the hidden interval the natural comparison above makes it null. This checks why separate contractions at each window would have been insufficient.

## Equal Betti numbers and exponentially many independent map tests

For a finite selection of inclusions $`P_i\subseteq H_i`$, masks $`S_j\subseteq J`$ and a common degree $t$, put

```math
 M_{ij}=\mathrm{rank}_k\left(
 H^t(D_{H_i},L_{H_i,S_j};k)\longrightarrow
 H^t(D_{P_i},L_{P_i,S_j};k)\right).
```

These are ranks of actual restriction maps. Repeating a mask repeats its column. Hence $`\mathrm{rank}_{\mathbb Q} M\le 2^{|J|}\le 2^a`$. A forced identity of order $N$ costs at least $`\lceil\log_2 N\rceil`$ negative rows. An exponential identity can indeed cost only logarithmically many **total** rows, even with no duplicate or redundant rows.

### One factor

In coordinates $`(x,y,z)`$ take

```math
\begin{aligned}
 B=\{(x,y,z):\;&0\le x\le1,\quad -1\le y\le1,\\[0pt]
 &\max(-x,x-1)\le z\le\min(1+x,2-x),\\[0pt]
 &z+y\le7/4,\quad z-y\le7/4\}.
\end{aligned}
```

All ten inequalities are facets. [The certificate](control.py) gives a point strict in every other row for each, plus a common interior point. Take identity lifts $`Q=B`$, $`C=B`$, $`R=A=2B`$, with $`B+B=2B`$ by convexity. Thus the same pair works for every signed real objective and every tie, at twenty rows.

For $`j\in\{0,1\}`$ select the two side facets $`y=\pm1`$ and the low and high facets at end $j$. These are $`z=-x,1+x`$ at end zero and $`z=x-1,2-x`$ at end one, respectively. Write $`S_j`$ for this mask. In the full nerve on this mask the low facet joins the two disjoint sides. The high facet is isolated because $`z\ge1`$ there but $`z\le3/4`$ on the sides. Low and high are disjoint. Thus the nerve is a two-edge path and a point.

Consider translation $`(t,0,0)`$ along a diameter with center $`t=1/2`$ and the following two small windows.

```math
 E_0=[7/4,15/8],\qquad E_1=[-7/8,-3/4].
```

At the center all of $B$ is available. For $`t\in E_0`$, a negative point must have $`x\le1/4`$ by $`x+t\le2`$, so neither end-one low nor end-one high facet can occur. For $`t\in E_1`$ we get $`x\ge3/4`$, excluding both end-zero facets. At the near end $i$ the three points $`(i,-1,0),(i,1,0),(i,0,1)`$ are feasible for all $`t\in E_i`$. Check the endpoints and use convexity. They witness all maximal simplices on the selected mask there.

Consequently restriction from a window containing the center and the small window to that small window gives the following matrix, indexed by end $i$ and mask $j$. Both endpoint pairs have just one relative class, in degree one. Indeed relative degree one equals reduced degree zero of the removed nerve by the natural exact sequence of the pair. When $`i=j`$, the full masked nerve survives and the two components stay separate. When $`i\ne j`$, only the two side vertices remain. Both map into the same component of the larger nerve, so the pullback modulo constants is zero.

```math
 M=\begin{pmatrix}1&0\\0&1\end{pmatrix}.
```

### Crossing diameters in the product

Use the Cartesian power of order $`r\ge1`$, with $`10r`$ negative rows and $`10r`$ positive rows. For each word $`i\in\{0,1\}^r`$ take the diameter $`H_i`$ with all $y,z$ displacements zero and

```math
 t_\ell=1/2+(-1)^{i_\ell}s,\qquad -11/8\le s\le11/8 .
```

Its subwindow $`P_i`$ uses $`5/4\le s\le11/8`$. Complementary words use opposite ends of the same diameter. Different unoriented diameters cross at the common center. Column $j$ uses the union of the coordinate masks $`S_{j_\ell}`$ on the fixed rows.

The common parameter $s$ introduces no hidden independence assumption. On the large window every feasible product face occurs at the center. On the small window all surviving factor intersections have witnesses at **every** allowed $s$ by the three displayed points. Hence the masked nerves are joins of exactly the factor nerves and each inclusion is the join of the corresponding inclusions. Equivalently, restrict to the center and one small-window endpoint to get the factorwise nerves, with the same labeled arrow from the small nerve to the full one.

For clarity, the relative complex above tensors directly. Each subset of the ordered product mask splits uniquely into coordinate subsets and its degree is the sum of their cardinalities. It occurs exactly when each factor subset occurs, including the empty subsets. In block order the alternating sign is the tensor differential sign. Restriction is the tensor of the factor restrictions. Künneth over a field gives a single class in degree $r$ on both sides and the product of the scalar map ranks. Thus $`M`$ is the identity of order $`2^r`$. Even taking one representative per unoriented diameter and the same column representatives gives order $`2^{r-1}`$.

The $`20r`$ price rules out every polynomial upper bound in the displayed row count on this rank statistic. Redesign to the same $`C=B^r`$ with one point as negative body and the original $`10r`$ rows of that product as positive description. All objectives and ties are preserved. Now there is no negative boundary and all of these positive-degree ranks vanish. These are bounds on exhibited prices, with no assertion about the optimum. Direct products of this control can also add the pattern to other product targets, which would still not force it under redesign.

## Accounting and missing implication

One pair is fixed for all signed real objectives, including all ties. All row counts include both sides and permit arbitrary common additions and complete redesign. The topology uses bounded lifts. To apply a universal test to virtual descriptions with arbitrary unbounded fibers, one may pass to the bounded real slack lifts of [B of the proposal](../../../../TRANSFER.md) at cost at most $`a+b+2`$. Indeed slack coordinates discard only lineality killed by the bounded visible projection, and a single sum cap can retain one slack representative per visible vertex. If a hidden interval is also used, the total is at most $`a+b+4`$. These changes can alter labels. A lower hypothesis for a particular bounded representative does not automatically survive either operation. There is no rational conversion claim here.

In particular, a rank threshold $`N(n)`$ for some such table in **each** bounded exact presentation would force $`a\ge\log_2 N(n)-1`$ in the original virtual pair, counting the negative cap. To improve the [reviewed floor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` by this estimate on its own would require $`\log_2 N(n)=\omega(D\log D)`$ for all sufficiently large $n$, where $`D=n(n+1)/2`$. Even this formulation needs care. A direct expensive positive description with a negative point admits no such large table. A useful implication must instead force large **positive** cost or the large table. The price of the latter is logarithmic in general. To exclude every polynomial via this dichotomy the guaranteed lower price on both alternatives must exceed every polynomial, with the corresponding length quantifiers.

For example, on a positive-dimensional target of dimension $D$, the virtual positive side always needs at least $`D+1`$ rows. In slack coordinates its affine hull has dimension at least $D$. Equality with the number of rows would give the whole orthant, whose bounded affine image must be a point. Thus a forced identity of order $N$ in a bounded representative obtained by the caps costs at least $`D+\lceil\log_2 N\rceil`$ total original rows. The reviewed count gives a stronger positive floor for correlation.

The data equivalence does not prove the needed dichotomy. It removes a separate charge for fitting the maps after all labeled incidences have been fitted. The controls show why a high-rank table observed on one presentation, or the failure to extend individual contractions, supplies neither alternative. An obstruction in the simultaneous realizability of the labeled domains by actual faces could still work. The audit leaves that obligation open. There is no unrestricted improvement, independently reviewed quantitative transfer, or inference to an algorithm.

## Verification and prior art

* **By hand.** The proofs use sheaf and polyhedral topology as specified above and in [the separate audit](audit.md). The two-row comparison uses natural maps from [Bauer et al., Theorem 3.9](https://arxiv.org/pdf/2203.03571v6#page=23) and the finite PL point-inverse result cited above. The latter use is only for the contractibility strengthening. The cochain and rank arguments are independent of it.
* **Finite control.** Run `python3 -B control.py` in this directory. It checks strict facet witnesses, incompatibilities by linear combinations, witnesses at the ends of the two small intervals, restriction modulo constants, and the scalar product tables through order 64. The interpolation argument, the exclusion of far facets on an interval, and identification with topology are hand proofs.
* **Formal coverage.** [Incidence.lean](Incidence.lean) checks injectivity of the signed subset sum on integral tables, the distinct-mask price of an identity subtable, and the product of the single-coordinate scalar ranks. All three declarations report only `propext`, `Classical.choice` and `Quot.sound` on the pinned Lean 4.19.0 at trust level zero. The hypotheses include the numerical formulas. Geometry, Künneth, the general matrix-rank estimate, naturality and all sheaf results remain outside Lean. Replay from the repository root with the existing sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-cohomology
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$d/Incidence.lean"
```

The [sprint comparison](../../../../LITERATURE.md) and [search record](../../../../SEARCH.md) already separate the classical Euler identity from sheaf convolution. The closed-cover comparison and inclusion–exclusion here are standard. [Holmsen and Karasev, Lemma 2.1 and Theorem 6.2](https://arxiv.org/pdf/1509.08783#page=3) study the difference $`A\setminus(A+B)`$ and a converse for an open body. [Bui and Karasev, Theorem 6.1](https://arxiv.org/pdf/1806.10937#page=9) use acyclic contact with the **larger** body's boundary for translates contained in it. Our auxiliary set is $`\partial B\cap(B+V)`$ for varying nonzero differences, on the **summand** boundary. The shared incidence projection method is related. Neither comparison is used as a row bound.

For coverage I checked the primary arXiv editions and version histories of the three sources in D (Bauer et al. v6, Kashiwara–Schapira v3 and Benchoufi v3), and the cited topology statements. I searched published program evidence for convex nerves and common optimizer covers, the semantic index for labeled nerve cohomology, and the local academic views for functorial nerves, convex sheaf convolution, strong convexity and Minkowski summands. I compared citations and references for arXiv 2203.03571, 1805.00349, 1705.00955, 2604.23872, 1509.08783 and 1806.10937, including the identified journal DOIs 10.1016/j.exmath.2023.04.005, 10.1093/imrn/rnz145, 10.1007/s41468-018-0019-z, 10.1090/proc/13405 and 10.1007/s00454-019-00169-9. The local arXiv update runs through 29 December 2026, CS S2AG to 10 November, Crossref links to July, and the cached OpenAlex nerve citations to 30 December. Several IDs lack citation matches, including the November preprint. The historical local index reported a stale snapshot. Live checks were selective and did not reconcile all journal texts or exclude errata. Priority remains open.
