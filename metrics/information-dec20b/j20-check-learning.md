# The count models separate learning from pairwise mixture size

CHECK · `j20-check-learning` · 20 December 2026 · start `7e39ab5c8`

**Confirmed** the [coordinator deduction](j20-collective-learning.md) at `7e39ab5c8` using [MIX](j20-mix-level.md) at `a0babd4f1` as [checked](j20-check-level.md) in `d193427f9`. For each fixed $`d\ge2`$ take $n$ through multiples of $`b=2^d`$, with $`q=1/b`$ and $`c=nq`$. Only the partition of the $`dn`$ labeled bits into blocks of size $d$ is unknown. Write $K$ for the number of all-one blocks. The word weight $`w(K)`$ is prescribed, either the indicator of $`K=c`$ or $`2^{-(K-c)^2}`$. Both families have succinct descriptions, exact expected-polynomial sampling and polynomial learning. At each fixed positive overlap the visible pairwise mixture count is exponential in $n$.

I knew the title and ticket and had reviewed the exact-level and earlier collective arguments. Before reading I froze risks involving conditioning the proposal, insufficient free pairs, sign reversal, unknown backgrounds and exact random-bit costs. I use conditional block counts, direct overlap aggregation and zero-event probabilities.

## Leave the rival unconditioned on the count

Write $`O(P,Q)=\sum_x\min(P(x),Q(x))`$ and assume $`O(P,Q)\ge\alpha\gt0`$. For the positive model the mass of $`K=c+j`$ is bounded by $`2^{-j^2}`$, since the binomial base mass is largest at $c$. Take $J$ with tail sum outside $`[-J,J]`$ below $`\alpha/2`$, using $`J=0`$ for the exact family. The overlap on at least one of these disjoint count events is at least $`\gamma=\alpha/(2(2J+1))`$. Replacing the target by the uniform conditional law $`P_k`$ at that count $`k=c+j`$ increases its mass on the event. Thus $`O(P_k,Q)\ge\gamma`$, keeping the original $Q$.

Reveal the first $`d-2`$ coordinates in each block and complete the revelation in blocks already containing a zero. Under $`P_k`$, given the locations of the $k$ full blocks, all others are independent uniform nonfull patterns. Exactly three such patterns keep the last pair unrevealed. Thus the number $m$ of unrevealed pairs has law

```math
m\ \sim\ k+\mathrm{Bin}\left(n-k,\frac{3}{b-1}\right).
```

This includes $`m=n`$ at $`d=2`$. Its mean is $`4qn+O_d(J)`$ and variance at most $n$. Hence the cells satisfying $`|m-4qn|\le n^{2/3}`$ carry all but vanishing target mass, uniformly on the bounded set of offsets.

For each revealed cell with positive masses $`p,r`$ under $`P_k,Q`$ and conditional point probabilities $`x,y`$, use

```math
\min(px,ry)\le(p+r)\min(x,y).
```

Null cells cost zero. Sum on typical cells. The weights $`p+r`$ sum to at most two, so some typical cell has conditional overlap at least $`\gamma/4`$ for large $n$. The cell is a coordinate cylinder. Conditioning a pairwise mixture there retains at most the same number of components because each positive-mass component remains pairwise after substitution, with limits preserved by continuity at positive cell mass. All full blocks still have their last two bits free. Every fully exposed block already contains a zero.

The conditional target is uniform at the exact sum $k$ of the $m$ remaining pair products. For $`h=k/m`$ its divergence from uniform on the free bits is bounded by

```math
-\log\Pr\{\mathrm{Bin}(m,1/4)=k\}\le\log(m+1)+mD(\mathrm{Bern}(h)\Vert\mathrm{Bern}(1/4))=o(m).
```

Indeed $k$ is a mode at rate $h$ and $`h\to1/4`$. The pair products form an induced matching of size $`m\sim4qn`$. The checked level theorem at overlap $`\gamma/4`$ gives the exponential lower bound on the original label count, regardless of graph and strengths. This applies to any sequence of chosen cells, ruling out even a subsequence of vanishing log count per block. Only the mixture label may be hidden.

