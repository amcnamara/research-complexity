# Rounding a shared space of affine masks

Here is a finite lemma for the substitution argument. It uses a positive law on the **space of readings**. The application also uses a different, signed law on input assignments.

Let $X$ be a finite set of bits, $`U\le\mathbb F_2^X`$ of dimension $r$, and $`H\subseteq X`$ any set of active coordinates. For $`y\in U`$ put $`\sigma_i(y)=(-1)^{y_i}`$. For real fields $h$ use uniform expectation over $U$ to form

```math
Z(h)=\mathbb E_y e^{\sum_i h_i\sigma_i(y)},\qquad
\langle f\rangle_h=Z(h)^{-1}\mathbb E_y f(y)e^{\sum_i h_i\sigma_i(y)}.
```

Write $`m_p(h)=\langle\sigma_p\rangle_h`$ and $`C_{pi}(h)=\langle\sigma_p\sigma_i\rangle_h-m_p(h)m_i(h)`$. By differentiating finite sums, $`\partial m_p/\partial h_i=C_{pi}`$.

## Comparison for arbitrary signs

For $`|h_i|\le k_i`$ coordinatewise we have

```math
Z(h)^2 |C_{pi}(h)|\le Z(k)^2 C_{pi}(k). \qquad (1)
```

In particular the positive-field covariance on the right is nonnegative. We give the full argument because we will change signs even on highly correlated coordinates.

Take two independent uniform points, written $y$ and $`y+z`$, with $y,z$ independent uniform on $U$. Multiply the differences of the two $`\sigma_p`$ values and the two $`\sigma_i`$ values, and weight by both exponential factors. The two diagonal terms and two crossed terms give

```math
2Z(h)^2 C_{pi}(h)=\mathbb E_z (1-\sigma_p(z))(1-\sigma_i(z))
\mathbb E_y \sigma_p(y)\sigma_i(y)
\prod_{\ell:z_\ell=0}e^{2h_\ell\sigma_\ell(y)}. \qquad (2)
```

The outer multiplier is nonnegative. Expand each factor inside as $`\cosh(2h_\ell)+\sigma_\ell(y)\sinh(2h_\ell)`$. Each product of signs, including the two initial ones, has uniform mean zero or one. Indeed a nontrivial character cancels under a translation reversing it. Each surviving scalar product in absolute value is bounded by the corresponding product with $k$ in place of $h$. Summation proves (1).

## A common field strength

Fix an integer $`t\ge1`$ and write $`\beta_0=1/(256t)`$. At constant field $`k=\beta{\bf1}_H`$,

```math
\sum_{p\in H}(1-m_p(k))\le \frac{r\log 2}{\beta}.
```

In fact the zero vector alone gives $`\log Z(k)\ge\beta |H|-r\log 2`$ with natural logarithms. Convexity of $`\log Z`$ on this ray and its value zero at the origin give $`\log Z(k)\le\beta\sum_{p\in H}m_p(k)`$. Convexity follows from the nonnegative variance of the sum of the active signs.

Choose **one** $`\beta\in[\beta_0,2\beta_0]`$ so that with $`k=\beta{\bf1}_H`$ both bounds below hold.

```math
\sum_{p\in H}(1-m_p(k))\le256tr,\qquad
2\beta\sum_{p,i\in H} C_{pi}(k)\le1024tr. \qquad (3)
```

The first holds throughout. The double sum is the derivative of $`\sum_{p\in H}m_p`$ along the ray. Its integral on this interval is at most the deficit at $`\beta_0`$, hence at most $`256tr`$. Use a point no larger than the average and $`2\beta\le4\beta_0`$.

## Perturbations before any substitution

On masks $`w\in\mathbb F_2^X`$ define $`h_i(w)=k_i(-1)^{w_i}`$, $`M_p(w)=m_p(h(w))`$. Translating $y$ by $`u\in U`$ gives

```math
M_p(u+e)=(-1)^{u_p}M_p(e).
```

Call $p$ reliable if it is active and $`m_p(k)\ge3/4`$. At most $`1024tr`$ **active** coordinates are unreliable by (3). For any set $R$ of reliable coordinates let

```math
g(s)=\min(1,\max(0,s+1/2)),\qquad
G_R(w)=\prod_{p\in R}g(M_p(w)),\qquad
\lambda_R(D)=2\beta\sum_{p\in R,\ i\in D\cap H} C_{pi}(k).
```

The influence sum $`\lambda_R(D)`$ is nonnegative by (1). For $`u\in U`$, any error $e$ on at most $2t$ bits satisfies

```math
G_R(u+e)={\bf1}\{u|_R=0\}. \qquad (4)
```

Indeed the normalized density at $`h(e)`$ is at most $`\exp(8\beta t)`$ times the density at $k$. Each changed field costs at most $`2\beta`$ in the exponent, both in the weight and in the normalizer. Consequently $`1-M_p(e)\le \exp(8\beta t)(1-m_p(k))\lt1/2`$ for reliable $p$. Translation and clipping give (4).

Let $D,E$ be sets of coordinates with $`|D\cup E|\le2d`$. Take errors $e,f$ supported in $D,E$ respectively and abbreviate $`L=\exp(8\beta d)`$. For any $`u\in U`$ we have

```math
|G_R(u+e+f)-G_R(u+f)|\le L\lambda_R(D). \qquad (5)
```

By translation it suffices to estimate each mean as the fields change from $`h(f)`$ to $`h(e+f)`$. Along the straight segment each field has absolute value at most $`k_i`$ and only the coordinates in $`D\cup E`$ can differ from $k$. The partition function is at least $`\exp(-4\beta d)Z(k)`$. Thus (1) bounds the absolute derivative with respect to field $i$ by $`L C_{pi}(k)`$. Only active fields in $D$ change, by at most $`2\beta`$ each. Sum the bounds over $p$ using that clipping has Lipschitz constant one and factors lie in the unit interval. This proves (5), also with either error set empty.

## Two simultaneous changes

The crucial gain over a single influence estimate is

```math
\left|G_R(u+e+f)-G_R(u+e)-G_R(u+f)+G_R(u)\right|
\le 16 L^2\lambda_R(D)\lambda_R(E). \qquad (6)
```

By (5) the left side is at most $`2L\min(\lambda_R(D),\lambda_R(E))`$. If nonzero, at least one of the three perturbed products differs from the baseline. Some clipped factor must have changed. Since each baseline mean has magnitude at least $`3/4`$, some mean moved by at least $`1/4`$. The same derivative calculation, now allowing changes in both sets, gives $`L(\lambda_R(D)+\lambda_R(E))\ge1/4`$. Thus $`L\max(\lambda_R(D),\lambda_R(E))\ge1/8`$. Multiplying the bound by at least one gives (6). No disjointness of $D,E$ or independence of the readings was used.
