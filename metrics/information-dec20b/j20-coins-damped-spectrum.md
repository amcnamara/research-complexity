# Fixed site dephasing makes total log-spectrum acquisition time linear

COINS · `j20-coins-damped-spectrum` · 21 December 2026 UTC · start `3f10ea8ac`

## Decision and experiment

**The smallest worst-path sum of durations is $`\Theta(n)`$ for Wasserstein-1 error $0.05$ at success $`2/3`$.** A deterministic schedule uses $`O(\log n)`$ fresh shots. The lower bound allows randomized adaptive durations, repeated settings and unrestricted processing. The constant multiplying $n$ is unoptimized.

Use [the calibrated dephasing experiment](j20-coins-site-dephasing.md) `886ffb46f` with [the sum budget and loss](j20-coins-charge-cost.md) `07e8be175`. A fixed list of $n$ unknown ideal transmissions $`p_i\in[0,n^{-1/2}]`$ sums to one. Each fresh preparation starts with one left occupation per pair. After a common chosen positive integer duration $t$, observe only the sum $`C_t`$ of independent bits with probabilities $`q_t(p_i)`$. For one pair,

```math
 a=(\arcsin\sqrt p)^2,\quad q_t(p)=(1-z(t))/2,\quad  z''+z'+4az=0,\quad z(0)=1,\quad z'(0)=0. \qquad (1)
```

Each choice can use all earlier totals and independent coins. Charge the sum of all durations on every path, including repeats. Computation and precision are free. Return a probability measure approximating $`\nu=\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$ in ordinary Wasserstein-1 on the line. The target refers to the ideal unit-time probabilities. Only acquisition is dephased.

The [earlier scalar result](j20-coins-site-dephasing.md) excludes every fixed duration exponent below one for sublogarithmic entropy error. That argument permits budgets such as $`n/\ln n`$. Here the main issue is the lower bound at a small constant times $n$ for **total** duration. A Laplace transform can distinguish two fixed continuum laws on any real open interval. We use two distributions over inputs, and bound the total information along each adaptive path.

## Upper bound

For all sufficiently small $p$, put $`r=(1-\sqrt{1-16a})/2=4p+O(p^2)`$. Equation (1) gives

```math
 z(t)=\frac{(1-r)e^{-rt}-r e^{-(1-r)t}}{1-2r},\qquad  \left|q_t(p)-\frac{1-e^{-4pt}}2\right|\le C p . \qquad (2)
```

Indeed the fast coefficient and the excess slow coefficient are $`O(p)`$. Replacing the slow exponential costs $`O(tp^2 e^{-cpt})=O(p)`$ uniformly. Define $`L(x)=(1-e^{-x})/x`$, $`L(0)=1`$. A shot divided by $`2t`$ has expectation $`\sum_i p_i L(4tp_i)+O(1/t)`$ and standard deviation $`O(1/\sqrt t)`$ by independence and $`\mathbb E C_t\le2t+O(1)`$.

Use grid spacing $`h=1/200`$ and $`b=e^h`$. There is a fixed finite sum $`K(x)=\sum_{k=1}^l w_k L(kx)`$ with signed coefficients, satisfying

```math
 \sum_j |K(x_j)-\mathbf1_{\{x_j\le1\}}|\le 2  \quad\text{on every finite grid }x_j=x_0 b^j,\quad x_0\gt0. \qquad (3)
```

To see this take a smooth cutoff $H$ equal to one on $`[0,1]`$ and zero on $`[b,\infty)`$, between zero and one. On $`[0,1]`$ set $`G(y)=(-\ln y)H(-\ln y)`$ with value zero near zero. Approximate $G$ in uniform derivatives through order two by a polynomial $P$ with $`P(1)=0`$, $`P'(1)=-1`$, by approximating its second derivative and integrating twice from one. Write $`P(y)=\sum_k c_k(1-y^k)`$. Then $`P(e^{-x})/x=K(x)`$ for $`w_k=kc_k`$. An error at most $`\eta`$ in second derivative gives

```math
 |K(x)-H(x)|\le\eta(1-e^{-x})^2/(2x)\le(\eta/2)\min(x,1/x).
```

The grid sum is at most $`\eta/(1-b^{-1})`$. Take $`\eta`$ small and allow one grid point in the transition.

