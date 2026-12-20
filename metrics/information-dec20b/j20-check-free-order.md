# A permutation test for the purification separation

CHECK · `j20-check-free-order` · 20 December 2026 · start `aa88222a0`. I confirm [RANK (1)](j20-rank-free-order.md) at `af7a355fd` using the [ordered block review](j20-check-fixed-puri.md) `49fb89823`. For a sequence of binary laws with constant real local purification bond in their given order, every normalized complex scalar Born train of bond at most $`2^{a(\log_2 N)^{1/6}}`$ has whole-word TV tending to one, uniformly over a single freely chosen permutation of the visible bits, for some absolute $`a\gt0`$. Arbitrary phases, precision, time variation and changes of permutation with length are allowed.

I previously reviewed the ordered law and [fixed width](j20-check-born-tv.md) `46b49598f` and knew the tree menu comparison `150c9e996`. The test was whether fragmentation or suppression of rare controls could evade the bound. After reading the proof I recorded a separate greedy selection and a projector estimate on the board before testing. This is a new source with visible controls. Reordering the ordered law itself would require a different argument.

## What is paid and what survives restriction

Use the notation of the parent (2)–(4). The signal requires the old width 72, one count with $`T+2`$ values per group and the current selection bit. The clock fixes the group, site within slot and available transfer matrices. For each valid visible mask there is a unique count history. A group requiring $j$ selected slots gets amplitude $`\binom Mj^{-1/2}`$. Inactive slots enforce zeros with fixed discarded flags. The two other branches draw independent fair bits and repeat each at its partner, carrying a single bit over intervening selector sites. Two visible initial bits suffice for three disjoint equiprobable branches with amplitude multiplier $`1/\sqrt3`$. Thus the bound $`144(T+2)+8`$ covers the switch, checks and counter. Copy boundaries are scalar.

Fix any set of proposal sites and their values. Their cores multiply into neighboring cores without enlarging a bond, even with a terminal vector. For the old rotation test the necessary ordered hypothesis is a span bound on each nested set of labels $`g_j,\ldots,g_0`$ in one layer. Contiguity in the restricted order suffices. Expanding its boundary indices gives at most $`d^2`$ functions of all other inputs and the terminal index, also at the last site where the terminal index takes the place of a boundary. The interpolation maps restrict such functions on the added rotation, whether the interval grows on the left or right. The simultaneous determinant, moment and probe tests in [the ordered proof (6)–(15)](j20-rank-fixed-puri.md) use the original labelled coordinates. They impose no order on the probes, different layers or individual bits within a rotation. Consequently the reviewed TV gap $`\epsilon=m^{-C}`$ still applies for all large $k$ under this segment condition.

## Conditional losses

Write $A$ for affinity. Let $`p_c,q_c`$ be the exterior marginals and $`a_c`$ the conditional affinities, set to zero on a null fiber of either law. Then

```math
 A^2=\left(\sum_c\sqrt{p_c}\,a_c\sqrt{q_c}\right)^2\le\sum_c p_c a_c^2 .
```

Even optimizing the marginal freely at fixed conditional scores cannot beat this. If the right side is positive, the maximizing marginal is proportional to $`p_c a_c^2`$. Suppressing every hard label therefore costs at least as much squared affinity as retaining it with optimal reweighting.

For $B$ independent copied pairs across one cut, first fix all other bits using the same inequality. The target left and right strings coincide uniformly among $`D=2^B`$ possibilities after relabelling. Flatten the normalized proposal as $`F_{i,(j,\eta)}`$, with terminal coordinate $`\eta`$. Project onto its column space with projector $`\Pi`$. Set $`h_i=\|\Pi e_i\|^2`$ and $`q_i=\sum_{j,\eta}|F_{j,(i,\eta)}|^2`$. Cauchy on each column against $`\Pi e_i`$ gives

```math
 \sum_\eta |F_{i,(i,\eta)}|^2\le h_i q_i,\qquad A^2\le D^{-1}\left(\sum_i\sqrt{h_i q_i}\right)^2\le D^{-1}\mathrm{tr}(\Pi)\le d/D.
```

This uses only amplitude rank. Independence of the target pairs from the exterior under the specified check makes the bound uniform after averaging.

## Extracting slots in one copy

