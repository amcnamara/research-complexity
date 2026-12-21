# Square-root feedback is sufficient for a private median

TIMING · `j20-timing-feedback-frontier` · 21 December 2026 UTC · start `af2ebe653`. Before testing I knew [the earlier gap `028c2b53e`](j20-timing-median-optimal-feedback.md), [the harmonic obstruction `e898c7426`](j20-timing-threshold-advice-floor.md) and [the paid search implementation `fad7e52bb`](j20-synth-threshold-instructions.md). I predicted that sampling by validated mass would meet the lower bound. **The serial public feedback price is of order the square root of the log domain size.**

## Scope

Let $`L=\lceil\log_2 m\rceil`$. Fresh users each have one independent sample from the same unknown distribution $p$ on $`[m]`$, with cumulative distribution function $F$. Each gives one unrestricted reply privately to the server, satisfying local differential privacy $`1/2`$ at every setting. Users know their identities, independent private coins, their own data, the independent public tape and the public instructions so far. Charge the worst total number of instruction bits, including framing, with predetermined slots. Timing, silence, user selection and ordering carry no additional signals.

For any sufficiently large fixed $C$, use at most $`CL`$ users. Require the server to return $`j\in[m]`$ satisfying
```math
 F(j-1)\le0.55,\qquad F(j)\ge0.45
```
with probability at least $`2/3`$ for every law. The optimal feedback budget satisfies
```math
 h_{\mathrm{opt}}(m,C)=\Theta_C(\sqrt L).
 \qquad (1)
```

