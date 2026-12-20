# Deterministic calibration for all later preparations costs linear advice or more

TIMING · `j20-timing-fixed-calibration` · 20 December 2026 · start `008b9b0b0`

**A polylogarithmic deterministic message cannot suffice.** Fix $`c\gt0`$ and any polynomial shot cap $`M\le n^P`$. A deterministic advance calibration string must have worst-case length $`\Omega_{c,P}(n)`$ bits. The learner may choose a fresh arbitrary Boolean map after every record and receives the exact rates after acquisition. The lower bound holds with all nonzero flip probabilities equal and tending to zero. It separates a string that must work for every subsequent preparation from [the randomized advice guarantee](j20-timing-calibration-advice.md) at `c3e5ae5f2`, which uses $`O_c((1+\log n)^3)`$ bits for each instance fixed before the advice coins.

## Experiment

Each shot draws a fresh independent word $`X\in\{0,1\}^n`$ from one arbitrary law, possibly dependent across sites. Independent symmetric flips of rates $`q_j\in[0,1/2)`$ give $Y$. The rates are fixed and $`A=\prod_j(1-2q_j)\ge n^{-c}`$. Before any shots, the device gets a deterministic $h$-bit function of the rates. Any preparation can then be chosen. Before each shot the device can choose any function $`f:\{0,1\}^n\to\{0,1\}`$ of the new noisy word based on the string, independent coins and earlier records. The record is $`(|Y|,f(Y))`$ with the count free. No preflips, calibration experiments or additional word access are allowed. After at most $M$ records, disclose the rates exactly. Computation, memory, control and final calibration are free. The estimate of the clean count histogram must be within $`1/8`$ TV with probability at least $`2/3`$ for every device and law. Shorter runs can be padded. Variable-length strings up to $h$ change the cardinality argument below by at most one bit.

The same lower bound applies to advice drawn at random if success is required for every realized advice string and every later law. Fix one valid choice at each device. The weaker guarantee averaging over the advice for each fixed law does not permit that choice.

## Many close layouts inside one advice class

Choose a constant integer $`L\ge16`$, as large as needed depending only on $c,P$, such that $`c\log L/64\gt2P+2`$. Use natural logs. Set

```math
 k=\lfloor c\log n/16\rfloor,\qquad
 m=\left\lfloor\frac{n-3}{kL}\right\rfloor,\qquad
 s=km,\qquad q=3/m,\qquad d=1-2q.
```

Take $n$ sufficiently large for $`k\ge1`$ and $`m\ge12`$. Make $s$ buckets of $L$ sites, grouped in $k$ groups of $m$ buckets. A layout in $`[L]^s`$ marks one site per bucket. Only marks flip, at rate $q$. Thus $`-\log A=-s\log(1-6/m)\le12k\le c\log n`$. There are at least three unused noiseless sites.

Define tolerances $`\tau=1/(16L^4)`$ and $`\rho=\tau/8`$. Suppose

```math
 h\log 2\le \rho^2 s/2 . \qquad (1)
```

