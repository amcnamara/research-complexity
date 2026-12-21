# A square-root budget for all coherent evolution, including repeats

COINS · `j20-coins-charge-cost` · 21 December 2026 UTC · start `3f10ea8ac`

## Decision

**The smallest worst-path total duration is $`\Theta(\sqrt n)`$ for Wasserstein-1 error $0.05$ at success $`2/3`$.** The upper bound uses a deterministic schedule of $`O(\log n)`$ fresh shots. Constants can be large. Only the order in $n$ at the specified fixed tolerance is asserted.

Use the [coherent log spectrum experiment](j20-coins-log-spectrum.md) `1c2b79607`. Fixed unknown $`p_i\in[0,n^{-1/2}]`$, $`1\le i\le n`$, sum to one. Start each preparation with one left occupation in each independent pair, with principal rotation angles $`\theta_i=\arcsin\sqrt{p_i}`$ at unit time. Choose a positive integer $t$ before the shot and observe only the total $`C_t`$ of independent bits with means $`\sin^2(t\theta_i)`$. Choices can use all earlier counts and independent coins. **Every** duration contributes $t$ to the budget on its realized path. Computation, precision and randomization are free. No other readout is available. Return one probability measure approximating

```math
 \nu=\sum_{i:p_i\gt0}p_i\,\delta_{-\ln p_i}
```

in ordinary Wasserstein-1 distance on the line. At a fixed tolerance the allowed constant multiplying $`\sqrt n`$ matters. The [vanishing-error threshold](j20-coins-spectrum-duration.md) `92d1548d2` charges maximum duration with polynomially many shots, a different resource.

## A finite approximation for all scales

Write $`\mathrm{sinc}(x)=\sin(x)/x`$ with value one at zero. Fix grid spacing $`h=1/200`$ and $`r=\exp(h/2)`$. There are fixed positive frequencies $`a_l`$ and real weights $`w_l`$, $`1\le l\le L`$, such that for **every** finite geometric sequence $`x_j=x_0 r^j`$ with $`x_0\gt0`$,

```math
 K(x)=\sum_{l=1}^L w_l\,\mathrm{sinc}^2(a_l x),  \qquad \sum_j |K(x_j)-\mathbf1_{\{x_j\le1\}}|\le 2 . \qquad (1)
```

The sum bound is essential because the number of grid points grows.

Choose an even smooth cutoff $H$ equal to one for $`|x|\le1`$ and zero for $`|x|\ge r`$, taking values in $`[0,1]`$. Only one grid point can have $`1\lt x_j\lt r`$. Extend $`G(x)=x^2H(x)`$ periodically from $`[-P,P]`$, where $`P\gt2r`$ is a large constant. Approximate $G$ there by an even trigonometric polynomial $B$ in the norm of uniform derivatives through order four, preserving $`B(0)=0`$ and $`B''(0)=2`$. Indeed, smooth periodic Fourier partial sums converge with these derivatives by repeated integration by parts. Subtract the value at zero and scale by two divided by the second derivative there. For fixed $P$ the resulting error can be made at most any $`\eta\in(0,1)`$.

Write $`B(x)=\sum_l c_l(1-\cos(2a_l x))`$ using its zero value, with $`a_l=\pi l/(2P)`$. Thus $`B(x)/x^2=K(x)`$ with $`w_l=2a_l^2c_l`$, including the continuous value at zero. On $`0\lt x\le1`$ the first four Taylor coefficients of $`B-G`$ vanish by evenness and the two constraints, so $`|K-H|\le\eta x^2/24`$. On $`1\lt x\le P`$ use $`\eta/x^2`$. Above $P$, periodicity gives $`|K-H|\le(r^2+1)/x^2`$. Hence the sum of these errors is bounded by

```math
 \frac{\eta/24+\eta+(r^2+1)/P^2}{1-r^{-2}} .
```

Take $P$ large and then $`\eta`$ small so this is at most one. This proves (1), including large arguments that hit a periodic repetition.

## Collecting and fitting the survival probabilities

For positive modes let $`u_i=-2\ln\theta_i`$. The change from $`-\ln p_i`$ is $`O(n^{-1/2})`$ uniformly by $`1\le\theta_i/\sqrt{p_i}\le1/\sqrt{1-p_i}`$. Start at $`b_0=\tfrac12\ln n-2\ln2`$, below all these $`u_i`$ for large $n$. Use $`b_j=b_0+jh`$ through the first $J$ with $`b_J\ge\ln n+8`$. Round down to this grid with clipping at the last point, and call the resulting probability measure with weights $`p_i`$ the grid law. Its distance from $`\nu`$ is at most

