# A list of possible contacts on the first register

The [flag comparison](flag.md#no-dominance-with-more-spare-bits) used one point of the addition maximizing all first-register scores. The following weakens that requirement by allowing sign tests to select a point. The issue is the geometry of one supplied term under a choice of exposure. No algorithm to select witnesses of a hard target is assumed or constructed.

## Statement

Let $L\ge0$ be an integer and $n=t(d+1)$ with $t,d\ge1$. Use

```math
K=[128n(L+1)]^2,\qquad \ell=\lceil\log_2(n(K-1)+1)\rceil,\qquad c=(1,2,\ldots,2^{\ell-1}).
```

On $`C_{n+\ell}`$ and an addition $Q$ in the same coordinates, consider just the integral normals

```math
u_a(X)=-q_X((-a,c)),\qquad a\in\{0,\ldots,K-1\}^n .
```

Suppose $Q$ has a lift with $`b\lt(3/2)^d`$ inequalities. Suppose also that $L$ fixed real quadratic polynomials in $a$ (degree at most two) have this property. For each attained vector of signs, **one point of** $Q$ maximizes $`u_a`$ on $Q$ for every $a$ with those signs. Allow all signs including zero and any map from signs to points. Neither scores nor the full faces have to coincide. Then a first exposure from this grid, projection onto the $n$ bits, a second exposure by copy equalities and projection onto the specified $t$ bits give $`C_t`$ on the target and a point on the addition.

The first register costs $`O(\log(2n)+\log(L+1))`$ bits of dimension. Its dense score costs $`O((n+\ell)^2\log(2nK))`$ bits by the quadratic expansion. Both selectors are coordinate deletions. Polynomial $b,L$ therefore allow $`\Omega(n/\log n)`$ surviving labels by choosing $d$ just above $`\log_{3/2} b`$ and discarding unused labels if needed. This last estimate uses $`\max(1,b)`$ for the logarithm. All choices are existential. Sign-test coefficients are unrestricted reals. No price for an implementation or for finding the contacts is implicit.

* A list of $r$ points covering all first-register maxima in the sense that at least one wins on each input suffices with $`L=\binom r2`$, using pair comparisons. The same holds for a sum of polytopes with separate lists of lengths $`r_i`$, with $`L=\sum_i\binom{r_i}2`$. The winning sum can range over exponentially many choices. The size hypothesis applies to the actual sum, and additive lift sizes are sufficient.
* If one only knows an abstract ternary tree of depth $g$ identifying a winning point with such quadratic tests, list its internal tests. Here $`L\le(3^g-1)/2`$ suffices, so the register costs $`O(g+\log(2n))`$ labels. This is a statement about how much simultaneous contact data suffice, independent of the number of vertices or edge directions.
* The test budget and register width must be compatible. Existence of a polynomial-size list for every fixed width, with its size growing arbitrarily with that width, is insufficient for this corollary. A lift with $b$ inequalities gives at most $`2^b`$ vertices in the projection, which by itself can spend order $b$ register bits and need not fit.

## One center for every radius-two perturbation

Consider the $`m^n`$ candidate centers $`a\in\{2,\ldots,K-3\}^n`$, where $m=K-4$. A nonconstant quadratic test can be written

```math
F(a)=a^\top A a+v^\top a+c_0,\qquad \alpha=\max_{ij}|A_{ij}|,\quad \beta=\max_i|v_i|
```

with $A$ symmetric. For every $`w\in\{-2,\ldots,2\}^n`$ the variation is bounded by

```math
|F(a+w)-F(a)|\le V=4n^2K\alpha+2n\beta
```

by pairing $w$ with $`A(2a+w)+v`$. Exclude centers with $`|F(a)|\le V`$. Constants need no exclusions.

Set $`H=8n\sqrt K`$, an integer. In the case $`\beta\le4nK\alpha`$ we have $`\alpha\gt0`$, $`V\le12n^2K\alpha`$. An axis or sum of two distinct axes $r$ has $`|r^\top A r|\ge\alpha/2`$. Use a sufficiently large diagonal, or use an off-diagonal of magnitude $\alpha$ if all diagonals have magnitude below $\alpha/2$. There are at most $`2m^{n-1}`$ grid lines in this direction by their first points. On any such line three excluded positions with both successive gaps at least $H$ are impossible. For gaps $u,v'$ the second divided difference has absolute value bounded above by

```math
\frac{V}{u(u+v')}+\frac{V}{uv'}+\frac{V}{v'(u+v')}=\frac{2V}{uv'}\le\frac{2V}{H^2}\le\frac{3\alpha}{8}.
```

This contradicts the magnitude of the leading coefficient. Take the leftmost excluded position and cover the next $H$ integer positions including that one, then repeat once. A third start would give the forbidden triple. So each line loses at most $2H$ positions.

If $`\beta\gt4nK\alpha`$, on an axis attaining $\beta$ the slope has constant sign and magnitude greater than $\beta/2$ throughout the continuous box. This uses $`2nK\alpha\lt\beta/2`$. Also $`V\lt3n\beta`$. At most $12n+1\le 2H$ integer positions on a line can have values in $[-V,V]$.

The union loses at most $`4HLm^{n-1}\lt m^n`$ centers by the chosen $K$. At a remaining center, **all** signs are unchanged on its entire radius-two grid cube. This counting step controls variation of each whole polynomial, including its register cross terms.

## Passing to the next face

Choose a common maximizing point $Y$ of $Q$ on this cube, and translate $Q$ by $-Y$. Every translated point satisfies $`q_X((-a-w,c))\ge0`$ for all the perturbations. Every translated winner at the center has $`q_X((-a,c))=0`$. Adding opposite perturbations and using the quadratic identity gives

```math
2q_X((w,0))=q_X((-a-w,c))+q_X((-a+w,c))\ge0 .
```

Thus after projection the translated face contains zero and satisfies all radius-two quadratic tests. Apply [the copy-block argument](flag.md#no-dominance-with-more-spare-bits). The target projects onto $`C_n`$ after the first score by exact binary completion since $`n(K-1)\lt 2^\ell`$. The second exposure also preserves all terminal words. The same two restrictions act on every term, keeping all maximizers. There is no differentiation of inexact data.

**Adverse test.** Specialize [the moment construction](register.md#every-squared-binary-sum-with-one-short-lift) to the list of rays $`z(j)z(j)^\top`$ with one retained coordinate one and the weight-one position $j$, for $`j=0,\ldots,K-1`$. Take their convex hull without variable scales. For all inputs the optimum score is the constant zero, attained uniquely by $`j=a_1`$ since the values are $`-(j-a_1)^2`$. Despite trivial value complexity no radius-two cube has a common winner. The $K-1$ consecutive half-integer thresholds do identify the winner, outside the budget relation in the statement.

## Attribution and checks

The [supervisor's integer grid](../../reports/2026-12-29-192116-depth.md) at 720ed8d2bb853df6ec8e6e18545bbf2205740073 supplies the squared register and the axis or pair-sum second-difference method. Its comparison step seeks a margin relative to the retained coefficients while varying the secondary score. Here the whole register parameter moves, requiring the separate linear-dominant case and scaled gaps. The simultaneous contact and copy argument tests the addition's projected face. The result is exact and has no conclusion for a support-value circuit unable to identify a common winner. The scaled scalar estimate also follows from `IntegerLayers.spread` in [the earlier Lean file](../../reports/IntegerLayers.lean) by dividing both gaps by $H$ and scaling the quadratic. The transfer identity is covered by `DeepFlag.transfer` in [Flag.lean](Flag.lean). The counting and geometric implications are human proofs.

Run `python3 -B grid.py`. The four one-variable tests excluded 627, 48, 5 and 5 centers. There were 28900 bivariate variation tests, including 120 weak sign crossings. It also checks the threshold example and sample parameter inequalities. These are finite checks only. The literature and priority limitations in [the comparison](depth.md#comparison-and-replay) apply.
