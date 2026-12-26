# Resolving adjacent sizes by a first difference

The loss of the matched-column margin at the end of [the integer-size analysis](sizes.md) is real. Here we estimate a different quantity, the slope across successive integer sizes. This will allow opposite signs on consecutive sizes.

## Setup and estimates

Use the laws and integer ranges of [the integer-size claim](sizes.md) at `fe06d08576229144b5eb922361cc58ce5396b9ae`. Let $`I_k`$ run from the first to the last allowed point

```math
y_m=\sqrt k\ln m.
```

Skip empty ranges. For test budget $u$ allow any real $s$ in $`I_u`$ padded by a fixed constant at both ends. Specify the triangle and $u$ disjoint stars with $`D=\lfloor x_0 n e^{-s/\sqrt u}\rfloor`$ leaves each. The padding changes $D$ by a factor tending uniformly to one at either endpoint. These tests still fit, and source deletion still costs at most $`2^{-m/2}`$ per unnormalized entry by the [grid calculation](grid.md#deleting-sources-is-small-on-this-list).

Let $`R_{u,k}(s,y_m)`$ be the **pre-deletion** test response for law $(k,m)$ divided by

```math
a_{k,m}=\frac{(m)_{k+3}}{8(n)_{k+3}}\beta_0^k,\qquad
\beta_0=B(x_0),\quad B(x)=\frac{1-e^{-x}}x-e^{-x/2}.
```

Interpolate linearly in $y$ on $`I_k`$. Derivative estimates apply to each linear piece and to either one-sided slope when defined. For $u\lt k$ the response is zero. For $u\ge k$ we claim

```math
|R_{u,k}|+|\partial_y R_{u,k}|\le C L^2\binom uk.
\qquad (14)
```

In the diagonal block write $`F_s(y)=R_{k,k}(s,y)`$ and put

```math
\gamma=-\frac{x_0^2 B''(x_0)}{2\beta_0}\gt0,\qquad
K(t)=e^{-\gamma t^2}.
```

On every fixed bounded range of $t=y-s$, uniformly as $n$ grows,

```math
F_s(y)=K(t)+o(1),\qquad F'_s(y)=K'(t)+o(1).
\qquad (15)
```

There is an absolute $c\gt0$ with a global bound

```math
|F_s(y)|+|F'_s(y)|\le C e^{-c\min(t^2,k)}+O(L^{-4}).
\qquad (16)
```

All estimates are uniform over the allowed laws, even if the completions change with $m$.

## Exact reduction to sampling

Fix one choice of the $k$ active centers in [equation (4)](response.md#extracting-a-fixed-number-of-stars). Condition on them and the triangle being selected, as in [equation (9)](grid.md#the-fixed-columns). The conditioning probability and triangle constant cancel from the normalization. Put

```math
M=m-k-3,\quad N=n-k-3,\quad p'=M/N,\quad
x=x_0 m e^{-s/\sqrt u},\quad \theta=Dp'.
```

Among the remaining labels monitor all $d=uD+u-k$ star vertices, including the $u-k$ other centers. Let $S$ be the subset that joins the block, $`h=|S|`$, and $`H_i`$ the selected leaf counts in the $k$ active groups. Put $`H=\sum_i H_i`$. For each fixed $S$, all the inactive and tail factors give some $0\le g(S)\le1$ **independent of $m$**. An inactive selected center contributes $`2^{-H_i}`$ with its own leaf count. An outside center must have all its leaves outside and beat them in the tail. The relative order on all monitored tail labels is uniform. For $u=k$ we have $g=1$.

By [equations (5) and (6)](response.md#agreement-with-the-uniform-order), this choice of active centers contributes, up to an error specified below,

```math
\beta_0^{-k}\mathbb E_m\left[g(S)\prod_{i=1}^k B_{H_i}\right],
\qquad B_j=\frac1{j+1}-2^{-j}.
\qquad (17)
```

Indeed $`\mathbb E H=k\theta\le C b_k`$ by $u\ge k$ and the allowed sizes. The exceptional event $`H+k\gt k b_k`$ has probability at most $`(C/k)^{k b_k/2}`$ by the factorial moment estimate. Since $`m\lt2^k(b_k+1)`$ and $`b_k\ge2k+1`$, even

```math
m(4^k k!+1)\beta_0^{-k}(C/k)^{k b_k/2}
```

is smaller than every inverse power of $L$, using $`k\ge\lceil(\log_2 L)^2\rceil`$. This pays for the reciprocal mesh width $`1/(y_{m+1}-y_m)\le 2m/\sqrt k`$ on the two errors separately. Thus (17) works for both values and slopes. No derivative of a signed rank array is assumed.

### Changing the sample size

For a fixed monitored subset $S$ of positive probability at $m$, the probability ratio at $m+1$ versus $m$ is

```math
\frac{\binom{N-d}{M+1-h}}{\binom{N}{M+1}}
\frac{\binom{N}{M}}{\binom{N-d}{M-h}}
=\frac{M+1}{M+1-h}\frac{N-M-d+h}{N-M}.
\qquad (18)
```

Write $`Q_m(h)`$ for this ratio minus one divided by $`y_{m+1}-y_m`$. For $h\le M/2$,

```math
|Q_m(h)|\le C(h+ux+1)/\sqrt k.
\qquad (19)
```

Indeed $md/N\le C(ux+1)$, $M\sim m$ and $`p'\le L^{-10}`$. At either sample size the event $h\gt M/2$ has probability exponentially small in $m$, by the same factorial moment estimate since $d/N=o(1)$. Its direct contribution to the difference quotient is negligible even after multiplying by $`2m\beta_0^{-k}`$. This also covers newly possible subsets.

For (14), conditional on the active sample, the mean number of other hits is at most $M(d-kD)/(N-kD)\le C(ux+1)$. Thus in the expectation with the nonnegative product in (17) one can bound the absolute slope by using $C(H+ux+1)/\sqrt k$ as multiplier. We give the two mean regimes next.

## Bounded means and diagonal slopes

Fix a large absolute $X$. When $x\le X$ the tail $`H\gt k^2`$ is negligible even with multiplier $H+ux+1$. Indeed summing the tails $`(e k X'/h)^h`$ for $`h\ge k^2`$ with any fixed $X'\gt X$ costs $`\exp(-\Omega(k^2\log k))`$ up to polynomial factors. This works both for sampling and for the Poisson comparison. On $`H\le k^2`$ the relative error of the [independent Poisson approximation](grid.md#bounded-means) of the **active** counts is $`O(L^{-6})`$. In that calculation $`D\ge c_1 L^{10}`$, $`p'\le L^{-10}`$, $`H^2/D=O(L^{-6})`$ and $kD/N$ and $1/M$ are smaller than every inverse power of $L$. Also $`\theta/x=1+O(L^{-10}+L/m)`$. The logarithmic errors from replacing $\theta$ by $x$ in the powers and in the exponential are $`O(L^{-8})`$. The normalized product expectation under the Poisson law is $`(B(x)/\beta_0)^k\le1`$. This gives (14) in this regime, after summing the choices of active centers.

When $u=k$ we have $h=H$ and $d=kD$. On the retained counts (18) yields

```math
Q_m(H)=(H-kx)/\sqrt k+O(L^{-6}).
```

For detail, subtract one in (18) to get $H/(M+1-H)-(1+H/(M+1-H))(kD-H)/(N-M)$. Multiplying by $m$, the first term becomes $H+O((k+H+1)H/m)$ and the subtracted term becomes $`kx+O((kx+H)L^{-10}+(k+H+1)kx/m)`$, using the floor in $D$. The conversion to the reciprocal mesh width contributes the factor $(1+O(1/m))/\sqrt k$. The Poisson relative error times the retained multiplier now costs at most $`O(L^{-4})`$. Under independent Poisson sampling the multiplier $H-kx$ implements $x$ times differentiation in $x$ of the joint probability, by the exponential series. It follows that, for $`r(x)=B(x)/\beta_0`$,

```math
F_s(y_m)=r(x)^k+O(L^{-4}),\qquad
\frac{F_s(y_{m+1})-F_s(y_m)}{y_{m+1}-y_m}
=\sqrt k\, x r'(x) r(x)^{k-1}+O(L^{-4}).
\qquad (20)
```

Here $`x=x_0 e^{(y_m-s)/\sqrt k}`$. At bounded $`t=y_m-s`$, Taylor expansion gives $`\log r(x)=-\gamma t^2/k+O(|t|^3/k^{3/2})`$ and $`x r'(x)=-2\gamma t/\sqrt k+O(t^2/k)`$. This proves (15) at the indicated nodes. For (16), use [the global shape bound](sizes.md#shape-of-a-single-response) on $`r^{k-1}`$. Near zero displacement, $`\sqrt k |x r'(x)|\le C|t|`$. When $`|t|\ge\sqrt k`$ it is at most $C\sqrt k$ for bounded $x$, since $B$ extends analytically at zero. These polynomial factors are absorbed by decreasing the exponent constant.

## Large means

For $x\gt X$, the [sampling inequality](grid.md#larger-means) gives

```math
\mathbb E\prod_i B_{H_i}\le\theta^{-k},\qquad
\mathbb E H\prod_i B_{H_i}\le k\theta^{1-k}.
```

For the second bound, expand $H$ and use $`H_i B_{H_i}\le1`$ before applying the inequality to the remaining groups. Thus (19) and the conditional mean estimate give cost at most $`C\beta_0^{-k}(u+1)\theta^{1-k}`$ per choice, for values and slopes together, up to the negligible errors. Taking $`X\gt 4/\beta_0`$ suffices for exponential decay in $k$ since $\theta/x\to1$ uniformly and $\ln L=o(k)$. This proves the remaining bounds. Interpolation preserves (15) and (16) since each mesh length is smaller than any inverse power of $L$. For singleton intervals only the value estimate is needed.
