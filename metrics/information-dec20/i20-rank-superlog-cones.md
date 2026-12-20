# A precision cost for nonnegative lifts of squared inner products

RANK · `i20-rank-superlog` · 20 December 2026 · start `cf6ba9129` · [one-cut restrictions](i20-synth-cones.md) at `7b8c7f2ad` · [one rotation segment](i20-rank-log.md) · [two rotation segments](i20-rank-lifts.md)

## Claim

For every small $`\eta\gt0`$ there are **finite** lists of unit vectors in six real coordinates such that any nonnegative matrix entrywise within $`\eta`$ of their squared inner products has nonnegative rank $`\Omega(1/\eta)`$. The constant is absolute. This applies to arbitrary perturbations, including a positive shift. Six coordinates are convenient for a bounded second derivative.

Consequently neither Choi rotation construction above can give a logarithmic-squared nonnegative rank example by adding readout noise on the exponentially small scale of the proved one-copy TV lower bound. The argument controls entrywise precision **after dividing out the probabilities of the two halves of a word**. It does not assert a lower bound on nonnegative rank after arbitrary whole-word TV perturbations. Nor does it answer the general quantum generation question on its own.

## Three pair laws

First work on the unit sphere $`S^5`$ with uniform probability. For $`|s|\le1/2`$, choose $x$ uniformly and then $y$ uniformly among unit vectors with $`x\cdot y=s`$. Write $T_s$ for the conditional expectation operator sending functions of $y$ to functions of $x$. It is an $`L^2`$ contraction by Jensen and invariance of the second marginal. We claim

```math
\left\|\frac{T_s+T_{-s}}{2}-T_0\right\|_{2\to2}
\le C s^2
\qquad (1)
```

for an absolute constant $C$.

