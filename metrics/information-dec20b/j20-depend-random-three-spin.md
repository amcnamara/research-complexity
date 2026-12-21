# A typical weak Gaussian three-spin law needs exponentially many quadratic components

DEPEND · j20-depend-random-three-spin · 21 December 2026 UTC · start `f7eebe33f`. Hand proof with finite checks and a Lean proof of the finite box inequality. Independent review and priority open.

## Quenched decision

For $`n\ge6`$, write $U$ for uniform measure on the sign cube. Take independent standard Gaussians $`G_e`$, one per unordered triple $e$ of **distinct** sites. Set $`x_e=\prod_{i\in e}x_i`$ and

```math
 H(x)=\frac{\beta}{n}\sum_e G_e x_e,\qquad  v=\frac{\beta^2}{n^2}\binom n3,\qquad  Z=\mathbb E_U e^{H(x)},\qquad  P(x)=2^{-n}e^{H(x)}/Z .
```

Draw the disorder once and make it known to the encoder and decoder. The encoder chooses one of $M$ labels, paying $`\lceil\log_2 M\rceil`$ fixed bits. The decoder uses independent private randomness to draw a full word from the indicated visible quadratic Gibbs law, with arbitrary fields and all pair terms, or a limit. No shared random seed, additional hidden spins or support requirement. Computation, storage and coefficients are free. In particular every component and every weight of the resulting mixture $Q$ may depend on all the couplings.

**For $`0\lt \beta\le1/16`$ and $`v\to\infty`$, with probability $`1-\exp(-\Omega(v))`$ over the disorder, simultaneously for every such mixture,**

```math
 \ln M\le v/32\quad\Longrightarrow\quad  1-\mathrm{TV}(P,Q)\le \exp(-v/64). \qquad (1)
```

Thus for any sufficiently small fixed positive $`\beta`$ the log count at whole-word TV $`1/8`$, or any fixed tolerance strictly between zero and one, is $`\Theta(n)`$ with exponentially high probability. Point masses give the upper bound. In the vanishing regime (1) gives a lower bound only. Here the largest individual coefficients are typically $`O(\beta\sqrt{\ln n}/n)`$ by a union bound, so the disjoint matching estimates in [the sparse calculation](j20-depend-sparse-weak.md) alone cannot certify this extensive cost.

My prediction used the agreement split of [the two-copy inequality](../information-dec20/i20-mix-positive.md) at `5fc541532`, its use at `f318767b7` and the assigned suggestion of a cross-energy witness. Averaging a fourth moment under fair signs controls all agreement masks together. The order of composition matters. Replicate a **single** quadratic component for the estimate and sum over labels only at the end. Independent target copies multiply affinities, while two different proposed components need not admit the split.

## A deterministic test uniform over every rival

Write $`\mathcal A(P,q)=\sum_x\sqrt{P(x)q(x)}`$ for affinity. Take a positive quadratic law $q$ with density $`d=2^n q`$ relative to $U$. For two independent fair words $`x,y`$, their agreement mask $`z=xy`$ (coordinatewise multiplication) is uniform and independent of $x$. Put $`A=\{i:z_i=1\}`$, $`B=\{i:z_i=-1\}`$, $`x=(a,b)`$ on these sectors. At a fixed mask we have

```math
 \sqrt{d(x)d(zx)}=f_z(a)g_z(b),\qquad  M_z(a,b)=\exp\left(\tfrac12[H(x)+H(zx)]\right)  =\exp\left(\frac{\beta}{n}\sum_{e:z_e=1}G_e x_e\right).
```

The first identity holds because every crossing pair cancels when the two identical log scores are added. The surviving cubic interactions in the second identity lie wholly in $A$ or have one site in $A$ and two in $B$.

Take independent fair $`a,a'`$ on $A$ and $`b,b'`$ on $B$. Use the convention of a single empty assignment on an empty sector. Define

```math
 B_z=\mathbb E_{a,a',b,b'} M_z(a,b)M_z(a',b)M_z(a,b')M_z(a',b'),  \qquad \mathcal B=\mathbb E_z B_z .
```

Then

