# One projection and a first-NOT test

This is a separate check of the transfer in the [pinned proof](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). I use its fixed graph and source lower bound. The challenge is to produce one restriction for the entire conjunction of different blocks, even when a vertex has omitted links and the unique charge is outside every block. Both closures matter. The following argument uses no adapted sequence of exterior words or lexicographic comparison.

## Simultaneous witnesses

Let $G$ be connected with one charged vertex $c$. Choose $m$ disjoint vertex sets $`U_i`$ and a marked vertex $`o_i`$ in each. Give block $i$ the **full host ports** at all its vertices, including the coordinates for edges leaving it. For each row choose a Boolean edge vector $`x_i`$ supported on internal edges. For each column choose a Boolean vector $`b_i`$ with the same support restriction. Either vector may vanish on any of those edges. There is no constraint on row and column pairs.

* The positive words of block $i$ contain the local indicators of some $`x_i`$.
* The negative words of block $i$ are contained in the enabled ports of some $`b_i`$. At vertex $w$ a tuple $a$ is enabled if

```math
\sum_{e\ni w} b_i(e)a_e=[w=o_i]\pmod 2.
```

Summing over the block with a selected row cancels internal edges twice, so these promises are disjoint. Map all block words to their own ports and set all remaining ports to one. This projection costs no gates.

For an all-positive input, sum the witnessing edge vectors modulo two. At every vertex of every block this sum agrees with the entire local tuple of its row. External stars are unrestricted. This gives one host row contained in the projection.

For **one** negative block $i$ choose a path from $c$ to $`o_i`$ in the whole graph, with indicator $p$. Use the empty path when they coincide. Choose Bob's entries at each edge $e$ to be $`(p_e,p_e+b_i(e))`$. At a port $`(w,a)`$ the defect equals

```math
[w=c]+\sum_{e\ni w}(p_e+b_i(e)a_e)=[w=o_i]+\sum_{e\ni w}b_i(e)a_e\pmod 2.
```

Outside block $i$ all tuples satisfy this test, even where the path passes through another block. On the block it is exactly the column condition. One host table therefore covers the whole projection, for arbitrary words on all other blocks. Different negative witnesses may use different paths. The charge and projection stay fixed.

Apply this with each $`U_i`$ one of the pinned pieces. Choose one reserved socket in that piece and mark its anchor. Use the host addresses of the source row's cell paths and single unit path for $`x_i`$, extended by zeros. Use the source column bit on every edge of its cell tree and one on every retained unit edge for $`b_i`$, extended by zeros. Both maps use the ambient tuple labels with omitted links set to zero in the row. A path contributes the same coefficient at both endpoints, with zero contribution in its interior. The unit path cancels the anchor and leaves a one at the chosen tuple of the reserved socket. Consequently every enabled row port that fails the column test is at a selected tuple of a defective source socket. Its physical location alone identifies this socket.

## Eliminate one shared NOT on half the blocks

A separator for the projected promise accepts if all blocks are positive and rejects whenever any block is negative. The other blocks in the latter test can even be outside both promises. Suppose $`m=2^k`$ with $`k\ge1`$. Split the blocks into halves with words $x,y$. In a topological order take the first NOT, whose producer $`g(x,y)`$ is monotone. Write the output as $`f(x,y,\neg g(x,y))`$, where the last argument replaces **all** uses, including an output use. Other NOTs can remain inside $f$.

1. If some positive left half $x$ has $`g(x,\mathbf 1)=0`$, fix it. The producer is zero for every $y$. Replace the NOT by one. The right half now has a separator.
2. Otherwise fix $`y=\mathbf 1`$, a positive right half. Replace the NOT by zero and return $`g(x,\mathbf 1)\wedge f(x,\mathbf 1,0)`$. Every positive left half has producer one, so gets its correct value. A negative left half either gets the true output or is rejected by the guard.

In the second case the guard can matter. For positive individual bits one and negative bits zero, take $`g=x\wedge y`$ and output $`\neg(\neg g)`$. With the right bit fixed to one, replacing the first NOT by zero makes the unguarded output one even at $`x=0`$. This example concerns a single elimination with later negations present.

