# A binary covering DAG from a tree decomposition

On any connected finite simple graph $C$ of maximum degree three with $n$ vertices, treewidth $w$ and a fixed odd charge, the [full product vertex cost](local.md) satisfies

```math
2n-1\le P(C)\le(3n-2)2^{2w+3}.
```

For the lower bound any vertex can be the only defect. The desired set of odd-degree vertices is the symmetric difference of the charge support and that singleton. Pair this even set along paths, adding the paths modulo two. Put both input bits equal to the resulting edge values. Count distinct reachable sinks and incoming edges as in [the component argument](local.md#paying-for-the-reported-star). For $n=1$ use the single sink.

## A tree of vertex sets

Start with a width $w$ tree decomposition, so bags have at most $w+1$ vertices, every edge has both ends in a bag and the bags of each vertex form a nonempty connected subtree. We need a rooted binary tree with the graph vertices as its leaves. At an internal node with children $X,Y$, use these letters also for the sets of descendant vertices. Require that at most $2w+3$ edges have endpoints in different parts among $X,Y$ and the outside.

Here is a construction. Attach a temporary leaf $`p_e`$ to a bag covering each edge $e$, copying that bag to the leaf. Replace high-degree bag nodes by binary trees of identical bags so the underlying unrooted tree has degree at most three and the new temporary leaves have their own pendant segments. For each graph vertex $v$ choose one incident edge $`e_v`$. Subdivide the pendant segment of $`p_{e_v}`$ at a new point $`h_v`$ and attach a permanent leaf labelled $v$ there. Use a distinct subdivision point for every vertex, even when two choose the same edge. Copy the pendant bag to each subdivision point.

Consider a branch node $z$ of this tree. Removing it gives up to three parts. For every graph edge $e=uv$ whose permanent leaves lie in different parts, at least one endpoint, say $v$, has its leaf in a different part from $`p_e`$. Charge the edge to one such $v$. The path from the leaf of $v$ to $`p_e`$ goes through $z$. The connected-bag property puts $v$ in the bag of $z$.

Except when $z=h_v$, a vertex $v$ can receive at most two charges. Only degree three needs checking. If $`p_{e_v}`$ is on the leaf's side, then its edge cannot be charged to $v$. Otherwise $z$ lies strictly between $`h_v`$ and $`p_{e_v}`$ on the pendant segment. All the **other** incident edge leaves are then on the side of $v$. At most one vertex has $z=h_v$. Thus there are at most $2(w+1)+1$ crossings.

Keep the minimal tree joining the permanent leaves and suppress degree-two nodes. Root by subdividing any edge. The old branch cuts are unchanged. The new root cut is a coarsening of an adjacent branch partition, or just one edge when $n=2$. This proves the required bound. The temporary leaves do not occur in the resulting search graph.

## States and moves

For a leaf set $X$ let $`\partial X`$ be the edges having exactly one end in $X$, and let $`\chi(X)`$ be the XOR of the charges there. At the tree node for $X$ make a state for each string $u$ of Alice bits on $`\partial X`$. Its rectangle requires

```math
a|_{\partial X}=u,\qquad
\chi(X)\oplus\bigoplus_{e\in\partial X}u_e b_e=1.
```

For fixed $u$ the second condition is solely Bob's. The displayed parity is precisely the parity of the defects in $X$, since internal contributions cancel. At the root the single state is full. At a singleton every nonempty state is a valid whole sink for that vertex.

At a parent $Z=X\cup Y$, split Alice by her bits on the $k$ edges from $X$ to $Y$. These and the existing state fix the Alice boundary patterns of both children. Their defect parities XOR to one. Bob can therefore split by which child has odd parity. Use the corresponding child state as the next node, **forgetting** the other conditions. Each pair is covered and the state is shared across every parent history with the same remaining pattern. No partition of a union of histories is needed.

If $b$ is the size of $`\partial Z`$, there are at most $`2^b`$ parent states. Each uses $`2^k-1`$ binary Alice nodes and at most $`2^k`$ binary Bob nodes, including its root. Since $b+k\le2w+3$, this is at most $`2\cdot2^{2w+3}`$ internal nodes per tree split. The at most $`2^3`$ states per leaf are included separately. Use $n-1$ splits and $n$ leaves. Empty rectangles and redundant steps may be bypassed. This gives the asserted bound with all physical nodes counted.

The construction extends the one-edge tree states in [the active-table comparison](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/sharp.md#a-rectangle-graph-priced-by-cycle-rank). No assumption on cycle rank is needed. In particular, naming one implication on every edge outside a spanning tree leaves **all** vertices in the charged component yet gives linear cost in the number of those vertices. A path of arbitrary length can likewise be substituted for an edge of a guest graph without necessitating an exponential dependence on its length.
