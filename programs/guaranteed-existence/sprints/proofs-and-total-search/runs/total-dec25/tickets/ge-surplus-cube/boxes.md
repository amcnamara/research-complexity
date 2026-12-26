# Uniform permanent estimates for the two board sizes

Use $`m=2n+O(\sqrt n)`$, $`d=m-n`$ and the endpoints

```math
a=\frac{2n-m}{\sqrt{2n}},\quad r_0=\frac nm,\quad
r=r_0-\frac{r_0^{3/2}}{\sqrt n}u,\quad
r_*=\frac{n-2}{n-1}r,\quad |u|\le 2W,\quad W=\sqrt{\log\log n}.
```

All bounds are uniform for bounded $a$. Write $`\Lambda`$ for a possibly changing fixed power of $`\log n`$ in upper estimates. All derivatives use $u$ as the variable.

## Matrices and estimates

Use either $`(p,l,R)=(n,m,r)`$ or $`(n-2,m-1,r_*)`$, with $`h=l-p`$. Given row sets of allowed holes, write $`z_{ib}=1`$ on allowed holes and $`-1`$ elsewhere, $`x_i=\mathbb E_b z_{ib}`$. The $l$ slots before any deletions are

```math
V_i=R(1+x_i)=1+b_i\quad(h\ \text{copies}),\qquad
H_{ic}=z_{ic}-b_i\quad(1\le c\le p).
```

Take one input row per surviving slot. Brackets denote the normalized permanent, the mean product over all bijections of these rows to the slots. With $G$ the product of the hole slots and $`G_j`$ omitting $j$, set

```math
U=[V^hG],\quad B_j=[V^{h-1}G_j],\quad D=[V^{h-2}G],\qquad
Z_j=2R B_j+R^2\left(\frac{h-1}{p}D-\mathbb E_c B_c\right). \qquad (3)
```

Thus $U$ takes $l$ rows. The other brackets take $`l-2`$ rows. The rows may impose arbitrary unrelated allowed sets, including empty sets. Let $`\rho`$ be the centered normal density of variance three. We will show the following estimates.

1. Every bracket after any fixed bounded number of slot deletions has absolute value at most $`\Lambda`$. For $`P=U`$ or $`B_j`$,

```math
\int_{-2W}^{2W}\rho(u)|P(u)|\,du\le\frac12+o(1). \qquad (4)
```

2. For the large board fix $`N=m-2`$ outside rows and a hole $j$. For the smaller boards delete any one outside row $i$ and any two holes $`s,t`$ other than $j$ from these sets. Use a star for the smaller brackets. Suppose at least one $`B_c,D`$ on either size for some such choice has modulus at least $`n^{-4}`$ somewhere on the interval. Then there is one set of majority signs $`\sigma_c`$ on the original rows. Put

```math
e_c=\Pr_i[z_{ic}\ne\sigma_c],\qquad k=\#\{c:\sigma_c=-1\},
\qquad y=\frac{n-d-2k}{\sqrt{2n}}.
```

On the full interval,

```math
\begin{aligned}
&\sum_c e_c=O(\log n),\qquad k=O(\sqrt{n\log n}),\\[0pt]
&Z_j=B_j+O(\Lambda/\sqrt n),\qquad
Z_j^*=B_j^*+O(\Lambda/\sqrt n),\\[0pt]
&B_j'=(2y-u)B_j+O(\Lambda/\sqrt n).
\end{aligned}\qquad (5)
```

Finally, for every pair with $`\sigma_s=-1`$ and $`\sigma_t=1`$ avoiding $j$, average the smaller bracket over the deleted row,

```math
\mathbb E_i B_j^*(i,s,t)=-B_j+O\!\left(\Lambda(e_s+e_t+1/\sqrt n)\right). \qquad (6)
```

The sign in (6) is essential. The estimate is absolute and requires no division by a permanent.

## Norm bounds

