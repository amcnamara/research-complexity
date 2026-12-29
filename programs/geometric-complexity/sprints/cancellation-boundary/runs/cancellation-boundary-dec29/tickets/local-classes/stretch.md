# Many necessary edge directions, all visible on a small common addition

The [short sections](fibers.md) expose one cover per stable vector. Keep those classes unique and spend spare rows of the **same** mixed host to lengthen the matching choices. A single changing path now identifies its entire placement. This is a length in the graph of row choices. The marked edge loops of the [sphere](geometry.md) remain disjoint and of constant length.

## Statement

Let $P$ be the three-port projection on $m$ labels. Fix any $s$ active labels with $s$ a positive multiple of four, and $k\ge1$ with $ks\le m$. Take a simple cubic graph $G$ on those labels and put $h=3s/2$. For **every** pair $P+Q=R$ of nonempty polytopes in the output coordinates, write $`r_+`$ for any lift inequality count of $R$ and $e(Q)$ for the number of distinct unoriented edge directions of $Q$. Then

```math
 e(Q)\ \ge\ k!\,h^k\max\left(0,\left\lceil\log_2
 \frac{\mathrm{xc}(\mathrm{STAB}(G))}{r_++1}\right\rceil\right). \qquad (2)
```

Only the $s$ active labels need visible third ports. For comparison, on **either** mixed projection replace $\mathrm{STAB}(G)$ by the complete perfect matching polytope on an even $\ell\ge4$, take $h=\binom\ell2$ and require $\ell+kh\le3m$ and $kh\le3m/2$. For the matching-only endpoint on $n$ rows the same assertion holds for $\ell+2kh\le n$. All bounds are nonuniform and exact and permit unrestricted sharing, real coefficients, equations, projections and redesign.

For $`r_+`$ polynomial in $m$, both mixed tests force at least $\exp(\Omega(m/\log m))$ directions. With S1 the cubic bound becomes $\exp(\Omega(m))$. Still, **one polynomial-size bipartite matching addition exposes all the required cubic directions simultaneously**, at every normal exposing any of these sections. Merely counting directions misses the price of the positive side.

[FACE's direction argument](../face-transfer/directions.md) at `be060ebd61fe5310eb9156d82b0eb2715928a859` also avoids an edge list, using shifted cut partitions on a correlation face. I found this comparison after deriving the path packing. The list principle overlaps. Here the packing uses all spare rows directly, weights each placement by a [rank cost](rank.md) and works on perfect matching itself. The adverse addition realizes the directions **at the required ties**, a stronger property than containing a parallel edge somewhere.

## Cubic sections inside one fixed projection

Orient the graph as in [the rank argument](rank.md), with at least one outgoing edge at each vertex. The two port rows $`p_e,q_e`$ of edge $e=(u,v)$ are still designated for $u,v$ respectively. Use $k$ pools of $h$ center rows. For each edge reserve $k-1$ further **private** port rows $`w_{e,1},\ldots,w_{e,k-1}`$ from inactive labels. These fit since $kh\le3m/2$ and $3s+(k-1)h\le3m$. An inactive port used internally cannot take an exit. Pin all inactive bits to zero. Every row not used on a path takes one prescribed exit. Any extra retained product on such a row is affine because the flag is fixed.

Label the edges by the residues modulo $h$. Choose a permutation $\sigma$ of the pools and one shift $`a_j`$ per pool. The center occupying position $i$ on edge $e$ is

```math
 c_{e,i}=(\sigma(i),e+a_{\sigma(i)}\bmod h).
```

Within a placement the centers used on different paths are distinct. Permit only the following consecutive pairs on that path.

```math
 p_e,\ c_{e,1},\ w_{e,1},\ c_{e,2},\ \ldots,\ w_{e,k-1},\ c_{e,k},\ q_e .
```

The endpoints may also exit to their own labels. Every internal row must pair. Alternating along the even number $2k$ of edges forces exactly one endpoint to exit, with exactly one continuation for each choice. Use the same two port slacks as in the [cubic face](fibers.md), then require the first exit flag to equal $`x_u`$. Thus the section again has one complete assignment per stable set. Every edge indicator is $`x_u`$ or $`1-x_u`$, so it is still an affine copy on **all retained coordinates**. Before the last equality the old box description and all completion counts remain unchanged. In particular no path adds a hidden multiplicity. Without prescribing the end order, all choices remain in the original face.

Only the exposing mask changes. The nonnegative penalties are forbidden pair and exit indicators, bit pins, port slacks and first-port squared disagreements. Each coefficient is bounded, since every active label has three incidences. A direction takes $`O(m^2)`$ dense bits plus $O(m\log m)$ for labels and paths. The paths use $O(kh)$ rows with no change of ports, dictionary or manifold. The $`k!h^k`$ directions are alternatives quantified over in a lower bound. They are never paid for as one table in the input.

## Recovering a placement from any nonzero displacement

Write $V$ for the linear direction space of a section. In a nonzero vector in $V$ some bit displacement is nonzero. Choose an outgoing edge of that bit. On this path the displacement alternates between a fixed nonzero scalar and its negative. This statement concerns arbitrary real linear combinations of vertex differences. The initial port and each intervening spare are private to this edge. At these rows restrict the matching coordinates to center columns only. In order the row vectors are

```math
 z_1,\ z_2-z_1,\ \ldots,\ z_k-z_{k-1},
 \qquad z_i=b\,\mathbf e_{c_{e,i}},\quad b\ne0 .
```

Indeed the first matched indicator is $`1-x_u`$, so $b$ is minus the displacement of $`x_u`$. The next private row sees the opposite change at the preceding center and the same change at its next center. Partial sums recover every center in order. The pool labels give the permutation, then subtraction of $e$ gives all shifts. This uses the known field of coordinates for that same edge in every placement. A different placement with the same vector would have the same rows, hence the same centers. Therefore the $`k!h^k`$ spaces meet pairwise only at zero. They need not form a direct sum.

### Counting edges of the actual maximizing faces

For any normal $u$ exposing the section $S$, write $`F_R(u)=S+F_Q(u)`$. Within it maximize a functional vanishing on $V=L(S)$ that exposes a vertex in the quotient of $`F_Q(u)`$ by $V$. This gives $S+Q'$ with $L(Q')\subseteq V$ and $Q'$ a face of $Q$. Since $S+Q'$ is a face of $R$, its ordinary lift costs at most $`r_+`$. Apply [inequality (1)](rank.md) to this pair at the zero direction. It forces

