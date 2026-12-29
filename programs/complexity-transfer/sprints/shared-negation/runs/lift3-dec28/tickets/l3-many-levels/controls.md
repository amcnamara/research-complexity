# How many levels can local extension tests actually remove?

**SPREAD · reuse · controls.** Use [the fixed ordered host, grid and physical basis](paths.md#fixed-comparison) throughout. The height $H$ is the maximum number of distinct scalar values on a nested chain of positives. Each explicit circuit below produces **all** the scalar thresholds in one binary monotone circuit, before any NOT. Their sizes including the final decision are $`o(P^8)`$.

## Local extension alone has height one

For a vertex set ask whether all its vertices can be supplied with enabled tuples whose addresses agree on every edge internal to the set. The other incidences are unconstrained. A positive passes every such test. Counting passes over logarithmic-size sets, however many there are, has $H=1$. This is the first problem with that proposed example. Even adding exact rank in the grid cannot help this count beyond the following limit.

If all tested sets have at most $b$ vertices, take a simple path on $b+1$ vertices. Such paths exist for logarithmic $b$ on the fixed expander. For instance in depth-first search, when a third of the vertices have finished, every edge leaving them goes to the current stack. Expansion and degree four give a linear stack, which is a simple path. To make the endpoint groups distinct, allow a bounded extension. Start at one end of the long stack. Among the next $g+1$ vertices starting at distance $b$ along the stack, choose one outside the first group, where $g$ bounds the group order.

Use the two endpoint matches and the conflict of [the path placement](paths.md#one-common-rank-interval). Any test missing one path vertex still passes on the conflict. Propagate the two different endpoint bits inward until the first gap on each side, and choose zero on the remaining pieces and off the path. Nonpath chords cause no additional requirements. Both signs therefore have identical counts throughout a padding sweep, proving

```math
 F_0-F=O(b+1).
```

This argument also applies to any monotone postprocessing of these flags and exact rank. It uses no lower premise. For a partition into two or more sets one can even use a single crossing edge of the partition. If its ends belong to one old rank group the conflict could make that group's list empty. To avoid that problem, take a path of bounded length ending in distinct groups with some tested partition boundary on the path. If the initial endpoints are in the same old group, take a shortest path from their two-element set to the exterior of that group. It avoids the other endpoint. Prepend the initial edge. The old group has bounded size. Each test misses at least one path vertex, giving only $O(1)$ loss.

## A sharp count at nonconstant height

Use the graph of old rank groups with adjacency across crossing edges. Let $d$ bound both the number of vertices and the number of crossing incidences in one group, increasing the fixed constant as needed. The graph has bounded degree, and there are $`N=\Theta(P)`$ groups. Choose $`21\le k\le c\ell`$ with $`\ell=\log_2 P`$ and a sufficiently small positive constant $c$. Test local extension on the unions of all connected sets of at most $k$ groups.

**Every negative with $`R\ge D-k`$ fails at least one test.** An empty group list already gives such a failure. Otherwise a covering column gives one affine equation on each group's entire list by summing the local parity equations. The internal edges cancel. A group with a nonzero remaining slope has lost at least one dimension. There are at most $k$ such groups, and all other equations hold identically. Use just the crossing edges with nonzero slope to form components on the affected groups. The sum of all right sides is odd, so one component has odd sum. Its equations are inconsistent because each internal slope now occurs twice and no active slope exits. This component gives a failed local extension. The group union need not be connected internally in the physical graph.

For $`k=21`$ batch the extension tests into bundles of $`\lceil\ell\rceil`$ tests each, allowing a final smaller batch. Output one AND flag per bundle. For growing $k$ one may keep the individual flags. Now partition the list of groups into batches of $`b=\lceil\ell\rceil+k+1`$ groups, discarding the last incomplete batch. For each full batch $J$ add an **activation flag**

```math
 \left[\sum_{i\in J}\dim S_i \ \ge\ \sum_{i\in J}d_i-k\right],
```

where $S_i$ is the local affine hull as in the selector and $d_i$ the number of crossing incidences at group $i$. Use the unweighted sum of all output flags as the single observation. With $`m=\lfloor N/b\rfloor`$ activations its height is **exactly** $m+1$. On positives all extension flags pass, while at rank zero each activation fails since $`d_i\ge1`$ and $b\gt k$. Starting with every crossing pinned zero and internal addresses free, release all incidences of one batch at a time. The zero row remains and exactly one activation changes per full batch.

All positives of rank at least $D-k$ have the maximum observation. All negatives there have strictly less. Consequently no charged pair starts at $`p\ge\lceil(D-k)/7\rceil`$. The starting selector values of charged pairs are strictly increasing. Thus

```math
 F\le 1+\lceil(D-k)/7\rceil,\qquad
 F_0-F\ge (k-14)/7 . \qquad (4)
```

For the reverse order estimate, take the preceding conflict path with more than $dk$ vertices and endpoints in different groups. All extension tests pass, and the entire vector of individual group dimensions agrees on the two signs. This includes all the activations. Hence $`F_0-F=O(k)`$. In particular the following two cases both have $`H=\Theta(P/\ell)`$.

* At $k=21$ the loss is $`\Theta(1)`$. The flags have total vertex support $O(P)$ and individual support $`O(\ell)`$, attaining the order of (1) in [the count bound](paths.md).
* At $`k=\lfloor c\ell\rfloor`$ the loss is $`\Theta(\ell)`$. The number of tests has increased. This is a logarithmic loss **in total**, not a logarithmic loss at each activation.

## Prices

There are at most $`N(d+1)^{2k}`$ connected sets to test. Traverse a spanning tree from a chosen starting group and pad with waits. A set on at most $dk$ vertices has a monotone local test by OR of at most $`16^{dk}`$ conjunctions of at most $dk$ enabled ports. Keep only tuple choices agreeing on internal edges. The circuits are nonuniform and the consistency of a fixed choice is checked off line. Choose for example $`c\le1/(8(2\log_2(d+1)+4d+1))`$. Both the number of flags and the total cost of these tests are $`O(P^{3/2})`$ eventually. The sum of squared supports is $`O(P^{3/2}\ell^2)`$ even without batching.

All rank activations together fit in $`O(P^2)`$ by the shared local enumeration and unary additions. For $M$ flags use a further $`M(M+1)`$ gates to give all count thresholds, by inserting each bit into a unary prefix sum with one AND and one OR per position. The observation is on the full cube and has at most $M+1$ values. Thus $`S=O(P^3)`$ suffices jointly, even using separate local evaluations. No lower estimate has counted a shared gate multiple times.

For the exact $F$-level grid decision use [the simultaneous decoder price (2)](../l3-grid-order/scalar.md#pay-for-the-supplied-code) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736`. All thresholds of the original tag cost $`O(P^7)`$ by clipped seven-rank decisions. Threshold products for the attained cells, grouped ORs and suffix ORs cost $`O(P(M+1))`$ additionally. Binary search and the final odd test with flags cost $O(P)$ including $`\lceil\log_2 F\rceil`$ NOTs. This gives $`O(P^7)`$ total, strictly within the cap, with no promise change. The same estimate applies to the examples below and to the bare extension tests for the families just priced. An arbitrary collection of logarithmic supports still requires its own gate check.

## The two-cut test can fail on this class

Choose two disjoint matchings as in [the one-way cuts](../l3-grid-order/rows.md#two-cuts-of-the-observation), on distinct rank groups, each of linear size. In each matching batch edges in sets of $`\lceil\ell\rceil`$. In a batch OR the products of the two endpoint ports selecting one on that edge alone and zero elsewhere. Count passing batches. Starting with the all-zero coherent row, turn on both ports for one edge from each successive batch. This realizes every count on a nested positive chain, giving height $`\Theta(P/\ell)`$.

On either designated cut every subset gives a distinct response function. For a differing index enable only its partner probe, with all other partner probes zero. Whether the first endpoint also supplies an all-zero port is immaterial. Thus both row counts are exponential on those cuts despite the small joint range and linear total support. This shows why failure of a preselected pair of cuts is inconclusive. The [new path argument](paths.md) is free to place its witnesses after the tests are specified. The batch products and ORs cost linear size before counting.

## Finite checks

[controls.py](controls.py) recomputes 16,384 common columns on the complete graph of order five with singleton groups. It checks for a failed extension using at most the lost rank in groups by enumerating edge values. It also checks 806 connected restrictions of path conflicts on a cycle square, all 256 subset responses on a small version of each cut and 251,502 pairs of endpoint parameters in (4) for a saving of at least one level. The asymptotic counts and fixed-family constructions are hand arguments.
