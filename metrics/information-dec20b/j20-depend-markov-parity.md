# A fair triple marginal can hide linear communication cost

DEPEND · j20-depend-markov-parity · 21 December 2026 · start `3f10ea8ac`. Short transfer from the product bounds and general soft covering. Hand proof with finite checks and partial Lean verification. No priority claim.

## Decision

Let $`S_i`$ be a stationary fair sign chain with flip probability $`(1-\rho)/2`$, where $`0\lt \rho\lt 1`$. Given all signs, draw the $n$ visible triples independently and uniformly within their prescribed parities, even corresponding to positive. The known request is this one word law $`P_n`$. Each triple by itself is uniform on all eight letters.

A private encoder draws a label from a list of size $M$. The decoder receives only the label and privately samples a word from a law in the closure of the family proportional to $`\exp H`$ on all $`3n`$ visible bits with $H$ an arbitrary real quadratic. This allows every pair across triples. No hidden bits within a component, observations or shared randomness. Parameter descriptions and computation are free. This is exactly the mixture experiment by using the mixture weights as label probabilities. Charge $`\lceil\log_2 M\rceil`$ bits. Use whole-word TV at most $`1/8`$, or any fixed tolerance strictly between zero and one.

Let $`L(\rho),B(\rho)`$ be the liminf and limsup of optimal bits per triple as $`n\to\infty`$. Then $`L(\rho)\gt 0`$ and

```math
\frac{3}{16\ln 2} \le \liminf_{\rho\downarrow0}\frac{L(\rho)}{\rho} \le \limsup_{\rho\downarrow0}\frac{B(\rho)}{\rho} \le \log_2(64/20). \qquad (1)
```

Thus the weak dependence price is linear. At zero dependence one uniform component suffices. The limits are ordered with length first. The prediction was this linear order after exposure to the suggested alternating conditioning, the representation by independent decisions to copy along an edge, the [weak-bias reduction](../information-dec20/i20-mix-weak.md) and the [positive product price](j20-depend-parity-interior.md) at `80bd3a254`. A representation of smaller order or a superlinear lower cost would have falsified it. Independent concatenations multiply lists and add at most their TV errors. The chain itself is treated without cutting it into independent words.

## Alternating conditioning

Use natural logs except where indicated and put

```math
g(t)=\tfrac{1+t}{2}\ln(1+t)+\tfrac{1-t}{2}\ln(1-t),\quad \theta=\tfrac{1+\rho^2}{2},\qquad m=\tfrac{2\rho}{1+\rho^2}.
```

Pin odd-indexed triples. An internal even site with neighbor signs $`a,b`$ has sign weights $`(1+\rho a s)(1+\rho b s)`$ for $`s=\pm1`$. The even sites are conditionally independent. Where $`a=b`$ the sign mean is $`a m`$. Otherwise it is zero. Also pin every even triple except the internal sites with equal neighbors. This rule depends just on the pinned data. After flipping one bit where needed, the remainder is iid with sign mean $m$ and uniform within parity. The active count $r$ is binomial with parameters $`\lfloor(n-1)/2\rfloor`$ and $`\theta`$, since adjacent sign ratios are independent and these tests use disjoint pairs of ratios.

Let a mixture $Q$ have overlap $`\omega=\sum_x\min(P_n(x),Q(x))`$ with $`\ln(1/\omega)=o(n)`$. For any fixed small $`\delta\gt 0`$, the records with $`r\lt (\theta/2-\delta)n`$ cost exponentially small target probability. For each record with both weights positive the local contribution to overlap is at most the geometric mean of its two weights times the conditional affinity. These geometric means sum to at most one by Cauchy. Records of zero weight for either side contribute zero. Thus some remaining record has conditional affinity at least $`\omega/2`$ for large $n$, hence conditional overlap at least $`\omega^2/8`$ by Cauchy applied to the minimum and maximum densities. The proposal conditional is a mixture of at most $M$ components of the same kind, since pinning and flipping preserve quadratic closure on positive sections. No marginal closure is required.

For this product section write $P$ for its target and $z$ for its overlap with the conditional mixture. Normalize the pointwise minimum by $z$ and include the mixture posterior label $J$. Its word law $R$ satisfies $`D(R\Vert P)\le\ln(1/z)=o(r)`$, and the average divergence of $`R_{X\mid J}`$ to the corresponding component is at most the same bound by the chain rule. Since $P$ is a product the sum of the marginal divergences is $`o(r)`$. Pinsker and Cauchy therefore give expected total parity $`rm+o(r)`$ under $R$. The log target is affine in that sum at fixed $`m\lt 1`$, so $`H(R)=r(\ln8-g(m))+o(r)`$.