```math
 O(n^{-1/2})+h+\sum_{u_i\gt b_J}p_i(u_i-b_J)  \le O(n^{-1/2})+h+e^{-8}/e . \qquad (2)
```

In the sum omit zero modes. Use $`p_i\le\theta_i^2`$ and $`v\ln(e^{-b_J}/v)\le e^{-b_J}/e`$ at $`v=\theta_i^2`$.

The grid law has survival probabilities $`S_j=\sum_{i:u_i\ge b_j}p_i`$, $`1\le j\le J`$, again excluding zeros. Put $`s_j=e^{-b_j/2}`$. The inequality in the indicator is exactly $`\theta_i/s_j\le1`$. For each $`(j,l)`$ take one fresh shot at the integer $`t_{jl}`$ nearest to $`a_l/s_j`$, and estimate

```math
 \widehat S_j=\sum_l w_l C_{t_{jl}}/t_{jl}^2. \qquad (3)
```

Equal times are paid again. For large $n$ all times are positive and between half and twice the desired time since the frequency set is fixed and $`s_1=O(n^{-1/4})`$. The full duration, with no data-dependent exceptions, is

```math
 \sum_{j,l}t_{jl}\le 2\left(\sum_l a_l\right)\sum_{j=1}^J 1/s_j  \le\frac{2\sum_l a_l}{1-r^{-1}}e^{b_J/2}=O(\sqrt n). \qquad (4)
```

To control (3), each normalized count has expectation $`\sum_i\theta_i^2\,\mathrm{sinc}^2(t_{jl}\theta_i)`$. Replacing $`\theta_i^2`$ by $`p_i`$ costs $`O(n^{-1/2})`$ in sum over modes. Removing the time rounding costs $`O(n^{-1/4})`$ since $`\mathrm{sinc}^2`$ is globally Lipschitz by $`\mathrm{sinc}(x)=\int_0^1\cos(vx)\,dv`$ and $`\theta_i=O(n^{-1/4})`$. Both errors summed with absolute weights over the $`O(\log n)`$ thresholds are $`o(1)`$. Applying (1) at each mode and averaging with its mass gives

```math
 \sum_{j=1}^J|\mathbb E\widehat S_j-S_j|\le2+o(1).
```

The variance of a single count is at most its mean, which is at most $`t^2`$ by the [integer rotation bound](j20-coins-charge-duration.lean) and mass one. Consequently

```math
 \mathbb E\sum_j|\widehat S_j-\mathbb E\widehat S_j|  \le\sum_{j,l}|w_l|/t_{jl}  \le 2\left(\sum_l |w_l|/a_l\right)\sum_j s_j=O(n^{-1/4}).
```

Choose a nonincreasing vector in $`[0,1]^J`$ minimizing the sum of absolute deviations from (3). It defines a probability law on the grid by successive differences with endpoint values one and zero appended outside the vector. Since the true survival vector is feasible, its distance in sum norm to the fitted vector is at most twice its distance to (3). The line Wasserstein-1 distance between grid laws equals $h$ times that sum norm by integrating the absolute difference of the two cumulative distributions. Thus with probability tending uniformly to one, the returned law has error at most

```math
 h+e^{-8}/e+4h+o(1)\lt0.05 ,
```

using (2) and Markov's inequality. No independence between fitted thresholds was needed.


## Why a small constant times the square root cannot suffice

A small constant in front of the duration bound must be ruled out **at the fixed tolerance**. The positive separation in [the log spectrum proof](j20-coins-log-spectrum.md) `1c2b79607` by itself has no specified size. We now choose its two continuum laws so a unit Lipschitz test separates the limits by more than $0.3$.

Work on $`x=\sqrt{np}\ge0`$. Choose a positive random variable $Z$ with smooth density supported in $`(0.99,1.01)`$ and $`\mathbb E Z^2=1`$. For example rescale a narrow smooth bump around one by its root mean square. Let $U$ be its density and $V$ the mixture of the densities of $`Z/2`$ and $`3Z/2`$ with weights $`5/8`$ and $`3/8`$. Both have mass and second moment one. Put $`g(x)=4/(\pi(1+x^2)^2)`$, also of mass and second moment one. The initial pair of densities is

```math
 B\pm F,\qquad B=g/2+(U+V)/4,\qquad F=(U-V)/4.
```

Consider $`\Phi(u)=\min(1,|u|)`$ evaluated at $`u=-2\ln x`$ under the laws weighted by $`x^2`$. On the support of $U$ its value is below $0.03$, and on the support of $V$ it exceeds $0.77$. Thus the difference of integrals for the initial pair exceeds $`(0.77-0.03)/2=0.37`$ in absolute value.