```math
 \mathrm{xc}(S)\le 2^{\dim Q'}(r_++1).
```

The edges of a nonempty polytope span its direction space, for example by connectivity of its vertex-edge graph. Thus $Q'$ supplies at least $\dim Q'$ different edge directions of $Q$ in $V$. Different placements cannot use the same direction. This proves (2) with arbitrary ties on the original $Q$ face. Neither a count of cover classes nor a map from classes to lift vertices enters this implication.

## Odd paths for complete matching

Use $\ell$ endpoint rows and all their $h$ possible pairs. For each oriented pair $e=(a,b)$, with the order used just for naming, replace that edge by

```math
 a,\ c_{e,1},\ w_{e,1},\ \ldots,\ c_{e,k},\ w_{e,k},\ b .
```

Centers are assigned as above. Spares are again private. All rows here must match. A path uses both end edges or neither, with unique alternating continuation. A perfect matching on endpoints gives the complete reading and is recovered on the last edges. For the mixed hull take endpoint and spare rows from the ports, set all bits to zero, and force unused rows to fixed exits. On the perfect matching endpoint, pair the remaining rows in a fixed matching. In both versions these are exposed restrictions by nonnegative indicators. Every matching extends by one assignment and hence one cover class. All projected and auxiliary coordinates are affine in the matching.

Any nonzero displacement varies at least one old pair. Read its private rows **in reverse order** from $`w_{e,k}`$ to $`w_{e,1}`$, retaining only center columns. These give the same successive differences with the center list reversed. The endpoint $b$ is outside those columns. Sharing the start row $a$ across many paths is harmless. This proves separation and (2) on matching. It also supplies a recursive [depth control](depth.md).

## Rates, scope and common additions

