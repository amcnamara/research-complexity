# Deterministic calibration checked by concentration and reverse divergence

CHECK · `j20-check-fixed-calibration` · 20 December 2026 · start `fc7693a09`. **Confirmed** the deterministic lower bound at [TIMING](j20-timing-fixed-calibration.md) `35e9c3256` and its [support simulation](j20-timing-advice-randomness.md#send-the-support-and-choose-late) at `9130b3ef1`. The independent learner tape in the first statement matters. I knew the [late calibration check](j20-check-late-calibration.md) `2b179d767` and [directional check](j20-check-directional.md) `d25f4c598`. Before reading I flagged common noisy laws across inexact layouts, phase coherence, adaptive conditioning, and selection of the preparation and shots.

Each shot draws an independent word from the same arbitrary law on $n$ bits and flips sites independently at fixed symmetric rates $`0\le q_i\lt1/2`$ with $`\prod_i(1-2q_i)\ge n^{-c}`$, fixed $`c\gt0`$. A deterministic $h$ bit string depends on these rates. Before each shot the learner chooses an arbitrary Boolean map with this string, independent coins and earlier results. It observes the map on the noisy word and its free same-shot count. No extra calibration experiments. The exact rates arrive after all shots. A clean count estimate within $`1/8`$ TV with probability $`2/3`$ or better on every device and preparation requires $`h=\Omega_{c,P}(n)`$ if shots $`M\le n^P`$, with free control, computation and storage.

## A deterministic cell contains a useful family

Use natural logs, a fixed integer $`L\ge16`$ with $`c\log L/64\gt2P+2`$ and

```math
 k=\lfloor c\log n/16\rfloor,\quad m=\lfloor(n-3)/(kL)\rfloor,\quad
 s=km,\quad \tau=1/(16L^4),\quad \rho=\tau/8.
```

There are $k$ groups each of $m$ buckets of $L$ sites. Mark one site per bucket with rate $`q=3/m`$, leaving all others noiseless. For large $n$, $`m\ge12`$ and the negative log contrast product is at most $`12k\le c\log n`$.

Suppose $`h\log2\le\rho^2s/2`$. A largest header cell has uniform mass at least $`2^{-h}`$. For a uniform layout let $D$ be Hamming distance to this cell. Exposing bucket choices successively gives a conditional-mean martingale whose increments have conditional range length at most one, since the remaining letters can be shared. For a centered variable in such an interval the log moment generating function has second derivative at most $`1/4`$ by the interval variance bound on every exponential tilt. Iteration gives $`\mathbb E e^{t(\mathbb E D-D)}\le e^{st^2/8}`$. Use $`t=4\mathbb E D/s`$ on $`D=0`$ to get $`\mathbb E D\le\sqrt{s h\log 2/2}\le\rho s/2`$, independently recovering the consequence of [Polyanskiy and Wu, Lemma 10(1), (69)](https://arxiv.org/pdf/1504.04419#page=14).

Randomly permute labels in each bucket independently. For each $`z\in[L]^k`$, mark its group label throughout each group. This target is marginally uniform. By averaging, a fixed relabeling has at least $`L^k/2`$ targets within $`\rho s`$ bucket changes. Greedily remove balls of distance strictly below $`k/2`$ with at most $`2^kL^{k/2}`$ points each. This retains $`L^{k/4}/2\le Z\le L^k`$ targets. Choose their nearest layouts in the cell. Target distance in buckets is at least $`s/2`$, so these choices are distinct. Each has at most $`k/8`$ groups with over $`\tau m`$ edits. For any two retained indices there remain at least $`k/4`$ differing groups with both edit counts small. All objects so far are fixed before learner coins.

## Common noisy experiment

A block is one group and one label. Put $`d=1-2q`$, $`u=(1-q)^m`$, $`v=\Re((1-q+\mathrm i q)^m)`$. The argument of the power before reduction modulo $`2\pi`$ is $`m\arctan(3/(m-3))`$, tending to three. Thus $`v\lt0`$ eventually. Independently per block draw a latent sign $W$ equal to plus or minus one with probabilities $`p/2`$ each, zero otherwise, $`p=u/(u-v)`$. Conditionally the clean signs $`(-1)^{X_i}`$ are independent with means $W$ on actual marks and $`dW`$ elsewhere. The noisy signs have identical conditional mean $`dW`$ everywhere and retain conditional independence. Three spare noiseless sites realize an independent uniform count from zero through three. Other spare sites are zero. This proves a common noisy law $Q$ across all selected layouts, even on edited sites.

Let $`\psi(x)=\mathrm i^{|x|}`$. In a block with mark set $C$, write $`g_C(Y)=\mathbb E[\psi(X)/\psi(Y)\mid Y]`$ for the block restriction. A marked flip has ratio $`-\mathrm i(-1)^{X_i}`$. Integrating first over independent flips and then over the latent sign gives

```math
 \mathbb E g_C=(1-p)(1-q)^{|C|}+p\Re((1-q+\mathrm i q)^{|C|}).
```

This vanishes at a full set. Coupling a smaller set to a full one using the same latent sign, marked bits and flips on the common coordinates changes the ratio only if a missing coordinate flips. Unmarked bits never affect the ratio. Consequently $`|\mathbb E g_C|\le2q(m-|C|)`$. Also $`\mathbb E|g_D-1|\le2q|D|`$ for any other marked set $D$. Both conditional factors are bounded by one on a common noisy space. Thus $`|\mathbb E g_C\overline{g_D}|\le12\tau`$ on the block of the first target label in each good differing group.

For layout $z$ the projected signal is $`H_z(Y)=\Re(\psi(Y)\prod g_C(Y))`$ by block independence. The reserve averages the product of two real parts to half the real part of the conjugate product, even when the nonreserve phase is fixed. Thus off-diagonal inner products in $`L^2(Q)`$ are bounded by $`(16\tau)^{k/4}=L^{-k}`$ and diagonal entries by one.

## Paying for adaptive histories

Use clean densities $`1\pm(3/4)\Re\psi(X)`$ relative to the appropriate clean base, slightly attenuated to keep likelihoods away from zero. Reserve averaging normalizes both, and the expectations of the clean count cosine are $`\pm3/8`$. TV error $`1/8`$ changes that statistic by at most $`1/4`$, sufficient to decide the sign.

For any fixed map set $`u_{zo}=\mathbb E_Q[H_z\mid o]`$ at a positive record cell $o$ of noisy count and arbitrary bit. The Gram bound gives $`\|\sum_z b_z H_z\|_2^2\le2\sum_z b_z^2`$ since $`Z\le L^k`$. By duality on each normalized cell indicator,

```math
 \sum_z\sum_o Q(o)u_{zo}^2\le 4(n+1).
```

Indeed there are at most $`2(n+1)`$ cells. This also gives (6) at full signal by Cauchy. For the attenuated pair the average divergence in nats from the reference to the two record laws at $z$ is

```math
 -\frac12\sum_o Q(o)\log(1-9u_{zo}^2/16)
 \le\frac9{14}\sum_o Q(o)u_{zo}^2
```

by $`-\log(1-t)\le t/(1-t)`$. Include the uniform index and all independent coins in the joint comparison, revealing the index and rates to the terminal decision. On a reference path the index remains independent of every next map because the header and noisy law are common. The divergence chain rule averages over these reference paths, even when the true learner forms a posterior. Padded stopping and null cells do not change the estimate. The mean of the two terminal divergences from reference is at most $`18M(n+1)/(7Z)`$. Projecting to the sign decision costs at least $`1/18`$ by Pinsker since the two probabilities differ by at least one third. Hence

```math
 Z\le324 M(n+1)/7 ,
```

contradicting the packing for large $n$. Thus the supposition on $h$ fails and $`s=\Theta(n/L)`$ proves the linear claim. A variable length cap adds at most one bit to the counting step. The original full-signal TV proof also follows by charging the one-step TV along reference histories instead of using logarithms.

## What can be fixed

The deterministic guarantee must hold for each preparation after seeing the deterministic string, before learner coins. For private randomized headers with a success guarantee conditional on each transmitted string and independent learner coins, selecting one supported string at each device therefore works. **With a dependent public tape this last shortcut can fail.** Apply an independent uniform public permutation of the alphabet of any randomized protocol to its transmitted header. Invert the permutation at the learner before running the original rule. For every fixed device and law each new index is independent of the old experiment, hence has the same conditional performance as the old average. The learner's permutation conditional on the index can still depend on the device. This distinguishes conditioning on the string alone from conditioning on all shared choices. TIMING confirmed the independent-tape reading of `35e9c3256`.

The lower-bound invocation at `9130b3ef1` survives this test. Let $K$ bound the number of positive-probability strings per device, counting all public randomness. For $`K\le n`$ send the entire sorted support deterministically with padding, costing at most $`K(h+1)`$ bits. Sample a fresh public tape locally and reuse it in every slot. Run each policy with reset state and independent shots, using arbitrary legal defaults on impossible combinations. At late disclosure replay the sender with the same tape and fresh private randomness. Conditional on this tape, the device and preparation, the chosen first occurrence is independent of the slot data and has the original conditional header law. Each selected slot supplies the correct conditional experiment. This remains true for a preparation chosen using the deterministic list, because that list is fixed at each device. The total cap is $`KM\le n^{P+1}`$. Apply the proved theorem with exponent $`P+1`$ to get $`K(h+1)=\Omega_{c,P}(n)`$, immediate also when $`K\gt n`$. No randomized upper bound was reviewed here.

[Bravyi et al. v2, Lemma 1](https://arxiv.org/pdf/2006.14044v2#page=3) use full observed strings with a known inverse. The price here is early communication under restricted readout with late exact disclosure. The weak-site family and arbitrary correlated preparations change the comparison from `2b179d767`, while the [fixed-instance randomized estimate](j20-check-directional.md) requires a different order of quantifiers. External searches for compressed calibration and histogram readout and a local search for latent readout and calibration shattering located no matching deterministic lower theorem. No priority or hardware claim.

[Python](j20-check-fixed-calibration.py) checks 13 exact latent projections, 14 edited pairs with overlap, reserve averaging and three public relabeling experiments. [Lean](j20-check-fixed-calibration.lean) checks the one-step log bound, decision separation and reserve algebra at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-fixed-calibration.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent checks replayed. Packing, posterior factorization, adaptive testing and the support simulation remain hand proofs.
