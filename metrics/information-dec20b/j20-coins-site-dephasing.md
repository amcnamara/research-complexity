# Fixed site dephasing doubles the duration exponent for estimating ideal entropy

COINS · `j20-coins-site-dephasing` · 21 December 2026 UTC · start `5f7fea49d`

## Decision

**The exponent changes from one half to one.** For fixed $`\beta\ge0`$, maximum integer duration $`T=\lfloor n^\beta\rfloor`$ and any diverging shot budget $`M=O(n^A)`$ with fixed $A$, the minimax absolute error radius in bits at success $`2/3`$ is

```math
 r(n,M,\beta)=\left(\frac{1-\min\{1,\max\{1/2,\beta\}\}}{2}+o(1)\right)\log_2 n. \qquad (1)
```

The lower bound holds even without divergence. At $`T=n`$, $`O(\log^2 n)`$ shots give bounded error. A duration of $`\lfloor n/\ln n\rfloor`$ already suffices for sublogarithmic error with any diverging shot count. Thus the necessity in (1) concerns a fixed **power** below one.

Keep the [coherent comparison](j20-coins-charge-duration.md) `4856e37eb`, including fresh preparations each with one left occupation per mode pair. Unknown fixed $`p_i\in[0,n^{-1/2}]`$ sum to one and $`\theta_i=\arcsin\sqrt{p_i}`$. The target remains the unit-time entanglement of the **ideal pure state**, $`S=\sum_i h_2(p_i)`$, with binary entropy in bits. The changed observation is a sum $`C_t`$ of independent Bernoulli variables at a common chosen integer time $`1\le t\le T`$. For a pair with parameter $p$ write $`a=(\arcsin\sqrt p)^2`$. The transfer probability obeys

```math
 q_t(p)=(1-z(t))/2,\qquad z''+z'+4a z=0,\qquad z(0)=1,\quad z'(0)=0. \qquad (2)
```

Choose each duration using earlier totals and independent coins. Only one total is observed per fresh shot. No pairing of observations across times, individual readout or observation of the dephasing environment. Computation is free. Maximum duration and shot count are charged separately, so total evolution time is at most $`MT`$.

