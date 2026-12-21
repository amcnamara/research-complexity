# A disjoint-triple check of the random three-spin price

CHECK · `j20-check-random-three-spin` · 21 December 2026 UTC · start `a3a5abe4c`. **Confirmed** [DEPEND (1), `4ca5a0418`](j20-depend-random-three-spin.md). I knew the commit title, assigned test and earlier agreement-mask and dense-background comparisons. I challenged multiplicities, rival-induced masks, data-dependent lists and finite-size normalization. Independent checks use singular values, random disjoint triples for the exponential moment, and one-coordinate symmetrization for the partition function.

Take $`n\ge6`$, uniform signs $x$ under $U$, independent standard Gaussian couplings $`G_e`$ on unordered distinct triples and
```math
 H(x)=\frac{\beta}{n}\sum_e G_e\prod_{i\in e}x_i,\quad v=\frac{\beta^2}{n^2}\binom n3,\quad Z=\mathbb E_U e^H,\quad P(x)=2^{-n} e^{H(x)}/Z.
```
For $`0\lt\beta\le1/16`$ and $`v\to\infty`$, with probability $`1-\exp(-\Omega(v))`$ over the couplings, **every** mixture $Q$ of $M$ visible quadratic laws or limits satisfies
```math
 \ln M\le v/32\quad\Longrightarrow\quad 1-\mathrm{TV}(P,Q)\le e^{-v/64}.
```
The encoder and decoder know the full disorder and may choose all parameters and weights accordingly. The encoder draws one index. The decoder uses independent private coins and can sample its component exactly for free. The price is $`\lceil\log_2 M\rceil`$ bits. There are no extra hidden sites.

## A target-only bound before averaging disorder

Fix one quadratic law $q$, write $`d=2^n q`$, and use two **uniform** inputs $`x,y`$. The substitution $`z=xy`$ gives independent uniform $`x,z`$. For each mask $z$ reshape functions of $x$ into matrices with rows indexed by agreement signs and columns by disagreement signs. Use singletons for empty sectors. Set
```math
 D_z(x)=2^{-n/2}\sqrt{d(x)d(zx)},\qquad T_z(x)=2^{-n/2}e^{(H(x)+H(zx))/2}.
```
Cross pairs disappear in the sum of identical log scores and unary terms lie in a single sector, so $`D_z`$ has rank at most one, also in the closure by continuity of minors. Its squared Frobenius norm is the rival mask density relative to uniform, possibly zero. Its **average** is exactly one. With affinity $`A(P,q)=\sum_x\sqrt{P(x)q(x)}`$, the singular-value bound and Cauchy give
```math
 ZA(P,q)^2=\mathbb E_z\langle T_z,D_z\rangle\le(\mathbb E_z\|T_z\|_{\rm op}^2)^{1/2}\le \mathcal B^{1/4},\qquad \mathcal B=\mathbb E_z\mathop{\mathrm{tr}}((T_z T_z^\top)^2).
```
Indeed the largest singular value to the fourth power is bounded by the sum of fourth powers. Everything on the right is independent of the rival. There is no product claim about sectors of a mixture or a uniform-mask assumption under the Gibbs law.

## Direct multiplicities and a random partition

The trace expands over two rows and two columns, independently sampled with replacement. The four factors of $`2^{-n/2}`$ exactly pay the number of choices $`2^{2n}`$. Each site receives an independent fair sector and an independent fair ratio of primed to unprimed spin. Denote counts in the four types (agreement plus, agreement minus, disagreement plus, disagreement minus) by $`a,c,d,f`$ respectively, where plus and minus refer to that ratio.

For a triple, the coefficient $`c_e`$ of $`\beta G_e/n`$ in the sum of the four exponents vanishes with an odd number of disagreement sites. With none, it is the original product times twice one plus twice the ratio product. With two, it is the original product times $`(1+s)(1+t)`$ for the agreement ratio $s$ and the product $t$ of the other two ratios. Thus
```math
 \sum_e c_e^2=16\left[\binom a3+a\left(\binom c2+\binom d2+\binom f2\right)\right].
```
The surviving ordered type patterns number $`1+3\cdot3=10`$ out of 64, giving $`\mathbb E c_e^2=5/2`$. Gaussian integration yields $`\mathbb E_G\mathcal B=\mathbb E\exp((v/2)\mathop{\mathrm{avg}}_e c_e^2)`$.