Round $`-\ln p_i`$ down to the grid $`u_j=(\ln n)/2+jh`$ through the first $J$ with $`u_J\ge\ln n+8`$, clipping at that point. Omit zero modes. This costs at most $`h+e^{-8}/e`$ by $`v\ln(e^{-u_J}/v)\le e^{-u_J}/e`$. At each threshold $`1\le j\le J`$ estimate the survival mass $`\sum_{p_i\le e^{-u_j}}p_i`$ by $`\sum_k w_k C_{t_{jk}}/(2t_{jk})`$, with a fresh shot at the integer nearest $`k e^{u_j}/4`$ for each term. These times are positive for large $n$. The duration sum is $`O(e^{u_J})=O(n)`$. The sum of mean absolute noise errors is $`O(\sum_j e^{-u_j/2})=o(1)`$. The approximation in (2) costs $`O(\sum_j e^{-u_j})=o(1)`$, and rounding costs $`O(n^{-1/2}\log n)`$ since $L$ is Lipschitz and $`\sum_i p_i^2\le n^{-1/2}`$. All constants may depend on the fixed filter. By (3) and mass one, total absolute survival error is at most $`2+o(1)`$ with probability tending to one. Fit a nearest nonincreasing survival vector with entries in $`[0,1]`$ in sum norm as in [the coherent grid construction](j20-coins-charge-cost.md). The fit doubles the error at most. Grid Wasserstein distance equals $h$ times survival error in sum norm, giving total error $`5h+e^{-8}/e+o(1)\lt0.05`$.

## Lower bound, the two families

Set $`x=np`$, so that a continuum density with zeroth and first moments one models uniform sampling of a mode. Its centered log spectrum uses density weighted by $x$ and location $`-\ln x`$. We distinguish with the unit Lipschitz test $`\Phi(v)=\min(1,|v|)`$ after subtracting $`\ln n`$ from the log axis.

We first construct a baseline density $B$ and smooth real signal $F$ of compact support in $`(0,\infty)`$ such that

```math
 \int_0^\infty x^k F(x)\,dx=0\quad (0\le k\le1100),\qquad  c(1+x)^{-3}\le B\pm F\le C(1+x)^{-3}. \qquad (4)
```

Both laws have mass and first moment one and their centered test values differ by more than $0.24$.

Take $`g=2/(1+x)^3`$, which has mass and first moment one on the half-line. Let $U$ be a smooth probability density on $`(0.99,1.01)`$ symmetric about one, and $V$ the equal mixture of its dilations by $`1/4`$ and $`7/4`$. Both have mean one. Start with $`B_0=g/2+(U+V)/4`$, $`F_0=(U-V)/4`$. The test values on the supports of $U$ and $V$ are below $0.02$ and above $0.54$, respectively, so the absolute difference under $`x(B_0\pm F_0)`$ exceeds $0.26$.

For a large **fixed** $P$, add a correction $D$ to $`F_0`$ supported on $`[P,2P]`$. Choose 1101 fixed smooth probability bumps on $`(1,2)`$ whose moment matrix through order 1100 is invertible, by taking narrow bumps about distinct points and using Vandermonde continuity. Dilate them by $P$ and solve the moment equations for their coefficients. After dividing row $k$ by $`P^k`$, the right sides are zero for the first two rows and $`O(P^{-2})`$ for all others. Thus $`\int(1+x)|D|=O(P^{-1})`$. Add the sum of the same dilated bumps with absolute coefficients to $`B_0`$ to dominate the correction. Restore mass and mean of the baseline by two fixed bumps on disjoint intervals in $`(2,4)`$ with distinct means and coefficients $`O(P^{-1})`$. The common floor absorbs this change. For large fixed $P$ this gives (4) and the claimed separation. The upper constant can depend on $P$.

### A common random perturbation

Let $`\Pi`$ subtract multiples of the same two fixed bumps to make the zeroth and first moments zero. For integers $`j,l\ge0`$ take independent standard real normals $`\xi_{jl}`$. Use on $`j\le x\lt j+1`$

```math
 X(x)=(1+j)^{-512}\sum_{l\ge0}(1+l)^{-5/4}\xi_{jl}\cos(\pi l(x-j)).
```

