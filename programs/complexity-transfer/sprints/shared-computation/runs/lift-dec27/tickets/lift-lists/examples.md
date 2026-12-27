# Expansion, bridge controls and a sharp family of cycles

Use the notation and [four graph quantities](graph.md). Let $h$ count vertices, $\Delta$ bound degree and $\eta$ be a positive lower bound on edge expansion. Thus every set of at most $h/2$ vertices has at least $\eta$ times its size in boundary edges. Charge has odd total. No size lower bound for rectangle DAGs is needed here.

## All bounded-degree edge expanders

For either output alphabet,

```math
\tau-O_{\Delta,\eta}(1)\le t_2\le\tau,\qquad t_m=\tau\quad(m\ge3).
```

In particular both costs are linear in $h$. For clauses the reference count $\tau$ includes only critical patterns and can be smaller than the total clause count $M$.

Indeed any saving $`s\gt0`$ requires at least one comparison and hence at least $s$ omitted critical labels in **each** orientation. If a compared edge is a bridge, one orientation needs all its omissions on the smaller shore, of size at most $`1/\eta`$. Every vertex contributes at most $`2^{\Delta-1}`$ critical labels.

For a nonbridge $e=uv$ take a simple path from $u$ to $v$ avoiding $e$. All vertices in $H_e$ lie on this path. Removing an interior member of $H_e$ separates the endpoints in $G-e$. The smaller endpoint component has at most $`(\Delta+1)/\eta`$ vertices, since all its exiting edges use the removed vertex or $e$. It contains the entire prefix or suffix up to the removed vertex, excluding that vertex. Therefore

```math
|H_e|\le 2+2\lfloor(\Delta+1)/\eta\rfloor.
```

Only vertices in $H_e$ can contribute critical clauses fixing this edge. No vertex label fixes it. This proves the estimate with an explicit constant. The argument bounds any single useful comparison, even if many ports reuse it.

## A regular family and a test that changes the answer

Suppose a simple $d$-regular graph has $`d\ge3`$ and every vertex deletion is connected and bridgeless. Then

| Answer | Two addresses | At least three addresses |
|---|---:|---:|
| Vertex | $h$ | $h$ |
| Clause | $`2^{d-1}h-2^{d-3}`$ | $`2^{d-1}h`$ |

In fact every edge is on a cycle, all star patterns of wrong parity are critical and $H_e$ consists of just the endpoints. There is no two-edge cut, since those two nonbridges would have equal endpoint sets. Two distinct incident edges have one common endpoint and exactly $`2^{d-3}`$ critical patterns for each of their four bit pairs. Nonincident edges have none. This proves the table by item 3 of the graph formula, as predicted by the supervisor. At two addresses choose any adjacent pair and take all clauses except the critical patterns with the specified pair at their common vertex. The four orientations supply two conflicting parities. By the [port theorem](lists.md) the optimum list length needs exactly **three** ports. Each global price elsewhere in the table takes one.

Every simple cubic 3-edge-connected graph satisfies the hypotheses. Deleting a vertex cannot disconnect it, since each resulting component would need three incident edges to the removed vertex. A bridge after deletion would have a side with at most one removed incident edge, giving a cut of size at most two in the original graph.

**A single local replacement preserves expansion but changes the saving.** Start with any such cubic graph $B$. Replace an edge $uv$ by a disjoint copy of $K_4$ minus the edge $ab$ and add connectors $e=ua,f=bv$. Call the new graph $G$ and use $`h=|V(G)|`$. It is cubic. For a cut with smaller side $r$, the cut in $B$ obtained by intersecting both shores with the old vertices has smaller side at least $r-4$. Each crossing old edge has a distinct crossing edge in $G$, using one replacement path for $uv$. If $B$ has expansion $\eta$, then $G$ has expansion at least $`\min\{\eta/2,1/8\}`$ by treating $`r\ge8`$ with this comparison and smaller $r$ with connectivity.