We use two known inequalities. For a square matrix the modulus of its normalized permanent is at most the product of its column root mean squares, also the product of its row root mean squares by transposition. See [Carlen, Lieb and Loss, Theorem 1.1](https://arxiv.org/abs/math/0508096v1) or the [elementary proof](../ge-surplus/proof.md). If $`c_b`$ is the mean square of column $b$ and $`\tau_{bc}`$ the correlation of two columns normalized in mean square without centering, then for any disjoint column pairs and normalized permanent $P$,

```math
2\log |P|\le\sum_b(c_b-1)+O(1)-\tfrac12\sum_{\rm pairs}(1-\tau_{bc}^2).
```

Use this only when $`P\ne0`$. This is [the pair inequality (9)](../ge-surplus-flexible/permanents.md) from [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7). Indeed after column normalization the squared norm for a pair on independently chosen rows is $`(1+\tau_{bc}^2)/2`$. Requiring distinct rows costs at most the dimension divided by one less than the dimension per pair. The product of block norms bounds the permanent by [subset convolution](../ge-surplus-range/rate.md).

Write $`r_p=p/l`$, $`\delta_p=h/p`$ and $`R=r_p-r_p^{3/2}w/\sqrt p`$. For either size $`w=u+O(\Lambda/\sqrt n)`$. The sum of squares in a row before slot deletions is exactly

```math
\sum_c H_{ic}^2+h V_i^2
=l-pr_p(x_i-\delta_p)^2+r_p^2 w^2(1+x_i)^2. \qquad (7)
```

Expand the squares or use [parent (14)](../ge-surplus-transition/maps.md). The row bound after bounded deletions gives $`\exp(O(1+W^2))\le\Lambda`$, including all minors with bounded additional deletions. If a bracket is at least $`n^{-4}`$ in modulus at any parameter, then summing (7) and applying the column bound gives

```math
S=\mathbb E_i(x_i-\delta_p)^2=O(\log n/n),\quad
\mathbb E_i(1-x_i)^2=O(\log n/n),\quad A=\mathbb E_i b_i^2=O(\log n/n)
```

throughout the interval. Here the logarithm of the squared modulus is bounded above by $`\sum_b(c_b-1)\le O(1+W^2)-pr_p S`$. The first two quantities are parameter independent. The last estimate follows from $`b_i=r_p(x_i-\delta_p)-r_p^{3/2}w(1+x_i)/\sqrt p`$.

## Gaussian average

For (4) we may assume such a large value exists for the chosen bracket, since otherwise its integral is negligible. Put $`Y_c=\mathbb E_i b_i z_{ic}`$, $`\bar b=\mathbb E_i b_i`$, $`v=\sqrt{pr_p}\,\mathbb E_i(x_i-\delta_p)`$. The mean squares are $`1+A-2Y_c`$ on the hole slots and $`1+A+2\bar b`$ on the others. All differ from one by $`O(\sqrt{\log n/n})`$. In the column bound expand the logarithms through second order. Restoring the bounded number of deleted slots changes the sum by $`o(1)`$. Cubic errors and terms involving $A$ in the squares total $`O(l A^{3/2})=o(1)`$. Equation (7) gives the linear terms since $`r_p^2\mathbb E_i(1+x_i)^2=1+O(\sqrt S)`$. Hence

```math
\log|P|\le \frac{w^2-pr_p S}2-\sum_c Y_c^2-h\bar b^2+o(1).
```

Here $`\mathbb E_cY_c=\bar b+O(\log n/n)`$ by Cauchy–Schwarz applied to $`b_i(x_i-1)`$. The two subtractions therefore cost at least $`l\bar b^2-o(1)`$. Since $`\sqrt l\,\bar b=v-w+O(W\sqrt S)`$, $`|v|=O(\sqrt{\log n})`$ and $`pr_p S\ge v^2`$, this gives

```math
|P|\le \exp\left(\frac{u^2-v^2}2-(v-u)^2+o(1)\right).
```

All errors are uniform, including when $`P=0`$ by the exponential form. Multiplying by $`\rho(u)`$ gives at most $`(1+o(1))\exp(-2(u-3v/2)^2/3)/\sqrt{6\pi}`$. Integrating on the whole line gives the bound (4).

## Few disagreements

Take the single large value in the hypothesis of (5). At that value the pair bound implies $`\sum_{\rm pairs}(1-\tau_{bc}^2)=O(\log n)`$ for any disjoint pairs. Pair a uniform selection of at least half the surviving holes with distinct copies of $V$, possible since $`h/p\to1`$. Taking expectations gives $`\sum_c(1-\tau_{cV}^2)=O(\log n)`$ over surviving holes.

For the mean square norm, the distance from $`z_c`$ to $`H_c`$ and from $`\mathbf1`$ to $V$ is $`\sqrt A`$ each. Normalizing either of the latter columns increases that bound to at most $`2\sqrt A`$. Choosing the better sign between the normalized columns gives squared distance $`2(1-|\tau_{cV}|)`$. The squared distance between $`z_c`$ and its better constant sign is four times the minority fraction. By the triangle inequality and squaring, that fraction is $`O(A+1-\tau_{cV}^2)`$. Thus the minority fractions sum to $`O(\log n)`$. Restoring a bounded number of holes costs $`O(1)`$ in this sum. Restoring one row also costs $`O(1)`$ since the old signs are still available. The original bias estimate for $`\mathbb E_i(1-x_i)^2`$ persists because restoring the holes changes each old bias by $`O(1/n)`$ and one extra row costs $`O(1/n)`$ in the mean square.

Fix the original majority signs, breaking ties arbitrarily. Write $`x_\sigma=1-2k/n`$. Then $`\mathbb E_i|x_i-x_\sigma|\le 2\sum_c e_c/n=O(\log n/n)`$ and hence $`k=O(\sqrt{n\log n})`$. On all smaller arrays use the same signs on surviving holes. The sum of disagreement fractions remains $`O(\log n)`$ and $`\mathbb E_i |x_i^*-x_\sigma|=O(\log n/n)`$ too. In particular both sizes have $`\mathbb E_i |b_i|\le\Lambda/\sqrt n`$.

## Variation in the endpoint

Replacing $`H_c`$ by $`\sigma_c V`$ in any bracket considered here costs at most $`O(\Lambda(e_c+1/\sqrt n))`$ by expansion in that slot and the minor bound. Indeed the mean absolute column difference is at most $`2e_c+2\mathbb E_i|b_i|`$ on the large board and deleting one row increases the disagreement bound by at most a factor two. Thus $`B_c=\sigma_c D+O(\Lambda(e_c+1/\sqrt n))`$ on either size with its own brackets. Averaging the signs gives $`1+O(\Lambda/\sqrt n)`$, as does $`(h-1)/p`$. Equation (3) and $`2R=1+O(\Lambda/\sqrt n)`$ prove the two estimates for $`Z_j`$.

For the derivative work on the large board. Put $`b_0=r(1+x_\sigma)-1`$ and $`\lambda=-r'/r`$. In particular

```math
\mathbb E_i|b_i-b_0|=O(\log n/n),\quad
b_0=\frac{y-u}{\sqrt{2n}}+O(\Lambda/n),\quad
\lambda=\frac1{\sqrt{2n}}+O(\Lambda/n).
```

Let $`B_{jc}`$ be $`B_j`$ with $`H_c`$ replaced by $V$, for $`c\ne j`$. At a negative majority hole $`H_c=-V`$ on all agreeing rows. At a positive one $`V_i/H_{ic}=(1+b_i)/(1-b_i)`$ on agreeing rows whenever the denominator is nonzero. Avoid division by comparing the columns directly with the scalar $`\alpha=(1+b_0)/(1-b_0)`$, whose denominator stays away from zero. Then

```math
B_{jc}=
\begin{cases}
-B_j+O(\Lambda e_c)&\sigma_c=-1,\\[0pt]
(1+2b_0) B_j+O(\Lambda(e_c+1/n))&\sigma_c=1 .
\end{cases}
```

Indeed on positive agreeing rows $`|V_i-\alpha H_{ic}|=(1+\alpha)|b_i-b_0|`$ and $`\alpha=1+2b_0+O(\Lambda/n)`$. All entries are bounded on the exceptional rows. As $`V'=-\lambda V`$ and $`H_c'=\lambda V`$, the exact derivative is

```math
B_j'=\lambda\left(\sum_{c\ne j} B_{jc}-(d-1)B_j\right)
=\lambda(n-d-2k+2n b_0)B_j+O(\Lambda/\sqrt n).
```

Omitting $j$ and replacing $`(n-k)b_0`$ by $`n b_0`$ cost $`O(\Lambda)`$ before multiplication by $`\lambda`$. This gives (5).

## Deleting two opposite holes

In $`B_j`$ replace $`H_s,H_t`$ by $`-V,V`$ respectively. The previous estimates cost $`O(\Lambda(e_s+e_t+1/\sqrt n))`$ in total. Expand one of these repeated slots over its assigned row $i$, replacing its value $`V_i`$ by one at mean cost $`O(\Lambda/\sqrt n)`$. The result is the negative mean of brackets with $d$ copies of $V$ and all holes except $`j,s,t`$ on the remaining $`m-3`$ rows. These are exactly the slot counts of $`B_j^*(i,s,t)`$.

Only the row centers differ. A row with $q$ allowed holes and exactly one allowed among $`s,t`$ has centers $`2rq/n`$ and $`2r(q-1)/(n-1)`$. Their difference has modulus $`2r(n-q)/(n(n-1))`$. On other rows the difference is $`O(1/n)`$, and their fraction is at most $`e_s+e_t`$. Thus on the retained rows

```math
\sum_{b\ne i}|V_b^*-V_b|
=O(\Lambda/\sqrt n+e_s+e_t).
```

Change centers one row at a time. Expansion in the changed row costs at most $`\Lambda`$ times its absolute change, since every entry changes by that amount in modulus. Every mixed minor still has the row bound from (7). A row with old centers omits only boundedly many slots from the large array and one with new centers omits only boundedly many from the smaller array. This proves (6), including when an individual deleted row was exceptional.