The double sum of $`(1+j)^{-2}(1+l)^{-5/4}|\xi_{jl}|`$ has finite expectation. With probability at least $0.99$ it is below a fixed constant. Call this the good event. On it $`|X(x)|\le C_0(1+x)^{-510}`$, and the same bound with a different constant holds for $`\Pi X`$. Use the signed densities

```math
 \rho_\pm=B\pm F+\epsilon\Pi X . \qquad (5)
```

Choose $`\epsilon\gt0`$ sufficiently small and fixed that on the good event both are probability densities of mean one with the floor and upper envelope of (4) up to constant factors. Their centered test values deviate from their respective deterministic centers by at most $0.01$. We analyze exact linear observations first under the unrestricted Gaussian law, allowing signed functions outside the good event.


## The cost of adaptive Laplace measurements

The exact oracle sees only $`\sigma_\pm=\rho_\pm-B`$. This subtraction is important because the common background need not have high moments. Give the learner the moments of $`\sigma_\pm`$ through order 48 for free. Each duration $t$ reveals all the following scalars

```math
 \int_0^\infty x^l e^{-s x}\sigma_\pm(x)\,dx,  \qquad s=4kt/n,\quad 1\le k\le40,\quad 0\le l\le48 . \qquad (6)
```

All are affine Gaussian observations with square-summable coefficient vectors. Indeed their absolute coefficient sums are finite by the powers in the definition of $X$ and bounded moment-correction functionals. This is a finite dictionary for each fixed $n$ and budget. We show that on paths with $`\sum t\le c_* n`$ the transcript TV under the two signs is arbitrarily small by choosing a sufficiently small constant $`c_*\gt0`$.

### An interpolating shift with small norm on every path

For a given finite path let $`s_i`$ list the positive rates used in (6), each with multiplicity 49 per batch of derivatives. Write $`S_*=\sum_i s_i`$ and suppose $`S_*\le1`$. There is a smooth real function $h$ on the half-line with the same observations as $F$ on this path, including the free moments, and

```math
 \sum_{a=0}^2\|(1+x)^{512}h^{(a)}\|_{L^2(0,\infty)}\le C_F S_* . \qquad (7)
```

To prove this extend $F$ by zero on the negative half-line and write

```math
 P(z)=\prod_i\frac{z-s_i}{z+s_i},\qquad  \mathcal L h(z)=(1-P(z))\mathcal L F(z),  \qquad \mathcal L F(z)=\int_0^\infty e^{-zx}F(x)\,dx .
```

Each factor amounts to convolution with the point mass at zero minus $`2s_i e^{-s_i x}\mathbf1_{x\ge0}\,dx`$. Thus the formula defines a causal smooth $h$ vanishing near zero, exponentially decreasing with all derivatives for each fixed path. Zeros of $P$ give the 49 required derivatives of agreement at each positive rate. At zero, $`\mathcal L F`$ vanishes through order 1100 by (4). So all free moments agree and $`\Pi h=h`$.

For uniform control put $`z=\mathrm i w`$. Each factor has modulus one. Telescoping yields $`|1-P(\mathrm i w)|\le2 S_*/|w|`$ for nonzero $w$. Its individual factors have derivatives of order $`j\ge1`$ bounded by $`2j!s_i/|w|^{j+1}`$. By the product rule, for $`1\le j\le512`$,

```math
 \left|\partial_w^j P(\mathrm i w)\right|  \le C_j\sum_{b=1}^j S_*^b |w|^{-j-b}.
```

Indeed group by the number $b$ of differentiated factors. The products of their rates sum to at most $`S_*^b`$, and distributing $j$ derivatives among the selected factors costs only a constant depending on $j$. On $`0\lt|w|\le1`$ all derivatives through 512 of $`1-P`$ are bounded by $`C S_* |w|^{-1024}`$. For derivative order $k$ of $`\mathcal L F(\mathrm i w)`$ use $`O_F(|w|^{1101-k})`$ there. More precisely, in a product differentiated $`j\le512`$ times, if $b$ derivatives hit $`1-P`$ with $`b\ge1`$, the resulting vanishing power is at least $`1101-(j-b)-2b\ge77`$. For $`b=0`$ only one inverse power is lost. The same estimates hold after including the factor $`(\mathrm i w)^a`$ for $`0\le a\le2`$. On $`|w|\ge1`$ use rapid decay of $`\mathcal L F`$ and all its derivatives and the uniform $`O(S_*)`$ bounds on the multiplier and its derivatives. Plancherel, with frequency derivatives representing spatial powers, proves (7). There is no inverse minimum rate in this bound.