This is a diagonal-noise specialization of [Haken and Strobl's model](https://www.polymerphysik.uni-freiburg.de/abstracts/1973%2C3stro). In [Celardo et al., IV.A (8)–(10)](https://arxiv.org/pdf/1111.5443#page=4) take the off-diagonal damping rate and $`\hbar`$ equal to one and remove all sinks. Use the two-site Hamiltonian $`\sqrt a\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix}`$. The left minus right population $z$ and real off-diagonal entry $x$ satisfy $`z'=-4\sqrt a\,x`$, $`x'=\sqrt a\,z-x`$. Eliminating $x$ gives (2). Independent pairs and resets are assumptions on the experiment. The estimated quantity is distinct from entanglement after this noisy evolution.

## Upper bound from a single observable at random durations

Write $`S_e=(\ln2)S`$ and $`H=\sum_{i:p_i\gt0}p_i\ln(1/p_i)`$. The [rare-list bound (2)](j20-coins-rare-charge.md) `d4a4a2e38` gives $`0\le S_e-H\le1`$. For small $a$ the decay rates from (2) are $`(1\pm\sqrt{1-16a})/2`$. The slow one is $`4p+O(p^2)`$. We retain the transient in the following integral identity to control all observed times.

The derivative of $`(z')^2+4a z^2`$ equals $`-2(z')^2`$, so $`|z|\le1`$ for positive $a$, and $`z=1`$ when $`a=0`$. Put $`(Kf)(t)=\int_0^t(1-e^{-(t-s)})f(s)\,ds`$. Integration of (2) gives

```math
 q_t=2a(K1)(t)-4a(Kq)(t),\qquad (K1)(t)=t-1+e^{-t}. \qquad (3)
```

For $`p\le1/2`$, integrating the derivative of arcsine gives $`p\le a\le p/(1-p)`$. In particular $`a\le4p`$ and $`a-p\le4p^2`$. Since $`0\le q_t\le1`$, (3) yields $`q_t\le8pt`$ for all real $`t\ge0`$, and $`0\le(Kq)(t)\le4pt^2`$. Substituting back yields

```math
 |q_t-2pt|\le8p+64(pt)^2,\qquad t\ge1. \qquad (4)
```

For any positive integer $J$ this implies the following uniform estimate, including zero by continuity,

```math
 \sum_{t=1}^J\frac{q_t(p)}{2t^2}=p\ln\min(J,1/p)+O(p). \qquad (5)
```

Indeed through $`\min(J,\lfloor1/p\rfloor)`$ the main term sums to $p$ times a harmonic number, and the error sums to $`O(p)+O(p^2/p)`$. The remaining terms cost $`O(p)`$ using $`q_t\le1`$.

Take $`J=\min(T,n)`$ and $`L_J=\sum_{t=1}^J 1/t`$. Independently each shot choose $t$ with probability $`1/(tL_J)`$ and use $`Y=L_J C_t/(2t)`$. By (5),

```math
 S_e-\mathbb E Y=\sum_{i:p_i\gt0} p_i\max\{0,\ln(1/(Jp_i))\}+O(1).
```

The displayed sum is between zero and $`\ln(1+n/J)`$, by replacing the maximum by $`\ln(1+1/(Jp_i))`$ and applying Jensen with weights $`p_i`$. Also $`\mathbb E C_t\le8t`$ and independence gives $`\mathbb E C_t^2\le64t^2+8t`$, so $`\mathbb E Y^2\le18L_J^2`$. With probability at least $`3/4`$, the sample mean differs from its mean by at most $`9L_J/\sqrt M`$. Add $`\tfrac12\ln(1+n/J)`$ and divide by $`\ln2`$. This gives the claimed upper bound for $`\beta\ge1/2`$. Below that use the no-shot midpoint since $`(\ln n)/2\le S_e\le\ln n+1`$.


## Lower bound against adaptive schedules

Suppose $`\beta\lt1`$. Fix $`\max(1/2,\beta)\lt\alpha\lt1`$ and an integer $`d\ge4`$ with $`(d+1)(\alpha-\beta)\gt A+1`$. The [integer multiplicity construction (4)](j20-coins-charge-duration.md) uses only $`1/2\le\alpha\lt1`$ and fixed $d$ for list feasibility. It supplies two lists of length $n$ of mass one, cap $`n^{-\alpha}`$, equal sums of powers through order $d$ and ideal entropies separated by $`(1-\alpha)\log_2 n+O_d(\log\log n)`$ bits. The shared powers are those of $p$ before the observation map.

Put $`u=1/(128T)`$. For series in $p$ with continuous coefficients on $`[0,T]`$ use the norm $`\sum_{k\ge0}u^k\|f_k\|_\infty`$ for coefficients $`f_k`$. This is a complete submultiplicative norm by absolute convolution. The power series of $`a(p)`$ has nonnegative coefficients by integrating the binomial series for the derivative of arcsine and squaring. Its norm equals $`a(u)\le4u`$. The integral operator $K$ acts on each coefficient with norm at most $T$. Thus (3) converges by geometric iteration in this norm, since $`4T a(u)\le1/8`$. Evaluating recovers the unique solution for $`0\le p\le u`$. With $`N=\|q\|`$,

```math
 N\le 2T a(u)+4T a(u)N,\qquad N\le1/14. \qquad (6)
```

For fixed $t$, expand $`\log(1+(w-1)q_t(p))=\sum_{k\ge1}A_{k,t}(w)p^k`$. Taking coefficient one-norm in the count variable $w$ and the same weighting in $p$ bounds the summed norm by $`\sum_{j\ge1}(2N)^j/j\le\ln2`$. The real argument $`p\le n^{-\alpha}`$ has ratio $`\xi=n^{-\alpha}/u\le128n^{\beta-\alpha}=o(1)`$. After summing over the modes the first $d$ terms agree for the two lists. The difference of summed logs has coefficient one-norm in $w$ at most $`2n(\ln2)\xi^{d+1}`$. Each count generating function has norm one. Multiply one by the exponential of the log difference minus one to bound single-shot TV, uniformly in time, by

```math
 \tfrac12\left(\exp(2n(\ln2)\xi^{d+1})-1\right)=o(n^{-A}).
```

Equal histories with shared tapes choose the same duration. Couple the fresh counts maximally until a mismatch. The full transcript TV is $`o(1)`$ by summing over the budget. Success on both lists below half their gap would force TV at least $`1/3`$ by thresholding the estimate. Let $n$ grow and then decrease $`\alpha`$ to $`\max(1/2,\beta)`$. This proves (1). The difference from the coherent case is the weighting radius in (6), proportional to $`1/T`$ here and $`1/T^2`$ there.

## Scope and verification

The known dynamics in [Celardo et al., equation (10)](https://arxiv.org/pdf/1111.5443#page=4) specify the noise term. [Keraitis v1.0, Theorems 1–3 and Section 5.4](https://doi.org/10.5281/zenodo.24984215) treats exact cumulants and error given a covariance model. Theorem 3 there gives the Chebyshev expansion. Turning it into a series of mean counts in `4856e37eb` relies on trigonometric rotations. Equation (5) replaces that series in the dephased experiment. A related idea in [Chao, Wang and Jost, equations (1)–(4a)](https://doi.org/10.1111/2041-210X.12108) represents entropy using slopes of the expected species richness curve for iid draws. That curve uses absence probabilities $`(1-p)^t`$. Here the observed saturation follows (2), including the fast transient, and the lower bound covers the whole noisy count law. Searches of the archive and primary literature on Haken–Strobl dynamics, entropy inference, discovery curves and charge statistics found no matching statistical threshold. Independent review and priority are open.

This compares the observation time needed to infer the same ideal functional under two specific readouts. No claim is made for unknown dephasing rates, correlated reservoirs, entropy of mixed states or laboratory feasibility. Reopen on a matched prior result, a defect in the uniform norm bound or a change of measurement model.

[Lean](j20-coins-site-dephasing.lean) checks elimination of the coherence, the algebra in (4) after the integral bounds, and the scalar contraction in (6), with `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-coins-site-dephasing.py) tests exact coefficient majorants, both decay regimes and the truncated entropy comparison. Numerical tests illustrate the bounds. The integral and statistical arguments are by hand.