Keep the original producer wires. One new binary gate at most replaces the deleted unary gate, with no branch selector, unrolling or second producer. After at most $k$ steps we have a monotone separator on one block with at most the original physical size. If NOTs run out first, fix every other remaining block to the positive top. This includes $`k=0`$. On the chosen block apply the monotone gate rectangles directly to its row and column images. The fixed socket decoder above works on the whole independent product.

This check uses the partial conjunction from my [earlier projection check](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md). In this version the blocks need no common graph or label set. The first-NOT split is closely related by duality to [Cruz, Lemma 1](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) for disjunctions of copies. The argument above checks the different promises and the gate accounting directly. No novelty claim is intended.

## What the checks establish

[Uniform.lean](Uniform.lean) checks five deductions. `jointRow` proves the simultaneous row by summing independent edge vectors. `oneBad` constructs the host table from a boundary mask, the slope vector and local satisfaction, including every exterior tuple. `halve` checks both choices for an arbitrary continuation with the one required monotonicity implication. `anchoredCut` checks the two-sided matching and core cut algebra. `simultaneous` gives one constant across all budgets from an antitone cost, a base bound, a scale cover and bounds at tested budgets. The last two lemmas were first run before opening the pinned proof. All five print exactly `[propext, Classical.choice, Quot.sound]`. The graph hypotheses, existence of paths, physical circuit interpretation, lifting statements and assembly of the asymptotic result are hand steps.

[crossing.py](crossing.py) builds a cube on eight vertices with two extra diagonals, cycles of length five, all tuple and tree vertices, padding to an odd order just below a power of two and a cubic core made from a cycle with antipodal chords. There is one graph and charge per test alphabet. The core tests incidence and connectivity only. Its asymptotic expansion is irrelevant to this finite check.

Fix any subset of the three coordinate positions and partition by their values. Across all eight partitions this gives 27 subcubes including singletons and the full cube. The test enumerates the smaller shores of each subcube, checks expansion at least one on that skeleton block and checks disjointness, induced edges and connectivity on the actual host pieces. The first block fixing the high bit and the first fixing both low bits overlap while each has vertices outside the other. In the binary test the intersection has 92 vertices and the two differences have 324 and 92. The union across all scales has precisely the original guest order.

| Test alphabet | Guest vertices | Host vertices | Edges | Ports | Endpoint pairs | Retained tuples with nonzero omitted coordinate | Exterior port checks |
|---|---|---|---|---|---|---|---|
| 2 | 856 | 2,047 | 4,094 | 32,752 | 9,312 | 488 | 786,448 |
| 3 | 3,096 | 8,191 | 16,382 | 131,056 | 63,081 | 2,196 | 3,189,072 |

The last three columns count occurrences across the blocks. I checked every allowed pair of endpoints in each retained cell and every anchor-to-tuple pair in each retained unit tree. I used one simultaneous deterministic row per partition, with an independent formal coefficient for each table bit in the active block. For each block in turn the resulting defect forms match at **all** vertices. Omitting the path mask adds errors at exactly the charged vertex and chosen anchor every time. All sixteen ports at each exterior vertex pass even with arbitrary exterior addresses. This does not enumerate every joint row.

A separate integer test uses the prior graph check's $`C=2^{28}`$, inverse coverage $`2(C+1)`$, cycle length $`58(C+1)`$ and actual source alphabet $`2^{32784}`$. It probes order rounding around powers of two, all five residues in padding and both sides of the packing cutoff. It found 396 usable scales, 24 at the exact threshold, and 528 tail cases. It allocates no graph at those parameters. None of these finite tests establishes the packing or the exponential search lower bound.

## Replay

Run from the repository root with Python 3.12 or later and the sibling mathlib build. I ran Python 3.14.0 and Lean 4.19.0.

```sh
(
set -eu
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform
python3 -B "$d/crossing.py"
node graph/github_math.cjs "$d"/*.md
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Uniform.lean"
)
```
