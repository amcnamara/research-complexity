# Every small-group rank at once

**ESCAPE · circuit · hand theorem.** Keep the same fixed simultaneous HOST family and charge as [groups.md](groups.md), using the explicit admissible [constants and labels](zones.md). The results below permit arbitrary tree shapes and request matchings. Write $`N=\lfloor v/(10A)\rfloor`$ for the original skeleton order. Here $N$ is a fixed positive fraction of $v$ up to rounding. All costs refer to the original $`P=16v`$ ports. The circuit receives no internal witnesses.

For **every partition** $`\pi`$ into groups of at most $`N/2`$ vertices, let $`R_\pi`$ be the sum of the affine dimensions of their feasible boundary lists. Empty lists score zero. Allow a NOT producer to be an arbitrary function on promised words of

* the **entire vector** $`(R_\pi)_\pi`$ at once, together with ordinary port weight,
* and the outcomes of earlier NOTs.

No bound is imposed on the number of partitions inspected, how they are chosen or the dependence on these scores. This is a condition only on the actual producer values on the promise. No gates are free for computing them. Every other part of the circuit can use all labelled inputs without symmetry. This removes the short-certificate condition of [the earlier transfer](adaptive.md) and allows even linearly growing groups. It uses additional structure of this particular host.

## Consequence

