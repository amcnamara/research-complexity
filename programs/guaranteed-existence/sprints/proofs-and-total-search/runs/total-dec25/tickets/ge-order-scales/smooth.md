# Smooth approximation through any fixed order

For the [integer-size family](sizes.md) and tests of [the slope lemma](slope.md), the sampling expression (17) admits a useful smooth extension. This replaces the piecewise linear interpolation when several sign changes come close together. It only approximates the signed response at legal integer block sizes. We give the approximation cost before using derivatives.

Write $y=\sqrt k\ln m$ and let $`I_k`$ be the coordinate interval of the permitted integers. Tests have budget $u$, parameter $s$ and $`D=\lfloor x_0 n e^{-s/\sqrt u}\rfloor`$ as before. Allow fixed padding of both the test interval and the interval for real $y$, for example ten units. Use $`x=x_0 e^{y/\sqrt k-s/\sqrt u}`$, $`K(t)=e^{-\gamma t^2}`$ and $`a_{k,m},\beta_0,\gamma`$ as in [the slope lemma](slope.md).

## Statement

There are smooth functions $`T_{u,k}(s,y)`$, zero for $u\lt k$, with the following properties for each fixed nonnegative integer $r$.

* At allowed **integer** sizes, the discrepancy from the pre-deletion response normalized by $`a_{k,m}`$ satisfies, for every fixed $B\gt0$ and sufficiently large $n$,

```math
|R_{u,k}(s,y_m)-T_{u,k}(s,y_m)|
\le \binom uk m^{-B}.
\qquad (25)
```

* For all $u\ge k$ and $0\le j\le r$ on the padded intervals,

```math
|\partial_y^j T_{u,k}(s,y)|\le C_r L^{C_r}\binom uk.
\qquad (26)
```

* At $u=k$ for $0\le j\le r$,

```math
\begin{aligned}
\partial_y^j T_{k,k}(s,y)&=K^{(j)}(y-s)+o(1)
&&\text{on every fixed bounded range of }y-s,\\[0pt]
|\partial_y^j T_{k,k}(s,y)|&\le C_r e^{-c\min((y-s)^2,k)}+O_r(L^{-6})
&&\text{everywhere on the padded intervals}.
\end{aligned}
\qquad (27)
```

Constants are uniform over the choices of laws. Only the approximation in (25) uses their nonuniform large-occupancy behavior.

## Extension and general bounds

