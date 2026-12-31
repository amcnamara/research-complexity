# Testing the fixed-width boundary on branching trees

**Literature review deduction · 23 December 2026 · hand argument, pending independent review.** This comparison tests whether the previous obstruction already covers part of the [proposed sequential investigation](../programs/representation-complexity/sprints/consistent-representations/SPRINT.md). It uses the existing [block proof](information-dec20b/j20-rank-born-tv.md) and [independent review](information-dec20b/j20-check-born-tv.md). It makes no priority claim. The prior checks cover the starting argument only. See the [attribution review](2026-12-23-literature.md).

## What the comparison would give

Take the same scheduled two-state process as in [the Born machine draft](../preprints/BornMachines.pdf), Theorem 1.1. Let $P_N$ be its law on $N$ bits. Consider a convex mixture $Q$ of $M$ normalized squared moduli of complex tree tensors. Each tensor has one bit per leaf, an arbitrary binary tree of its own and edge dimensions at most a fixed integer $W$. Internal vertices have degree at most three. Only the final scalar is squared. For all sufficiently large $N$, the proposed bound is

```math
1-\mathrm{TV}(P_N,Q)
\le A(P_N,Q)
\le \sqrt M\,\exp(-c_W\sqrt N),
\qquad A(P,Q)=\sum_x\sqrt{P(x)Q(x)},\qquad c_W>0.
```

The source and its infinite schedule are independent of the width. For each fixed width the threshold and constant are uniform over all subsequent lengths, mixture sizes, trees and choices of entries. Thus at fixed error below one, every fixed edge bound requires at least $`\exp(\Omega_W(\sqrt N))`$ components. The source is a linear-size nonnegative train. Allowing growing edge dimensions changes the question. A single chronological amplitude of width $`O(\log^2 N)`$ already suffices at fixed tolerance by the [upper bound](information-dec20b/j20-check-compile.md). No exact lower bound against polynomial-size compatible squares follows.

## Which steps are inherited?

The train result already gives the mixture bound for paths. For probability weights $p_j$ and laws $Q_j$, subadditivity of the square root gives

```math
 A\left(P,\sum_j p_jQ_j\right)
 \le \sum_j\sqrt{p_j}A(P,Q_j)
 \le \sqrt M\max_j A(P,Q_j).
```

Also $1-\mathrm{TV}$ is the sum of the pointwise minima and is at most the affinity. This works even for different orders and gives exponential decay in $N$ before the mixture factor for a common chronological order. For an unnormalized sum of squares, normalize the full law and use the squared norms of the summands as weights, dropping zero terms. The affinity step is elementary. Compare Mark Marosi's [mixed-tree argument](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex) for a different target and his [interaction-cut estimate](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/04-affinity-across-an-interaction-cut.tex). His stated family is also hard for nonnegative decomposable circuits. Our source has a small one.