Apply the [three-eighths bound and tilted-prefix comparison](../information-dec20/i20-check-positive.md#why-the-comparison-survives-small-divergence-per-triple) from `ee5264e06` and [MIX](../information-dec20/i20-mix-weak.md) at `1596672cf`. These supply $`H(X\mid J)+(3/8)rm\le r\ln8+o(r)`$ under the stated average divergence assumption. Thus $`\ln M\ge r(3m/8-g(m))+o(r)`$. For positivity even where this expression loses power, [the product affinity bound (1)–(2)](../information-dec20/i20-mix-order.md#product-lemma) gives $`\ln M\ge 2r\kappa+2\ln z`$ with

```math
s=(1-m)/8,\qquad D_*=4\ln((1+m)/(1-m)),\qquad \kappa=\frac{s}{16}\left(1-\frac1{\cosh(D_*/2)}\right)\gt 0 .
```

Send $`\delta`$ to zero to obtain $`L(\rho)\ln2\ge(\theta/2)\max\{3m/8-g(m),2\kappa\}`$. Below this bound by a fixed positive gap the overlap decays exponentially, since otherwise there is a subsequence with sublinear negative log overlap. As $`\theta m=\rho`$ and $`g(m)=O(m^2)`$ at zero, this proves the left side of (1).

## Sampling from a short list

Independently keep each path edge with probability $`\rho`$ and give each resulting connected component an independent fair sign. This gives the chain directly by copying the current sign on a kept edge and refreshing uniformly otherwise. Construct a random visible quadratic law as a product across these clusters.

- Leave singleton triples uniform.
- On a two-site cluster, the desired six bits are uniform on even parity. The set of six-bit words with exactly three ones is a quadratic face exposed by minus the squared count discrepancy. Translate it by a uniform odd word under bitwise exclusive or. The conditional law uniform on this translated face has size $`20`$ and its average is uniform on even words.
- On each longer cluster choose its shared fair sign. On every triple independently translate the three words of weight one by a uniform word of the parity needed to reach that sign. Again the face is quadratic and the average is uniform within the sign.

Hence the mean law is exactly $`P_n`$. Let $A$ be the number of two-site clusters and $D$ the number of sites in longer clusters. For a random list entry $q$ and its sample $X$, writing $`S_i`$ for the resulting signs, the information density is

```math
\ln\frac{q(X)}{P_n(X)} =A\ln(64/20)+D\ln(8/3)-  \sum_{i=1}^{n-1}\ln(1+\rho S_i S_{i+1}).
```

Indeed $`P_n(x)=8^{-n}\prod_i(1+\rho S_i S_{i+1})`$. By independence of edge choices and bounded range of the local tests for singleton and two-site clusters, $`A/n`$ converges in probability to $`a=\rho(1-\rho)^2`$ and $`D/n`$ to $`d=1-(1-\rho)^2-2a=3\rho^2-2\rho^3`$. The sum divided by $n$ converges to $`g(\rho)`$ by the iid sign ratios. These convergences hold jointly by a union bound.

[Cuff, Corollary VII.2, equation (106)](https://arxiv.org/pdf/1208.4415#page=16) applies to the general channel from a random entry to its sample at each length. At threshold $`\tau`$ it bounds expected TV of the equal mixture of $M$ iid entries by the upper information-density tail plus a constant times $`\sqrt{e^\tau/M}`$ in natural units. Choose $`\tau/n`$ strictly between the probability limit above and the proposed log rate. Thus deterministic lists suffice with vanishing TV at every rate strictly above the information-density limit. In particular

```math
B(\rho)\ln 2\ \le\ a\ln(64/20)+d\ln(8/3)-g(\rho).
```

The decoder gets only the index in this fixed list. It never needs a separate description of the random edge set. This proves the right side of (1).

## Scope and checks

The short transfer uses an existing arbitrary-channel upper theorem and the repository product converse. The latter was previously applied under a reverse second moment cap. Here a conditional overlap posterior gives its small-divergence premise at fixed TV. The exact iid computation at odd probability $`1/8`$ concerns a different distribution. No exact coefficient in (1), efficient procedure, simultaneous small-bias length limit or unrestricted simulation model follows.

The [finite replay](j20-depend-markov-parity.py) checks 664 face translations, 2,040 sign words and 960 conditional sections with rational arithmetic. The [Lean replay](j20-depend-markov-parity.lean) checks the bridge identity, constants and label arithmetic with Lean 4.19.0 at trust zero. The probabilistic arguments and dependencies remain by hand. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-markov-parity.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-markov-parity.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
