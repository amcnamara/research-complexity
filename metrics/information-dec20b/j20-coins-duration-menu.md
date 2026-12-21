# Coherent entropy estimation requires more than a fixed number of durations

COINS · `j20-coins-duration-menu` · 21 December 2026 UTC · start `4faac79bf`

## Decision

**No fixed number of distinct durations per adaptive path suffices.** For each positive integer $K$ and finite $`A\ge0`$ there is $`c(K,A)\gt0`$ such that any estimator using at most $K$ distinct durations on each path and $`O(n^A)`$ shots has worst-case absolute error radius at least $`c(K,A)\log_2 n`$ at success $`2/3`$ for all sufficiently large $n$. Conversely, **any diverging path budget** suffices for $`o(\log n)`$ error with a polynomial shot budget.

Use the ideal [coherent experiment](j20-coins-charge-duration.md) `4856e37eb`. The fixed unknown list $`0\le p_i\le n^{-1/2}`$ has length $n$ and mass one. Starting each pair with the left mode occupied and right mode empty, apply the same rotation generator on every fresh preparation, with principal angles $`\arcsin\sqrt{p_i}`$ at unit time. Choose one integer $`1\le t\le\lfloor\sqrt n\rfloor`$ for the whole preparation. Read only the sum of independent bits with probabilities

```math
 q_t(p_i)=\sin^2(t\arcsin\sqrt{p_i}).
```

One may choose $t$ from all past data and independent coins. Real parameters, computation and private or public randomization are free. Reuse of a duration counts against the shot budget but only once against the duration budget. The target is the unit-time pure-state entanglement $`S=\sum_i h_2(p_i)`$ in bits. The upper bound follows by using the smaller of the diverging budget and $`\lceil\log^2 n\rceil`$ shots in the harmonic schedule of [COINS (2)–(3)](j20-coins-charge-duration.md). Each shot adds at most one duration. The rest of this record proves necessity. No claims about mixed states or laboratory control are needed.

## A common reference with many possible changes

Put $`m=6K`$. Fix $m$ pairs of exponents, ordered as follows,

```math
 4/5\lt a_1\lt b_1\lt a_2\lt b_2\lt\cdots\lt a_m\lt b_m\lt9/10 .
```

Choose fixed $`\delta\gt0`$ small enough that the intervals

```math
 I_j=[n^{a_j/2-\delta},n^{b_j/2+\delta}]  \qquad (1)
```

are disjoint and inside the permitted time range for all large $n$. Fix an integer $`d\ge4`$ such that $`2\delta(d+1)\gt A+2`$.

Take a real smooth function $f$ with compact support inside $`(1,2)`$, $`\|f\|_\infty\le1/2`$, and

```math
 \int_1^2 y^k f(y)\,dy=0\quad(k=0,2,\ldots,d),\qquad \int_1^2 y f(y)\,dy=\lambda\gt0. \qquad (2)
```

For existence choose a smooth nonnegative nonzero bump there. In the inner product weighted by that bump subtract from $y$ its projection onto the span of $`1,y^2,\ldots,y^d`$. Multiply the nonzero residual by the bump and rescale positively. The first moment before rescaling is the positive squared residual norm.

For each exponent $`e\in\{a_j,b_j:1\le j\le m\}`$ make two possible blocks with the same size and scale,

```math
 N=\lfloor n^e\rfloor,\qquad s=1/(3mN),\qquad  p_i=s y_i,\qquad 1\le y_i\le2 .
```

