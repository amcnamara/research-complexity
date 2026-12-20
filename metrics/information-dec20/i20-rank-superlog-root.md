# Sharp logarithmic threshold for approximating with the nonnegative square-root tensor

RANK · `i20-rank-superlog` · 20 December 2026 · [logarithmic upper](i20-rank-lifts-nonnegative.md) at `98af541fc` · [signed versus unsigned arguments](i20-synth-amplitude.md) independently checked at `f73f48262`

## Statement

For a probability law $Q$ on ordered finite alphabets define the **canonical amplitude** to be its entrywise nonnegative square root $`\sqrt Q`$. The following statements concern the ordinary matrix ranks of this amplitude at all full prefix cuts.

- If every cut of $P$ has nonnegative rank $`O(\log N)`$, the **squared singular-value tails** of $`\sqrt P`$ can be made to sum to arbitrarily little at polynomial rank by [the triangular multiplier estimate](i20-rank-lifts-nonnegative.md). Rounding then gives a nearby law with a small **signed** amplitude. It does not by itself produce a nearby law with small exact canonical ranks.
- For **any** allowance growing faster than $`\log N`$, along a subsequence if necessary, strictly positive binary laws $P$ with nonnegative ranks within the allowance can defeat this tail test. In fact for every fixed TV tolerance below one, **every** nearby law $Q$ has large canonical tails on many cuts. Even grouping logarithmic stretches cannot repair the test.
- The laws constructed below have exact small **classical** generators. In particular this gives no quantum memory lower bound. It locates the threshold for a uniform guarantee using summed canonical tails.

## A sparse product mixture

Take integers $`m\ge h\ge4`$, put $`r=mh`$ and $`\theta=h^{-1/2}`$. On each half of a block use a binary array $x$ or $y$ with $m$ rows of length $h$. Let $\mu$ be the product of independent Bernoulli $`\theta`$ laws on one array. Put

```math
F(x,y)=\mu(x)\mu(y)\frac{1+\sum_{a=1}^m\sum_{i=1}^h x_{ai}y_{ai}}{1+m}.
\qquad (1)
```

Read all of $x$ and then all of $y$. Normalization follows from $`r\theta^2=m`$. The block is a mixture of $r+1$ product laws on individual bits. With weight $`1/(1+m)`$ use the base product. For each index $(a,i)$ give weight $`\theta^2/(1+m)`$ to the product conditioned to have those two matching bits equal to one. Sampling the index and retaining it through the block uses at most $`r+1`$ labels. This proves the nonnegative rank bound at every cut, including cuts inside either array.

## A large scalar compression

For $`v\in\mathbb R^h`$ with $`\sum_i v_i=0`$, form the contrast of a single row

```math
L_v(x_a)=\frac{\sum_i v_i x_{ai}}{\sqrt{\theta(1-\theta)}} .
```

The contrasts have zero mean and $`\mathbb E_\mu L_v L_w=v\cdot w`$. Take an orthonormal basis of the sum-zero space. Products of one basis contrast per row times $`\sqrt{\mu(x)}`$ are orthonormal in the ordinary Euclidean space of strings. Use the same subspace on the right. Its dimension is $`M=(h-1)^m`$.

