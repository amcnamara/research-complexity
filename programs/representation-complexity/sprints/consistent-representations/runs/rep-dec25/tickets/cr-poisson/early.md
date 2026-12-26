# Partition-aware masks after a blind count screen

MIX · cr-poisson · candidate hand proof

Use [the experiment and cost units](converse.md#experiment-and-units) and [the common screen](screen.md#multiplicity-instead-of-a-detection-probability). This proof uses only (5). It works for both the Poisson and the original bit counts. In the short range the use of the same screen in place of a uniform fixed-size sample improves the upper bound of [cr-timing](../cr-timing/upper.md#short-shots) at `c876a5e045a36312e5b3babd6e7d37ccbe11e6e7`. The improvement concerns how the two costs balance. Exact short-cap optimality remains open.

We can do every operation except the final masked sums before learning the partition. If the partition is known from the start, the **sum** of these costs is the early duration. Constants below may depend on the fixed tolerance. For $`M\ge A d`$ let $`Z,R,Z',R'`$ denote the per-site count, normalized count and their clipped versions as on the screen page. We use the observable $`Z'`$ to form coefficients. At retained sites use [the median pilots](screen.md#two-common-measurement-rules) of length $`5H_p`$ each at one and two. Denote the results by $`y,z`$, clipping $y$ above at $`2C_0/\sqrt n`$ for $`c p\le q=q_1\le C_0 p`$. Here $y$ is a pilot and we denote the stage costs by $`X,Y`$. Discard if $`y\lt a/n`$ for fixed small $`a\gt0`$. Put $`e=|y-q|+|z-q_2|`$. Then

```math
 \mathbb E e^2\le C q/H_p,\qquad
 \mathbb E e^4\le C(q/H_p)^2.
```

On acceptance project $`z/y`$ to the range of $`c_2/c_1`$ and invert to estimate damping by $`\hat\gamma`$, where $`c_t(v)=2\int_0^t(t-s)e^{-vs}\,ds`$. Its ratio derivative is bounded away from zero by [the reviewed physical calculation](../cr-timing/upper.md#common-checks). On $`|y-q|\le q/2`$ this gives $`|\hat\gamma-\gamma|\le C(p+e/q)`$. All fresh estimates in what follows use new independent shots.

## Long cap

Let $`T\ge24\ln n`$ and $`H_p=\lceil P n\rceil`$. Use $`l_0=\lfloor T/3\rfloor`$, $`l=\min(l_0,\lfloor\rho/y\rfloor)`$ for a small fixed $`\rho\gt0`$, and

```math
 D_l=2q_{2l}-q_l-q_{3l},\qquad
 w=\frac{Z'}{M y}\,\frac{\hat\gamma^2 c_1(\hat\gamma)}{8 y l^2}.
```

Target conditional mean $`wD_l`$ on acceptance, zero otherwise. Both choices of $l$ are at least $`6\ln n`$ for large $n$ by the pilot ceiling. [The slow and fast root calculation](../cr-timing/upper.md#long-shots) gives

```math
 |D_l|\le C(p^2 l^2+p n^{-3}),\qquad
 D_l=\frac{8\eta p^2 l^2}{\gamma^2}(1+O(lp+p))+O(p n^{-3})
```

with the expansion used for small $lp$. This follows by writing the slow contribution as
$`\eta R_f e^{-r l}(1-e^{-r l})^2/(2(R_f-r))`$
at rates $`r=4p/\gamma+O(p^2)`$, $`R_f=\gamma-r\ge1/2`$. The fast contribution has magnitude at most $`C p e^{-R_f l}`$.

**Pilot error.** On $`q\ge2a/n`$ and $`e\le\delta q`$ with $`\delta\lt1/2`$, acceptance is certain and $`lp\le C\rho`$. Since $`q=\eta p(c_1(\gamma)+O(p))`$,

```math
 |wD_l-R'p|\le C R'p(\rho+\delta+o(1)).
```

The clipping loss in replacing $`R'`$ by $R$ costs at most $`Cp/D_0`$ in expectation here. On **all** accepted outcomes with $`q\gt0`$, put $`u=q/y`$. The absolute-value estimate for $`D_l`$, $`y\ge a/n`$ and $`Z'\le Z`$ give
$`|wD_l|\le C R p(1+u^2)`$
for sufficiently large $n$ at fixed $a$. At $`q\lt2a/n`$ we have $`u\le2`$ on acceptance and the total such mass is at most $`2a/c`$. Elsewhere, including discard, the expected error on $`e\gt\delta q`$ is at most
$`C_\delta p(1+(nq/a)^2)/(P n q)^2`$
by the fourth moment and independence of $R$. This is at most $`C_\delta' p/(P a)^2`$. The same estimates give $`\mathbb E[\mathbf 1_{\rm accept}R u^2]\le C`$ per positive site. Thus the comparison to the ideal screened vector is arbitrarily accurate in expected total absolute error by choosing $`a,\rho,\delta`$ small, $`P,D_0`$ large, then $n$ large.

**Before disclosure.** For sites with $`l\lt l_0`$, $`yl\ge\rho/2`$. Use $U$ shots at each of the three indicated times for a singleton estimate. Since each response variance is bounded by an absolute constant by (5), the conditional expected absolute noise is at most $`C_\rho Z/(M\sqrt U)`$. Summing and averaging costs at most $`C_\rho'/\sqrt U`$. Choose $U$ large. With the screen abort the whole first stage costs $`X=O(nM+MT)=O(nM)`$.

**After disclosure.** Remaining weights use $`l=l_0`$. The clipping and acceptance thresholds imply

```math
 w\le W=C_{a,D_0}\frac{n}{T^2}(1+n/M),\qquad
 \mathbb E\sum_{\rm remaining} w l_0 q\le C n/T .
```

For the latter use $`w l_0 q\le C R u^2/l_0`$. Use $`N=\lceil K' d W n/T\rceil`$ masked repetitions per time and cell from [the weighted count rule (6)](screen.md#two-common-measurement-rules). The expected sum of conditional cell variances is at most $`C W n/(NT)`$. Thus the expected total absolute noise is at most $`C/\sqrt{K'}`$, and additional duration is

```math
 Y=O(dTN)=O\big(dT+L(1+n/M)\big). \qquad (7)
```

Taking $`M=\lceil A d n/T\rceil`$ gives total $`O(H+L)`$. The $`dT`$ term is at most $H$.

More generally, for $`H\le x\le B_0`$ take $`M=\lceil A x/n\rceil`$. Then $`X=O(x)`$ and $`Y=O(L+H^2/x)`$ since $`H^2/B_0=dn\ge dT`$. To respect an **exact** prefix ceiling $x$, reduce the screen repetition count $M$ to $`\lfloor x/(C n)\rfloor`$ with the first-stage cost multiplier $C$ when $`x\ge C' H`$, taking $`C'`$ sufficiently large. For smaller $x$ simply wait for disclosure and pay the entire early cost afterwards. Thus for $`0\le x\le c B_0`$ the minimum worst expected additional duration is of order $`\max\{L,H^2/(H+x)\}`$ by [the converse (1)](converse.md). For the split with a large blind prefix the total cost includes that prefix.

## Short cap

Let $`3\le T\lt24\ln n`$, $`H_p=\lceil P n^2/T\rceil`$. With $`Q_t=q_t/\eta`$ define
$`f_T(v,x)=(Q_2/Q_1,Q_T/(T Q_1))`$ at $`\gamma=v,p=x/T`$ and $`b_T(v)=f_T(v,0)`$. Use the second row $`\ell_T(v)`$ of the inverse Jacobian at the zero-mass boundary. [The three-time argument](../cr-timing/upper.md#short-shots) gives bounded rows and uniformly bounded second derivatives in a neighborhood of this boundary. Indeed the finite cases have nonsingular boundary matrices, and for diverging durations the exact map converges through two derivatives with a nonsingular triangular limit there. Here $`Tp\le24\ln n/\sqrt n=o(1)`$. The row annihilates the damping derivative and sends the mass-coordinate derivative to one.

Let the unscaled target on acceptance be

```math
 m=\frac{q}{T y}\ell_T(\hat\gamma)
       [f_T(\gamma,Tp)-b_T(\hat\gamma)].
```

Our actual target is $`(Z'/(M y))m=R'(q/y)m`$, zero on discard. It is a linear combination of $`q_t/t`$ at $`t=1,2,T`$ with observable coefficients, since multiplying by $q$ clears the ratios. Explicitly, abbreviate $`\ell=\ell_T(\hat\gamma)`$ and $`b=b_T(\hat\gamma)`$. In time order $`1,2,T`$ multiply $`q,q_2/2,q_T/T`$ by

```math
 \frac{Z'}{M T y^2}\,(-\ell b,\ 2\ell_1,\ \ell_2).
```

The factor of two compensates for the duration normalization of the second observation. We give details of the extra factor $`q/y`$ caused by multiplicity sampling.

On acceptance with $`|y-q|\le q/2`$, Taylor's inequality gives

```math
 |(q/y)m-p|
 \le C p |y-q|/q+\frac{C}{T}
       \left((Tp)^2+p^2+e^2/q^2\right).
```

For $`q\ge a/(2n)`$, the contribution in expectation from this event relative to $p$ is at most
$`C(\sqrt{T/(Pna)}+T/\sqrt n+1/(P a^2))`$.
Independence from $R$, $`R'\le R`$ and the $`C/D_0`$ clipping bound make this comparison valid against $`R p`$.

On all accepted outcomes, bounded ratios and $`y\ge a/n`$ give
$`|(q/y)m|/p\le C n^2 q/(T a^2)`$.
When $`q\ge a/(2n)`$ the probability of $`|y-q|\gt q/2`$ is at most $`C/(H_p q)`$. Thus the bad accepted target costs at most $`C p/(P a^2)`$ in expectation. When $`0\lt q\lt a/(2n)`$, acceptance requires $`y-q\ge a/(2n)`$ and has probability at most $`C n^2 q/(H_p a^2)`$. The same relative bound follows by $`nq\le a/2`$. The ideal contributions lost on discards or bad events cost at most the total mass below $`q=2a/n`$ plus $`C T/(Pna)`$ on the other sites. Zero sites never pass. Choose constants as in the long case.

Before disclosure, the screen and pilots cost $`X=O(M n^2/T)`$. For the additional signed estimates, each coefficient is bounded by

```math
 W=C_{a,D_0}\frac nT(1+n/M).
```

Moreover the expected sum of their absolute values weighted by $p$ is $`O(n/T)`$ at each time. Indeed each summand is bounded by $`C R(q/y)^2/T`$ on acceptance. For $`q\le2a/n`$ this ratio is bounded there. Above that threshold split at $`|y-q|=q/2`$ and use the fourth moment as before. Take $`\lceil J/t\rceil`$ independent signed masks per cell at time $t$, with $`J=K'd W n/T`$. By (6) for $`q_t/t`$ the sum of cell variances from fresh noise is at most $`C W n/(TJ)`$ in expectation. Thus expected total absolute noise is at most $`C/\sqrt{K'}`$. The additional cost is

```math
 Y=O(dJ+dT)=O\big(L(1+n/M)+dT\big). \qquad (8)
```

Taking $`M=\lceil A d\sqrt{n/T}\rceil`$ balances the variable terms. It is legal even if $`M\gt n`$ since $M$ counts trials **per site** and there are never more than $n$ distinct pilot requests. We get

```math
 X+Y=O_\varepsilon\big(B_0(\sqrt{T/n}+d/n)\big).
```

In both ranges the ideal vector error is small for large $A$. Apply [joint success and rounding](screen.md#joint-success-and-storage) after adding the signed cell estimates. The stage bounds include the hard abort rule, independent masks, both signs and all ceilings. There is no independence assumption between a selected site's mass, its nuisance parameters and its cell.
