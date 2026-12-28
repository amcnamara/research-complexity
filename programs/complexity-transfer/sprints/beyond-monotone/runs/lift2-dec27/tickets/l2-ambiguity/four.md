# Keeping at least four tuples at every star

Use the [same host](price.md) and the [regular incidence lists](blocks.md). The first [chain](host.md) can have two tuples at a check vertex. Here **all lists are affine of size at least four**, with one actual odd pair. Thus the example is also in the exact negative class of the [supervisor's single-witness lower](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md#claim-and-scope). We will vary the layout of copy constraints inside the fixed host to test [linear projections](quotients.md). All graph choices of the host, its labels and its singleton public charge remain unchanged.

## Two positions for each occurrence

Use the [same asymptotic parameters](host.md#placement) $L,t,n,M$ and marked sets, with smaller fixed constants if needed. In each of the $t$ pieces keep the reserved mark and its detour. For each **ordinary** mark replace every occurrence on its variable cycle by two consecutive cycle vertices. Join both to a new fork and join the fork to the original check in place of the old spoke. This is a simple subcubic graph with $O(n)$ vertices and edges per piece. Use the same replacement at every occurrence of this mark.

Subdivide **each** edge by at least $K$ new vertices, with $K$ a sufficiently large fixed constant specified below. Embed this larger graph by the same [routing and socket realization](host.md#realize-the-detour-and-subdivision-in-the-host). The larger size only decreases the admissible fixed constant in $n$. Each prescribed subdivision vertex still gives a separate degree-two site, since it joins two distinct link ends in its own group. At most the same constant number of additional traversals are used for the reserved detour. Even the full route before selecting fork arms has at most $`\delta N/16`$ edges, by choosing the fixed fraction of pieces small enough. Here $`N,\delta`$ are the order and expansion of the exterior guest $H$.

Choose one switch bit per ordinary mark. In each pair keep the arm from the first cycle vertex if the bit is zero and from the second otherwise. Drop the **entire** other arm including subdivisions from the auxiliary graph. Keep every edge of the cycle. The unused endpoint of the pair is now degree two, as is the fork. Consequently the remaining graph $R$ is once again a subdivision of [the original incidence graph](blocks.md#a-graph-of-binary-edge-labels). Use its original spaces $`L_u`$ with equality at every subdivision site. In particular the entire physical cycle of each mark is fixed independent of the switch. At **every fixed vertex of that cycle** the auxiliary degree is two for at least one of the two switch settings. All these cycles are vertex-disjoint. Call the maximal paths between trivalent vertices of $R$ its wires. Each has at least $K$ internal sites.

## Where to carry the common bit

Let $T$ consist of all trivalent vertices of $R$, so $`|T|\le C_1tn`$ independently of $K$. They are exterior and have only a single request apiece outside $R$, since $H$ was subcubic. Remove $T$ and all edges of $R$ from the host. One may further delete any even set $F$ of edges of $H$ disjoint from $R$. Denote this graph by $`G'`$. Every remaining exterior vertex keeps all its requests and the cubic core is intact. Hence $`G'`$ is connected and has the same fixed expansion lower estimate as in [the spanning case](host.md#the-words), say $`\delta_0\gt0`$. Its odd-degree vertices are precisely the core ends of the removed requests. Indeed all other degree losses are even. Write $D$ for this set of at most $`C_1tn`$ core vertices.

Put $`g=\lceil1/\delta_0\rceil+1`$. In $`G'`$ the smaller side of any bridge has at most $g$ vertices by expansion. It has an odd number of odd-degree vertices, so it lies in the neighborhood of radius $g$ of $D$ in the **original host**. Delete all bridges. There is one component $B$ containing all vertices outside these neighborhoods that are in $`G'`$. To see this, two such vertices cannot lie on different sides of any bridge. They are therefore together after bridge deletion, by contracting the bridgeless components to a tree. In particular

```math
|V(G)\setminus B|\le C_2tn=o(P)
```

with $`C_2`$ independent of $K$, since the host has degree four. Use $B$ also for its vertex set. It is connected and bridgeless and retains constant expansion. For a cut inside it attach every outside branch in the bridge tree to the side of its attachment. The boundary does not increase and neither side shrinks. Apply expansion of $`G'`$.

Require $F$ to avoid edges incident to the neighborhood of radius $g$ above as well as $R$. Then $B$ is independent of $F$ for given switches. Every bridge cut in either graph, with or without the deletions, has small side there. Its boundary is the same in both graphs. Thus the bridge splits are identical. There are only $O(tn)$ additional forbidden edges, so the [crossing-pattern dimension calculation](host.md#why-the-address-tests-do-not-find-these-words) still gives $`\Omega(P)`$ independent crossing bits for every allowed partition. In fact the projection on crossing edges outside $R$ and the forbidden neighborhood has dimension at least $`\delta N/16-O(tn)`$. All edges where $F$ can vary have both ends in $B$, and are used in the graph on $B$ exactly when absent from $F$.

Call the retained edges of $`G'[B]`$ primary. At each vertex in $B$ there is a primary edge. Outside $B$ we will carry no common bit locally. A piece is good if at most $`\alpha n/100`$ wires of its auxiliary subdivision have **no** internal vertex in $B$, for $`\alpha`$ of the [support estimate](blocks.md#a-regular-incidence-list). Each such wire consumes at least $K$ distinct vertices outside $B$ and their interiors are disjoint. Thus the number of pieces failing this condition is at most $`100C_2t/(K\alpha)`$. Fix $K$ large enough to make this at most $t/128$. All constants in that choice preceded the reduction of the constant in $n$. The bound is uniform over the switches.

## Labels and the affine lists

Select $p$ independently on the edges of $R$ in each piece, subject to the linear equations

```math
p_u\in L_u\quad (u\notin B),\qquad (3)
```

where $`p_u`$ is its local vector with zeros on the other incidences. This nonempty space includes zero. Let $b$ be the global edge vector one on primary edges, $p$ on $R$ and zero elsewhere. Use a right-side vector $`c'`$ supported on one vertex of $B$. This does not change the public charge. The required table offsets exist by the [fixed criterion](price.md) since the two totals are odd.

Use the following spaces of local slope and right-side labels and take all their address solutions.

```math
\begin{array}{ll}
u\in B &: (\lambda b_u+w,\lambda c'_u),\quad
          \lambda\in\mathbb F_2,\quad w\in L_u,\\[0pt]
u\notin B &: (w,0),\quad w\in L_u .
\end{array}
\qquad (4)
```

Inside $B$ the slope of the common row has a primary coordinate one, and $`\dim L_u\le1`$. Outside $B$ the right sides are zero and $`\dim L_u\le2`$. The label spaces are exact by the row-space calculation and all lists have at least four tuples. To pin at an **internal site of a variable cycle wire**, replace $`L_u`$ by zero there. Require $`p_u=0`$ for a pin outside $B$. Use any set of these pins on ordinary marked cycles. The word increases on a new pin, and we keep the original chosen $p$.

In matching labels the bit $`\lambda`$ must agree on $B$. Subtract that same multiple of $(b,c')$ everywhere, legal outside $B$ by (3) and the pin convention. The remaining difference lies in the old $`L_u`$ everywhere and agrees globally, hence vanishes. Both common multiples exist and exactly one is odd. Thus **the very same unique odd witness persists for every allowed set of pins**. It uses the connected primary graph on $v-o(P)$ vertices.

A discrepancy on one primary edge is impossible by connectedness after its removal. A discrepancy on one auxiliary edge is impossible by subtraction as above and the [single mismatch argument](blocks.md#a-graph-of-binary-edge-labels). All other edges are unused. Thus matching and every single-output mask still have no effect. Choose one $F$ avoiding the prescribed zero-output masks and templates by the crossing count above. Part sizes can still be a sufficiently small constant fraction of $P$ since the unique odd component contains $B$. The [moving-exception strategy](host.md#partial-addresses) runs on $B$ with charge $`c'`$ and all nonprimary addresses zero. Use a sufficiently small fixed fraction of $P$ for the domains, relative to $`|B|`$ and its expansion. This preserves the regional and message conclusions.

## Local freedom under the new distribution

Use the true vector plus the earlier partial differences on any one piece, with zero differences on other pieces. This still gives legitimate partial labels, now by (3) outside $B$. One may fix all right sides and all primary slopes in these strategies. When a mark is flipped take every pinned mark zero. After restriction and extension the flipped labels survive by [the same support proof](host.md#no-sound-supported-label-deletion-on-small-regions-can-recover-the-witness). In particular the reserved detours still give linearly many ambiguous sites **in** $B$ because just $o(P)$ sites are outside it. Each such site has two choices using a primary edge.

We need the following fact in place of the earlier coset projection. In a good piece, for any set of at most $`\lfloor\ell/40\rfloor`$ sites, the indicated partial difference on their incident auxiliary edges extends on those edges to a member of (3).

* Take all wires touched by the inspected edges, and every wire with no internal vertex in $B$. There are at most $`4\lfloor\ell/40\rfloor+\alpha n/100`$ of them. At both trivalent ends of each such wire request the necessary variables. This costs at most ten variables per wire, below $`\lfloor\alpha n/2\rfloor`$ eventually. Begin by restricting the preimage of the observed strategy to its needed variables, keeping the prescribed mark bits. Extend to the union of requests using [the equation projection](blocks.md#independent-marks-that-remain-locally-free).
* Give each requested trivalent endpoint its local vector by the wire rules, including all five variables of a check wherever it is used. All other trivalent endpoints can take zero. The specified wires agree end to end since each computes the same variable or internal sum. Copy their values along their full lengths.
* On any remaining wire use the two endpoint values from their respective ends up to an internal vertex in $B$, which exists by construction. They need not agree there, since (3) imposes no rule there. Every other inactive site on that wire satisfies equality.

This completes the required member of (3). It need not respect the pins, which were made only **after** drawing $p$. For a fixed predicate on labels all that matters is realizability of its queried true pattern in the distribution before pins. In a good piece with a uniform draw from (3), every attainable pattern on $`b_0`$ vertices again has probability at least $`2^{-4b_0}`$. These two observations allow [the simultaneous argument](switches.md) to use one choice of $p$ throughout its chain.
