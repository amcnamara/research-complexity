# Two batches attain the early order

Use the [physical model and smooth identities](moments.md#model-and-physical-inputs). Write

```math
 h=n/T,\qquad
 H=\frac{dn^2}{T\varepsilon^2},\qquad
 L=\frac{d^2 n^2}{T^2\varepsilon^3}.
```

**Upper bound.** The early experiment takes $`O(H+L)`$ duration in two batches, throughout the stated parent range. At $`T=n`$, $`d=10`$, $`\varepsilon=n^{-1/4}`$ this is $`O(n^{3/2})`$. Our first batch can even ignore the partition. All its outcomes may be used to fix the second batch.

Target any fixed sufficiently small expected total absolute cell error $`\tau\varepsilon`$. Let $`\mathcal P`$ denote summation into the cells. We add two signed vectors using the same physical split $`\chi`$ in (1). For the $`(1-\chi)p`$ part use [the full streams](moments.md#saturated-sites-in-one-preset-follow-up) with $`M=\lceil Kd/\varepsilon^2\rceil`$. Equation (3) costs $`O(nd/\varepsilon^2)=O(H)`$ at error at most $`C\varepsilon/\sqrt K`$. The requested streams will go into the same second batch as the pooled measurements.

## Weights prepared before observing a hit

First take $`\varepsilon\ge n^{-3}`$. For a large constant $P$ let $A$ be the least power of two at least $`P h/\varepsilon`$. Use scales $`w=1,2,4,\ldots,A`$ and $`m=wT`$. Fix a smooth function $`0\le\phi\le1`$ zero below $`1/2`$ and one above $1$. Let $`\zeta`$ be smooth, one through $`2C_0`$ and zero beyond $`2C_0+1`$. Define

```math
 \psi_1(x)=\phi(x)\zeta(x),\qquad
 \psi_w(x)=\phi(x)-\phi(x/2)\quad(w\gt1).
```

At a label use the random-level estimator (2) with $`t=T`$ and function

```math
 f_w(x,y,z)=\frac{\psi_w(x)}x F_T(y/x,z/x)
```

extended by zero near $`x=0`$. At the true mean $`x=wTq`$. When $`F_T`$ is nonzero on a physical input, $`Tp\le2`$ and $`Tq\le2C_0`$, so the extra cutoff at $`w=1`$ is harmless. The mean multiplied by $`wT`$, summed over scales at a positive site, is $`F_T(v_T)\phi(ATq)/q`$. This identity is needed in expectation only. The algorithm never determines a true scale for any site.

Independently at each scale take

```math
 N_w=\left\lceil Kd\left[
       \varepsilon^{-2}(h/w)^{3/2}
       +A(A/w)^{1/2}\right]\right\rceil . \qquad (4)
```

In each replica choose a uniform label independently, with replacement, compute the single-label estimate $Y$ above and put $`h wY/N_w`$ at that label. Sum into a vector $Z$ of site weights. All labels, levels, masks and repetitions are chosen before batch one. By (2) the expected first-batch duration for these weights is bounded by

```math
 C\sum_w N_w T w
 \le C_K dT(\varepsilon^{-2} h^{3/2}+A^2)
 \le C_{K,P} H . \qquad (5)
```

Here and below the sums run over powers of two. The first term pays for accuracy on the many labels near mass $`1/n`$. The second pays for clipping at the smallest relevant masses. The two terms have geometrically summable costs in opposite directions.

At each positive site the expected coefficient satisfies

```math
 \mathbb E Z_i=\frac{F_T(v_{T,i})}{T^2 q_i}\phi(ATq_i),\qquad q_i=q_{1,i}.
```

Thus $`\mathcal P(D_i\mathbb E Z_i)_i`$ differs from $`\mathcal P(\chi_i p_i)_i`$ by at most $`C\varepsilon/P+C n^{-5}/T^2`$ in total absolute error. Indeed the missing term has $`q_i\le1/(AT)`$, and the transient in (1) is charged at every site. A zero site contributes zero.

## Two moment bounds for the same random weights

Put $`x_i=wT p_i`$ at a given scale and use $`Y_i`$ for a hypothetical replica at site $i$. Uniformly over $w$,

```math
 |D_i|\le C_P w^{-2}(x_i^2+x_i),\qquad
 |D_i|^a\mathbb E Y_i^2\le C_P w^{-2a}\min(1,x_i),\qquad a=1,2.
```

For the first estimate use (1) and $`w n^{-6}/T\le C_P`$ since $`w\le A`$ and $`\varepsilon\ge n^{-3}`$. For the second use (2) and exponential decay against the polynomial. Averaging $`\min(1,x_i)`$ over the labels gives at most $`\min(1,w/h)`$.

Each replica contributes at a single label. The sum of the cell variances of $`\mathcal P(D_i Z_i)_i`$ is thus at most the sum of second moments of the independent replica vectors, bounded by

```math
 C_P\sum_w \frac{h^2}{w^2 N_w}\min(1,w/h)
 \le \frac{C_P\varepsilon^2}{Kd}
 \sum_w\min\{\sqrt{w/h},\sqrt{h/w}\}
 \le \frac{C_P'\varepsilon^2}{Kd}. \qquad (6)
```

This uses the first term of (4). Hence expected total absolute fluctuation costs at most $`C_P\varepsilon/\sqrt K`$. In particular we do not assume different labels have independent weights when a common sample size is used.

The same calculation with one power of $`|D_i|`$, this time for site variances, uses the second term of (4),

```math
 \sum_i |D_i|\,\mathrm{Var}(Z_i)
 \le C_P\sum_w\frac{h^2}{N_w}\min(1,w/h)
 \le \frac{C_P' h^2}{Kd A}
 \le \frac{C_P''h\varepsilon}{Kd}. \qquad (7)
```

The middle inequality sums $`\sqrt{w/A}`$. Fix $`W=C_1(h/d+A/T)`$. Since $`\mathbb E|Z_i|\le C\sum_w(w/T)\exp(-c wT p_i)\le C'A/T`$ by (2), take $`C_1`$ large enough that $`|\mathbb E Z_i|\le W/2`$. Clip $`Z_i`$ to $`[-W,W]`$ to obtain $`Z_i'`$. The [aggregate clipping inequality](../cr-prefix/upper.md#why-clipping-a-labels-total-weight-is-affordable) at `2d92bf5c04abe4c683dd634ecc43c1cff679d7fe` gives

```math
 \sum_i |D_i|\mathbb E|Z_i'-Z_i|
 \le\frac{2}{W}\sum_i |D_i|\,\mathrm{Var}(Z_i)
 \le C_P\varepsilon/K .
```

This handles extreme level draws and repeated selections of one label together. For the fresh measurement variance retain the exponential factor in the first-moment bound. Since $`\sum_w w T p_i\exp(-c w T p_i)\le C`$ by summing below and above one,

```math
 \sum_i p_i\mathbb E |Z_i'|\le C n/T^2. \qquad (8)
```

## The prescribed second batch

After batch one compute all weights, and prepare the requests from the duration-one hits. Independently, for each cell and sign include each label of that sign with probability $`|Z_i'|/W`$ in a fresh mask. Measure at $`\ell,2\ell,3\ell`$ using independent masks and shots. Multiply the difference of the sign counts by $W$ and combine the times as in $D$. An empty mask is known before the batch and can return zero without a shot. Other masks are proper since they lie in a cell. Use

```math
 N_*=\left\lceil K' d W n/(T\varepsilon^2)\right\rceil
```

independent repetitions per cell and average. Commit all masks, signs, labels, levels, stream lengths and durations **before** seeing the second record. The streams from the individual part and these masks can be concatenated in a single batch.

Conditioning on the first batch and averaging the new masks and shots, the mean of the pooled part is $`\mathcal P(D_i Z_i')_i`$. The included-hit indicators are independent across sites in a mask. By (8) and $`q_t\le Ctp`$, the expected sum of conditional cell variances is at most

```math
 \frac{C W T}{N_*}\sum_i p_i\mathbb E|Z_i'|
 \le \frac{C W n}{T N_*}.
```

The expected total absolute noise is at most $`C\varepsilon/\sqrt{K'}`$. The pooled duration is at most

```math
 C d T N_*\le C'\left(dT+\frac{d^2 n W}{\varepsilon^2}\right)
 \le C''_P(H+L). \qquad (9)
```

Here the $`h/d`$ term of $W$ costs $H$, while the $`A/T`$ term costs order $L$. Choose $P$, then $K$, then $`K'`$ sufficiently large and $n$ sufficiently large. Adding both signed estimates and all error terms gives the claimed $`\tau\varepsilon`$ bound.

## Extremely small tolerances

For $`\varepsilon\lt n^{-3}`$, (1) need not approximate an individual small contribution with sufficient accuracy. Keep the same two-batch heavy procedure. For the other part use [the parent's exact ratio correction](../cr-prefix/upper.md#below-the-inverse-cube), equations (5) and (10) there, at the pinned revision. We specify the scheduling and bounds to make the use of that result precise.

Put $`u=\varepsilon/n`$ and $`M_0=\lceil P/(T u^2)\rceil`$. Since $`Tu\le\varepsilon\lt(d/n)^2`$, $`nM_0=O(L)`$. In batch one obtain independent means $`m_1,m_2,m_3`$ for $`q,q_2,q_T/T`$ at every site with $`M_0,M_0,\lceil M_0/T\rceil`$ shots respectively. Discard sites with $`m_1\lt\alpha u`$. At the others form $`\widehat v=(m_2,m_3)/m_1`$. The target conditional mean is

```math
 \frac1T\left(P_T(\widehat v)+
 \nabla P_T(\widehat v)\cdot
 \frac{(q_2,q_T/T)-q\widehat v}{m_1}\right).
```

By the cited Taylor and small-denominator estimates its expected absolute error including discard is at most $`Cu(\alpha+1/(P\alpha))`$ per site. The coefficients on $`q_t/t`$ for $`t=1,2,T`$ have ceiling $`W_0=C/(T\alpha u)`$ with expected sum of their absolute values weighted by $`p_i`$ at most $`C'n/T`$ at each time. All coefficients and offsets are fixed from batch one. The signed masks in batch two use $`\lceil K' d W_0 n/(T\varepsilon^2 t)\rceil`$ repetitions per cell, sign and time. As in the parent they cost $`O(L)`$ with arbitrarily small constant times $`\varepsilon`$ expected total absolute noise. Choose $`\alpha`$ small and then $P$ and $`K'`$ large. This part uses no second-batch observations to design a further measurement.

## One report and hard caps

Take $`\tau\le1/48`$. By Markov, with probability at least $`11/12`$ total absolute error is at most $`\varepsilon/4`$. Clip negative coordinates and divide by the total, using a fixed fallback on zero. On the good event clipping does not increase the error and normalization at most doubles it. Maximum union discrepancy is TV. Rounding by largest remainders to a histogram of total $`\lceil2d/\varepsilon\rceil`$ adds at most $`\varepsilon/4`$ in TV. This gives $`O(d\log(1/\varepsilon))`$ bits by counting histograms.

If desired, cap each batch at 24 times its uniform expected upper bound. Check the entire planned list before its first shot and use a fixed fallback with no further measurements on overflow. By coupling to the uncapped procedure and Markov this adds at most $`1/12`$ to failure. There is no stopping within either batch. Every estimate is for a fixed admissible input and partition, which suffices under the stipulated conditional independence.
