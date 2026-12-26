# Checking the early estimator under heterogeneous responses

I recover both hard duration bounds in the [pinned construction](https://github.com/amcnamara/research-complexity/blob/f811b73867047803d167a13f3fec04392fc4fefd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early/acquisition.md). This check uses low moments for exceptional pilot outcomes and allows every short duration $h=T$. All errors refer to the vector of masses on the **one** fixed partition. The bounds tolerate input-dependent grouping of like or unlike sites.

## Common checks

Write $`Q_t=(1-Z(t))/2`$, $`q_t=\eta Q_t`$, $`q=q_1`$ and $`c_t(v)=2\int_0^t(t-s)e^{-vs}\,ds`$. By the [oscillator equation](../cr-late/exposure.md#physical-experiment) and the [zero-mass expansion](../cr-late/construction.md#uniform-inversion-with-unknown-damping-and-efficiency), for absolute comparison constants,

```math
 c p\le q\le C_0 p,\qquad q_t\le C t q,\qquad
 Q_t=c_t(\gamma)p+O(p^2)\quad(t=1,2\text{ for the expansion}).
```

At each site needing calibration take fresh singleton pilot means $y,z$ with $H$ shots each at times one and two, clipping $y$ above at $`2C_0/\sqrt n`$. Accept if $`y\ge a/n`$ and project $`z/y`$ onto the range of $`c_2/c_1`$ to infer $`\hat\gamma`$. This ratio has derivative bounded away from zero since the mean of $s$ under normalized weight $`(t-s)e^{-\gamma s}`$ strictly increases between times one and two, and damping lies in a compact interval. For $`e=|y-q|+|z-q_2|`$,

```math
 \mathbb E e^2\le C q/H,\qquad
 \mathbb E e^4\le C(q/H^3+q^2/H^2),\qquad
 |\hat\gamma-\gamma|\le C(p+e/q)
 \quad\text{on acceptance with }|y-q|\le q/2.
```

The moment bounds are unconditional. In the fourth-power expansion only a single repeated index or two pairs survive, and clipping can only decrease error. The ratio bound follows by projection and the mean value theorem. Zero masses never pass.

For weights fixed by the pilots, $`0\le w_i\le W`$, independently mask sites in one cell with probabilities $`w_i/W`$. Multiply the first count by $W$. Its conditional mean is $`\sum_i w_i q_{i,t}`$ and its variance at most $`W\sum_i w_i q_{i,t}`$, including mask randomness. Skip empty selections, take the complement as the second pool and ignore that count. Split signs into separate fresh shots. These are ordinary allowed bipartitions.

## Long shots

Let $`T\ge24\ln n`$. Before any pilots take $`M=\lceil A d n/T\rceil`$ time-one shots per site. Independent indicators $I$ of at least one hit have probabilities $`s(q)=1-(1-q)^M`$. Analyze without abort first. The fictitious contributions $`I p/s(q)`$ for positive sites give unbiased totals, with summed cell variance at most $`C/M`$ from $`1/s(v)\le1+1/(Mv)`$. Hence expected total absolute error is at most $`C\sqrt{d/M}\le C/\sqrt A`$.

On hits use $`H=\lceil Pn\rceil`$. On acceptance put

```math
 L_0=\lfloor T/3\rfloor,\quad L=\min(L_0,\lfloor\rho/y\rfloor),\quad
 w=\frac{\hat\gamma^2 c_1(\hat\gamma)}{8 s(y)y L^2},
 \qquad \mu=wD_L,\quad D_L=2q_{2L}-q_L-q_{3L}.
```

Set the conditional target $\mu$ to zero on discard. Both floors give $`L\ge6\ln n`$ for large $n$ since $y$ is clipped and $\rho$ is fixed positive. For rates $`r,R`$ with $`r+R=\gamma`$ and $`rR=4(\arcsin\sqrt p)^2`$, take the smaller $`r=4p/\gamma+O(p^2)`$. Direct substitution of the solution gives

```math
 D_L=\frac{\eta}{2(R-r)}
 \left[R e^{-rL}(1-e^{-rL})^2-r e^{-RL}(1-e^{-RL})^2\right].
```

Thus $`|D_L|\le C(p^2 L^2+p n^{-3})`$ since $`R\ge1/2`$. On $`q\ge2a/n`$ and $`e\le\delta q`$ for $`0\lt\delta\lt1/2`$, acceptance is certain, $`Lp\le C\rho`$ and concavity gives $`s(y)/s(q)=1+O(\delta)`$. The slow term is $`8\eta p^2 L^2(1+O(\rho+p))/\gamma^2`$. Combining with the pilot bound and $`q=\eta p(c_1(\gamma)+O(p))`$ gives

```math
 |s(q)\mu-p|\le C p(\rho+\delta+o(1)).
```

The small remainder is uniform with fixed $a$. For **all** accepted pilots set $`x=q/y`$. Concavity bounds $`s(q)/s(y)`$ by $`\max(1,x)`$, so $`s(q)|\mu|\le Cp(1+x^2)`$ using $`n^{-3}/y\le n^{-2}/a`$. If $`q\lt2a/n`$, then $`x\le2`$ and all these sites together have mass at most $`2a/c`$. Otherwise the relative expected error due to $`e\gt\delta q`$ is at most

```math
 C_\delta (1+(nq/a)^2)\left[(Pnq)^{-2}+(Pnq)^{-3}\right]
```

by the fourth moment and $`x\le nq/a`$. This tends uniformly to zero as $P$ grows. The same estimate gives $`\mathbb E[\mathbf1_{\rm accept}s(q)q/(s(y)y)]\le C`$. Multiplication by $`s(q)`$ accounts for the hit probability exactly, even in the absolute error comparison to the fictitious contributions. Choose $`a,\rho,\delta`$ small, then $P,n$ large.

For $`L\lt L_0`$, $`yL\ge\rho/2`$ for large $n$. Use $U$ fresh shots per time at this site. The conditional absolute noise in the weighted difference has expectation at most $`C_\rho y/(s(y)\sqrt U)`$ by boundedness of each bit. Concavity gives $`s(q)y/s(y)\le q+y`$ and $`\mathbb E y\le q`$. Summing over sites costs $`O_\rho(U^{-1/2})`$ in expected error.

All other accepted sites use $`L=L_0`$. The cutoff and reciprocal bound on $s$ give $`w\le W=C_a n(1+n/M)/T^2`$. Take $`N=\lceil K' d W n/T\rceil`$ fresh masks per time and cell. For the summed conditional cell variance the mask bound gives

```math
 \frac{C W}{N}\sum_{\rm common} w L_0 q.
```

The sum has expectation at most $`C n/T`$ since the accepted ratio expectation above bounds each site's expected summand by $`C/L_0`$ including retention. The expected total absolute noise is at most $`C\sqrt{d W n/(NT)}`$ by Cauchy–Schwarz.

The expected number of hits counted once per site is at most $`C_0 M`$. Abort before pilots with fixed fallback if it exceeds $`K M`$, losing probability at most $`C_0/K`$ by coupling with the uncapped experiment. Including screens, pilots and individual shots, the hard cost is

```math
 O_\varepsilon(nM+M T+dTN)
 = O_\varepsilon\left(\frac{d n^2}{T}+\frac{d^2 n^2}{T^2}\right).
```

Indeed $`n/M\le T/(A d)`$, $`T\le n`$ and the ceiling overhead $`dT\le d n^2/T`$.

## Short shots

For $`3\le h=T\lt24\ln n`$ define

```math
 f_h(v,x)=\left(\frac{Q_2}{Q_1},\frac{Q_h}{hQ_1}\right)(p=x/h,\gamma=v),
 \qquad b_h(v)=f_h(v,0).
```

Use the [fixed-time Rolle argument](../cr-late/construction.md#uniform-inversion-with-unknown-damping-and-efficiency) for the invertibility of $`[b_h',\partial_x f_h(\cdot,0)]`$ at every fixed integer $`h\ge3`$. For uniform Taylor bounds, the convergence there to

```math
 \left(c_2(v)/c_1(v),\ (1-e^{-4x/v})/(2x c_1(v))\right)
```

also holds through two derivatives on a fixed small strip about the zero-mass boundary. Indeed $`r/p`$ extends analytically, $`hr=x(r/p)`$ and $`(1-e^{-hr})/x=(r/p)\int_0^1 e^{-s hr}\,ds`$. The correction in $`2Q_h/x`$ contains the factor $`r/x=(r/p)/h`$ and the fast exponential absorbs even two powers of $h$ from differentiation. The denominator $`hQ_1/x`$ is smooth and bounded away from zero. Both diagonal entries of the triangular limit Jacobian are strictly negative at zero. Compactness therefore gives a uniformly bounded second row $`\ell_h(v)`$ of the inverse boundary Jacobian. The pinned choice $`h=3`$ for bounded $T$ below a fixed threshold also works since $`h\asymp T`$.

Sample $`m=\min(n,\lceil A d\sqrt n\rceil)`$ positions uniformly without replacement. For exact masses scaled by $`n/m`$ negative covariances bound the sum of cell variances by $`(n/m)\sum_i p_i^2\le\sqrt n/m`$. The census has zero variance. Hence the expected total absolute error is at most $`1/\sqrt A`$ in either case.

Take $`H=\lceil P n^2/h\rceil`$ at each sampled site. With zero on discard, target

```math
 \mu=\frac{q}{h y}\ell_h(\hat\gamma)
       [ f_h(\gamma,hp)-b_h(\hat\gamma)] .
```

The row kills the first derivative in damping and sends the mass-coordinate derivative to one. Taylor expansion gives

```math
 |\mu-(q/y)p|\le C\frac{q}{hy}
       ((hp)^2+|\hat\gamma-\gamma|^2).
```

For $`q\ge a/(2n)`$, restrict first to acceptance and $`|y-q|\le q/2`$. The squared damping error times this indicator has expectation at most $`C(p^2+1/(Hq))`$. Thus expected absolute error divided by $p$ on this event, including $`|q/y-1|`$, is at most

```math
 C\left(h/\sqrt n+1/(P a^2)+\sqrt{h/(P n a)}\right).
```

On any acceptance $`|\mu|/p\le C n/(ha)`$. For the remaining accepted outcomes at these sites the probability is at most $`C/(Hq)\le C h/(P n a)`$. For $`0\lt q\lt a/(2n)`$, acceptance requires $`y-q\ge a/(2n)`$, so its probability is at most $`C n^2 q/(H a^2)\le C h/(P n a)`$ as well. These estimates cost $`O(1/(P a^2))`$ in relative expected error. Discards cost at most the mass at $`q\lt2a/n`$ plus the same large-deviation probability elsewhere. After sample rescaling each site has inclusion factor one in expectation, so all these errors can be made small together.

Expand the target into coefficients of $`q_t/t`$ at $`t=1,2,h`$, each bounded in absolute value by $`W=Cn/(ha)`$. Use $`\lceil J/t\rceil`$ masks per sign, time and cell with $`J=K' d n^3/(m h^2)`$. Dividing each weighted observation by $t$ leaves summed conditional variance after sample rescaling at most

```math
 C(n/m)^2 W^2 \sum_{\rm sample} p_i/J .
```

Its expectation is $`O_a(n^3/(m h^2 J))`$, so the expected total absolute noise is $`O_a(1/\sqrt{K'})`$. Including ceilings the hard cost is

```math
 O_\varepsilon(m n^2/h+dJ+dh)
 =O_\varepsilon\left(\frac{d n^3}{T^2}
          \left(\frac{T}{\sqrt n}+\frac dn\right)\right).
```

For the pilot cost use $`m\le C_A d\sqrt n`$ even at census. For the mask cost use $`d/m\le d/n+1/(A\sqrt n)`$.

## Simultaneous answers

Choose constants so the expected total absolute error before abort is below $`\varepsilon/48`$ and abort probability below $`1/24`$. By Markov and a union bound the error is at most $`\varepsilon/2`$ without abort except on probability at most $`1/12`$. Clipping negatives reduces or preserves error. Normalizing adds at most the remaining error by the triangle inequality, and total zero cannot occur on success. Use a fixed fallback otherwise. TV is now at most $`\varepsilon/2`$ on success. Round by largest remainders to integer counts with sum $`D=\lceil2d/\varepsilon\rceil`$. This adds at most $`d/(2D)\le\varepsilon/4`$ in TV. Enumerating the $`\binom{D+d-1}{d-1}`$ possible histograms takes $`O(d\log_2(1/\varepsilon))`$ bits. Every union error is bounded by the same TV, with no union-dependent probability cost. Temporary storage is unrestricted.
