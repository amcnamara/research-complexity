# When disclosure before measurement saves exposure

MIX · rep-dec25 · cr-early · partition · candidate theorem, hand proof

**Knowing the partition before choosing pools gives an order saving exactly when both the duration cap and the cell count are sublinear**, for any fixed $`0\lt\varepsilon\le1/4096`$ in the [model and range of the converse](converse.md). The comparison uses worst expected duration and unrestricted storage. It allows joint answers on all unions, adaptive acquisition, the full nuisance ranges, heterogeneous cells and any dependence of the partition on the input independent of experimental randomness.

Let $E$ denote the early optimum and $B$ the blind optimum, whether disclosure is before encoding or after the report. In the latter case allow an arbitrarily large fixed report. For sufficiently large $n$, integer $`3\le T\le n`$ and $`d=10j`$ with $`1\le j\le n/40960`$ integral,

```math
 B=\Theta_\varepsilon(d n^3/T^2),\qquad
 \frac{E}{B}=
 \begin{cases}
 \Theta_\varepsilon(\max\{d,T\}/n) & T\ge24\ln n,\\[0pt]
 O_\varepsilon(d/n+T/\sqrt n) & T\lt24\ln n .
 \end{cases} \qquad (1)
```

The lower bound $`E/B=\Omega_\varepsilon(\max\{d,T\}/n)`$ holds throughout. For example at $`T=\lceil\sqrt n\rceil`$ and ten cells the two prices are of orders $`n^{3/2}`$ and $`n^2`$. Constants in (1) can depend on tolerance. The short-cap bounds need not match. No optimal dependence on shrinking tolerance for early acquisition is claimed.

The [converse](converse.md) supplies both lower bounds. For the blind upper bound use the [two-batch estimate](../../../../../../../../metrics/information-dec20b/j20-supervisor-positive-report.md) at `d27f426d35af5163930612aee2e0b325535e9bec` on the list of $`2^d`$ unions. A simpler fixed-accuracy argument is given below. All upper bounds have hard duration caps and use private coins. No test requires simultaneous success for different partitions.

## Common physical facts and a way to weight a count

Write $`q=q_1`$ at a site, $`Q_t=q_t/\eta`$ and
$`c_t(\gamma)=2\int_0^t(1-e^{-\gamma v})/\gamma\,dv`$. We have $`c_0p\le q\le C_0p`$ for positive absolute comparison constants (here $`c_0`$ denotes a lower bound), $`q_t\le Ctp`$, and $`q_2/q=c_2/c_1+O(p)`$ for $`p\gt0`$. The ratio $`c_2/c_1`$ has derivative strictly negative on the compact damping interval. Indeed $`c_t=2\int_0^t(t-s)e^{-\gamma s}ds`$, so its logarithmic derivative is minus the mean of $s$ with that weight. Increasing $t$ from one to two strictly increases the mean by increasing the relative weight at larger $s$. See also the [short-cap inverse](../../../../../../../../metrics/information-dec20b/j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work) at `1c7d344cfa52c622b7e75c614c9fad6534468dfe`.

For coefficients $`0\le w_i\le W`$ fixed by earlier data, include each addressed site independently with probability $`w_i/W`$ in a fresh pool, ignoring the complement count. Multiplying the count by $W$ gives mean $`\sum_i w_i q_{i,t}`$ and variance at most $`W\sum_i w_i q_{i,t}`$ conditional on the earlier data. This follows by independence of the inclusion and response bits and includes the randomness of the mask itself. Use two shots for signed coefficients, one for each sign. Empty masks can return zero without a shot. The masks below lie within one cell, so the other pool can always be nonempty.

## Longer durations

Here $`T\ge24\ln n`$. The fast transient has decayed at the durations we will use. The second difference cancels an unknown offset and slope at each individual site. A coarse estimate of the multiplier then suffices.

### A screened sample with paid inclusion probabilities

Make $`M=\lceil A d n/T\rceil`$ duration-one singleton trials **at each site**. Retain a site if it hits at least once. Indicators $`I_i`$ are independent with probabilities $`s(q_i)`$, where $`s(v)=1-(1-v)^M`$ and $`q_i`$ here means the duration-one probability at site $i$. These probabilities are unknown. The expected number retained is at most $`C_0 M`$. First analyze without aborting, then abort with a fixed fallback if more than $`K M`$ sites survive, losing at most $`C_0/K`$ in success probability.