Keep the notation $M=m-k-3$, $N=n-k-3$, $d=uD+u-k$ from the [sampling reduction](slope.md#exact-reduction-to-sampling). For each choice of the $k$ active centers use the summand (17), replacing the probability of a specified monitored subset $S$ with $`|S|=h`$ by

```math
p_S(z)=\frac{(M(z))_h (N-M(z))_{d-h}}{(N)_d},
\qquad M(z)=e^{z/\sqrt k}-k-3.
\qquad (28)
```

Here the factorials are falling. Thus we sum $`p_S(z)g(S)\prod_i B_{H_i}/\beta_0^k`$ over every subset, then sum over choices of the active centers. Use its restriction to real $z=y$ for $`T_{u,k}`$. At integer sizes this is the exact unsigned sampling expression. The exceptional signed error per active choice is at most

```math
(4^k k!+1)\beta_0^{-k}(C/k)^{k b_k/2}.
```

Multiplication by any fixed power of $m$ preserves convergence to zero since $`m\lt2^k(b_k+1)`$ and $`b_k\ge2k+1`$. This proves (25).

Fix a real $y$ in the padded interval and let $`M_*`$ be a nearest integer to $M(y)$. Use actual sampling of size $`M_*`$ from the remaining $N$ labels as a comparator, denoting its probabilities by $`p^*_S`$. For $`|z-y|\le1`$, $`|M(z)-M_*|\le1+C m|z-y|/\sqrt k`$, where $`m=e^{y/\sqrt k}`$. Two estimates suffice.

1. For $`h\gt M_*/2`$ the sum of $`|p_S(z)|`$ over sets of that size is at most $`(C d/N)^h`$. Indeed the first falling factorial has absolute value at most $`(C h)^h`$, and each factor $`|N-i-M(z)|\le N-i`$ for $i\lt d$, since $d/N=o(1)$ and $M(z)$ has positive real part comparable with its modulus, of order $m=o(N)$. Cancel the corresponding denominator factors and use $`\binom dh\le(e d/h)^h`$. The full tail is negligible even after normalization. This bound includes terms with $`p^*_S=0`$.
2. For $`h\le M_*/2`$ compare each factor to its value at $`M_*`$. All denominators in the first comparison are at least $`M_*/2`$, and in the second at least $N/2$. Thus

```math
|p_S(z)|\le p^*_S
\exp\left(C+C(h+ux+1)|z-y|/\sqrt k\right),
\qquad (29)
```

using $md/N\le C(ux+1)$. In particular Cauchy's derivative estimate on the circle of radius $1/(1+h+ux)$ costs at most $`C_r(1+h+ux)^r p^*_S`$ for all the derivatives under consideration.

It remains to integrate this cost against the product. Conditional on the $k$ active groups, the factorial moments of the number of other hits of orders $j\le r$ are at most $`(C(ux+1))^j`$, by sampling from at least $N-kD$ labels. Therefore an upper bound per active choice, apart from the negligible tail, is

```math
C_r\beta_0^{-k}\mathbb E_*
\left[(1+H+ux)^r\prod_{i=1}^k B_{H_i}\right],
\qquad H=\sum_i H_i.
\qquad (30)
```

When $x$ is bounded, the [relative Poisson calculation](slope.md#bounded-means-and-diagonal-slopes) applies without change to $`M_*`$ since it differs from $M(y)$ by at most one. On $`H\le k^2`$ the extra multiplier is polynomial in $L$, and beyond that point the factorial tail absorbs every fixed moment and $`\beta_0^{-k}`$. This gives (26) for bounded means.

For $x\gt X$ with $X$ a large absolute constant, set $`\theta_*=DM_*/N\sim x`$. The [sampling inequality](grid.md#larger-means) bounds the product expectation by $`\theta_*^{-k}`$. For $r\ge1$ use $`H^r\le k^{r-1}\sum_i H_i^r`$, then $`H_i^r B_{H_i}\le(1+H_i)^{r-1}`$. Conditional on all other active groups this last moment is bounded by $`C_r(1+x)^{r-1}`$ by the same factorial moment argument. The remaining $k-1$ factors cost at most $`\theta_*^{1-k}`$. Consequently (30) is at most

```math
C_r L^{C_r} (1+x)^r (\beta_0\theta_*)^{-k}.
```

Choosing $`X\gt 4/\beta_0`$ gives exponential decay in $k$ since $r$ is fixed and $\ln L=o(k)$. This proves (26) in the remaining regime and suffices for the tail bound of (27) there.

## Diagonal near the maximum

Assume $u=k$, $x\le X$ and $`|z-y|\le1`$. Put $`\xi=x e^{(z-y)/\sqrt k}`$. Uniformly on this complex disk,

```math
T_{k,k}(s,z)=\left(\frac{B(\xi)}{\beta_0}\right)^k+O(L^{-6}).
\qquad (31)
```

Here the left side denotes the entire extension (28). Indeed $g=1$, $h=H$, and the total absolute contribution of $`h\gt k^2`$ is negligible. For $`h\le M_*/2`$ this follows from (29) and the real factorial tail $`(Ck/h)^h`$, absorbing the additional $\exp(C+C(h+kX+1)/\sqrt k)$ and normalization. Use estimate 1 for the remaining sizes.

Group subsets by counts $`h_i`$ with total $`h\le k^2`$. The grouped weight from (28) equals

```math
(1+O(L^{-6})) e^{-k\xi}\prod_i\frac{\xi^{h_i}}{h_i!}.
```

To check the relative comparison, factor out the group powers and the powers of $M(z)$ and $N$ from the first $h$ positions as in the [real calculation](grid.md#bounded-means). The product errors cost $`O(h^2/D+h^2/m)=O(L^{-6})`$ in the logarithm. In the other $kD-h$ positions expand $`\log(1-w)=-w+O(|w|^2)`$ with $w=(M(z)-h)/(N-h-i)$ for $0\le i\lt kD-h$. This gives $-kDM(z)/N$ with error $O(hm/N+k X(h/m+kD/N+m/N))$. Finally $`DM(z)/(N\xi)=1+O(L^{-10}+L/m)`$, paying $`O(L^{-8})`$ in the powers and exponential. The comparison is valid even at small $x$.

The sum of the absolute Poisson weights against the normalized nonnegative product is

```math
e^{k(|\xi|-\Re \xi)}
\left(B(|\xi|)/\beta_0\right)^k\le C\left(B(|\xi|)/\beta_0\right)^k,
```

because $`|\arg \xi|\le1/\sqrt k`$ and $`|\xi|`$ is bounded. The omitted Poisson tail is negligible by the same comparison to real means. This proves (31). By [the real shape estimate](sizes.md#shape-of-a-single-response), the last bound is at most $`C e^{-c\min((y-s)^2,k)}`$ since $`|\xi|=x_0 e^{(\Re z-s)/\sqrt k}`$. Cauchy's derivative estimate proves the second half of (27). For bounded $y-s$, Taylor expansion at the maximum gives

```math
k\log(B(\xi)/\beta_0)=-\gamma(z-s)^2+O(k^{-1/2})
```

uniformly on this disk, using the logarithm near one. Equations (31) and Cauchy's formula give convergence of each fixed derivative, proving (27). In particular no finite-difference quotient of the small additive Poisson error is taken.
