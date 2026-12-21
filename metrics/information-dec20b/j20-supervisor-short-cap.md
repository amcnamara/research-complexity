# The exposure cost of short shots with two adaptive pools

06:00 UTC audit of the [duration converse](j20-coins-pool-duration-cap.md) and the [swap bound](j20-supervisor-duration-swaps.md). The useful reference population here has identical sites. Its transcript leaves a hidden permutation uniform, even for adaptive choices.

**Claim.** For the [joint calibration experiment](j20-coins-joint-pool-calibration.md), the minimum exposure for error $`0.05`$ and uniform success $`2/3`$ is $`\Theta(n^3/T^2)`$ for integer caps $`3\le T\le\sqrt n`$. Constants are uniform. The lower bound allows worst-case expected cost and the upper bound uses a deterministic cost cap. For $`T\le2`$ the task is impossible at any exposure. This leaves a gap for larger sublinear caps.

There are $n$ fixed sites, $`\sum p_i=1`$, $`0\le p_i\le n^{-1/2}`$, $`1\le\gamma_i\le2`$ and $`1/2\le\eta_i\le3/4`$. All three parameters can vary together. A shot reads the two counts of a chosen bipartition from fresh independent bits at one integer duration $`1\le t\le T`$, paid once. For a site put $`z=4(\arcsin\sqrt p)^2`$ and

```math
 Z''+\gamma Z'+z Z=0,\quad Z(0)=1,\quad Z'(0)=0,\quad
 Q_t(p,\gamma)=(1-Z(t))/2,\quad q_t=\eta Q_t.
```

Estimate $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$ in line Wasserstein distance of order one. Randomization and computation are free.

## Uniform reference and reverse divergence

Fix $`\gamma=3/2`$, $`u=1/n`$ and $`e=5/8`$. The reference has $`p=u,\eta=e`$ throughout. Its rival has $`p=au,\eta=e/a`$ with equally many values $`a=0.85,1.15`$ and one extra $`a=1`$ if odd, uniformly permuted once. Both are legal. The distance from the point target of the reference tends to $`(0.85|\ln 0.85|+1.15\ln 1.15)/2\gt0.1`$.

For $`\tau=t/n`$ and $`t\le\sqrt n`$, the response in the rival is

```math
 (e/a) Q_t(au,\gamma)=e(c_t u + a b_t u^2)+O(\tau^3),
 \qquad c_t\asymp t,\quad |b_t|\le C t^2. \qquad (1)
```

Indeed $`Z=1-zK Z`$, where $`K`$ is causal convolution with $`(1-e^{-\gamma v})/\gamma`$. Its sup norm on $`[0,t]`$ is at most $t$. Expand twice using $`z=4p+O(p^2)`$ analytic at zero, retaining the second coefficient. The remainder bound follows by the geometric series and $`t\ge1`$. The first coefficient is $`c_t=2K1(t)`$. Thus responses are comparable to $`\tau`$, their range is $`O(\tau^2)`$, and their average differs from the reference by $`O(\tau^3)`$ since the average of $a$ is one.