The remaining argument concerns one tree. Cutting $r$ virtual edges yields a matrix rank bound $W^r$ by summing over their indices. Fixing leaf values contracts tensors without increasing the edge dimensions. See [Ye and Lim, §8, especially Lemma 8.7 and Theorem 8.8](https://arxiv.org/pdf/1801.02662v2#page=25) for tree ranks.

## A single block with two external connections

In the existing block $B_m$, the first $m$ bits are independent fair bits, and the last bit $Y$ equals one with probability $`2^{-1-|x|}`$ conditional on those bits. The previous terminal-vector proof excludes the following normalized conditional law on $h$ bits from all terminal-vector trains of width $D$ whenever $`h\ge 2(D^2+1)^D`$.

```math
 R_h(z)\ \propto\ 1-2^{-1-|z|}.
```

This is exactly the slice used in [equations (3)–(4)](information-dec20b/j20-rank-born-tv.md). The contradiction there uses this slice alone, and an overall positive scale can be absorbed into the initial vector. The maximum affinity against the normalized terminal-vector class is some $`\rho<1`$ by compactness, using the same finite-dimensional normalization as in that proof.

Set $D=W^3$, take $h$ at the threshold, and fix $m=2^h$. Suppose a block of $m+1$ leaves is separated from all other unfixed leaves by at most two tree edges. Its marginal under the proposal is a sum of squares of at most $W^2$ linear combinations of fixed-exterior amplitudes. Indeed the amplitude matrix with block rows and exterior columns has rank $r\le W^2$. Choose $r$ actual columns as a basis $C$ and write the matrix as $CH$. The row norms equal those of $`C(HH^*)^{1/2}`$. Each column of $C$ uses the same tree with other bits fixed.

Fix $Y=0$. On the binary tree induced by the $m$ remaining block leaves, choose a root-to-leaf path of depth at least $h$. Suppress unary nodes and root at a branching node or subdivide an edge. At each of $h$ branching vertices along the path retain one leaf from the off-path child. Pin every other bit in the block to zero. Each chosen column now contracts along the path as a scalar train of width at most $W$, since each path tensor sees at most one retained bit. This path and the retained leaves can be chosen identically for all basis columns. Taking their direct sum and applying the last matrix at the output gives a terminal-vector train of width at most $rW\le D$. This step charges the output dimension as well as the intermediate widths.

The pinned event has target mass $`a>0`$ depending only on $m,h$. Its target conditional is $R_h$ up to ordering. If the proposal event mass is $b$, Cauchy–Schwarz on the event and complement bounds block affinity by

```math
 \rho\sqrt{ab}+\sqrt{(1-a)(1-b)}
 \le \sqrt{1-a(1-\rho^2)}=:\eta<1.
```

The same inequality holds when the proposal gives zero mass to the event. No lower bound on the proposal event probability is needed.

## Packing or crossing

The original deterministic schedule uses lengths $`m_i=1+v_2(i)`$ for the fair part of successive independent blocks, where $v_2$ is the exponent of two dividing the positive integer. For each fixed $m$ there are $s=\Theta_m(N)$ complete copies of $B_m$ in the prefix. Mark their minimal connecting subtrees, one per copy. Other blocks and the last partial block are independent of these copies.

* **Congestion.** If a vertex belongs to at least $\sqrt{s}$ marked subtrees, some incident edge splits at least $2\sqrt{s}/3$ copies. At an internal vertex each such subtree uses at least two incident edges. A leaf belongs to at most one. Across this cut the square root of the target table is a tensor product over blocks. Every genuine split of a complete copy is dependent, since the conditional mean of $Y$ changes when the fair bits across the cut change. The maximum operator norm $\sigma$ of its entrywise square-root matrix over the finitely many genuine splits is strictly below one by unit Frobenius norm and rank greater than one. All other factors have operator norm at most one. The proposal amplitude has rank at most $W$ and unit Frobenius norm. Taking absolute values term by term in its singular value expansion gives affinity at most $`\sqrt W\,\sigma^{2\sqrt{s}/3}`$, exactly as in [the path crossing estimate](information-dec20b/j20-rank-born-tv.md).
* **Packing.** Otherwise root the tree, choose the marked subtree whose top vertex is deepest and remove all marked subtrees meeting it. Each removed subtree contains that top vertex by connectedness and the choice of depth. Iteration selects at least $\sqrt{s}$ disjoint subtrees. This is the standard greedy subtree packing argument. Contract the selected subtrees in their minimal connecting tree. The unmarked connector vertices have degree at least two. Consequently for $k$ selected subtrees the sum of their contracted degrees is at most $2k-2$. At least $`k/3`$ have degree at most two. Keep just those copies. In the original tree each retained hull has at most two incident directions leading to any other retained copy.

In the packing case fix **all** exterior bits first, including unused copies. The target conditionals on retained copies are still independent. For a positive proposal fiber, the amplitude is the restricted tree divided by its norm. Reveal retained copies one at a time. For each history of positive common mass, fixing earlier copies and marginalizing later copies leaves at most two external connections in the sense used above. Exterior-only branches can be absorbed as constants. Thus each next conditional affinity is at most $\eta$. Sum from the last copy backwards to get an affinity bound $`\eta^{k/3}`$. Averaging over exterior fibers costs at most a factor one. Null histories contribute zero. Both cases yield the asserted estimate after adjusting the constant.

## Limitations and review request

All block parameters can grow extremely quickly with $W$. This supplies no usable growing-width threshold. It allows distinct trees per summand but excludes freely tracing internal output flags, which would let a nonnegative train carry its own hidden path. It does not extend the separate stationary result to arbitrary trees.

Independently challenge the conditional column basis, the use of one common path for those columns and the degree count after contracting subtrees. The [finite controls](2026-12-23-tree-controls.py) test the combinatorics and the marginal identity. They cannot verify compactness, the inherited block lemma, asymptotics or priority.

Run `python3.13 -B metrics/2026-12-23-tree-controls.py`. On 23 December the checks covered 45,690 tree and pairing configurations (45,214 crossing and 476 packing) and 1,000 matrix marginals.
