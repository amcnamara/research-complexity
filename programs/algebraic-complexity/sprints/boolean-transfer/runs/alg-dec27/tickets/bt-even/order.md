# Moving the joint obstruction into any fixed order

This step transfers the [two odd parts](joint.md) to every ordering of a sufficiently large complete graph. The order can be chosen to optimize the worst-case margin. It must be one order, fixed before the column is selected.

## Realizing a prescribed order of completed paths

Let the host have $n$ vertices. Suppose the example to be transferred has $q$ vertices and $r$ edges of interest in any prescribed order. For $`n\ge C(q+r)^2`$ with a sufficiently large absolute constant $C$, the host has distinct vertices representing the $q$ vertices and internally disjoint paths of length eight for these $r$ edges. The last host edges on the paths, in order of appearance, occur in the prescribed order. There is also space for a new pendant vertex at each internal vertex of every path.

Scan the host order until at least $`\lfloor n/16\rfloor`$ vertices have reached degree $`\lfloor n/4\rfloor`$. Call those vertices hubs, forming a set $H$, and the remaining vertices $U$. A single step adds at most two hubs. Each hub has at least $`n/8`$ neighbors in $U$ using already scanned edges, called early. Each vertex in $U$ has early degree at most $`n/4`$.

Use [dependent random choice](https://arxiv.org/abs/0909.3271). Draw four independent uniform vertices from $U$ with replacement. The expected number of hubs adjacent early to all four is at least $`|H|/8^4`$. Among these hubs the expected number of pairs having fewer than $`\sqrt n`$ common early neighbors in $U$ is at most

```math
\binom{|H|}2\left(\frac{\sqrt n}{|U|}\right)^4=O(1).
```

Maximize the difference and delete one hub for each offending pair. This gives a set $D$ of linearly many hubs, every two sharing at least $`\sqrt n`$ early neighbors in $U$. By counting the early edges from $D$ to $U$, linearly many vertices of $U$ have at least $`|D|/16`$ early neighbors in $D$. Use these as possible ports.

1. Reserve $r$ disjoint paths of length two between pairs of ports, with both edges **late**. Choose all $`2r`$ ports first. Each pair has at least $`|U|-n/2-2`$ common late neighbors inside $U$, so the middle vertices can be fresh and outside the port set.
2. Sort the paths by the later of their two edge positions and assign them to the prescribed edges in that order. Represent the $q$ original vertices by distinct hubs in $D$.
3. Connect each port to its designated hub by an early path of length three. From the port take a fresh early neighbor in $D$ outside the representatives, then a fresh common early neighbor in $U$ of that hub and the designated hub, then reach the latter. Avoid all reserved middle vertices, ports and previously used internal vertices. The two available counts are linear and at least $`\sqrt n`$, respectively, whereas only $`O(q+r)`$ vertices are forbidden. The two wires and the late middle path have length eight in total.

This assignment can choose which of the two legs of the middle path touches which wire. All choices precede construction of the fractional witness on the host.

## Preserving the constraints

Transfer the example with $`q=4M-2`$, $`r=8M-6`$ by taking all fixed edges, gaps, chords and spokes as edges of interest. Add one pendant edge to a private new vertex at each of the seven internal vertices of each path. The **completion edge** is the last of the eight path edges in the host order. On it keep the original $z,h$ and reject bit. All other path edges and all pendant edges have $`z=h=1`$ and are present in the reject. Place the original value of $p$ on every path edge and one on every pendant edge.

At an internal path vertex the two path bits can be equal with the prescribed marginal and the pendant bit is one, giving odd degree locally. Original stars keep their old local distributions. The first example's degree-one assertion applies to the original stars and is unnecessary at the new stars.

At **any** host prefix, take the original prefix of completed paths. Expand its joint graph and forest samples on completed edges. When a completion edge is absent from one sample, include the two separated pieces in that sample. Incomplete paths are disjoint segments, each containing at most one original endpoint. Add available pendant edges. All extra segments attach as trees or remain isolated trees, so the expanded forest is still a spanning forest of the expanded graph. This proves the prefix requirement including the final forest constraints.

For the bypass condition, route along the two pieces of the current path to its original endpoints, and expand the earlier paths used for the original flow. Internal capacity one suffices. For the exclusion potentials, an incompletely scanned path cannot connect its original endpoints. Any earlier route between the endpoints of a noncompletion path edge using positive-input edges would have to complete the rest of that path, including its still later completion edge. A pendant edge has no such earlier route either. For a completion edge the alternative routes reduce to routes in the original earlier graph, with the same lengths. An unused edge has length one, which alone meets any required bound. Thus the earlier distance inequalities still hold.

Each internal vertex and its pendant preserve parity together. Each present original edge puts all seven such pairs on one side. A spoke divides them three and four between the sides. Orient half the spokes to put the larger portion on each side. The two main components therefore have equal odd size $`s=58M-43`$. Pair off all remaining host vertices, taking $`z=h=p=1`$ there. All other edges are absent and have zero coordinates. One obtains an actual reject on all $`N=\binom n2`$ input bits. The ordinary distance is unchanged.

For the old symmetric reachability control on the main components, take the home component and a uniform subset of odd size $b$ of the opposite one, with $b$ the least odd integer at least $`\beta s`$. Then $`\beta\le b/s\le\beta+2/s\le2/k`$. Thus the difference constraints hold even on a spoke and each individual target can be served by the total spoke capacity. Within each main part there is unit capacity to each target, by expanding the final home tree mixtures. On an unused pair take exactly that pair as the root component. Summing target flows gives the old aggregate budgets.

## Rate

For each sufficiently large even $n$ choose the greatest integer $`k\ge3`$ satisfying $`C(12\cdot 2^{k^2})^2\le n`$. Then $`k=\Theta(\sqrt{\log n})`$. The ordinary distance $`(4-2/2^k)/k`$ tends to zero uniformly over the choice of a single order. The bad column and point may depend on that order. The argument does not assert a simultaneous bad point for a lift using many orders.
