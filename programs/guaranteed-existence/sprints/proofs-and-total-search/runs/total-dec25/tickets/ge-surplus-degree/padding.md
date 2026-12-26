# Where the matching functional stops working

[Literal response (5)](width.md) · [Factorial correction](Padding.lean) · [Exact mask and moment checks](padding.py)

**Receiving verdict.** The square permanent estimate transfers to the **maximum** rectangular response at given density. For $`m=2n`$ the resulting lower bound beats every polynomial below degree $`n^2/2`$ by $`\omega(n\log n)`$, but is at most $`O(\sqrt n)`$ already at $`\lfloor n^2/2\rfloor`$. This locates the reach of **one functional**. The [cyclic upper](windows.md) still needs degree $`n^2+3n`$, leaving a gap for the true threshold. Density does not determine a particular mask's response.

The prediction recorded before reading [the square-mask report at the assigned revision](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md) was that the maximum has the same exponential rate as the fixed-density average, with a transition at one quarter of the off-row cells. The padding suggestion and the factorial design of [the width test](width.md) at `630d0afc5f1a1e5fd9e7af1756c500c24d6f0719` were already known. In the report's section on sparse masks, the entropy calculation gives a product bound, then a linear loss in the number of omitted cells. We retain the product because a constant fraction of cells can be missing here. Only this counting step transfers. The circuit, oracle and separator premises play no role in the present model.

## Count real columns and dummy columns separately

Put $`r=m-1\ge n`$, $`s=D-n`$ and $`\alpha=s/(rn)`$, taking $`2n\le D\le mn`$. Write $`M(r,n,s)`$ for the largest number of injections of $n$ labeled holes to $r$ rows using an allowed set of $s$ cells. Adding cells never decreases the count. By (5), this maximum is **exactly** the peak absolute value over legal columns of degree at most $D$. All-negative extra literals realize any allowed set, and arbitrary mixtures of signs cannot give more. The design's best ratio is

```math
Q_D=\frac{n!}{M(r,n,s)}\le T_D(m,n). \qquad (17)
```

Here is a finite sandwich. Let $`b=\lfloor s/n\rfloor`$ and $`v=s-nb`$. Extend $`\phi(j)=\log(j!)/j`$ for positive integers by linear interpolation. All logarithms are natural. Then

```math
\frac{b^{n-v}(b+1)^v}{r^n}
\ \le\ \frac{M(r,n,s)}{(r)_{\underline n}}
\ \le\ \exp\!\left(n\big(\phi(s/n)-\phi(r)\big)\right). \qquad (18)
```

For the lower side choose independent uniform sets of neighbors in the holes, of sizes $`b+1`$ in $v$ holes and $b$ otherwise. Each fixed injection survives with the probability on the left. This average is achievable or exceeded by some mask of exactly $s$ cells.

