# Sharp comparison on maps up to the critical window

In the [same coefficient model](boundary.md) let $`T_{\rm map}`$ be the minimum mass if the identity is required only on maps. Empty rows and within-row pairs then vanish. Define $`r_0=n/m`$, $`\delta=d/n`$ and

```math
C=n\binom m2 I(d,n-1),\qquad
F'=\Pr[\mathrm{Bin}(m-1,1/2)\le n-1].
```

**Claim.** For $`\sqrt{n\log n}\le d\le n+O(\sqrt n)`$,

```math
T_{\rm map}\sim C,\qquad
(1-o(1))C\le T_F\le (1+r_0/2+o(1)) C . \qquad (12)
```

The lower witness can also preserve every tight projection for $`d\le n/300`$ in this range. The [earlier flexible construction](../ge-surplus-flexible/flexible.md) gives the same map asymptotic with tight projections for $`d\to\infty`$ below this range. No sharp full-cube constant is claimed. The lower bound covers plain identities on the full cube too.

## Paying only for compatible products

Use the [excess expansion](boundary.md). A same-hole pair precludes that hole from the prescribed empty set. A within-row pair precludes both its holes. Therefore

```math
T_{\rm map}\le C,\qquad
T_F\le mI(d,n)+C+m\binom n2 I(d,n-2),
\qquad \beta C=F'/r_0 . \qquad (13)
```

The equality follows from (3) with one fewer hole at the same surplus. For fixed $`j=0,1,2`$ the probabilities $`\Pr[\mathrm{Bin}(m-j,1/2)\le n-j]`$ differ by $`O(n^{-1/2})`$ by adding at most two trials and bounding the largest atom. They stay bounded below by a positive constant in this range by the central limit theorem. Thus $`I(d,n-2)/I(d,n-1)\sim(m-1)/(2(n-1))`$ by (3). Also $`I(d,n)/I(d,n-1)\le2`$ directly. This proves the upper claims.

## Averaging the endpoint

Take $`W=\sqrt{\log\log n}`$ and $u$ from the centered normal of variance three conditioned on $`|u|\le W`$. Use the **single** measure obtained by averaging $`P_r`$ from (2) over

```math
r=r_0-r_0^{3/2}u/\sqrt n .
```

Here $`0\lt r\lt1`$ for large $n$. We show its mass is $`F'+o(1)`$ and its peak is at most $`r_0+o(1)`$ in units of $`\beta`$. By (13) the objective is then at least $`(1-o(1))C`$.

For the mass pass to any subsequence on which $`(n-d)/\sqrt{2n}`$ has a limit $a$ in $`\mathbb R\cup\{+\infty\}`$. When $`a=+\infty`$, both $`F'`$ and the mass at each fixed $u$ tend to one by concentration since the latter binomial has mean $`d+\sqrt{nr_0}\,u`$ and variance $`O(n)`$. Otherwise $`m\sim2n`$ and at fixed $u$ the variance is asymptotic to $`n/2`$. The central limit theorem gives $`F'\to\Phi(a)`$ and mass at $u$ tending to $`\Phi(2a-u)`$, where $`\Phi`$ is the standard normal distribution function. By bounded convergence under the original normal law with the truncation indicator, the average mass tends to $`\Phi(a)`$ too. Indeed the sum of independent normals of variance one and three has standard deviation two. This proves the mass comparison by subsequences.

For $`d\le n/300`$ one can average the repaired $`L_{1-r}`$ from [equation (8)](tight.md) instead. Indeed $`0\le1-r\le1.01d/n`$ eventually uniformly in the truncated range, since $`W\sqrt n/d\to0`$. Its mass is exactly one, $`F'\to1`$, and (7) changes the normalized peak by $`o(1)`$. The marginal constraints survive averaging.

## Uniform peak estimate

Keep the notation of (4)–(5) for one arbitrary collision box. There are $`N=m-2`$ outside rows with signs $`z_{i\ell}`$ and biases $`x_i=\mathbb E_\ell z_{i\ell}`$. Write

```math
V_i=r(1+x_i)=1+b_i,\quad H_{i\ell}=z_{i\ell}-b_i,\quad
S=\mathbb E_i(x_i-\delta)^2,\qquad
y=\sqrt{nr_0}\,\mathbb E_i(x_i-\delta).
```

The $m$ slots before deletion are all $n$ holes and $d$ copies of $V$. Completing squares in (5), valid here even if $`d\gt n`$, gives

```math
\sum_\ell H_{i\ell}^2+d V_i^2
=m-nr_0(x_i-\delta)^2+r_0^2u^2(1+x_i)^2. \qquad (14)
```

Hence every normalized permanent in (4) and every minor deleting one more row and slot together is bounded by $`\exp(O(1+W^2))`$, a fixed power of $`\log n`$, by the row inequality. These are uniform bounds even before assuming any alignment.

If the moduli of all $`B_\ell`$ and $D$ are below $`n^{-1/4}`$ throughout the truncated interval, (4) suffices. Otherwise fix one larger permanent at one parameter. The following consequences concern the original box and therefore hold for the whole interval,

