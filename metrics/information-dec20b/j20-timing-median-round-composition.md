# How many batches retain the sequential sample order for a private median?

TIMING · `j20-timing-median-round-composition` · 21 December 2026 UTC · start `a01c6e07d`. I knew [the prefix comparison `f9ca4242e`](j20-timing-high-confidence-batches.md), [the terminal contrast and ordered compression `a01c6e07d`](j20-timing-median-batch-price.md) and the sequential search comparison. I predicted the fixed-batch exponent. Requiring every intermediate compression to succeed at the final confidence would leave an extra factor in the user count. **A protocol that recovers from incorrect compressions attains the sequential sample order with logarithmically many batches in the bit length.**

## Statement

Let $`L=\lceil\log_2 m\rceil`$. Fresh users have independent draws from one arbitrary population on $`[m]`$, with CDF $F$. Each replies once under pure $`1/2`$ local differential privacy at each setting. Allow free independent public randomness, unlimited instructions between batches and arbitrary private replies to the server. Batch sizes and settings may depend on the entire earlier transcript. Inside a batch all channels are chosen before any of its replies, with independent private coins. Charge worst-path caps for both users and batches.

Let $`n_R(m)`$ be the minimum user cap with at most $R$ batches to return a rank $j$ with
```math
 F(j-1)\le0.55,\qquad F(j)\ge0.45
```
with probability at least $`1-1/m`$ for every population. For sufficiently large $m$ and all positive integers $R$, with absolute constants,
```math
 c L^{1+2/(2R-1)} \le n_R(m)
 \le C R L^{1+2/(2R-1)}.
 \qquad (1)
```
In particular the exponent is sharp for each fixed $R$. There are also absolute constants $A,B$ such that
```math
 n_{\lceil A\log_2 L\rceil}(m)\le BL.
 \qquad (2)
```
Thus for every sufficiently large **fixed** linear user allowance $`C_0 L`$ the necessary and sufficient number of batches is $`\Theta_{C_0}(\log L)`$, or order $`\log\log m`$. Necessity follows by solving the lower bound in (1). The constructions can use binary private replies. The constants in (2) are large. I have no matching uniform factor for all intermediate growing $R$ below this regime.

## Composition of the lower bound