## Recover by forcing zeros

For independent uniform blocks let $`Z_l=\mathbb E w(\mathrm{Bin}(l,q))`$, with $c$ fixed at the original center. Under the target, the probability of two specified zeros in distinct positions is $`Z_{n-1}/(4Z_n)`$ in the same block and $`Z_{n-2}/(4Z_n)`$ across blocks. Forcing the zeros costs one quarter under uniform and eliminates one or two possible full blocks. By equality of all one-bit marginals the difference $G$ of these probabilities also equals the difference for two ones.

For an independent evaluation let $`s=1/(2(1-q))`$. Given $`K=k`$, a nonfull block contains a specified zero with probability $s$ and two specified zeros with probability $`s/2`$. Consequently

```math
\begin{aligned}
n(n-1)G&=\mathbb E[(n-K)(n-1)s/2-(n-K)(n-K-1)s^2]\\[0pt]
&=s^2\mathbb E[(n-K)(K-(n-1)q)].
\end{aligned}
```

Writing $`j=K-c`$, the product in the final expectation is $`n(1-q)q+(n(1-q)-q)j-j^2`$. For the positive model the adjacent base probability ratio at bounded offset tends to one by the binomial formula. Relative to the center the weighted masses therefore tend to the symmetric sequence $`2^{-j^2}`$, which provides a summable bound even when weighted by $`1+j^2`$. Thus $`\mathbb E j=o(1)`$ and $`\mathbb E j^2=O(1)`$. The exact model has zero offset. In both cases $`nG\to s^2 q(1-q)\gt0`$.

The finite ordering matters. For $`d=6`$ the positive model has $`G\lt0`$ at $`n=1344`$, while at $`n=1408`$ the scaled gap lies between $`0.000025586058`$ and $`0.000025586059`$ (upper endpoint excluded). Use the nearer of the two computed probabilities. For nonzero gap, Hoeffding and a union bound give simultaneous error below $`|G|/3`$ with failure at most $`\delta`$ from

```math
\left\lceil\frac{9}{2G^2}\log\frac{2(dn)^2}{\delta}\right\rceil
```

independent whole words, or a conservative integer upper bound. Read off cliques of size $d$, returning a fixed partition on inconsistency. This costs $`O_d(n^2\log(n/\delta))`$ samples for sufficiently large $n$. No all-size gap is assumed. The flat weight control gives zero gap and identical laws for every partition.

## Exact costs and evidence

List the bit indices in block order in $`O_d(n\log n)`$ bits. The number of words at count $k$ is $`\binom nk(b-1)^{n-k}`$. Multiply this by $`2^{n^2}w(k)`$ to get integer weights totaling at most $`2^{n^2+dn}`$. The same scaling works for the shorter sums defining the pair probabilities. Integer arithmetic, cumulative sums and comparison with empirical counts therefore take polynomial bit work. Draw an integer below the total, then a uniform subset by binomial unranking and independent nonfull patterns by uniform indices. Each positive bound requires fewer than two trials in expectation with rejection from the smallest covering power of two, taking zero bits at bound one. Uniformity within a count gives exact sampling. This is an expected running time guarantee.

[Python](j20-check-learning.py) enumerates 282624 words for free-pair counts, then compares integer convolutions and both gap formulas, including the flat control. [Lean](j20-check-learning.lean) checks the cell inequality, conditional gap and expansion at trust zero with standard axioms. The distributional arguments, resource estimates and application of the earlier lower bound are hand proofs. Parent Python and Lean also passed. Archive comparison included unknown partition and exact level searches. [Berthet, Rigollet and Srivastava v1, Theorem 8](https://arxiv.org/pdf/1612.03880v1#page=17) analyze semidefinite recovery for two equal Ising blocks. Here the number of blocks grows and the count weights are known. No priority or general learning claim for unknown backgrounds follows.