By [the ordinary inputs and reductions](rank.md), on $s$ active cubic labels one may take $\log\mathrm{xc}$ at least a positive constant times $\sqrt s$ by C1, or times $s$ conditional on S1. In the former case choose the order of the correlation polytope a sufficiently small constant times $\sqrt s$, round down and pad. For matching one has $\log\mathrm{xc}=\Omega(\ell)$ by [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369#page=3).

* If $`r_+`$ is polynomial, choose $s$ of order $`(\log m)^2`$ with sufficiently large constant, or of order $\log m$ with S1. For matching take even $\ell$ of order $\log m$ with sufficiently large constant. Use $k=\lfloor m/s\rfloor$ for cubic and $`k=\lfloor m/\ell^2\rfloor`$ for matching. The ceiling in (2) is positive. The factorial alone gives the stated direction bounds, using $`k!\ge(k/2)^{\lfloor k/2\rfloor}`$.
* If $e(Q)$ is polynomial, take $k$ a sufficiently large **constant** for its polynomial degree, $s$ a small constant times $m$, or $\ell$ a small constant times $\sqrt m$, with required rounding. Already $`h^k`$ exceeds the direction budget. Hence $`r_++1`$ is at least $\exp(\Omega(\sqrt m))$ in either case, or $\exp(\Omega(m))$ on the cubic sections using S1.
* Without either promise take $s$ of order $`(m\log m)^{2/3}`$ or $\ell$ of order $`(m\log m)^{1/3}`$, and $k$ as in the first item. Either $`r_++1`$ reaches ordinary cost or $e(Q)\ge k!$. Thus $`\max(r_++1,e(Q))\ge\exp(\Omega((m\log m)^{1/3}))`$. With S1 choose $s$ of order $\sqrt{m\log m}$ for the bound $\exp(\Omega(\sqrt{m\log m}))$. The matching rates also hold with the complete endpoint order in place of $m$.

An edge of a sum is a sum of parallel edges and points, by taking its exposing faces. A zonotope with $z$ generators contributes at most $z$ directions, regardless of how many of its vertices occur or how the generators are projected. Thus polynomially many segments cannot cure the few-direction obstruction, even added to both sides at once. The same comparison holds for arbitrary sums with polynomial total direction count. An invertible linear change preserves the count, in particular the product to XOR map with singles. If the output has extra coordinates, projecting a polytope cannot create more edge directions. The face over an image edge has an edge with nonconstant image by connectivity. These are exact claims before rounding.

### A polynomial bipartite addition at precisely those ties

For each of the $m$ labels $i$, take $`T_i`$ to be the hull of mixed configurations with **all other bits zero** and all pairs going between the port and center parts. Keep every exit. This is a matching control inside $P$. For either fixed value of $`x_i`$ all products are zero or exit indicators. The ordinary bipartite row equations with nonnegative pair and exit variables are integral. Indeed sign the row equations oppositely on the two parts. A column has at most one $+1$ and one $-1$. In any square submatrix expand on a column with at most one nonzero, or sum the rows to zero. Induction gives determinants $0,\pm1$ and the right sides are integral. The two fixed-bit copies combine by the two-piece convex hull rule in (1). Thus $`T=\sum_i T_i`$ has $`O(m^3)`$ inequalities, variables and sparse entries, with $`O(m^3\log m)`$ indexed bits, counting the output maps. All data are fixed before the graph, placement and score.

Every stretched cubic section $S$ uses only such bipartite pairs. Write $`p_0,p_i`$ for its empty and singleton points, with $`p_i=p_0`$ for an inactive label. For **every** normal $u$ exposing exactly $S$,

```math
 F_{T_i}(u)=T_i\cap S=[p_0,p_i],\qquad
 F_T(u)=m p_0+\sum_i[0,p_i-p_0].
```

The intersection is nonempty since it contains $`p_0`$. Within the section all other bits are zero on $`T_i`$, so affinity of the section gives precisely this segment. Consequently $`L(F_T(u))=V`$. The entire segment sum stays tied under every further refinement annihilating $V$, including the quotient refinement used for (2). Each singleton displacement is an edge direction of this parallelotope for active labels. After further coordinate fixings applied by signed bit scores within $S$, all directions of bits left free by the fixings are still tied in the corresponding summands. This assertion about refinements uses those specific bit scores.

For any proposed pair, adding this same $T$ to both sides preserves the support difference and all target ties. It supplies more than the rank and direction requirements of every displayed cubic test **simultaneously**. This does not give a cheap lift of $P+T$ or any other unrestricted positive side. The power of the counterexample is that even the positions of these ties and directions in the negative summand cost only polynomially many inequalities.

For the odd-path matching comparison with fixed pools, even its shifts and permutations can be covered cheaply. Choose a list of endpoint matchings spanning the affine hull, for instance all three pairings on each four-subset completed by the same fixed pairing on the remaining endpoints for that subset. This suffices by the four-cycle switching argument in [the rank check](rank.md). For each listed matching force just the selected last edges $`w_{e,k}b`$, forbid all other last edges and permit all bipartite pairs between endpoint or spare rows and center rows on the remaining active vertices. Fix unused rows as before. Each hull lies inside the target and has a bipartite lift after deleting the forced pairs. It contains the unique continuation of its listed matching for every placement. The convex hull of their union has $`O(\ell^4 m^2)`$ inequalities and $`O(\ell^4 m^2\log m)`$ sparse bits in the mixed setting, or use the full endpoint order in place of $m$. Every section normal exposes all these continuations, so its maximizing face has full section dimension. This last control fixes the endpoint and spare allocation before varying the placements.

## Tests and boundaries

[Layers.lean](Layers.lean) checks that the private successive differences recover the scaled coordinate signals, that any one nonzero signal chain determines the permutation and all shifts even against a second unknown amplitude, and that a shorter list misses a placement under the uniqueness premise. It uses an additive left-cancellative label type, instantiated mathematically by residues modulo $h$. Reverse the permutation for the reverse scan. The matching interpretation, existence of a changing path, polytope arguments and asymptotic estimates are hand proofs. In Lean 4.19.0 `telescope` uses no axioms and `identify` and `avoid` report `propext`, `Classical.choice` and `Quot.sound`. Use the [same Lean command](rank.md#verification) with `Layers.lean`.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/stretch.py`. The [script](stretch.py) checks both alternating path tables through $k=6$, all stable indicators and bit fixings on the small cubic cases, the one-bit bipartite witnesses, and matching differences. For $s=4,k=3$ the $1296$ placements had $19440$ distinct nonempty matching supports for arbitrary changing-bit subsets. At $\ell=6,k=2$ the $450$ placements had $47250$ distinct supports of differences of two matching points. Additional permutation-only checks used $s=4,k=5$, $s=8,k=2$ and $\ell=6,k=4$. No finite test establishes the arbitrary real direction bound by itself.
