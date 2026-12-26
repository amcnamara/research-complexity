# One bounded purification against mixtures of arbitrary trees

RANK · `cr-width` · 26 December 2026 UTC · Candidate hand deduction using the earlier checked rotation block. The tree extension and scheduling argument await independent review. Priority is open.

## Claim on one source

There is one consistent binary process with **constant real local purification width** in the supplied order. For its first $N$ bits let $`M_\delta(N,W)`$ be the least number of scalar complex squared moduli of width at most $W$ giving whole-word TV at most $`\delta`$. Normalize their sum globally. Each term can choose its own subcubic tree, leaf order and entries independently of all other terms, with arbitrary phases and precision. Use labelled bit leaves, no discarded indices on the target side, no topology changes in response to observed bits. For absolute positive constants $c,C$ and $`0\le\delta\lt1`$,

```math
 cN\exp\!\big(-C\log^6(2W)\big)-C+2\log(1-\delta)
 \ \le\ \log M_\delta(N,W)
 \ \le\ \log M_0(N,W)
 \ \le\ CN\exp\!\big(-c\log^{6/7}(2W)\big).
 \qquad (1)
```

Logs without subscripts are natural. These are representation costs. The two rates in $W$ are far apart. Their common consequences include the following.

* With fixed $W$, even fixed error below one requires exponentially many terms. Along any $`W(N)\to\infty`$, subexponentially many terms suffice even exactly. Conversely a bounded subsequence of widths precludes a subexponential term budget at fixed error.
* For each fixed $`0\lt\eta\lt1`$, a budget $`M\le\exp(N^{1-\eta})`$ requires $`W\ge\exp(\Omega_\eta((\log N)^{1/6}))`$ at any fixed error below one. Choose a sufficiently small coefficient in the exponent of the contrary width bound so the first term in (1) dominates $`N^{1-\eta/2}`$. For polylogarithmic $W$ the required log count is $`N^{1-o(1)}`$. The same lower bound on widths holds for every smaller list budget.
* This source is strictly richer than a uniformly bounded nonnegative train or even uniformly bounded nonnegative ranks at the supplied cuts. Either such bound gives a **single** polylogarithmic-width real amplitude at fixed positive error by [the cut construction](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md) at `e57e3ff8140217cbf5dd6c3bd9c2451c9abe0305`. In particular the checked [two-state compiler](../../../../../../../../metrics/information-dec20b/j20-check-compile.md) at `7fbf968abb31f7498260d9241f6df7fcc66a9c5c` has width $`O(\log^2 N)`$ in the supplied order for explicit rational input and fixed tolerance. The present source uses coherent paths with locally discarded bits and a public nonstationary schedule. This leaves the exact monotone circuit question open.

## The imported analytic input

Use [the rotation block, equations (2)–(15)](../../../../../../../../metrics/information-dec20b/j20-rank-fixed-puri.md) at `a4489ee5042ca5b3663dfa14db6a0461db615451` and [its independent check](../../../../../../../../metrics/information-dec20b/j20-check-fixed-puri.md) at `49fb898233485da96026e5bcfed2776b8775a971`. Write

```math
 t=100001,\qquad b=10^7 k(tk+2)k^4,\quad
 d=2^{k-2},\quad \epsilon=2^{-b},\quad \ell=36b .
```

For sufficiently large integers $k$, this is a normalized binary law $`P_{\rm rot}`$ of real purification width 72 with binary discarded flags. Each of $k$ layers has one probe rotation $G$ and an ordered list $`g_{t-1},\ldots,g_0`$, with $`\ell`$ bits per rotation. In the cited midpoint coordinates set $`z=\Pi G^\top g_{t-1}\cdots g_0 e_1`$, projecting away the first of nine coordinates. The density against uniform bits is proportional to

```math
 \sum_{\omega\in\{0,1\}^k}
 \left(\sum_{i_1,\ldots,i_{k-1}\in\{0,1\}}
       \prod_{a=1}^k z_{a,i_{a-1},i_a,\omega_a}\right)^2,
 \qquad i_0=i_k=0 .
```

Here the eight coordinates in layer $a$ have three binary indices. The proof input concerns a normalized law $`\|f(x)\|_2^2`$ with complex output dimension at most $d$. In every layer and for each $`0\le j\lt t`$, vary the bits of the segment $`g_j,\ldots,g_0`$. Suppose the resulting functions of **all** complementary bits and the output coordinate span dimension at most $`d^2`$. Then its TV from $`P_{\rm rot}`$ exceeds $`\epsilon`$.

