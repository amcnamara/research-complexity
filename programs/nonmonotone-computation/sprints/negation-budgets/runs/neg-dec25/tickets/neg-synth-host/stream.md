# How many matching bits can a growing host keep relevant?

**A sharp distinction for real edge inputs.** Order distinct edges of one simple bipartite graph of maximum degree three. At length $N$ the host consists of the first $N$ edges and their endpoints. Each edge gets one independent input bit. PM asks whether the selected edges cover all those vertices by a perfect matching. A bit is irrelevant if changing it alone can never change the answer.

* If at most **one** bit is irrelevant at every sufficiently large length, PM has linear-size monotone Boolean circuits.
* With at most **two** irrelevant bits at every length, the full randomized lower bound transfers from a hard paired prefix family. The construction uses one logspace-generated order whenever the starting host has logspace-generated induced prefixes. Applied to [HOST's fixed graph](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/prefix.md), it preserves exponential size at zero NOTs and the leading coefficient one with a single second-logarithm loss at polynomial size.

Thus a requirement that all bits matter at every step changes the answer. HOST's [all-relevant construction](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/bands.md) changes the graph with length. Its [edge enumeration](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/result.md) allows irrelevant bits. Neither assertion requires this sharper tradeoff. The upper and lower directions here concern PM. They impose no restriction on how many edges may be irrelevant for EVEN.

## Why one forces bounded cuts

An edge is relevant exactly when some perfect matching contains it. For sufficiency set exactly that matching high, then delete the edge. For necessity use a matching witnessing the change from no to yes. Call these edges allowed. The components formed by allowed edges are balanced on the two shores whenever PM exists, since a perfect matching stays within them. For background compare [Zhang and Lou, Theorem 4.2](https://arxiv.org/pdf/1011.4359v1#page=6) on elementary components and strong components after contracting a perfect matching. The extra condition here is across consecutive prefixes.

Start at a fixed length $`N_0\ge2`$ from which the premise holds. All hosts now have a perfect matching, since otherwise every bit is irrelevant. The allowed components at $`N_0`$ form leaves, with $z$ vertex pairs in total. At any subsequent step either the edge joins old vertices or both endpoints are new by balance. In the latter case this is an isolated matched pair and we start a singleton leaf. In either case old allowed edges stay allowed by extending their witnesses if necessary.

Immediately before an addition there is at most one edge outside the allowed set. Consequently at most two edges can newly be used between different old components. A matching using a crossing edge must balance arrivals and departures at each component. With just two possible crossings they must join the **same two** components in opposite directions, and both are used. So the only possible merge is binary, consuming two distinct edges. These edges become internal and cannot be charged to any future merge. Add one node of a binary forest for each such step.

Consider any node in the forest up to a given later length. Let $a$ count leaves below it and $t$ count its vertex pairs. Then $`t\le a+z`$. There are $t$ internal matching edges from the leaves, plus two distinct internal edges for each of the $a-1$ merges. All persist. At most $6t$ incidences are available by the degree bound. Hence the cut to the rest of the current host has at most

```math
6t-2(t+2(a-1))=4(t-a+1)\le4(z+1)
```

edges. This bound also counts any current irrelevant edge.

For clarity, here is the gate accounting implied by these cuts. Ignore the remaining irrelevant edge if present. At each node keep one Boolean output for each subset of its cut edges prescribed to occur in the matching. The output tests whether internal edges can cover exactly the vertices left over, rejecting repeated prescribed endpoints. Test the bits of crossing edges only at the node where their endpoints first meet. At a leaf the number of vertices is bounded in terms of $`N_0`$. At a binary node OR over subsets of edges joining the two children. For each choice AND their bits with the two child outputs for the induced prescriptions. There are at most $4(z+1)$ joining edges. Every valid choice combines disjoint internal matchings, and every matching induces one of the choices. Use the empty prescription at the roots and AND their outputs. Binary gates cost a constant per node depending on $`N_0`$. The forest has $O(N)$ nodes. This proves the first claim for arbitrary orders without a uniformity premise.

## A stream allowing two

Start with any fixed simple subcubic bipartite graph having the diagonal on paired labels $`v=0,1,\ldots`$. Take its induced prefixes on $r$ pairs. In the expanded graph write an arrow $`p\to q`$ for the edge from the left vertex of pair $p$ to the right vertex of pair $q$. A loop is a diagonal edge. With all loops available, a nonloop edge is allowed exactly when its arrow belongs to a directed cycle. A cycle extends using loops elsewhere, and every matching is a permutation.

For each old pair introduce six new pairs $a,b,c,u,w,y$ in this order. Add the following edges one at a time before proceeding to the next old pair.

1. Introduce the pairs by their six loops. Insert $`a\to b`$, $`b\to c`$, $`c\to a`$, then $`u\to w`$, $`w\to y`$, $`y\to u`$.
2. Insert $`a\to u`$ followed by $`u\to c`$. Except in the first group, insert both directions between the **previous** $y$ and the **current** $w$.
3. Insert every old off-diagonal edge whose larger endpoint index is $v$, breaking ties lexicographically. For each source allocate its at most two outgoing edges to $b,c$ in order of destination. For each destination allocate its at most two incoming edges to $a,b$ in order of source. Join the assigned ports.

Each loop uses one incidence on each shore of its pair. The two triangles each use one more incoming and outgoing incidence per pair. The connectors use the last outgoing incidence at $a$, incoming at $c$, both at $u$ and at most one each way at $w,y$. This leaves precisely the four data ports used in step 3. Opposite arrows are distinct bipartite edges. The two triangles become strongly connected together because $c$ reaches $a$. The reciprocal connection to the previous group then makes all completed groups strongly connected. During a triangle at most two arrows await closure. During either connection at most one does. Each data arrow lies on a directed cycle immediately. Old cycles persist. This proves the two-bit bound at every length. Earlier PM predicates are restrictions of later ones by enabling new loops and disabling all other new edges.

## The projection

After $r$ completed groups the length is $16r-2$ plus the number of old off-diagonal edges in those groups, at most $18r$ in total. For arbitrary large $N$ retain the first $`r=\lfloor N/18\rfloor`$ groups. Every extra pair gets only its loop. Disable all connectors and all arrows touching the extra groups except these loops. In each retained group give $u,w,y$ only their loops. In the first triangle use the following setting.

| Edge | Value |
|---|---|
| Loops at $a,c$ and arrows $`a\to b`$, $`b\to c`$ | One |
| Loop at $b$ | Old diagonal bit |
| Arrow $`c\to a`$ | Zero |
| Data arrows | Corresponding old edge bits |

For each group write $`i_1,i_2`$ for the indicators of **used** incoming data edges at $a,b$ and $`o_2,o_3`$ for those of used outgoing edges at $b,c$. If $m$ indicates use of the central loop, with bit $x$, the remaining internal matching equations are feasible exactly when

```math
m\le x,\qquad i_1+i_2+m=o_2+o_3+m=1.
```

Indeed the loops at $a,c$ must have indicators $`1-i_1,1-o_3`$ and the two forward arrows must have indicators $`i_1,o_3`$. Substitution gives precisely the displayed conditions. These are the old incidence constraints with diagonal choice $m$. Each selected data arrow is shared by its two endpoints. Therefore the projection preserves PM in both directions on the entire old cube.

For a logspace input generator, the first $N$ edges are obtained by counting groups and scanning old neighbors within the current prefix. Ports are stable since later neighbors have larger indices. All counters cost logarithmic space. This also specifies one family before all size degrees. The proof projection needs at most two shared constants, adds no NOTs, and works simultaneously on every branch, with pointwise error unchanged. The original number of real bits lies between $r$ and $3r$. A cap $`N^A`$ plus constant overhead is bounded by a fixed power of that length for large $N$. Replacing it by a constant-factor larger length changes the lower bound by $`O_A(1)`$, giving

```math
q\ge\lfloor\log_2 N\rfloor-\lfloor\log_2\lfloor\log_2 N\rfloor\rfloor-O_A(1)
```

for the expanded stream under the starting bound. The same scaling preserves the exponential zero-NOT size bound. The intermediate lengths are prefixes of an edge order. They need not be induced subgraphs on their current vertex sets.

## Checks and limitations

[Stream.lean](Stream.lean) checks the local matching equivalence and cut arithmetic. Run `lean ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-host/Stream.lean` from `lean/` with Lean 4.19.0. `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` for `split_iff` and only `propext` and `Quot.sound` for `cut_bound`. The forest, circuit, ordering and global projection are hand arguments.

Run `python3 stream.py` here to check port loads, distinct labels, the length formula and cycle membership on 3,118 prefixes from small examples. Exactly 2,038, 712 and 368 have zero, one and two edges outside cycles respectively. These are finite wiring checks. The temporal threshold is a candidate deduction. Independent review and priority are open.