Let $`H(n,d)`$ be the worst minimum monotone binary size of a single-column binary span predicate on an interval of at most $d$ consecutive weights, as in [adaptive.md](adaptive.md#model). For a qualifying separator of size $s$ with $k$ NOTs, there is a fixed $`c\gt0`$ such that

```math
n^2/\log_2(2n)\le c v/\log_2^2 v,\qquad
(2^k-1)(d-1)\lt N+1
\quad\Longrightarrow\quad H(n,d)\le s-k.
\qquad (1)
```

Here $`n\ge2`$ and $v$ is sufficiently large. For a particular matrix with $M$ nonzero entries use $`n+M`$ instead of $`n^2/\log_2(2n)`$. The optional [minor premise](routing.md#optional-sharper-size) replaces $`\log_2^2 v`$ by $`\log_2 v`$. Equation (1) itself uses the given host and the direct argument below.

Consequently, at cap $`P^8`$ an all-orders diverging saving in this model gives one monotone size bound $`O(n^{16}\log^8 n)`$ for all intervals of some diverging width, or $`O(n^{16})`$ with the extra minor premise. Take $v$ of order $`n^2\log(2n)`$ or $`n^2`$ respectively with a sufficiently large multiplier. The possible width grows since $`N/2^k\to\infty`$. For fixed $a$ the corresponding exponents are $`2a`$ on $n$ and $a$ on the first logarithm. Along a subsequence alone take $`n=\lfloor c'\sqrt{v/\log_2 v}\rfloor`$ or $`\lfloor c'\sqrt v\rfloor`$ respectively, giving the same cost statements on those input orders only. The reverse direction at some fixed exponent uses just singleton groups by the [padded-rank construction](adaptive.md#exponents-converse-and-limits). Thus the existence of a growing saving at **some** fixed polynomial bound in this model is equivalent to the common exponent question for binary span windows. The exponents in the two directions need not agree.

The [six and eleven savings](groups.md#all-orders-other-caps-and-rounding) and the [return ceiling](returns.md#consequence-for-a-fixed-cap) still apply on their stated terms. The lower bound against arbitrary separators still uses the simultaneous packing, rational Index lifting and connected Tseitin degree inputs distinguished [there](groups.md#model-constants-and-dependencies). The larger model of this note has no unconditional constant-gap lower bound here.

## The simultaneous projection

For any nonconstant instance of (1), make a positive projection $`Z(x,u)`$ from the $n$ source bits and $N$ independent padding bits. Each of these $`n+N`$ bits will occur in **one port**. Every other port will be constant. For every choice of both words,

* the image is above a coherent Alice word exactly for source yes, and below a single Bob word exactly for source no,
* every group $S$ of at most $`N/2`$ physical vertices has a nonempty affine boundary list,
* its dimension is $`a_S`$ plus the number of enabled variable ports located in $S$, for a fixed $`a_S`$.

Hence simultaneously for all allowed partitions and for ordinary weight,

```math
R_\pi(Z(x,u))=a_\pi+|x|+|u|,\qquad
|Z(x,u)|=a_*+|x|+|u|.
\qquad (2)
```

This uses the freedom to map into the two closures. There is no assumption on a separator's other answers. The identities hold even if the partition has disconnected groups cutting right through the internal construction.

### One linear space without small supported variations

Use the original skeleton $F$ of order $N$, degree at most $`2^{40}`$ and edge expansion at least $`2^{-1024}`$. Put $`b=2^{1040}`$ binary coordinates on each edge. At vertex $w$ impose independently $`b\deg(w)/2-4`$ homogeneous equations with independent uniform binary coefficients on its incident coordinates. All counts are nonnegative. Each edge is shared, so before conditioning the solution dimension is at least $`4N`$.

Give an edge assignment support equal to the vertices incident to a nonzero coordinate. Fix a connected support $S$ of size at most $`N/2`$. There are at most $`2^{b|E(S)|}`$ assignments of exactly that support. At every vertex in it the incident vector is nonzero, so the expected number satisfying all equations is at most

```math
2^{b|E(S)|-\sum_{w\in S}(b\deg(w)/2-4)}
=2^{4|S|-b|\partial S|/2}\le2^{-(2^{15}-4)|S|}.
```

Here $`\partial S`$ counts crossing edges. Connected sets of size $j$ number at most $`N\Delta^{2j-2}`$ by walking out and back along a spanning tree. Summing gives expectation below $`N/4`$. Fix an outcome with fewer than $`N/4`$ such nonzero assignments. For each of them pin one of its nonzero coordinates to zero at an endpoint. The new space $C$ has dimension greater than $`3N`$ and no nonzero solution supported on at most $`N/2`$ vertices. Indeed if a support is disconnected, restricting to any one connected component still satisfies every local homogeneous equation and pin.

Choose $`2N`$ coordinate projections independent on $C$, possible by restricting the ambient coordinate forms. Assign each one to a single incident owner. Their joint map on $C$ is onto. No vertex owns more than $`b\Delta`$ positions. This is an existence argument. The choice is fixed in the wiring of the projection, with no random gate or error. The local construction is related to [Sipser and Spielman's expander codes](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf). The calculation here needs just edge expansion and the allowed constant number of parallel coordinates.

### Two networks in series

For every vertex $w$ let $`L_w`$ be its local linear space in the construction of $C$, with **two terminal coordinates** $`z_i,t_i`$ adjoined for each index $i$ it owns. Require each of the two terminals to equal that owned coordinate. When incident edge coordinates agree across their endpoints, the possible global terminal pairs form exactly the diagonal

```math
\{(z,t):z=t\}\subseteq\mathbb F_2^{2N}\oplus\mathbb F_2^{2N}.
```

Take a separate copy with the same shapes and replace every $`L_w`$ by $`L_w^\perp`$, using the binary dot product. Call its terminals $`t'_i,y_i`$. All internal edge variables of this second copy are new. Two properties are crucial.

1. **Globally**, its terminal relation is also the diagonal.
2. **Locally**, on any $`W\subseteq V(F)`$ with $`|W|\le N/2`$, its terminals there are completely free when the edge coordinates leaving $W$ are free.

Here is the linear argument for both, a version of [Forney's normal realization duality, v2, p. 10](https://arxiv.org/pdf/1306.6264v2#page=10). Keep separate incidences in $W$ and intersect the product of the local spaces $`L_w^\perp`$ with equalities on internal edge pairs. A linear form on terminals annihilates their projection if and only if that form with zero incidence coefficients belongs to the sum of the two annihilators. This follows from $`(A\cap B)^\perp=A^\perp+B^\perp`$ by inclusion and dimension. The first annihilator is the product of the $`L_w`$. The second has zero terminal and crossing entries and equal coefficients on each internal edge pair. Thus the terminal form must be the terminals of a **primal** assignment on $W$ agreeing internally and zero on every crossing coordinate, and conversely. For all vertices this is the diagonal, whose perpendicular is itself in characteristic two. For small $W$ extend by zero to the rest of $F$. The support condition on $C$ forces zero, including its terminals. A subspace with zero annihilator is full. This proves both properties.

Join $`t=t'`$ at each owner. The first terminals $z$ will carry individual permissions. The last terminals $y$ will be used in a system of equations for the original span predicate. Globally $`z=y`$, and every common value is possible in the two networks alone.

### Attach the span predicate, with all multiplicities paid

Use the [subcubic presentation](routing.md#from-columns-to-a-graph-of-local-affine-relations) of $`\sum_i a_i y_i=\tau`$, including a distinct leaf for each coefficient. Omit the added long arms. The leaf will equal one supplied terminal instead of having its own permission. Its size is $`O(n^2/\log_2(2n))`$, or $`O(n+M)`$ in the sparse presentation. Embed it as a subdivision in $F$ by the [walk proof](routing.md#elementary-routing-bound-used-in-1). For maximum degree $`\Delta`$ replace the transition probability per edge by $`1/(2\Delta)`$. The same energy calculation uses $`2\Delta`$ instead of eight, giving a gap at least $`h^2/(4\Delta^2)`$. The dependency count uses the subcubic guest degree. Since $`N=\Theta(v)`$, a sufficiently small $c$ in (1) suffices. Alternatively take the stated minor premise on $F$. Each skeleton edge now carries at most one additional bit. The leaf locations are distinct, and the presentation has a solution without permission restrictions by nonconstancy.

Select $n$ of the $`2N`$ owned terminals, one for each leaf. The assignments and routes can be chosen with congestion at most $`K=2^{2110}`$ **per direction**. Direct a flow from a source with one arc of capacity one to each leaf, put both directions of each skeleton edge at capacity $K$, and give every vertex sink capacity equal to its number of owned indices. A cut with vertex side $S$ needs at most the number of leaves in $S$ minus its sink capacity from crossing arcs. If $`|S|\le N/2`$, then $`Kh|S|\ge |S|`$ pays. Otherwise the deficit is at most $`b\Delta |V(F)\setminus S|`$ by total capacity at least $n$, also paid by $`Kh|V(F)\setminus S|`$. Integral flow therefore supplies paths to distinct indices. Cancel opposite flows and cycles, leaving at most $K$ uses per undirected edge. Route each required bit along its own path by equality, also allowing a path of length zero. This is only a proof of the existence of a fixed incidence assignment.

Apply the $n$ source permissions to the corresponding $z$ terminals. Choose another $N$ distinct unused indices for the padding permissions, possible since $`n\le N`$ eventually under the small constant in (1). Leave all other terminals unrestricted. At each skeleton vertex combine its constraints and project out internal variables, keeping all incident named bits and the local permission positions. This is a fixed nonempty affine relation before permissions because the global unrestricted system has a solution. The local projections preserve global consistency since projected variables are private. They also preserve consistency on any collection of whole zones with arbitrary external bits.

There are at most $`2b+K+1\le2^{2112}`$ named bits per skeleton edge, and at most $`b\Delta\le2^{1080}`$ permission positions per vertex. The [physical realization](zones.md#a-local-realization-on-the-existing-socket-cycles) uses exactly these budgets with the original tree shapes and two-address ports. In particular a permission's one is controlled at only one physical vertex. This completes the definition of $`Z(x,u)`$.

### Global correctness

Globally the dual relation enforces $`z=y`$. For a source yes input, use a witnessing coefficient vector, set unused and padding indices to zero, and extend through both networks and the local realizations. This gives a coherent global assignment. For source no there is no assignment by the same equality. All physical rows are affine, so inconsistency gives a Bob cover. Explicitly sum a subset of their equations obtaining zero left side and right side one by basis extension. The local summed masks agree across each edge. The summed right sides have odd total. Set the slopes to the edge masks and choose offsets on a spanning tree with boundary the public charge plus these demands. The resulting one pair of table entries per edge covers all lists. Disjointness follows by odd charge. No gap word appears anywhere on the projected cube.

### Why every small boundary sees exactly one unit per switch

Temporarily open all permissions. Take any set of at most $`N/2`$ whole zones indexed by $W$, allowing arbitrary boundary addresses. First, all controlled $z$ positions inside can be set independently. Use surjectivity of the global primal map and restrict its solution to $W$. For the last terminals take any fixed global unrestricted solution of the span equations and the connecting routes. In the middle the local property of the dual network accepts **any** incoming $t$ and prescribed outgoing $y$ in $W$. This glues the assignments, regardless of boundary values needed outside. Second, two solutions with equal boundary values have the same controlled $z$ positions. Their difference in the primal edge coordinates vanishes on the boundary. Extend by zeros outside $W$. Its support lies in $W$, so it vanishes by the property of $C$.

Now take any set $S$ of at most $`N/2`$ **physical vertices**. Use all zones touching $S$, still at most $`N/2`$ zones. All completion addresses outside the guest are pinned to zero. Restriction of the preceding solutions shows independence of the controlled positions in $S$. If two assignments of $S$ have the same boundary, extend their difference by zero on all other vertices in these zones. This satisfies the homogeneous local relations and has zero outer boundary, hence zero at the controls by the preceding uniqueness. This argument also covers a group cutting a variable tree or an equation tree. Only the switch locations in the group matter.

The affine set of feasible boundary strings with all permissions open therefore carries a **well-defined surjective affine map** to the bits at its local controls. Indeed the simultaneous boundary and control projection is affine, and uniqueness makes it a graph. Closing any collection of controls means taking the preimage of their zero coordinates. It is nonempty and lowers dimension by exactly the number closed. This proves (2). The same dimension difference holds before projecting to the boundary, by surjectivity alone. In particular the result tolerates the extra observations obtained by summing these internal dimensions instead, or taking any weighted sum of group dimensions in which the total weight covering each vertex is the same.

## Extracting the interval without charging for any hypothetical answer

For each source input of weight $j$ and padding of weight $l$, (2) makes the producer word depend only on $`j+l`$, by induction on the actual earlier NOT values. Along a chain increasing all source and then all padding bits one at a time, all projected inputs are promised and every sum occurs. The producer word increases weakly in lexicographic order, since its first differing producer sees unchanged earlier cuts. It therefore changes at most $`2^k-1`$ times. Each change spoils at most $`d-1`$ of the $`N+1`$ choices of a padding weight for the requested interval. Choose a good weight and any fixed padding with that weight. Cut every NOT to its actual output on the interval. The remaining circuit of at most $`s-k`$ binary gates is monotone in the source bits and correct throughout. This proves (1).

The final chain count follows [the supervisor's histogram proof](https://github.com/amcnamara/research-complexity/blob/5269bf6978608dfbb7eab23e3fbbaf69ca6fa073/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-171842-profiles.md). Its fixed histogram does not determine these labelled simultaneous partitions, and a rank vector does not generally determine a histogram. Here it is the pair of local properties in the two networks that makes the offsets identical. An individual labelled port can still distinguish two equal-score positive words. Thus a producer reading arbitrary labelled information is outside the theorem. No proof of an all-orders growing saving or an unrestricted constant-gap lower bound follows.
