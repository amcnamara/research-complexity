# Estimating small masses in known cells

MIX · rep-dec25 · cr-tolerance · candidate hand proof

Use the [reviewed physical experiment](../cr-timing/review.md#claim-checked) at `ad669091d733719af0f0b925e857553f11587bcf`. At one site write $p$ for mass, $`\gamma`$ for damping, $`\eta`$ for efficiency and $`q_t=\eta(1-Z(t))/2`$, where

```math
 Z''+\gamma Z'+4(\arcsin\sqrt p)^2 Z=0,\qquad Z(0)=1,\qquad Z'(0)=0.
```

We assume $`0\le p\le n^{-1/2}`$, $`1\le\gamma\le2`$, $`1/2\le\eta\le3/4`$, $`24\ln n\le T\le n`$ and $`0\lt\varepsilon\le1/4096`$. Masses sum to one. The first pool can be any nonempty proper subset. Fresh shots at integer duration $t$ return both counts of independent Bernoulli responses. We charge $t$ once and may ignore the complement.

Put $`u=\varepsilon/n`$, $`x=Tu`$, and choose $`A\ge1`$ with $`A^5 x\le1`$. Put $`s=Au`$. Suppose there is a private random test at each queried label $i$ with probability $`r_i`$ of retention satisfying

```math
 0\le r_i\le C\exp(-c p_i/s).
```

Use independent tests and fresh pilots. The test itself need not know $`p_i`$ and we do not assume its probability is given. Its cost will be charged separately. Write $`\mathcal P`$ for summation into the $d$ known cells.

**Claim.** For each sufficiently small fixed $`\tau\gt0`$, when $A$ is sufficiently large depending on $`\tau`$ and $`d/n\le A^{-5}`$, we can estimate $`\mathcal P(r_i p_i)_i`$ with expected total absolute error at most $`\tau\varepsilon`$. Apart from the tests, duration is bounded on every path by

```math
 C_\tau\frac{d}{T^2 u^3}\left(A^4 x+\frac1A\right). \qquad (1)
```

The key is to make the damping error quadratic **at zero mass**. We cannot drop an exponentially small transient merely because the cap grows. For example, a bound $`O(p n^{-3})`$ for that transient compared to a signal of size $`p^2 T^2`$ can be useless when $`p\asymp u`$ and $`\varepsilon`$ is very small.

## A tangent at the exact integer duration

Write $`q=q_1`$. Uniformly $`c_0p\le q\le C_0p`$, $`q_t\le Ctp`$. For $`p\gt0`$ define

```math
 f_T(\gamma,Tp)=(q_2/q,\ q_T/(Tq)),\qquad b_T(v)=f_T(v,0)
```

by continuous extension. Efficiency cancels. Use the [boundary estimates](../cr-timing/upper.md#short-shots) at the review revision above and the [uniform inverse](../cr-late/construction.md#uniform-inversion-with-unknown-damping-and-efficiency) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503`. Their analytic argument gives uniformly bounded second derivatives through the zero-mass boundary on a fixed small strip and a uniformly bounded row $`\ell_T(v)`$ satisfying

```math
 \ell_T(v)b_T'(v)=0,\qquad
 \ell_T(v)\partial_2 f_T(v,0)=1 .
```

Here the heading “short shots” refers to where the row was previously used. The estimates apply also as $T$ grows. Indeed for $`c_t(v)=2\int_0^t(1-e^{-vw})/v\,dw`$, the limiting map at bounded $z=Tp$ is $`(c_2/c_1,(1-e^{-4z/v})/(2zc_1))`$. The slow rate divided by $p$ extends smoothly and the fast exponential absorbs the powers of $T$ from differentiation. The limiting Jacobian is triangular at zero with both diagonal entries bounded away from zero. The first coordinate of $`b_T`$ is $`c_2/c_1`$, strictly decreasing with derivative bounded away from zero. We use the **finite** $`b_T,\ell_T`$ in all shots.

Taylor's inequality at $`(v,0)`$ gives, uniformly in $`v,\gamma\in[1,2]`$,

```math
 \left|\ell_T(v)[f_T(\gamma,Tp)-b_T(v)]-Tp\right|
 \le C((Tp)^2+|\gamma-v|^2). \qquad (2)
```

Outside the small strip $`f_T`$ is bounded by the physical estimates, so increasing $C$ absorbs $`1+Tp`$ into $`(Tp)^2`$. This extension handles large sites accidentally retained by the test.

## Pilot errors in absolute units

Choose a small positive constant $b$ and a large constant $P$. At a retained label take $`H=\lceil P A^2/(T u^2)\rceil`$ independent singleton shots at each of durations one and two. Let $y,z$ be their means with errors $`e_1,e_2`$. Discard if $`y\lt bu`$. Otherwise project $`z/y`$ to the range of $`c_2/c_1`$ on $`[1,2]`$ and invert to get $v$. Use fresh masked counts below to target the conditional mean

```math
 \mu=\frac1{T y}\ell_T(v)
       \left[\begin{pmatrix}q_2\\[0pt]q_T/T\end{pmatrix}-q b_T(v)\right]
```

on acceptance, and zero on discard. Zero mass never passes the pilot. For positive mass the accepted error satisfies

```math
 |\mu-p|\le
 \frac{p|e_1|}{bu}+
 \frac{C p}{Tbu}\big((Tp)^2+|v-\gamma|^2\big).
```

The squared pilot errors have expectation at most $`Cp/H`$. On acceptance,

```math
 |v-\gamma|\le C\left(p+\frac{|e_1|+|e_2|}{bu}\right)
```

by the projection bound and $`q_2/q=c_2/c_1+O(p)`$. On discard $`p\le C(bu+|e_1|)`$. These inequalities require no event of simultaneous pilot accuracy. Define a hypothetical pilot independently even when the label is not retained. Multiplying the resulting error estimate by $r_i$ and using $`r_i p_i^\nu\le C_\nu s^\nu`$ for each fixed positive $`\nu`$ yields

```math
 \begin{aligned}
 r_i\,\mathbb E|\mu_i-p_i|
 &\le C\left[bu+\left(1+\frac{s}{bu}\right)\sqrt{s/H}
        +\frac{T s^3}{bu}+\frac{s^2}{T H (bu)^3}\right]\\[0pt]
 &\le C u\left[b+\frac{\sqrt{A x/P}}b+
          \frac{A^3 x}b+\frac1{P b^3}\right]. \qquad (3)
 \end{aligned}
```

Choose $b$ small and then $P$ large. Since $`A^5x\le1`$, (3) is at most $`\tau u/3`$ for sufficiently large $A$. This estimate keeps the error proportional to $u$ even when $u$ is smaller than every inverse power of $n$.

## Sampling and pooling

Use a simple random sample of $`m=\lceil M A^2d\rceil`$ distinct sites with $M$ large and fixed. This fits for large $A$ because $`d/n\le A^{-5}`$. Write $`I_i`$ for membership and $`G_i`$ for the independent retention indicator. The ideal cell vector $`(n/m)\mathcal P(I_i G_i p_i)_i`$ is unbiased for the target. The sum of its cell variances is at most

```math
 \frac{n}{m}\sum_i r_i p_i^2\le C n^2s^2/m ,
```

using nonpositive sampling covariances for distinct sites. Expected total absolute error is at most $`C ns\sqrt{d/m}\le C\varepsilon/\sqrt M`$. Choose $M$ for error at most $`\tau\varepsilon/3`$. The change to the corresponding vector with $`\mu_i`$ in place of $`p_i`$ costs at most $`\sum_i r_i\mathbb E|\mu_i-p_i|`$ in expected total absolute error, giving the second third by (3).

The conditional linear coefficients on $`q_t/t`$ at $`t=1,2,T`$ have magnitude at most $`W=C/(Tbu)`$. For each cell, time and sign, use the [weighted count procedure](../cr-early/acquisition.md#common-physical-facts-and-a-way-to-weight-a-count) at `f811b73867047803d167a13f3fec04392fc4fefd`. Within the cell include each sampled, retained, accepted site independently with probability equal to the coefficient magnitude divided by $W$ for that sign. Multiply the returned count by $`W/t`$. Repeat independently $`\lceil J/t\rceil`$ times and average, where

```math
 J=\frac{R A d}{m T^2u^3}.
```

Use the difference of signs, sum times and scale by $`n/m`$. A zero mask gives zero without a shot. Conditional on all earlier data but averaging the fresh masks too, the result has exactly the desired conditional mean. Variance of one unscaled count is at most $`Ct\sum I_i G_i p_i`$ over its cell. The expected sum of conditional cell variances after scaling is at most

```math
 C(n/m)^2 \frac{W^2}J\,m s .
```

Cauchy–Schwarz bounds expected total absolute noise by $`C n W\sqrt{ds/(mJ)}\le C\varepsilon/(b\sqrt R)`$. Choose $R$ large for the last third of the error.

The hard duration cost is at most $`C(mH+d(J+T))`$. Dividing by $`d/(T^2u^3)`$ gives $`O_\tau(A^4 x+A d/m+x^3)`$, proving (1). The choices use the partition only in the final masks. They work for arbitrary mixtures of site types within a cell.
