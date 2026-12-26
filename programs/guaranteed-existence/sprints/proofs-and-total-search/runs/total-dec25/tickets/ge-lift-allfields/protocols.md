# Two logarithmic graphs and a tight directed bound

For [the same binary product and all the same answers](balances.md), in the [GKRS conventions, Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38),

```math
\begin{aligned}
 \mathrm{PPA}^{cc}&=\Theta(\log L),\qquad
 \mathrm{SoML}^{cc}=\Theta(\log L),\\[0pt]
 \mathrm{PPAD}^{cc}&=\Theta(m)=\Theta((L\log L)^{1/3}).
\end{aligned}
\qquad (15)
```

The lower bounds are [the charge and cover arguments](rectangles.md). Here we give the upper protocols, including ways to make **every** legal output reportable. A vertex has a fixed label. Local proposals use public deterministic transcripts on the given input pair, with cost the maximum local communication plus log vertex count. Vertices that are never required to report may use arbitrary labels. All orders and pairings below are fixed publicly.

## A local wiring rule

Give each gate six vertices with that gate's label. Three are ports for the three positions $`s_{j-1},e_j,s_j`$, including a permanently unused port for a boundary zero. Each live port (bit one) has one external wire. The other three vertices are spares.

For directed graphs, at a row gate the port of $`s_j`$ is incoming and the other two outgoing. At a column gate reverse these directions. Thus the **incoming count minus outgoing count** on live ports equals $g_j$ at a row gate and $-g_j$ at a column gate. Prefix ports between consecutive gates are wired together. The row and column ports for each selected edge are wired together. They agree locally on whether the wire exists.

If no ports are live, cycle through all six vertices. Otherwise start lists of live incoming and outgoing ports. Append enough spare vertices to the shorter list to balance them, using at most two. Pair in order and draw directed paths from the first list to the second. Insert all remaining vertices of this gate inside the first path. A live incoming port now has one outgoing local edge and a live outgoing port one incoming local edge. The only sources or sinks created are appended spares at an unbalanced gate. These vertices have valid labels even if many violations occur simultaneously. No vertex is isolated. For missing pointers propose the vertex itself, which creates no mutual self-loop here. Each gate report needs only the three bits at that gate and the public wire names, costing at most $6k$ bits.

## PPAD by explicit multiplicity

Use block I. Make $`2^i`$ copies of the gates of graph $i$, with the prefix and selection wires internal to each copy of the graph. At every intermediate layer $i$, each flag appears at $`2^i`$ incoming row terminal ports of graph $i$, and $`2\cdot2^{i-1}`$ outgoing column terminal ports of graph $i-1$. Pair them bijectively, with a wire precisely when that flag is one.

The remaining nonzero terminal ports are constants. Their excess of incoming over outgoing is one by (3), or by counting

```math
 N(2^m-1)+(N+1)-2N\cdot2^{m-1}=1 .
```

Pair outgoing constant ports with incoming ones, directing each wire toward the latter. Supply the one remaining incoming port from a new distinguished root. This is a proper source with an outgoing edge. Every other source or sink is a failed gate by the wiring rule. For each of the $F$ answers add a separate directed triangle bearing that label and remove one edge precisely if it is valid. The broken triangle has both a valid source and a valid sink. Intact triangles create no output.

There are at most $`6F\,2^{m-1}+1+3F`$ vertices and local bit cost at most $6k$. In particular the exponentially many copies cost $`m+O(\log L)`$ bits in total protocol cost. The identity (3) has been realized here using its local cancellations. No general conversion of signed rectangle lists to directed protocols is required.

## PPA from just the first graph

Use one copy of graph zero of block I, with the same six vertices per gate. Use undirected wires for prefixes and selected edges. Join the two terminal copies of each right flag when active. There are $2N+1$ constant left terminals. Supply one by the distinguished root and pair all the rest. Each such wire is between distinct gates or incident to the root.

At each gate pair the live ports in order, appending a spare to the list if their number is odd. Join the pairs by paths, inserting all unused vertices inside the first path. At zero live ports use a cycle through all six. Degree different from two away from the root occurs only at an appended spare. Odd parity of the three bits implies an error in (2). Even parity need not imply success, since an error of magnitude two is possible. No opposite edges collapse, since internal paths are simple and all external endpoints are distinct ports. The root has degree one. Add undirected triangles with the same deletion rule for all $F$ labels. Cost is at most $`6k+\log_2(9F+1)`$. These proposals handle all exceptions, including reporting the even errors through their triangles.

