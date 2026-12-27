# Independent checks of the one-bit product argument

These checks concern the two assigned cases in [the parent at the pin](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/result.md). The main risk is a constant shift on an edge where Alice may play zero. A second risk is counting repeated visits by one physical path as independent choices.

## A certificate at a disconnected exterior

Write $`E_0`$ for the edges outside the active blocks and $o$ for the anchor of the block on which rejection is required. Keep every exterior address at one. Consider the following very small negative input to [the projection](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/product.md#a-projection-to-a-partial-conjunction).

* In the active block take the all-zero Alice row with the port at $o$ removed. This lies below the zero Bob column for the singleton.
* In each other block take just the all-zero Alice row, a positive.

The projected word has one port at every vertex except $o$. Its tuple is the indicator of the incident exterior edges. Thus for each component $S$ of $`(V,E_0)`$ avoiding $o$, we have one equation per vertex in $S$. Adding these equations gives zero on the left, since each exterior edge occurs twice or never. If the charge in $S$ is odd, their sum gives one on the right. These ports alone certify failure of any single host Bob witness. [`obstruct`](Product.lean) checks this inference for an arbitrary set of cancelling ports over the binary field.

Conversely if every such component is even, the anchor component must be odd. The charge plus the anchor indicator is then even on every component, so the exterior mask exists by summing along paths. This recovers the same criterion as the parent's test with maximal inactive words. It remains necessary when inactive blocks supply only one raw positive each. It applies to containment in the negative closure under this projection. A word outside the closure could still be rejected freely by an individual separator.

## Cut one inversion without a guard gate

Substitute the fixed projection on two blocks. Write $`F(x,y,\neg g(x,y))`$ for the output after exposing the cut wire, with $g$ increasing in the second word and $F$ increasing in the cut bit. Write $T$ for the all-one second word, which is positive.

* If some first positive $a$ has $`g(a,T)=0`$, then $`g(a,y)=0`$ for all $y$. The circuit $`F(a,y,1)`$ separates the second pair of sets.
* Otherwise $`F(x,T,0)`$ accepts all first positives since this is their actual continuation. For a first negative its actual output is zero. Supplying zero on the cut can only decrease the output. This separates the first pair of sets.

All uses get the same constant. There is no restriction on the number of consumers or the support of $g$. A circuit with one physical inversion and $s$ gates gives a monotone separator using at most $`s-1`$ gates. Without an inversion fix the second word to $T$. [`oneCut`](Product.lean) checks the two cases for arbitrary partial domains. The hypotheses follow from the fixed projection and increasing subcircuits, independently of the parent's argument for more NOTs.

## Counting distinct segments by an Euler tour

This is an alternative to the [first-to-last spans and entropy calculation](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/girth.md#why-the-remaining-components-meet-many-segments). Use the same fixed graph $R$ obtained by deleting **every** segment edge of the larger cubic subdivision. A component $C$ of $R$ with at most one representative has none. Indeed representatives have degree one in $R$ and all other degrees are two or four. The count of odd degrees is even.

Suppose $C$ has order at most $M$, and each of the $p$ distinct segments meeting it has length at most $M$. A degree-two vertex is interior to exactly one segment. A degree-four vertex is on none. Put $`h=\lfloor(g-1)/2\rfloor`$ where $g$ is the host girth. The component has an Euler tour of length $m$ with $`g\le m\le2M`$, since it has a cycle.

Cut the tour into $`A=\lceil m/h\rceil`$ pieces of at most $h$ edges. Do the same to each segment, using at most $`H=\lceil M/h\rceil`$ pieces per segment. Pieces are edge-disjoint. Every piece is simple, since a repetition in a trail produces a cycle of length at most $h$. Two distinct pieces have at most one vertex in common. Indeed two common vertices would give two edge-disjoint paths between them and hence a cycle of length at most $`2h\lt g`$.

Count each tour visit at the **departure** from its vertex, including at piece boundaries. Encode that visit by an ordered pair of pieces.

* First record its own tour piece. At a vertex of degree four the second coordinate is the tour piece containing the other departure. These pieces are distinct, so the two visits have opposite ordered pairs.
* At a vertex of degree two the second coordinate is a segment piece containing that vertex. Use the piece of the outgoing segment edge in a fixed orientation to decide ties.

An ordered pair determines the vertex by the intersection property, then the visit by its first coordinate. In particular repeated visits of a segment to the same component do not inflate $p$. Therefore

```math
m\le A(A+pH),\qquad Ah\le 2m,\qquad Hh\le 2M.
```

By multiplying the first inequality by $`h^2`$ and using $`m\le 2M`$,

```math
mh^2\le 2m(4M+2pM),\qquad
16M\le h^2\quad\Longrightarrow\quad p\ge\frac{h^2}{8M}.
```

[`visits` and `distinctSegments`](Product.lean) formalize the cardinality bound given the injection and the ensuing arithmetic. Construction of the injection is the graph argument above.

Take $`u=\log_2 v`$ and $`M=\lfloor Ku\rfloor`$ for the parent's fixed $K$. At $`g\ge u^{2/3}`$ one eventually has $`h\ge g/3`$ and $`16M\le h^2`$. Hence

```math
p\ge \frac{u^{1/3}}{72K}.
```

The parent's grouping of selected segments gives a survival probability at most $`2^{-p/B}`$ for fixed $B$. Even allowing $v$ candidate components, their expected contribution is $`o(v/u)`$. This argument uses only the fixed subdivision, degree pattern and girth up to the grouping step.

## Finite adverse controls

[controls.py](controls.py) uses no parent code. For each graph it checks all pairs of raw block rows and each odd public charge. For each feasible active choice it takes every active raw column and the full inactive word and tests whether the augmented span of projected equations contains the contradiction. These are the largest words required for each such negative witness. For each infeasible choice it also verifies the small certificate above with a raw inactive positive. No exponential graph assertion follows from these finite checks.

Use the complete bipartite graph on shores $`\{0,1,2,3\}`$ and $`\{4,5,6,7\}`$. Blocks are the two four-cycles between the first two vertices of each shore and between the last two. The exterior consists of the opposite two four-cycles. Anchors $`(0,6)`$ share one exterior component while $`(0,2)`$ do not. Returning edge $`(1,5)`$ to the exterior connects it. On the five-clique use a triangle and the disjoint edge, including the all-one public charge.

| Configuration | Raw row pairs | Odd charges working for both blocks | Feasible active columns with full inactive word | Failures if exterior addresses change to zero | Cut certificates for infeasible choices |
|---|---:|---:|---:|---:|---:|
| Joined exterior | 128 | 128 of 128 | 3,072 | 3,048 | 0 |
| Two components, same anchor component | 256 | 64 of 128 | 2,048 | 2,016 | 128 |
| Two components, different anchor components | 256 | 0 of 128 | 2,048 | 2,016 | 128 |
| Triangle and edge | 16 | 16 of 16 | 160 | 150 | 0 |

The joined case works for all eight singleton and all eight weight-seven charges. The same-component case works for four of each. A zero exterior address can suppress the mask even when the exterior is connected.

For the Euler count I used chains of one to four cycles of lengths 9, 14, 67, 133 and 257. Successive cycles share a vertex. A single segment may meet up to five different degree-two vertices. Between consecutive hits take a private path of length one less than the cycle length, so each new cycle still has at least the prescribed length. The code records only the hit positions. All 6,310 tested rotations give distinct ordered pairs for the visits. Of these 2,060 also meet the numerical length hypothesis. In a negative control a two-edge detour across one cycle edge creates a triangle. Two visits then get the same pair when using the former piece length.

Finally I enumerated choices around one guest edge with 2, 3 and 5 candidate hubs per endpoint. This gives 32, 72 and 200 local outcomes. For every feasible prescribed set of one, two or three segments I checked the probability bound by the number of distinct choice groups. There were 3,098, 6,470 and 18,686 such sets respectively. For example both halves of a specified track occur together with probability one half. Treating those halves as independent would give one quarter.

## Reproduce

From the repository root I used Python 3.14.0, Lean 4.19.0 and the pinned sibling Mathlib build. Each of the four declarations prints `propext`, `Classical.choice` and `Quot.sound`. They verify the stated local implications. The embeddings, intersection and injection argument, probability estimates and circuit realization remain hand proofs.

```sh
(
set -eu
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-product
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d"/*.md
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Product.lean"
)
```
