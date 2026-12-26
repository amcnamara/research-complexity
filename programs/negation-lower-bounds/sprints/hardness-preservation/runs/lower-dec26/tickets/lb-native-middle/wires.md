# What a wire comparison misses

Use the [native model](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/native.md). Write $`\Delta_s(A,B)`$ for the greatest value of $`\mathbb E_A G-\mathbb E_B G`$ over positive binary AND and OR circuits $G$ with at most $s$ gates. Constants and wires are free. There is no depth bound, and sharing and redesign are allowed. There are $`N=\binom v2`$ independent inputs to HALF-CLIQUE, with threshold $`k=\lceil v/2\rceil`$.

Let $Y$ and $Z$ be laws on yes and no inputs, respectively, of perfect matching in a fixed simple bipartite graph on $h$ vertices per shore, with $m$ essential flags and maximum degree three. Suppose $`\Delta_s(Y,Z)\le\epsilon`$. Assume a single weight $a$ on the yes law and $`a+d`$ on the no law, $`d\ge0`$. We first build four laws with total gain $`2d`$ and exactly matching middle wire expectations. **The very same middle comparison fails a positive polynomial test with drop one.**

Take $`v=8(m+2)`$. Use one selector, $m$ leaves labelled by the matching edges, and $`b=k-h-1`$ fillers. Two leaves are adjacent just for disjoint edges. The selector reads each flag once on its edge to the corresponding leaf. Make the fillers universal within this block. Keep all edges to the outside absent. There are $`v-k+h-m\ge3m+9`$ outside vertices.

The block reaches size $k$ exactly when it takes all fillers, the selector and $h$ disjoint enabled leaves. Thus the full flag cube computes matching. Write $C$ for the number of fixed ones within the block. In terms of the number $c$ of unordered pairs of disjoint host edges,
```math
C=\binom b2+b(m+1)+c .
```
The remaining vertices are isolated except for the edges below. The outside clique number is at most three, below $k$.

| Law | Inside flag law | High outside edges | Total weight |
|---|---|---|---|
| $`P_1`$ | $Y$ | A triangle | $`C+a+3`$ |
| $`Q_1`$ | $Z$ | Same triangle | $`C+a+d+3`$ |
| $`P_2`$ | $Y$ | A star of $`d+3`$ edges | $`C+a+d+3`$ |
| $`Q_2`$ | $Z$ | Same star | $`C+a+2d+3`$ |

Apply one uniform vertex permutation to the construction. Use the resulting marginal at each position in both adjacent comparisons. Conditional on the permutation, each forward pair uses a common full-cube projection and has the original directed gap at every price. Substitution gives one inequality and the selector wires give the other. Averaging preserves the upper bound. For either interior position every native wire has expectation $`(C+a+d+3)/N`$. In fact **all functions of total weight alone** have equal expectations there.

For each native edge form a positive bit saying that it belongs to a triangle. OR the tests for the possible third vertices. All selected edges inside the main block belong to triangles since $`b\ge3`$. The outside triangle contributes three, and the star contributes zero. Test whether the number of such edges is at least $`C+a+d+3`$. This accepts all of $`Q_1`$ and none of $`P_2`$, regardless of the permutation. At most $`3N(v-2)+2N^2`$ gates suffice by binary conjunctions and disjunctions and a unary prefix table for counting. The construction works also for $`d=0`$.

This is a separation of comparison rules, conditional on any supplied forward pair. It supplies no high-price hard pair with small $d$. The [construction with a genuine intervening order](switch.md) defines its four laws together from the original flag laws. It never modifies either of these interior marginals to pass an extra test.
