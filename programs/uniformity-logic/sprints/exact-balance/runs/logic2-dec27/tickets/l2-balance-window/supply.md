# Which sums are available from the fixed machine?

**Claim.** Use the exponent $`d\ge2`$ of the [universal blank machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#exact-outer-times), its [fixed odd stretch](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md) $L$, and the polynomial and constants

```math
F(t)=(1+L(t^d+2t-1))^2,\quad P=2d,\quad f_0=F(0),\quad g=\gcd_{t\in\mathbb Z}(F(t)-f_0),\quad s_0=1000P\,2^P .
```

The area for index $i$ is $F(i+2)$. Let $S$ consist of those areas where the fixed machine accepts. For each fixed $`s\ge s_0`$ and $`Q(w)=w^2+aw`$ with $`a\in\{0,1,2\}`$, the following are equivalent for **all sufficiently large integers** $X$.

1. $`X=Q(w)+A_1+\cdots+A_s`$ with $`A_i\in S`$ and positive integer $w$.
2. $`X\equiv s f_0+Q(v)\pmod g`$ for some integer $v$.

One can take $`w\asymp\sqrt X`$ and use only inputs with immediate inner acceptance. No assertion about sums **without** the extra quadratic is needed. The forward implication is immediate. Here is a proof of sufficiency by Fourier counting.

## Two lengths of valid inputs

In the [exact framing](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language), use the nine-bit table description with one state, one tape, alphabet size three and zero rows. Use zero deadline bits. The input word of length $m$ is completely free. Hence for every $m$ there is an interval of $`2^m`$ consecutive integers $t=i+2$ giving genuine acceptances at all its points. The endpoints are comparable to $`2^{2m}`$ since the complete index has $2m+21$ bits. The outer clock still performs its full run. Intervals at one length alone leave large gaps.

Set

```math
H=X^{1/(2P)},\qquad Y=\sqrt X=H^P,\qquad \nu=\frac{P+1/4}{2P-1},\qquad u=32P,\qquad \delta=1/100 .
```

Choose two such intervals $I,J$ of lengths comparable to $`H,H^\nu`$, respectively. Take $`2^m`$ just below a sufficiently small fixed multiple of the requested length in each case. The arguments are comparable to $`H^2,H^{2\nu}`$. For all tuples from $`I^{s-u}\times J^u`$ we can ensure $`0\lt Z=\sum F(t_i)\le X/2`$. Indeed the largest contribution is bounded by a constant times the $2P$-th power of the chosen length and $s$ is fixed. Over all tuples the variation of $Z$ is $`O(H^{2P-1}+H^{(2P-1)\nu})=O(X/H)`$ by the derivative bound.

Use $`e(z)=\exp(2\pi i z)`$. Let $`A(\alpha),B(\alpha)`$ be the averages of $`e(\alpha F(t))`$ over $I,J$. Take a nonnegative smooth function $`\phi`$ supported inside $[1/3,2]$ and equal to one on $[2/3,11/10]$. Put $`V(\alpha)=\sum_{w\in\mathbb Z}\phi(w/Y)e(\alpha Q(w))`$. By orthogonality we need positivity of

```math
\int_0^1 A(\alpha)^{s-u}B(\alpha)^u V(\alpha)e(-\alpha X)\,d\alpha . \qquad (1)
```

## Off the main arcs

Keep the arcs $`|\alpha-a'/b|\le H^{-P-3\delta}`$ about reduced rationals of denominator $`b\le H^{2\delta}`$ on the circle. They are disjoint for large $H$ by rational spacing. Outside them approximate $`L^2\alpha`$ by $`a'/q`$ in lowest terms with $`q\le M=\lfloor H^{P-\delta}\rfloor`$ and error at most $1/(qM)$ by Dirichlet's theorem. Here the numerator may change between approximations.

If $`q\gt H^\delta`$, [Weyl's inequality, Lemma 3.7](https://www.math.purdue.edu/~twooley/2023ant/2023antnotes.pdf#page=12) on translating the interval gives

```math
|A|\ll_\epsilon H^\epsilon(q^{-1}+H^{-1}+qH^{-P})^{1/2^{P-1}}\ll H^{-\delta/2^P}
```

on taking $`\epsilon=\delta/2^P`$. The leading coefficient is unchanged by translation. Otherwise $`\alpha=a''/b+\beta`$ for a reduced fraction with $`b\le L^2H^\delta\le H^{2\delta}`$ for large enough $H$, and $`H^{-P-3\delta}\lt|\beta|\le2H^{-P+\delta}`$.

In this second case split $J$ into progressions of step $b$. On each one the rational phase is constant. The absolute derivative of the remaining phase in the progression index is monotone and comparable to

```math
b|\beta|H^{(2P-2)\nu}\ll H^{-1/4+3\delta},
```

since $`\nu\gt1/2`$. In particular it is below $1/2$. The sum on that progression is bounded by a constant times the reciprocal of this derivative scale. Indeed the successive phase increments $`\lambda`$ have the same sign, are monotone and have this same size. Telescope consecutive exponential differences using the factor $`1/(e(\lambda)-1)`$, whose supremum and variation are both bounded by that reciprocal up to constants. Summing over the progressions gives

```math
|B|\ll (|\beta|H^{(2P-1)\nu})^{-1}\ll H^{-1/4+3\delta}.
```

This use of the shorter interval avoids assuming that the phase has small derivative on the larger interval. Since $`(s-u)\delta/2^P\gt 2P`$ and $`u(1/4-3\delta)\gt2P`$, the trivial bound $`|V|\ll Y`$ gives total contribution $o(1/Y)$ off the arcs.

## On the main arcs

Write $`T_R(a',b)=b^{-1}\sum_{z\bmod b}e(a'R(z)/b)`$ for either polynomial $R$. Keep every clean input in its actual interval for now. For $`\alpha=a'/b+\beta`$ on an arc, Poisson summation in the single variable $w$ gives for any fixed integer $`j\ge2`$

```math
V(\alpha)=T_Q(a',b)I(\beta)+O_j(Y(Y/b)^{-j}),\qquad I(\beta)=\int_{\mathbb R}\phi(t/Y)e(\beta Q(t))\,dt .
```

Indeed split into residues modulo $b$. After scaling by $Y$, nonzero Fourier frequencies $n$ give phases $`\beta Q(Yz)-nYz/b`$ on the support of $`\phi`$. The linear frequency dominates since $`b|\beta|Y\le H^{-\delta}`$. Repeated integration by parts bounds each integral by $`O_j(Y(|n|Y/b)^{-j})`$ before the factor $1/b$ and summation over residues. The same argument with frequency zero and the trivial bound give $`|I(\beta)|\ll_j Y(1+X|\beta|)^{-j}`$ since $`Q'`$ is comparable to $Y$ there.

Thus we can integrate each main term over the entire real line in $`\beta`$ with total error $o(1/Y)$, taking $j$ large. Indeed there are $`O(H^{4\delta})`$ arcs and the omitted tails cost $`O_j((Y/X)H^{-(P-3\delta)(j-1)})`$ per arc. Expand the clean averages as a tuple average. For each tuple Fourier inversion after the change of variable $z=Q(t)$ yields

```math
\int_{\mathbb R}I(\beta)e(-\beta(X-Z))\,d\beta=\psi(X-Z),
```

where $`\psi(z)=\phi(Q^{-1}(z)/Y)/Q'(Q^{-1}(z))`$ on the positive branch. On $[X/2,X]$ we have $`\psi\asymp 1/Y`$ and $`\psi'=O(1/(XY))`$ for large $X$. Replace this weight by the common value $W$ at any one tuple. The error per rational is $O(1/(HY))$. The rational averages then factor. Each can be replaced by $`T_F(a',b)`$ with error $`O(b/H^\nu)`$ by periodicity. Since $`6\delta\lt\nu`$, the total error is $o(1/Y)$. Consequently (1) equals

```math
W\sum_{b\le H^{2\delta}}\sum_{a'\bmod b}^{*} T_F(a',b)^s T_Q(a',b)e(-a'X/b)+o(1/Y) . \qquad (2)
```

The star means reduced residues, including the single term for $b=1$. Weyl's inequality applied at length $b$ gives $`|T_F(a',b)|\ll b^{-1/2^P}`$ since the leading denominator after reduction is at least $`b/L^2`$. The sum therefore extends absolutely to all $b$ with tail $o(1)$ uniformly in $X$. By the Chinese remainder theorem the inner sums are multiplicative in $b$. At any prime $`\ell`$, adding the terms for $`1,\ell,\ldots,\ell^r`$ groups all additive characters modulo $`\ell^r`$ by reduced denominator. Orthogonality gives exactly

```math
\ell^{-rs}\#\{(t_1,\ldots,t_s,w)\bmod\ell^r:\sum F(t_i)+Q(w)\equiv X\pmod{\ell^r}\}.
```

Thus the Euler factors are the limits of these normalized counts. The sum over primes of the absolute differences from one has a uniformly small tail by the same summable majorant. It remains to bound each individual factor below by a positive constant independent of the admissible target.

## Small primes and the common divisor

Write $`z(t)=t^d+2t`$ and $`U(t)=(F(t)-f_0)/L=2(1-L)z(t)+Lz(t)^2`$. Then $`U(1)=3(L+2)`$. For even $d$, $`U(-1)=3L-2`$ and the two values have odd gcd dividing eight. For odd $d$, $`U(-1)=3(5L-2)`$ and their odd gcd divides 36. Therefore

```math
L\mid g,\qquad g\mid 9L,\qquad g\mid3L\text{ if }L\not\equiv1\pmod3 .
```

The exact $g$ is computable from $`F(t)-f_0`$ for $`0\le t\le P`$ by the vanishing of the next finite difference, forward and backward.

Fix a prime $`\ell`$. Write $`b_0=v_\ell(L)`$ and initially set $w=v$ from the hypothesis. The desired sum of $U$ values is $`Z_*=(X-Q(w)-sf_0)/L`$, interpreted modulo powers of $`\ell`$ by cancelling the factor $`\ell^{b_0}`$ and inverting the unit. Its valuation is at least $`v_\ell(g/L)`$.

Choose one distinguished argument $`t_*`$ with $`\lambda=v_\ell(U'(t_*))`$ finite. We claim that the sum can be matched modulo $`\ell^{2\lambda+1}`$ while using this argument.

* For $`\ell\gt2P`$ the polynomial $U$ modulo $`\ell`$ has degree $P$ or $d$ and nonzero derivative polynomial. Choose $`t_*`$ with $`\lambda=0`$. The value set has size at least $`\ell/P`$ by the root bound. By Cauchy–Davenport the sum of $s-1$ copies fills the field since $`(s-1)(\ell/P-1)\ge\ell-1`$.
* For $`\ell\le2P`$, use $`U'(0)=4(1-L)`$ or $`U'(1)=2(1+2L)(d+2)`$ to ensure $`\ell^\lambda\le3(d+2)`$. Use one at the prime two. At odd primes use zero when $`L\not\equiv1\pmod\ell`$, and one otherwise, except at three when $`3\mid L-1`$ and $`9\nmid L-1`$, where zero works. If $`9\mid L-1`$, the factor $1+2L$ has valuation one at three. The modulus is at most $`2P(3(d+2))^2\lt s_0`$ for all $`d\ge2`$. One value of $U$ has valuation exactly $`v_\ell(g/L)`$ by definition. Repetitions of it, padded by $U(0)=0$, realize every multiple of that prime power modulo $`\ell^{2\lambda+1}`$, including $`Z_*-U(t_*)`$.

Now fix the other $s-1$ arguments and $w$ only in their chosen classes modulo $`\ell^{b_0+2\lambda+1}`$. Every lift of these $s$ coordinates preserves the normalized congruence through $`\ell^{2\lambda+1}`$. Lift the distinguished argument one digit at a time. At precision $`j\ge2\lambda+1`$, adding a suitable multiple of $`\ell^{j-\lambda}`$ adjusts the next digit by a unit after division by $`\ell^j`$, since the quadratic and higher terms vanish modulo $`\ell^{j+1}`$. The derivative retains valuation $`\lambda`$. Consequently for large $r$ each choice of the other coordinates has at least one completion modulo $`\ell^r`$ for the original sum. The factor is bounded below by $`\ell^{-s(b_0+2\lambda+1)}`$. Only finitely many such individual bounds are needed because of the uniform tail estimate.

This gives a positive lower bound for the product independent of $X$. Since $`W\asymp1/Y`$, (2) is positive for every sufficiently large admissible $X$. This proves the claim with the quadratic variable in the support of the prescribed weight.
