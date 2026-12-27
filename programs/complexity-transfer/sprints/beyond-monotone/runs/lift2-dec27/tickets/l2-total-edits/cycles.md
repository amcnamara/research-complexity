# What the two embeddings can prove on sparse hosts

The [lower bounds](lower.md) use a connected piece carrying many disjoint cycles. This feature limits both arguments even on hosts with a few very short cycles. In this note all logs are binary. The upper bound below concerns the **scale of a restriction**. See [the separate circuit construction](upper.md) for an upper bound on actual separator size.

## Connected sets at every scale

Let $`p_G(s)`$ be the most pairwise edge-disjoint simple cycles in a connected subgraph on at most $s$ vertices.

* With probability tending to one a uniform simple four-regular graph on $v$ vertices satisfies $`p_G(s)\le 1+O(s/\log v)`$ simultaneously for $`1\le s\le v`$.
* On every simple four-regular expander of fixed positive expansion, for $`C\log v\le s\le v`$ the reverse estimate $`p_G(s)=\Omega(s/\log v)`$ follows from the expander minor theorem. Here $C$ is a sufficiently large constant depending on expansion. Even vertex-disjoint cycles suffice in this direction.

**Upper bound.** Use [the simultaneous sparsity event](sparse.md#a-bound-simultaneous-in-the-set-size) and its switching estimate. On $`s\le\sqrt v`$ vertices, each cycle needs a different edge outside a fixed spanning tree of the connected subgraph. This gives at most $`1+D_G(s)\le 1+36s/\log v`$ cycles. Connectivity is important. Without it a spanning forest could leave one free cycle per component.

For the larger sizes, put $`a=\lfloor(\log v)/24\rfloor`$. The expected number of simple cycles of length at most $a$ in the entire graph is at most

```math
\sum_{\ell=3}^a v^\ell(8/v)^\ell=O(v^{1/8}).
```

Count ordered descriptions and use the inclusion estimate for their distinct edges. With probability tending to one there are at most $`v^{1/4}`$ such cycles by Markov's inequality. Longer edge-disjoint cycles in any $s$ vertices number at most $`2s/(a+1)`$. For $`s\ge\sqrt v`$ their sum with the short cycle allowance is $`O(s/\log v)`$. This uses the familiar split by length, compare [Korándi, Krivelevich and Sudakov, Lemma 3.6 and its application](https://people.math.ethz.ch/~sudakovb/cycle-packing-random-graphs.pdf#page=12) for an independent-edge model. The switching calculation here is for uniform simple regular graphs. Intersecting with the expansion event still gives probability tending to one.

**Lower bound.** Use [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) with guest size at most $`\gamma v/\log v`$ as in [the averaging proof](lower.md#every-given-expander). Take $`q=\lceil v/s\rceil`$ disjoint copies of a chain of $`m=\lfloor\gamma v/(7q\log v)\rfloor`$ triangles. Consecutive triangles are joined by a single edge, with distinct ends on an intermediate triangle for the two joining edges. This is a subcubic graph with $`q(7m-1)`$ vertices plus edges. Obtain one minor and thus disjoint subdivisions. One chain uses at most $`v/q\le s`$ vertices. Since $`q\le2v/s`$, the chosen range makes $`m=\Omega(s/\log v)`$ and $`m\ge1`$. The chain has that many disjoint cycles. This graph statement alone makes no assertion about a hard computation on triangles.

## Charging the actual restrictions

1. **Matching via odd components.** The [sum tree](https://github.com/amcnamara/research-complexity/blob/27ae9d4c4bdb0b61532efaed283bd26e366ea75f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-cubic-edits/projection.md#the-guest-and-its-rows) for the two copies on $4n$ source vertices contains $4n-1$ vertex-disjoint triangles. Their cycles in a subdivision are still vertex-disjoint. On every projected positive, each occupied vertex except the pin has at least two tuples, even a path vertex copying a forced value. Such positives exist, for instance by deleting all source edges. Thus a subdivision using $u$ vertices costs at least $u-1$ additions, with at least one on each vertex of those cycles. On a girth $g$ host this forces $`b\ge(4n-1)g`$. On the typical hosts above it forces

```math
4n-1\le p_G(\min(v,b+1))\le 1+O((b+1)/\log v).
```

2. **The second saturated HOST piece.** For the [construction at the assigned revision](https://github.com/amcnamara/research-complexity/blob/a8cfaef2540fac9e3758d8d618ad14e405dd827e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set), each of its $t$ source cycles has a reserved socket with two retained cycle edges. Pick two labels on each coordinate and consider the four corresponding tuple leaves. Join tuples with a common first label in its cell tree, and likewise for the second label. These four paths form a cycle. Each path uses a different tree with private interiors and has no other tuple in its interior. Different reserved sockets use disjoint trees and leaves. In fact each cycle has length at most $`4(2q_0^2-1)`$ where $`q_0`$ is the fixed source alphabet, since a cell tree has at most $`2q_0^2`$ leaves and no degree-two interiors. An unsubdivided copy therefore requires bounded girth.

   More generally, even if subdivided, a connected piece saturated as in [the first restriction](lower.md#reusing-the-fixed-host-family) costs at least one addition per vertex and at least three per vertex on these cycles. The girth bound is $`b\ge3tg`$. On the typical hosts it gives $`t\le p_G(b)\le 1+O(b/\log v)`$.

Consequently **both** direct imports on typical hosts have source scale $`O(1+b/\log v)`$, even at linear budgets. The original matching function has a truth-table upper bound exponential in $n$, and the fixed-alphabet source search can send a row of $O(t)$ bits and then report a vertex. These source bounds alone cannot import a larger exponential term. The [every-host projection](lower.md#every-given-expander) reaches this order for the matching source when the ratio is sufficiently large. This locates a limitation of the particular argument over the entire interval where the circuit bounds may differ.

The cycle count permits other restrictions that reuse vertices, leave most occupied rows singleton, or start from sources with few disjoint cycles. [LOSS](https://github.com/amcnamara/research-complexity/blob/8e63b2660eeb54eff5b08453bc034d63d5e10fb1/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-loss/comparison.md) considers separate maps with bounded table access and bounded lists on large-girth hosts. Here the accounting uses a connected, paid subdivision and a total edit budget. No impossibility for arbitrary maps, circuits or direct lower bounds follows.
