# Sublinear feedback at the optimal sample order for a private median

TIMING · `j20-timing-median-optimal-feedback` · 21 December 2026 UTC · start `f7eebe33f`. Before testing I knew the [Hilbert transform floor `e898c7426`](j20-timing-threshold-advice-floor.md), the [simultaneous CDF construction `a4096503f`](j20-timing-simultaneous-cdf.md) and the [paid median implementation `fad7e52bb`](j20-synth-threshold-instructions.md). I predicted that linear feedback might be necessary. **One smaller message suffices.** The expensive comparisons along a search path can be sampled when their individual probability masses are small. Independent validation identifies where this is safe.

## Experiment and result

Write $`L=\lceil\log_2 m\rceil`$. Users hold independent samples of an arbitrary law $p$ on $`[m]`$ with CDF $F$. Each sends one unrestricted private reply to the server, satisfying local privacy $`1/2`$ at every setting. Users know their identities, independent private coins, their own data, a free independent public tape and the public instructions so far. Only the server sees their replies. Charge all server bits with a worst-path cap $h$ and fixed slots, including framing. Scheduling and silence carry no information.

Return an integer $j$ with $`F(j-1)\le0.55`$ and $`F(j)\ge0.45`$ with probability at least $`2/3`$ for every law. For any fixed sufficiently large $C$ and at most $`CL`$ users, the minimum cost satisfies
```math
 \Omega_C(\sqrt L)\ \le\ h_{\rm opt}\ \le\ O(L^{23/24})=o(L).
 \qquad (1)
```
The lower bound allows serial public instructions. The upper bound uses two noninteractive batches separated by one message. It estimates the whole CDF to fixed accuracy. The sample order is necessary even with free instructions. On a uniformly random point mass the output must identify the letter with probability at least $`2/3`$. Each fresh reply provides at most $`1/2`$ nat of conditional mutual information by the likelihood ratio bound against the posterior mixture at any history. Fano's inequality gives $`\Omega(L)`$ users.

## First batch and validation

Pad the binary expansion of each rank minus one to $b$ digits of $w$ bits. In the analysis identify ranks with these ordered words. Set
```math
 w=\lceil L^{1/4}\rceil,\quad b=\lceil L/w\rceil,\quad
 \tau=1/1000,\quad K=1000,\quad
 \delta=L^{-1/12},\qquad q=L^{-1/24}.
```
Use five disjoint pools of order $`CL/5`$ users each with sizes fixed in advance. All big-O constants may depend on the fixed numerical thresholds. We work for sufficiently large $L$.

