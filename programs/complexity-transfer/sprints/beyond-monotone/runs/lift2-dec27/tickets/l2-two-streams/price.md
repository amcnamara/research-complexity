# Slack, composition and a sharp unary example

Use [the two-circuit comparison](comparison.md) at $`k\le L=\lceil\log_2 P\rceil`$, with all logs binary. No graph or lower-bound premise is needed for the merger itself.

## Literal cap

Keep the [labelled construction and singleton odd charge](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/tree.md#fixed-comparison) before all budgets, at order $v$ and $P=16v$. The same assertion holds for every such choice. In this section $s$ counts both original circuits together including all producers. Count each binary AND or OR and unary NOT, including input negations, once. Inputs, constants, wires, depth and fan-out are free. Allow arbitrary rewiring. Denote by $U$ every word above a coherent choice of edge addresses and by $V$ every word below a common table column. Each edge has a single two-entry bit table shared at its two ends. A column enables the tuples for which the incident addressed entries sum to the vertex charge modulo two.

Suppose the two circuits both accept all of $U$, and reject respectively $`V_1,V_2`$ with $`V_1\cup V_2=V`$. Neither circuit has any obligation outside its own two sets. Return both answers as proved and spend one binary AND. This accepts on $U$ and rejects on all of $V$ since one rejection suffices. The gap is free and there is no error. There is no test locating which piece contains the input. The negative pieces may overlap and need not be closed separately.

With $u,w$ the two individual binary sizes in the order of (1) there, the following is sufficient for the **literal** $`P^8`$ cap.

```math
 (k+2)u+\big((k+2)(k+1)+1\big)w+100(k+2)^3+1\le P^8 . \qquad (1)
```

Even allowing prior sharing, $`u,w\le s`$. Thus a uniform sufficient total budget for all sufficiently large orders is

```math
 s\le \frac{P^8-100(L+2)^3-1}{(L+2)^2+1}.
 \qquad (2)
```

For example, $`s\le P^8/(2(L+2)^2)`$ suffices. The new NOT count is at most $k+1$. This is sufficient slack, with no lower claim on slack for an optimized implementation. From two size bounds of $`P^8`$ alone the comparison gives $`O(P^8(\log_2 P)^2)`$ and hence size at most $`P^{8+\epsilon}`$ for any fixed $`\epsilon\gt0`$ eventually. It gives no same-cap conclusion in that case. If both pieces already have a growing saving with a common polynomial exponent, the saving still grows after composition at a fixed larger exponent.

The common-positive hypothesis matters. If positives are also split, one unspecified answer can make AND incorrect. For example on two ports, one branch can require the first bit, the other the second, with positives the two one-hot words and negative the all-zero word. For the [two-sided residual convention](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md#joint-ranks-add), let $F$ accept $`U\setminus U_0`$ and reject $`V\setminus V_0`$. Let $A$ accept $`U_0`$ and reject all $V$, and let $B$ accept $U$ and reject $`V_0`$. Use $`A\lor(B\land F)`$. On $`U_0`$ the first bit suffices, and on the other positives the conjunction does. On $V$ the first bit and at least one conjunct are false. The three-stream cost follows by two merges. For a pure negative split one only needs (1).

## How the tradeoff changes

The [earlier block bound](https://github.com/amcnamara/research-complexity/blob/17a9fb58ded087884bb27097a467809a4fcc1828/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/combine.md#arbitrary-circuits-with-arbitrarily-small-fixed-degree-loss) used $k+g$ NOTs and $`O(2^b s+g4^b)`$ gates for two streams with $`b=\lceil k/g\rceil`$. For $`1\le g\le k`$ the same unary count now suffices with

```math
 O\left((b+1)^2s+g(b+1)^3\right) . \qquad (3)
```

Cut both into $g$ consecutive blocks with equal corresponding widths summing to $k$, each at most $b$, padding shorter transcripts at the end. Block endpoints come just after the last cut in that block. Keep the original binary suffix for the end. Every intermediate output needed later is available, since the final replay of each block supplies all true wires of both circuits. Fan-out is free. Earlier signals can be treated as inputs for the next block since the theorem is exact on the entire cube. Each binary gate belongs to only one original segment per stream. This proves (3) by addition, including arbitrary bypasses. With unequal NOT counts one can first run the excess initial negations of the longer circuit without modification and apply the merger only at the shorter width.

For $`D\ge2`$ streams the same observation about all output wires permits a balanced tree of mergers of height $`h=\lceil\log_2 D\rceil`$. The unary count is at most $k+h$. For total original size $s$, allowing each gate once per stream in this estimate, the size is at most

```math
 \big(s+100D(k+h+2)^3\big)\big((k+h+2)^2+1\big)^h .
```

Indeed (1) multiplies the sum of the child sizes by at most the displayed base and spends at most the additive term per internal node before multiplication. Unpaired nodes can pass through unchanged. This gives polylogarithmic overhead for every fixed number of streams. It does not give a uniform polylogarithmic factor for growing $D$.

## Sometimes one extra NOT is necessary

Even a single **AND** of the two outputs can force $k+1$ NOTs in the cube question. Fix $`k\ge1`$, $`N=2^k`$, and $`P\ge2N-1`$. Use disjoint groups of $N$ and $N-1$ ports of this same input cube. In each group output one on even population. A group needs at most $k$ NOTs. For populations up to $N-1$ find the exact count by $k$ binary comparisons, retaining both rails of the answer at each depth. Supply each comparison by an OR over prefixes of the exact prefix flag AND the corresponding population threshold. The thresholds take $`O(N^2)`$ binary gates by the recurrence for an initial segment to have at least a given count, appending a bit by either keeping the old count or incrementing from the previous threshold. This binary search gives the count clipped at $N-1$. The low digit's opposite rail is the answer up to that point. OR in the all-one test on the longer group since $N$ is even. The total input cost is $`O(N^2)`$.

Along a chain starting at zero, first switch on all of the longer group one at a time, then the shorter group. The AND drops from one to zero $N/2$ times in each stage. The change of groups occurs at an even population. Any circuit with $j$ NOTs has at most $`2^j-1`$ such drops along a chain. Its transcript of NOT inputs is lexicographically increasing in the weak sense, since at the first difference all earlier NOT outputs agree and the next producer uses increasing gates with those outputs fixed. If the whole transcript stays fixed, every output is increasing along that step. Thus $N$ drops require $`j\ge k+1`$. Returning both bits cannot be cheaper in NOTs since AND is free in this count.

This sharpness concerns arbitrary outputs on the cube. The parity example gives **no** lower bound for a promise separator, whose values in the gap may be redesigned. It also gives no size separation for a retained implementation.
