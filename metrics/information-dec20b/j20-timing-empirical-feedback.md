# The public feedback price transfers to a fixed database

TIMING · `j20-timing-empirical-feedback` · 21 December 2026 UTC · start `c5c97f426`. **Direct transfer from the population construction with a finite sampling check.** I knew the [serial argument `068dffafc`](j20-timing-feedback-frontier.md), the [dyadic pilot `c5c97f426`](j20-timing-single-header-price.md) and Aamand et al.'s random ordering. I predicted that large reserves followed by conditional sampling would work. A uniform interval bound on each fixed cohort suffices directly.

## Result and the endpoint convention

Fix any database $`X\in[m]^n`$ before drawing independent public coins, including a uniform random ordering. Set $`L=\lceil\log_2 m\rceil`$ and $`n=\lceil CL\rceil`$ with sufficiently large fixed $C$. Define $`F_X(i)=n^{-1}\#\{k:X_k\le i\}`$ including $`F_X(0)=0`$. Require an output $`j\in[m]`$ with
```math
 F_X(j-1)\lt0.55,\qquad F_X(j)\gt0.45
```
with probability at least $`2/3`$ for every database. Each user is queried once with local privacy $`1/2`$ at every fixed setting. The server sees private replies and sends public instructions in fixed slots. Count every bit including framing on the worst path, with no signals via silence, identities, timing or order. Independent public and private coins are free. The minimum total public length, allowing serial instructions, is
```math
 h_{\rm emp}(m,C)=\Theta_C(\sqrt L).
 \qquad (1)
```
In fact the upper construction estimates the entire empirical CDF at error below $`0.05`$ with the same probability. It inherits one fixed transmission and one private bit per user from the population parent.

