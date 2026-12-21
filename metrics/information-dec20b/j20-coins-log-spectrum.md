# The coherent entropy threshold does not give a reusable log spectrum

COINS · `j20-coins-log-spectrum` · 21 December 2026 UTC · start `550dba463`

## Decision

**No polynomial shot budget gives vanishing Wasserstein-1 error.** For each fixed $`A\ge0`$ there are two deterministic admissible lists at every sufficiently large length with the following properties.

* Their mass-weighted log spectra stay a positive distance apart, depending on $A$. After subtracting $`\ln n`$ from their locations, both converge in Wasserstein-1 to distinct probability laws.
* Every adaptive experiment with $`O(n^A)`$ fresh counts has transcript TV tending to zero between the lists, even if it uses all the permitted durations.

Use the [ideal coherent model](j20-coins-charge-duration.md) `4856e37eb`. A fixed unknown list of $n$ transmissions has $`0\le p_i\le n^{-1/2}`$ and $`\sum_i p_i=1`$. Each fresh shot starts with one left occupation per mode pair. Choose a common integer $`1\le t\le\lfloor\sqrt n\rfloor`$ from past data and independent coins. Observe only the sum of independent bits with probabilities

```math
 q_t(p_i)=\sin^2(t\arcsin\sqrt{p_i}).
```

Computation, precision and public or private coins are free. The desired output is one probability measure approximating

```math
 \nu_p=\sum_{i:p_i\gt0}p_i\,\delta_{-\ln p_i}. \qquad (1)
```

Use absolute distance on the log axis, without dividing by $`\ln n`$. Base two just rescales the metric. Success probability $`2/3`$ is required on every input. By Wasserstein-1 duality the metric is the worst simultaneous error on integrals of unit Lipschitz functions. The construction also rules out an arbitrary reusable rule that answers all such tests simultaneously, by one common distinguishing test at each length.

## Two continuum laws with a gap in their Fourier difference

Set $`x=\sqrt{np}`$, so a mode contributes weight $`x^2/n`$ and centered location $`-2\ln x`$. Choose an integer $`d\ge2`$ with $`(d+1)/8\gt A+3`$. We will hide all powers of the observed probabilities through order $d$, uniformly in $t$. Call an error negligible if it is $`O_B(n^{-B})`$ for every fixed $`B\gt0`$.

Take a nonnegative, nonzero, real even smooth function supported in $`2d+1\lt|\omega|\lt2d+2`$, and let $f$ be its inverse Fourier transform in angular frequency. Thus $f$ is real, even, rapidly decreasing with all derivatives and positive near zero. Differentiating its Fourier transform gives

```math
 \int_{\mathbb R} x^k e^{\mathrm i\omega x} f(x)\,dx=0  \qquad (k\ge0,\ |\omega|\le2d). \qquad (2)
```

On the positive half-line put $`g(x)=4/(\pi(1+x^2)^2)`$. Its mass and second moment both equal one by $`x=\tan u`$. Scale $f$ by a small fixed positive constant so $`|f|\le g/4`$. Both densities $`g\pm f`$ have mass and second moment one by evenness and (2). The two limits for the centered spectra will be the images of $`x^2(g\pm f)\,dx`$ by $`x\mapsto-2\ln x`$. Their absolute first moments are finite. They differ even on a Lipschitz tent function supported inside the log image of a compact positive interval where $`f\gt0`$.

## Exact finite lists and tightness

Set $`R=n^{1/32}`$, $`D=\lfloor n^{1/5}\rfloor`$. Truncate both densities to $`[0,R]`$. Restore mass and second moment exactly by adding a linear combination of two fixed nonnegative smooth bumps of mass one in disjoint ordered intervals inside $`(1,3)`$. Their second moments differ, so the two equations have a fixed invertible matrix. The common correction from $g$ has coefficients $`O(R^{-1})`$ by its second moment tail. The coefficients from $f$ are negligible by rapid decay. The corrected probability densities $`g_{n,\pm}`$ are therefore between $`g/2`$ and $`2g`$ throughout their support interval for large $n$. In particular the difference of the corrections is negligible, even though the common adjustment is much larger.

