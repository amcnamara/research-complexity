# A Poisson check using only detections at screening

For the upper bounds I replace screening multiplicities by indicators of a nonzero Poisson count. The success probability $`s_M(q)=1-e^{-Mq}`$ is known as a function of the unknown unit intensity $q$. I estimate it on the same site with fresh calibration shots. This tests the rates independently of the pinned clipping step. **Measurements after screening still use the actual counts.** All costs below are worst expected total duration as assigned.

## Physical estimates

Suppress the site index. Use $`Q_t=(1-Z(t))/2`$, $`q_t=\eta Q_t`$, $`q=q_1`$. The [root and integral formulas](lower.md#common-estimates) also give $`0\le q_t\le\min(1,Ctp)`$, $`cp\le q\le C_0 p`$ on the full mass range. For the lower bound on $q$ only time one is needed. Write

```math
 c_t(v)=2\int_0^t(t-s)e^{-vs}\,ds,\qquad
 f_h(v,x)=\left(\frac{Q_2}{Q_1},\frac{Q_h}{hQ_1}\right)_{\gamma=v,\,p=x/h},
 \qquad b_h(v)=f_h(v,0).
```

For fixed $`t=1,2`$ we have $`Q_t=c_t(\gamma)p+O(p^2)`$. The first coordinate of $b_h$ is $`c_2/c_1`$. Its logarithmic derivative is the negative difference of the mean of $s$ under the two normalized integrands. The longer interval shifts the mean strictly up by an increasing density ratio on the overlap and a positive tail. Thus the derivative is bounded away from zero in magnitude on $`[1,2]`$.

I use the [three-time inverse](https://github.com/amcnamara/research-complexity/blob/e5bcd2f8108c159c16ca6eefec19f525bdfbf503/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-late/construction.md#uniform-inversion-with-unknown-damping-and-efficiency) and [its derivative version](https://github.com/amcnamara/research-complexity/blob/c876a5e045a36312e5b3babd6e7d37ccbe11e6e7/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-timing/upper.md#short-shots). The inverse is uniformly Lipschitz for $`3\le h\le n`$ on the image of $`1\le v\le2`$, $`0\le x\le\min(1,h/\sqrt n)`$. In particular the second row $`\ell_h(v)`$ of the inverse boundary Jacobian is bounded, annihilates $`b_h'(v)`$ and sends the $x$ derivative to one. Here are my checks of uniformity.

* For bounded integer $h$ write $`F=(1-Z)/z`$, $`z=4(\arcsin\sqrt p)^2`$, using the analytic continuation at zero. Then $`F''+vF'+zF=1`$ with zero initial data. At zero mass the second time derivatives of $`F,F_v,F_z`$ are $`e^{-vt},-t e^{-vt},-\int_0^t s e^{-vs}\,ds`$. A linear combination vanishing at $`1,2,h`$ also has a double zero at zero. Its second derivative has at least three distinct positive zeros, impossible for a nonzero combination since multiplication by $`e^{vt}`$ gives an affine function plus a multiple of $`e^{vt}`$. Thus the ratio Jacobian is nonsingular there. A sequence of pairs violating a lower Lipschitz bound in the shrinking strips must approach the same boundary point by strict monotonicity in $v$. Integration along their segments contradicts nonsingularity.
* For diverging $h$ the limit map on the full unit strip is

```math
 \left(c_2(v)/c_1(v),\ \frac{1-e^{-4x/v}}{2x c_1(v)}\right).
```

  The slow root satisfies $`r/p=4/v+O(p)`$ analytically at zero. Use $`hr=x(r/p)`$ and $`(1-e^{-w})/w=\int_0^1 e^{-sw}\,ds`$. After dividing $`2Q_h`$ by $x$, its correction term from the two rates is $`-(r/p)(e^{-hr}-e^{-hR})/(h(R-r))`$. It tends to zero with two derivatives since $`R\ge1/2`$. Also $`hQ_1/x\to c_1(v)`$ smoothly. Both diagonal derivatives in the triangular limit are bounded away from zero in magnitude, the second by the integral formula. First control the difference of $v$, then of $x$. This gives a global lower Lipschitz bound preserved by a uniformly small first derivative perturbation. The second derivative bounds justify Taylor estimates in the short regime.

## Blind acquisition by repeated singleton searches

Pick a site uniformly, shoot at time one, and try again independently until the singleton count is positive. This costs $`n/\Lambda=O(n)`$ in expectation, where $`\Lambda=\sum_i s_1(q_i)\asymp1`$. It selects $i$ with probability $`s_1(q_i)/\Lambda`$. The ideal scalar to place there is $`p_i/s_1(q_i)`$, uniformly bounded over positive masses.

Given such a site, take $`H=\lceil P n^3/T^2\rceil`$ fresh singleton shots each at times one and two and denote the averages by $y,z$. Output zero if $`y=0`$. Otherwise use

```math
 h=\min(T,\max(3,\lfloor c/(4y)\rfloor)).
```

Average $`\lceil H/h\rceil`$ fresh singleton shots at time $h$ and divide by $h$ to obtain $u$. Project $`(z/y,u/y)`$ to the compact image of $f_h$, taking any fixed tie rule. With $`\hat x`$ its recovered second parameter, use $`\hat x/(h s_1(y))`$ clipped to a fixed interval from zero to an upper bound for the ideal scalar.

On $`|y-q|\le q/2`$ we have $`hp\le1`$ and $`h\asymp\min(T,1/p)`$ for large $n$. Projection costs at most twice the original ratio error. Concavity gives $`|s_1(q)/s_1(y)-1|\le2|y-q|/q`$ on this event. The absolute scalar error is at most

```math
 C\frac{|y-q|+|z-q_2|+|u-q_h/h|}{hpq}.
```

Each numerator error has second moment at most $`C q/H`$, the last conditional on $y,z$. Hence at $`p\ge a/n`$ for fixed $`0\lt a\le1`$, expected error on this event is at most $`C/(\sqrt P\,a^{3/2})`$. Indeed $`hp\gtrsim\min(Tp,1)`$ and $`T\le n`$. The complementary event costs $`O(1/(Pa))`$ by Chebyshev and clipping. The total probability of selecting smaller sites is $`O(a)`$. Choose $a$ small and then $P$ large.

Average $`\lceil A d\rceil`$ independent replicas as vectors, placing the output at the selected site. The expected total absolute difference from the ideal average can thus be made arbitrarily small. For one fixed partition the ideal cell vector has mean equal to the true cell vector divided by $`\Lambda`$. Each trial contributes to one cell with bounded magnitude, giving summed variances after averaging of order $`1/(Ad)`$ and expected total absolute noise $`O(1/\sqrt A)`$. Normalize after disclosure. The expected duration is $`O_\epsilon(d n^3/T^2)`$, including all independent searches since $`n^3/T^2\ge n`$. No shot is used after disclosure.

## Early acquisition with detection indicators

At each site take $M$ fresh unit shots. Let $I$ indicate any positive count and write $`s=s_M`$. Retain just those sites with $`I=1`$. The expected number retained is at most $`M\sum q_i=O(M)`$, including when $`M\gt n`$. Compare with the ideal vector $`I_i p_i/s(q_i)`$, zero at zero masses. Its mean is the true vector. By independence the sum of variances after aggregating into cells is

```math
 \sum_{i:p_i\gt0}\frac{p_i^2}{e^{M q_i}-1}
 \le \sum_{i:p_i\gt0}\frac{p_i^2}{M q_i}\le C/M .
```

The expected total absolute error is at most $`C\sqrt{d/M}`$. We always take $`M\ge A d`$. For positive $q,y$ we use

```math
 \min(1,q/y)\le s(q)/s(y)\le\max(1,q/y),
 \qquad 1/s(y)\le 1+1/(My).
```

At retained sites use averages $y,z$ from $H$ new singleton shots each at times one and two. Clip $y$ above at $`2C_0/\sqrt n`$. Analyze equivalent independent pilots on all sites and write $`e=|y-q|+|z-q_2|`$. We have $`\mathbb E e^2\le Cq/H`$, and for any fixed $`0\lt\delta\lt1/2`$,

```math
 \Pr(e\gt\delta q)\le4e^{-c_\delta H q}\quad(q\gt0).
```

Indeed before clipping the centered total of each pilot has log moment generating function $`H q_t(e^u-1-u)\le C H q u^2`$ at $`|u|\le1`$. Take $u$ of either sign sufficiently small proportional to $`\delta`$. Clipping decreases deviations. Reject if $`y\lt a/n`$. Infer $`\hat\gamma`$ by projecting $`z/y`$ to the range of $`c_2/c_1`$ and inverting. On $`e\le\delta q`$ this gives $`|\hat\gamma-\gamma|\le C(p+e/q)`$.

At accepted sites put $`v=q/y`$, $`r_s=s(q)/s(y)`$. For either choice of $H$ below, $`H\ge P n`$. For every positive site

```math
 \mathbb E[\mathbf1_{\rm accept}(1+v^2)]\le C_a .
```

Indeed $`v\le2`$ on $`y\ge q/2`$ and otherwise on acceptance $`v\le nq/a`$ with probability at most $`4e^{-c Hq}`$. A site's target before rescaling will be denoted $m$, zero on rejection. We implement the conditional mean $`I m/s(y)`$ on acceptance and zero otherwise. By pilot independence its expected absolute difference from the ideal contribution is exactly $`\mathbb E|r_s m-p|`$, defining $`r_s m=0`$ on rejection.

## Short durations

Let $`3\le T\lt24\ln n`$, $`M=\lceil A d\sqrt{n/T}\rceil`$, $`H=\lceil Pn^2/T\rceil`$. Take

```math
 m=\frac{v}{T}\ell_T(\hat\gamma)
        [f_T(\gamma,Tp)-b_T(\hat\gamma)] .
```

On acceptance with $`e\le\delta q`$, the projection and Taylor bounds give

```math
 |r_s m-p|\le C p\delta+
 \frac{C}{T}\left((Tp)^2+p^2+e^2/q^2\right).
```

The first-order damping term vanishes and the first-order mass term is $`Tp`$ before division by $T$. Here $`Tp\le24\ln n/\sqrt n=o(1)`$. For $`q\ge a/(2n)`$ the expectation of this bound divided by $p$ is at most $`C(\delta+T/\sqrt n+1/(P a^2))`$.

On any acceptance $`|r_s m|/p\le C n(1+nq/a)/(aT)`$ by boundedness of the ratios. For $`q\ge a/(2n)`$ the exceptional probability $`4e^{-c_\delta Hq}`$ absorbs this polynomial uniformly. For smaller positive $q$, acceptance itself has probability at most $`\exp(-c Ha/n)`$ by the Poisson upper tail at twice the larger reference mean $`Ha/(2n)`$. This absorbs the same bound. For $`q\ge2a/n`$ there is no rejection on the good event, and the total mass below that threshold is at most $`2a/c`$. Zero sites are never retained. Thus the summed expected error can be made arbitrarily small.

To implement the conditional mean, write $`\ell=\ell_T(\hat\gamma)`$, $`b=b_T(\hat\gamma)`$. The coefficients of the normalized responses at $`1,2,T`$ are

```math
 \frac{I}{s(y)Ty}\,(-\ell b,\,2\ell_1,\,\ell_2)
 \quad\text{against}\quad (q,q_2/2,q_T/T).
```

Only measured quantities enter the coefficients. The second factor of two is essential.

## Long durations

Let $`T\ge24\ln n`$, $`M=\lceil A d n/T\rceil`$, $`H=\lceil P n\rceil`$. For small fixed $`\rho\gt0`$ take

```math
 L_0=\lfloor T/3\rfloor,\quad L=\min(L_0,\lfloor\rho/y\rfloor),\quad
 D_L=2q_{2L}-q_L-q_{3L},\quad
 m=\frac{\hat\gamma^2 c_1(\hat\gamma)}{8yL^2}D_L .
```

For large enough $n$ the upper clip on $y$ gives $`L\ge6\ln n`$. In the [two-root expression](lower.md#common-estimates), the slow term of $D_L$ equals $`\eta R e^{-rL}(1-e^{-rL})^2/(2(R-r))`$. The fast term has magnitude $`O(p n^{-3})`$ since $`R\ge1/2`$. Thus $`|D_L|\le C(p^2L^2+p n^{-3})`$. On $`e\le\delta q`$ and acceptance we have $`Lp\le C\rho`$. The slow term is then $`8\eta p^2L^2(1+O(\rho+p))/\gamma^2`$ since $`r=4p/\gamma+O(p^2)`$. With $`q=\eta p(c_1(\gamma)+O(p))`$ and $`r_s=1+O(\delta)`$, this gives $`|r_s m-p|\le C p(\rho+\delta+o(1))`$.

On all accepted outcomes $`|r_s m|\le C p(1+v^2)`$ for sufficiently large $n$ at fixed $a$. The fast term uses $`n^{-3}/y\le n^{-2}/a`$. For $`q\lt2a/n`$ the ratio $v$ is bounded by two. For larger $q$ the contribution to expected error on $`e\gt\delta q`$, relative to $p$, is at most

```math
 C(1+(nq/a)^2)\,4e^{-c_\delta Pnq}.
```

It vanishes uniformly as $P$ grows. Choose $`a,\rho,\delta`$ small, then $P,n$ large.

If $`L\lt L_0`$, we have $`yL\ge\rho/2`$. Take $U$ individual fresh shots at each of $`L,2L,3L`$ on this site. Each response variance is bounded, so conditional absolute noise in the weighted estimate is at most $`C_\rho I y/(s(y)\sqrt U)`$ in expectation. Since $`r_s y\le q+y`$ and $`\mathbb E y\le q`$, the total expected absolute noise is $`O_\rho(1/\sqrt U)`$. The remaining sites have common times. On normalized responses $`q_t/t`$ their coefficients are

```math
 \frac{I\hat\gamma^2 c_1(\hat\gamma)}{8s(y)y L_0}\,(-1,4,-3)
 \qquad(t=L_0,2L_0,3L_0).
```

## One mask budget for either cap range

At each common time the absolute coefficients in both rules obey

```math
 |w_i|\le\frac{C I_i}{s(y_i)y_iT}
 \le W=C_a\frac nT(1+n/M),\qquad
 \mathbb E\sum_i |w_i|p_i\le C_a n/T .
```

Rejected sites have zero coefficient. The first bound uses $`y_i\ge a/n`$ and the reciprocal bound for $s$. For the second, integrate the indicator first, obtaining at each positive site an upper bound $`C\mathbb E[\mathbf1_{\rm accept} r_s v]/T`$. Use $`r_s v\le1+v^2`$ and the accepted ratio estimate. This controls the sum even if a few heavy sites share a cell with all the very weak sites.

Inside each disclosed cell independently include each positive coefficient site with probability $`w_i/W`$, and scale the first count by $`W/t`$. Use a separate fresh shot for the negative coefficients with absolute weights and subtract. An empty selected pool gives zero without a shot. A nonempty one has nonempty complement since there are other cells. The conditional expectation is the desired weighted sum of $`q_{i,t}/t`$. Poisson variance and independent mask variance together give at most

```math
 \frac{W}{t^2}\sum_i |w_i|(q_{i,t}+q_{i,t}^2)
 \le \frac{C W}{t}\sum_i |w_i|p_i
```

per cell and repetition, with sums over that cell. Average $`\lceil J/t\rceil`$ repetitions for $`J=K d W n/T`$. The expected sum of conditional cell variances across all three times is $`O_a(Wn/(TJ))`$. By Cauchy–Schwarz the expected total absolute noise is $`O_a(1/\sqrt K)`$. The summed duration is at most

```math
 O(dJ+dT)=O_{\epsilon}\left(d^2 n^2 T^{-2}(1+n/M)+dT\right).
```

All early measurements may follow disclosure. The singleton part alone has expected cost $`O_\epsilon(nM+MH+MT)`$. Combining the two parts, using $`T\le n`$, and keeping the integer rounding costs gives

| Cap | Singleton part | Total expected duration |
|---|---|---|
| $`T\ge24\ln n`$ | $`O_\epsilon(d n^2/T)`$ | $`O_\epsilon(d n^2/T+d^2 n^2/T^2)`$ |
| $`T\lt24\ln n`$ | $`O_\epsilon(d n^{5/2}/T^{3/2})`$ | $`O_\epsilon(d n^{5/2}/T^{3/2}+d^2 n^2/T^2)`$ |

In both cases $`dT`$ is absorbed. No deterministic cutoff on retained labels is necessary for expected duration.

**Success.** In either experiment tune the fixed constants so the expected cell one-norm error against the true vector times its scale is at most $`\epsilon/6`$ times the scale. The scale is one for early acquisition and $`1/\Lambda`$ for late acquisition, bounded above and below independently of the input. By Markov, except with probability at most one third the error is at most $`\epsilon/2`$ times the scale. Clip negatives and normalize, with any fallback on zero total. On this event the denominator is positive and normalization increases the one-norm error after rescaling by at most a factor two. Summing the resulting cell vector over every union gives all answers at once. Input-dependent partitions are allowed because the analysis fixes the input and the partition before drawing the experimental randomness.
