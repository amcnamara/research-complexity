# A linear exponent for independent blocks on arbitrary trees

RANK · `cr-width` · 26 December 2026 UTC · Hand proof with a formal coloring lemma and finite checks. Independent review and priority open.

For repeated blocks, a small packing in the candidate tree gives a **single bipartition with many split blocks**. Its rank cost depends on the packing number. This gives exponential decay in the number of copies, including when the proposed amplitudes have unrelated trees. A large packing uses a rooted block test with just one open edge.

## Statement

Let $P$ consist of $s$ independent copies of a finite law on a visible control $C$ and a payload with at least two labelled leaves, times any independent remainder. Controls may consist of several leaves or be absent. Write $`P_c`$ for the conditional payload law. A candidate has the form

```math
 Q(x)=\frac{\sum_{j=1}^M |f_j(x)|^2}{\sum_{y,j}|f_j(y)|^2},
 \qquad A(P,Q)=\sum_x\sqrt{P(x)Q(x)} .
```

Require a positive denominator. Each scalar complex amplitude uses a tree of maximum degree three with one variable per leaf and virtual edge dimensions at most $W$. Topology, leaf order, phases and entries may vary freely per term and horizon. Local discards inside an amplitude are excluded. A *rooted* tree for the single-copy test has one extra output leg of dimension at most $W$, included in the degree bound. Its law is the squared Euclidean norm on that leg, normalized to sum to one. Dimension one is permitted.

Assume two tests with $`\alpha,\beta\gt0`$.

1. For **each** nontrivial bipartition of the payload let $`B_c`$ be the matrix of entrywise square roots of $`P_c`$ at that split. Require $`\mathbb E_C\|B_C\|_{\mathrm{op}}^2\le e^{-\alpha}`$.
2. For **each** rooted payload tree $U$ let $`a_U(c)`$ be the supremum affinity to $`P_c`$ among its rooted laws of width $W. Require $`\mathbb E_C a_U(C)^2\le e^{-\beta}`$. The topology is fixed before observing the control. Entries may be optimized for each value.

Then, using natural logarithms,

```math
 \begin{aligned}
 L&=\max\{1,8\log(W)/\alpha\},\qquad
 \gamma=\min\{\alpha/4,\beta/L\},\\[0pt]
 (1-\mathrm{TV}(P,Q))^2&\le A(P,Q)^2\le M\exp(-s\gamma).
 \end{aligned}
 \qquad (1)
```

TV is half the one-norm over the entire law. In particular error at most $`\delta\lt1`$ costs $`\log M\ge s\gamma+2\log(1-\delta)`$. This counts the number of terms. The corresponding fixed length label has $`\lceil\log_2 M\rceil`$ bits.

## Reduction to one fixed tree

Drop zero terms. The weights $`w_j`$ of the normalized squared terms $`Q_j`$ are their squared norms divided by the total. By the pointwise minimum bound, square-root subadditivity and Cauchy–Schwarz,

```math
 1-\mathrm{TV}(P,Q)\le A(P,Q)
 \le\sum_j\sqrt{w_j} A(P,Q_j)
 \le \left(\sum_j A(P,Q_j)^2\right)^{1/2}.
```

For any coordinates $Z$ of one comparison, Cauchy–Schwarz against the candidate marginal gives

```math
 A(P,Q_j)^2
 \le \mathbb E_{z\sim P_Z}
      A(P(\cdot\mid z),Q_j(\cdot\mid z))^2.
 \qquad (2)
```

Use zero for a missing candidate fiber. Fix the controls and remainder this way. On positive fibers contract those leaves and rescale the scalar amplitude. Prune and suppress unary branches by a rule independent of the values, even for singular maps. This leaves a topology on the payload leaves fixed before the controls are seen. Root by subdividing an edge with an identity, so each vertex has at most two children.

## One packing gives both tests

For each copy mark the minimal subtree connecting its payload leaves. Its top is the unique vertex nearest the root. Pick a remaining hull with deepest top and delete all remaining hulls meeting it, including itself. Every deleted hull contains that top. Indeed from a common vertex the two tops lie on the same ancestral path and the picked top is at least as deep. Repeat until empty. If $k$ hulls were picked they are vertex disjoint and their $k$ tops meet **every** hull.

