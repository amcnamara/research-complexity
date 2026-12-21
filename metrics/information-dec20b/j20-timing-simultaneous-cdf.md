# One paid message gives a reusable private CDF

TIMING · `j20-timing-simultaneous-cdf` · 21 December 2026 UTC · start `0caffab32`. Before testing I knew [the fixed-cut construction `02a8377e0`](j20-timing-threshold-broadcast.md), [its feedback floor `e898c7426`](j20-timing-threshold-advice-floor.md) and the quantile and threshold comparisons. I expected to need narrower digits. Splitting off the comparison at the last retained prefix works with the original parameters.

## Guarantee on one record

Keep every channel, message and slot of [the construction](j20-timing-threshold-broadcast.md). There are $`n=\lceil(\ln m)^{3/2}\rceil`$ independent samples from any law $p$ on the ordered positive letters, negative letters and a final null letter. Each fresh user sends one unrestricted reply at local privacy $`1/2`$. The public tape is independent. Between the two noninteractive batches there is one paid broadcast at a predetermined time with no free schedule signals. For $`W=[T,-T,0]`$, $`T_{ij}=\mathbf1\{j\le i\}`$ on $`[m]\times[m]`$, put $`L=\lceil\log_2(2m+1)\rceil`$.

On the same replies one can output a cumulative distribution function $`\widehat F`$ and all signed answers $`D_i`$ such that
```math
 \begin{aligned}
 h&=O(L^{7/8}\log L)=o(\log m),\\[0pt]
 \sup_p\mathbb E_p\left[
    \|\widehat F-F\|_\infty^2+\max_i|D_i-(Wp)_i|^2
 \right]&=O(L^{-1/4}\log L).
 \end{aligned}
 \qquad (1)
```
Here $F$ is the true cumulative distribution function. The row may be chosen using all replies. In particular this supports arbitrary reuse of the estimated CDF. The earlier necessity of $`\Omega(L^{1/4})`$ public bits for vanishing fixed-row risk continues to hold by the order of maximum and expectation.

## What is uniform before sampling the second batch

Recall the parameters
```math
 w=\lceil L^{1/4}\rceil,\quad b=\lceil L/w\rceil,\quad
 \tau=L^{-1/8},\quad K=\lceil1/\tau\rceil,\quad
 r=\lceil 2\log_2 L\rceil .
```
A rank minus one is padded to $b$ digits of $w$ bits each. The pilot retains a prefix tree with $`M\le1+bK`$ nodes including the root. It broadcasts $`bK(1+r)`$ bits for presence flags and fingerprints. Each remaining user finds the first digit whose resulting prefix fails the fingerprint test. Its category is the preceding node and the failed digit, or the full word and a dummy digit if all match. In level group $`\ell=0,\ldots,w`$ the user reports a randomized one-hot vector for its node and the first $`\ell`$ bits of that digit. The $`w+1`$ groups have sizes of order $`n/(w+1)`$.

