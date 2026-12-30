# Almost every price dimension must feed a shrinking interval

**Candidate lower bound.** This tests the [ancestor question](../uniform-cost/result.md#what-remains) at `4448b49025b64b90868e8493df51e546f64e0346` on complete perfect matching. Use the [scalar model and identities (1)–(3)](faces.md) with $D=\binom N2$ raw prices and $G$ physical comparisons. Write $`z_i`$ for the preactivation and $`\lambda_i`$ for the backward coefficient of the hinge output. With one moving facet this coefficient is the change of an interval width at synchronized maximizing suffixes. Height counts the maximum number of comparisons on a path from an input or constant, including the gate itself. All comparisons are counted before simplifying the homogeneous limit.

## Result

Choose **one** compatible resolution on each full-dimensional open comparison cell, allowing arbitrary fractions at persistent ties. For a cutoff $H$, let $J$ be the union of indices above height $H$ with $`\lambda_i\lt0`$ on at least one selected resolution. For each such index take every full-dimensional linear piece of $`z_i`$, including pieces on which the index was never selected. Let $L$ span their gradients in the original edge space. Let $B$ be the set of physical comparisons in $J$ or ancestral to a member of $J$. Then

```math
G\ge |B|\ge\dim L,\qquad \dim L\ge D-O\big(N\log^2(G+2)\big)\quad(H=0). \qquad (4)
```

The second conclusion below allows $`G\le N^a`$ for any fixed $a$. For example, for any fixed $`0\lt\eta\lt1`$ take

```math
H=\left\lfloor(1-\eta)\log_2\log_2 N\right\rfloor,\qquad \dim L\ge D-N^{1+o(1)}. \qquad (5)
```

In fact the proof allows $`H=\log_2\log_2 N-O(\log\log\log N)`$ with a sufficiently large subtraction. These are union bounds on **distinct physical ancestors** over prices, for every redesign and even after the choices above. One gate can have many ancestors and many pieces. Each piece has gradient in the span of the raw rows of that gate and its ancestors by forward substitution, proving the first two inequalities in (4). We infer neither $`|J|\ge\dim L`$ nor the simultaneous use of $B$ on a single mask. The usual raw reading bound already costs $D-N$ on the full target. The new restriction concerns which gates those readings must reach.

## Local slack on a face

For a face $F$ let $`T_F=\mathop{\mathrm{span}}\nolimits(F-F)`$. Suppose $`T_F\cap L=\{0\}`$. Choose a price $w$ exposing exactly $F$, generic in $`T_F^\perp`$. This is possible since strict inequalities against the other vertices define a nonempty relatively open set there. Avoid the zero hyperplanes of all nonzero gradients in the definition of $L$. Each restricts to a nonzero form. Thus each $`z_i`$ with $`i\in J`$ is strict at $w$ or **identically zero on a neighborhood**. Indeed, in the zero case every full-dimensional cell incident to $w$ must have zero gradient there, and all functions are homogeneous. A sufficiently small perturbation preserves this disjunction.

More generally consider any refinement to a subface $F'$ at a nearby price $w'$ with the preceding stability. Suppose every comparison of height at most $H$ is strict there or vanishes identically on a small section $`w'+\epsilon T_{F'}`$ around $w'$. Then

```math
\mathrm{xc}(F')\le 2G. \qquad (6)
```

For each vertex of $F'$ choose one incident full-dimensional cell giving that vertex and use its previously selected resolution. For each facet of $F'$ in its affine hull choose a supporting normal $`u\in T_{F'}`$ and query $`w'+\epsilon u`$. Take $`\epsilon\gt0`$ small enough for the finite list. The maximizing vertices on the perturbed prices are those maximizing $u$ within $F'$. The left side of (3) is $`\epsilon`$ times facet slack. Any negative column coefficient on the right occurs at an index with the stability property. If strict, its sign agrees with the incident mask and the corresponding row factor vanishes. If tied, both row factors vanish. Replace **every** negative coefficient by zero. The remaining nonnegative factorization uses two rows of factors per physical comparison after dividing by $`\epsilon`$. Explicitly, from facet slacks $`b-Ax=Yd_x`$ for each vertex, with $`Y,d_x\ge0`$, impose the affine hull and $`b-Ax=Yd`$ with $`d\ge0`$ variable. This contains the vertices and implies all facets, proving (6). For $H=0$ take $F'=F$ straightaway.

## Finding a face that avoids a prescribed space

Let $`W=\{x:\sum_{e\ni v}x_e=0\ \text{for every vertex }v\}`$, so every $`T_F`$ lies in $W$. In the quotient by $`L\cap W`$, select a basis of images of edge unit vectors. Its edge set $I$ has at least $`D-\dim L`$ elements. Any subgraph whose edge images are independent has no nonzero vector in $`L\cap W`$ supported on it. We will need a subgraph with a large matching polytope. A large $I$ alone might be entirely bipartite.

**Graph lemma.** For even $b\ge4$ put $q=b(b-1)$. If $`|I|\gt48qN`$, some edge set with independent quotient images contains a subdivision of $`K_b`$ with all paths odd and internally disjoint.

1. A cut retains at least half of $I$ by averaging. In this bipartite graph find a $t$-connected subgraph for $t=12q$. Indeed take a subgraph on $n\ge2t$ vertices with more than $2t(n-t)$ edges minimizing $n$. One exists by the edge bound and $n=2t$ is impossible by simplicity. Minimality gives minimum degree greater than $2t$. A separating set of size $s\lt t$ would split it into two smaller graphs overlapping on the separator, each with at least $2t$ vertices by minimum degree. Their total edge count is at most $`2t(n+s-2t)\lt2t(n-t)`$, impossible.
2. In one part choose $b$ branches and $q$ further vertices, one for each ordered pair of different branches. Both parts are large enough by minimum degree. For each unordered pair join its two extra vertices by one new edge. These $q/2$ disjoint edges have independent images. Any combination in $W$ vanishes by the degree equation at an endpoint of each edge. Extend their images to a basis using edges of $I$, discarding at most $q/2$ old basis edges. To avoid them delete their opposite-part endpoints wherever they occur in the connected subgraph. All chosen vertices survive.
3. Temporarily remove the $b$ branches too. What remains is at least $`12q-q/2-b\ge10q`$ connected. Before removing the branches choose $b-1$ distinct opposite-part neighbors per branch, distinct across branches, possible by minimum degree. Link these $q$ neighbors disjointly to their designated extra vertices in the remaining graph. Here we use [Thomas and Wollan, 2005, abstract](https://iris.uniroma1.it/handle/11573/443297) ([DOI](https://doi.org/10.1016/j.ejc.2004.02.013)). A $2q$-connected simple graph on $n'$ vertices with at least $5qn'$ edges is $q$-linked. The minimum degree gives the edge hypothesis. All $2q$ terminals are distinct.
4. Restore the first edge of each branch-to-extra path. These paths have even length by bipartiteness. The new matching edges from step 2 join them in pairs to give the required odd subdivision, using only independent edge images.

Force every vertex outside the subdivision into a fixed matching on those vertices. There are evenly many since the paths have odd length and $b$ is even. Forbid all other edges outside the subdivision by a price penalty. This exposes a face $F$ of $P$. Each path either matches its two branches along the path or matches only its internal vertices. The two fillings alternate and are unique. Thus $F$ is an affine copy of the perfect matching polytope on $b$ labels, with inverse reading the first edge of each path. Every difference is supported on the subdivision, so $`L\cap T_F=\{0\}`$. The degree equations were essential to the exchange in step 2.

By [Rothvoß, v4, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3) ([journal](https://doi.org/10.1145/3127497)), a complete perfect matching polytope on even $b$ labels has ordinary extension complexity $`2^{\Omega(b)}`$. For $H=0$ take $`b=O(\log(G+2))`$ large enough to exceed $2G$. The graph lemma and (6) contradict one another if $`D-\dim L\gt48qN`$. This proves (4).

## Making the lower levels stable too

Here is the extra step for (5). Work on a face affinely identical to perfect matching on $m$ labels. For each of at most $G$ nonzero vectors in its direction space, pull it back by the inverse linear map on differences. We can expose a smaller such face whose direction space contains **none** of them.

Put $`l=\lceil\log_2(G+2)\rceil`$ and assume $m\ge 256(l+1)$. Take $m'$ the largest even integer at most $`\sqrt{m/(2(l+1))}`$. Embed a complete graph on $m'$ labels by paths of length $2l+1$ with disjoint private interiors and fix the unused vertices in pairs. There is room since $`m'+l m'(m'-1)\le m`$. Relabel uniformly at random. The subdivision has at most $2m$ edges. Every nonzero difference vector in its direction space has alternating nonzero entries on at least one whole path, and hence a matching of size $l$ in its support. For each prescribed vector either this is impossible or we can fix $l$ disjoint edges of its support **before** relabeling. Their images under the inverse permutation form a uniform ordered list of disjoint edges. Conditional on earlier ones, the next is uniform among at least $`\binom{m-2l}{2}\ge m^2/4`$ pairs. Thus containment has probability at most $`(8/m)^l`$. A union bound suffices. This is an existence proof on the fixed graph, with no randomness or information supplied to the evaluator.

Start at the price exposing $F$ above. Iterate one height at a time. At a current price $a$ exposing $E$ all earlier levels have strict signs or persistent zeros on a neighborhood within $`a+T_E`$. Hence on that section every current preactivation is affine. For those tied at $a$ take the nonzero gradients **restricted to** $`T_E`$, as vectors there. Use the smaller face just constructed. In $`T_E`$ perturb $a$ slightly to expose exactly this subface, choosing the perturbation perpendicular to its direction space and generic there. Each listed gradient restricts nontrivially to this perpendicular inside $`T_E`$, so these ties become strict. The other ties remain identically zero on the smaller section. Earlier stability persists, and the initial neighborhood for $J$ can be maintained throughout. This verifies the hypotheses of (6) after $H$ steps.

For clarity, choose $`m_*\ge256(l+1)`$ even of order $`\log(G+2)`$ large enough that Rothvoß gives more than $2G$ at all even sizes at least $`m_*`$. Starting with $`m_*`$, replace $x$ by $`2(l+1)x^2`$ exactly $H$ times to get $b$. This suffices for all the preceding steps. As above,

```math
D-\dim L\le 48 N b(b-1),\qquad \log b=O\big(2^H\log\log(G+3)\big). \qquad (7)
```

Under the stated polynomial assumption $`2^H\log\log N=o(\log N)`$ suffices for (5), for example subtracting $`2\log_2\log_2\log_2 N`$ from $`\log_2\log_2 N`$ before rounding down. No claim about large depth at exponential gate budget follows.

## Limits

The union uses the original graph's price space. When the last hinge can be removed by (1), apply this argument to the shorter scalar graph directly. If keeping the triangular graph, the final coefficient is one, so that gate cannot belong to $B$. The bound does not double-charge the two lifted supports. For a biased graph with bounded absolute error on the whole space, (4)–(7) concern its homogeneous limit with the original gate indices. On interior rays the original strict signs eventually agree with all strict limiting signs. Its resolutions there are among the allowed choices. No fixed finite box or bit bound is claimed.

On a single complete matching block, deleting every gate except one contracting gate and its ancestors could still leave essentially every reading. This explains why counting ancestor incidence separately per contraction or per winning vertex would overstate the physical lower bound. The rank theorem is a hand proof, using the two external results explicitly identified above.

[Stability.lean](Stability.lean) proves the signed identity (3) for arbitrary finite real arrays satisfying the forward equations, then the local replacement by two nonnegative products per gate given backward masks and stability on negative entries. It assumes those equations and conditions. Face selection, common masks across rows, the rank inference, graph theory and asymptotics remain outside the formalization. Both printed statements use only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 at trust zero. Replay from the checkout with the sibling Mathlib build.

```sh
D=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/triangular-matching
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Stability.lean")
```