To produce $h$ as a shift of $X$, expand on each unit interval in its cosine basis. For a smooth function $v$ on $`[0,1]`$ its cosine coefficients are at most $`C(1+l)^{-2}\|v\|_{H^2}`$ in modulus. Integrate by parts twice, bounding endpoint derivatives by $`\int |v'|+\int |v''|`$. Here $`H^2`$ uses the function and its first two derivatives in square norm. Dividing the coefficients of $h$ by the standard deviations defining $X$ gives a sequence of squared norm at most

```math
 C\sum_{j\ge0}(1+j)^{1024}\|h\|_{H^2([j,j+1])}^2  \sum_{l\ge0}(1+l)^{-3/2}\le C_F' S_*^2 .
```

The cosine series represents $h$ almost everywhere, enough for all integrals. Scaling the shift by $`2/\epsilon`$ matches the difference of the two mean vectors on every query of this path because $`\Pi h=h`$.

### Why path-dependent shifts bound one pair of transcript laws

The shift above certifies a norm inequality. Neither input law is chosen after the path. Under either unrestricted Gaussian law, condition on the independent policy tape and reveal the requested scalars successively, padding a stopped transcript by deterministic answers. Orthogonalize each Gaussian coefficient vector against the previous ones. If the remainder is zero the conditional deterministic answers agree at a common history by feasibility of the shift. Otherwise the conditional variances coincide and the standardized conditional mean difference equals the inner product of the shift with the normalized remainder. This follows by subtracting the same regression on earlier answers under both signs. Regression can be used simultaneously for all choices since the dictionary and path length are finite. Equivalently one can first project the entire Gaussian process to the finite span of the dictionary.

On each completed path use **one** shift matching all its means. The sum of squared standardized mean differences along that path is at most its squared norm by orthogonality. The relative entropy chain rule for the two transcript laws now gives, in nats,

```math
 D_{\rm KL}\le C_{F,\epsilon}\sup_{\rm paths} S_*^2,  \qquad S_*\le 49\cdot4\left(\sum_{k=1}^{40}k\right)\sum t/n. \qquad (8)
```

Here the Gaussian conditional relative entropy is half the squared standardized shift. The inequality remains true with the independent tape included. Thus choose $`c_*`$ small enough for $`S_*\le1`$ and TV at most $0.1$ by Pinsker. Conditioning each prior on the good event increases the transcript TV bound by at most $0.02$ in total. The conditioning is applied after (8), so it need not preserve Gaussian regression.


## From the stronger oracle to actual count experiments

We give the conversion explicitly because exact continuum Laplace values are neither the physical data nor a direct model of the shot noise. In the following all constants are independent of the good realization and the allowed time.

### Constructing the hidden finite lists

Truncate (5) to $`[0,R]`$ with $`R=n^{1/32}`$. Apply the same two-bump correction as in $`\Pi`$ to restore mass and mean to one. Equivalently use the sum of the known corrected truncation of $B$ and $`\Pi(\mathbf1_{[0,R]}\sigma_\pm)`$. The common correction is $`O(R^{-1})`$ and the signed correction has coefficients $`O(R^{-508})`$ for large $n$ by the tail bound on $X$ and compact support of $F$. The corrected densities still lie between fixed positive multiples of $`(1+x)^{-3}`$.