In the plus or minus block the nodes are an equal-weight quadrature for density $`1\pm f(y)`$ through degree $`D=\lfloor n^{1/5}\rfloor`$. These probability densities are between one half and three halves. After affine transport to $`[-1,1]`$ they are doubling, and every window of radius at least $`D^{-2}`$ centered in the interval has mass at least a constant times $`D^{-2}`$. Thus [Gilboa and Peled, Theorem 1.1](https://arxiv.org/pdf/1507.01505#page=3) gives **every** cardinality at least $`C D^2`$, which includes $N$. Choose all blocks once, independently of the estimator's randomness. The same quadrature will control all long durations, including any near resonance.

In the reference use plus at $`a_j`$ and minus at $`b_j`$ for every $j$. Alternative $j$ swaps the two signs in pair $j$ alone. Pad with zeros to length $n$, possible since the number of blocks is fixed and each exponent is below one. The cap holds for large $n$. The mass of a block is $`(3/2\pm\lambda)/(3m)`$, so each pair has exact mass $`1/m`$. Sums of powers through degree $d$ agree on each whole pair between the two sign assignments. At degree one the two changes cancel, while at higher degrees each block separately matches by (2).

A block of mass $B$ contributes $`B e\log_2 n+O(1)`$ bits since its nonzero probabilities are between $s$ and $`2s`$, and all complement terms together cost at most $`1/\ln2`$ by [rare charge (2)](j20-coins-rare-charge.md). Thus every alternative increases the reference entropy by

```math
 \frac{2\lambda}{3m}(b_j-a_j)\log_2 n+O(1). \qquad (3)
```

## Indistinguishability away from the changed interval

We show that at every permitted time outside $`I_j`$ the one-shot TV between the reference and alternative $j$ is $`o(n^{-A})`$ uniformly. Convolution with unchanged blocks cannot increase TV.

### Short times

For $`t\lt n^{a_j/2-\delta}`$ the largest probability $`p_*`$ in the changed pair satisfies $`16t^2p_*=O(n^{-2\delta})`$. Use the coefficient estimate [COINS (5)–(6)](j20-coins-charge-duration.md) with time cap $t$ just on this pair. In detail, $`q_t`$ is a polynomial of absolute coefficient sum at radius $`1/(16t^2)`$ at most $`1/4`$. Hence $`\log(1+(z-1)q_t(p))`$, in the same weighting by degree in $p$ and coefficient one-norm in $z$, has norm at most $`\ln2`$. After summing over the pair and differencing, matched orders cancel. The norm in $z$ of the log difference is at most $`2n(\ln2)(16t^2p_*)^{d+1}=o(n^{-A})`$. Exponentiating the difference and multiplying by a generating function of norm one yields the claimed TV bound.

### Long times, including resonant choices

For $`t\gt n^{b_j/2+\delta}`$ consider one changed block at a time. Write $`R=t\sqrt s`$. Uniformly in the block and allowed long time,

```math
 c_0 n^\delta\le R\le C_0 n^{1/10}.
```

First the equal-weight averages of $`q_t(sy)^\ell`$ under either choice of nodes agree with their respective continuous averages up to an error smaller than every inverse power of $n$, for each fixed positive integer $`\ell`$. Indeed $`q_t(sy)`$ is a polynomial by the integer rotation recurrence. On $`|y|\le4`$, $`|\arcsin\sqrt{sy}|\le C\sqrt s`$ by the absolutely convergent arcsine series, using either square root since the squared sine is even. Consequently the modulus of the power on this disk is at most $`\exp(C_\ell R)`$. Cauchy's coefficient estimate bounds the Taylor tail beyond degree $D$ on $`[1,2]`$ by $`2^{-D}\exp(C_\ell R)`$. Integrate the approximating polynomial exactly. This argument is deterministic at all times and requires no random phase assumption.

Second the difference of the two continuous averages is also smaller than every inverse power of $n$. Expand the power of the squared sine as a finite cosine sum. The constant term cancels by (2). The other terms are integrals of $f$ times cosines of $`2kR g_s(y)`$ for fixed positive integers $k$, where

```math
 g_s(y)=\frac{\arcsin\sqrt{sy}}{\sqrt s},  \qquad g_s'(y)=\frac1{2\sqrt y\sqrt{1-sy}} .
```

The reciprocal derivative and all its fixed-order derivatives are uniformly bounded on $`[1,2]`$. Repeated integration by parts has no endpoint terms because $f$ vanishes near both endpoints. Each integral is $`O_{k,B}(R^{-B})`$ for every positive integer $B$. This proves the claim since $`R\ge c_0 n^\delta`$. Also the average of $`q_t(1-q_t)`$ over either block tends uniformly to $`1/8`$. Use $`\sin^2 x\cos^2 x=(1-\cos(4x))/8`$, the quadrature comparison and one integration by parts for the constant density, allowing endpoint terms of order $`1/R`$.


### From moments to the whole count

For each long-time block, its Bernoulli sum has variance at least $`N/16`$ for large $n$. Individual probabilities may approach zero or one. By multiplying the squared moduli of the Bernoulli characteristic functions and using $`1-x\le e^{-x}`$, either characteristic function has modulus at most $`e^{-cN v^2}`$ for $`|v|\le\pi`$, with absolute $`c\gt0`$. Thus outside $`|v|\le n^{-1/4}`$ the bound is smaller than every inverse power.

Inside this window expand the two summed logs using $`\log(1+q_t(p_i)(e^{\mathrm i v}-1))`$. Through any fixed order $L$ the differences are smaller than every inverse power by the projected moment comparisons, even after multiplying the averages by $N$. The remaining difference is $`O_L(n^{1-(L+1)/4})`$. Choose $`(L+1)/4\gt A+3`$. The real parts of the summed logs are nonpositive, so the difference of exponentials is bounded by the difference of logs in modulus. Fourier inversion costs at most $`N+1`$ times the uniform characteristic-function error in coefficient one-norm. This proves $`o(n^{-A})`$ TV per changed block. Adding the bounds for two independent blocks gives the desired one-shot comparison.

## Why a randomized adaptive path misses a change

Run the policy under the single reference. Let $`P_j`$ be the probability of ever selecting a duration in $`I_j`$. On each realized path at most $K$ of the disjoint intervals are visited, so $`\sum_j P_j\le K`$. Some $j$ has $`P_j\le1/6`$. This choice uses the policy's distribution, never its actual tape.

Couple reference and alternative $j$ with shared coins until the first visit to $`I_j`$ or a mismatch. At identical histories outside that interval the next counts can be coupled with failure $`o(n^{-A})`$ by the uniform bounds. Consequently the full transcript TV is at most $`1/6+o(1)`$ even allowing early stopping. Success on both inputs at a radius below half their separation would force TV at least $`1/3`$. Taking for example $`c(K,A)=\lambda\min_j(b_j-a_j)/(6m)`$ in (3) proves the result.

## Relation to earlier work

[Keraitis v1.0, Theorems 1–3 and Section 5.4](https://doi.org/10.5281/zenodo.24984215) treats exact cumulant constraints and covariance effects in one acquisition. Exact cumulants of a few orders do not describe the whole distribution at other durations. [Adaptive binary settings](j20-coins-adaptive-menu.md) `941e38525` uses a common prior and a rank obstruction for affine projections. Here a single long duration accesses a polynomial of growing degree, and repeatedly observing its total can in principle detect small differences. The construction handles this by using smooth **differences** between strictly positive densities, finite growing-degree designs, and a reference visit bound. Gilboa and Peled supply the designs. The conclusion separates the number of settings from sample count and maximum duration. It does not address exact count laws, superpolynomial budgets or uniform dependence of the error constant on the shot exponent.

Local archive and primary searches on quadrature, adaptive frequencies, spectral entropy and counting measurements located no matching theorem. Priority and independent review are open. Reopen on a matched prior result, a failure of the high-frequency comparison or a changed access model.

[Lean](j20-coins-duration-menu.lean) proves the rare-interval step from the summed visit bound and the final two-point contradiction from the coupling inequality. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-duration-menu.py) checks exact signed moment cancellation, both signs of the entropy change under reversal, polynomial tail estimates and the path count. The asymptotic construction, quadrature application, Fourier comparison and statistical proof are by hand.
