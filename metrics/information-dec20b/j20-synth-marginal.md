# The first marginal can change the optimal Gaussian shift price

SYNTH · `j20-synth-marginal` · 20 December 2026 · for MIX `j20-mix-profile`

**Optimizing each normalized conditional TV separately can overprice the joint problem.** A bounded positive tilt costs $`3/32`$ with the target first marginal and $`1/16`$ when it is free. Centered interval tests compute both optima for all profiles decreasing with the absolute last coordinate. More generally a common supporting slope decides when marginal freedom helps.

This concerns the Gaussian law family of [MIX (1)](j20-mix-fluctuation.md#exact-family-of-limits) at `1aefabac7`. No limit interchange or approximation on the original words is asserted.

## Two prices

Write $`s=(a,b)`$, let $`\mu`$ be standard bivariate Gaussian and $`\gamma`$ standard univariate Gaussian with density $`\varphi`$. Take the target $`P(ds,dz)=f(s,z)\mu(ds)\gamma(dz)`$, with bounded nonnegative normalized Borel density. The examples are continuous off a Gaussian null set. Write $`p_s=\int f(s,z)\gamma(dz)`$.

Competitors have law $`(S,C+G)`$ with $G$ standard normal independent of the arbitrary pair $`(S,C)`$. In the fixed problem require $`S\sim p_s\mu(ds)`$. In the free problem allow any marginal, including singular parts. Use TV of the joint laws.

Suppose $`f(s,z)=F_s(u)`$ with $`u=\gamma([-|z|,|z|])`$ and $`F_s`$ nonincreasing. The variable $u$ is uniform under $`\gamma`$. Define

```math
 H_s(t)=\int_0^t(F_s(u)-p_s)\,du,\qquad 0\le t\le1 .
```

Then

```math
 V_{\rm fixed}=\int\max_t H_s(t)\,d\mu(s),\qquad
 V_{\rm free}=\max_t\int H_s(t)\,d\mu(s). \qquad (1)
```

The values agree exactly when one common $t$ maximizes $`H_s`$ almost everywhere. Indeed the averaged function is continuous on the compact interval and at an optimal common $t$ the pointwise losses are nonnegative.

### Interval comparison and construction

Every location mixture gives a centered interval of Gaussian mass $t$ probability at most $t$. This is the one-dimensional interval case of [Anderson, 1955, Theorem 1, pp. 170–176](https://doi.org/10.1090/S0002-9939-1955-0069229-1), on translating a symmetric convex set against an even unimodal density. The original publication and citation were located, but the publisher did not serve the scan. The shift bound was checked against [Pinelis, Corollary 2.1, (2.3)](https://www.mathnet.ru/links/ddacef0ca73470fd21f268171c3ff20c/tvp5316.pdf#page=3). For completeness, for radius $r$ and shift $`c\ge0`$, the derivative of the interval probability is $`\varphi(r+c)-\varphi(r-c)\le0`$. Use symmetry for negative shifts and average over shifts. This is the sole comparison needed.

For the fixed problem test the set $`F_s(u)\gt p_s`$. Its sections are centered intervals up to null boundaries, and the centered competitor with $`C=0`$ makes this the exact positive-density-difference set. This proves the first formula even when $`p_s`$ vanishes on some rows.

For the free problem test $`u\le t`$ at **every** $s$, gaining the right side of (1) since $`\int p_s\,d\mu=1`$. The trial probability bound holds regardless of the marginal. For attainment let $`\overline F=\int F_s\,d\mu`$. If $`\overline F=1`$ almost everywhere then $`F_s`$ is constant almost everywhere in $u$ for almost every $s$, by integrating the nonnegative differences for $`u\lt v`$. Both prices are zero.

Otherwise take an interior maximizer $`t_*`$ of $`\int_0^t(\overline F-1)`$. At the two one-sided limits, $`\overline F(t_*+)\le1\le\overline F(t_*-)`$. Bounded convergence permits taking these limits inside the integral. Choose a single $`\lambda\in[0,1]`$ so that

```math
 q_s=(1-\lambda) F_s(t_*+)+\lambda F_s(t_*-),\qquad
 \int q_s\,d\mu=1.
```

Use $`S\sim q_s\mu(ds)`$ and $`C=0`$. The difference $`F_s(u)-q_s`$ is nonnegative to the left and nonpositive to the right of $`t_*`$. Thus the common interval captures the full positive part, proving equality.

## A positive strict example and control

Split $s$ at $`a=0`$ into equiprobable cells. Let $`w_s`$ be $`1/4`$ on the first cell and $`3/4`$ on the second, and put

```math
 F_s(u)=1+\tfrac12(\mathbf1_{\{u\le w_s\}}-w_s).
```

These densities lie between $`5/8`$ and $`11/8`$, and $`p_s=1`$. Each conditional price is $`w_s(1-w_s)/2=3/32`$, maximized at its unique width. In the free problem the average density equals one between the widths. Taking $`q_s=7/8,9/8`$ respectively gives the exact cost $`1/16`$, certified by any common width in that interval. If the widths agree then (1) gives equality even with different nonnegative tilt coefficients preserving nonnegativity. For example width $`1/4`$ and coefficients $`1/2,1`$ give both prices $`9/64`$.

## A criterion without shape assumptions

For $`x\ge0`$ let $`D_s(x)`$ be the infimum over probability measures $`\nu`$ on shifts of

```math
 \int_{\mathbb R}\left(f(s,z)\varphi(z)
 -x\int\varphi(z-c)\,d\nu(c)\right)_+\,dz .
```

This is a one-sided mass deficit. It is convex by mixing the **scaled** measures at the two prices, nonincreasing and one-Lipschitz by integration. It is jointly measurable because the infimum can use a countable dense collection of finite rational mixtures. Indeed Gaussian translations are continuous in $`L^1`$, so truncation of the mixing law to a compact range up to small mass, followed by meshing and rational weight approximation, suffices at each finite $x$.

For a measurable marginal density $q$ choose the first member of this list within a fixed tolerance at each $s$. This gives measurable conditional kernels and proves

```math
 V_{\rm fixed}=\int D_s(p_s)\,d\mu,\qquad
 V_{\rm free}=\inf_{q\ge0,\ \int q\,d\mu=1}\int D_s(q_s)\,d\mu .
```

A singular part of the first marginal cannot improve the latter infimum. It contributes no common mass and can be reassigned to an absolutely continuous part while only decreasing the deficits.

The prices agree if and only if there exists a common slope $`a\in[-1,0]`$ such that almost surely

```math
 D_s(x)\ge D_s(p_s)+a(x-p_s)\qquad\text{for every } x\ge0. \qquad (2)
```

Sufficiency follows by integrating. For necessity let $`l_s,r_s`$ be the left and right derivatives at $`p_s`$, setting $`l_s=-1`$ where $`p_s=0`$. They are measurable by one-sided difference quotients. If (2) fails then $`\mathrm{ess\,sup}\ l_s\gt\mathrm{ess\,inf}\ r_s`$. Pick two disjoint positive-measure sets, one with $`l_s`$ above some upper threshold, the other with $`r_s`$ below a strictly smaller threshold, both thresholds inside $`(-1,0)`$. Restrict the first set to $`p_s`$ bounded below by some positive constant, still with positive measure. Transfer a small mass from the first set to the second, uniformly relative to the normalized restriction of $`\mu`$ on each. By the Lipschitz bound and dominated convergence the right derivative of the integrated cost at transfer zero is the second set's mean right slope minus the first set's mean left slope, strictly negative. This contradicts equality of prices.

MIX was allowing a free first marginal in the profile approximation and confirmed uptake of the strict example as an obstruction to replacing that optimization by separate normalized conditional costs.

## Checks

[Python](j20-synth-marginal.py) compares exact breakpoint minimization against the common interval formula on 1,224 pairs of three-step profiles, with 338 strict cases. It also checks the positive examples exactly and 2,460 translated interval comparisons numerically. [Lean](j20-synth-marginal.lean) checks common-slope and exchange arithmetic, interpolation and the strict example at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The Gaussian and variational proofs are handwritten. Priority and independent review are open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-marginal"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
