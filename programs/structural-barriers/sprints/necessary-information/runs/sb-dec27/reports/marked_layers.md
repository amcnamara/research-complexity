# Counting tests by their order along a path

**Supervisor supplement · 15:20 UTC staffing · [REDESIGN](../../../../../OBLIGATIONS.md).** Candidate hand proof extending the [per-path interval argument](https://github.com/amcnamara/research-complexity/blob/7bab6b2ef31c1f9b530662eb13e81b5a4ff8d8d6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md). For a fixed cap $K$ on table intervals the optimal log width is $`n/K+O_K(\log n)`$, even with public coins. Two changes give the lower estimate. Count each ordinal of a test separately and let the decoder handle the entire suffix after the last table read.

## A layered tree estimate

Let $W,b,D$ be positive integers. In a finite single-source layered graph of width $W$, every edge advances one layer. Unmarked vertices have at most one child. Every path contains at most $D$ marks in at most $b$ nonempty runs of consecutive marks. The number of reachable marked vertices is at most

```math
D A(W,b),\qquad A(W,b)=\binom{W+b-1}{b}.
```

Choose one incoming edge for each reachable vertex except the root, keeping all vertices. In this tree fix $`1\le j\le D`$. Retain exactly the paths from the root through their $j$-th mark, stopping at that mark. If any remain, strip the common unmarked prefix. The root is now marked. We show by induction on $b$, simultaneously for all $j$, that there are at most $A(W,b)$ leaves. With one block they all occur at depth $j-1$, giving at most $W$.

For $`b\ge2`$, cut at depth $j-1$. Every leaf is on or below the cut. For each nonleaf cut vertex, the prefix through it includes $j$ vertices but fewer than $j$ marks. Hence a gap has ended the first run, possibly at this vertex itself. In the subtree **including** this vertex, every path to a leaf uses at most $b-1$ runs. Each such path has the same positive number of marks, namely $j$ minus the marks strictly above that vertex. This number may differ between subtrees.

Order the cut subtrees by decreasing last occupied layer as in the linked argument. Throughout the layers used by subtree $i$, each earlier subtree occupies at least one place. Its available width is therefore at most $W-i+1$. A singleton leaf contributes one and also fits the inductive bound. Summing and extending by nonnegative terms gives

```math
\sum_{v=1}^W A(v,b-1)=A(W,b).
```

Sum over $j$. For binary branching the $j$-th contribution is also at most $`2^{j-1}`$, by contracting unary unmarked paths.

**Sharp leading coefficient for trees.** Put $`c=1+\lceil\log_2 W\rceil`$. For $`D\ge bc`$ we can attain at least $(D-bc)A(W,b)$ marks. Use $c$ consecutive marked levels to split to exactly $W$ leaves on the last level, pruning a full binary tree to $W$ paths and permitting unary marks. For $b=1$ continue each path with $D-c$ unary marks. Otherwise follow each leaf with at least one unmarked vertex. Release the waiting paths in order, starting a new tree of width $v$ with budgets $D-c,b-1$ on the $v$-th path only after all earlier trees have finished. The other $W-v$ paths wait on unary unmarked chains. At width $v$ the initial level cost is at most $c$, so induction gives at least $(D-bc)A(v,b-1)$ marks in that tree alone. Sum as above. This proves sharpness as $D$ grows with $W,b$ fixed for these abstract trees. Realization by programs would need a separate argument.

[Finite check](marked_layers.py) enumerates legal layer transitions for widths 1 through 4, block budgets 1 through 3 and depths in marks 1 through 7. It drops unchanged waits and replaces a path that would expire unmarked by a terminal mark when beneficial. Live paths always have a mark available. At width 4 with three blocks the exact maxima are 1, 3, 7, 15, 30, 50 and 70. All 84 cases satisfy both estimates.

## Application to the full read-once model

Use all independent $n$-bit addresses $x,i$, $`n\ge2`$, and all tables $V$ of $`h=2^n`$ bits. Compute $`[x=i]V_i`$ with success at least $2/3$ on each input fixed before independent public coins. Seed, layer and state specify one wire, and its value selects the next state. Each path reads every wire exactly once in any order, using at most $K$ nonempty maximal runs of table reads, $`1\le K\le n`$. Width $W$ counts all control and output, maximized over seeds and layers. Descriptions and layers are free.

For a fixed seed, two reachable histories meeting at a layer and state have the same set of read wires. Complete unread wires by zeros in each history. The suffix schedules coincide by determinism and freshness, and must exhaust both complements. See also [scan boundaries](scan_boundaries.md). Thus the layer and state determine whether the table has been exhausted.

Fix the table and restrict table nodes to their prescribed edges. Both branches of every address test are realizable from each history, since all address wires are independent on the full domain and each new wire is fresh. **Stop at table exhaustion.** Every retained address run is followed by a different nonempty table run. Mark only these address tests. The estimate with $D=2n,b=K$ bounds their number by

```math
L=2n A(W,K).
```

Restore all restricted edges omitted for counting. Number the tests and on the diagonal $x=i$ record their coordinates and two destinations, as well as the initial destination. Skip deterministic table transitions. A destination is either a numbered test or a layer and state at exhaustion. There are at most $(2n+1)W$ such pairs since the layer is between $h$ and $h+2n$ inclusive. From that pair a diagonal reader can simulate all remaining address tests and the output without the table. Induction over actual tests therefore recovers each diagonal prediction. With unused slots padded, the number of possible descriptions per seed is at most

```math
M=U(nU^2)^L,\qquad U=L+(2n+1)W.
```

For a uniform independent table, the description and seed predict each bit with error at most $1/3$ on average over tables and seeds. The conditional entropy of each bit given these data is bounded by the binary entropy of its prediction error. Subadditivity and seed independence imply

```math
(1-H_2(1/3))2^n\le \log_2 M .
```

For fixed $K$ and $`W\le2^n`$, we have $`L=O_K(nW^K)`$ and $`\log_2 U=O_K(n)`$. Consequently $`W=\Omega_K((2^n/n^2)^{1/K})`$, trivially also for larger widths. The linked exact scan partitions the address into $K$ balanced groups. Its argument through equation (3) uses at most $`8K\,2^{\lceil n/K\rceil}+2`$ labels for any such $K$ by retaining the actual maximum radix throughout. This proves the log-width claim for both optima. It leaves a polynomial factor open and gives no independent verification, priority or unrestricted machine conclusion. The growing cap in the parent has its own tighter analysis.
