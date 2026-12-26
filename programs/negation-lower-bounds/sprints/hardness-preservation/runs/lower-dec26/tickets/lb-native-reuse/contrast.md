# Two tests distinguishing the oscillation conditions

Take just increasing ranks with polynomial positive cuts and $`L=O(N/\log_2 N)`$ available values. **No projected level tests are asserted in these examples.** We compare two hypotheses on the ranks themselves.

* The [degree condition](https://github.com/amcnamara/research-complexity/blob/c7f41f6e189f457f70f0576a3a6a701c4ef1c274/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/degree-sweep.md) charges the orbit mean range on all graphs in each of the specified degree histograms at $`V=12m`$.
* The [uniform game condition (31)](game.md) bounds the variation of the orbit mean on all pairs equivalent for $`\lfloor V/16384000\rfloor`$ pebbles.

Neither implies the other for these cheap cuts. A fortiori the first example distinguishes the degree condition from the weaker [array condition (34)](sweep.md). The second concerns (31), with no claim about the particular arrays of (34).

## A game invariant with large ranges at the degree indices

Use the rank
```math
r(G)=\left\lfloor\frac{\#\{\text{triangles of }G\}}{V\lceil\log_2 V\rceil}\right\rfloor .
```
There are $`O(V^2/\log V)`$ values. Triple conjunctions and unary counts give polynomial positive cuts. Three pebble pairs preserve the triangle count, by following the bijections for three successive placements. They induce a bijection on ordered triples, preserving triangles. Thus (31) has zero left side.

Use the notation of the degree sweep, at any of its first $`m^2`$ insertion counts $`0\le z\lt m^2`$. At least $`\lfloor m/2\rfloor`$ selectors are inactive and have empty rows. Let $`l=\lfloor m/10\rfloor`$. Take $l$ such selectors $S$, $l$ fillers $F$ avoiding the distinguished filler, $l$ dummy columns $D$, and $l$ padding vertices $P$. Every dummy sees every padding vertex because it has no column neighbours and requires $m$ padding neighbours. Delete $`S\times F`$ and $`D\times P`$. Add $`S\times D`$ and $`F\times P`$. These are legal switches preserving even the labelled degrees.

A selector in $S$ formerly saw $`f-1`$ fillers and the spare. After the switch it sees $`f-1-l`$ fillers, the spare and the $l$ dummies. Its triangle loss is just
```math
\binom{f-1}{2}-\binom{f-1-l}{2}-l(f-1-l)=\binom l2 .
```
A vertex of $P$ loses no triangle, since the dummies among its original column neighbours were isolated within those neighbours. It gains at least $`\binom l2+l(m-l)`$ triangles from the new fillers and the remaining dummy neighbours. No triangle contains two vertices from $`S\cup P`$, and every changed triangle meets this union. The net increase is at least $`l^2(m-l)`$. Thus **each** of these indices has orbit mean range $`\Omega(m^2/\log m)`$ for the rank. The total exceeds the degree budget by an unbounded factor, including on hosts with all flags essential.

## An invariant of one layer that separates game-equivalent graphs

Conversely we construct a polynomial positive cut with zero range on the whole degree sweep and with a full jump on one equivalent pair at infinitely many orders. This tests a proposed automatic extension of the game equivalence to all cheap cuts, including **after uniform relabelling**.

Use $`V=2048n`$ with $n$ a large multiple of three so $`V=12m`$ for integral $m$. On other orders set the rank identically zero. Start with the $`2n`$ rows from [the device](controls.md). Choose a dependent row $j$. Retain all basis parts with their even assignments, all dependent parts other than $j$ with unrestricted assignments, and in part $j$ retain just the assignments of parity $t$, for $`t=0,1`$ respectively. As before compatible assignments across different parts see one another and parts are independent. A full transversal exists exactly at $`t=0`$. The shifts in (27) with right side one just at $j$ give the same game equivalence, since they map the retained options in each part bijectively to the other graph's retained options.

Give the parts distinct identifiable degrees. All vertices in part $i$ have the same internal construction degree $`d_i`$ before this addition, independent of $t$. Indeed the intersection of any two rows is a proper subset of each by (26), and on any proper subset each parity class has uniform restrictions. Complete parts also have uniform restrictions. Put $`514n`$ independent marker vertices outside the parts. Join part $i$, numbered from 1 to $`2n`$, to exactly the first $`512n+i-d_i`$ markers. This is between zero and $`514n`$. The markers have degrees at most $`512n`$, while the vertices of part $i$ have degree $`512n+i`$. Isolate the remaining vertices. The budget fits since there are at most $`512n`$ vertices in the parts. Markers and isolates are fixed by all game bijections. The common total edge count $w$ is at most $`512n\cdot514n`$ by counting all edges from the parts. Every graph in a degree-sweep histogram has at least $`\binom{5m-1}2`$ edges just from the fillers since $`h\le m`$. This exceeds $w$ for all large $n$.

Here is an ordinary polynomial test recognizing the two cases on **every relabelling** of these particular graphs. Read the parts by degree. Assign one formal bit to each option and impose the following linear conditions modulo two.

1. The bits in each part sum to one.
2. For each pair of parts, in each connected component of their bipartite adjacency graph the bit sums on its two sides are equal.

A transversal gives a solution by marking exactly its choices. Conversely on the two constructed graphs, the bipartite components are exactly the classes of assignments with a common restriction on the intersection. Indeed every restriction occurs on each side and all cross edges within one such class are present. In each part sum the assignments of the marked options coordinatewise modulo two. This is an odd sum, preserving every required parity of that part. The second condition makes the sums agree on every intersection, since each restriction contributes the same parity of times on either side. They therefore give a consistent full transversal. The test uses only degrees, elementary component counts and consistency of a polynomial system of linear equations. These have ordinary polynomial size. The argument concerns these two graph families only.

On layer $w$ implement that ordinary test positively by two polarities and the threshold for $w$ other ones at a negative input. Guard it by weight at least $w$, and accept unconditionally above $w$. The result is a positive polynomial cut distinguishing the two graphs on all relabellings, constant high on the degree histograms. Multiply its Boolean value by $`\lfloor N/\log_2 N\rfloor-1`$ to obtain an increasing rank with that many steps and the same single nontrivial cut. Its orbit mean difference on the equivalent pair is $`\Theta(N/\log N)`$.

This example uses a different family from the programmed arrays. It makes no assertion that a cut giving matching on projected levels has large oscillation. Conversely a level test alone does not constrain the variation of arbitrary other cuts.