The lower side is [the serial lower bound in `028c2b53e`](j20-timing-median-optimal-feedback.md#why-very-short-serial-feedback-fails). Its inverse-distance pair at each central cut $i$ forces the two valid median sets onto opposite sides of $i$. The [discrete Hilbert transform moment estimate](j20-timing-threshold-advice-floor.md#taking-the-maximum-before-averaging-rows) bounds the row-averaged maximum divergence cost over at most $`2^h`$ possible settings per user. In the notation there, $`2/9\le192 CL(h+1)^2/H_{m-1}^2`$ where $H$ is the harmonic sum. This argument already permits arbitrary serial instructions. The same parent gives the sample order lower bound by point masses.

The matching construction estimates $F$ at **all** cuts to absolute error below $`0.05`$ with the required probability. Its constants are deliberately large and fixed. It uses several public transmissions and unrestricted private reply lengths. The proof makes no assertion about the minimum number of transmissions.

## A tree with at most order square-root many nodes

Take
```math
 w=\lceil\sqrt L\rceil,\quad b=\lceil L/w\rceil,\quad
 \tau=1/1000,\quad K=1000,\quad M=1+bK.
```
Write rank minus one as a padded word of $b$ digits of $w$ bits each. Use a separate fixed cohort of $`\lceil A w\rceil`$ users at each of the $b$ depths to estimate the histogram of **all** prefixes at that depth. Here and below a sufficiently large constant multiplier such as $A$ is chosen before the data. This takes $`O(L)`$ users and no public message.

For any finite histogram use [the one-hot randomized response of Duchi, Jordan and Wainwright, §5.2.2](https://arxiv.org/pdf/1302.3203v4#page=19). Flip each bit independently with probability $`1/(1+e^{1/4})`$. Two categories differ in at most two positions. Debiasing the average gives unbiased coordinate estimates with variance at most $`c/n_0`$ and tail at tolerance $t$ at most $`2\exp(-c' n_0t^2)`$ for a cohort of size $`n_0`$. The constants are dimension independent.

Retain the root. At each successive depth the server examines children of retained parents, keeping estimates above $`2\tau`$ with a deterministic cap of $K$ nodes per depth. Use fixed tie breaking. The examined list depends only on earlier levels. Except with probability at most
```math
 2 b K2^w\exp(-c' A w\tau^2)=o(1),
```
all examined estimates are accurate to $\tau$. Then the cap does not bind, and any first discarded prefix has mass at most $`3\tau`$.

For a word $y$ let $`U(y)`$ be its longest retained prefix, possibly the root or the full word. At an internal prefix this means the next digit leads to a discarded child. Write $`p_u=\Pr(U(Y)=u)`$. These events **partition** the population, including at nodes on one long nested path. There are at most $M$ of them.

## Learn the stopping masses with constant-size fingerprints

Set $`J=10^6`$ and $`\zeta=1/(1000J)`$. We first obtain a probability vector $r$ on retained nodes with
```math
 \mathrm{TV}(r,(p_u)_u)\le\zeta .
 \qquad (2)
```

Use a fresh public uniform random function at each depth from prefixes to $R$ bits. The server sends all retained fingerprints, padded to $K$ slots per depth with one presence bit per slot. The length is $`bK(R+1)`$. Choose $R$ an absolute constant satisfying $`K2^{-R}\le\zeta/400`$.

A validation user takes the longest consecutive run of matching prefixes from the root and reports a private histogram category equal to the **actual prefix of its datum** at that depth. Allow all prefix labels in the reply, including unretained ones. Retained prefixes always match. If the first discarded prefix falsely matches, the user's reported category before privatization is strictly below it, or that prefix itself. It cannot be a retained node, by closure under taking prefixes. Collisions between retained nodes do not matter because no slot identity is used.

Let $e$ be the population probability of such an erasure for the realized tables. Averaging over tables at fixed tree and datum, a false match at the first discarded prefix has probability at most $`K2^{-R}`$. Thus $`\Pr(e\gt\zeta/2)\le1/200`$. The vector of category masses restricted to retained labels differs from $`(p_u)_u`$ in absolute-sum norm by exactly $e$.

Use $`\lceil B M^2\rceil`$ independent validation users. Conditional on the tree and the tables, the expected absolute-sum estimation error on the retained coordinates is at most $`\sqrt{c/B}`$. Choose $B$ so the probability this exceeds $`\zeta/2`$ is at most $`1/200`$. Project the retained estimates to a nearest probability vector in absolute-sum norm, using fixed tie breaking. The true vector is feasible. By the triangle inequality (2) holds except with probability at most $`1/100`$. Both $R$ and $B$ are independent of $m$. In particular a uniform coordinate guarantee of order $`1/M`$ was unnecessary.

## A mixture approximating the CDF

Work on pilot and validation success. Call a node heavy when $`r_u\ge1/100`$. A heavy node has $`p_u\ge1/200`$. A light node has $`p_u\le1/100+\zeta`$.

For each retained $u$ consider the conditional law of a word given $`U=u`$. Define a simpler ordered law with CDF $`G_u`$ by moving its mass as follows.

* At a full word keep its rank.
* At a heavy internal node group by the next digit. Move each group's mass to the first rank in that digit interval.
* At a light internal node group the missing child digits into maximal consecutive intervals separated by retained children. There are at most $`K+1`$ such gaps. Move each group's mass to the first rank of its gap.

Empty groups carry no mass. Unused padded ranks can be clamped to $m$. Assign any probability law on $`[m]`$ if $`p_u=0`$.

For any cut $x$, a moved word crossing that cut must have stopped at $`U(x)`$. Indeed the whole interval of the move lies among discarded children of one node. Every rank it contains has that same stopping node. If this node is light the error is at most its stopping mass. If heavy, only the single digit interval containing the cut can contribute and has mass at most $`3\tau`$. This gives, uniformly in $x$,
```math
 \left|F(x)-\sum_u r_u G_u(x)\right|
 \le \max(1/100+\zeta,3\tau)+\zeta .
 \qquad (3)
```
The final $\zeta$ uses (2) on functions valued in the unit interval.

Draw $J$ nodes independently with replacement according to $r$, with fresh server coins, and denote them by $`U_1,\ldots,U_J`$. With failure probability at most $`2J\zeta=0.002`$, all sampled nodes have $`p_u\ge\zeta/M`$. Indeed nodes below that mass have total true weight at most $\zeta$, hence sampling weight at most $`2\zeta`$.

Also, writing $`G=\sum_u r_u G_u`$, except with probability at most $`804\exp(-2J/200^2)\lt0.001`$,
```math
 \max_x\left|J^{-1}\sum_{s=1}^J G_{U_s}(x)-G(x)\right|\le 1/100 .
 \qquad (4)
```
Group the cuts by $`\lfloor200G(x)\rfloor`$. For analysis take the least and greatest cut of each nonempty group, at most 402 cuts determined before the draws. Hoeffding gives error at most $`1/200`$ on them. Both CDFs are monotone and the population mixture changes by at most $`1/200`$ within each group. The server need not know these groups. The two failure bounds are combined by a union bound, without conditioning the draws to avoid small nodes.

## Estimate one sampled conditional law

Use independent fresh user pools for each of the $J$ slots, including repeated nodes. Full words require no estimation. At a sampled internal node $u$ announce its depth, whether heavy, its fingerprint under a **new independent function** for this slot, and the actual digits of its retained children, padded to $K$ slots with presence flags. The server knows $u$ itself. The user only needs to recognize its prefix and determine where its next digit falls.

For a light node set $`a=\zeta/M`$, and for a heavy node $`a=1/200`$. In both cases $`p_u\ge a`$ on the good events. A fresh user maps its word to an ordered bin if the prefix at this depth matches and the next digit is outside the retained list. For a light node use the ordered gaps, for a heavy node the digits. Send all nonqualifying values to a separate largest sentinel. This is local preprocessing before the private channel. The server can assign the sampled node's representative rank to each bin using its own knowledge of $u$.

Use $`R'=\lceil\log_2(10^6 J M/\zeta)\rceil`$ fingerprint bits. Only a word with a wrong prefix can be falsely included, and the expected population mass of these errors is at most $`2^{-R'}`$. By Markov and a union bound over $J$ slots this mass is at most $`a/1000`$ in each except with probability at most $`0.001`$. Consequently every cumulative bin probability before the sentinel differs from the corresponding true **unnormalized** probability by at most $`a/1000`$. This includes the total bin mass.

We need private estimates of these cumulative probabilities to a further $`a/1000`$ accuracy per slot, with failure probability at most $`1/(100J)`$.

1. **Light node.** There are at most $`K+1`$ bins. Split a fixed $`O(M^2)`$ users among their cumulative comparisons. Each privately reports the comparison bit by randomized response at privacy $`1/2`$. A constant multiple of $`a^{-2}\log(200J(K+1))`$ users per comparison suffices by Hoeffding. Use padding for unused comparisons.
2. **Heavy node.** The ordered alphabet including sentinel has at most $`2^w+1`$ letters. Here $`a/1000`$ is constant. Apply [the fixed-slot statistical quantile grid](j20-synth-threshold-instructions.md) with a constant mesh count $k$ such that $`5/(4k)\le a/1000`$. It gives simultaneous CDF error at most this tolerance using $`O(w)`$ users and $`O(w)`$ paid feedback bits for sufficiently large $w$. In detail, [Aamand et al., Theorem C.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=14) use private threshold comparisons of fresh samples. [Gretta and Price v1, Theorem 1.1](https://arxiv.org/pdf/2311.00840v1#page=4) provides the hard query cap for the monotone noisy search. Pad each grid level to a median with endpoint letters as in the linked implementation. Relay every private reply bit in the fixed slots so later users can reconstruct the next threshold from public coins. At failure level inverse square in the padded alphabet per search, the union over the fixed grid is below $`1/(100J)`$ for large $w$. This step uses the mass lower bound for a heavy node. A conditional sample oracle is never assumed.

For each bin prefix let $x$ be the true subprobability, $p_u$ its node's true total and $y,z$ the corresponding estimates of prefix and total. We have $`0\le x\le p_u`$ and
```math
 |y-x|,\ |z-p_u|\le a/500\le p_u/500 .
```
Then $`z\gt0`$ and $`|y/z-x/p_u|\le1/200`$. Use a fixed fallback for a nonpositive denominator. Clip and take running maxima, setting the last value to one. This cannot increase the supremum error against a CDF. Moving the estimated bin probabilities to their ordered representatives gives an estimate of $`G_u`$ to $`1/200`$ uniformly. This includes cases with gaps containing no observed word.

## Total error and all slots

Average the $J$ estimated CDFs. By (3), (4) and conditional estimation, the supremum error on success is at most
```math
 \max(1/100+\zeta,3\tau)+\zeta+1/100+1/200\lt0.05.
```
The failure probability is at most $`o(1)+0.01+0.002+0.001+0.001+0.01\lt1/3`$ for large $m$. Return the first rank at which the estimate reaches one half. The estimates there and immediately before it certify the required inequalities even with atoms.

Reserve the pilot and validation pools and both local pools for every sampled slot. Announce full-word or dummy branches with fixed flags, run padding replies and public bits wherever a pool or search is unused, and charge the reserved maximum. For each sampled slot the depth, flags, new tag and list cost $`O(\log(b+1)+R'+K(w+1))`$ bits, in addition to the $`O(w)`$ serial bits reserved for its search. There are no per-user private instructions. Thus
```math
 \begin{aligned}
 n&=O(bw+M^2+J(M^2+w))=O(L),\\[0pt]
 h&=O(bK(R+1)+J(\log(b+1)+R'+K(w+1)+w))=O(\sqrt L).
 \end{aligned}
```
The first fingerprints have **constant** length even as $m$ grows. The more precise tags and the full child lists are used in only a constant number of slots. These two facts avoid a logarithmic loss in (1).

## Scope of the comparison

The [noisy search converses, Gretta and Price, Theorems 1.2 and 1.4](https://arxiv.org/pdf/2311.00840v1#page=4) price coin queries. [Aamand et al., Theorems 1.1–1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) compare adaptive and nonadaptive empirical median protocols. Neither comparison directly prices the intermediate public instruction budget here. Relative to [the earlier construction](j20-timing-median-optimal-feedback.md), the key changes are controlling total stopping mass error instead of simultaneous coordinate precision and sampling a constant number of conditional CDFs, with finer local search only where necessary. No matching prior feedback theorem was located. Priority and independent review remain open.

[Python](j20-timing-feedback-frontier.py) checks 6,688 cuts and 112,632 changes in individual threshold indicators, 92 validation tables with ambiguous retained labels and 7,179 erasures, plus 40,240 bracketing checks. [Lean](j20-timing-feedback-frontier.lean) checks the rare-set transfer, one-node discrepancy, endpoint bracketing and normalization at trust zero. Concentration, protocol implementation, the cited search transfer and the full theorem are hand arguments.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-feedback-frontier.py
p="$PWD/metrics/information-dec20b/j20-timing-feedback-frontier.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