For the upper side, adjoin $`r-n`$ labeled columns allowing all rows. The square permanent is the injection count times $`(r-n)!`$ because the remaining rows can be assigned bijectively to the dummy columns in exactly that many ways. This is the binary case of [Sra, Theorem 5.1, page 10, version 1](https://hexagonmath.org/pdf/2610.00731v1#page=10), transposed. The padding and factor already occur there. We give the short argument using the classical binary theorem alone.

Write $`b_j`$ for each real column's count. Empty columns give zero. Otherwise the [Brégman bound via Radhakrishnan's entropy proof](https://doi.org/10.1006/jcta.1996.2727) gives the square log count at most

```math
\sum_{j=1}^n\phi(b_j)+(r-n)\phi(r).
```

Indeed expose a uniform allowed permutation in an independent uniform column order. For a column of size $d$ the conditional entropy of its row is bounded by the mean log number of available neighbors. For a fixed permutation, the rank among the $d$ owners of these rows is uniform, giving log average $`\phi(d)`$. Sum by the chain rule, as in [Engbers, slides 28–36](https://www.mssc.mu.edu/~john/Research/EntropyOral.pdf#page=28). Subtract $`\log((r-n)!)`$ for the extension count, and $`\log((r)_{\underline n})`$ to get the log fraction. Together they subtract $`r\phi(r)`$.

The interpolated $`\phi`$ is increasing and concave. For $`\Delta_j=\phi(j+1)-\phi(j)`$ we have

```math
(j+1)\Delta_j=\log(j+1)-\phi(j)\ge\log 2,\qquad
(j+2)\Delta_{j+1}=j\Delta_j+\log(1+1/(j+1)).
```

The inequality uses the arithmetic mean of $`1,\ldots,j`$. Since $`\log(1+1/(j+1))\le 2\Delta_j`$, the increments decrease. Averaging over the real column counts gives the right side of (18).

**Control without the correction.** For $`s=n`$ an allowed injection by itself yields peak one. Treating its padded count as a response instead gives $`(r-n)!`$. For $`r=5,n=3`$ this would halve the degree-six ratio from six to three. At $`r=2n-1`$ it shrinks the degree-$`2n`$ ratio from $`n!`$ to $n$, losing even the superpolynomial conclusion. As an upper bound on the response it is valid but loose. Normalizing the padded count by $`r!`$ already includes the correction if the comparison is to the fraction among $`(r)_{\underline n}`$ real injections.

## Fixed-density masks, including fluctuations

A uniform mask of exactly $s$ cells has correlated entries. Let $X$ count its injections and let $`p_l=(s)_{\underline l}/(rn)_{\underline l}`$ for $`l\le s`$, zero for $`l\gt s`$. Then

```math
\mathbb E X=(r)_{\underline n}p_n,\qquad
\frac{\mathbb E X^2}{(\mathbb E X)^2}
=\mathbb E\frac{p_{2n-T}}{p_n^2}, \qquad (19)
```

where $T$ counts coincidences between two independent uniform injections into the complete rectangle. The union of their required cells has size $`2n-T`$. Assume $`\alpha`$ stays bounded below by a positive constant and $`r\ge n`$ as $n$ grows. With $`\theta=1/\alpha-1`$, expanding the logarithms in the falling factorials uniformly for $`l\le 2n`$ gives

```math
p_l=\alpha^l\exp\left(-\frac{\theta\,l(l-1)}{2rn}+O(1/n)\right).
```

Indeed the sum of squared relative decrements is $`O(n^3/(rn)^2)`$. In particular at $`r/n\to\rho`$ finite and $`\alpha\to a\gt0`$, the ratio to the independent-cell mean $`(r)_{\underline n}\alpha^n`$ tends to $`\exp(-(1/a-1)/(2\rho))`$.

In fact $`X/\mathbb E X`$ tends to one in mean square. For every fixed $`u\ge1`$ the specified coincidences on any $i$ holes have probability $`1/(r)_{\underline i}`$, so

```math
\mathbb E u^T
 =\sum_{i=0}^n\frac{(n)_{\underline i}}{(r)_{\underline i}}\frac{(u-1)^i}{i!}
 =\exp\big((u-1)n/r\big)+o(1).
```

This holds uniformly for bounded $u$ by domination by the exponential series and comparison at each fixed $i$. The ratio inside (19) is $`\alpha^{-T}\exp(-\theta n/r+O((T+1)/n))`$. The remainder in its expectation is $`o(1)`$ by the same moment bound at $`u=2/\alpha`$. Taking $`u=1/\alpha`$ cancels the main exponential. Thus (19) tends to one. The lower bound on the **maximum** only requires an average. This calculation also gives the rate for a typical fixed-size mask.

Arbitrary individual masks can behave differently even with identical column counts. At $`r=5,n=3`$ the profile $`(2,2,2)`$ yields $`0,2,4,6`$ as possible counts. More generally, confining every column to the same $`b\lt n`$ rows gives zero, while independent choices of $b$ rows have positive mean.

## The boundary for this proof method

At $`\alpha`$ bounded away from zero, the left side of (18) is $`\alpha^n\exp(O(n/r^2))`$ by Taylor expansion of $`\log`$ at the mean column size, since rounding has zero total first-order error. Stirling's formula and the same interpolation give

```math
n\big(\phi(\alpha r)-\phi(r)\big)
 = n\log\alpha+\frac{n}{2r}(1/\alpha-1)\log r+O(1).
```

Thus at fixed positive density $`\log M=\log((r)_{\underline n})+n\log\alpha+O(\log n)`$, since $`r\ge n`$. In the case $`m=2n`$, substitute $`r=2n-1`$ and $`(r)_{\underline n}/n!=\binom{2n-1}n`$ into (17). For positive constants $`c,C`$ depending at most on the density lower bound,

```math
c\,n^{1/2-(1/\alpha-1)/4}(4\alpha)^{-n}
\ \le\ Q_D\ \le\space
C\,\sqrt n\,(4\alpha)^{-n}. \qquad (20)
```

In particular the loss per omitted cell used for near-full masks in the square report would miss the $`\log\alpha`$ dependence at constant density. Here $`s=D-n`$, so the source width also enters the threshold.

* For $`D\le n^2/2-\omega(n\log n)`$ the ratio grows faster than every polynomial whenever the degree is feasible. For densities below the range of (20), use monotonicity in $D$ and a fixed smaller-than-critical density, for example $`1/8`$.
* With $`D=\lfloor n^2/2-u n\log n\rfloor`$ and fixed real $u$, the factor $`(4\alpha)^{-n}`$ is $`\Theta(n^{2u})`$. Thus (20) puts $`Q_D`$ between constant multiples of $`n^{2u-1/4}`$ and $`n^{2u+1/2}`$. In particular $`u=0`$ gives at most $`O(\sqrt n)`$, already below the unrestricted benchmark. For larger $D$ monotonicity preserves that ceiling. At fixed $`\alpha\gt1/4`$ bounded away from $`1/4`$ the ratio even tends to zero.
* Consequently polynomial mass requires degree at least $`n^2/2-O(n\log n)`$, with the implied constant depending on the polynomial. Closing the remaining interval to (12) needs a different lower test or a cheaper construction. The normalization of this fixed functional has no further freedom because the extremizing responses are legal columns.