The compression of the nonnegative amplitude $`\sqrt F`$ onto these subspaces is a **scalar times the identity**. To compute it use the elementary Laplace identity from [the upper estimate](i20-rank-lifts-nonnegative.md#square-root-of-a-simplex-pairing). The constant term of the integral vanishes under the contrasts. Set $`z=1-e^{-t}`$ and $`D=1-\theta^2 z`$. On a single row, exponential tilting by $`e^{-t \sum_i x_i y_i}`$ factors over the independent pairs. For one pair the expectations of this tilt, the tilt times either bit, and the tilt times the bit product are respectively

```math
D,\qquad A=\theta(1-\theta z),\qquad B=\theta^2(1-z).
```

In the row bilinear form between two unnormalized contrasts, diagonal coefficients are $`BD^{h-1}`$ and off-diagonal coefficients $`A^2D^{h-2}`$. The zero coordinate sums leave their difference times $`v\cdot w`$. Since $`BD-A^2=-\theta^2(1-\theta)^2z`$, after normalizing the contrasts the row factor becomes

```math
-\theta(1-\theta)z D^{h-2}\,(v\cdot w).
```

Multiplying over rows, the scalar of the full compression has sign $`(-1)^{m+1}`$ and magnitude

```math
\lambda=\frac{1}{2\sqrt{\pi(1+m)}}\int_0^\infty
e^{-t}\big(\theta(1-\theta)zD^{h-2}\big)^m t^{-3/2}\,dt .
\qquad (2)
```

This integral converges since $z$ vanishes linearly at zero. All compressions are finite sums. The exponential in front comes from the additive one in (1).

On $`1\le t\le2`$ one has $`z\ge1/2`$, $`1-\theta\ge1/2`$ and $`D^{h-2}\ge(1-1/h)^{h-2}\ge1/4`$ by $`\log(1-u)\ge-u/(1-u)`$. Therefore

```math
\lambda\ge\frac{1}{128\sqrt{1+m}}\left(\frac{1}{16\sqrt h}\right)^m.
```

Here $`e^{-2}2^{-3/2}/(2\sqrt\pi)\gt1/128`$. By the singular-value variational principle the largest $M$ singular values of $`\sqrt F`$ are each at least $`\lambda`$. Indeed the compression already has this minimum norm on an $M$-dimensional subspace. Thus the squared tail at any rank $`d\le M/2`$ satisfies

```math
\tau_d(\sqrt F)\ge (M/2)\lambda^2
\ge\frac{1}{32768(1+m)}\left(\frac{3}{1024}\right)^m
\ge 2^{-16m}.
\qquad (3)
```

For the last inequality use $`3/1024\ge2^{-9}`$ and $`1+m\le 2^m`$ with $`m\ge4`$. This is a high multiplicity of small singular values even though the **probability** table admits a short product mixture.

## Amplification on the physical bit order

Use $`J=2^{20m}`$ independent blocks. The length is $`N=2mhJ`$. The mixture index is refreshed between blocks, so all cut nonnegative ranks and the number of paid classical labels are at most $`mh+1`$ throughout.

Following [the block contraction argument](i20-synth-amplitude.md), for any vector $\phi$ of ranks at most $`M/2`$ at the **block midpoints**,

```math
|\langle\phi,(\sqrt F)^{\otimes J}\rangle|
\le \|\phi\|_2(1-2^{-16m})^{J/2}
\le \|\phi\|_2\exp(-2^{4m-1}).
\qquad (4)
```

Indeed contract one whole block with $`\sqrt F`$, leaving all later coordinates free. With each later basis string fixed, the current block slice has midpoint rank at most $`M/2`$. Its inner product with $`\sqrt F`$ is at most its norm times the square root of the leading squared singular mass, by projecting onto its column space. Square and sum over later strings. Contractions on the left cannot increase ranks of later cuts, so iterate. Additional independent fair padding on the right can be contracted at the end with operator norm one.

Let $`P=F^{\otimes J}`$, allowing this padding. At fixed $`\mathrm{TV}(P,Q)\le\eta\lt1`$, the canonical amplitude has overlap at least $`1-\eta`$ with $`\sqrt P`$. Thus by (4) at least one midpoint of $`\sqrt Q`$ has rank exceeding $`M/2`$ for large $m$.

More strongly take any list of proper cuts of maximum gap $g$, including endpoints for measuring gaps. Take a desired truncation rank $d$. For an integer $`k\ge1`$ satisfying $`2^{kg}d\le M/2`$, one has

```math
\sum_{t\ \mathrm{listed}}\tau_d(\sqrt Q,t)
\ge k\big(1-\eta-\exp(-2^{4m-1})\big)_+^2 .
\qquad (5)
```

Keep every $k$-th listed cut with the cheapest residue class of squared tails. Its sum is at most the left side divided by $k$. [Nested projection](i20-synth-realization.md#rounding-unrelated-spaces) of $`\sqrt Q`$ into spaces of rank at most $d$ there gives an unnormalized $\phi$ of norm at most one with squared error bounded by that retained sum. Every midpoint has rank at most $`2^{kg}d`$ for $\phi$, since the previous retained cut or start is at most $kg$ bits away. Combining (4) and the triangle inequality for the overlap gives (5). In particular for $`g=O(m)`$, $`d=2^{O(m)}`$ and $`h\to\infty`$ one can take $`k=\lfloor m\log_2(h-1)/(2g)\rfloor`$. The lower bound then diverges.

## Rank allowances

For any horizon allowance $R_L$ with $`R_L/\log L\to\infty`$ on a subsequence, take

```math
m=\left\lfloor\frac{\log_2 L}{22}\right\rfloor,\qquad
h=\min\left(m,\left\lfloor\frac{R_L-1}{m}\right\rfloor\right).
```

Then $h$ tends to infinity, the construction fits within $L$ sites for large $L$ and $`mh+1\le R_L`$. Pad by independent fair bits. This proves the claimed failure for any superlogarithmic allowance, with $`h=m`$ giving an example at logarithmic-squared order. By choosing a single latent index per block these laws are nevertheless generated exactly with $`O((\log L)^2)`$ paid labels. Thus removing the signs or local purification choices from the representation can fundamentally change the test. Whether the general logarithmic-squared nonnegative rank promise forces polynomial **physical** quantum dimension requires a different argument.

## Verification

This is a hand proof. [Lean](i20-rank-superlog-root.lean) verifies `RankNNRoot.tilt` and `contrast` for the tilted moment subtraction and the cancellation against zero-sum vectors. Both report `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-rank-superlog-root.py) tests 510 rational tilt identities, 508 parameter values for the last numerical tail estimate, and four small compression examples. The latter test the exact compression formula at sizes below the asymptotic range. The largest observed Frobenius discrepancy between direct compression and the integrated scalar matrix was below $`10^{-12}`$ using a log integration interval $`[-90,8]`$. The shorter interval starting at $`-50`$ cut off too much of the integral for the one-row control. No large physical horizon is simulated.

```sh
python3.13 -B metrics/information-dec20/i20-rank-superlog-root.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-superlog-root.lean)
```
