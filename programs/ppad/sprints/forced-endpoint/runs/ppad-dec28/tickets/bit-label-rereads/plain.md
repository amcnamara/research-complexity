# Nearly one reread per chord in the original coordinates

Use the [model and graph](rereads.md#cost-and-objects) with identity names or a coordinate permutation and any number of fixed padding bits. This section counts **all** additional reads. The alternating cycle has $`2n`$ edges and there are $`M-2n=\lceil n/2\rceil`$ chords. At polynomial width the leading term for the minimum number of repeats is $`M-2n`$ on the deterministic construction. More precisely,

* every polynomial-width family has $`R\ge M-2n-O(n\log\log n/\log n)`$ on that construction,
* there are graphs of the existence construction with $`R\ge M-2n-O(n/\log n)`$ for every polynomial-width family,
* on **both**, some polynomial-width scans use $`R\le M-2n-\Omega(n/\log n)`$.

Thus on the indicated existence sequence even the order of the saving is sharp. The [simple traversal](rereads.md#width-scales-and-upper-bounds) already attains the leading term at constant width. This analysis does not assume that the repeated edges form a matching or that each is read just twice.

## Count block incidences

Take a positive integer $B$. Suppose every set of at most $B$ edges has a forest retaining at least a $`1-\delta`$ fraction, with $`0\le\delta\lt1`$. We prove the finite inequality

```math
(1-\delta)M-2n
\le (1+\delta)R+
1024\left(\frac{M+R}{B}\log w+2\right).
\qquad (2)
```

After inserting skipped reads as in the [model](rereads.md#cost-and-objects), cut time into $q$ nonempty blocks with at most $B$ **edge read occurrences** per block. Include all intervening nonedge positions, so $`q-1\le(M+R)/B`$. Write $`b_e`$ for the number of distinct blocks containing an occurrence of edge $e$. Then $`\sum_e(b_e-1)\le R`$. Even if an edge is used very often within one block we count it once there.

Call edges in at least four blocks heavy. Let $H$ denote their count here. Call other edges light and put $`r=\sum_{e\ {\rm light}}(b_e-1)`$. Thus $`R\ge r+3H`$. For a vertex $v$, form a graph on the $`s_v`$ blocks containing at least one light edge incident to $v$. For each such edge connect all its blocks by a tree on them. Denote the number of connected components by $`c_v`$, zero for an empty graph. Adding a link reduces the component count by at most one. Hence

```math
s_v\le c_v+\sum_{e\ {\rm light},\,e\ni v}(b_e-1).
```

At a vertex touched by a heavy edge there are at most two light edges, so $`c_v\le2`$. Among all other vertices let $X$ count those with $`c_v\ge2`$. They have at most three components. As at most $`2H`$ vertices meet heavy edges,

```math
\sum_v s_v\le 2n+2H+2X+2r.
\qquad (3)
```

Apply the forest condition in each block to its distinct light edges. The forest size there is at most the number of vertices they touch. Sum over blocks to obtain

```math
(1-\delta)(M-H+r)\le \sum_v s_v .
```

With (3) this implies

```math
(1-\delta)M-2n
\le (1+\delta)r+(3-\delta)H+2X
\le (1+\delta)R+2X .
\qquad (4)
```

Deleting heavy edges **only in the count** avoids any assumption on their span. The accepting computation still sees every one.

## Two colours of time blocks

Colour the $q$ blocks independently by fair coins. These temporary colours have no connection to the endpoint bit. Say a vertex counted by $X$ separates if **each component** at the vertex is monochromatic and both colours appear. Each of its incident edges is then read in just one colour, and there is an incident edge in each colour. This condition permits the same edge to be used in several different blocks of its colour. With $`s_v\le9`$ the probability is

```math
(2^{c_v}-2)2^{-s_v}\ge1/256 .
```

Fix a colouring. Suppose $t$ left vertices separate. Freeze two left labels at distinct vertices sharing a right neighbour to unequal values. Choose one value so its raw edge bit there is one. Every left labelling extending the freeze lies outside the right layer and differs from zero. Keep all remaining labels fixed except for the separating left vertices outside the freeze. This gives at least $`2^{t-2}`$ accepted words. All colour bits and padding agree.

Record the states at the $`q-1`$ internal boundaries. Two different labellings in this family cannot give the same record. Otherwise take the reads in one time colour from the first computation and in the other from the second. This is a consistent word. Any coordinate at which the words differ is incident to a varied left vertex and hence is read in a single time colour. All other coordinates already agree. The common states give acceptance, by composing the chosen block transitions. But a left vertex with differing labels has incident corrected bits of both values, and the frozen pair still excludes the right layer. This contradicts exactness.

Thus $`t\le(q-1)\log w+2`$. For right vertices use unequal right labels sharing a left neighbour, with one raw edge bit one, and interchange the shores. The same bound applies. Taking expectations,

```math
X/256\le 2((q-1)\log w+2).
```

With (4) this proves (2). A single prefix cut would miss a difficulty here. A repeated bit could span that cut even though its intermediate uses and the other incidences of its vertex split into several disconnected groups of blocks.

## Consequences for the two graph constructions

All claims below about polynomial width take $`\log w=O(\log n)`$, as follows also for polynomial padding and polynomial width in the printed input size. We can suppose $`R\le M`$, since larger values already give the stated lower bounds. Put $`B=\lceil(\log n)^3\rceil`$.

**Greedy chords.** The [printable graph](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md#polynomial-time-generation-independently-of-the-two-locality-bounds) has girth at least $`g=\lfloor(\log n)/2\rfloor`$. For each connected component containing a cycle in a set of at most $B$ edges, remove leaves until its minimum degree is two. Let $e,v$ now count edges and vertices, and $`t=\lfloor(g-1)/2\rfloor-1`$. The excess $`e-v+1`$ is unchanged. The directed-edge walk in the cited graph proof gives

```math
2^{3(e-v)t/e}\le v\le e\le B .
```

Indeed, after a uniform directed edge, continue uniformly without immediate reversal for $t$ steps. Directed edges stay uniform, and the expected number of binary choices is $`3(e-v)t/e`$ since $`2(e-v)`$ vertices have degree three. For fixed start, each continuation has probability $`2^{-Z}`$ for its number $Z$ of binary choices, and all endpoints are distinct by girth. Thus $`\mathbb E 2^Z\le v`$, giving the inequality by convexity. Since $`e\ge g`$, a spanning forest loses at most the fraction

```math
\delta=\frac{\log B}{3t}+\frac{1}{g}=O(\log\log n/\log n).
```

Acyclic components lose nothing. This and (2) give the first lower bound. More generally the same calculation with variable $B$ gives a width cost for savings exceeding this forest loss.

**A choice in the existence construction.** We refine the [random matching calculation](https://github.com/amcnamara/research-complexity/blob/b1ebc66f983f4df9dcd1d8bff6e58ff5f88fb169/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/graphs.md#linear-exponent-by-existence). Before pruning, add a uniform perfect matching to the alternating cycle, allowing parallel pairs. Use the following parameters for $`g\le u\le n/2`$.

```math
g=\lfloor(\log n)/10\rfloor,\qquad \eta_u=8/\log(n/u).
```

For this one size the probability that some $u$ vertices span more than $`(1+\eta_u)u`$ edges is at most $`(48(u/n)^{\eta_u})^u=(48/256)^u`$. To recall the count, a set in $p$ runs along the cycle has $`u-p`$ cycle edges. There are at most $`\binom{2n}{p}\binom{u-1}{p-1}`$ such sets. Each violation requires at least $`\lceil p+\eta_u u\rceil`$ internal matching edges. Selecting the left endpoints costs at most $`2^u`$ choices, and the chance for all those partners to lie inside is at most $`(u/n)^{p+\eta_u u}`$ by sampling without replacement. Bounding the first binomial by $`(2\mathrm{e}n/p)^p`$ and the second by $`2^u`$, then using $`(2\mathrm{e}u/p)^p\le(2\mathrm{e})^u`$ and $`u\le2^u`$, gives the estimate.

Summing from $g$ gives $`o(1)`$. The earlier short-cycle count bounds the expected number of cycles of length below $g$, including parallel pairs, by $`\sum_{l=2}^{g}2l6^l=o(n)`$. Indeed the last matching step closing the cycle is forced, and $j$ prescribed matching edges have probability at most $`(2/n)^j`$. With probability tending to one we can delete a matching edge of every short cycle and still have enough to trim to $`\lceil n/2\rceil`$ chords. Deletion preserves all upper bounds on the induced edge counts. This proves existence, with no deterministic construction claimed for this part.

For any $`B\le n/4`$, a cyclic component in a set of $B$ or fewer edges touches at most $`2B`$ and at least $g$ vertices. Its spanning tree loses a fraction at most

```math
\delta=\frac{8}{\log(n/(2B))}+\frac1g .
```

Indeed $`e\le(1+\eta_v)v`$ implies $`e-v+1\le\eta_v e+1`$. This single choice of graphs meets the earlier forest condition at some linear scale for each fixed pair of locality bounds, by taking the scale constant sufficiently small. For polylogarithmic $B$ it gives $`\delta=O(1/\log n)`$. In (2) the boundary contribution at our chosen $B$ is $`O(n/(\log n)^2)`$, giving the second lower bound.

For a width-dependent version put $`s=\max(1,\log w)`$. If $`s=o(n)`$, set $`B=\lceil\sqrt{ns}\rceil`$ instead. The two loss terms are now $`O(n/\log(n/s))`$ and $`O(\sqrt{ns})`$. Thus

```math
R\ge M-2n-O\big(n/\log(n/s)\big).
```

In particular saving any fixed positive fraction of $n$ compared with the chord count requires exponential width on these graphs.

## Saving repeats by keeping short cycles

Here only the degree bound, connectivity and $`M\ge 5n/2`$ are needed. There are $`k=\Omega(n/\log n)`$ vertex-disjoint cycles. To see this, greedily choose a shortest cycle and remove all its vertices while the number of vertices already removed is below $`n/8`$. At that point in any iteration, the edge count minus the vertex count is still at least $`n/2-2(n/8)=n/4`$, since deleting one vertex decreases this difference by at most two. Peel vertices of degree at most one in a temporary copy. The difference cannot decrease and at most $`3n`$ edges remain. If the girth were large, the same walk argument as above on the remaining graph would give $`2^{t/4}\le2n`$ for $t$ just below half the girth, since $`3(e-v)/e\ge1/4`$. The walk count works also on a disconnected graph with minimum degree two. Thus there is a cycle of length $`O(\log n)`$ at each step. Remove only the chosen cycle's vertices in the working graph. Reaching $`n/8`$ deleted vertices takes the claimed number of cycles.

Contract these disjoint cycles in the original graph, drop loops and take a spanning tree, selecting one representative edge per tree edge. Uncontract and keep all cycle edges as well. The resulting spanning subgraph $T$ is a tree of cycles and singleton vertices, with

```math
|E(T)|=2n-1+k .
```

We give a fixed schedule reading its edges once and each other edge once at each of its ends.

1. In every connected piece of $T$ there is a set of at most two vertices whose deletion leaves pieces of at most half the size. To see this, contract the remaining intact cycles and weight each contracted node by its vertex count. All other edges are bridges. Take a weighted centroid of this tree, found by moving into a side heavier than half as long as one exists. A singleton centroid works directly. For a cycle centroid, give each cycle vertex weight one plus the sizes of branches attached there. Delete one cycle vertex. On the remaining path delete the first vertex where the running weight would exceed half the original piece size, if there is one. Both leftover arcs with their attachments have size at most half. Every branch detached at a deleted vertex had size at most half by the centroid choice.
2. Order vertices by listing the separator first, then recursing on the components one at a time. At a cut, every edge of $T$ crossing between listed and unlisted vertices has an endpoint in a separator on the current recursion chain. Completed sibling pieces have no edges to unstarted siblings. At most six edges per level can therefore cross. There are $`O(\log n)`$ levels.
3. At a vertex, read each incident edge of $T$ with a later other end, retaining its corrected bit until that end. Use the saved bits for the edges to earlier ends. Also read each incident edge outside $T$ at this vertex, regardless of its other end. Check equality for this vertex and update the corresponding shore flag. The order specifies which bits are live, so only $`O(\log n)`$ bits of state are needed. Read colour and padding once and accumulate the nonzero test on raw edges.

This uses polynomial width and exactly $`M-2n+1-k`$ repeats. Cycles, the spanning tree, separators and local memory updates can all be constructed in polynomial time. There is no assumption about knowing the values to choose an order.

## Changing the next query using the values

The fixed-sequence hypothesis matters even without a change of names. Here is a deterministic **read-once** adaptive scan with polynomial width on the very same labels.

Order edges so every edge after the first meets the previous connected set, and work with offset-corrected bits. Follow this order until the first bit differing from the first value. If it never occurs, the two common words are the only possibilities for the blue, correctly padded data, and we reject. Otherwise the differing edge meets an earlier edge at a known vertex. That vertex's shore test has failed. It suffices to check the opposite shore.

The stopping index determines the entire set of inspected edges and which test to keep, breaking endpoint ties by index. One bit determines all those corrected values, since only the last was different. Visit all remaining edges grouped by the surviving shore's vertices, comparing with each other and with any known values in the group. Even a fully read group must be checked. Its test, and the known comparisons in partly read groups, can be precomputed for each stopping index and first value. Track nonzero on raw bits, and check colour and all padding once. The stopping index and a constant number of bits suffice at a given time. This gives width $`O(m)`$ and polynomial print. It works also when the first difference spoils both shores. Every path inspects each position at most once, although its future order depends on the bits. This refutes an extension of (2) to such paths.
