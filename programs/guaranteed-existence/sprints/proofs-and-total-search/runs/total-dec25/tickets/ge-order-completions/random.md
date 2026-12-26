# Trading the size of the last set for placement cost

This extension reaches widths proportional to the row budget and larger, with a parameter-dependent loss. In particular it gives a quarter ceiling on a portion of the [original integer range](../ge-order-scales/local.md#statement) at `a969b73a9fd97699e123f2f2761f01ef8f2c5132` while leaving higher character moments completely arbitrary.

Use [the canonical row laws](deficit.md) and post-deletion placement of [the fixed-set bound](ceiling.md) at `139791e321f87fc6f6bfc4aca73758c74f10befd`. Put $`L=\log_2 n`$, $`z=\log_2(n/m)`$, $s=t+1\le k-1$, $`b=b_s`$, $B=b+1$. Assume $t\to\infty$ and $`4096\ln(t+2)\le b\le L^C`$ for fixed $C$. For every completion let $\Delta$ be the largest absolute mass on any triangle refinement after placement. We claim

```math
-\log_2 \Delta\le t z + z\min(z,B)-\tfrac12\min(z,B)^2
     +O_C(L\log L).
\qquad (11)
```

It suffices to consider uniform label placement with uniform independent tail order. Indeed average any given placement over all relabelings. Each test then averages original refinements. The maximum absolute mass cannot increase and the symmetrized internal law has the same covered marginals.

In particular, take $k\to\infty$, $`2\le b_k\le L^{O(1)}`$, and select $s$ by decreasing from $k-1$ only until $`b_s\ge4096\ln(k+2)`$. For $`\log_2 m\ge L/\sqrt{2}`$ we have

```math
t z+ z\min(z,B)-\tfrac12\min(z,B)^2
\le (\log_2 m) z+\tfrac12 z^2
=\tfrac12(L^2-(\log_2 m)^2)\le L^2/4.
```

This includes arbitrary completions at $`b_k=\lfloor m/2^k\rfloor`$ between $2k+1$ and any fixed power of $L$ in this range. Equation (11) is weaker than a quarter bound near $`\log_2 m=L/2`$ when $`b_k`$ is proportional to $k$.

## The test with two sampling rates

Take $0\le w\le z$, to be chosen at the end. Keep $t$ named centers. Independently give each other label one of the following **mutually exclusive** roles,

* a required leaf of a particular center, with probability $q=5b/(4(m-t))$ per center,
* membership in the final set $S$, with probability $`p=B 2^{-w}/(m-t)`$,
* no requirement, with the remaining probability.

All are valid since $`m\ge 2^{t+1}b-1`$. Write $U$ for the indicator that all required leaves lose to their centers. We measure $U F(S)$, with the empty-set convention from [equation (3)](deficit.md#the-test). Let $\mathcal B$ denote the selected block. We will show

```math
\mathbb E_{\rm roles} Y(U F(S))
\ge c\,\frac{(m)_t}{(n)_t}\frac{2^{-Bw}}{\sqrt B\,(2b)^t}
\qquad (12)
```

for an absolute $c\gt0$. The factor $`(m)_t/(n)_t`$ corresponds only to placing the named centers.

## The cost of missing centers

Fix exactly which $d$ centers fall outside $\mathcal B$ and put $u=t-d$. Compared with all centers inside, the ratio of placement probabilities is

```math
\frac{(n-m)_d}{(m-u)_d}.
```

Skip impossible patterns. The $d$ outside centers must beat their uniformly assigned tail leaves. Among the $N=n-m-d$ ordinary tail labels let $`J_i`$ count the leaves assigned to each such center. With a uniform tail order the disjoint star events have joint probability $`\prod_i 1/(1+J_i)`$. Its mean over roles is at most

```math
\begin{aligned}
\int_{[0,1]^d}\left(1-q\sum_{i=1}^d(1-x_i)\right)^N dx
&\le q^{-d}\int_{v_i\ge0,\,\sum v_i\le1}
   (1-\sum_i v_i)^N dv\\[0pt]
&=q^{-d}\frac{N!}{(N+d)!}.
\end{aligned}
\qquad (13)
```

The integral on the left actually equals the mean by expanding over roles. Substitute $`v_i=q(1-x_i)`$ and enlarge the box to the simplex. Integrating one coordinate at a time gives the last equality. Multiplying by the placement ratio costs at most $`(4/(5b))^d`$, since $`(m-u)_d\ge(m-t)^d`$. Summing these bounds over all patterns costs at most $`(1+4/(5b))^t`$.

Tail roles do not change $F(S)$, which equals $F(S\cap\mathcal B)$ even if $S$ misses the block. Hence (13) is independent of the internal contribution. An internal leaf assigned to any outside center kills the test. Below we ignore this extra condition only in bounding a nonnegative error. With all centers inside, there are no tail conditions.

## A signal and its error

Inside the block let $`r=|S\cap\mathcal B|`$, let $H$ count leaves assigned to the $u$ internal centers, and write $`R_0=\Pr(\mathrm{Bin}(m-t,p)=B)`$. For all $u$ the count $r$ has distribution $`\mathrm{Bin}(m-u,p)`$. We have

```math
R_0\ge c_1 B^{-1/2} 2^{-Bw}.
\qquad (14)
```

Indeed use $p=B/(m-t)$ first. The integer mean $B$ is a mode by consecutive probability ratios. Since the variance is at most $B$, at least three quarters of the mass lies within $2\sqrt B$ of that mean. Reducing $p$ by $`2^{-w}`$ loses at most the displayed factor in the probability of exactly $B$ successes.

With all centers inside and $r=B$, the internal counts $`h_i`$ of leaves of each center have conditional means

```math
(m-t-B)\frac{q}{1-p}=(5/4+o(1))b.
```

By the exponential moment calculation in [equation (9)](ceiling.md#random-leaf-groups), each misses $[b,3b/2]$ with probability at most $`2e^{-b/100}`$ for large $t$. On simultaneous success (4) gives at least $`(2b)^{-t}`$. Thus the positive contribution divided by $`(m)_t/(n)_t`$ is at least $`R_0(1-o(1))(2b)^{-t}`$.

It remains to bound all possible negative contributions **relative to $`R_0`$**, which could be very small. For $u\ge1$ use the internal calculation with $u$ centers and width $`b_{u+1}=2^d b`$. For $r\le b$ its contribution is zero by forgetting the new row. When $r\gt b$ and
```math
r\le tb/8,\qquad H\le3tb/2,
```
the contribution is nonnegative by (4), since $`u2^{t-u}\ge t`$ for $1\le u\le t$. When $u=0$ it is zero throughout $r\le tb/8$ and also for $r\le b$ by (1) at the single winner, whose width is $`2^t b`$. The absolute bound in every case is $`(1+r)2^s s!`$ by (5).

Write $`P_j=\Pr(r=j)`$ for a fixed missing pattern. Uniformly in $d$, $`P_B\le2R_0`$ for large $t$, since
```math
\frac{P_B}{R_0}
\le \frac{\binom{m-t+d}B}{\binom{m-t}B}
\le \exp\left(\frac{tB}{m-t-B+1}\right)=1+o(1).
```
For $j\ge B$ the successive ratio $`P_{j+1}/P_j`$ on the support is at most $1.1 B/(j+1)$, hence at most $0.6$ from $2B$ onward. Summing the initial $B$ terms and then the geometric tail gives
```math
\sum_{j\ge B}(1+j)P_j\le R_0 e^{O(b)},\qquad
\sum_{j\gt tb/8}(1+j)P_j\le R_0 e^{-tb/50}
```
for large $t$. For the latter, the geometric bound gives a factor $`(0.6)^{\lfloor tb/8\rfloor-2B}`$ times $`e^{O(b)}O(tb+1)`$.

Given any $r$, $H$ is binomial on $m-u-r$ trials with success probability $u q/(1-p)$. Its mean is at most $1.26tb$ for large $t$, so $`\Pr(H\gt3tb/2\mid r)\le e^{-tb/100}`$ by the same exponential moment. Thus after (13) the total possible loss divided by $`(m)_t/(n)_t`$ is bounded by
```math
R_0(1+4/(5b))^t 2^s s!
\left(e^{-tb/100+O(b)}+e^{-tb/50}\right)
=o\big(R_0(2b)^{-t}\big).
```
Here $\ln t\le b/4096$, $\ln b=o(b)$ and $t\to\infty$. This proves (12). No bound on the unknown moments has entered the calculation.

## Price of the final set

For a set $S$ of size $R\ge3$ the [reviewed balanced expansion](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` expresses $F(S)$ by triangle refinements of absolute coefficient sum at most $`2^{(\log_2 R)^2/2+O(\log R)}`$. For smaller $R$ it is zero. Multiply by $U$ without changing this bound. Since $R$ is binomial of mean $\lambda=(n-t)p\ge B$ and $`\ell=\log_2\lambda`$, the **mean** absolute coefficient sum is at most $`2^{\ell^2/2+O(\ell+1)}`$. Indeed for $R\ge\lambda$ the excess over $`\ell^2/2`$ in the logarithm is at most $`C_2(\ell+1)R/\lambda`$, using $`(\log_2 x)^2=O(x)`$ for $x\ge1$. The exponential moment of this excess costs at most $`2^{O(\ell+1)}`$ by
```math
\mathbb E e^{a R/\lambda}\le\exp(\lambda(e^{a/\lambda}-1)),
\qquad a=C_2(\ell+1)\ln 2.
```
For smaller $R$ the bound is immediate.

As $`\ell=z-w+\log_2 B+o(1)`$ and $`b\le L^C`$, comparison with (12) gives
```math
-\log_2\Delta\le t z+ B w+\tfrac12(z-w)^2+O_C(L\log L).
```
Choose $w=\max(0,z-B)$ to obtain (11). This trades the price of having enough internal members of $S$ against the size of its triangle expansion. The argument prices the actual contributions of all sample sizes, including the rare large ones.
