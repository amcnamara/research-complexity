# A fractional obstruction that passes simultaneous rank tests in every prefix

FACE · `alg-dec27/bt-even` · [greedy lift](forest.md) · [change of order](order.md) · [consistency across prefixes](coupling.md) · candidate hand argument

## Statement

Strengthen the boxed system $G$ in two ways at once.

* Include the [earlier flow formulation](../bt-face/boundary.md#a-full-ordinary-separator-at-an-explicit-positive-margin), with symmetric reachability marginals. Even allow each root to route its demand to each individual target separately with capacities $z$, so summation gives the single flow there.
* For **each prefix** $P$ of the edge order require one distribution on pairs $`(X_P,H_P)`$. Here $`X_P\subseteq P`$ is a graph and $`H_P`$ is a spanning forest of its components. Their edgewise means on the prefix must equal the same $z,h$ used throughout $G$. This is exact joint feasibility at that prefix. All paths in a sample can be taken from the one forest. The distributions for different prefixes need only agree on the indicated means.

Call this system $`G^*`$. A yes row still uses its one greedy forest and all its restrictions. No efficient description of the additional convex hulls is assumed. In particular all partition rank comparisons within one prefix are granted. For any partition, a forest of available edges between its parts has cardinality at most the number of forest edges between parts in the same sample, since contraction preserves spanning. This also bounds the sum of $z$ on any fixed set forming a forest after contraction by the sum of $h$ across the partition.

For **every single fixed order** on the $`N=\binom n2`$ bits, and all sufficiently large even $n$, this strengthened system has ordinary margin at most $`O(1/\sqrt{\log n})`$. The [separate-price obstruction](prices.md) alone would not imply this. The construction below gives the core example. [An embedding](order.md) transfers it to any order. This is a statement about feasible points of the specified system. It leaves open polynomial width at a positive constant on the unrestricted ordinary matrix.

## Two odd parts

Fix an integer $`k\ge 3`$, set $`B=2^k`$, $`M=B^k`$ and define

```math
\alpha=\frac1{Mk^2},\qquad \beta=k\alpha .
```

On each side take the path with $`2M-1`$ vertices

```math
v_0,u_0,v_1,u_1,\ldots,u_{M-2},v_{M-1}.
```

Call $`v_i u_i`$ a fixed edge and $`u_{i-1}v_i`$ gap $i$. Start with both paths. The only other present edges of the rejecting graph $y$ will be chords internal to the sides. Give each $v_i$ a spoke to **one** fixed $u$ vertex of the opposite side, say $u_0$ there. Spokes are absent from $y$ and distinct. First in the common order put all spokes with $`z=h=\beta`$, then all fixed edges with $`z=h=1`$.

On the $M$ consecutive indices of each side use the hierarchy of aligned blocks of lengths $`B,B^2,\ldots,B^k`$. Process one block at a time, children before parents, in any fixed order respecting this rule. A block starting at $a$ of length $`Bc`$ has $B$ children of length $c$, down to individual indices. For $`1\le j\lt B`$ write

```math
i=a+jc,\qquad \ell_j=2^{\nu_2(j)},\qquad
\epsilon=\alpha c,\qquad d_i=\ell_j\epsilon .
```

Here $`\ell_j`$ is the largest power of two dividing $j$. Each gap belongs to just one block by this rule. Add the chord $`v_a v_i`$ to $y$ for each such gap. There are no other edges of $y$. In this block process

1. the gaps in **increasing** $`\ell_j`$ order, with $`z=1-\epsilon`$, $`h=1-d_i`$,
2. then the chords in **decreasing** $`\ell_j`$ order, with $`z=1`$, $`h=d_i`$.

Break ties arbitrarily. Unused edges have $`z=h=0`$ and can come last. The graph $y$ has precisely two odd connected components.

There are $`B/(2\ell)`$ indices with $`\ell_j=\ell`$ at each of $k$ scales, so $`\sum_j\ell_j=kB/2`$. There are $`M/(Bc)`$ blocks of that size on a side. Thus on **each** side

```math
\sum_i d_i=\frac12,\qquad
\sum_{\text{gaps}}\epsilon=\frac{1-1/B}{k}.
```

The ordinary distance of $z$ from $y$ is exactly

```math
2M\beta+\frac{2(1-1/B)}k=\frac{4-2/B}k .
```

The two contributions are added edge mass and missing edge mass. The largest $d_i$ is at most $`1/(2k^2)`$.

## Odd stars without a global odd factor

In fact $p$ can give mean degree **one** at every vertex of this core example. Put $`p=d_i`$ on each chord and zero on the spokes. On one side let $t_j$ be the total chord mass incident at $v_j$ and $`T_i=\sum_{j\lt i}t_j`$. Thus $`T_0=0`$ and $`T_M=1`$. Give gap $i$ mass $T_i$ and fixed edge $`v_j u_j`$ mass $`1-T_{j+1}`$. These sum to one at each vertex, and $`T_i\le1-d_i`$ because chord $i$ has an endpoint at $v_i$. Each star can select one incident edge with the indicated probabilities. The choices need not agree globally.

## A common distribution for any chosen prefix

Here is a direct witness to the strongest rank requirement. It also supplies the incoming weights for $G$ by orienting sampled forests. For prefixes within the initial spokes or fixed edges, take all fixed edges seen and choose at most one of the available spokes, each with probability $\beta$. The total over all spokes is $`2/k\le1`$.

For a later prefix first consider the part inside the two sides. Use a probability interval of length one, divided into disjoint events of masses $d_i$ over **both** sides. In the event indexed by gap $i$ take all available path edges except that gap, if present. Take chord $i$ if already processed, and no other chords. This gives the required $h$ internally. If the chord has appeared it crosses exactly the break made by deleting that one gap, since its whole path interval has already been processed. It restores connectivity and makes no cycle. If the gap has yet to appear, there is no break.

A gap already seen but whose chord has not appeared will be called pending. Only the currently processed block can have pending gaps. For a pending gap $`i=a+jc`$, the two adjacent groups of $`\ell_j c`$ indices immediately before and starting at $i$ are internally connected using earlier gaps. This is because all intervening indices within the groups have smaller scale at their block, or belong to already finished descendants. The two groups remain connected in their respective pieces in event $i$. In this event include two spokes, choosing one leaf $v$ uniformly in each group. They have a common opposite endpoint. They reconnect the pieces through it and create no cycle.

At a fixed scale the pairs of groups are disjoint. Each participating spoke consumes probability $`d_i/(\ell_j c)=\alpha`$. Over the $k$ scales the total is at most $\beta$. Let $D$ be the total mass of pending events. The remaining spoke probabilities sum to $`2/k-2D\le1-D`$. Allocate them disjointly in the nonpending events, at most one spoke there. Such a spoke joins different sides. This completes the joint forest sample with the required $h$.

For the sampled graph take the same spokes, all seen fixed edges and all seen chords. Retain every seen gap except that in its own deletion event it is omitted from the graph with conditional probability $`\epsilon/d_i`$. The resulting means are $z$. Every deleted forest gap that is present in the graph has its endpoints reconnected by the chord or by the two spokes. Every other seen chord has its path endpoints connected too, since the entire path interval was processed and any break there was repaired. Thus the sampled forest spans the sampled graph. The same test works for every prefix, with no requirement to sample the prefixes together.

## Earlier-edge controls in the greedy lift

The prefix distributions alone would permit bypass paths using the current edge. We separately verify all the earlier-edge conditions of $G$.

**Bypass flow for a gap.** Send $`d_i-\epsilon`$ between its endpoints using the two groups above. Split uniformly at the available leaves on each side, going to the same opposite vertex via the spokes and returning. Each spoke needs at most $\alpha$. Internal tree segments have $`h\ge1-1/(2k^2)`$, more than the entire flow. All these edges precede the gap.

**Bypass flow for a chord.** In each completed block a unit can flow from its first $v$ to every individual $v$ in it, separately and moving to the right. Prove this while processing its chords, using the assertion already proved inside the children. For index $j$, put $`j'=j-\ell_j`$. If positive, $`j'`$ has larger scale and its first child vertex $`v_{a+j'c}`$ already has unit supply from $v_a$. Otherwise start at $v_a$. From there through child boundary $j$ all gaps at this block have scale at most $`\ell_j`$, hence capacity at least $`1-d_i`$. Inside each child use its unit flow to the last $v$, then the fixed edge. Concatenation uses disjoint successive intervals. This routes $`1-d_i`$ before the chord. Adding the chord itself with capacity $d_i$ gives the full unit to $v_i$. This also extends to each vertex inside that child by its internal flows. Singleton children start the induction.

**Exclusion potentials.** Regard an earlier edge as having length $`1-z_e`$. It suffices that the distance between the current endpoints be at least their $h$, since truncated distance from the first endpoint supplies the potentials. Before a fixed edge or gap the endpoints are disconnected within the earlier part of their own side. A detour through the other side uses at least two spokes of length $`1-\beta`$. For an initial spoke any nonempty earlier path costs at least $`1-\beta\ge\beta`$. For a chord, collapse each child to a point at zero cost. Within this block the earlier chords attach child zero to indices that are multiples of $`\ell_j`$ different from $j$. The child boundaries cost $\epsilon$ each. Reaching $j$ from zero therefore costs at least $`\ell_j\epsilon=d_i`$. No ancestor has been processed yet. Absent unused edges have unit length.

## Reachability formulation

For a root take the entire home side and one uniform vertex on the opposite side. This gives an even mixture with symmetric marginals one inside and $`1/(2M-1)`$ outside. The only positive cross edges are spokes with $`\beta\le1/(2M-1)`$, so the edge difference conditions hold. Each home target separately admits a unit flow under $h$ because all home vertices receive unit flows from the first vertex as proved above. Indeed every separating cut for two home vertices separates one of them from the first vertex and has capacity at least one. Equivalently use the complete home spanning trees obtained by replacing the single sampled gap at the final prefix. Their mixture suffices for any pair.

There is total spoke capacity $`2/k`$, enough to serve one opposite target at its marginal. Split that demand among spokes, routing the two ends within their own sides using the home trees. Each target has its own capacities, and summing the flows gives the previous aggregate capacities. Thus both controls hold at once.

The missing requirement is [consistency across different prefixes](coupling.md). In particular a pending event uses two spokes that, once its chord is available, cease to be needed. The separate distributions do not assert that a realized earlier forest extends to the later one.

## Exact order of the margin for the polynomial lift

For $G$ itself, even with the symmetric reachability and separate target flows, the $`1/\log n`$ order of the margin in [the upper construction](forest.md) is tight. We can dispense with all but **one level** of blocks when the exact distributions at intermediate prefixes are no longer demanded.

Keep $`B=2^k`$ and set

```math
M=B,\qquad \alpha=\beta=\frac{1}{Mk}.
```

Use a single block on each side, with $`c=1`$. Again $`\sum_i d_i=1/2`$ on each side and the distance is $`(4-2/B)/k`$. Now $`d_i\le1/(2k)`$. The degree-one construction and the final forest distribution are unchanged. There are no pending gaps at the final prefix, so at most one spoke is sampled. This gives all required forest inequalities. For a gap the earlier bypass needs at most $`d_i/\ell_j=\alpha=\beta`$ per spoke. These flows have separate capacities, so they need no simultaneous allocation across scales. The chord flows, exclusion potentials and reachability checks still apply.

Use [the same order embedding](order.md) with this $M$, taking the largest $k$ for which $`C(12\cdot 2^k)^2\le n`$. This gives $`k=\Theta(\log n)`$. Thus for every one fixed order the polynomial system has ordinary margin $`\Theta(1/\log n)`$. In contrast the stronger $`G^*`$ lies between $`\Omega(1/\log n)`$ and $`O(1/\sqrt{\log n})`$. The one-level example cannot certify the latter result by itself since each spoke would then need up to $`k\alpha`$ probability for the pending events.