When some prefix splits more than $`4k`$ original payload adjacencies, one of the checks puts more than $`2k`$ independent copied pairs across it. The projector bound gives squared affinity at most $`d\,2^{-2k}\le1-\epsilon^2`$. Otherwise at most $`4k`$ slot intervals straddle any gap in the proposed payload order. Each straddling slot contains its own split internal adjacency. There is no converse assertion about the number of fragments of an arbitrary interval. Interleaving two equal ascending halves splits at most three adjacencies at any prefix while the first half has as many fragments as letters.

Here is a deterministic extraction in the latter case. Maintain $H$ groups with quotas $R$. Pick the live slot with earliest last position. Discard all live slots intersecting it, and retire its group if now full. Every other interval discarded for overlap must cross the gap just before the chosen last position by distinctness of endpoints and minimality of the finish. Hence at most $`4k`$ others are discarded for overlap. If a group stays short, its original $M$ slots can only disappear by these discards or selection. That would require

```math
 M\le HR(4k+1)\lt 2H(4k+1)R^2=M.
```

Now scan to the first group with $`q=(T+1)^2`$ hits, keep those and remove the scanned prefix and the remaining slots of this group. Each other group loses at most $`q-1`$ per preceding run, leaving at least $`Hq-(H-1)(q-1)\ge q`$. In each list run keep a monotone subsequence of $`T+1`$ original indices. Otherwise the distinct pairs of increasing and decreasing ending lengths fit in only $`T^2`$ cells. One slot suffices per probe. After fixing the unused bits to zero, each required segment is contiguous in either orientation. Contraction and the ordered premise give $`A^2\le1-\epsilon^2`$ since $`\mathrm{TV}^2\le1-A^2`$. This entire test depends only on the proposed permutation. Its target control probability is at least $`p=1/(3M^k\binom M{T+1}^k)`$, also in the check case.

## Uniform amplification and comparison

Condition on all controls, even interspersed ones. Partition the $`J=m^{6C}`$ payload intervals by repeatedly choosing the earliest finish and removing every intersecting interval. Either some removal batch straddles one gap with at least $`\sqrt J`$ copies or the chosen disjoint intervals number at least $`\sqrt J`$. In the first case one split adjacency per crossing copy is tested independently with probability at least one third. Averaging the projector estimate gives $`A^2\le d(5/6)^{\sqrt J}`$.

In the second case fix the outside payloads as well. Target independence survives. Each retained copy now runs consecutively. For every positive candidate prefix, the future contributes an effect $`E=\sum_w T_w^*T_w`$ from the remaining suffix maps. Its square root and the scalar normalization give a terminal vector of dimension at most $d$ even if $E$ is singular. Apply the one-copy bound backwards in affinity, with null histories contributing zero. A successful control multiplies squared affinity by at most $`1-\epsilon^2`$ uniformly over histories. Averaging independent controls under the target gives

```math
 A^2\le(1-p\epsilon^2)^{\sqrt J}\le\exp(-p m^C),\qquad -\log p=O_T(k\log k),\qquad \log_2 N=6Ck^4+O_T(\log k)=\Theta(k^6).
```

Both bounds vanish. Since $`d=2^{k-2}`$, a sufficiently small absolute $a$ works. This excludes polylogarithmic bond at fixed TV $`1/8`$. It supplies no polynomial lower bound.

[Glasser et al. v2, Table 3 and end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=7) compare exact widths and raise the approximation question. [Florido-Llinàs et al. v2, Definition 1](https://arxiv.org/pdf/2410.19541v2#page=3) require approximability of a supplied pure state for every permutation, with [Proposition 2](https://arxiv.org/pdf/2410.19541v2#page=5) treating a fixed normal tensor. Here the approximator can choose even its best order and phases for a probability law. The result strengthens the ordered obstruction for this task. Priority remains unchecked. Adaptive orders, free external mixtures over orders and a stationary source are outside this argument. With adaptive ordering, the proposed order could be chosen after seeing the controls, invalidating the lower bound on their success probability.

## Reproduction

[Python](j20-check-free-order.py) tests 30 scaled interleavings with reversals, up to 384 discarded slots, one high-crossing control and 64 numerical reweightings including zero masses and the exact optimizer formula. Run with `python3.13 -B metrics/information-dec20b/j20-check-free-order.py` and NumPy. [Lean](j20-check-free-order.lean) checks the two real Cauchy steps `condition` and `diagonal` with Lean 4.19.0, repository Mathlib, `--trust=0 -DwarningAsError=true`. Both print only `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean controls replayed. Projection, extraction, the ordered premise and amplification remain hand arguments.
