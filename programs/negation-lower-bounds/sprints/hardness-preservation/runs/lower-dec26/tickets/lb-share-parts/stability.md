# Precision needed for the obstruction

**Candidate separation for one fixed two-class partition.** For a sufficiently large fixed $D$ take classes of sizes $`\lfloor Q/D\rfloor`$ and $`Q-\lfloor Q/D\rfloor`$. Both are linear in $Q$. Optimize over arbitrary increasing functions of these counts and all tree bits on the original cube, retaining the ignored suffix. Measure two errors.

* Let $`\delta`$ be the maximum relative error of either output count after any one named pin, either pin value, at any remaining weight.
* Let $`\eta`$ be the maximum relative error of the **tree** pivotal counts at each remaining weight, for every named tree bit. These are differences of pairs of the same pins.

Require exact zero whenever a target denominator is zero, or assign infinite error. With $`t=jb`$ and $`L=t\ln w`$ as in [the necessary test](directions.md), at every sufficiently large length,
```math
\inf \max(\delta,\eta)=\Theta_D(\sqrt{L/w}) .\qquad (30)
```
This holds with or without padding. In fact requiring just $`\eta=o(1)`$ forces $`\delta=\Omega_D(\sqrt{L/w})`$. For the raw pins alone we obtain $`\delta=\Omega_D(t/w)`$ and the same upper bound as in (30). There is a gap between those last two bounds. The combined error in (30) imposes a different accuracy requirement on the same observations, leaving their exact zero-error question unchanged.

## 1. Stability under approximate data

More generally, for **any** fixed number of classes the necessary conditions (1) and (9) persist if
```math
\delta=o(\sqrt{L/w}),\quad \eta=o(1),
\qquad\text{or if just}\qquad
\delta=o(t/w). \qquad (31)
```
The first alternative needs only a one-sided $`1+o(1)`$ relative upper bound on the summed tree pivotal probability in the tested interval of biases, in place of the condition on $`\eta`$.

Indeed mix the probabilities over remaining weights at each bias by their common binomial weights. Use a star for the control and no star for K3. For the rejection probability $R$ and any set of positions with zero count $Y$,
```math
R^*=R(1+O(\delta)),\qquad
\mathbb E_{F^*}Y=(1+O(\delta))\mathbb E_F Y .
```
For the second equation sum the zero-pin incidences and divide by the new probability. These comparisons are valid also with the suffix since the mixing is on the whole remaining cube and the suffix is ignored.

For the first alternative in (31), $`q\ln(1/q)G^*_T/R^*\le L+o(L)`$ follows by the pivotal bound. For the second, use the comparison on the tree zero count $H$. Its conditional mean changes by $`O(\delta w)=o(t)`$ on the tested interval. The exact identity $`\mathbb E_{F^*}H-rq=q(1-q)G^*_T/R^*`$ gives the same estimate. Thus in either case the tree entropy bound (4) holds with the same leading term, provided we also account for small classes.

For each graph class the conditional mean changes by $`O(\delta N_i/w)`$ by (3). This is $`o(\sqrt{N_i q g})`$ uniformly for all nonempty classes since $`N_i=O(w^2)`$ and $`g=\Theta(L)`$ on each interval bounded away from zero in $u$. Summing the error over the discarded small classes costs $`O_d(\delta w^{1/3})=o(1/\ln w)`$. Their charge to the entropy bound therefore remains negligible, by the same mean-to-pivotal identity. The upper estimate (5) from the raised common bias uses only the multiplicative bound on $`R^*`$ there.

The rest of the proof of the sphere now applies unchanged with the same limiting mean. For the plane, the conditional mean active total is still $`(r+Q)q+O(x)`$ since $`\delta w=o(x)`$. Its derivative is still the negative scaled conditional variance. Integrate as in [section 4](directions.md#4-the-plane-at-almost-all-biases). The small exceptional set of biases may now depend on the control, which does not affect the integral or subsequence argument. This proves (31).

Take $D$ so large that $`1-1/D\gt(1-c_*)^2`$ for the constant from (2). The two orientations required in [the two-class test](geometry.md#two-classes) cannot both occur. If the lower bounds claimed above failed along any sequence of lengths, passing to a subsequence with a vanishing error ratio would give (31), a contradiction.

## 2. Matching upper bound in the combined metric

Repeat the two-class version of [the deterministic quantile construction](relative.md) with $`B=10K t\ln w`$ for a sufficiently large fixed integer $K$, taking $D$ large enough for (18) and (22) too. The drift argument used only that $B$ is polylogarithmic and dominates $`\ln w`$ by a diverging factor. On active graph layers both color fractions with and without a specified graph pin have relative error $`O_D(\sqrt{L/w})`$.

The two tail arguments apply with a forcing path of $`Kt`$ bits per branch instead of $`jm`$. To see this let $l$ be the number of evaluation points of a seed, of order $`\sqrt m`$. An accepting seed needs at most $l$ prescribed ones using a translate of the identity witness. For rejection there is a forcing set of $b$ zeros by definition and monotonicity. It intersects every one of $`\lfloor m/l\rfloor`$ disjoint identity witnesses, so $`l=O(b)`$. Both kinds of witnesses can avoid an arbitrary one pin by translation, since $`l\lt m`$ and $`b\lt m`$. The latter follows by the fact that a singleton one loses. Choose $K$ to bound both sizes by $`Kb`$, and take the $j$ seeds along a path.

Accordingly the denominator in the inactive part of [the full pin calculation](relative.md#4-transferring-the-error-to-every-full-count) is at least $`\exp(-3Kt\ln w)`$ whenever needed. In [the tree pivotal calculation](precision.md#2-tree-pivotals-at-every-weight), the cost of moving to a forceable branch layer and forcing it is at most a factor $`2n^{3Kt}`$. Both losses are absorbed by $`e^{-B}`$. All other errors are bounded by the active relative error, proving (30). The same graph cost $`O_D(Q^2)`$ suffices, still using the two actual branches.

Thus with the extra relative requirement on tree pivots, two sufficiently unequal classes and some fixed larger number of classes have provably different approximation power, by [arbitrary polynomial precision](precision.md). This is an existence comparison for ordered tables at unlimited size. It does not quantify the minimum number of classes for exact matching.