```math
S=O(\log n/n),\qquad
\bar p=\mathbb E_\ell\Pr_i[z_{i\ell}\ne\sigma_\ell]
=O(\log n/d+\sqrt{\log n/n}) \qquad (15)
```

where $`\sigma_\ell`$ is a majority sign in that column. Indeed, if $`c_j`$ is the mean square of slot $j$ in this matrix, summing (14) and taking out the two deleted slots yields

```math
-\tfrac12\log n\le 2\log|\mathrm{per}/N!|
\le \sum_j(c_j-1)\le 2+4W^2-nr_0 S .
```

This proves the first estimate. By [the pair inequality (9)](../ge-surplus-flexible/permanents.md), the sum of $`1-|\rho|^2`$ for normalized correlations of any disjoint slot pairs is $`O(\log n)`$. Pair a uniform selection of at least $`d/3`$ surviving hole columns with distinct $V$ slots, possible for large $n$. This bounds the mean penalty over the surviving holes by $`O(\log n/d)`$. By (15)'s first estimate the root mean square of $`b_i`$ is $`O(\sqrt{\log n/n})`$. Both $V$ and each $`H_\ell`$ are within that distance of one and $`z_\ell`$ respectively, and normalization at most doubles it. Thus $`|\rho|`$ differs from $`|\mathbb E_i z_{i\ell}|`$ by $`O(\sqrt{\log n/n})`$. This gives the second estimate after restoring at most one missing hole.

### Cancellation in the unpinned terms

The permanents $`B_\ell`$ and $D$ differ by replacing one $`H_\ell`$ with $V$. Expanding in that slot gives

```math
|B_\ell-\sigma_\ell D|
\le e^{O(1+W^2)}\mathbb E_i|V_i-\sigma_\ell H_{i\ell}|
\le 2e^{O(1+W^2)}
 \left(\Pr_i[z_{i\ell}\ne\sigma_\ell]+\mathbb E_i|b_i|\right).
```

The average tends to zero, since both errors in (15) decay faster than any inverse power of $`\log n`$ in this range. Also $`|\mathbb E_\ell\sigma_\ell-\delta|\le2\bar p+\sqrt S`$. Thus $`\overline B=(t/n)D+o(1)`$ uniformly. This cancellation matters at positive linear surplus.

### Keeping the variance loss in the column inequality

Put $`A=\mathbb E_i b_i^2`$ and $`Y_\ell=\mathbb E_i b_i z_{i\ell}`$. The mean squares are $`1+A-2Y_\ell`$ on holes and $`1+A+2\mathbb E_i b_i`$ on repeated slots. All deviations from one are $`O(\sqrt{\log n/n})`$ uniformly. Expanding the column logarithms, now including the quadratic terms from **both** kinds of slots, gives

```math
\log|B_j|
\le \tfrac12(u^2-nr_0 S)
    -n\mathbb E_\ell Y_\ell^2-d(\mathbb E_i b_i)^2+o(1). \qquad (16)
```

To see this, restoring the two deleted terms in the log sum costs $`o(1)`$. The linear part of half the log sum follows from (14) since $`r_0^2\mathbb E_i(1+x_i)^2=1+O(\sqrt S)`$. In the squares all terms containing $A$ cost $`O(m A^{3/2})=o(1)`$ in total, as do the cubic remainders. The estimate holds with the zero case interpreted by continuity.

Cauchy–Schwarz gives $`|\mathbb E_\ell\sigma_\ell Y_\ell-\mathbb E_i b_i|\le2\sqrt{A\bar p}`$. Therefore $`n\mathbb E_\ell Y_\ell^2\ge n(\mathbb E_i b_i)^2-o(1)`$ since $`n A\sqrt{\bar p}=o(1)`$. Direct substitution gives $`\sqrt m\,\mathbb E_i b_i=y-u+O(W\sqrt S)`$. As $`|y|=O(\sqrt{\log n})`$ the error after squaring still tends to zero. Using $`nr_0 S\ge y^2`$ in (16),

```math
|B_j|\le\exp\left(\frac{u^2-y^2}2-(y-u)^2+o(1)\right).
```

The estimate is uniform. Under the unconditioned variance-three normal the expectation of the displayed exponential without the error is exactly $`1/2`$ for every $y$, by [completing the square](../ge-surplus-flexible/flexible.md) as in (8) there. Truncation costs at most $`1+o(1)`$ as a multiplicative upper bound. Thus the average of $`2r|B_j|`$ is at most $`r_0+o(1)`$. Combining the cancellation with (4) proves (12).

## The midpoint

At $`m=2n`$, $`F'=1/2`$ by symmetry, so $`C=1/\beta`$. By Stirling's formula for the central coefficient $`\binom{2n-2}{n-1}`$, the conclusion here is

```math
T_{\rm map}\sim\sqrt\pi\,n^{5/2},\qquad
(1-o(1))\sqrt\pi\,n^{5/2}\le T_F
   \le(5/4+o(1))\sqrt\pi\,n^{5/2}.
```

This sharpening uses the unpinned cancellation. A bound on each boundary term separately, as in (1), suffices for the order but loses the leading map constant.
