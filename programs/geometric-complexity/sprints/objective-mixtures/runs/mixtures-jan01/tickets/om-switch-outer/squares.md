# A quadratic margin with a cheap nonnegative remainder

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · structural control for [the signed criterion](signed.md#1-an-equivalent-test) on the [fixed comparison geometry](menu.md#model-and-first-adverse-tests). The full price vector makes degree two quite different from [a polynomial of the outward word loss alone](jitter.md). This calculation supplies only the nonnegative side of the criterion.

**Claim.** Choose one finite nonzero normal $u$ per marked facet, with any fixed positive scaling on each ray. Under the encoding premise below there are actual prices $`w_z`$ strictly exposing every required vertex $z$, with positive constants $`\delta_u`$, such that

```math
      \|w_z-u\|_2^2=\delta_u+R(u,z),\qquad
             \mathrm{rank}_+(R)\le\mathrm{poly}(k).                  \qquad (1)
```

The left side as a polynomial of its price argument vanishes at $u$. Even one fixed pair coordinate $i$ suffices in place of the squared norm, using $`(w_{z,i}-u_i)^2`$ and possibly different margins. There is no requirement that the scales make the individual normals actual prices. These are tests on the specified facets only.

## 1. Simultaneous prices

Use the **total encoding length** premise of [Black et al., Hexagon v1, Proposition 8.5 and its proof](https://hexagonmath.org/pdf/2612.00451v1#page=21) on the comparison signals already supplied for the zero function. Here we need the retained linear coefficients to be rational with polynomial total bit size. This use goes beyond just counting comparisons. The additional norm guards and [splitting into convex parts](../om-switch-local/checks.md#what-the-external-input-supplies) retain that property. The argument also applies directly given rational vertex coordinates of polynomial bit length.

Indeed a vertex in the fixed comparison lift comes from some consistent choices at the maxima. With choices fixed, expand the linear functions along paths. A common denominator is the product of all edge denominators since a path uses an edge at most once. The logarithm of the path count is polynomial and every cleared path product has polynomial bit length. Thus the projected vertices have polynomial bit length.

Let $`\mathcal W`$ be the convex hull of the pure pair arrays, full dimensional in $M=1$ by [pair spanning](../om-switch-local/local.md#pair-coordinates). Every required vertex has a strict exposure with all vertex gaps at least $`2^{-\mathrm{poly}(k)}`$. To see this, start at a strict exposure, restrict to at most $d+1$ pure prices spanning it by convex combination, and maximize the common gap to the other vertices on this simplex of coefficients. The bound follows by clearing at most $d+2$ tight rows and using determinants in that many variables. The number of available rows does not enter. A single-vertex body needs no gap test.

A fixed full-dimensional simplex of pure prices in $`\mathcal W`$ contains a relative ball about its barycenter of radius $`2^{-\mathrm{poly}(k)}`$. For instance delete one coordinate using the fixed total sum and bound the inverse of the matrix of integer edge differences by cofactors. Mixing each strict price with a sufficiently small common positive fraction $`2^{-\mathrm{poly}(k)}`$ of this barycenter retains at least half the strict gaps since all coordinates of all vertices are bounded by $`2^{\mathrm{poly}(k)}`$. Each resulting price thus has a relative ball of inverse-exponential radius inside both $`\mathcal W`$ and the strict region, uniformly over the vertices.

Round all but the last price coordinate on the grid of step $`h=2^{-m}`$. Recover the last from the integer total $`\binom r2`$. It lies on the same grid and the total change in maximum norm is at most $dh$. Choose $`m=\mathrm{poly}(k)`$ large enough to retain room for this and another step in each direction. This is an existence argument in the direct price geometry. It uses no choice rule for the vertices.

Now vary the rounded prices by the same vector $`\tau v`$ with $`v=e_i-e_j`$ for fixed distinct coordinates and $`0\lt\tau\lt h`$. These are still actual strict exposures. Exclude the finitely many shifts for which any marked $`u_i`$ equals any translated grid value in coordinate $i$. There remain infinitely many choices, in particular three equally spaced choices in an open interval.

## 2. The payment

For each coordinate take the grid of $`2^{m+1}`$ consecutive values beginning at the corresponding shift, spaced by $h$. It contains every chosen value in that coordinate. The convex hull of the points $`(x,x^2)`$ on it has a lift using at most $`2(m+1)`$ inequalities by [the consecutive reflections](../om-glue/cells.md). On integer indices through an odd $N$, attach $`y\le x\le N-y`$ above the hull through $`(N-1)/2`$, with second output $`z+N(x-y)`$ from the old point $(y,z)$. The two affine endpoint maps give exactly the two halves. Affine rescaling and translation of the grid act affinely on the parabola coordinates.

At every marked $u$, subtract the minimum of $`(x-u_l)^2`$ on coordinate $l$'s grid from that expression. The result is a nonnegative affine form on the parabola hull with minimum zero. Fixed preimages at the chosen entries paired with supporting multipliers therefore pay this remainder at nonnegative width at most $`2(m+1)`$ for all $u$ simultaneously. Sum over $d$ coordinates. The sum of the subtracted minima is positive since the one at $i$ is positive. This proves (1) at width $`2d(m+1)`$. Using just $i$ proves the coordinate assertion.

Without the bit-size premise the same calculation gives the explicit bound in terms of whatever grid depth is needed by the relative balls. Also, if perturbed arguments are allowed, the single coordinate calculation alone works to input error $`r^{-2}`$ for **any** representatives by simple rounding and a common shift with $`2h\le r^{-2}`$. These rounded scalar arguments alone need not be strict prices.

## 3. What is still needed at the gates

Fix the chosen patterns $`J_z`$ and losing branch sets $`I_u`$. Suppose the left sides of (1) at three equally spaced admissible shifts $`\tau-\sigma,\tau,\tau+\sigma`$ can each be expressed as sums of real matrices supported on the corresponding rectangles $`i\in I_u\cap J_z`$, with polynomial total **ordinary** rank. Taking the outer two sums minus twice the middle one gives the positive constant $`2\sigma^2\|v\|_2^2`$. Support is preserved and the rank bounds add. Thus the constant one has such a decomposition. The same proof holds for the single coordinate using $`v_i=1`$.

Conversely a decomposition of the constant one gives all such decompositions by entrywise multiplication. The squared distance matrix has ordinary rank at most $d+2$ by expanding the square, and multiplying two rank decompositions term by term gives the product bound. For one coordinate the bound is three.

Therefore a signed decomposition working throughout this interval of shifts is equivalent, at polynomial cost, to one for the constant alone. Such a constant decomposition suffices for the exact [criterion](signed.md#1-an-equivalent-test) by setting its remainder to zero. Even just one successful shift in (1) with the required rectangle decomposition would suffice by section 2. The positive remainder by itself proves neither. In particular the affine and single-reading obstructions cannot be extended to arbitrary quadratic remainders by using only their vanishing at the mark and their values at true prices.

In fact any three distinct shifts suffice. Weight their matrices by the leading coefficients of the three degree-two Lagrange basis polynomials on these shifts. Their sum after weighting is the common leading coefficient $`\|v\|_2^2`$, or one in the scalar case. Consequently, at any chosen total rank budget $a$, either a constant decomposition exists with budget $3a$, or **at most two shifts** work with budget $a$. The exceptional shifts may depend on all the chosen patterns and prices.

## Checks

[Exact checks](squares.py) verify 16,368 shifted entries with explicit dual factors and second differences through ten levels. Tests include a grid contact where the scalar gap vanishes, a midpoint tie, and normals beyond both ends. [Squares.lean](Squares.lean) verifies the reflected endpoint identity, affine transformation, subtraction of a lower bound and both scalar and vector second differences. All five trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. Bit sizes, simultaneous exposures, interval choice, nonnegative rank, support placement under linear combinations and interpolation are hand arguments. The consecutive-grid input is also used in [GLUE](../om-glue/cells.md). No priority claim or independent verdict.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/squares.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Squares.lean")
```