The hypothetical cell totals of $`I_i p_i/s(q_i)`$ are unbiased, omitting zero masses. The sum of their variances is at most $`C/M`$, since $`1/s(v)\le1+1/(Mv)`$ for $`0\lt v\le1`$. Thus expected total absolute cell error is at most $`C\sqrt{d/M}`$, arbitrarily small for large $A$.

At each retained site use $`\lceil P n\rceil`$ fresh singleton shots at each of times one and two to get pilot means $y,z$. Clip $y$ from above at $`2C_0/\sqrt n`$. Discard if $`y\lt\alpha/n`$. Here $`\alpha\gt0`$ is small. Otherwise project $`z/y`$ onto the range of $`c_2/c_1`$ and invert for $`\widehat\gamma`$. With a small fixed $`\rho\gt0`$ choose

```math
 L_0=\lfloor T/3\rfloor,\quad L=\min\{L_0,\lfloor\rho/y\rfloor\},\quad
 F(v)=v^2 c_1(v)/8,\quad
 w=\frac{F(\widehat\gamma)}{s(y)yL^2}.
```

For large $n$, $`L\ge 6\ln n`$ by clipping. Our intended conditional contribution is $`w D_L`$ with

```math
 D_L=2q_{2L}-q_L-q_{3L}
 =\frac{\eta}{2}\left[
 \frac{\gamma-r}{\gamma-2r} e^{-rL}(1-e^{-rL})^2
 -\frac{r}{\gamma-2r}e^{-(\gamma-r)L}(1-e^{-(\gamma-r)L})^2\right]. \qquad (2)
```