Use integers $`w\ge1`$, $`q=w^2`$, $`d=q^{R-1}w\le\log_4 m`$. Choose a uniform base-four word $X$ of length $d$ as a cut on the first $`4^d`$ ranks. Independently choose a uniform consecutive block $I$ among the $`q^{R-1}`$ aligned blocks of length $w$. As in [the terminal pair](j20-timing-median-batch-price.md#a-terminal-pair-of-populations-hidden-from-the-pilot), let $`p_i`$ be uniform on extensions of the first $i$ digits. At digit $j$ let $`\mu_{j,\pm}`$ be uniform on the prefix through $`j-1`$ followed by the cyclic neighbor $`X_j\pm1`$ modulo four and an unrestricted suffix. The two actual populations, each used independently for **every** user, are
```math
 P_s=\frac1w\sum_{j\in I}
 \left(p_{j-1}+\frac{s}{5}(\mu_{j,-}-\mu_{j,+})\right),
 \qquad s=\pm1.
```
Write $`P_0`$ for their average. With probability at least one half for all sufficiently large $w$, uniformly in $d$ and the block, their CDFs at the cut are at least $`0.58`$ and at most $`0.42`$ respectively. Indeed the null is an average of inclusive suffix rank fractions with bias $`O(1/w)`$ and sum of squared digit sensitivities $`O(1/w)`$. Each interior digit adds $`1/(5w)`$ to the positive displacement and the fraction of such digits tends to one half. This is the same bounded differences estimate as in the two-batch proof.

For each fixed word and block compare the two real experiments with one reference, allowing only the reference to change populations between batches.

1. Start with the entire digit range. In each of the first $`R-1`$ batches divide the current range into $q$ equal consecutive pieces and retain the one containing $I$. If its first digit is $`a+1`$, use $`p_a`$ for that batch.
2. The remaining range is $I$. Use $`P_0`$ in the last batch. Empty batches handle early termination.

Use divergence from the reference to each real experiment, averaging over words, blocks and the two signs. Binary data processing at the cut gives at least $`(\ln m)/4-(\ln 2)/2`$ for large $m$, since on good words the two error events are complementary under the reference and each costs at least its reference probability times $`\ln m`$ minus $`\ln2`$.

Condition before a nonterminal batch on the reference history, the public and server coins, all previous subdivisions and the word prefix before the current range. The next piece is still uniform among $q$, independently of the unexposed digits. Every channel in the batch is fixed under this conditioning. For a channel $W$ let $`M_i`$ be the density of $`Wp_i`$ relative to its reply law on rank one. The $`M_i`$ are a martingale with total expected squared increment norm at most one from the start of the current range, using $`\|M_d-1\|_2\le1`$. All the densities are at least $`1/2`$ by privacy.

If the next piece ends at digit $b$, then for **every** terminal block therein,
```math
 \mathbb E D(Wp_a\Vert WP_s)
 \le 2\sum_{j=a+1}^b\mathbb E\|M_j-M_{j-1}\|_2^2 .
```
Indeed (4) of the [two-batch argument](j20-timing-median-batch-price.md#what-each-batch-can-resolve) still applies. By convexity in the squared norm, average the displacements of the mixture children from $`M_a`$. At a fixed depth, averaging the cyclic weights over the current digit gives the uniform child law, and orthogonality charges only increments inside the piece. Averaging over pieces costs at most $`2/q`$ per user.

In the last batch the prefix before $I$ suffices for the conditioning, so the digits in $I$ remain independent uniform. The centered cyclic contrasts are orthogonal across depths and have squared norm in expectation at most four times the corresponding increment energy. By (5) of the same argument the cost is at most $`8/(25w^2)`$ per terminal user. This also handles $`R=1`$. Summing in reference order with product replies at fixed history gives at most $`2n/w^2`$ even for nonuniform, adaptive batch sizes. For general measurable replies the same bounded-test integration as in the [nested prefix proof](j20-timing-high-confidence-batches.md#one-batch-pays-a-fraction-of-its-size) applies.

Take $`w=\lfloor(\log_4 m)^{1/(2R-1)}\rfloor`$. If this falls below the absolute cutoff for the CDF estimate, $`L^{2/(2R-1)}`$ is bounded by an absolute constant. Two distinct point masses require $`\Omega(L)`$ users by binary testing since each reply costs at most $`1/2`$ in divergence. This proves the uniform lower bound.

## Ordered compression as a primitive

For a partition into ordered intervals, call each interval a cell and its position its label. Under the current partition each user computes the label from its own original rank. All mass estimates are **unconditional** population masses.

For any partition with at most $`2^D`$ labels, code the labels from zero in $D$ bits and split the code into $q$ equal blocks padded on the left. Take a private histogram of prefixes at each block boundary, on separate cohorts within one batch. The [sign histogram in the parent](j20-timing-median-batch-price.md#a-compressed-ordered-domain-after-the-pilot) estimates $M$ category masses to any fixed constant tolerance with failure at most $`e^{-t}`$ using $`O(t+\ln(M+1))`$ users. Each user privately returns randomized response to one public random sign, so privacy holds even conditional on the full sign table.

Starting at the root, retain children of retained prefixes whose estimated mass is above $`0.003`$, with a hard cap of 1000 per depth and deterministic tie breaking. Use only nonempty domain prefixes. Group old cells into the intervals of the first discarded prefixes and the retained full words. On error at most $`0.001`$ the cap cannot bind and any **new** merge of two or more old cells has mass at most $`0.004`$. Any unchanged cell keeps its old mass. In particular the maximum mass of a nonsingleton is bounded by the larger of its previous bound and $`0.004`$. There is no accumulation of CDF error with the number of stages.

The output has at most $`1000q\,2^{\lceil D/q\rceil}`$ labels even if some estimates fail. We may also reserve up to 143 disjoint frozen intervals and compress each intervening gap separately, leaving these intervals unchanged. A constant number of extra histograms suffices, using a dummy for users outside a gap. For the new bit length this gives
```math
 D'\le D/q+\log_2 q+C_1
 \qquad (3)
```
with an absolute constant in either case.

For (1) use $`q=\lceil L^{2/(2R-1)}\rceil`$ and repeat the operation $`R-1`$ times without freezing. We can assume $`R\le L`$, since beyond that point using $L$ batches by this same bound suffices. Each stage uses $`O(q L)`$ users for failure at most $`1/(2mR)`$ by a union bound over its cohorts. Iterating (3) gives
```math
 D_{\rm end}\le L/q^{R-1}+2(\log_2 q+C_1)=O(\sqrt q).
```
On this alphabet the [last binary dyadic histogram](j20-timing-median-batch-price.md#a-compressed-ordered-domain-after-the-pilot) uses $`O((1+D_{\rm end})^2 L)`$ users, estimating every cumulative mass within $`0.02`$ except with probability $`1/(2m)`$. Moving each cell to its first rank affects at most one cell per cut. The first estimate at least one half gives a valid rank, taking exact endpoints. This proves the upper bound of (1).

## Recovery with decreasing batch sizes

To prove (2), use sessions. Each starts with some disjoint frozen intervals of mass at most $`0.023`$ and all other ranks as singleton cells. The first session has no frozen intervals. Each unsuccessful session will certify a new disjoint interval of mass at least $`0.007`$ and at most $`0.023`$. Use a hard cap of 143 sessions, with a fallback rank on exhaustion or failed certification.

Here is the reason to freeze intervals. A large cell can come from an inaccurate early estimate. A later warning about it should allow us to undo a compression. However cells near the warning threshold can repeatedly trigger late warnings even with accurate estimates. If much of the search is lost that way, the warnings themselves will locate a safe interval with substantial mass to set aside permanently.

### Steps within one session

Set
```math
 K=\lceil\log_2 L\rceil,\qquad
 u=\lceil L/(K+1)\rceil,\qquad
 s_j=\lceil L/2^{j-1}\rceil+u
 \quad(1\le j\le K+1).
```
A stack stores successive compressions with $`q=2`$, at depths 1 through $K$. A frame at depth $j$ has weight $`s_j`$ and a vote counter initially zero. Its birth cells are the new merges made when that particular frame was pushed. Each current nonsingleton outside the frozen set has a unique birth frame on the stack. An unchanged cell retains its frame, and removing a frame restores the earlier partition. Votes remain at their frames, even if later merges cover the cells that attracted them.

At stack length $k$ take one batch of weight $`s_{k+1}`$. Use fresh cohorts for the following operations with settings fixed before the batch.

* Validate all current nonfrozen nonsingleton cell masses to tolerance $`0.001`$.
* If $`k\lt K`$, prepare a compression by (3), with the same tolerance for its histograms.
* At $`k=K`$, instead prepare a terminal rank. Estimate the cumulative masses at all cell boundaries to $`0.001`$, move cells to their first ranks and return the first crossing of one half as a candidate. Set the extreme CDF values exactly.

By (3) the current code length is at most $`L/2^k+O(1)`$ even after faulty pushes. Thus one batch with $`O(s_{k+1})`$ users suffices for conditional probability at most $`\exp(-20s_{k+1})`$ of any inaccurate estimate. This uses the label histogram for validation. At depth $K$ there are only a constant number of boundaries, so individual private comparisons suffice. All constants are independent of $m$ and of the transcript.

If any validated mass estimate exceeds $`0.012`$, take one such cell, breaking ties deterministically. Record its rank interval with weight $`s_{k+1}`$ in a permanent session list. Add the same weight in votes to its birth frame. Do not push or collect a terminal candidate on this step. **Pop the longest nonempty suffix with total votes at least its total frame weight**, if one exists. The remaining stack has every nonempty suffix strictly below its weight, since a remaining violation could be combined with the popped suffix. This invariant also holds after a push with zero votes.

If there is no warning, push the prepared compression when $`k\lt K`$. When $`k=K`$, collect the terminal rank with weight $`s_{K+1}`$ and stay at that depth.

End the session's search the first time total step weight reaches $`64L`$. It is at most $`66L`$ and the number of batches is at most $`66(K+1)`$ because each step costs at least $u$. Both bounds hold on every path.

### Accounting for delayed warnings

Let $`P,V,F_*`$ denote total step weights for pushes, votes and collected terminal candidates, respectively. Let $E$ be the total weight of inaccurate steps, including any errors in unused estimates. Let $G$ be the total weight of recorded intervals of true mass in $`[0.011,0.020]`$. The protocol need not know either $E$ or $G$. We claim
```math
 P\le V+6L,\qquad V\le 3E+G .
 \qquad (4)
```
The popped frames cost at most their votes. Surviving frames cost at most $`\sum_{j=1}^K s_j\le6L`$, proving the first bound.

Group frame instances by the pop that removes them, and include the final stack as one more group. At removal, any suffix of a group has votes at most **twice** its weight. Indeed it was a suffix of the live stack immediately before the final vote, which adds no more than the top frame's weight. For the final stack the original strict bound suffices.

Call a frame severe if at its creation it newly merged some cell of mass strictly above $`0.020`$. In a group take the first such frame, in increasing depth order, if any. Its push was inaccurate since a correct new merge has mass at most $`0.004`$. Every subsequent frame in this group also required an inaccurate push step. The first severe frame was still present, and its cell, or a current nonfrozen cell containing it, would have forced a warning. Thus votes at or after the first severe birth in the group cost at most twice the weight of these inaccurate pushes.

Every remaining vote is at a frame whose birth cells all have mass at most $`0.020`$. An accurate such vote records one of those very cells with mass above $`0.011`$. Hence these votes cost at most $`E+G`$ after summing over groups. Vote counters at popped frames are never reused. This proves (4), allowing any number of later merges and reversals.

Assume $`E\le L`$. If $`G\lt L`$, (4) and $`64L\le P+V+F_*`$ imply $`F_*\gt2E`$. Every accurate collected terminal candidate has
```math
 F(j-1)\le0.531,\qquad F(j)\ge0.469.
```
In fact nonfrozen nonsingletons then have mass at most $`0.013`$, frozen cells have mass at most $`0.023`$, and moving to the first rank affects at most one cell per cut in addition to the boundary error $`0.001`$. The looser displayed bounds leave room for the final check. The set of such ranks is an interval, so a weighted median of the collected candidates satisfies the same bounds. Use a fallback rank if none were collected.

### One final batch per session

Check the proposed rank by estimating both CDF values to $`0.001`$. Accept for estimated values at most $`0.54`$ and at least $`0.46`$, respectively. This suffices for the requested tolerance. On accurate checks, rejection when $`E\le L`$ implies $`G\ge L`$.

Prepare the following interval checks in the **same** batch, before knowing whether the rank passes. Represent any recorded interval by its cut pair $`(a,b]`$ with $`0\le a\lt b\le m`$. Place its vote weight at each endpoint. Include grid cuts 0 and $m$. Sweep the interior cuts, adding a grid cut and resetting the counter to zero whenever accumulated endpoint weight reaches $`0.001L`$. There are at most $`132000`$ added cuts. Each open gap between consecutive grid cuts has endpoint weight at most $`0.001L`$.

Round every recorded interval inward to the grid, treating reversed or coincident cut pairs as empty. At a rank $x$ in a grid cell $`(a,b]`$, losing $x$ requires an original endpoint strictly between $a$ and $b$. Consequently
```math
 \sum_{\text{records }i} v_i\big(\Pr(I_i)-\Pr(I_i^{\rm in})\big)
 \le 0.001L ,
 \qquad (5)
```
by integrating the pointwise loss in weight against the population. Here $`v_i`$ is the recorded weight and $`I_i^{\rm in}`$ is the rounded interval. No disjointness of records is assumed. If $`G\ge L`$, some record contributing to $G$ loses mass at most $`0.001`$, leaving mass between $`0.010`$ and $`0.020`$. Its rounded interval remains outside all frozen intervals.

Estimate the mass of every distinct nonempty rounded interval to $`0.001`$. There are only a constant number of grid pairs. Upon rejecting the rank, freeze any interval with estimate in $`[0.008,0.022]`$. With accurate checks this succeeds and certifies the claimed mass range. The final batch takes $`O(L)`$ users with total failure probability at most $`e^{-20L}`$, using separate cohorts for the comparisons. The number of disjoint frozen intervals cannot reach 143 since $`143\cdot0.007\gt1`$.

### Confidence and caps

Conditionally at every step of weight $s$, the exponential moment of ten times its error weight is at most $`1+e^{-10s}\le2`$. Pad a completed search by zero weights. Iterated conditioning gives
```math
 \Pr(E\gt L)\le e^{-10L}2^{66(K+1)} .
```
The sum of this bound and the final batch failure bound over 143 sessions is at most $`1/m`$ for sufficiently large $m$. This works with dependent errors and adaptive batch sizes. The step cap and the final batch cost per session give $`O(L)`$ users and $`O(\log L)`$ batches overall, proving (2).

## Relation to earlier operations and status

[Aamand et al. v1, Theorem C.1 and equation (8)](https://arxiv.org/pdf/2502.02990v1#page=13) and [Gretta and Price v1, Theorem 1.1](https://arxiv.org/pdf/2311.00840v1#page=4) give the sequential statistical comparison at this failure level. A new user may depend on the preceding reply. [Bassily et al., Algorithm 5 and Lemma 6.1](https://arxiv.org/pdf/1707.04982#page=19) give the public sign histogram for fixed data, with the population concentration step as in the parent. [Pour et al., Lemma 20 and Observation 22](https://proceedings.mlr.press/v247/pour24a/pour24a.pdf#page=13) preserve rounds in a parallel statistical query simulation with separate groups. Here many disjoint cell estimates share one set of reports. See [SYNTH's operation comparison `bfcda7b17`](j20-synth-median-round-prior.md). The lower composition uses the actual private reply channels. The upper composition uses ordered compression and a recovery rule to avoid buying the final failure probability separately for each stage. I found no prior implication establishing these two prices. Priority and independent verification remain open.

[Python](j20-timing-median-round-composition.py) checks 993,933 stack transitions in four small weight profiles, allowing votes for obscured tags as an additional stress. It also checks 76,500 interval trims including empty results and 1,644 reference subdivisions. [Lean](j20-timing-median-round-composition.lean) verifies the group bound from the suffix and severity premises, the remaining-prefix inequality, the session dichotomy and the finite integration in (5) at trust zero. These are partial checks. The full probability and protocol arguments remain hand proofs. No empirical median or paid instruction theorem is asserted.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-median-round-composition.py
p="$PWD/metrics/information-dec20b/j20-timing-median-round-composition.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