In the rival only, replace each count by an independent binomial at its cell mean. In the [parent's direct count expansion](j20-coins-pool-duration-cap.md#comparing-cell-laws-at-the-needed-precision), the standardized deviations are now $`O(\tau^{3/2})`$. The linear term vanishes and the sum from degree two costs $`O(\tau^6)`$ in KL per shot, uniformly in cell size. This comparison runs from the actual rival to the replacement, including permutation and tape.

Compare the reference to the replacement in the other direction, adjoining the same independent uniform permutation to the reference. Given any reference history and tape the chosen cell of size $k$ is independent of this permutation. For nonempty cells the conditional mean square of the difference of success probabilities is therefore $`O(\tau^4/k+\tau^6)`$ by sampling without replacement. The binomial KL is bounded by this squared difference times $`Ck/\tau`$ before averaging. Empty cells cost zero. Both cells together cost at most

```math
 C(\tau^3+n\tau^5)\le 2C\tau^3,
 \qquad n\tau^2=t^2/n\le1. \qquad (2)
```

With path cost $D$, the chain rule in each direction gives at most $`CDT^2/n^3`$ since $`\sum \tau^3\le DT^2/n^3`$. Pad after stopping. Pinsker and the triangle inequality make TV strictly below $`1/6`$ at a sufficiently small multiple of $`n^3/T^2`$. Truncation at twelve times worst-case expected cost loses at most $`1/12`$ success. The separated targets would then yield a test with success at least $`7/12`$ in each world, a contradiction.

## Why two observations fail and three work

By the [two-slope calculation](j20-coins-continuous-pools.md#the-two-slopes-distinguish-a-continuum), $`c_2/c_1`$ has strictly negative derivative throughout the damping interval. For instance the kernel defining $`c_2`$ puts more relative weight at large times than that of $`c_1`$, so its logarithmic derivative is strictly smaller. The ratio $`Q_2/Q_1`$ extends analytically across $`p=0`$ with that limit.

For cap two modify the rival separately for each $a$. The implicit function theorem gives damping $`\gamma_a(u)\to3/2`$ making its ratio at $`au`$ equal the reference ratio at $u$. Set efficiency to $`e Q_1(u,3/2)/Q_1(au,\gamma_a(u))`$. Its limit $`e/a`$ is strictly interior. Now the two site probabilities agree exactly at both times. Even the entire labeled bit records under adaptive choices have identical laws. The targets retain the same separation.

For the upper bound let $`d=T`$ when $T$ exceeds an absolute constant and $`d=3`$ otherwise. Thus $`d\asymp T`$. The following map has a uniformly Lipschitz inverse on its image for large $n$, using continuous extension at zero,

```math
 (\gamma,x)\longmapsto
 \left(\frac{Q_2}{Q_1},\frac{Q_d}{d Q_1}\right),
 \qquad p=x/d,\quad 0\le x\le d/\sqrt n. \qquad (3)
```

For large $d$ it converges in $`C^1`$ on $`[1,2]\times[0,1]`$ to

```math
 \left(\frac{c_2}{c_1},\frac{1-e^{-4x/\gamma}}{2x c_1}\right).
```

Indeed the slow root $`r=(\gamma-\sqrt{\gamma^2-4z})/2`$ satisfies $`dr=4x/\gamma+O(x^2/d)`$. In $`2Q_d=1-e^{-dr}-r(e^{-dr}-e^{-d(\gamma-r)})/(\gamma-2r)`$, the correction after division by $x$ is $`O(1/d)`$ with its first derivatives, by analyticity of $`r/p`$ and exponential decay of the fast term. For the first term use $`(1-e^{-v})/v=\int_0^1 e^{-av}\,da`$ at $`v=dr`$. Also $`dQ_1/x=c_1+O(1/d)`$ with first derivatives. The triangular limit has both diagonal derivatives bounded away from zero in absolute value, giving a global lower Lipschitz bound that survives small derivative perturbations on this rectangle.

For $`d=3`$ put $`F=(1-Z)/z`$. At $`z=0`$ the Laplace transforms in time of $`F,\partial_\gamma F,\partial_z F`$ have common denominator $`s^3(s+\gamma)^2`$ and respective numerators $`s(s+\gamma),-s,-1`$. This follows by differentiating $`1/[s(s^2+\gamma s+z)]`$. Their values at times one, two and three form an invertible matrix. A vanishing combination there would have five zeros counting the double zero at time zero. It is a quadratic polynomial plus a linear polynomial times $`e^{-\gamma t}`$. Its third derivative has at most one zero unless identically zero, contradicting Rolle's theorem or forcing the whole combination to vanish. The numerators are independent. Since $`F(1)\gt0`$ and $`z'(0)=4`$ in the mass parameter, the two ratios in (3) have nonsingular Jacobian along $`x=0`$. There they separate damping values by the first coordinate. If inverse Lipschitz constants diverged on shrinking strips, a compactness subsequence of offending pairs would have to converge to the same boundary point. Integrating the Jacobian along their segments contradicts nonsingularity there.

## A schedule using only singleton pools

Use the [parent's log grid](j20-coins-continuous-pools.md#paying-for-accuracy-over-a-growing-number-of-scales) with fixed small spacing $h$ and large $B$. Set $`v_j=\ln n+B-jh`$, $`s_j=e^{v_j}`$, stopping at the first $`s_J\le\sqrt n`$. With the tent $`\phi(v)=(1-|v|/h)_+`$ the desired grid weights for $`1\le j\le J`$ are $`w_j=\sum_i p_i\phi(\ln(s_j p_i))`$, zero contribution at zero. Put the remainder at index zero. The transport cost is at most $`h+e^{-B}/e_{\rm nat}`$ where $`e_{\rm nat}=\exp(1)`$, by linear interpolation and bounding each excess tail contribution by $`\max_{p\gt0}p(\ln(1/p)-v_0)_+`$.

At each index $`j\ge1`$ write $`s=s_j`$ and $`\delta_j=\delta/(1+j)^3`$. Sample

```math
 m_j=\left\lceil K(n/s)^2\delta_j^{-2}\right\rceil
```

independent uniform sites with replacement. For each sampled site estimate $`q_t/t`$ from its singleton count at $`t=1,2,d`$, using

```math
 \left\lceil A(1+j)\delta_j^{-2}s^3/(td^2)\right\rceil
```

fresh shots at that time. With probability at least $`5/6`$ all estimates differ from their means by at most $`\delta_j(d/s)\max(p,1/s)`$. Indeed $`q_t\le Ctp`$ by the response formula or convolution, and $`d/s\le e^h`$. Bernstein's inequality gives failure at most $`2\exp(-cA(1+j))`$ per estimate. Choose $A$ last since $`m_j`$ grows at most exponentially in $j$ for fixed design constants.

Estimate $`g_s(p)=p\phi(\ln(sp))`$ as follows. Since $`q_1\asymp p`$, retain estimates of $`q_1`$ in $`[a_0/s,a_1/s]`$ for fixed sufficiently small positive $`a_0`$ and large $`a_1`$. Output zero outside. On the simultaneous good event, for small enough $\delta$ the gate retains every site on the tent and retains only $`p\asymp1/s`$. On retained sites form the two ratios from the three estimates, doubling the second-time normalized mean in the first ratio. Project onto the compact image in (3) and invert. The ratio errors are $`O(\delta_j d/s)`$, so the resulting mass estimate differs by $`O(\delta_j/s)`$. The function $`g_s`$ is uniformly Lipschitz for fixed $h$. Thus its plug-in error per site, including rejections, is at most $`C_h\delta_j p`$.

Multiply the sample average by $n$ to estimate each weight. For the oracle average using exact masses the expected absolute error is at most $`C_h n/(s\sqrt{m_j})\le C_h\delta_j/\sqrt K`$ by boundedness. On the good event the additional error is bounded by $`C_h\delta_j`$ times $n$ times the sample average of the masses. That multiplier has unconditional mean one. The expected sum of absolute errors weighted by $`jh`$ and restricted to the good event is therefore $`O_h(\delta)`$. Fit a probability vector minimizing the same weighted discrepancy. The true grid weights are feasible and transport through index zero costs at most twice the original weighted error. Choose $h$ small and $B$ large, then $\delta$ small so Markov's inequality loses at most $`1/6`$ more probability at the remaining tolerance.

Finally $`s\ge e^{-h}\sqrt n`$, $`d\le\sqrt n`$ and $`s\le e^B n`$, so ceilings change only constants. Total exposure is bounded by

```math
 C\sum_{j=1}^J (1+j)^{13} n^2 s_j/d^2
 \le C' n^3/T^2.
```

The schedule uses no site information beyond legal singleton queries. The count comparison is essential for the lower bound with arbitrary large pools.

**Checks.** [Python](j20-supervisor-short-cap.py) verifies 5,451 subset identities and numerically tests six two-time aliases, 165 local determinants and 165 mean cancellations. [Lean](j20-supervisor-short-cap.lean) checks three scalar steps at trust zero. The statistical and analytic arguments are by hand. Independent review, priority and sharp dependence on accuracy remain open.