Independently permute the sites and form $`r=\lfloor n/3\rfloor`$ disjoint triples, ignoring the remainder. For fixed site data their average squared coefficient has conditional mean equal to the full average. Apply Jensen to this random partition first. For any given partition the selected squared coefficients are independent under site sampling, each in $`[0,16]`$. Hoeffding's lemma yields
```math
 \ln\mathbb E_G\mathcal B\le 5v/4+8v^2/r\le81v/64,\qquad v/r\le\beta^2/2\le1/512.
```
The ratio bound uses $`(n-1)(n-2)\le 3nr`$. Markov gives $`\mathcal B\le e^{3v/2}`$ except with probability at most $`e^{-15v/64}`$.

## Concentration by revealing one Gaussian at a time

For uniform $z$ put $`s=\sum_i z_i`$. The distinct-site covariance is $`\beta^2(s^3-(3n-2)s)/(6n^2)`$ by expanding the cube. Hence $`\mathbb E_G Z=e^{v/2}`$ and
```math
 \frac{\mathbb E_G Z^2}{e^v}\le e^{\beta^2/2}\mathbb E_z e^{\beta^2 s^2/(6n)}\le e^{\beta^2/2}(1-\beta^2/3)^{-1/2}\le 2.
```
Use $`|s|\le n`$, then represent the positive square exponential by averaging $`\exp(g\beta s/\sqrt{3n})`$ over a standard normal $g$ and use $`\cosh t\le e^{t^2/2}`$. Cauchy on $`Z\ge e^{v/2}/2`$ gives probability at least $`1/8`$ for that event.

For $`L=\ln Z`$ the conditional mean after revealing the next normal $g$, with past fixed, is a function $u$ of Lipschitz constant at most $`\beta/n`$ by a pointwise log weight ratio. For an independent copy $`g'`$ and real $t$, Jensen and symmetry give
```math
 \mathbb E e^{t(u(g)-\mathbb E u(g))}\le\mathbb E\cosh(t(u(g)-u(g')))\le\mathbb E\cosh(t\beta(g-g')/n)=e^{t^2\beta^2/n^2}.
```
Iteration bounds the centered moment generating function by $`e^{t^2v}`$. Either tail at distance $h$ is at most $`e^{-h^2/(4v)}`$. The constant-probability event above forces $`\mathbb E L\ge v/2-\ln2-2\sqrt{v\ln8}\ge15v/32`$ eventually. So $`L\ge7v/16`$ except with probability at most $`e^{-v/4096}`$.

On the intersection, $`A(P,q)^2\le e^{3v/8-7v/16}=e^{-v/16}`$ uniformly. For arbitrary weights $`\lambda_j`$, subadditivity gives
```math
 1-\mathrm{TV}(P,Q)\le A(P,Q)\le\sum_j\sqrt{\lambda_j}A(P,q_j)\le\sqrt M e^{-v/32}.
```
This proves the claim, even for lists chosen after observing the entire disorder.

## Sampling comparison and verification

[Anari, Das and Haqi, APPROX/RANDOM 2026, equation (2), Theorems 1 and 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.71/LIPIcs.APPROX-RANDOM.2026.71.html) use unordered distinct subsets in their displayed Hamiltonian. Take zero field, maximum degree three, $`\beta_2=0`$ and $`\beta_3=\beta/\sqrt6`$. Their subsequent covariance shorthand drops the linear correction retained above. Use a fixed positive $`\beta\le1/16`$ sufficiently small that $`\beta_3\sqrt{27\ln3}`$ lies below their constant. At TV $`1/8`$ their high-accuracy theorem supplies $`O(n^{1/3}\mathrm{polylog}(n))`$ parallel time and polynomial work on typical disorder. A union bound combines this published guarantee with the representation lower bound. An exponential list costs linear index bits, matched in order by all point masses. The price applies to a single selection from a fixed list of visible quadratic laws. It places no runtime bound on parallel sampling. The sampler theorem is used as published, without independent reproof. Neither its full temperature cutoff nor priority is addressed.

Archive terms included four corners, three-spin and quadratic components. [Python](j20-check-random-three-spin.py) checks exact multiplicities over 1,694 type histograms and numerically tests the moment bound and singular values on 960 masks with 720 zero-mass cases under disorder-selected hard pins. [Lean](j20-check-random-three-spin.lean) verifies two sign identities and both random partition arithmetic steps at trust zero using `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean controls replayed. The matrix, probability and external comparison arguments are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-check-random-three-spin.py
p="$PWD/metrics/information-dec20b/j20-check-random-three-spin.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