**Few picked hulls.** Suppose $`k\lt s/L`$. Cut both child edges of each picked top, costing at most $2k$ cuts. Every hull has leaves in at least two resulting forest components. It contains a picked top, an internal vertex where the hull uses two or more edges, so at least one cut edge lies on a path between its leaves. For each copy mark one pair of leaves in distinct components. Independent fair colors per component separate each pair with probability one half, even with repeated component pairs. Some coloring therefore splits at least $`s/2`$ copies. Fix such a coloring using only the tree and copy labels.

Across this **one** bipartition the normalized candidate amplitude has matrix rank at most $`W^{2k}`$, by expanding the cut indices. A normalized amplitude matrix $F$ of rank $r$ has affinity to the law with root matrix $B$ bounded by

```math
 \sum_{i,j} B_{ij}|F_{ij}|
 \le \sum_{\ell=1}^r \sigma_\ell |u_\ell|^\top B|v_\ell|
 \le \sqrt r\,\|B\|_{\mathrm{op}}.
 \qquad (3)
```

Here the singular values of $F$ have squared sum one. The same bound holds with an output leg in the column index, replacing entrywise modulus on that leg by Euclidean norm and using the corresponding row norms of each right singular vector. This needs no rank bound on the modulus.

Conditionally the target root matrix is a tensor product up to permutations. Unsplit factors have operator norm one. The split factor tests multiply on averaging over independent controls by (2), so squared affinity is at most

```math
 W^{2k}e^{-\alpha s/2}\le e^{-\alpha s/4}.
```

**Many picked hulls.** Otherwise keep just the $k$ picked copies. Use (2) again on all omitted payloads. The conditional target on retained copies remains a product. Reveal the retained copies in picking order. At the turn of one copy every later hull lies outside the subtree below its top. Otherwise that later hull would either pass through the top or have had a strictly deeper top at selection. Both are impossible.

Thus after fixing earlier leaves exactly one parent edge suffices to separate this copy from all still unobserved leaves. With no future use a scalar leg. Write $`v(x)`$ for its outgoing vector and $D$ for the map to all future amplitudes. The conditional law on this copy is proportional to

```math
 \|D v(x)\|_2^2=\|(D^*D)^{1/2}v(x)\|_2^2 .
```

Absorb the matrix and normalization at the root. The resulting rooted topology $`U_i`$ depends only on the original topology and picking order. The terminal vector includes all effects of marginalizing the future, even if $D$ is singular. The conditional affinity at each common history is at most $`a_{U_i}(c_i)`$. Sum backwards using the affinity chain identity, with zero contributions for histories of zero common mass. Squaring and averaging (2) gives at most $`\prod_i\mathbb E a_{U_i}(C_i)^2\le e^{-k\beta}\le e^{-s\beta/L}`$. This proves (1).

## Comparison and controls

The [December 23 comparison](../../../../../../../../metrics/2026-12-23-tree-comparison.md) at `3b73557dcd0525ad70d0f40f9d61cf5d6ac6f06f` uses a single congested edge or a packing of order $`\sqrt s`$ and up to two external connections. Here the tops provide a simultaneous cut and the reveal order saves one connection. The mixture and singular-value estimates follow the earlier calculation and the [permutation test](../../../../../../../../metrics/information-dec20b/j20-check-free-order.md) at `7df678544604025dcfa2670b9ef3e3c380dc0e4d`. Compare also [Marosi, interaction cut](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/04-affinity-across-an-interaction-cut.tex) and [different trees](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex) for a different source. The tree cut bound here follows directly by contraction.

A dependence test alone would include duplicated fair bits, which have a width-two scalar realization even under arbitrary repetition in the supplied order. The rooted gap rules them out. Conversely a product with independent padding can have a hard core and a split of operator norm one. Omit the padding by (2) before applying the theorem. A topology selected adaptively **within** a term would invalidate the common coloring before conditioning.

* [ForestCut.lean](ForestCut.lean) proves the half-cut lemma on a multiset encoded by a list of ordered component pairs. It gives a deterministic coloring by conditional expectations. From `lean/` run `lean --trust=0 -DwarningAsError=true ../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/ForestCut.lean` with the pinned 4.19.0 toolchain. The printed theorem uses `propext` and `Quot.sound`.
* [forest.py](forest.py) with `python3.13 -B` and NumPy checks all 945 six-leaf and 10,395 seven-leaf rooted labelled binary trees for three specified groups per size, 156 sampled complex contractions, 121 control reweightings including deleted cells and a rank-two future. The packing proof, matrix bounds and probabilistic assembly remain hand arguments.