This is the span form used in [the permutation reduction](../../../../../../../../metrics/information-dec20b/j20-rank-free-order.md) at `af7a355fdb9df96b1768d8c888aeb153a3e94a9b` and [checked there](../../../../../../../../metrics/information-dec20b/j20-check-free-order.md) at `7df678544604025dcfa2670b9ef3e3c380dc0e4d`. The only input from train contiguity in the analytic proof is the span bound immediately after (6). Basis functions at one segment can be restricted at the next labelled rotation because the segments are nested. The determinant bases include the output index, and (7)–(15) act on those functions and their coordinates. The last cross Gram contradiction uses the output dimension. No global flattening of the candidate tree to a train is assumed here. The analytic estimate is an inherited hand proof, with its existing checks. Its sufficiently-large threshold is also inherited.

## Visible controls and a split test

Retain one complete copy from the permutation construction. In notation avoiding the term count $M$, take

```math
 H=2k,\qquad R=Ht^2,\qquad m=2H(4k+1)R^2,\qquad
 S=k(t+1),\qquad s_k=2+Hm(\ell+1).
```

The $H$ groups in chronological order alternate probe and list. Each has $m$ slots consisting of one visible selection bit and $`\ell`$ payload bits. Two additional initial bits choose among three equiprobable branches. Controls consist of these initial bits and all selection bits.

* In the signal branch choose uniformly without replacement one slot per probe group and $t$ per list group, independently across groups. Mark them by ones and use $`P_{\rm rot}`$ on those $S$ slots in original order. Every other payload bit is zero.
* In the two check branches use all-zero selections. Number payload bits consecutively ignoring controls. For starting positions of the chosen parity duplicate an independent fair bit on each adjacent pair, with unpaired bits zero.

This exact law has constant real purification width. In the signal branch retain the width-72 rotation cores, the count up to $t$ within the group and whether the current slot is selected. On a skipped payload require zero and use the identity, with a fixed flag. Enforce the required final count $j$ per group and multiply by $`\binom mj^{-1/2}`$. Each visible mask has a unique count history. The check branches carry at most one unmatched bit across controls. The initial branch selector gates a direct sum with factor $`1/\sqrt3`$. Thus $`144(t+1)+8`$ suffices, independently of $k$. For fixed flags the internal paths are summed coherently. The resulting squared amplitudes are summed over the local flags, with no uncharged persistent memory.

Every nontrivial split crosses an original payload adjacency. At least one check puts a fair copied pair across that split. Its normalized root matrix contributes squared operator norm $`1/2`$ and the other independent factors contribute at most one. Averaging over controls gives at most $`5/6`$, the first hypothesis of [amplification (1)](amplification.md) with $`\alpha=\log(6/5)`$.

## Why a rooted competitor loses

Assume $`W^t\le d`$. Fix a rooted binary payload tree with its output represented by an extra leaf. All choices of candidate entries after controls are allowed. We prove the second hypothesis of [amplification](amplification.md) with $`\beta=\epsilon^2/6`$.

**High congestion.** If a payload split at an edge crosses more than $4k$ original adjacencies, one check has more than $2k$ independent copied pairs across this edge. Put the output index on its own side of the edge and use the opposite side as row index. The vector version of [the rank inequality (3)](amplification.md) gives squared affinity at most $`W2^{-2k}\le 1/2`$. This branch has probability one third, so the mean squared affinity is at most $`1-1/6`$.

**Low congestion.** Otherwise mark the minimal hull of the payload of each slot. Each edge belongs to at most $4k$ hulls, since a split slot supplies its own crossed internal adjacency. Each internal vertex belongs to at most $6k$ hulls by degree three and two incident edges per hull. A leaf belongs to at most one. We need a simultaneous event concerning the random signal mask.

1. There are at most $`6kHm`$ intersecting hull pairs. Root the tree and charge each intersection to the deeper of the two tops, breaking ties consistently. Its other member contains that vertex. Any prescribed pair is selected with probability at most $`(t/m)^2`$ by sampling without replacement. Thus the chance of any meeting is at most $`6kHt^2/m`$.
2. Even disjoint hulls can have many exits to the other selected hulls. Include the output leaf as a destination. Temporarily order the sampled slots within each group uniformly. Expose all but one of the $S$ draws. Mark one fixed representative leaf of each exposed slot and the output leaf. Their minimal connecting subtree has at most $`S-2`$ branch vertices of degree three by the tree degree sum. If the unexposed hull is disjoint from all exposed hulls but has **three or more** exits leading to them or to the output, it contains one of these branch vertices. Indeed each outside hull lies in one component after deleting the unexposed hull, so replacing it by its representative preserves every occupied direction. Paths from three distinct such directions meet inside the unexposed hull. The remaining draw is uniform on at least $`m-t+1`$ slots. The vertex load and a union over the $S$ possible unexposed draws bound this failure probability by $`6kS^2/(m-t+1)`$. No conditioning on successful disjointness is used.