This is the exact solution in the [converse](converse.md#within-cell-heterogeneity) with both roots retained. In particular $`r=4p/\gamma+O(p^2)`$, $`\gamma-r\ge1/2`$, and $`|D_L|\le C(p^2 L^2+p n^{-3})`$.

### Expected pilot error, including misses

For one site write $`\mu=wD_L`$, zero if discarded. For $`q\ge2\alpha/n`$, on $`|y-q|+|z-q_2|\le\delta q`$ with $`0\lt\delta\lt1/2`$, we have $`pL\le C\rho`$, $`|\widehat\gamma-\gamma|\le C(\delta+p)`$, and $`s(y)/s(q)=1+O(\delta)`$ by concavity. Expanding (2) gives

```math
 D_L=\frac{8\eta p^2L^2}{\gamma^2}(1+O(\rho+p))+O(p n^{-3}),\qquad
 |s(q)\mu-p|\le C p(\rho+\delta+o(1)).
```

Here $`q=\eta p(c_1+O(p))`$ and $`p\ge2\alpha/(C_0n)`$. The small remainder is uniform for fixed design constants.

For all accepted pilots put $`x=q/y`$. Concavity yields $`s(q)/s(y)\le\max(1,x)`$. Thus $`s(q)|\mu|\le Cp(1+x^2)`$ even when the pilot is inaccurate. If $`q\lt2\alpha/n`$ the ratio is at most two, and such sites have total mass at most $`2\alpha/c_0`$. Otherwise, by Bernstein the preceding good event fails with probability at most $`4e^{-cP\delta^2 n q}`$, since $`q_2\le Cq`$. On acceptance $`x\le n q/\alpha`$. The product of the tail bound with $`1+(nq/\alpha)^2`$ is uniformly small for $`nq\ge2\alpha`$ when $P$ is large. This also gives the useful bound

```math
 \mathbb E\left[\mathbf 1_{\rm accepted}
 \frac{s(q)q}{s(y)y}\right]\le C. \qquad (3)
```

The expectation here is over the fresh pilot for a retained site. Multiplying by the retention probability shows the expected sum of absolute differences from the hypothetical totals is arbitrarily small. Choose $`\alpha,\rho,\delta`$ small, then $P$ and $n$ large. No simultaneous pilot accuracy or logarithmic repetition factor is needed.

### Measuring the contributions

For $`L\lt L_0`$ measure (2) at that site alone using $R$ fresh shots at each time. Since $`yL\ge\rho/2`$ for large $n$, the conditional expected absolute measurement error after multiplying by $w$ is at most $`C_\rho y/(s(y)\sqrt R)`$. After selection and pilot averaging this sums to at most $`C_\rho'/\sqrt R`$ because $`s(q)y/s(y)\le q+y`$ and $`\mathbb E y\le q`$. Large fixed $R$ suffices.

All remaining accepted sites use the same three times with $`L=L_0`$. Their weights are bounded by $`W=C_\alpha n(1+n/M)/T^2`$ from the pilot cutoff and the bound on $`1/s`$. For each cell take $N$ independent repetitions of the weighted mask at each of the three times. Combine their averages by (2). By the count variance bound the sum of conditional cell variances is at most

```math
 \frac{CW}{N}\sum_{\rm retained,\ accepted,\ common} w L_0 q .
```

The expected sum multiplying $`CW/N`$ is at most $`Cn/T`$ by (3). Cauchy–Schwarz now bounds expected total absolute noise by $`C\sqrt{d W n/(NT)}`$. Take $`N=\lceil K' d W n/T\rceil`$ with a large constant. This is the step that needs the partition before the last measurements.

The hard cost under the survivor cap, including pilots and individual shots, is

```math
 O_\varepsilon(nM+dTN)
 =O_\varepsilon\left(\frac{d n^2}{T}\left(1+\frac dT\right)\right).
```

Here $`n/M\le T/(A d)`$, so the term with $`n/M`$ in $W$ fits the first summand. All constants are independent of $n,d,T$.

## Shorter durations

For $`3\le T\lt24\ln n`$ use a different linear combination. A pilot estimates the nuisance direction at zero mass. Annihilating its tangent leaves a **quadratic** damping error. This permits pooling despite different damping within a cell.

Take $h=T$ above a sufficiently large absolute threshold, otherwise $h=3$, so $`h\asymp T`$. Define, with continuous extension at zero,

```math
 f_h(v,x)=\left(\frac{Q_2}{Q_1},\frac{Q_h}{h Q_1}\right)(x/h,v),\qquad
 b_h(v)=f_h(v,0).
```

There is a uniformly bounded row $`\ell_h(v)`$ annihilating $`b_h'(v)`$ and taking $`\partial_x f_h(v,0)`$ to one. These maps $`f_h`$ have uniformly bounded second derivatives near $`[1,2]\times\{0\}`$. To see this, the [boundary Jacobian proof](../../../../../../../../metrics/information-dec20b/j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work) gives nonsingularity at three and a nonsingular triangular limit as $h$ grows. In detail, for $`z=4(\arcsin\sqrt p)^2`$, $`G=(1-Z)/z`$ has time Laplace transform $`1/[s(s^2+vs+z)]`$. At zero the transforms of $`G,G_v,G_z`$ have common denominator $`s^3(s+v)^2`$ and numerators $`s(s+v),-s,-1`$. A combination vanishing at times one, two and three has five zeros counting the double zero at zero. Its third derivative is a linear polynomial times $`e^{-vt}`$, impossible by Rolle unless the combination vanishes identically. Hence the ratio Jacobian is invertible. For growing $h$ the limit is
$`(c_2/c_1,(1-e^{-4x/v})/(2x c_1))`$.
Convergence holds through second derivatives on a fixed small rectangle. Indeed $`hr=x(r/p)`$ with $`r/p`$ smooth up to zero, $`(1-e^{-hr})/x=(r/p)\int_0^1 e^{-s hr}ds`$, and the correction in $`(1-Z(h))/x`$ is $`-r(e^{-hr}-e^{-(v-r)h})/[x(v-2r)]`$. The latter is $`O(1/h)`$ through two derivatives since $`r/x=(r/p)/h`$ and the fast exponential absorbs powers of $h$. Also $`hQ_1/x=Q_1/p`$ stays smooth and positive. The limiting second coordinate has strictly negative $x$ derivative at zero. Compactness gives the claimed uniform bounds.

Draw a simple uniform sample without replacement of size $`m=\min(n,\lceil A d\sqrt n\rceil)`$. Exact sampled masses scaled by $`n/m`$ would have total cell variance at most $`(n/m)\sum_i p_i^2\le\sqrt n/m`$ by nonpositive covariances, and zero when all sites are taken. Thus expected total absolute error is at most $`1/\sqrt A`$.

At sampled sites form the same two pilots with $`\lceil P n^2/h\rceil`$ shots per time, discard below $`\alpha/n`$ and estimate damping as before. On acceptance the conditional target is

```math
 \mu=\frac{\ell_h(\widehat\gamma)}{h y}
 \left[\begin{pmatrix}q_2\\[0pt]q_h/h\end{pmatrix}
             -q\, b_h(\widehat\gamma)\right], \qquad (4)
```

with the vector $`b_h`$ viewed as a column. Taylor expansion about $`(\widehat\gamma,0)`$ gives

```math
 \left|\mu-\frac qy p\right|
 \le \frac{C q}{h y}\left((hp)^2+|\widehat\gamma-\gamma|^2\right).
```

For $`q\ge\alpha/(2n)`$ and $`|y-q|\le q/2`$, the mean of the squared damping error restricted to accepted pilots on this event is at most $`C(p^2+h/(P n^2 p))`$ by the ratio estimate and pilot variances. The expected absolute relative error from $`q/y`$ on this event is at most $`C\sqrt{h/(P n^2 p)}`$. Thus the expected accepted error there divided by $p$ is at most $`C(h/\sqrt n+1/(P\alpha^2)+\sqrt{h/(P n\alpha)})`$. On the complement the accepted magnitude is bounded by $`C n p/(h\alpha)`$ and the probability is at most $`2e^{-cP\alpha n/h}`$. For $`q\lt\alpha/(2n)`$ acceptance itself has this exponential bound by the binomial upper tail. Discards on the good event require $`q\lt2\alpha/n`$, costing at most $`2\alpha/c_0`$ in total mass. Consequently, after sampling and rescaling, the expected total absolute pilot error can be made arbitrarily small.

The coefficients of $`q_t/t`$ in (4) are bounded by $`W=C n/(h\alpha)`$. Use the signed mask procedure per cell at times $`1,2,h`$, averaging $`\lceil J/t\rceil`$ shots per sign and dividing the weighted count by $t$. Conditional on the sample and pilots, the summed variance after rescaling is at most $`C(n/m)^2 W^2\sum_{\rm sample}p_i/J`$. Its expectation is $`O_\alpha(n^3/(m h^2 J))`$. Choose $`J=K' d n^3/(m h^2)`$ to make expected total absolute noise small. The hard cost is

```math
 O_\varepsilon(m n^2/h+d J)
 = O_\varepsilon\left(\frac{d n^3}{T^2}
       \left(\frac{T}{\sqrt n}+\frac dn\right)\right).
```

## From noisy totals to one report

In both constructions choose constants so expected total absolute cell error before any abort is below $`\varepsilon/48`$. By Markov the error is at most $`\varepsilon/2`$ except with probability $`1/24`$. Allow another $`1/24`$ for abort. Clip negatives and normalize (uniform fallback at zero). On success clipping cannot increase the error and normalization adds at most the same error. TV of the resulting vector is therefore at most $`\varepsilon/2`$ from truth. Round to a histogram of total $`\lceil2d/\varepsilon\rceil`$ by largest remainders. The added TV is at most $`\varepsilon/4`$. This one report costs $`O(d\log_2(1/\varepsilon))`$ bits and works simultaneously for all unions. There are at most three batches. Temporary data, independent random mask generation and exact real operations are free in the experiment.

For a direct blind upper bound at fixed tolerance take the first-hit sample above with $`M=\lceil A d\rceil`$ instead. Estimate each retained mass and $q$ to fixed small relative precision when $`q\ge\alpha/(2n)`$ by the [singleton schedule and projection](../../../../../../../../metrics/information-dec20b/j20-supervisor-local-risk.md#one-fixed-batch-for-the-upper-bound) at the pinned revision. More explicitly, use its list and replication counts with threshold $`\alpha/(2 C_0 n)`$ and any fixed small internal precision. Its estimate (5) and independent means give arbitrarily small expected relative error on this range by increasing the constant in $`O_\varepsilon(n^3/T^2)`$ per site. Clip the mass estimate to $`[0,2y/c_0]`$ with $y$ the first mean. Use $`\widetilde p/s(y)`$ on $`y\ge\alpha/n`$, zero otherwise. On acceptance the absolute difference after multiplication by $`s(q)`$ from $p$ is bounded by $`|\widetilde p-p|+2|q-y|/c_0`$ by concavity of $s$. On discard with $`q\ge2\alpha/n`$ charge $`2|q-y|/c_0`$. For $`q\lt2\alpha/n`$ the expected scaled contribution is at most $`2\mathbb E(q+y)/c_0`$, charging $`O(\alpha)`$ in total. Thus sample and calibration errors are small for any one fixed partition. All measured labels and integer observations have bounded lengths under the hard cap and can be passed to an unrestricted decoder. This also works with the partition revealed just before encoding by aggregating and rounding then.

The dependence of the masks on the cell is essential to the saving in (1). The singleton pilots can be chosen blind. Restricting fresh weighted counts to the relevant cell reduces the total variance, and a whole-cell inverse without the pilot weights would face the heterogeneous examples in the converse.
