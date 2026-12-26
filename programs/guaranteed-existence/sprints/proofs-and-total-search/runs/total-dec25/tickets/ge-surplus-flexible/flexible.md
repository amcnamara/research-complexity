# A one-hot witness beyond square-root surplus

Take $`m=n+d`$ pigeons on $n$ holes, $`N=m-2`$, $`t=d-1`$ and

```math
\beta=\frac{\binom Nt}{n^2 2^N},\qquad
I(d,k)=\int_0^1 q^{d-1}(2-q)^k\,dq,\qquad
U=\left(m+n\binom m2+m\binom n2\right)I(d,n).
```

**Claim.** Suppose $`d\to\infty`$ and $`d^2\le(3-\epsilon)n\log n`$ with fixed $`0\lt\epsilon\lt3`$. Use natural logarithms. There exists a signed measure of mass one on maps from the pigeons to the holes with the following properties.

1. Its marginal on **every** choice of $`n+1`$ rows is the normalized [tight witness](../ge-surplus/proof.md) of Potechin and Zhang.
2. The largest absolute mass of a violation with arbitrary literal refinements is at most $`(1+o(1))\beta`$.

This peak is asymptotically minimal even among **all** mass-one measures on maps with signs allowed and no prescribed projections. For real coefficient mass with and without functionality on the full cube we get

```math
(1-o(1))\beta^{-1}\le T_F\le (3/2+o(1))\beta^{-1},
\qquad T\ge T_F,\qquad U\sim4\beta^{-1}. \qquad (1)
```

For example $`d=\lfloor\sqrt{n\log n}\rfloor`$ is inside this range. At this surplus, fixing **every** single-row deletion to the preceding centered measure costs a divergent factor by [the complementary boxes](../ge-surplus-range/range.md). Retaining just the tight projections removes that obstruction. The constant $`3`$ in the hypothesis is a sufficient range from an error estimate.

## Cost comparison

