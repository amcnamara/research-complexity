# Checking the routing without the auxiliary grid

The graph of requested measurements already satisfies the ordered-host hypothesis. Taking $H=G$ gives maximum degree five, earlier paths of length at most seven and at most seven passages per cylinder including a tree tube if present. Seven is the least possible maximum earlier length **on this exact graph**. The [reviewed grid](https://github.com/amcnamara/research-complexity/blob/eca5e7aa56541d42eb81ceb28dd0161524b70ca7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/one-host/routing.md) attains four by adding vertices and edges.

## Independent dictionary

Interleave the $n$ prefix bits of a row with its $n-1$ directed bits, starting and ending with prefixes. The within-row edges are exactly those of the **square of this path**, joining positions at distance one or two. Indeed distance one gives both prefix incidences at each directed bit, and distance two gives consecutive pairs within each type. Add the matching of reciprocal directed bits between rows. The maximum degree is then five. This reconstruction gives

```math
|V|=n(2n-1),\qquad |E|=n(4n-5)+\binom n2,\qquad |V|+|E|=13\binom n2 .
```

## Order using only measured edges

Temporarily omit prefixes and contract each reciprocal pair to a cell $(i,j)$, $i\lt j$. In this drawing, successive directed bits give horizontal edges, vertical edges and the bends joining $(i-1,i)$ to $(i,i+1)$. Within a cell, the horizontal and vertical directions use different directed bits.

1. Use every reciprocal edge, every horizontal edge and every vertical edge in column $n$ in the tree. After contraction this joins all the horizontal paths, including the singleton last row, by one transverse path. Replacing each contracted cell by its edge preserves the tree. Attach each prefix $`s_{i,t}`$ with $`t\ge1`$ as a leaf at the directed bit in position $t$, and attach $`s_{i,0}`$ at position one. Use **all** these tree edges before inserting anything else.
2. Insert remaining verticals in descending column order. For a missing vertical in column $j$, pass right to column $j+1$, use the vertical already present and return left. The two cells on the right exist since both row labels are less than $j$. In the original graph this takes three grid steps plus four reciprocal edges, one at each corner, including the two ends.
3. Insert every bend. Pass through $(i-1,i+1)$ by a horizontal and a vertical step, with a reciprocal edge at each of the three cells. Both steps exist at this stage.
4. Within a row abbreviate the directed bit at position $t$ by $`a_t`$ and its prefix by $`s_t`$. Connect $`s_0`$ to $`s_1`$ via $`a_1`$. For $`t\ge2`$ connect $`s_{t-1}`$ to $`a_t`$ via $`a_{t-1}`$. Also connect $`s_{t-1}`$ to $`s_t`$ by that same two-step path followed by the tree edge to $`s_t`$.

These are simple paths. They exhaust the missing edges with the following counts by length.

```math
N_2=n(n-1),\qquad N_3=n(n-2),\qquad N_5=n-2,\qquad N_7=\binom{n-2}{2}.
```

For the congestion bound, count three passages on each edge from the outset, two marking arcs and either a tree tube or the edge's own pivot. A reciprocal edge is used additionally once at each incident square or bend triangle, at most four times. In the planar cell drawing the triangles are the partial squares cut by the line $`j=i+1`$, so there is at most one such face per quadrant. A directed succession edge borders at most two of those faces and supports at most two prefix paths across its gap. A prefix tree edge can be used by one incoming prefix pair and two outgoing paths at most. Other prefix edges have no later uses. No path is expanded recursively.

## Stress at the extreme reciprocal

Delete the edge $e$ from $`a_{1n}`$ to $`a_{n1}`$. Its endpoints are still joined by the other seven sides of the lifted square on rows $1,2$ and columns $n-1,n$, valid even at $n=4$.

Every simple cycle through $e$ changes rows along distinct reciprocal edges. These changes give a closed trail on the row labels with at least three edges. If there are at least four changes, each needs at least one intervening within-row edge because the reciprocal edges form a matching. The cycle has length at least eight. If there are exactly three changes they visit rows $1,k,n$ for some $`1\lt k\lt n`$. The distances needed within rows $1,n,k$ are at least $n-k,k-1,n-2$ respectively by the path squares. Including the three changes gives at least $2n$ edges.

Thus the alternate distance is seven. If $e$ is inserted after the tree, its earlier path has at least that length. If $e$ belongs to the tree, delete it to partition the vertices into two sides. Since $e$ is not a bridge of $G$, there is a first insertion crossing that cut. Its earlier path must use $e$, so this insertion also gives a cycle through $e$ and needs at least seven earlier steps. This proves optimality for $H=G$ only. In particular it places no lower bound on the tetrahedron constant or the cost of a different realization.

## Finite replay

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-host/routes.py` from the checkout root. The [script](routes.py) reads `host.py` with `git show` at the pinned revision, checks its digest and runs it to obtain JSON. It compares the printed marks to the path squares, reconstructs the full host edge set and replays both orders, charging every passage. It also computes the distance after deleting $e$ by breadth-first search.

At $n=4,6,8,10,22,44,88$ all tests passed. The grid had maximum degree nine and load six. The direct graph had maximum degree five and load seven. Both gave $78$ marks at $n=4$ and $49{,}764$ at $n=88$. These tests operate on graph certificates. The topological constructions are separate mathematical inputs.