Condition on the pilot and the independent public fingerprint tables. With pilot failure probability $`\exp(-\Omega(L^{1/2}))`$, every first discarded prefix has mass at most $`3\tau`$ on success. The population mass $e$ of samples routed differently by fingerprints satisfies $`0\le e\le1`$ and $`\mathbb E[e\mid\text{pilot}]\le K2^{-r}`$ by [the first absent prefix bound (2)](j20-timing-threshold-broadcast.md#first-batch-and-paid-message).

Let $`Z_x`$ be the sum of selected debiased estimates at cut $x$ before clipping and let $`\mu_x`$ be its conditional mean. At a retained node strictly preceding the corresponding prefix of $x$, the decoder selects the whole node at level zero. It also includes the whole node at a full-word tie. At a proper prefix of $x$ it selects the local digits strictly below the next digit of $x$, using at most $w$ disjoint dyadic cells of positive levels. All other nodes are skipped.

For each $x$ the correctly routed contribution can disagree with the cut indicator only in the first discarded subtree on the path to $x$. Each of these subtrees is small on the **same** pilot event. Even on a misrouted sample, the disjoint selections count at most one. Thus
```math
 \max_x|\mu_x-F(x)|\le 3\tau+e
```
on pilot success. This bound pays for the total mass of fingerprint errors once. It needs no independence of the collision events across letters.

## Two collections of projections

The selected cells for every cut are deterministic under the conditioning. Let $`u(x)`$ be its longest retained prefix, allowing the root and the complete word. Split each selection into two disjoint parts.

1. Keep all level-zero whole cells and all positive-level comparisons at **strict ancestors** of $`u(x)`$. As $x$ increases the whole cells are nested. Each of the $M$ nodes enters at most once. Hence there are at most $`M+1`$ choices of that set. Every strict ancestor comparison is determined by the digits of $`u(x)`$. There are at most $`M(M+1)`$ resulting first selections, each with at most $`M+bw`$ cells.
2. Keep the local digit comparison at $`u(x)`$ if it is a proper prefix, otherwise the empty set. Knowing this node and the next digit suffices. There are at most $`1+M2^w`$ choices, each with at most $w$ cells.

The second count is much larger. Only that last local comparison incurs its logarithm.

For any fixed selection of $s$ cells, the centered sum has conditional subgaussian variance proxy at most $`C(w+1)s/n`$. To see this, take a group with $k$ selected coordinates. Given one user's true category, the $k$ independent debiased bit noises are centered with constant ranges, because the flip probability is $`1/(1+e^{1/4})`$. Their summed conditional moment generating function at $t$ is at most $`\exp(Ckt^2)`$ by Hoeffding's lemma. The conditional mean of the selected sum is a zero-one membership indicator. Centering this remaining variable costs another $`\exp(Ct^2)`$ for $`k\ge1`$, and an empty selection costs nothing. Average independent users in each group and multiply the bounds across the disjoint groups.

For $J$ variables with common subgaussian proxy $v$, a union bound followed by integration of $`\min(1,2J\exp(-z/(2v)))`$ over $`z\ge0`$ bounds the expected maximum square by $`C v\log(2J)`$. The variables may share replies. Apply this twice and use the squared triangle inequality. Conditional on any pilot and tables,
```math
 \mathbb E\max_x|Z_x-\mu_x|^2
 \le C\frac{w+1}{n}
 \left[(M+bw)\log(2M)+w(w+\log(2M))\right]
 =O(L^{-1/4}\log L).
 \qquad (2)
```
A single union bound pairing the larger variance with the larger logarithm would give a constant-order term.

Clip each estimate to the unit interval, replace it by the running maximum through that cut and set the final value to one. This gives a CDF. None of these steps increases the supremum error against a nondecreasing CDF with that endpoint. On success combine (2) with $`(3\tau+e)^2\le18\tau^2+2e`$ and integrate. On pilot failure the clipped loss is bounded by one. Finally $`D_i=\widehat F(i)+\widehat F(m)-\widehat F(m+i)`$ has squared error at most nine times the squared CDF supremum on each record. This proves (1).

## Comparison and verification

[Edmonds, Nikolov and Ullman v1, Corollary 4](https://arxiv.org/pdf/1911.08339v1#page=5) treat simultaneous thresholds without feedback. [Aamand et al., Theorem C.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=14) gives statistical medians with sequential instructions, with the grid implementation charged in [`fad7e52bb`](j20-synth-threshold-instructions.md). [AHEAD, Algorithm 1](https://arxiv.org/pdf/2110.07505v1#page=6) uses adaptive frequency partitions. Here the point is simultaneous error under the one-message bound. [Late entropy `00e946ca4`](j20-timing-late-entropy.md) illustrates that changing the order of maximum and expectation can change a price. For the present ordered queries the two counts in (2) suffice. Primary and local searches found no direct implication at the specified budget. Priority and independent review remain open.

[Python](j20-timing-simultaneous-cdf.py) calls the original cell selector on every cut of 84,453 trees across three small shapes, totaling 1,343,792 cuts, and another 32,768 cuts on thin trees. It checks that whole sets nest and that the stated keys determine both projections exactly. [Lean](j20-timing-simultaneous-cdf.lean) verifies whole-node monotonicity, the nested-family bound and the signed loss transfer at trust zero. The subgaussian argument, classification of comparisons and conditioning are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-simultaneous-cdf.py
p="$PWD/metrics/information-dec20b/j20-timing-simultaneous-cdf.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