```math
 Z\mathcal A(P,q)^2=\mathbb E_z\mathbb E_{a,b}M_z(a,b)f_z(a)g_z(b)  \le \mathcal B^{1/4}. \qquad (2)
```

Indeed Cauchy in $a$ bounds the squared inner average by $`\mathbb E f_z^2`$ times

```math
 \mathbb E_{b,b'} g_z(b)g_z(b')\mathbb E_a M_z(a,b)M_z(a,b')  \le (\mathbb E g_z^2) B_z^{1/2},
```

using Cauchy again in $`(b,b')`$. The raw finite-sum version is [ThreeSpin.box](j20-depend-random-three-spin.lean). Now $`\mathbb E_z[(\mathbb E f_z^2)(\mathbb E g_z^2)]=\mathbb E_{x,y}d(x)d(y)=1`$. Apply Cauchy in $z$ and Jensen to get (2). The bound extends by continuity to all limit laws. The right side and $Z$ depend on the target alone. This removes any need to discretize an unbounded parameter space or take a union bound over components.

## The four corners under Gaussian disorder

For each site take an independent fair mask bit and two independent fair signs, representing its original and primed values. These $n$ independent records generate $`z,a,a',b,b'`$. In the sum of the four log entries for $`B_z`$, let $`c_e`$ be the coefficient of $`\beta G_e/n`$. Then $`|c_e|\le4`$ and the possibilities for a fixed triple are

| Placement | Probability | Coefficient | Conditional mean square |
| --- | ---: | --- | ---: |
| All in $A$ | $`1/8`$ | $`2(a_e+a'_e)`$ | $8$ |
| $i$ in $A$, $`j,k`$ in $B$ | $`3/8`$ | $`(a_i+a'_i)(b_j b_k+b'_j b'_k)`$ | $4$ |
| Odd number in $B$ | $`1/2`$ | $0$ | $0$ |

In particular $`\mathbb E c_e^2=5/2`$. The mixed row gives a loss because its four corner products can cancel in either independent part. Integrate the Gaussian variables first. Independence of distinct couplings gives

```math
 \mathbb E_G\mathcal B=\mathbb E\exp(F),\qquad  F=\frac{\beta^2}{2n^2}\sum_e c_e^2,\qquad  \mathbb E F=5v/4 .
```

Changing one site record changes $F$ by at most $`16\binom{n-1}{2}\beta^2/(2n^2)\le4\beta^2`$. Reveal the records successively. Each conditional mean increment has conditional range of length at most this bound, so Hoeffding's lemma gives

```math
 \ln\mathbb E_G\mathcal B\le5v/4+2n\beta^4\le11v/8,  \qquad  \Pr_G\{\mathcal B\gt e^{3v/2}\}\le e^{-v/8}. \qquad (3)
```

Here $`v\ge n\beta^2/12`$ and $`\beta^2\le1/256`$. The last step is Markov. The calculation averages **all** mask sizes, including highly unbalanced ones.

## The normalization and the price

We have $`\mathbb E_G Z=e^{v/2}`$. For a uniform mask $z$ put $`s=\sum_i z_i`$. The exact distinct-site identity is $`6\sum_e z_e=s^3-(3n-2)s`$ by expanding the cube. Thus

```math
 \frac{\mathbb E_G Z^2}{(\mathbb E_G Z)^2}  =\mathbb E_z \exp\left(\frac{\beta^2}{n^2}\sum_e z_e\right)  \le e^{\beta^2/2}\mathbb E_z \exp(\beta^2 s^2/(6n))  \le \frac{e^{\beta^2/2}}{\sqrt{1-\beta^2/3}}\le 2 .
```

For the first inequality use $`|s|\le n`$. For the second, write the exponential of the square as a scalar standard Gaussian moment with argument $`\beta s/\sqrt{3n}`$. For fixed Gaussian value $g$ the fair-sign average is $`\cosh(\beta g/\sqrt{3n})^n\le e^{\beta^2g^2/6}`$. Cauchy on the upper half of the first moment now gives $`\Pr(Z\ge e^{v/2}/2)\ge1/8`$.