Thus the probability that selected hulls meet or some disjoint selection has a hull with too many exits is at most

```math
 \frac{6kHt^2}{m}+\frac{6kS^2}{m-t+1}=O_t(k^{-1}) .
 \qquad (2)
```

For large $k$ at least half the masks pass. On a passing mask additionally pin all unselected payload bits to zero. This is a sure target event in the signal branch, so (2) of the amplification proof handles even zero proposal mass. No selected rotation bit has been fixed. Every selected slot has at most two edges leading to other unfixed slots or the output. For any segment of $u$ slots, cut all these exits for those slots, ignoring pinned branches. There are at most $2u$ cuts. Expanding their indices bounds the span on complementary inputs and the output by $`W^{2u}\le W^{2t}\le d^2`$. Extra components containing no live leaves give only scalars. Shared exits can be cut once. The output dimension is at most $`W\le d`$. This holds on **one amplitude** at all nested segments simultaneously, whatever the internal leaf order of each slot.

The imported assertion now gives TV greater than $`\epsilon`$. By Cauchy–Schwarz on the difference and sum of probability roots, squared affinity is at most $`1-\epsilon^2`$. The signal branch with a passing mask has probability at least one sixth. The mean squared affinity is therefore at most $`1-\epsilon^2/6\le e^{-\beta}`$. Both tests use a fixed topology and are uniform over the entries, as required.

## All widths and all horizons on the same process

Concatenate independent blocks indexed by $`i\ge1`$. If $`v_2(i)=k^6`$ for an integer $`k\ge2`$, use the copy at scale $k$ above. Here $`v_2`$ is the exponent of two dividing the index. Use one independent fair bit at every other index. In case of a zero rotation normalizer at an initial scale use $`s_k`$ fair bits there. Positivity holds at all sufficiently large scales by the cited input. Copies join by scalar boundaries. In an incomplete final copy trace the unobserved suffix and its discarded indices. The resulting positive semidefinite form on the last bond factors with at most the constant bond dimension many rows. Include this additional row index as a local final flag, as in [the unfinished-block check](../../../../../../../../metrics/information-dec20b/j20-supervisor-prefix.md) at `d27f426d35af5163930612aee2e0b325535e9bec`. Thus the laws are consistent and both source bond and local flag dimensions are bounded. Terminal cores can depend on the horizon.

Since $`s_k=O_t(k^{11})`$, the first $J$ blocks occupy at most $`AJ`$ bits for the finite constant

```math
 A=1+\sum_{k\ge2} s_k 2^{-k^6}.
```

Indeed at most $`J2^{-k^6}`$ indices are divisible by $`2^{k^6}`$. Take $`J=\lfloor N/A\rfloor`$. By subtracting consecutive divisibility counts, at least $`J2^{-k^6-1}-1`$ complete copies of scale $k$ are available. Choose

```math
 k=\max\{k_0,\,2+\lceil t\log_2 W\rceil\},
```

where $`k_0`$ is a fixed sufficiently large threshold for the previous tests. For this width use just those complete copies. All other sites, including the partial copy, are an independent remainder. Equation (1) of [amplification](amplification.md) gives

```math
 \begin{aligned}
 \log M_\delta(N,W)
 &\ge (J2^{-k^6-1}-1)\gamma+2\log(1-\delta),\\[0pt]
 \gamma&=\min\left\{\frac{\log(6/5)}4,
 \frac{2^{-2b}}{6\max\{1,8\log W/\log(6/5)\}}\right\}.
 \end{aligned}
 \qquad (3)
```

Here $`b=O_t(k^6)`$, $`k=O_t(\log(2W))`$ with the inherited fixed threshold, and $`\gamma\le1`$. Absorbing floors into the additive constant proves the lower half of (1). There is no accumulation of a target approximation in (3). The small **excluded** block error is squared once and used as an affinity loss per retained copy.

## An exact upper bound with the same schedule