Use [Potechin–Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 13, Proposition 12 and §4 question 1, with the variants in [Tripodo, Hexagon v1](https://hexagonmath.org/pdf/2611.01187v1), Definition 1 and Corollary 6. On any $mn$ bits one can return any violated clause. The violations are $m$ empty rows, $`n\binom m2`$ pairs in one hole, and, with functionality, $`m\binom n2`$ pairs in one row. A column multiplies any one violation by any conjunction of literals of either polarity. Charge the sum of absolute real coefficients of a pointwise identity equal to one on every board. Boolean and twin relations are free on evaluation. No extra variables, degree cap, search procedure or approximation enter. A mass-one measure of peak $b$ pairs every such identity to one, giving cost at least $`1/b`$, also for integers.

For the upper estimates use the [excess certificate](../ge-surplus-range/range.md) of Tripodo, Proposition 14. Empty rows plus marks after the first in each hole minus marks after the first in each row count $d$ plus the number of empty holes. Specify the first and later mark and exclude all earlier marks. Multiply each term by the reciprocal, expanded with coefficient $`(-1)^k/(d\binom{d+k}k)`$ on each prescribed set of $k$ empty holes. One can discard immediately every set containing a required mark. The resulting bound for $`T_F`$ is

```math
mI(d,n)+n\binom m2 I(d,n-1)+m\binom n2 I(d,n-2).
```

On maps the middle term **alone** pays for an identity, so it bounds the reciprocal peak for any measure on maps. By the binomial tail evaluation in [equation (6)](../ge-surplus-range/range.md), the middle term times $`\beta`$ equals

```math
\frac mn\,2^{1-m}\sum_{k=0}^{n-1}\binom{m-1}k=1+o(1).
```

Indeed $`d=o(n)`$ and the tail discarded is exponentially small. The same evaluation gives $`I(d,n-r)/I(d,n)\sim2^{-r}`$ for fixed $r$, proving the comparisons once the lower witness is established. The earlier matching-domain lower bound of Tripodo, Lemma 15, is $`mI(d,n)`$, smaller by order $`n^2`$ here.

The full identity has at most $`R2^n`$ terms before merging, $`R=U/I(d,n)`$, degree at most $mn$, maximum magnitude $`1/d`$ and $`O(m)`$ coefficient bits per term. With dense masks one can enumerate it in $`O(R2^n mn)`$ bit operations including polynomial preprocessing of the denominators. Merging cannot increase mass. The denominators divide $`m!`$ by the factorial formula, so $`O(m\log m)`$ bits per merged coefficient suffice. This rational construction uses the within-row sources. For plain axioms one can still ignore all but $`n+1`$ rows and use the $`2^{5(n+1)}`$ upper bound of Potechin and Zhang, Theorem 2. Neither the plain upper gap nor the leading constant on the full functional cube is settled here.

## Changing high centered moments

For a homogeneous polynomial in a row test $f$ on the $n$ holes, use its symmetric multilinear form. A product of linear forms acts by assigning them uniformly without replacement to the rows and averaging the product. In particular a polynomial of degree $m$ defines a signed measure on maps by testing with singleton indicators on each row. Its total mass is its value on the constant one. Write

```math
v=\frac1n\sum_\ell f(\ell),\qquad h_\ell=f(\ell)-v,\qquad
P_0=\sum_{r=0}^n\frac{\binom mr}{\binom nr} e_r(h)v^{m-r},
```

where $`e_r`$ is elementary symmetric. This is precisely the diagonal polynomial of [the centered extension (2)](../ge-surplus-range/range.md). It selects at most $n$ centered rows and injects them uniformly. Constant-one tests delete rows, so it has mass one and the required tight projections.

Put $`\lambda=d/\sqrt n`$. For auxiliary hole $a$, $`s=2,3`$ and real $u$ define

```math
H_\ell(u)=h_\ell+u h_a/\sqrt n,\quad
G(u)=\prod_{\ell=1}^n H_\ell(u),\quad
P_{as}(u)=h_a^s v^{d-s} G(u).
```

Every term uses $`n+s`$ centered rows, hence vanishes on every projection to $`n+1`$ rows. Assume $`d\ge4`$ throughout the construction. Combine the even part for $`s=2`$ with the odd part for $`s=3`$,

```math
Q(u)=\frac1{2n}\sum_a\sum_{\eta=\pm1}
\big(P_{a2}(\eta u)+\eta P_{a3}(\eta u)\big).
```

Let $Z$ be a centered normal of variance three conditioned on $`|Z|\le W=\sqrt{\log\log d}`$. Define a single real polynomial, with ordinary oriented integrals even for negative endpoints,

```math
P=P_0-\binom mn \mathbb E_Z\int_0^{\lambda+Z}
                  \lambda e^{-\lambda u} Q(u)\,du. \qquad (2)
```

Averages and integrals here specify deterministic coefficients. The polynomial has no dependence on the collision or its refinements. The effect of the integral will be to move the collision estimate from the unshifted permanent to a weighted endpoint. The two parities let this work with either majority sign in an auxiliary column. The spread of endpoints makes the sharp constant possible.


## Reading a collision from the polynomial

Give zero weight to all other boards. This kills every refinement of an empty row or within-row pair. A remaining column fixes two rows at hole $j$ and has arbitrary allowed sets with indicators $`f_i`$ on the $N$ outside rows. Restrictions on the fixed pair either hold or kill the column. This handles intersections of violations too.

For degree $N$ forms let brackets denote symmetric evaluation on the $N$ tests $`2f_i`$. Thus in the normalized permanent (permanent divided by $`N!`$) the columns $v$ and $`h_\ell`$ have entries

```math
z_{i\ell}=2f_i(\ell)-1,\quad x_i=\frac1n\sum_\ell z_{i\ell},
\quad v_i=1+x_i,\quad h_{i\ell}=z_{i\ell}-x_i.
```

Use $`D=\partial/\partial f(j)`$. On a degree $m$ polynomial $P$ the mass of the column is $`[D^2P]/(m(m-1)2^N)`$, since differentiation inserts the singleton twice. In units of $`\beta`$, a correction $`\binom mn P_{as}`$ therefore contributes $`(n/d)[D^2P_{as}]`$. Let $`G_J`$ omit the factors indexed by $J$ from $G$, using subscripts $j$ and $`j\ell`$ for one and two distinct omissions. Set

```math
B_0=[v^t G_j(0)],\qquad
T_{as}(u)=\frac{\sqrt n}{2}[D^2P_{as}(u)].
```

By [the two surviving levels](../ge-surplus-range/range.md), the centered contribution in these units is

```math
2B_0-\frac1n\sum_\ell[v^tG_\ell(0)]
       +\frac tn[v^{t-1}G(0)]=2B_0+o(1). \qquad (3)
```

For clarity, at most $`n-2`$ selected outside rows allow both collision tests to expand fully under an injection, yielding zero. At $`n-1`$ the omitted hole is uniform and the collision factor is $`(2n\mathbf1_{\text{omitted}=j}-1)/n^2`$. At $n$ only the two means fit. This gives (3) with the two binomial counts in ratio $`t/n`$. The error estimate is proved below.

## Estimates used in the calculation

Put $`L=\sqrt{\log d}`$. For each hole $a$ let $`\sigma_a`$ be a majority sign of its column $`z_{ia}`$, with either choice at ties. Write

```math
p_a=\Pr_i[z_{ia}\ne\sigma_a],\qquad
B_a(u)=[v^t G_j(\sigma_a u)],\qquad
y=\sqrt n\,\mathbb E_i x_i .
```

In $`B_a`$ the subscript $a$ ranges from one to $n$, so $`B_a(0)=B_0`$. We use [the uniform permanent estimates](permanents.md) over $`-W\le u\le\lambda+W`$. They apply to $N$ slots consisting of all but a bounded number of holes with entries

```math
h_\ell+(\eta u h_a+w v)/\sqrt n,\qquad \eta=\pm1,\quad |w|\le1,
```

and $`t+O(1)`$ copies of $v$, allowing a bounded number of those copies to be replaced by $`\pm h_a`$. Here $w$ can be complex. Apply the estimates with bounds of ten on the omissions and replacements. A weighted value means the bracket multiplied by $`e^{-\lambda u}`$.

* If **all** weighted values for this box are at most $`d^{-2}`$ in modulus, every use of a value or first or second $w$ derivative below costs at most $`2d^{-2}`$ after weighting, by Cauchy's estimate.
* Otherwise all weighted values, also on deleting any single row and slot together and normalizing in the smaller dimension, are bounded by $`K=d^{1-\delta}`$ for some fixed $`\delta\gt0`$. Moreover
  $`D_a^*=\mathbb E_i|h_{ia}-\sigma_a v_i|`$ has $`\mathbb E_a D_a^*=O(L^2/d)`$. A single slot exchange $`h_a\leftrightarrow\sigma_a v`$ therefore costs at most $`K D_a^*`$ after weighting by expansion along the slot. The same estimate holds for the first $w$ derivative by Cauchy's estimate.
* In the latter case the oriented endpoint satisfies, uniformly in $a$ and $u$,

```math
e^{-\lambda u}|B_a(u)|
\le \exp\left(\frac{(u-\lambda)^2}2-\frac{(y-\lambda)^2}2
                         -(y-u(1-2p_a))^2+o(1)\right),\qquad
\mathbb E_a p_a=O(L^2/d). \qquad (4)
```

The two small terms in (3) now follow. The average over missing holes is $`1/\sqrt n`$ times the first $w$ derivative at zero of the bracket of $`v^{t-1}\prod_\ell(h_\ell+w v/\sqrt n)`$. Also $`t/n\le\lambda/\sqrt n`$. Since $`\lambda=O(L)`$ and $`1/\sqrt n=\lambda/d`$, both errors vanish even after multiplication by any fixed power of $L$.

## The derivative that moves the endpoint

Write $`A=\mathbf1_{a=j}-1/n`$, $`r=1-\eta u\sqrt n A`$, $`M=h_a^s v^{d-s}`$. In this calculation $G$ and its omissions are at $`\eta u`$. We have $`Dv=1/n`$, $`Dh_a=A`$ and $`DH_\ell=\mathbf1_{\ell=j}-r/n`$. Consequently

```math
\begin{aligned}
T_{as}(\eta u)={}&\frac{\sqrt n}2[(D^2M)G]
+\sqrt n\left[(DM)\left(G_j-\frac rn\sum_\ell G_\ell\right)\right]\\[0pt]
&-\frac r{\sqrt n}\left[M\sum_{\ell\ne j}G_{j\ell}\right]
+\frac{r^2}{2n^{3/2}}\left[M\sum_{\ell\ne k}G_{\ell k}\right].
\end{aligned}\qquad (5)
```

The last sum uses ordered distinct indices. Define

```math
C_{as}=[h_a^s v^{t-s}G_j],\qquad
E_{as}=\frac1{\sqrt n}\left[h_a^s v^{d-s}\sum_{\ell\ne j}G_{j\ell}\right].
```

The weighted difference between (5) and $`\lambda C_{as}-E_{as}`$ is $`O(K(1+L)^4/\sqrt n)`$ **in mean absolute value over** $a$. Here and below take $`K=d^{1-\delta}`$ also in the small case, reducing $`\delta`$ if needed. We give details because summing omissions by absolute values individually would lose the conclusion.

A sum deleting one hole divided by $`\sqrt n`$ is a first $w$ derivative after taking out one $v$ from the prefactor. Deleting an ordered pair divided by $n$ uses two such copies and the second derivative. All these extractions have enough copies once $`d\ge7`$. For $`a\ne j`$, $`r=1+O(L/\sqrt n)`$. The sum of absolute scalar multipliers in $DM$ is $`O(d/n)`$ and in $`D^2M`$ is $`O((d/n)^2)`$ by the product rule. Thus the first term costs $`O(K\lambda^2/\sqrt n)`$, the unpinned part of the second $`O(Kd/n)`$, and the last $`O(K/\sqrt n)`$. The pinned part of the second contributes $`(d-s)C_{as}/\sqrt n`$ plus an error $`O(K/\sqrt n)`$ after weighting from hitting $`h_a`$. Removing $r$ in the third also fits. For $`a=j`$ the derivative multipliers are $`O(1)`$ and $`r=O(1+L\sqrt n)`$, so the weighted cost is $`O(K\sqrt n(1+L)^2)`$ before division by $n$. This proves the average bound.


For each $a$ abbreviate $`\sigma=\sigma_a`$. After multiplying by $`e^{-\lambda u}`$ we can make the two replacements

```math
C_{as}\longmapsto\sigma^s B_a(\eta\sigma u),\qquad
E_{as}\longmapsto\sigma^s B_a'(\eta\sigma u).
```

Indeed replace $s$ copies of $`h_a`$ by $`\sigma v`$ in the first bracket. For the second use the first $w$ derivative of $`[h_a^s v^{t-s}G_j]`$ with $`w v/\sqrt n`$ added to each surviving hole. Replace those same $s$ copies and then one $v$ by $`\sigma h_a`$. Differentiation inserts the remaining $v$ factor in the sum over deletions, leaving exactly the stated derivative with respect to the argument of $`B_a`$. In the large case the weighted error of either exchange averages $`O(KL^2/d)`$. In the small case both sides separately have weighted modulus $`O(d^{-2})`$.

The weight $`1/2`$ for $`s=2`$ and $`\eta/2`$ for $`s=3`$ now gives $`(1+\eta\sigma)/2`$, selecting the desired sign **independently for each** $a$. Hence for $`\mathcal T(u)=(\sqrt n/2)[D^2 Q(u)]`$,

```math
e^{-\lambda u}\mathcal T(u)
=-\frac{d}{du}\left(e^{-\lambda u}\mathbb E_a B_a(u)\right)
   +O\left((1+L)^6 d^{-\delta}\right). \qquad (6)
```

This relation is uniform even when different outside rows favor different signs. Equation (2) contributes $`-2`$ times the integral of the left side in units of $`\beta`$. The interval length is $`O(1+L)`$, so (3) cancels the initial endpoint and the normalized collision mass is

```math
2\mathbb E_{Z,a}\left[e^{-\lambda(\lambda+Z)} B_a(\lambda+Z)\right]+o(1).
\qquad (7)
```

## Evaluating the remaining endpoint

In the small case (7) is $`o(1)`$. Otherwise apply (4) at $`u=\lambda+Z`$. Replacing $`1-2p_a`$ by one inside the last square costs $`o(1)`$ in the averaged bound. Indeed $`e^{-x^2}`$ has bounded derivative and the other exponential factors cost at most $`e^{W^2/2}=L`$, giving error $`O(L^2\mathbb E_a p_a)`$. The uniform $`o(1)`$ in the exponent can be taken outside as a multiplicative $`1+o(1)`$.

Put $`b=y-\lambda`$. For an **unconditioned** centered normal $`Z_0`$ of variance three,

```math
\mathbb E\exp\left(-\tfrac32 b^2+2bZ_0-\tfrac12 Z_0^2\right)
=\frac1{\sqrt{6\pi}}\int_{\mathbb R}e^{-2(z-3b/2)^2/3}\,dz
=\frac12. \qquad (8)
```

This is exactly the exponent from (4) after the replacement. Truncation raises the upper bound by at most the factor $`1/\Pr[|Z_0|\le W]=1+o(1)`$ independent of $b$. Thus (7) has modulus at most $`1+o(1)`$ on **every** box. This proves the claim and (1).

The same argument with a single deterministic endpoint $`Z=0`$ gives peak at most $`(2+o(1))\beta`$. Both versions change only centered orders $`n+2`$ and $`n+3`$. The coefficients depend on the final surplus. No projective consistency for larger marginals is required or claimed.