To upgrade this to high probability, let $`L(G)=\ln Z`$. Its gradient entries are $`\beta\mathbb E_P x_e/n`$, giving squared norm at most $v$. Here is a direct concentration argument. For independent standard Gaussian vectors $`G,G'`$ interpolate by $`G_\theta=G'\cos\theta+G\sin\theta`$ on $`[0,\pi/2]`$. At each fixed angle the derivative is a standard Gaussian vector independent of $`G_\theta`$. Jensen first in $`G'`$ and then over the uniform angle gives for real $t$

```math
 \mathbb E e^{t(L(G)-\mathbb E L)}  \le \mathbb E e^{t(L(G)-L(G'))}  \le \mathbb E_{\theta,G,G'} e^{(\pi t/2)\nabla L(G_\theta)\cdot G'_\theta}  \le e^{\pi^2 t^2 v/8}.
```

Here $`G'_\theta`$ denotes the angular derivative. Each one-sided tail at distance $`u\gt 0`$ is bounded by $`\exp(-2u^2/(\pi^2v))`$. The probability $`1/8`$ above forces $`\mathbb E L\ge v/2-\ln 2-\pi\sqrt{v\ln(8)/2}`$. For sufficiently large $v$ this is at least $`15v/32`$. The lower tail gives

```math
 \Pr_G\{\ln Z\lt 7v/16\}\le e^{-v/(512\pi^2)} . \qquad (4)
```

On the joint good event from (3) and (4), (2) yields $`\mathcal A(P,q)^2\le e^{3v/8-7v/16}=e^{-v/16}`$. For $`Q=\sum_{j=1}^M\lambda_j q_j`$, subadditivity of the square root followed by Cauchy gives

```math
 1-\mathrm{TV}(P,Q)\le\mathcal A(P,Q)  \le\sum_j\sqrt{\lambda_j}\,\mathcal A(P,q_j)  \le\sqrt M\, e^{-v/32}.
```

This proves (1) with the stated order of quantifiers.

## Matched comparison with parallel sampling

[Anari, Das and Haqi, APPROX/RANDOM 2026, paper 71](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.71/LIPIcs.APPROX-RANDOM.2026.71.html), equation (2), use the coefficient $`\beta_p\sqrt{p!}/n^{(p-1)/2}`$ on unordered distinct $p$-subsets. Take zero field, highest order three, $`\beta_2=0`$ and $`\beta_3=\beta/\sqrt6`$. The law is exactly the one here. In checking finite-size moments use that displayed Hamiltonian. The subsequent shorthand covariance $`n\xi(s/n)`$ omits the distinct-index correction $`-\beta^2(3n-2)s/(6n^2)`$ in this convention.

Theorems 1 and 7 there supply an approximate draw at whole-word TV $`1/8`$ in $`O(n^{1/3}\mathrm{polylog}(n))`$ parallel time with polynomial work, with exponentially high probability, provided $`\beta_3\sqrt{27\ln 3}`$ is within their high-temperature constant. Take a sufficiently small fixed positive $`\beta`$ meeting both restrictions. On a common event of exponentially high probability, their sampling guarantee holds and every one-label selection of a visible pairwise law requires exponentially many choices at that same TV. Their sampler uses successive conditional updates. The price here applies to replacing that access with one selection from a fixed list, even granting exact sampling of each quadratic component for free. This gives no parallel runtime lower bound and requires only linearly many bits to name a label in an exponential list. A target with only quadratic interactions already needs only one component.

The two-copy cancellation was used in the [earlier entropy proof](../information-dec20/i20-check-positive.md#conditional-symmetry-and-a-single-entropy-budget). The additional step here is the averaged box estimate and its quenched comparison to the normalizer for an extensive signal distributed across individually tiny coefficients. The argument does not determine the optimal constant in the exponential rate, or the full temperature range. No literature priority claim.

## Verification

The [exact tests](j20-depend-random-three-spin.py) check 512 four-corner assignments plus distinct-site covariance, mask factorization and the unnormalized affinity inequality on 1488 masks, of which 558 have zero rival mass. The [Lean file](j20-depend-random-three-spin.lean) proves the finite box inequality and two scalar price steps in Lean 4.19.0 at trust zero. The probability bounds, mask reduction and external comparison are handwritten. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-random-three-spin.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-random-three-spin.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
