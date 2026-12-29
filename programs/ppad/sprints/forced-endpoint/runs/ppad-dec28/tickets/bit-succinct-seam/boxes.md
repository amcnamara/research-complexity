# Polynomial box side and the common first bit

Take the [printed grid decision](maps.md#inputs-and-conventions) and the [common first bit at fixed locality](../../../../../../CONTROL.md). Use deterministic uniform polynomial-time maps taking both promised sides to the correct sides. With locality fixed at $12$, the following promise problems reduce to each other.

* The common first bit.
* The grid decision **without** a supplied answer, with $S=36$ and $R=0$.
* The grid decision **with** an arbitrary full face supplied, with $S=36$ and $R=t-1$.

More generally the reduction **to** the common bit works for $`S\le N^c`$ at any fixed positive integer $c$, with any permitted radius and with or without a supplied answer. The grid reductions below fit this cap, up to harmless fixed padding at small lengths. In particular it suffices to cap the **box side alone** if one may replace the original search graph. Keeping the original arbitrary witness and clipping a neighborhood around it is a different operation.

## Pair crossings in each box

Give each box one port for every perimeter edge labelled $01$ or $10$ in its counterclockwise traversal. Call the former incoming and the latter outgoing. The difference of their counts is the signed count of the box by triangle cancellation. Use the following directed graph.

1. For a shared edge, draw an arc from the outgoing port in one box to the incoming port in the other. The only exterior port is incoming in the left box touching the seam at the bottom. Draw an arc to it from code zero.
2. Order the incoming ports of each box by counterclockwise position starting at its southwest corner. Order outgoing ports separately in the same way. Draw an arc from incoming rank $j$ to outgoing rank $j$ whenever both exist.

Every port has exactly one incidence of the first kind. Internal matching gives at most one more, of the opposite kind. A box with $i$ incoming and $o$ outgoing ports has $`\lvert i-o\rvert`$ unmatched ones. Excess incoming ports are sinks and excess outgoing ports are sources. Thus precisely the charged boxes give answers. This includes disconnected components. A neutral occupied box supplies no answer to this graph.

At an unmatched port, return the side bit of its box for a sink and the complement for a source. By agreement of nonzero counts, its box has the sign of its half total. On the right this vote tests $d\gt0$, on the left $1-d\lt0$. The left total is nonzero when a left port is unmatched, so the tests agree by integrality. Only the sign promise was used. Neither the radius nor the location of a full triangle enters the graph.

**Cost and source.** Reserve $1+8t^2S$ codes, one for zero and $4S$ positions per box. Use $`\lceil\log_2(1+8t^2S)\rceil`$ bits. Give missing proposals at a supported port its own code, loop all unused codes, and give zero its own predecessor and the exterior port as successor. Each real arc is mutual and a missing proposal cannot give a loop at a vertex with a real incidence. Thus zero satisfies all three source checks. The mutual graph has exactly the endpoints above.

For $p,q,g$ as in [the gate format](maps.md#inputs-and-conventions), use a constant number of $`O(p^2)`$-gate products and divisions for address conversion. Decode the edge offset in counterclockwise order. The opposite traversal at a neighbor changes within-side offset $j$ to $S-1-j$. Unroll the $4S$ perimeter positions with coordinate additions and copies of the $g$-gate label circuit with exterior override. Prefix counts, selection of the current rank and selection of its opposite by a second pass use $`O(Sp)`$ gates via running counters, equality and gated selection. The maps and label together use

```math
r=O(p^2+S(g+p))
```

input bits plus fan-in-two gates. An endpoint label only needs its side and port direction. Use zero as label at the distinguished source. No step enumerates the $`2t^2`$ boxes.

We use the [pinned circuit-to-local trace construction](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) at the bound in [its independent review](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md). Its hypotheses are a positive input width, an exact mutual graph with valid zero source and explicit fan-in-two maps and label. It preserves **every** other endpoint, its orientation and label, including detached paths, with locality at most $12$, vertex width $O(r)$ and $`O(r\log(r+1))`$ bits including wiring. Our matched graph satisfies those hypotheses. This is the internal dependency for the stated fixed locality. A narrower unreviewed locality bound is unnecessary.

## Place a labelled graph on constant boxes

For the other direction let $V=2^a$ for $a\ge1$ and interpret the $a$-bit vertices as numbers from zero to $V-1$. Use mutual edges only. The width-$a$ proposal circuits and a label circuit $L$ have combined size $f$ in binary gates. For the program control, expand the fixed-size tables into circuits and use the first bit as $L$. The known source is zero, with no incoming and a real outgoing edge. Treat a loop as both incoming and outgoing. We give the geometry even for mixed labels as an incidence check. The reduction needs agreement only to establish the promised output.

Use $S=36$, $t=2V+2$ and $R=0$. Box coordinates start at zero. A sink will be a positive full face and a nonzero source a negative one. For $v\ne0$ assign a half

```math
s(v)=L(v)\mathbin{\oplus}[v\text{ is a source}].
```

In that half reserve two consecutive columns with indices

```math
c_{\mathrm{in}}(v)=2v+s(v)(t+2),\qquad c_{\mathrm{out}}(v)=c_{\mathrm{in}}(v)+1.
```

For zero reserve only $`c_{\mathrm{out}}(0)=t-1`$. These columns are disjoint. Left pairs end by $2V-1$, right pairs by $2t-1$. Columns $t-1,t$ in the bottom row form a single inlet rectangle. The two columns $t+2,t+3$ of the unused right pair for zero are free at the bottom.

### Routing on boxes

* For each mutual edge $`u\to v`$, go up column $`c_{\mathrm{out}}(u)`$ from row zero to row $u+1$, across that row to $`c_{\mathrm{in}}(v)`$ and down to row zero. Each row handles at most one such edge. The last possible routing row $V$ is below the top boundary.
* In row zero, join an incoming column to the adjacent outgoing one when both are used. Terminate a lone incoming route, begin a lone outgoing one, and leave both tiles empty for an isolated vertex. Zero is fed by the exterior instead. A loop makes the same two turns and bottom join as any other transit through a vertex.
* The ordinary nonempty tiles have one port, one entrance and one exit, or two through routes crossing. A turn cannot meet another route there, since its row and column belong to that edge alone. Two through routes have two adjacent entrances and two adjacent exits. In this case turn each entrance toward its adjacent exit. This may change which source reaches which sink. It preserves all endpoints, which is what the comparison uses.

Given a tile, find its possible column owner by removing the appropriate half offset, taking the quotient and parity by two, and checking the half assignment. Test vertical use by its outgoing edge or the predecessor of its incoming edge, up to the corresponding routing row. The candidate horizontal edge in positive row $j$ has tail $j-1$ if in range. Its two column numbers determine the interval and direction. All tests use a constant number of proposal, mutuality and label evaluations. This explains why an exponentially large layout is still locally specified by a short gate list.

### Vertex labels and all faces

Use the same southwest to northeast diagonal **everywhere**. On a square of side $s$ use as port the edge from offsets $s/2-1$ to $s/2$ measured left to right or bottom to top. In counterclockwise boundary order label an incoming port $01$ and an outgoing port $10$. This gives equal labels from both tiles on a shared edge, including unused vertices labelled $2$.

* A zero-port tile is constant $2$. With a single port set the interior to $2$. Exactly one triangle is full, the one incident with the port. Its sign is positive for entry and negative for exit.
* With one port of each type, use [the perimeter filling rule](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/construction.md#encoding-a-path). In a separate cyclic word carry each binary perimeter label forward across all succeeding $2$'s until the next binary label. Keep the actual perimeter. On the first interior ring copy the carried value at the perpendicular projection to the nearest side. Fill the remaining interior with zero. The carried word changes only across the two ports. The projections at tied corners agree because the ports are far from corners. A full face would need a boundary $2$. In a noncorner boundary cell with such a vertex, the projected edge has no change, so all binary labels in the cell agree. A corner cell has three boundary $2$'s. Thus the tile adds no full face.
* In a crossing tile subdivide into a $`3\times3`$ array of squares of side $12$. For each entrance use the middle square of its side, the corner square shared by that side and the adjacent exit side, then the middle square of the exit side. The two three-square routes use opposite corners and are disjoint. Apply the two-port rule along each and leave the other three squares empty. The outer offsets are $12+5,12+6$, exactly $17,18$ as required. No full face is introduced.
* In the $`72\times36`$ inlet rectangle, use bottom endpoints at offsets $35,36$ and top endpoints at offsets $17,18$ from its left. Both have labels $01$ in **increasing horizontal order**. The bottom is the prescribed exterior edge and the top enters the outgoing column for zero. The same two-port fill applies. It gives no full triangle even in cells touching the seam inside the rectangle. Any crossings on this internal box boundary cancel within each box's count.

In particular an active port from one tile to another never requires a different subdivision of a cell. Each physical face is accounted for inside a tile or the inlet. The only full faces are the specified row-zero endpoints. Their addresses decode to the original nonzero endpoints, and each such endpoint gives exactly one full face.

### Decision and size

Each full face occupies its own box. If the original answers all have bit $b$, the sinks lie in half $b$ and the nonzero sources in half $1-b$. Thus the grid satisfies the box promise at radius zero. There is one more sink than nonzero source since every arc contributes one incoming and one outgoing incidence and zero is the excluded source. For $b=1$ the right sum counts all sinks and is positive. For $b=0$ it is the negative of the number of nonzero sources, possibly zero. The threshold is exactly $b$. On a mixed input the side and sign of each full face still decode the corresponding original label, without any agreement guarantee.

There are $`2t^2`$ boxes with $W=36(2V+2)$ and $p,q=O(a+1)$. Address decoding involves division by $36$ and a constant number of comparisons, shifts, additions and subtractions. Division by a constant uses a bounded remainder and a constant number of gates per input bit. When a vertex is on a tile boundary choose any incident tile by a fixed convention. The offsets, port state and inlet flag then select from constant finite tables. Including the incidence tests, the uniform label circuit has $g=O(f+a)$ binary gates. Its printed size is $H+B(p+q,g,2)$ in the [gate format](maps.md#inputs-and-conventions), hence $`O((f+a)\log(f+a+2))`$. For fixed-locality maps on $a$ bits, $f=O(a)$ with a constant depending on locality. There is no assumption that the label circuit itself has constant locality.

## What changes when a face must be supplied?

At constant $S$ and $R=0$ a promised full face names a charged box. One perimeter suffices, so appending such an answer to the last reduction would require additional work. At $R=t-1$ the following map supplies a fixed answer.

Start with the original graph and form four blocks of $V$ vertices on $a+2$ bits. Use two forward copies, one reversed copy and an idle block. Keep the first zero distinguished. Add an edge from the reversed copy's zero to the second forward zero, filling their two missing incidences. All other true edges remain. This is implementable by swapping proposals in the reversed block and overriding exactly the missing successor and predecessor at these two zeros. Neither override removes a mutual edge. Unused vertices can loop. Use the original labels on all nonzero answers. There are three copies of each answer, with orientation reversed in just the third.

Apply the layout with $t'=8V+2$. Write $d_0$ for the original layout's right sum. Reversal swaps the half of each answer and negates its sign. The right sum becomes

```math
2d_0-(1-d_0)=3d_0-1.
```

The threshold is unchanged and neither half has zero total. The sign in each half is still common on promised inputs. Inside the unused bottom box with indices $`(t'+2,0)`$, change the vertices at offsets $`(16,16)`$ and $`(17,17)`$ to $0,1$ respectively. This inserts one isolated diagonal arc, with words $021,012$ and no perimeter change. Supply its lower face. Its box is occupied and neutral. Some charged box in the right half is at most $t'-1$ boxes away, as required for radius $R=t'-1$. There is no need to find that box. The two-bit block tag and the extra coordinate tests preserve the size order, with an added $p+q+1$ address bits at the new widths.

The matched graph at the beginning discards this pair. This is why the reduction to the common bit works even though an extractor for an arbitrary original answer can face a long search in the [label-query model](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md).

## Attribution and replay

Preserving directed leaves while reconnecting paths at crossings is standard in two-dimensional Sperner reductions. Compare Chen and Deng, [TR06-037, Lemmas 3–4](https://eccc.weizmann.ac.il/report/2006/037/download/#page=7), [journal version](https://doi.org/10.1016/j.tcs.2009.07.052), and Mehrabian's [1 April 2011 exposition, proof of Theorem 1, pp. 5–6](https://www.cs.mcgill.ca/~amehra13/Articles/2dSperner%20is%20PPADcomplete.pdf#page=5). The points needed here are placement by label and sign, a fixed exterior inlet with just one edge, the box promise at every answer and the two different costs of supplying a face. The geometry above gives these directly.

[Ports.lean](Ports.lean) checks reciprocity of the internal matching, existence of unmatched ports exactly at unequal counts and the vote from a surplus port given conservation and agreement. It also checks sign agreement for endpoints in the same half and recovery from a common label and unit total. [The finite replay](routing.py) checks the 25 tile states, the two boxes of the inlet, and layouts and matching on all partial injections of four vertices with the fixed source and all labels off zero. This gives 312 labelled graphs, 276 unanimous, 312 crossings and 408 answers. The replay also checks their 312 tripled versions with the fixed pair. The general wiring, embedding and application of the trace result are hand arguments.