## One-step injection from block II

Apply the directed rule once to block II. Number the rows from zero to $N$ and the columns from one to $N$. Use one additional bridge vertex per column, supplied from its terminal port when its free terminal bit is one. Each bridge always supplies the constant terminal port of the corresponding row. A distinguished source supplies row zero. An unsupplied bridge is an extra source with an outgoing edge. Every sink is a failed gate. The vertex set consists of

```math
 w=12N(N+1)+N
```

ordinary vertices and the distinguished source numbered $w$. No wire enters that source. One step gives a partial injection from $`\{0,\dots,w\}`$ into $`\{0,\dots,w-1\}`$, with a valid fixed label wherever it is undefined. Each forward or inverse query costs at most $6k$, including bridge queries. This also gives PPADS, with directed triangles if required. We use only the one-step partial injection in SoML, so cycles here cause no difficulty.

## Decrease and routing for SoML

Use [the row construction and collector chain](../ge-lift-acyclic/lines.md) and [its Lean lemmas](../ge-lift-acyclic/Cascade.lean) at `018a6d196205662a8ba51484f867a991abc176e5` with contraction step one. This uses the path principle of [Göös et al., v2, Lemmas 2–3](https://arxiv.org/pdf/2202.07761v2#page=7). We give the instantiation since an uncontrolled number of incoming choices or an unlabelled isolated vertex could invalidate a protocol.

Number the $P$ intervals from zero. In block III a false interval goes to its first false immediate subinterval, stopping with its own implication label if none exists. Its level is its length. A true interval has level $N+P+1$ and goes to its own collector. Collector $i$ has level $N+P-i$, goes to the next collector if one exists, and at the last goes to the full interval if false or stops with the violated negative unit if true. Every edge decreases level. A report costs at most $6k$. At any of the $2P$ targets there are at most two possible incoming origins known before seeing inputs. These are its immediate superintervals, the last collector at the apex, or the previous collector and own interval for a collector. Number possible origins of each target by distinct ports zero or one.

Set $`J=w+F+1`$. In each of these $2P$ blocks use rows $`j=J,\dots,0`$ of width $w+j$, numbered from position zero.

1. When $`j\gt0`$ use the partial injection on the first $w+1$ positions and shift the rest down by one position, going to row $j-1$. The ranges are disjoint. Use the injection's fixed labels in its positions. An absent successor is a valid sink.
2. At row zero use the descent block's label. Stop if it stops. If the block leads to another with incoming port $b$, send position $i$ to position $bw+i$ of that target's top row. Such an inverse route is unique by division by $w$, and requires checking at most one possible origin's report.
3. Use position $2w$ of block zero's top row as the distinguished root. No route enters it. It shifts out since $`2w\ge w+1`$. For each label number $`0\le t\lt F`$ reserve top position $2w+1+t$ of this block. Add two vertices above it with that label, at rows $J+2$ and $J+1$. The higher always points to the lower. The lower points to the reserved position exactly when the label is invalid. Every valid label has a sink with a predecessor.

Give a vertex at row $j$ in a block of descent level $`\ell`$ level $`\ell(J+3)+j`$. The maximum is $`(N+P+1)(J+3)+J+2`$. Propose the actual pointers and self for absent ones. All edges are mutual with strict decrease, so no spurious loop occurs. Every sink, including isolated and unreachable vertices, is covered by one of the three rules. The total vertex count is

```math
 2P\big((J+1)w+J(J+1)/2\big)+2F .
```

A report costs at most $18k$ bits for the local descent report and up to two injection reports, replacing an inverse query at the top with an origin report or a validity test. The two extra vertices need at most the block level and a validity test. Levels and vertex names take $`O(\log L)`$ bits and the graph count is polynomial. This proves (15).

## All lengths

For equal party lengths $b$ choose the largest $r$ whose Bob length $2kB$ is at most $b$. For smaller lengths before the first instance take a single constant legal answer. Consecutive lengths are within a constant factor by (4)–(5), so the charged length remains comparable to $2b$. Pad both strings by ignoring any unused bits. Upper bounds extend freely to all pads. A cheaper protocol or rectangle list restricts to the original by fixing the pads. All costs are worst case on an unrestricted product with deterministic reports. There is no reliance on an efficient way of following an exponentially long path.
