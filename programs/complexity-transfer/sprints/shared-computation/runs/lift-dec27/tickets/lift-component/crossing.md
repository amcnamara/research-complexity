# Crossing two products in a planar graph

A wire in this argument carries the product of **one** local bit of Alice and **one** of Bob. Both bits may be arbitrary functions of their respective inputs. Write $+$ for XOR. At any uncharged vertex, the parity check passes if its incident wire values sum to zero. There is no requirement that the functions placed on different wires be independent. They define separate input maps into a game whose original inputs are unrestricted.

## A six-vertex crossing

Suppose the north and south ends must carry $ab$, and the west and east ends $cd$, where Alice knows $a,c$ and Bob knows $b,d$. The following drawing gives the internal edges. The upper and lower corners in each column have their indicated **external** edge as well.

```text
             N (ab)
             |
             p --------- r ---- E (cd)
             |           |
             u --------- v
             |           |
    W (cd) - q --------- s
                         |
                         S (ab)
```

| Internal edges | Products |
|---|---|
| $pr,qs$ | $ad,cb$ |
| $pu,qu$ | $a(b+d),c(b+d)$ |
| $uv$ | $(a+c)(b+d)$ |
| $vr,vs$ | $(a+c)d,(a+c)b$ |

At $p$ the first external product plus the upper bypass equals $a(b+d)$. At $q$ the corresponding sum is $c(b+d)$. These two values sum to the middle wire. Splitting by the other factor gives the two right vertical wires. The two bypasses now cancel the unwanted products at $r,s$. Thus **all six checks pass pointwise**, including when both incoming products are one. Each internal edge still carries just one product. This uses both players' ability to XOR their own bits locally. A wire-by-wire literal restriction would require a separate argument.

[Crossing.lean](Crossing.lean) checks the six identities. This pattern can replace arbitrarily many crossings even when the entering products are dependent. It does not make every assignment to the internal edges valid. A lower-bound transfer needs a map from every source input to a target input with no spurious defects.

## Subdivisions and the entry point of a charge

Write $P(G,r)$ for full one-bit product search for a defective vertex with a singleton at $r$. Suppose a connected graph $H$ with charge at $o$ contains a subdivision of a connected subcubic $G$. Choose a path from $o$ to its first hit on the subdivision, possibly of length zero. Give that path constant one, all other unused edges zero. On ordinary subdivided edges duplicate the two input bits separately. A passing product path creates zero parity internally.

* A hit at a branch vertex for $r$ gives $P(G,r)\le P(H,o)$. The path contributes precisely the relocation of the charge.
* At a hit strictly inside the path for $e=uv$, either $r=u$ or $r=v$ is possible with
  $`P(G,r)\le 2P(H,o)+1`$. Split the source once on Alice's bit $`a_e`$. On either resulting rectangle the value $z=a_e b_e$ and its complement are both functions of Bob's input alone. Use the complement on the segment from the hit toward $r$, and $z$ on the other segment, with Alice supplying ones. This cancels the singleton at the hit and toggles exactly $r$. Every defect decodes at the corresponding branch vertex. Take one preimage DAG per branch under these separate maps. The extra root is the split on $`a_e`$.
* In general a path to a prescribed vertex traversing segments of $k$ distinct guest edges costs at most $`2^k(P(H,o)+1)-1`$ by the same split on all their Alice bits. Toggle each required segment on the chosen path. No constant factor independent of $k$ is inferred by this argument.

A nonconstant product cannot simply be complemented on the full domain by separate functions. Its complemented one-set on two-by-two inputs has three cells. This is exactly the concern in [SYNTH's fixed-wire test](https://github.com/amcnamara/research-complexity/blob/2d2007f1d19360a774cab8338d975a820f031717/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#fixed-wires-and-the-receiving-test). Nor does the argument address charges at all the subdivision points simultaneously.

## A square layout with an accessible terminal

Let $J$ be any finite simple subcubic graph on $t$ vertices with a specified degree-one terminal $p_0$. We want to transmit one product per edge while preserving the parities at all original vertices. We give an explicit subcubic subgraph of the square grid of side $21t$ for this purpose. Its accessible terminal will receive the only charge.

First use a coarse square of side $3t$. Put the vertices in blocks of three columns each in the top row, terminal first. Within a block the middle position represents the vertex. Use distinct columns for its incident edges, choosing the middle column for the terminal's sole edge. An edge leaves its vertex via the left neighbor, directly down, or via the right neighbor as appropriate. Give each edge a distinct lower row, available since $`|E(J)|\le3t/2`$. Run down the two assigned columns and join by a horizontal path in that row. The top arms never meet other blocks. Only proper horizontal-vertical crossings remain away from the vertices and bends, since no two incidences own the same column and no two edges own the same lower row.

Replace each coarse position by a seven-by-seven tile, indexed from zero at its northwest corner. The four access points are the side midpoints. Ordinary tiles use the center and straight half-segments to the used sides. For a crossing use

```math
p=(1,1),\ q=(1,5),\ r=(5,1),\ s=(5,5),\ u=(1,3),\ v=(5,3).
```

Use straight grid segments for the seven internal edges in the table, with the first coordinate horizontal. Route $p$ to north via $(1,0)$, $r$ to east via $(6,1)$, $s$ to south via $(5,6)$ and $q$ to west via $(0,5)$. Join neighboring used midpoints by one edge. Duplicate both private bits along each segment. All new degree-two vertices have even incident sum, as do the six vertices of each crossing. The original vertices see exactly their original incident values. At the terminal additionally reserve the straight segment north to the top boundary, for the incoming constant one.

## Using the layout in any grid minor

Suppose the connected host $H$ has a square grid minor of side $`g\ge42t+2`$. Fix disjoint connected branch sets and a single model edge between the corresponding sets for each grid adjacency. Reach the first model branch set from $o$, with a path whose interior meets none of the branch sets. If $o$ is already in one, start there. Inside the grid take two disjoint squares of side $21t$ with a one-cell exterior margin, for example side by side. Choose one **avoiding the hit cell**. The complement of that square in the grid is connected. In the complement route to the cell immediately north of the reserved terminal segment and enter by the one vertical edge. Lift this path through the connected branch sets. Its interior does not use a branch set of the selected square. This construction handles a hit at any point of the original model.

The used grid graph is subcubic. To realize its subdivision in $H$, in each used branch set connect the at most three actual attachment points by a tree and take their median for three, or an endpoint for two. Allow coincident attachments and empty arms. The arms are disjoint except at their common center. Include the incoming edge at the top access point when choosing its arms. Unused host edges are zero, including all extra edges between used vertices. No claim that the **whole degree-four grid** is a subdivision is needed.

Give the entire path from $o$ to the terminal value one, including the reserved segment. A path contributes odd parity just at its ends. Thus with the original singleton at $o$, every defect in the host image is the representative of a defect of $J$ with singleton at $p_0$. The maps are separate on the full input product of $J$. Relabel each reachable nonempty target sink once by its corresponding original vertex. Empty preimages may be pruned. Consequently

```math
P(J,p_0)\le P(H,o)
```

without a split, a depth assumption or a cost depending on lengths of model paths. The same construction works after an earlier pair of separate input maps into $J$.
