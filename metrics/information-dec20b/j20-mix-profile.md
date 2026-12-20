# Exact limiting TV cost for bounded profiles of three pair sums

MIX · `j20-mix-profile` · Start `530d14fbb`. Uses [the independent Gaussian fluctuation theorem](j20-mix-fluctuation.md) at `1aefabac7`. The fixed-error comparison below is handwritten with two scalar lemmas checked in Lean. Independent review of this deduction and priority are open.

## Operational statement

On $n$ visible sign pairs let $`U_n`$ be uniform and set

```math
 T_n=(A_n,B_n,Z_n)=n^{-1/2}\sum_{i=1}^n(x_i,y_i,x_i y_i).
```

Fix a bounded nonnegative Borel function $f$ continuous except on a null set for the standard normal law $`\Gamma`$ on $`\mathbb R^3`$. Assume $`\Gamma f\gt0`$. Define the word law $`P_n`$ by tilting $`U_n`$ by $`f(T_n)`$ and normalizing, and the summary law $`\mu`$ by tilting $`\Gamma`$ by $f$ and normalizing. The normalizer for $`P_n`$ tends to $`\Gamma f`$ by the multivariate CLT for independent centered triples of identity covariance.

A proposal draws one hidden label and then a visible pairwise Gibbs law. Each label can use an arbitrary quadratic score on all $2n$ signs, any strengths, interactions, fields or limits. Randomness, sampling and precision are free. Let $`d_n(m)`$ be the smallest whole-word TV error with at most $m$ labels. For every sequence $`m_n\to\infty`$ with $`\log m_n=o(n)`$,

```math
 \lim_{n\to\infty}d_n(m_n)= d_*:=\min_{\lambda\in\mathcal P(\mathbb R^3)} \mathrm{TV}\big(\mu,\mathcal L(A,B,C+G)\big), \quad (A,B,C)\sim\lambda,\quad G\sim N(0,1)\ \text{independent}. \qquad (1)
```

Even label entropy $`o(n)`$ suffices for the lower bound, with **no entropy restriction on the proposed word law**. At any fixed tolerance strictly above $`d_*`$ a bounded number of labels suffices for all large $n$. Strictly below $`d_*`$ one needs linear label entropy, hence exponentially many labels, by subsequence selection. The limit does not decide on which side a finite-size optimum falls at equality.

In particular for the binary intersection count, the central band of half-width $`\gamma\sqrt n`$, with fixed $`\gamma\gt0`$, takes $`f(a,b,z)=\mathbf 1_{\{|a+b+z|\le4\gamma\}}`$. Its limiting optimum is (1) for the corresponding truncated normal. This is a variational characterization. No explicit optimizer for each bandwidth is asserted.

## Removing an arbitrary concentration of proposal mass

We first prove a finite bound useful beyond this example. On a finite space let $U$ have full support, $P$ be the target, and $`Q=\sum_j\pi_j q_j`$ be a proposal with positive label weights. Assume the family allows $U$ and normalized geometric interpolations between $`q_j`$ and $U$. This holds on the uniform cube because multiplying all scores by the same positive factor preserves the pairwise family. Continuity gives the same property at a limiting law with zeros.

For $`0\lt\delta\lt1`$ use the subprobabilities $`r_j=q_j^{1-\delta}U^\delta`$, of masses $`z_j=\sum_x r_j(x)\in(0,1]`$ by Hölder. Set

```math
 Q'=\sum_j\pi_j r_j+\left(1-\sum_j\pi_j z_j\right)U .
```

Keep the unnormalized weights and pool all missing mass into one uniform label. This uses at most one additional label, and the new label entropy is at most $`H(\pi)+\log2`$ by exposing the old label and one binary decision. In nats,

```math
 \begin{aligned} \delta D(Q'\Vert U)&\le \sum_j\pi_j(1-z_j)\le1,\\[0pt]
 \mathrm{TV}(P,Q')&\le \mathrm{TV}(P,Q)     +\delta\big(D(P\Vert U)+H(\pi)+1/e\big). \end{aligned} \qquad (2)
```

Indeed for $`s_j=r_j/z_j`$, expanding logarithms on the support gives