All histograms use the [one-hot randomized response of Duchi, Jordan and Wainwright, §5.2.2](https://arxiv.org/pdf/1302.3203v4#page=19), independently flipping each coordinate with probability $`1/(1+e^{1/4})`$. Distinct categories differ in two positions. Even the very long category lists below therefore respect privacy. As in [the simultaneous projection bound](j20-timing-simultaneous-cdf.md#two-collections-of-projections), summing $s$ specified debiased frequency estimates from a pool of $a$ users has centered subgaussian variance proxy $`O(s/a)`$. Conditional on the true category the selected bit noises are independent and bounded. The remaining conditional mean per user is an indicator. The proxy is multiplied by the square of any common rescaling.

The first batch comprises two pools. In each pool independently, divide users nearly equally among the $b$ depths. At depth $j$ report the histogram on **all** prefixes of length $j$. These channels are fixed before sampling.

* Use the first pool to retain a prefix tree, starting at the root. At each depth examine the children of retained parents only, retaining estimated masses above $`2\tau`$ with a hard cap of $K$ per level and fixed tie breaking. Each level uses fresh users, so the conditional probability of any inaccurate examined mass across the construction is bounded by
```math
 2 b K 2^w\exp(-c C L\tau^2/b)=o(1)
```
  for $C$ sufficiently large, where the tolerance is $\tau$. Indeed $`L/b\asymp w`$. On success the cap does not bind and every first discarded subtree has mass at most $`3\tau`$. There are at most $`M=1+bK`$ retained nodes including the root.
* An input ideally stops at the last retained node $u$ before its first discarded digit $a$, or at the full retained word with dummy digit zero. The stopping mass $`p_u`$ equals the prefix mass at $u$ minus the masses of its retained children. These stopping events partition the domain. Use the second pool to estimate these differences, with root prefix mass one known. Conditional on the first tree, all retained prefix estimates are accurate to $`\delta/(K+1)`$ except with probability at most
```math
 2M\exp(-c C L\delta^2/(b(K+1)^2))=o(1),
```
  since the exponent grows as a positive constant times $`L^{1/12}`$. Call a node heavy if its estimated stopping mass exceeds $`2\delta`$. On success each heavy node has $`p_u\gt\delta`$, so there are at most $`1/\delta`$ of them. Each light node has $`p_u\le3\delta`$.

The distinction uses **stopping mass**. A long chain can consist entirely of high-mass prefixes while most of those prefixes have negligible stopping mass.

## One public message

Independently sample each light internal node with probability $q$. We need only nodes with retained children, and can omit the others. Fix a cap $`J=\lceil 2q M\rceil`$ on the number selected. Conditional on the first batch the overflow probability is at most $`\exp(-c qM)=o(1)`$ by binomial domination. Analyze the independent indicators before applying this cap and count overflow separately as failure.

Use independent public uniform fingerprints of $`r=\lceil4\log_2 L\rceil`$ bits for prefixes at each depth. The root has its own known slot. Announce all retained prefixes by fingerprints with presence bits in $K$ slots per depth. Give each selected node a record containing its slot index and the sorted list of its retained children's **actual next digits**, with $K$ padded digit slots and presence flags. A selection record slot also has a presence flag. On overflow send a fixed padded failure string. Including one failure bit, this costs at most
```math
 1+bK(r+1)+J\big(1+\lceil\log_2 M\rceil+K(w+1)\big)
 =O(L^{23/24}).
 \qquad (2)
```
No selected-node positions are inferred by timing. The heavy list is needed only by the server. On a failure signal users send dummy replies in the scheduled slots.

All responding users in the second batch find the first absent prefix from these fingerprints and retain the preceding actual prefix $u$ and next digit $a$ as their category. Full matches use the dummy digit. Resolve duplicate slots deterministically. With probability at least $`1-bK^2 2^{-r}`$ the retained fingerprints within every depth are distinct. Then correctly routed users at a selected node know the corresponding digit list. As in [the fingerprint analysis, (2)](j20-timing-threshold-broadcast.md#first-batch-and-paid-message), the population mass $e$ of changed routes satisfies $`\mathbb E e\le K2^{-r}`$ because only a match at the first discarded prefix can change the route. Hence $`e/q=o(1)`$ in probability. All public randomness for these tests is fresh after the tree is chosen.

## The estimator

For a cut $x$ let $`v=v(x)`$ be its longest retained prefix. Use the remaining three independent pools as follows. Each user reports one category based on its computed stopping node, using full actual prefix labels in the private replies. The category universe includes unretained prefixes. The decoder selects only retained labels.

1. **Whole nodes.** Privately histogram $u$. Include the whole cell if $u$ precedes the corresponding prefix of $x$, or if it is the full word $x$.
2. **Heavy comparisons.** For each heavy proper prefix $u$ of $x$, count stopping mass at $u$ with $`a\lt x_{|u|+1}`$. Split this pool into $w$ groups. Group $\ell$ reports $u$ and the first $\ell$ bits of $a$ for $`1\le\ell\le w`$. Use at most $w$ disjoint dyadic cells per comparison as in [the fixed-cut protocol](j20-timing-threshold-broadcast.md#second-batch-and-one-cut).
3. **Sampled light comparisons.** For each selected light **strict ancestor** $u$ of $v$, count stopping mass there with digit strictly below the next digit of $x$, and divide by $q$. That cut digit belongs to the announced child list. Report $u$ and the number of listed digits at most $a$, using a dummy category outside selected nodes. The count is less than the one-based index of the cut digit exactly when $a$ lies below that digit. No comparison is made at a light terminal node $`u=v`$.

Add the three estimates. Each is computed from the same record for every cut. Here are the uniform error bounds.

**Ideal counts.** Under perfect routing, including the strict light comparisons without sampling gives an error bounded by $`3\tau+3\delta`$. In fact, comparing all proper prefixes would miss at most the first discarded subtree along $x$, of mass at most $`3\tau`$. Omitting the light terminal comparison can lose at most its entire stopping mass. Full retained ties are included by the whole-node rule.

**Sampling error.** For a fixed $v$ let $`a_u`$ be the ideal light contribution along each strict ancestor. All cuts sharing $v$ have the same such contributions. They satisfy
```math
 0\le a_u\le3\delta,\qquad \sum_u a_u\le1.
```
With independent selection indicators $`I_u`$, the centered error $`\sum_u(I_u/q-1)a_u`$ has variance at most $`3\delta/q`$ and individual summands bounded in magnitude by $`3\delta/q`$. Bernstein's inequality and a union bound over at most $M$ choices of $v$ give simultaneous error
```math
 O\left(\sqrt{(\delta/q)\log L}+(\delta/q)\log L\right)=o(1)
```
with probability tending to one. This is where a long path of small stopping masses is cheaper to describe. With distinct retained fingerprints a correctly routed datum uses the intended list. The contribution of one routed datum to a cut is between zero and $`1/q`$, because the three stopping rules are mutually exclusive. Changed routes therefore alter conditional means by at most $`e/q`$ uniformly.

**Private estimation error.** Condition on the first batch, selections and fingerprints, leaving fresh reports independent. Bound the deviations from the actual conditional means.

* The whole-node selections are nested, with at most $`M+1`$ choices, and use at most $M$ cells. The uniform deviation is $`O(\sqrt{M\log L/L})=o(1)`$ with high probability.
* For one heavy node and one digit the proxy is $`O(w^2/L)`$ since at most $w$ cells use groups of size of order $`L/w`$. A union bound over at most $`M2^w`$ node/digit pairs and summation over at most $`1/\delta`$ heavy nodes gives uniform deviation $`O(\delta^{-1}\sqrt{w^3/L})=o(1)`$ with high probability.
* There are at most $M$ light path selections, each using at most $`b(K+1)`$ cells before scaling. The uniform deviation is $`O(\sqrt{b(K+1)\log L/(Lq^2)})=o(1)`$ with high probability.

All probability bounds are uniform in the law. Consequently with probability $`1-o(1)`$ the maximum absolute CDF error is at most $`3\tau+o(1)\lt0.05`$. Set the end values at zero and $m$ to zero and one. Return the first index where the estimate reaches one half. The preceding estimate was below one half, giving both required inequalities even at jumps.

## Why very short serial feedback fails

Use [the inverse-distance pairs and moment estimate (2)–(3) at `e898c7426`](j20-timing-threshold-advice-floor.md) with $`D=m-1`$ positive letters and the remaining mass at letter $m$. At row $`i\gt\lceil D/2\rceil`$ the two CDF values at $i$ are $`H_{i-1}/H_D`$ and zero, where $H$ denotes harmonic numbers. The first tends uniformly to one and exceeds $`0.55`$ for large $m$. Thus every valid median under the first law lies at most at $i$, and under the second it must exceed $i$. Success probability $`2/3`$ requires total variation at least $`1/3`$ for each of these transcript pairs.

Freeze independent server and public coins. For each scheduled user, all possible settings are labeled by public prefixes of fixed length at most $h$. There are at most $`2^h`$ settings, since the schedule cannot convey a hidden selection. At the same reply history both hypotheses have the same instruction, and the fresh user has its original input law. The chain rule upper bounds each user's conditional divergence by its maximum over these settings. The [discrete Hilbert transform bound](https://arxiv.org/pdf/1709.07427v2#page=2) used in that note controls precisely the average over rows of this maximum by $`64(h+1)^2/H_D^2`$. Sum over at most $`CL`$ users, average coins, then restrict to the stated rows, losing at most a factor of three. Pinsker gives
```math
 2/9\le192 C L(h+1)^2/H_D^2 .
```
This proves the lower side of (1) under arbitrary serial public feedback. The powers remain separated.

## Comparison and checks

[Aamand et al., ICML 2025, Theorem C.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=14) achieve the statistical sample order by sequential noisy search. [SYNTH](j20-synth-threshold-instructions.md) prices its forwarded answers. [Their Theorem 1.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/aamand25a/aamand25a.pdf#page=2) treats nonadaptive empirical medians. [Du et al., AHEAD, Algorithm 1](https://arxiv.org/pdf/2110.07505v1#page=6) split previously selected intervals by their masses. The new operation compared with our earlier construction is validating stopping masses and sampling the light **comparisons** with one padded instruction, while keeping the local privacy of all channels. No matching prior feedback budget was located. Independent verification and priority remain open.

[Python](j20-timing-median-optimal-feedback.py) checks 3,200 cuts, 500 path masks including 57 paths with nonzero sampled contributions, and 983 pairs of median tests. [Lean](j20-timing-median-optimal-feedback.lean) verifies the validation split, exact Bernoulli moments, variance summation and median crossing at trust zero. The concentration, implementation, asymptotics and serial lower transfer are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-median-optimal-feedback.py
p="$PWD/metrics/information-dec20b/j20-timing-median-optimal-feedback.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