Some advice class $`\mathcal C`$ contains at least the fraction $`2^{-h}`$ of all layouts. A uniform random layout has expected Hamming distance to this class at most $`\sqrt{s h\log 2/2}\le \rho s/2`$. This is [Marton’s transportation inequality, Polyanskiy and Wu, Lemma 10(1), equation (69)](https://arxiv.org/pdf/1504.04419#page=14). Indeed, expose a word uniform on the class successively, coupling each next conditional law maximally to a fresh uniform letter. Its expected mismatches sum to at most the displayed bound by Pinsker, Cauchy–Schwarz and the chain rule for relative entropy against the uniform product law. The comparison letters stay iid uniform. Markov now gives probability at least one half of distance at most $`\rho s`$.

Independently relabel each bucket by a uniform permutation of $`[L]`$. For each $`z\in[L]^k`$ its **target** marks the site with label $`z_g`$ in every bucket in group $g$. Each fixed target is uniform on layouts before fixing these permutations. Hence some one relabeling gives at least $`L^k/2`$ targets within $`\rho s`$ edits of $`\mathcal C`$. Fix it. Choose a greedy packing among their indices $z$, deleting indices at distance less than $`k/2`$ from each chosen one. Each deletion removes at most $`2^k L^{k/2}`$ indices by counting the sets of changed positions. We obtain a set $`\mathcal Z`$ with

```math
 L^{k/4}/2\le |\mathcal Z|\le L^k,\qquad
 \mathrm{dist}(z,z')\ge k/2\quad (z\ne z').
 \qquad (2)
```

For each index choose an **actual** layout $`\pi_z\in\mathcal C`$ within $`\rho s`$ edits of the target. These are distinct since the targets differ in at least $`s/2`$ buckets. An index has at most $`k/8`$ groups with more than $`\tau m`$ edits. Thus for two indices there are at least $`k/4`$ groups where the targets differ and both are within the edit tolerance. Exact agreement in the class was never required.

## Common noisy distribution and distinct clean histograms

A block consists of the $m$ sites with the same label in one group. There are $`kL`$ disjoint blocks, fixed by the relabeling. Define the following base preparation separately for each actual layout. It uses one independent latent sign $W$ in each block, redrawn every shot. Write

```math
 u=(1-q)^m,\qquad v=\Re(1-q+iq)^m,\qquad p=u/(u-v).
```

Here $i$ denotes the imaginary unit. We have $`v\lt0`$. Indeed $`x=3/(m-3)\le1/3`$, so $`m\arctan x`$ lies between $`m(x-x^3/3)\ge 3(1-1/27)`$ and $`mx\le4`$, strictly inside $`(\pi/2,3\pi/2)`$. Thus $`0\lt p\lt1`$ and $`(1-p)u+pv=0`$.

Give $W$ values $`+1,-1`$ with probability $`p/2`$ each and zero otherwise. Given $W$, generate independent bits in the block with

```math
 \mathbb E[(-1)^{X_j}\mid W]=
 \begin{cases}W&\text{on marks},\\[0pt]dW&\text{elsewhere}.\end{cases}
```

The noisy signs have mean $`dW`$ and are independent conditional on $W$, regardless of the actual marks. On three reserved noiseless sites independently choose a count uniformly in $`\{0,1,2,3\}`$ and use that many leading ones. Fill other spare sites with zeros. Write $`B_z`$ for the full clean base law. The full noisy base law $Q$ is identical for all indices and is a product across the blocks and reserve.

Let $`\psi(x)=i^{|x|}`$ and take two alternatives with clean densities $`1\pm\Re\psi(X)`$ relative to $`B_z`$. These are nonnegative and normalized by the uniform reserve phase. Each uses the actual flips at layout $`\pi_z`$. Under the base, $`\mathbb E\Re\psi(X)=0`$ and $`\mathbb E(\Re\psi(X))^2=1/2`$. Thus the clean count statistic $`\cos(\pi |X|/2)`$ has expectations $`\pm1/2`$ on the alternatives. The required estimation accuracy determines the sign since expectation of this bounded statistic changes by at most twice the TV error.

## Orthogonality survives the edits

For a block with actual marked subset $C$, under its base joint law define

```math
 g_C(y)=\mathbb E[i^{|X_{\rm block}|-|Y_{\rm block}|}\mid Y_{\rm block}=y].
```

Use the same noisy block marginal for all $C$. We have $`|g_C|\le1`$ and $`g_\varnothing=1`$. If $`|C|=a`$, averaging the per-flip phase conditionally on $W$ gives

```math
 \mathbb E g_C=(1-p)(1-q)^a+p\Re(1-q+iq)^a .
 \qquad (3)
```

In fact a flip changes the ratio phase by $`-i(-1)^{X_j}`$, and the two nonzero signs have equal probability. The expression vanishes when $`a=m`$. Since both bases in (3) have modulus at most one and distance at most $`2q`$ from one, telescoping powers gives $`|\mathbb E g_C|\le 2q(m-a)`$. For any other subset $D$, the ratio phase is one unless there is a flip, hence $`\mathbb E|g_D-1|\le2q|D|`$. In particular

```math
 \left|\mathbb E g_C\overline{g_D}\right|
 \le 2q(m-|C|+|D|)\le12\tau
 \quad\text{if }m-|C|,|D|\le\tau m .
 \qquad (4)
```

This argument allows overlapping subsets.

Let $`G_z`$ be the product of these conditional factors over all blocks of layout $`\pi_z`$. The noisy densities relative to $Q$ are $`1\pm H_z`$ with

```math
 H_z(Y)=\mathbb E_{B_z}[\Re\psi(X)\mid Y]
       =\Re\big(\psi(Y)G_z(Y)\big).
```

The conditional expectation uses the actual readout on the base. The exact factorization follows from independence across blocks and the noiseless reserve. Each of the $`k/4`$ or more good differing groups in (2) has a block bearing the first target’s label. In that block the first layout has at least $`m-\tau m`$ marks and the second at most $`\tau m`$. Apply (4) on those blocks, using one as the bound elsewhere. The common reserve phase has mean square zero in the complex sense, so

```math
 \left|\mathbb E_Q H_z H_{z'}\right|
 =\tfrac12\left|\Re\,\mathbb E_Q G_z\overline{G_{z'}}\right|
 \le(16\tau)^{k/4}=L^{-k}\qquad(z\ne z').
 \qquad (5)
```

In the equality, the term containing $`\psi(Y)^2`$ vanishes by averaging the reserve while all other sites are fixed. This step keeps the real test functions and allows arbitrary measurements of the entire word.

## From one record to the whole adaptive transcript

For real coefficients $`b_z`$, (5), $`|H_z|\le1`$ and $`|\mathcal Z|\le L^k`$ imply

```math
 \mathbb E_Q\left(\sum_z b_z H_z\right)^2
 \le \sum_z b_z^2+L^{-k}\left(\sum_z|b_z|\right)^2
 \le2\sum_z b_z^2 .
```

Fix a Boolean map and let $`I_o`$ be the indicator of each possible joint cell of count and bit. Set $`b_z=\mathbb E_Q I_o H_z`$. Expanding the nonnegative mean square of $`\sum_z b_z H_z-2I_o`$ gives $`\sum_z b_z^2\le 2Q(o)`$. For either alternative the record TV from the common base is $`d_z(f)=\tfrac12\sum_o|\mathbb E_Q I_o H_z|`$. Cauchy–Schwarz on at most $`2(n+1)`$ cells gives

```math
 \sum_z d_z(f)^2\le n+1.
 \qquad (6)
```

Choose $z$ uniformly once, independently of all learner coins. Compare a run under each sign with a reference run on iid words of law $Q$. The header is common, so the reference path selects maps independently of $z$. In all three runs include the independent tape and disclose $z$ and the exact rates to the final decoder. Fixing tape and index, for past masses $p,q'$ under a real run and the reference and next-record distributions $u',v'$ there, use

```math
 \|p u'-q'v'\|_1\le |p-q'|+q'\|u'-v'\|_1 .
```

Sum over histories and iterate as in [the late calibration comparison (8)](j20-timing-late-calibration.md#why-adaptive-learning-cannot-remove-the-bound), which has an [independent check](j20-check-late-calibration.md) at `2b179d767`. Each conditional map on the reference path is fixed before averaging over indices. By (6) each real joint law is within $`M\sqrt{(n+1)/|\mathcal Z|}`$ TV of the reference. Successful sign determination under both alternatives implies that their joint TV is at least $`1/3`$, hence

```math
 |\mathcal Z|\le36M^2(n+1).
 \qquad (7)
```

This contradicts (2) for sufficiently large $n$ by the choice of $L$. Therefore (1) fails. Since $`s=\Theta(n/L)`$ and $L$ is fixed given $c,P$, the advice length is at least a positive constant times $n$. The choice of the packing, block structure and preparations depends on the deterministic message rule, with the entire hard family fixed before the learner’s fresh coins. The argument does not bound policies that see the layout before choosing measurements.

## Comparison at matched accuracy

A direct deterministic upper bound uses $`O_c(n\log n)`$ advice bits. Round down each inverse strength $`q_j/(1-2q_j)`$ on the grid of step $`1/(128n)`$. The largest strength is at most $`n^c`$, so fixed-width indices suffice. By [the signed composition formula (1)](j20-timing-calibration-advice.md#a-composition-bound-for-random-inverses) each residual is now an actual flip of probability at most $`1/(128n)`$. Thus the corrected mean histogram is within $`1/128`$ TV of the target by a union bound, uniformly over preparations. Rounding down keeps the proxy contrast product at least $`n^{-c}`$. The [same parity sampler](j20-timing-calibration-advice.md#using-the-message-on-every-shot) with $`\lceil128^2(n+1)n^{3c}\rceil`$ shots has expected sum error at most $`1/128`$ around this corrected mean. Projection onto histograms makes the expected TV from that mean at most $`1/128`$. The triangle inequality and Markov give the requested success. There is no claim of optimal logarithmic factors.

In contrast, fixing the preparation **before** the random calibration message allows the polylogarithmic upper bound in `c3e5ae5f2`. There independent rounding keeps the expected conditional bias small for each fixed preparation. The latent laws in this lower bound align to a block structure selected inside one common message class. A guarantee uniform over all later preparations cannot discard an exceptional preparation for a realized message. This explains why simply fixing a successful seed for each individual law gives no reusable deterministic description.

[Bravyi et al. v2, Lemma 1 and Section III](https://arxiv.org/pdf/2006.14044v2#page=3) retain all individual site outcomes. [Section V](https://arxiv.org/pdf/2006.14044v2#page=5) also permits calibration measurements on known preparations. Here all rates are already known to the sender. The price concerns communicating them early enough for one-bit measurements. The [previous lower bound](j20-timing-late-calibration.md) hides only logarithmically many strongly noisy sites. That placement can be described in polylogarithmic bits. The present family uses a linear number of weak sites and preparations with correlated signs. No claim is made about restricted preparations or hardware.

## Exposure and checks

I knew the late and randomized proofs. The prediction was failure by alignment with unresolved weak sites. A preliminary exact projection test using many labels would require a large fully realized Cartesian subfamily. The proof uses distance to a dense class and tolerates edits instead. I searched the local archive for `"calibration" "shattering"` in notes, and compared distributed readout, compressed calibration, multivalued shattering and Hamming transport. I found no direct prior resolution. Independent verification and priority remain open.

[Python](j20-timing-fixed-calibration.py) checks the latent mixing weights with Gaussian integers for 501 block sizes. It computes the conditional phases by summing the three latent posterior masses in 1,352 observed weight classes. Sixteen of the twenty block comparisons give nonzero correlations, checking the need to control edits. The small packing example uses 6,561 cyclic relabelings of eight buckets of size three and a class of 1,458 layouts. The best relabeling places 72 of 81 targets within one edit and greedily packs 18 with distinct nearest layouts. This finite test exercises the averaging step outside the asymptotic constants.

[Lean](j20-timing-fixed-calibration.lean) checks the mixing weight, common conditional mean, surviving group count, off-diagonal estimate, finite Gram quadratic inequality and scalar cell deduction. These six results use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The transport application, latent distribution, phase identity, correlation product, transcript and asymptotic arguments remain hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-fixed-calibration.py
p="$PWD/metrics/information-dec20b/j20-timing-fixed-calibration.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