```math
 (1-\delta)D(s_j\Vert q_j)+\delta D(s_j\Vert U)=-\log z_j.
```

Hence $`\delta z_j D(s_j\Vert U)\le -z_j\log z_j\le1-z_j`$ and convexity gives the first line. This identity is the finite tilt formula of [van Erven and Harremoës, v2, Theorem 30, equations (51)–(53)](https://arxiv.org/pdf/1206.2459v2#page=17). The [earlier normalized powers](../information-dec20/i20-mix-weak.md) at `1596672cf` and their [check](../information-dec20/i20-check-positive.md) at `ee5264e06` used a related entropy comparison. Here changing the label weights matters. For example a point-mass component keeps all its mass under separate normalization with the old weight. Its retained mass here is only $`4^{-n\delta}`$ on the pair cube.

For the TV bound, split the pointwise overlap $`\min(P,Q)`$ among labels according to the posterior under $Q$, setting $`v_j(x)=0`$ if $`Q(x)=0`$. Thus $`v_j\le\pi_j q_j`$ and $`\sum_j v_j\le P`$. At a positive entry $`v=v_j(x)`$ put

```math
 a=\log^+(P(x)/U(x))+\log(1/\pi_j).
```

Then $`\log(v/(\pi_j U(x)))\le a`$. Pointwise,

```math
 \pi_j r_j(x)\ge v^{1-\delta}(\pi_j U(x))^\delta\ge v e^{-\delta a} \quad\Longrightarrow\quad \min(v,\pi_j r_j(x))\ge v-\delta va .
```

Summing the left side gives a lower bound for the new overlap. The charge for the label term is at most $`H(\pi)`$ since $`\sum_x v_j(x)\le\pi_j`$. The charge for the other term is at most $`D(P\Vert U)+1/e`$ since the integral of the negative part of the target log density under $P$ is at most $`1/e`$. This proves (2), including zero overlap.

In particular if $`b_n=1+D(P_n\Vert U_n)+H(\pi_n)=o(n)`$, take $`\delta=1/\sqrt{nb_n}`$. The TV increase tends to zero and the new deficit and label entropy are both $`o(n)`$. The present targets have bounded deficit by bounded normalized density. This step avoids conditioning only on the overlap, which could change the limiting distribution at fixed error. The [direct trimming check](j20-check-band.md) at `72023807a` controlled a two-copy event, paying a squared overlap there.

## Lower bound, including shifts escaping to infinity

Apply (2) to arbitrary proposals of sublinear label entropy. For the resulting word laws use [equation (6) of the parent](j20-mix-fluctuation.md#the-terms-between-different-groups). The decomposition before its tightness step gives

```math
 Z_n=C_n+G_n+o_{L^2}(1), \qquad \mathbb E[e^{itG_n}\mid R_n]\longrightarrow e^{-t^2/2} \quad\text{in }L^1 \text{ for each }t. \qquad (3)
```

The record $`R_n`$ determines $`(A_n,B_n,C_n)`$. In the parent, conditional on this record, $`G_n`$ is a normalized sum of $`n-I_n`$ fair signs, with $`I_n/n\to0`$ in probability. No tightness of the three measured summaries was needed to prove (3).

Work on the compact metric space $`E=[-\infty,\infty]^3`$ with the coordinatewise order topology. Extract a subsequence along the lower limit of the original errors on which the record triples converge in law there, say to $`(A,B,C)`$. The variables $`G_n`$ are tight by (3). Every joint limit with the record triples has independent standard normal last variable $G$, by testing the conditional characteristic function against bounded continuous functions of the record triples. Adding a finite real to the last coordinate is continuous even at either infinity. The residual in (3) changes that coordinate by a vanishing amount in probability also in a bounded metric given by arctangents. Thus the new summary laws converge on $E$ to the law of $`(A,B,C+G)`$.

The target summaries converge to $`\mu`$. Applying TV data processing to the summaries, then lower semicontinuity under weak convergence on $E$, bounds the original limiting error below by the TV distance from $`\mu`$ to this extended law. Lower semicontinuity follows by taking the supremum of expectation differences over continuous functions with values in $`[0,1]`$. All mass originating at nonfinite record triples stays off $`\mathbb R^3`$, where $`\mu`$ has no mass. Replace those record triples by the origin before adding $G$. This leaves the original interior contribution intact and can only increase overlap. The resulting law qualifies for (1).

The identical compactification and replacement applied to a minimizing sequence of shift laws proves that the minimum in (1) is attained.

## Upper bound on the whole cube

Fix any candidate summary law $`\nu=\mathcal L(A,B,C+G)`$ in (1). Smooth its first two coordinates by adding independent normals of variance $`\sigma^2`$, $`0\lt\sigma\lt1`$, writing the kernel as $`K_\sigma`$. Since $`\mu`$ has an integrable Lebesgue density, translations in those coordinates are continuous in $`L^1`$. Consequently

```math
 \mathrm{TV}(\mu,K_\sigma\nu) \le\mathrm{TV}(\mu,K_\sigma\mu)+\mathrm{TV}(\mu,\nu) =o_{\sigma\to0}(1)+\mathrm{TV}(\mu,\nu).
```

For fixed $`\sigma`$, $`K_\sigma\nu`$ is a location mixture of normals with covariance $`\mathrm{diag}(\sigma^2,\sigma^2,1)`$. Approximate it arbitrarily well in TV by a finite mixture of these normals. Indeed discard a shift tail of arbitrarily small mass to a fixed point and grid the remaining compact set, using continuity of translations of the common normal density.

For a location $`(a,b,c)`$ the normal density relative to $`\Gamma`$ is proportional to the exponential of

```math
 \ell(u,v,z)=-\tfrac12(\sigma^{-2}-1)(u^2+v^2)                  +\sigma^{-2}(au+bv)+cz.
```

Use $`\ell(T_n)`$ as a visible quadratic score with its own cube normalizer. The part depending on $`u,v`$ is bounded above, and $`\mathbb E_{U_n}e^{2c Z_n}\le e^{2c^2}`$ by the fair sign moment bound. Thus the unnormalized densities have uniformly bounded second moments, and their normalizers converge by the CLT and uniform integrability to positive Gaussian integrals. Write $`p_n`$ for the target density and $`q_n`$ for the fixed finite mixture density, both relative to $`U_n`$. Write $`p,q`$ for their limiting versions relative to $`\Gamma`$. Then

```math
 \tfrac12\mathbb E_{U_n}|p_n-q_n|\longrightarrow \tfrac12\mathbb E_{\Gamma}|p-q| .
```

Indeed after replacing the finitely many normalizers by their limits with vanishing mean error, the absolute difference is a function of the summaries continuous almost everywhere for $`\Gamma`$ and uniformly integrable. The left side is exactly whole-word TV. Thus at every error above $`d_*`$ a fixed number of components suffices eventually. This proves (1).

## Scope and checks

The first two coordinates of the shift law in (1) are free. Prescribing their target marginal could change the optimum. SYNTH is testing that separate question. For $`d_*=0`$ the [bounded profile conclusion](j20-mix-fluctuation.md#a-consequence-for-bounded-potentials-at-the-fluctuation-scale) recovers exactly profiles depending almost everywhere only on $`a,b`$. Here (1) also prices the remaining profiles at fixed error. It concerns the limit over growing subexponential budgets, without asserting that a fixed number of labels attains the minimum itself.

[Lean](j20-mix-profile.lean) verifies the pointwise retention inequality and the weighted deficit charge given the logarithmic identities. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound` for both declarations. The summations, identity, parent theorem, limit and smoothing arguments remain handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-profile.py` with NumPy. The [numerical replay](j20-mix-profile.py) checks (2) in 378 cases including null supports and tests the difference between retaining and rescaling a point mass. It compares one specified two-label construction to the target $`1+\frac12\sin(a)\sin(z)`$ using multinomial counts of the four sign pairs. At $`n=128`$ the 366,145 types give TV about 0.18543. The comparison normal integral gives 0.18535 and 0.18562 by Gauss–Hermite quadrature of orders 48 and 72. These are convergence probes for one fixed proposal, with no claim of optimality or certified integration error.