* No vertex deletion disconnects $G$. Deleting an old vertex preserves connectivity by the connectivity of the corresponding deletion in $B$ and the surviving attachment. Deleting a new vertex leaves the old graph minus $uv$ connected, and the remaining diamond connected to it. Thus all $4h$ clauses are critical.
* The two connectors form a series class and $`H_e=H_f=\{u,v,a,b\}`$. A cycle through one must traverse both. Every other vertex can be avoided, using a cycle through $uv$ avoiding a specified old vertex in $B$, or a path through the other internal vertex of the diamond. In particular deleting $u$ leaves $f$ a bridge.
* For every other edge $g$, $H_g$ consists of its endpoints. On its own side use a cycle in the corresponding original cubic graph ($B$ or $K_4$) avoiding any specified nonendpoint there. Replace the missing edge by a path on the other side if used. To avoid a vertex on the other side, take a cycle entirely on the edge's own side, possible by 3-edge-connectivity before removing the one edge.

Consequently only the connectors share a series class of size greater than one. Its eligible weight is 16 split evenly between the components, giving saving four by item 4. Every independent pair has at most two eligible vertices in common, giving saving at most two. Vertex lists require $h$ labels. Clause lists have price **$`4h-4`$ at two addresses** and $4h$ otherwise. Both arcs of the connector pair qualify, so three ports again suffice and are necessary at the binary optimum. Starting with $B=K_4$ gives the two-diamond finite check. Applying the same replacement to an expanding sequence demonstrates why bounded degree and expansion alone do not justify the robust regular formula.

## An unbounded loss in the absence of expansion

On a simple cycle of length $`k\ge3`$ all edges form one series class. Its $k$ components after deletion have weight two each. Thus vertex answers have price $k$ throughout, while clause answers have prices $`t_2=k+1`$ and $`\tau=2k`$. At the binary optimum comparison edges join exactly consecutive cycle edges. The right side is the charge of their common vertex. Indeed only arcs containing $k-1$ vertices can supply $k-1$ omitted patterns of one orientation. These $k$ comparisons form an inconsistent cycle.

Even the **port count** here is exactly $`k+\lceil k/2\rceil`$. To verify the lower bound, consider any one list of at most $k+1$ clause labels. It omits at least $k-1$ critical patterns. If its misses fix $`r\ge1`$ edge bits, deleting those edges gives $r$ nonempty path components including possible singletons. The fixed bits determine the parity of the defect count in each component. All omitted sole defects must lie in the same component. For a specified sole defect the fixed bit on even one edge determines the rest of the cycle. Thus at most one pattern per vertex can be omitted, giving $`k-1\le k-r+1`$ and $`r\le2`$.

Hence every nonconstant port is an XOR on consecutive edges up to negation, and each of its two miss sets fixes exactly those positions. One such port per comparison is mandatory by consistency. Each extra port touches at most two positions, counting the fixed positions of the active miss set for a constant row bit. If fewer than $`\lceil k/2\rceil`$ extras are used, make a single untouched position constant in Bob's column, with all other tables mixed. Any miss set not fixing this position has a word attainable at that table. On either incident comparison the compatible miss set is attainable with both choices of the constant position's address. These facts force exactly the same column demands as in the [sharpness proof](lists.md#sharpness-of-the-port-budget). Reorienting one neighbor allows all demands to be met. Thus the extremal cost also occurs for an actual violated-clause game.

## Controls

[graphs.py](graphs.py) returns the following pairs $`(t_2,\tau)`$ and also checks the cycle thresholds through length nine.

| Graph | Vertex | Clause |
|---|---:|---:|
| Three-leaf star | $`(3,4)`$ | $`(3,4)`$ |
| Two triangles meeting at one vertex | $`(5,5)`$ | $`(10,12)`$ |
| $K_4$ | $`(4,4)`$ | $`(15,16)`$ |
| Two diamonds joined by two edges | $`(8,8)`$ | $`(28,32)`$ |

The star has seven clause occurrences but only four critical labels. The triangles have sixteen occurrences but only twelve critical labels. These are checks of the label threshold. Port minimality is a separate argument.