Use [the equal-weight design bound](j20-synth-spectrum-design.md) `0ecca6ec5` from [Kane, Theorem 4](https://arxiv.org/pdf/1112.4900v3#page=5), with degree $`D=\lfloor n^{1/5}\rfloor`$. The required floor $`c(1+x^2)^{-2}`$ holds and $`R^3 D^3=o(n)`$. Choose exactly $n$ nodes matching the polynomial moments and take $`p_i=x_i/n`$. These have mass one and cap $`R/n\le n^{-1/2}`$. Choices can be made Borel in the moment vector. Feasibility in any fixed closed box of $`[0,R]^n`$ is closed in that vector by compactness. Recursively bisect and take the first feasible subbox.

The actual finite spectra tested by $`\Phi(\cdot-\ln n)`$ have values within $`o(1)`$ of their respective continuum values on the good event. Indeed $`x\Phi(-\ln x)`$, with value zero at zero, is uniformly Lipschitz on the positive half-line by its piecewise derivative. Its degree $D$ Bernstein approximation on $`[0,R]`$ has error $`O(R/\sqrt D)`$ by binomial variance. Truncation and correction have vanishing cost using the first moment tail. Thus each prior puts all its test values within $`0.01+o(1)`$ of its own deterministic center.

### Computing projected powers from (6)

For each $`1\le j\le40`$ we want the sum of $`q_t(p_i)^j`$ on the **same** hidden array at every duration. We show uniform approximation error $`O(n^{-12})`$ in these sums using (6). Take $`t\le n`$. On the complex disk $`|x|\le n^{1/3}`$ set $`p=x/n`$. The arcsine square is analytic at zero and $`r=4p+O(p^2)`$ analytically. From (2) the probability has the form

```math
 q_t(x/n)=U_t(x)+V_t(x)e^{-4tx/n},\quad  U_t=\frac12+\frac{r e^{-(1-r)t}}{2(1-2r)},\qquad  V_t=-\frac{(1-r)e^{-(r-4p)t}}{2(1-2r)} . \qquad (9)
```

Both coefficients are analytic and bounded by a constant on this disk, since $`\Re(1-r)\ge1/2`$ and $`t|p|^2\le n^{-1/3}`$. Therefore the $j$-th power is a sum over $`0\le k\le j`$ of exponentials $`e^{-4ktx/n}`$ times uniformly bounded analytic coefficients on that disk. For real $`0\le x\le R`$ the Taylor polynomials of those coefficients through order 48 cost at most

```math
 O\left((R/n^{1/3})^{49}\right)=O(n^{-49\cdot29/96})
```

in sup norm by Cauchy's estimate. Their individual coefficients are bounded. Consequently integrating the approximation against $`\sigma_\pm`$ on the full half-line requires exactly the oracle data, with the free moments at $`k=0`$. Replacing this integration by the corrected truncation changes the result by $`O(R^{-461})`$, since $`\int_R^\infty x^{48}(1+x)^{-510}\,dx=O(R^{-461})`$. The known corrected $B$ contribution on $`[0,R]`$ can be added without information about the sign or random function. Only the polynomial-exponential approximation is integrated against the unrestricted signed tail. No probability at an out-of-range transmission is needed.

Finally the true projected function $`q_t(x/n)^j`$ itself has sup norm at most $`C e^{C R}`$ on the disk $`|x|\le2R`$ by (9). Its degree $D$ approximation on $`[0,R]`$ therefore costs at most $`C e^{C R} 2^{-D}`$. The hidden quadrature passes these averages with negligible error. Even after multiplication by $n$, the three bounds give the asserted $`O(n^{-12})`$ error in sums.

### Simulating a fresh count and finishing the lower bound

For every requested time choose a list in $`[0,R]^n`$ whose 40 power sums of the projected probabilities match the computed sums to $`n^{-10}`$. Here a list entry $x$ gives probability $`q_t(x/n)`$. Such a list exists on the good event for large $n$ by the preceding paragraph, and one can select it measurably by the closed-box procedure. On other inputs where infeasible use a fixed dummy count. Draw a fresh simulated count from the selected Bernoulli parameters. The surrogate list may change with the requested time. We compare each conditional count with the original **fixed** hidden list.

* For $`t\le\sqrt n`$, all probabilities are at most $`8tR/n\le8n^{-15/32}`$ by [the integral bound after (3)](j20-coins-site-dephasing.md). In the log of the generating function expand each $`\log(1+(z-1)q)`$ through order 40. The difference in coefficient one-norm through this order is $`O(n^{-10})`$ by the sum errors, using $`\|(z-1)^j\|_1=2^j`$. The combined tail is $`O(n(16n^{-15/32})^{41})`$. Multiply one generating function of norm one by the exponential of the log difference minus one. The resulting TV is $`o(n^{-1})`$.
* For $`\sqrt n\lt t\le n`$, a fixed fraction of the true nodes lie in $`[1,2]`$ by the density floor and the Bernstein approximation of a fixed tent there. On that interval (2) gives $`q_t\ge c t/n`$ and $`1-q_t\ge1/3`$ for large $n$. Indeed $`1-e^{-4tx/n}\ge c' t/n`$ for $`0\le t/n\le1`$ and the error is $`O(1/n)`$. The count variance is at least $`c''\sqrt n`$ and the simulated variance differs by $`O(n^{-10})`$ by the first two power sums. Both characteristic moduli on $`[-\pi,\pi]`$ are bounded by $`e^{-c'''\sqrt n\,v^2}`$ by multiplication of Bernoulli moduli. Outside $`|v|\le n^{-1/8}`$ this is negligible. Inside use the same order-40 log expansion at $`z=e^{\mathrm i v}`$, with total error $`O(n^{-10}+n^{1-41/8})`$. Exponentiation costs no factor since the log real parts are nonpositive. Fourier inversion and summation over $`n+1`$ counts give TV $`o(n^{-1})`$.

All bounds hold uniformly. A policy with total cost at most $`c_* n`$ uses at most $n$ shots for $`c_*\le1`$. Enforce that cap even on impossible simulated histories. Couple on matching histories for each good input. The full count experiment differs from the simulation by $`o(1)`$ TV. Combining with (8) and conditioning shows that the two actual mixture transcripts have TV at most $`0.12+o(1)`$. But an estimator meeting the required confidence on every list would allow testing the two signs by the midpoint of their deterministic test centers. The test is unit Lipschitz, and $`0.05+0.01+o(1)`$ is strictly below half the center gap. Thus TV would be at least $`1/3`$, a contradiction.


## What transfers and what required a new argument here

* [Celardo et al., IV.A (10)](https://arxiv.org/pdf/1111.5443#page=4) give the site dephasing equation specialized in [COINS](j20-coins-site-dephasing.md) `886ffb46f`. The growing upper schedule replaces the squared-sine filter of [the coherent sum budget](j20-coins-charge-cost.md) `07e8be175` by (3). We use the specified independent reset dynamics, with no laboratory or mixed-state inference claim.
* The sum of Laplace rates is a classical approximation parameter. After $`y=e^{-x}`$, [Newman's inequality as given by Erdélyi, Theorem 1.3](https://people.tamu.edu/~terdelyi/papers-online/LpJAT_rev.pdf#page=2) bounds a derivative for fixed exponential sums in terms of the sum of distinct exponents. [Borwein and Erdélyi, pp. 7–8](https://people.tamu.edu/~terdelyi/papers-online/Fullmuntz.pdf#page=8) use transform zeros and the Blaschke condition in the full Müntz problem. A fixed-list separation alone can depend on the realized duration list. In (7) the product matches all queried derivatives with a small shift in a single weighted Gaussian model, uniformly over the realized positive rates and multiplicities.
* The finite Gaussian step (8) is a prior consequence. See [Bect, Bachoc and Ginsbourger, Proposition 2.6](https://arxiv.org/pdf/1608.01118#page=6) on sequential Gaussian conditioning and [SYNTH](j20-synth-adaptive-gaussian.md) `4c9b0dbff` for the pathwise norm argument. The physical count observations require the additional reduction (9), including the fast exponential, exact finite-list normalization, short shots and variance smoothing. The common background has infinite higher moments and enters only after truncation.

The pre-test prediction allowed sublinear duration by extrapolation from a narrow Laplace band. Extrapolation from arbitrarily many exact values on an interval does not account for the sum of their arguments. Inequality (8) resolves that issue for the present noisy observations. Archive and primary searches covered Laplace approximation, exponential sums, Gaussian adaptive observations, spectral recovery and dephased charge measurements. No matching statistical statement was located. Priority and independent verification of the full proof remain open. Reopen on a failure of uniform interpolation, a counterexample to the simulation at (9), or a matched prior result.

[Lean](j20-coins-damped-spectrum.lean) checks the initial conditions and scalar equation for (2), the factor modulus and a two-coordinate innovation identity. Reported axioms are `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-damped-spectrum.py) tests repeated rational zeros and boundary moduli, distant point corrections through degree 16, and degree-48 extraction in (9) numerically through power 40. The proof for smooth corrections through degree 1100, uniform analytic estimates, probability and statistical claims are by hand.