A single nonnegative scalar **amplitude** suffices for each copy of scale $k$ with width $`2^{O_t(k^7)}`$, also for any prefix of it. To see this, process the visible controls deterministically. Retain the branch, partial header, current count and slot bit. Check the required quotas, forbidden inputs and inactive zeros as they occur. In a check branch retain the unmatched bit and verify its partner. The location clock specifies the number of independent fair draws so far. In the signal branch store in order only the selected payload bits read so far, at most $`S\ell=O_t(k^7)`$. At the terminal position of the requested prefix assign the square root of its mass. This is well defined on these states. Valid earlier masks have equal probability, the number of possible completions of the mask depends only on the clock and current selection state, and the remaining rotation probability is the corresponding marginal on the stored ordered bits. Invalid histories return zero. For a partial header simply use its marginal. A deterministic transition table with this readout is a scalar train because every visible input follows just one state sequence. The width estimate counts the tape, length and all live control states. The tables need no efficient construction for this representation bound.

Use this train whenever $`D k^7\le\log W`$, with $D$ a sufficiently large fixed constant. Fair fillers have scalar width one. For all remaining copies expand the law into point masses, each a width-one square after absorbing its weight. Concatenate choices with scalar resets in chronological order and distribute the sum over choices. This realizes the whole law exactly with a common order. At most $N$ copies have started, and at most $`N2^{-k^6}`$ of them have scale $k$, so

```math
 \log M_0(N,W)\le N\log(2)\sum_{k\ge2\,:\,Dk^7\gt\log W} s_k 2^{-k^6}.
```

Pull out $`2^{-(\log W/D)^{6/7}/2}`$ and sum the remaining convergent series with exponent $`-k^6/2`$. Adjust constants for small $W$ to obtain (1). No discarded index of the source has been made free in a target term. Both sides allow global normalization. The unresolved quantitative question is what width removes the need for many labels in the gap between these bounds.

## External comparison and verification

[Glasser et al., NeurIPS 2019, extended v2 of 29 November 2019, Proposition 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) compare exact representations. The [end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) mentions trees and leaves approximation open. The earlier local result already gave an approximate separation for one optimally ordered scalar train. The new comparison asks whether a **mixture of independently optimized branching trees**, with a growing edge bound, removes that obstruction. It also gives one process for all horizons. Treat this as a strengthening of the same comparison. There is no stationary claim or new resolution counted for each rank column.

[Florido-Llinàs et al., v2, Definition 1](https://arxiv.org/pdf/2410.19541v2#page=3) ask about representing a specified pure state across permutations. Here phases are free, only probabilities are tested, and a single successful list would suffice. [Li et al., v2, Proposition 3.9](https://arxiv.org/pdf/2605.11471v2#page=8) concern a spectral gap with a differentiable density and feature map. Their mixed operator model allows internal mixing. [Slim et al., v2, Theorem 1](https://arxiv.org/pdf/2609.23050v2#page=4) compute weighted expectations from an instrument. These comparisons supply no bound on this list cost. The proof uses direct contraction for tree ranks, compare [Ye and Lim, v2, Lemma 8.7 and Theorem 8.8](https://arxiv.org/pdf/1801.02662v2#page=25).

The 26 December screen used local program and archive queries, the academic index and semantic paper search on Born rank, terminal vectors, approximation and permutation, the [prior screen](../../../../../../../../metrics/2026-12-23-literature.md), and current primary versions and web searches for tree mixtures and purifications. The index reported arXiv changes through 23 December, S2AG CS of 10 November 2026 and Crossref links of July 2026. The arXiv Glasser seed had 129 S2AG and 60 OpenAlex citing entries before deduplication, with the OpenAlex snapshot on 23 December. Both directions were queried, including the MPO preprint and the published permutation DOI. The latter returned no Crossref edges locally. Publication and preprint records can diverge. Some local semantic vectors were stale. No exhaustive correction or priority search is claimed.

* Run `python3.13 -B slots.py` in this directory. This tests the hull intersection and branch witnesses on all 10,395 seven-leaf trees with three two-bit slots and one output. There were 198 disjoint triple selections with a third exit, including the three-arm control in the code, 495 passing selections and 9,702 intersections. It also tests 4,320 masks with pinned sites, checking all passing subset cut budgets by minimum-cut recursion, six full-size rational bounds and 88 prefix counts.
* The earlier `j20-rank-fixed-puri.py`, `j20-check-fixed-puri.py`, `j20-rank-free-order.py` and `j20-check-free-order.py` in `metrics/information-dec20b/` replayed. Their numerical controls cover pieces of the older proofs. [ForestCut.lean](ForestCut.lean) covers the coloring step of the new amplification only. No rotation-scale example was numerically instantiated here. The analytic constants are very large.