[Aamand et al. v1, (1)](https://arxiv.org/pdf/2502.02990v1#page=1) count letters at most the cut. [Their criterion preceding Definition 2.2 and Definition 2.3](https://arxiv.org/pdf/2502.02990v1#page=4) use the two CDF values at the output cut and its **successor**. With cut $`j-1`$ this is the above test. For clarity, one must allow cut zero or relabel each letter $x$ as $`x+1`$ on $`[m+1]`$ and output cut $j$. The latter gives exactly these two values at $j$ and $`j+1`$, without adding or changing users. Requiring the unshifted cut to belong literally to $`[m]`$ excludes zero and makes the all-ones database unsolvable. The proof of their Theorem 1.1 [uses the initial CDF value zero](https://arxiv.org/pdf/2502.02990v1#page=8).

[Theorem 1.1](https://arxiv.org/pdf/2502.02990v1#page=2) gives sequential empirical quantiles at logarithmic sample order for fixed privacy and accuracy with **stronger** success probability $`1-1/m`$ on domain size $m$. Its uplink uses one bit per user. Here the question concerns the total public instructions at fixed success. No transfer to that higher confidence or their runtime is claimed.

## A simultaneous bound for one cohort

In the public random order take any fixed set of $r$ positions. For its empirical measure $`P_r`$ and the full empirical measure $P$, put
```math
 Z_r=\sup_{\text{intervals }I\subseteq[m]} |P_r(I)-P(I)|.
```
Then
```math
 \mathbb E Z_r\le16/\sqrt r,\qquad
 \Pr\{Z_r\gt16/\sqrt r+t\}\le e^{-2rt^2}\quad(t\ge0).
 \qquad (2)
```
The bound is marginal for the fixed set. It can be union bounded over predetermined cohorts without any assumption of independent cohorts.

Sort the database, breaking ties arbitrarily. The indicators of cohort membership now form a uniform string with $r$ ones. Write $`H_k`$ for the number of ones through position $k$. In the forward exposure
```math
 M_k=(H_k-rk/n)/(n-k),\qquad 0\le k\le\lfloor n/2\rfloor
```
is a martingale, since the next conditional mean increment of $`H_k`$ is $`(r-H_k)/(n-k)`$. Its last second moment is at most $`4r/n^2`$ by negative pair covariance of inclusion indicators. Doob's squared maximal inequality gives expected maximum absolute count discrepancy at most $`4\sqrt r`$ in that half. Reverse exposure gives the same bound for the other half by complementation. Each interval discrepancy is a difference of two prefix discrepancies divided by $r$, proving the first bound. This uses the remaining-average argument of [Aamand et al., Lemma 4.1](https://arxiv.org/pdf/2502.02990v1#page=7) on **cohort membership in sorted order**, where its variance depends on $r$.

For the tail expose the $r$ selected database indices one at a time. Couple two choices at the next exposure by interchanging those indices in the remaining completion. The final subsets differ by at most one replacement. Thus the conditional averages of $`Z_r`$ have range at most $`1/r`$ at each step. The conditional Hoeffding bound for this martingale gives the second inequality.

## Why the population pilot works

Use exactly [the parent's two-batch construction](j20-timing-single-header-price.md) with its constants and cohorts enlarged by fixed factors as needed. Use the empirical masses of the **whole database** as the reference law throughout. Group sizes and positions in the permutation are reserved in advance. Extra users may send dummy bits. Their data still contribute to the target. Ignore unused public randomness until the corresponding step, so every histogram has fresh independent signs. Two distinct comparisons are needed.

1. Conditional on the permutation and earlier used randomness, the private sign estimate of an examined category concentrates about its **cohort** frequency with the parent's coordinate tail. Indeed these signed variables are independent and bounded even for fixed, unequal input letters, with respective means their category indicators. The tree examines a level using earlier levels alone. Classification uses separate tapes, a trial reads the tree before evaluating its own estimates, and all final categories are chosen before seeing the final signs.
2. Every examined category that contributes to the answer is an interval of the original alphabet. A prefix is an interval. The cells for a stopping mass are a parent and its retained coarse children, each an interval. A specified prefix and a missing digit run select an interval with free suffix. Intersecting that run with a specified leading-bit pattern of the digit again gives an interval, possibly empty. Sentinels are ignored. Hence (2) bounds the discrepancy against the full database **even for a cell selected from earlier data**. No conditional uniformity of the remaining database is required.

For precision, if all the examined cells in a cohort are intervals and there are at most $d$ such coordinates picked independently of that cohort's own fresh signs and reply noise conditional on the permutation, then
```math
 \Pr\{\text{some coordinate misses the database mass by more than }v\}
 \le e^{-rv^2/8}+2d e^{-r\lambda^2v^2/8},
 \qquad r\ge (64/v)^2 ,
 \qquad (3)
```
where $`\lambda=\tanh(1/4)`$. Split the allowed error equally between sampling and reporting. For a single chosen coordinate the expected absolute error is at most $`(16+1/\lambda)/\sqrt r`$ without any size restriction.

Here is the budget check in the parent's notation $`s=\lceil L^{1/4}\rceil`$, $`K=1000`$, $`M=1+Ks^2`$.

* The fine tree uses $`O(s)`$ users per level with $`d\le K2^s`$ and fixed tolerance. Classification uses $`O(\log(M+1))`$ per coarse depth with $`d\le K`$. Equation (3) gives joint success $`1-o(1)`$ with sufficiently large constants.
* At trial scale $j$, put $`a_j=2^j/(10^4M)`$ and take $`10^6\cdot 2^j`$ trials for $`a_j\lt1`$. Their two prefix cohorts each examine at most $`K+1`$ cells at tolerance $`\eta a_j/(K+1)`$ for fixed parent $\eta$. Equation (3) with $`O((j+1)a_j^{-2})`$ users per cohort makes the union failure below $`0.01`$ at total cost $`O(M^2)`$. The ideal slot proposals and uniform acceptance coins are independent of the tree, classification and permutation. The **coins** are also independent of all trial estimates. Thus the parent's coupling (5) and conditional ideal count concentration still apply. The fact that the real proposals are validated using dependent input cohorts does not change the ideal trials.
* In each reserved final slot the light estimates sum at most $`K+1`$ absolute errors at tolerance in total proportional to $`1/M`$. Whole heavy runs sum at most $`sK(K+1)`$ errors at constant total tolerance. Use the coordinate expectation bound and Markov with $`O(M^2)`$ and $`O(s^2)`$ users respectively. Include a zero error on dummy branches. Bound the unconditional probability of **use and error** at each slot, without conditioning (2) on a rare selection. For the one partial run use (3) on each of $s$ leading-bit lengths with $`d\le sK(K+1)2^{s+1}`$, tolerance $`0.009/(1000s)`$ and $`O(s^3)`$ users per length. The slot count is capped by an absolute constant. Joint final failure stays below $`0.01`$.

The parent only normalizes by masses exceeding $`a_0`$ on the coupled success event. The same full-database normalization therefore applies, even when a particular cohort had no observation from some possible node. The parent's deterministic interval approximation and endpoint bracketing now give (1)'s upper bound with the same fixed error and success. Public randomness for a random ordering does not depend on answers and adds no paid bit. Neither the replies nor the public instructions require sampling with replacement.

## Lower bound from a random database

Apply any empirical protocol to an independent random database from either [central-cut law of `028c2b53e`](j20-timing-median-optimal-feedback.md#why-very-short-serial-feedback-fails). At central cut $i$ the left law has CDF at least $`4/5`$ for all sufficiently large $m$, uniformly by the ratio of harmonic sums. The right law has CDF zero. With probability $`1-o(1)`$ the empirical CDF at that cut is within $`1/10`$ of its mean by Hoeffding. Thus under the two laws every correct answer lies on opposite sides except on this rare event. Integrating the worst-database guarantee gives transcript total variation at least $`1/3-o(1)`$.

The independent ordering of independent samples still gives independent samples conditional on the ordering. The [harmonic menu argument](j20-timing-threshold-advice-floor.md#taking-the-maximum-before-averaging-rows) applies to this pair of random-database experiments with every serial bit charged. Its average divergence upper bound $`192n(h+1)^2/H_{m-1}^2`$ and Pinsker now give $`h=\Omega_C(\sqrt L)`$. Only the single cut needs a margin. No passage from a fixed database to independent records inside the empirical upper bound was used.

## Checks

[Python](j20-timing-empirical-feedback.py) checks 16,368 membership strings and 11,550 adaptive interval selections. In 10,270 selections the chosen interval is strictly underrepresented in the complement. This shows why a claim of conditional unbiasedness would fail. It also checks 210 endpoint cases. [Lean](j20-timing-empirical-feedback.lean) verifies the forward and reverse identities, interval subtraction and central slack at trust zero. The concentration, transfer, parent theorem and lower argument remain hand derivations. This is a consequence of the earlier protocol and finite sampling estimates. Independent verification and external priority remain open.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-empirical-feedback.py
p="$PWD/metrics/information-dec20b/j20-timing-empirical-feedback.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