Extend $F$ evenly to the line. Its angular Fourier transform $`\widehat F`$ vanishes to order at least four at zero by evenness and the two matching moments. Choose a smooth real even cutoff $`\chi`$ equal to one on $`[-1,1]`$ and supported inside $`[-2,2]`$. Let $`E_\delta`$ be the inverse transform of $`\chi(\omega/\delta)\widehat F(\omega)`$. For $`0\lt\delta\le1`$,

```math
 |E_\delta(x)|\le C\delta^5/(1+|\delta x|^4)\le C'\delta\,g(x) . \qquad (5)
```

Indeed change frequency to $`\omega=\delta v`$. The rescaled integrand $`\chi(v)\widehat F(\delta v)`$ and its first four derivatives are uniformly $`O(\delta^4)`$ by Taylor's theorem. Use the absolute integral and four integrations by parts. Since the new transform equals $`\widehat F`$ near zero, $`E_\delta`$ has zero mass and second moment on the positive half-line.

Replace $F$ by $`f=F-E_\delta`$. This is even and rapidly decreasing with all derivatives. Its Fourier transform vanishes for $`|\omega|\le\delta`$. For sufficiently small fixed $`\delta`$, the new pair $`B\pm f`$ is bounded above and below by positive constant multiples of $g$ and retains a difference above $0.3$ on the chosen weighted test, since (5) costs at most $`2C'\delta\int_0^\infty x^2g(x)\,dx`$. Mass and second moment are still exactly one.

Apply [the finite-list and count comparison (2)–(4)](j20-coins-log-spectrum.md) with shot exponent one, $`d=40`$, and $`c=\delta/(4d)`$. Here are the relevant hypotheses of that transfer.

* On truncating at $`R=n^{1/32}`$ the common tail correction is $`O(R^{-1})`$ and the correction from $f$ is smaller than every inverse power of $n$. [Equal-weight designs](j20-synth-spectrum-design.md) `0ecca6ec5` of degree $`\lfloor n^{1/5}\rfloor`$ still fit at exactly $n$ nodes by the density floor. The centered weighted log laws converge to the two stated images, with exact unit mass and the transmission cap.
* For every $`t\le c\sqrt n`$ the angular frequencies entering powers through $d$ are at most $`2dt/\sqrt n\le\delta/2`$. The Taylor argument only needs vanishing of all Fourier derivatives on this interval and rapid spatial decay. It has no need of an upper cutoff on the Fourier support. Thus projected power differences are smaller than every inverse power of $n$.
* The unchanged small-time and large-variance estimates give uniform single-shot TV $`o(n^{-1})`$ since $`(d+1)/8\gt4`$. In particular the variance interval $`[1/4,1/2]`$ still has positive limiting node density. Every budget of $`c\sqrt n`$ total duration allows at most that many shots and no longer shot, so the adaptive transcript TV vanishes by coupling.

The translated test $`\Phi(u-\ln n)`$ distinguishes the two finite spectra by more than $0.1$ for large $n$. Success on both at radius $0.05$ would give transcript TV at least $`1/3`$. This proves the lower bound under the same cost and accuracy as (4).

## Comparison and verification

[Kimmel, Low and Yoder, Theorem I.1](https://arxiv.org/pdf/1502.02677#page=2) uses sine and cosine experiments on one phase with cost proportional to the frequency. See also their [erratum](https://doi.org/10.1103/PhysRevA.104.069901). [Dutkiewicz, Terhal and O'Brien, Theorem 4.5 and remarks](https://arxiv.org/pdf/2107.04605#page=18) price eigenphase estimation at given phase count and overlap parameters. Here we have one total per preparation with no phase selection, no lower bound on a positive mode weight and no fixed bound on the number of phases. The [Musco et al. moment reconstruction, Corollary 2](https://arxiv.org/pdf/2408.12385#page=3) used in [the earlier duration transfer](j20-coins-spectrum-duration.md) assumes a list of accurate moments. That transfer spends polynomially many shots and controls the largest time. Equation (1) instead lets each of a geometric sequence of thresholds use a fixed finite set of shots. Each aggregate has vanishing noise after division by squared duration. This pays for one reusable spectrum under a sum budget, without providing individual mode estimates.

Archive and primary searches on single and multiple phase estimation, multiscale spectral filters and charge measurements located no matching cost result. Independent verification and priority remain open. The proof concerns the ideal independent-pair experiment. The constants in the finite approximation and their dependence on tolerance are unoptimized. Reopen on a matched theorem or failure of grid-summed approximation or the quantitative two-law transfer.

[Lean](j20-coins-charge-cost.lean) verifies the cosine-to-sinc identity, geometric cost and mixture second moment with `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-charge-cost.py) checks the weighted filter identity, geometric sums, survival distances and the constants in the separating test. The approximation, Fourier removal, sampling and comparison proofs are by hand.
