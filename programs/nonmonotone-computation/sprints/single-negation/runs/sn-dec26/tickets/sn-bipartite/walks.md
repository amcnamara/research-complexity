# When the tested graph has no four-cycle

Here a four-cycle means any simple cycle of length four, even one with chords. In its absence the [endpoint criterion](criterion.md#endpoint-choices) has an elementary description.

> A finite simple graph with no four-cycle passes exactly when each connected component is bipartite or has at most one cycle.

Thus two triangles meeting in one vertex also give a six-pair reduction by (7). A pair of disjoint pentagons joined by one edge gives a reduction of maximum degree three. Maximum degree two always permits [the distinct representative construction](colors.md#distinct-representatives-for-edges). The four-cycle proviso matters. The [two-page book](boundary.md#at-most-five-pairs-all-pins) passes despite having two triangles sharing an edge.

## Propagation on a walk

Write an arrow toward the assigned endpoint of a signed request. Along a walk with no immediate reversal, label each interior edge by the vertices immediately before and after that edge. Equivalently, on a segment $`a,b,c,d,e`$ use label $`\{a,d\}`$ on $`\{b,c\}`$ and label $`\{b,e\}`$ on $`\{c,d\}`$. Coincident entries within a label give a singleton.

These are legal labels since the graph is simple and the walk never immediately reverses. The only possible intersection between the two labels would require $`a=e`$. This would give a four-cycle since $`a\ne c`$ and $`b\ne d`$. Also, each label contains the other edge's endpoint away from $c$. Therefore with alternating signs an arrow $`b\to c`$ forces $`c\to d`$, by the conflict prohibition. This implication applies to walks with repeated edges or vertices, as long as the local conditions hold.

On an odd cycle use the same labels cyclically. Pick any sign and any one edge, and traverse the cycle in the direction of that arrow. The implication propagates around the cycle, coming back to the starting edge with opposite sign. A second tour then shows that **both signs on every cycle edge point in the same cyclic direction** for these labels. This includes a triangle, on which all these labels are singletons.

## A second cycle creates a contradiction

Suppose a connected component contains an odd cycle $C$ and at least one other cycle. There is a walk $P$ of positive length from $`u\in C`$ to $`v\in C`$ using no edges of $C$, with no internal vertices on $C$ and no immediate reversal. The endpoints may coincide.

To see this, grow a forest from the vertices of $C$, adding each other vertex once by an edge to a previously included vertex. Each tree has one root on $C$. The cycle and forest alone have just one cycle, so take an extra edge. Go from the root of one endpoint down its tree to the edge, traverse it, and return from the other endpoint along its own tree path. This also works for a chord and for an extra edge within one tree. Using an edge outside both the cycle and the forest prevents immediate reversal at the joins.

For the cyclic direction forced above, let $`p(w)`$ be the predecessor of $w$ on $C$. Form the extended walk

```math
p^3(u),\ p^2(u),\ p(u),\space
\underbrace{u,\ \ldots,\ v}_{P},\space
p(v),\ p^2(v),\ p^3(v).
```

Follow the first three cycle edges in the forced direction and the last three against it. There is no immediate reversal at the attachments because $P$ uses no cycle edge. The first interior edge $`\{p^2(u),p(u)\}`$ has its cyclic label. Its arrow points forward for either starting sign. The last interior edge $`\{p(v),p^2(v)\}`$ also has its cyclic label. Its arrow points backward for either final sign. Alternating the signs between them contradicts propagation.

Every connected nonbipartite graph has an odd cycle, as seen by taking the first edge with equal depth parities in a rooted spanning tree coloring and joining its endpoints along the tree. This proves necessity. For sufficiency, use the bipartition or distinct representatives in each component, ignoring labels. A conflict would be internal to one component.

**Scope.** This proof concerns the graph criterion. Failure gives the one-guard transfer with isolated data and marker positions from [the reduction](criterion.md#if-the-graph-fails). No hardness assumption enters the graph characterization. It does not by itself decide which side of the unrestricted deletion question holds.