Choose exactly $n$ equal-weight nodes for each corrected density matching polynomials through degree $D$. Here are the quantitative details, also checked by [SYNTH](j20-synth-spectrum-design.md) `0ecca6ec5`. [Kane v3, Theorem 4](https://arxiv.org/pdf/1112.4900v3#page=5) applies on this path-connected interval. The centered polynomial dimension is $D$. For a nonzero centered polynomial $P$, normalize $`h=(P-\min P)/(\max P-\min P)`$. The Markov brothers' inequality gives $`\|h'\|_\infty\le2D^2/R`$, so $`h\ge1/2`$ on a subinterval of length at least $`R/(4D^2)`$ next to a maximizer, allowing a one-sided interval. The density has floor $`cR^{-4}`$. Thus $`\int h\ge c'/(R^3D^2)`$ under the corresponding law. The reciprocal is $`1+\max P/|\min P|`$. The resulting Kane threshold is $`O(R^3 D^3)=o(n)`$. This verifies existence at the actual prescribed cardinality despite growing support.

Use $`p_i=x_i^2/n`$ at the selected nodes. Their probabilities sum to one exactly by the second moment and have maximum at most $`n^{-15/16}`$. Zero nodes contribute no weight. We next verify the claimed centered convergence uniformly over tests. For any unit Lipschitz $F$ with $`F(0)=0`$, pull back to

```math
 G(x)=x^2 F(-2\ln x),\qquad G(0)=0.
```

For $`0\lt x\le y`$, the bound $`x^2\ln(y/x)\le x(y-x)`$ gives

```math
 |G(y)-G(x)|\le (2x+2(x+y)|\ln y|)(y-x). \qquad (3)
```

The endpoint follows by continuity. Hence the Lipschitz constant on $`[0,R]`$ is $`O(1+R\ln R)`$. The Bernstein polynomial of degree $D$ has uniform error at most this constant times $`R/(2\sqrt D)`$, by taking the mean absolute deviation of a rescaled binomial. This tends to zero. Quadrature therefore passes all these tests with uniform vanishing error. Removing the compact corrections and restoring the tails also has vanishing cost since $`|G(x)|\le2x^2|\ln x|`$ is integrable against $g$. This proves centered Wasserstein-1 convergence. In particular, translating the same tent test by $`\ln n`$ gives a fixed positive separation for the original spectra at large $n$.


## Why every allowed duration hides the change

For either list let $`S_j(t)=\sum_i q_t(p_i)^j`$. We claim that

```math
 \max_{1\le t\le\sqrt n}\max_{1\le j\le d}|S_{j,+}(t)-S_{j,-}(t)|  \quad\text{is negligible}. \qquad (4)
```

First, the normalized sums agree negligibly closely with the respective continuous averages. In the complex disk $`|x|\le2R`$ the function $`\sin^{2j}(t\arcsin(x/\sqrt n))`$ is analytic and of modulus at most $`\exp(C_d R)`$ by the convergent arcsine series and the duration bound. Its Taylor tail beyond degree $D$ on $`[0,R]`$ is at most $`2^{-D}\exp(C_d R)`$ by Cauchy's coefficient estimate. The two node rules integrate the approximants exactly.

Next, for the difference of the continuous averages we may replace the density difference by $`2f`$ on $`[0,R]`$ up to negligible error by the correction estimate. Expand the sine power as a sum of cosines with frequencies $`2kt`$, $`0\le k\le j`$, on the angle variable. By evenness it suffices to control integrals on $`[-R,R]`$ of $f$ times

```math
 \exp(\mathrm i\omega x H(x^2/n)),\qquad  H(v)=\frac{\arcsin\sqrt v}{\sqrt v},\quad H(0)=1,\qquad  \omega=\frac{2kt}{\sqrt n}\le2d .
```

Linearizing the phase only once would leave polynomial bias. Instead expand $`\exp(\mathrm i\omega x H(v))`$ in the **real** variable $v$ around zero through order $`L-1`$ for any fixed positive integer $L$. The coefficients are $`e^{\mathrm i\omega x}`$ times polynomials in $x$ of bounded degree with coefficients bounded uniformly in $`\omega`$. The remainder at $`v=x^2/n`$ is at most

```math
 C_{L,d}(1+|x|)^L |x|^{2L} n^{-L}.
```

Indeed the phase is real and the derivatives of $H$ through this fixed order are bounded on $`[0,1/2]`$. Integrating the remainder against $`|f|`$ gives $`O_{L,d}(n^{-L})`$. Extend each coefficient integral including its factor $`(x^2/n)^k`$ to the full line with negligible tail error, where here $k$ indexes the Taylor term. Every resulting integral vanishes by (2). Taking $L$ arbitrarily large and multiplying by $n$ proves (4).

## Higher cumulants and adaptive count laws

The first $d$ projected powers alone need not determine an arbitrary count. For these particular lists the rest of the generating function is controlled by one of two estimates.

**Short duration**, $`t\le n^{1/4}`$. By the [integer rotation bound](j20-coins-charge-duration.lean), all success probabilities are at most $`t^2n^{-15/16}\le n^{-7/16}`$. Expand the sum of the logs of $`1+(z-1)q_t(p_i)`$ in powers of $`z-1`$. In coefficient one-norm in $z$ the difference through order $d$ is negligible by (4). The combined remainder norm is at most

```math
 2n\sum_{j\gt d}(2n^{-7/16})^j/j=o(n^{-A}).
```

Multiplying one count generating function of norm one by the exponential of the log difference minus one gives the same order of TV.

**Long duration**, $`n^{1/4}\lt t\le\sqrt n`$. In either array a fixed positive fraction of nodes lie in $`[1/4,1/2]`$. To see this, integrate a nonzero nonnegative Lipschitz tent there using the same Bernstein approximation, and use the density lower bound on this interval. The angles $`t\arcsin(x_i/\sqrt n)`$ there are between $`t/(4\sqrt n)`$ and $1$ for large $n$. Thus $`q_t(p_i)(1-q_t(p_i))\ge c t^2/n`$ on those nodes. Total variance is at least $`c't^2\ge c'\sqrt n`$ independently of possible resonances elsewhere.

As in [the duration comparison](j20-coins-duration-menu.md) `550dba463`, multiplying the Bernoulli characteristic moduli gives a bound $`\exp(-c''\sqrt n\,v^2)`$ on $`|v|\le\pi`$. Outside $`|v|\le n^{-1/8}`$ it is negligible. Inside that window take the same log expansions with $`z=e^{\mathrm i v}`$. The difference through order $d$ is negligible and the remaining difference is $`O_d(n^{1-(d+1)/8})`$. On the segment joining the two log sums the exponential has modulus at most one. Its difference at the endpoints is therefore at most the log difference in modulus. Fourier inversion costs at most $`n+1`$ times the uniform error in coefficient one-norm. The choice of $d$ proves single-shot TV $`o(n^{-A})`$ here too.

These estimates hold for the **same** two arrays at every duration. Couple the tapes and then couple fresh counts maximally while histories match. Full transcript TV is at most the sum over the budget and vanishes. Success on both inputs within a third of their limiting positive distance would force TV at least $`1/3`$, by the disjoint success balls. The same argument applies to simultaneous answers using the separating tent. This concerns sampled totals. No impossibility is asserted given exact projected laws.

## Status and comparison

[Tian, Kong and Valiant v2, Theorem 1](https://arxiv.org/pdf/1709.02707v2#page=2) observe repeated flips grouped by coin and estimate the unweighted empirical law on the probability axis. Here only one aggregate is seen per duration on each preparation, and (1) weights by probability on a log axis. In fact **every** admissible unweighted empirical probability law here lies within $`1/n`$ of the point mass at zero in ordinary Wasserstein-1. [Keraitis v1.0, Theorems 1–3 and Section 5.4](https://doi.org/10.5281/zenodo.24984215) concerns exact cumulants and covariance-dependent error for entropy. [Kane's design theorem](https://arxiv.org/pdf/1112.4900v3#page=5) supplies the equal weights. None of those guarantees deals with the bounded frequency range after the angle rescaling and a full adaptive count transcript. This construction separates estimating the leading entropy from making a reusable estimate for all later unit Lipschitz tests in the same experiment.

Archive and primary searches covered grouped coin estimation, bounded-frequency recovery and charge measurements. Priority and independent review are open. Reopen on a matched prior result or a failure of the uniform projected moment or tightness comparison. This result assumes ideal independent resets and makes no experimental claim.

[Lean](j20-coins-log-spectrum.lean) proves the log increment bound and the pulled-back test inequality (3), with `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-log-spectrum.py) checks finite controls for frequency separation, correction moments, quadrature scaling and the count cutoff. The Fourier cancellation, asymptotics, design application and decision bound are by hand.