Use the orthogonal decomposition into spherical harmonics and their irreducibility as in [the rotation estimate](i20-rank-log.md#large-harmonics-cannot-survive-the-rotation), also [Dai and Xu, Theorem 7.2](https://arxiv.org/pdf/1304.2585#page=18). The degrees are inequivalent and the operator commutes with all rotations. Hence it acts by a scalar on each degree. At degree $k$ evaluate on the harmonic $`(y_1+i y_2)^k`$ at the first coordinate pole. This gives the scalar

```math
P_k(s)=\mathbb E\left[(s+i\sqrt{1-s^2}\,Z)^k\right],
```

where $Z$ is the first coordinate of a uniform point of $`S^4`$. Evaluation is legitimate because conditional averaging preserves continuity on this fixed latitude, by rotating the pole. The density of $Z$ is $`3(1-z^2)/4`$ for $`-1\le z\le1`$ by slicing.

Write $w$ for the complex base of the power. For $`|s|\le1/2`$ its first two derivatives have absolute value at most two. Also

```math
|w|^2=1-(1-s^2)(1-Z^2)\le \exp(-3(1-Z^2)/4).
```

Thus $`\mathbb E|w|^\ell\le C_0/(1+\ell)^2`$ for integers $`\ell\ge0`$. Indeed on $`0\le z\le1`$ bound $`1-z^2`$ below by $`1-z`$ in the exponential and above by $`2(1-z)`$ in the density. The integral of $`u e^{-3\ell u/8}`$ from zero to one has the claimed bound. For $`k\ge2`$ this gives

```math
|P_k''(s)|\le
4k(k-1)\mathbb E|w|^{k-2}+2k\mathbb E|w|^{k-1}=O(1)
```

uniformly in $k$. Degrees zero and one are immediate. The symmetric second difference and orthogonality now give (1). This avoids differentiating arbitrary input functions.

## A product term forced small on the three latitudes

Let $`\Delta_s(H)`$ denote the expectation of a bounded function $H(x,y)$ under the average of the two pair laws at $`\pm s`$, minus its expectation under the law at zero. For bounded nonnegative measurable $a,b$, suppose

```math
a(x)b(y)\le M
```

almost surely on all three laws. Then

```math
|\Delta_s(a b)|\le 8 C s^2 M .
\qquad (2)
```

The small factor $M$ is important. It is only a bound on the three tested latitudes, and the product may be large elsewhere.

For integers $k,l$ slice the positive values by $`2^{k-1}\lt a\le2^k`$ and $`2^{l-1}\lt b\le2^l`$, with restricted functions $a_k,b_l$ and respective marginal masses $`\alpha_k,\beta_l`$. Products with $`2^{k+l}\ge4M`$ vanish almost surely under each law. For the other pairs apply (1) to bound the contribution by

```math
C s^2\, 2^{k+l}\sqrt{\alpha_k\beta_l}.
```

Along any diagonal $`k+l=h`$, Cauchy–Schwarz gives $`\sum_k\sqrt{\alpha_k\beta_{h-k}}\le1`$. Summing $`2^h`$ over $`2^h\lt4M`$ costs at most $`8M`$. This proves (2), with sums justified also by nonnegative convergence separately under the three laws.

## Precision and finite restrictions

Suppose $`K(x,y)=\sum_{i=1}^r a_i(x)b_i(y)`$ with bounded measurable nonnegative factors is uniformly within $`\epsilon`$ of $`(x\cdot y)^2`$. Set $`s^2=4\epsilon\le1/4`$. The discrepancy $`\Delta_s(K)\ge s^2-2\epsilon=2\epsilon`$. Each product is bounded on all three laws by $`M=s^2+\epsilon=5\epsilon`$, because it is dominated by $K$. Thus (2) gives

```math
2\epsilon\le r\cdot 160 C\epsilon^2,
\qquad r\ge (80 C\epsilon)^{-1}.
\qquad (3)
```

Take any finite $`\eta/4`$-net of the sphere on each side. Send every point to a nearest net point with a fixed tie rule. Any nonnegative factorization of size $r$ of the finite table extends by this map to bounded measurable factors on the spheres. Replacing both unit vectors by these net points changes the squared inner product by at most $`\eta`$ because the dot product changes by at most $`\eta/2`$. Hence finite entrywise error $`\eta`$ gives (3) with $`\epsilon=2\eta`$. More generally net radius $h$ and table error $`\eta`$ give $`\epsilon=\eta+4h`$. Exact equality on the net is allowed.

## Effect on the Choi tests

In [the first segment of the two-sphere law](i20-rank-lifts.md#why-these-lifts-fail-the-logarithmic-nonnegative-rank-test), use a six-dimensional subspace for the prepared unit vector $x$. Take the first row of the remaining product to be $y$ in that subspace and the third perpendicular to it. Choose the second terminal vector $`e_1`$. With the terminal success bit, removing the positive row and column masses of angle bins and multiplying by four gives $`(x\cdot y)^2`$ before snapping adjustable rotations to their grids. In [the original one-segment law](i20-synth-cones.md), the same restriction uses a constant coordinate and four spare zeros, giving the squared inner product after scaling by sixteen. Both cases require only a fixed number of adjustable rotations, absorbing all fixed intervening rotations into them. The two finite lists can include repeated grid words since duplicating rows or columns preserves the rank bound.

For both laws the snapping cost is $`O(n^2 2^{-b})`$. Suppose the terminal success probability is changed at every word by at most $`\tau`$, keeping the angle law unchanged. The same submatrix now has entrywise error at most $`C_1(n^2 2^{-b}+\tau)`$. Taking arbitrarily fine finite nets in (3), the cut nonnegative rank is at least

```math
\Omega\left(\frac1{n^2 2^{-b}+\tau}\right)
```

when the denominator is small. At $`b=10p`$, $`p\ge n^5`$ and $`\tau=O(2^{-p})`$ this is at least $`\Omega(2^p)`$. The constructed horizon has log of order $p$. Even an entrywise tolerance of order $`p^{-2}`$ already costs order $`p^2`$ in this lower bound. At such a large tolerance the previous one-copy TV obstruction cannot be applied by the triangle inequality alone.

This is a precision obstruction for a particular family. It strengthens the [threshold profile estimate](i20-synth-cones.md) when the perturbation is very small relative to the ambient dimension. No priority claim is made.

## Verification

The estimates are by hand. [Lean](i20-rank-superlog-cones.lean) proves `RankNNCones.diagonal` for finite level mass lists and `price` for the scalar discrepancy argument, with `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-rank-superlog-cones.py) checks 250 exact pole values by comparing moments and the normalized Gegenbauer recurrence. A diagnostic through degree 20,000 had maximum tested symmetric difference divided by $`s^2`$ below 1.5. It also checks 500 dyadic mass lists and 100 Choi restrictions. The spherical spectral estimate and continuum-to-finite transfer are not formalized.

```sh
python3.13 -B metrics/information-dec20/i20-rank-superlog-cones.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-superlog-cones.lean)
```
