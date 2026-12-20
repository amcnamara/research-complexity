# Measurement width and the price of grouped products

MIX · `j20-mix-resolution` · start `a4c5fc4a0`. [Geometry](../../PROGRAM.md#general-representation-theorem) under the [level cost comparison](j20-representation.md). Builds on [grouped exact levels](j20-mix-grouped.md) at `d1fc0e632`, pending independent review. Handwritten proof with three partial Lean checks and finite experiments. Review and priority open.

## Scope and comparison

Take $2m$ disjoint groups of $r$ signs with known pairing. The system description in canonical order is $`m,r`$ and the integer part of the width, using $`O(\log(mr))`$ bits in the range below. As in the exact-level test, the summary is prescribed before fitting. For group sums $`A,B\in\mathbb Z^m`$ write

```math
 T=A^\top B,\qquad F_w=\{|T|\le w\},\qquad S=r\sqrt m,\qquad P_w=U(\cdot\mid F_w)
```

with $U$ the fair product law. The measured variable here can be just the one-bit membership indicator. Charge the number $`K_\epsilon(P)`$ of visible pairwise Gibbs components for whole-word TV error at most a fixed $`0\lt\epsilon\lt1`$. Only the label is hidden. Graphs, fields, strengths, precision, sampling time and randomness are unrestricted. Include component limits. Define $`g_w(\epsilon)`$ to be the worst count over quadratics exponentiated and normalized on $`F_w`$, taking closure after restriction. These targets all have conditional component cost one inside the band.

Let **both** $`m,r\to\infty`$ without a relation between them. With natural logarithms,

```math
 \begin{aligned} 1\le w=o(S):\quad &\log K_\epsilon(P_w)\sim m\log s,\qquad s=\min\{\sqrt r,S/w\},\\[0pt]
 1\le w=O(S):\quad &\log g_w(\epsilon)\sim m\log r . \end{aligned}\qquad (1)
```

For the uniform target, narrowing the band below $`\sqrt{mr}`$ gives no further leading cost. Widening above this scale can reduce it. For example $`w=S/r^{1/4}`$ gives coefficient $`1/4`$ on $`m\log r`$, against $`1/2`$ at unit width. A suitable quadratic background retains coefficient one even for $`w=S`$. This is a statement about enforcing a specified event, with no learning or identifiability assumption.

The [checked band argument](j20-check-band.md) at `72023807a` verifies [the stable-rank result](j20-mix-band.md) at `34f0bd078` on the stable-rank scale, here $2m$. Its lower bound of order $m$ alone misses the dependence on resolution. The exact level in `d1fc0e632` has a pivot argument that requires simultaneous equalities. Here a volume estimate replaces the pivots.

## Conditional concentration for the construction

For $`\sqrt{mr}\le w\le C_0 S`$ put $`q=S/w`$. For nonzero $B$, condition on $B$ and use the $mr$ independent signs contributing to $A$ in $T$. The conditional standard deviation is $`\sqrt r\|B\|`$. By the independent-summand [Berry–Esseen theorem, Vershynin v1, Theorem 0.1](https://arxiv.org/pdf/2602.06234v1#page=1) the conditional CDF differs from the centered normal of this variance by at most

```math
 \frac C{\sqrt r}\frac{\sum_i |B_i|^3}{\|B\|^3} \le \frac C{\sqrt r}\frac{\max_i |B_i|}{\|B\|}.
```

Here and below norms are Euclidean. The average error is $`o(1/\sqrt r)`$. Indeed $`R=\|B\|/\sqrt{mr}`$ tends to one in probability by bounded fourth moments after division of each coordinate by $`\sqrt r`$, and the maximum divided by $`\sqrt{mr}`$ tends to zero by the same moments and a union bound. The ratio in the error bound is bounded by one. The event $`B=0`$ has mass at most $`(C/\sqrt r)^m`$.

Also $`\mathbb E[1_{\{R\gt0\}}/R]=O(1)`$, using zero contribution at the origin. For $`u\ge1/\sqrt r`$, covering lattice points by disjoint unit cubes and using $`\mathrm{vol}(B_2^m)\le(C/\sqrt m)^m`$ for the Euclidean unit ball gives $`\Pr(R\le u)\le(Cu)^m`$ by the binomial atom bound. Sum dyadically from $`1/\sqrt r`$ to a sufficiently small fixed constant, or integrate $`u^{-2}\Pr(R\le u)`$. Below $`1/\sqrt r`$ the nonzero reciprocal is at most $`\sqrt{mr}`$, which multiplied by $`(C/\sqrt r)^m`$ is negligible.

Thus $`p_w=U(F_w)\asymp 1/q`$ in this range. For the lower bound restrict to $`1/2\le R\le2`$ and use the centered normal interval probability. For the upper bound use the maximum normal density and the reciprocal moment. The averaged CDF error is $`o(1/q)`$ including the lower endpoint.

## Uniform and worst-case upper constructions

First, for all these bands and smaller ones down to unit width the fair mass is at least $`c/(r^2\sqrt m)`$ by the feasible central level in `d1fc0e632`. Pin all left sums and the exact integer value of $T$ by the squared penalties there. This costs at most $`(r+1)^m(2\lfloor w\rfloor+1)`$ components for every restricted background, enough for the second upper bound in (1). For the uniform target at $`w\le\sqrt{mr}`$, throw away $`\|A\|^2\gt mr\log r`$. Under $U$ this costs at most $`2^{m/2}r^{-m/4}`$ by the exponential moment in that proof. Thus it costs $`o(1)`$ conditionally. Pinning the remaining $`(C\sqrt{r\log r})^m`$ or fewer left vectors costs $`\tfrac12 m\log r+o(m\log r)`$ in log count, including the exact measured values.

For $`\sqrt{mr}\le w\le C_0 S`$, use real centers $`z\in\mathbb R^m`$ and $`v\in[-w,w]`$. Write $`\phi_\tau`$ for the centered normal density of covariance $`\tau^2 I`$ in the dimension of its argument. Choose a fixed small $`\delta\gt0`$, set $`\sigma=\delta w/\sqrt{mr}=\delta\sqrt r/q`$, and integrate the positive weights

```math
 W_{z,v}(A,B)=\phi_\sigma(z-A)\,\phi_{\delta w}(z^\top B-v). \qquad (2)
```

Each log weight is quadratic in the original signs for fixed centers. Integrating over $`dz\,dv`$ gives the conditional probability

```math
 H(A,B)=\Pr\{|T+\delta w\sqrt{1+R^2}\,G|\le w\mid A,B\},\qquad G\sim N(0,1).
```

Given $`B,G`$, a changed indicator requires $T$ in a union of at most two intervals of total length at most $`2\delta w\sqrt{1+R^2}|G|`$ around the endpoints. Conditional normal comparison, including possible endpoint atoms, gives

```math
 \mathbb E_U |H-1_{F_w}|\le C\delta/q+o(1/q).
```

Indeed the density bound uses $`\mathbb E[1_{\{R\gt0\}}\sqrt{1+R^2}/R]=O(1)`$ and the interval errors average to $`o(1/q)`$.

It remains to count **finite** centers. Put $`Q_0=\max(2,q)`$, and restrict $z$ to the ball of radius $`L\sqrt{mr\log Q_0}`$ for a sufficiently large fixed $L$. Under $U$ the integrated loss is at most the tail for $`A+\sigma G_m`$, with $`G_m`$ an independent standard normal vector. Its independent coordinates have subgaussian variance proxy $`r+\sigma^2=O_{C_0}(r)`$ for $`\delta\le1`$. The same exponential moment gives loss $`\exp(-\Omega(m\log Q_0))=o(1/q)`$.

Sample uniformly on that ball times the center interval and multiply (2) by this domain's volume. The resulting random weight $Z$ lies in $`[0,D]`$, where

```math
 D=(C Q_0\sqrt{\log Q_0}/\delta)^m C/\delta
```

by the ball volume estimate and maximum Gaussian densities. Its mean $`H_0`$ is the truncated integral. For an average of $M$ such weights, Cauchy and $`\mathbb E Z^2\le D H_0`$ bound expected $`L^1(U)`$ error to $`H_0`$ by $`\sqrt{D\mathbb E_U H_0/M}`$. Choose $`\delta`$ small and then $`M=\lceil C_{\epsilon,C_0} D Q_0\rceil`$ large enough that some average has total error to $`1_{F_w}`$ below $`\epsilon p_w`$. Normalizing costs at most that error divided by $`p_w`$ in TV. The normalized average is a mixture with weights proportional to component normalizers. Hence $`\log M\le(1+o(1))m\log q`$ when $`q\to\infty`$, and $`\log M=O_{\epsilon,C_0}(m)`$ for bounded $q$.

## Lower bound for a bilinear slab

Here is the estimate used for both backgrounds. Take independent integer vectors $`X,Y`$ and suppose

```math
 \Pr\{|X^\top JY|\le w\}\ge p\gt0,
```

where $J$ exchanges paired coordinates. They have densities bounded by $`D_X,D_Y`$ respectively relative to two product references. Take $d$ coordinates closed under $J$, with individual reference atoms at most $`\theta`$ on these coordinates for both laws. Assume $`\|X_{\rm sel}\|,\|Y_{\rm sel}\|\le R_0\sqrt d`$ on their supports, $`R_0\ge1`$. Coordinates outside the selection may contribute arbitrarily. For fixed $p$,

```math
 1\le D_XD_Y\left[C_p\theta^2\left(R_0+\frac{w}{\sqrt d}\right)\right]^d. \qquad (3)
```

The two factors $`\theta`$ price the two integer vectors separately.

### Many columns force a large determinant

Draw $6d$ independent copies of $Y$ against one $X$. The probability of simultaneous acceptance is at least $`p^{6d}`$ by Jensen. Let $`y_j`$ be the selected part of $`JY_j`$. Among subsets $I$ of $3d$ columns, choose one maximizing $`\det H_I`$ for

```math
 H_I=d\,\mathrm{Id}_d+\sum_{j\in I}y_jy_j^\top .
```

Put $`H=H_I`$. The chosen leverages $`a_i=y_i^\top H^{-1}y_i`$ sum to at most $d$ by trace, so some $`a_i\le1/3`$. For any omitted $j$, the determinant ratio after swapping $i$ for $j$ is

```math
 (1-a_i)(1+a_j)+(y_i^\top H^{-1}y_j)^2\le1 .
```

This is the rank-two exchange calculation in [Madan, Singh, Tantipongpipat and Xie, COLT 2019, proof of Lemma 9, Claim 1](https://proceedings.mlr.press/v99/madan19a/madan19a.pdf#page=7). It follows directly by applying the matrix determinant lemma to the two columns with signs $`-1,+1`$, with the fixed regularization included in $H$. Thus **all** omitted columns have $`a_j\le1/2`$.

For a fixed subset, condition only on its columns. The probability that a fresh projected column lies in $`y^\top H^{-1}y\le1/2`$ is at most

```math
 D_Y(C\theta/\sqrt d)^d\sqrt{\det H}.
```

Indeed add independent uniform noise on $`[-1/2,1/2]^d`$. The resulting density is at most $`D_Y\theta^d`$ by disjoint cubes, and every such perturbed point stays in $`y^\top H^{-1}y\le4`$ since $`H\succeq d\,\mathrm{Id}_d`$. Use the ellipsoid volume. Consequently, except on a set of probability at most $`p^{6d}/2`$, the maximizing subset satisfies

```math
 \sqrt{\det H}\ge D_Y^{-1}(c_p\sqrt d/\theta)^d . \qquad (4)
```

To see this, if a fixed candidate lies below the threshold, the chance all $3d$ independent omitted columns pass is at most $`(Cc_p)^{3d^2}`$. Union over at most $`2^{6d}`$ subsets, taking $`c_p`$ sufficiently small. This union is essential because the maximizing subset sees all columns.

### The common row must fit a small ellipsoid

Now fix the columns outside the exceptional event. To bound the simultaneous probability for $X$, first pay $`D_X`$ and work with the product reference retaining the selected norm constraint. Fix all unselected coordinates of $X$, so each of the selected $3d$ tests has form $`|x^\top y_i+b_i|\le w`$ for a fixed offset $`b_i`$ and $`x=X_{\rm sel}`$. Add independent uniform cube noise $e$ as above. The noise energy obeys

```math
 \mathbb E\sum_{i\in I}(e^\top y_i)^2 =\frac1{12}\sum_{i\in I}\|y_i\|^2\le d^2R_0^2/4.
```

By Markov, every passing row with the norm bound lands with probability at least one half inside

```math
 d\|z\|^2+\sum_{i\in I}(z^\top y_i+b_i)^2\le C(d^2R_0^2+dw^2),\qquad z=x+e.
```

The quadratic matrix is $H$, and the minimum of the left side is nonnegative. Completing the square and using the volume bound, the simultaneous probability is at most

```math
 2D_X\theta^d\,\frac{(C(\sqrt d R_0+w))^d}{\sqrt{\det H}} .
```

This bound is uniform over the unselected row coordinates. Substitute (4) and compare to the required contribution at least $`p^{6d}/2`$ from good column draws. Absorbing constants into $`C_p`$ gives (3).

## From mixture overlap to the two independent vectors

We give the transfer explicitly to track the coefficient of $`\log M`$. On a product of fair signs with unweighted or integer-weighted group sums write $`P=U(\cdot\mid F_w)`$ and $`b=-\log U(F_w)`$. In the two applications put $`h=s`$ or $`h=r`$ respectively, with $`h\to\infty`$. Assume $`b=o(m\log h)`$ and $`\log M=O(m\log h)`$, since a larger cost needs no obstruction. Let $`\alpha=1-\epsilon`$.

For the competitor $`Q=\sum_j\pi_j q_j`$ retain pointwise the common mass $`\min(P,Q)`$, split according to the label posterior. As in [grouped products, (3)–(5)](j20-mix-grouped.md), discard labels retaining less than $`\alpha/2`$ of their own mass. One remaining label has weighted retained mass at least $`\alpha/(2M)`$. Its normalized retained law $`R_*`$ on the band obeys

```math
 R_*\le (2/\alpha)q_j,\qquad R_*\le(2M/\alpha)e^b U .
```

Draw twice independently under $`R_*`$ and condition on the agreement mask of the two words. Write $`X,Y`$ for contributions of the agreeing and differing signs respectively to the first word's vector of sums. The second vector of sums is $`X-Y`$ and the first is $`X+Y`$. Both pass the band, so

```math
 |X^\top JY|=\tfrac12|T(X+Y)-T(X-Y)|\le w .
```

Under $`q_j^{\otimes2}`$ the two parts are independent given the mask because mixed quadratic terms cancel. The same holds under limits at every positive mask. The retained conditional mutual information of $`X,Y`$ averages at most $`2\log(2/\alpha)`$ by data processing and the KL chain rule. Under $`U^{\otimes2}`$ the mask is fair and the conditional reference is a product of independent fragment sums.

Any desired property of masks with fair failure probability $`\exp(-\omega(m\log h))`$ holds with retained probability $`1-o(1)`$ by the pointwise bounds. Choose a mask having that property, retained-to-fair probability ratio at least $`1/4`$, and conditional mutual information $`O_\alpha(1)`$. This follows from Markov and the ratio exclusion costing at most $`1/4`$. The joint law is bounded by $`\Delta=4(2M/\alpha)^2e^{2b}`$ times the conditional fair reference.

To obtain independent vectors at the same cost, let $`f,g`$ be the marginal densities of this joint law relative to their fragment references. Where $`fg\gt4\Delta`$ the joint mass is at most one fourth the product of the marginal masses. Thus the product of the marginals gives mass bounded below to simultaneous slab membership and $`fg\le4\Delta`$, by binary KL applied to an event of joint mass at least $`3/4`$. Discard marginal densities below a sufficiently small fixed constant. For fixed $`\eta\gt0`$, bin each remaining log density with width $`\eta m\log h`$. There are boundedly many bins since the densities are at most $`\Delta`$. Some pair of bins contains a fixed positive product mass passing both tests. Normalize the two marginal restrictions separately in this pair. The resulting independent vectors pass the slab with probability bounded away from zero and have density bounds

```math
 \log(D_XD_Y)\le 2\log M+2\eta m\log h+o(m\log h). \qquad (5)
```

This uses the product bound at one witness in the two bins and bounded normalization losses. It preserves the leading coefficient by paying the joint density bound once.

### Uniform background

Take $`h=s`$. For $`w\le\sqrt{mr}`$ use the central mass bound, giving $`b=o(m\log s)`$. Otherwise use $`p_w\asymp1/s`$. Fix small $`\eta\gt0`$. All but $`\eta m`$ pairs have every group split into two fragments of size at least $`r/4`$, with fair failure probability $`\exp(-\Omega_\eta(mr))`$ by independent binomial tails. Select all these good pairs, so $`d\ge2m(1-\eta)`$ and $`\theta=C/\sqrt r`$.

Under either fragment reference the squared selected norm exceeds $`C_1 dr\log s`$ with probability at most $`2^{d/2}\exp(-C_1 d\log s/4)`$ by the sign exponential moment. Choose $`C_1`$ sufficiently large relative to the cost bound, so the tilted marginals still lose $`o(1)`$ mass. Normalize each independently on this norm event's complement. This keeps (5) and a positive constant acceptance, giving $`R_0=\sqrt{C_1r\log s}`$ in (3). Therefore

```math
 \log(D_XD_Y)\ge d\left(\log s-\tfrac12\log\log s-O(1)\right)
```

since $`w/(r\sqrt d)\le C/s`$ and $`s\le\sqrt r`$. Combining with (5) and taking $`\eta`$ arbitrarily small proves the first lower bound of (1).

### Hard quadratic background

Use the tying construction in [grouped products](j20-mix-grouped.md). For completeness, in each group tie disjoint sets of signs in $L$ copies of each size $`1,2,\ldots,2^{k-1}`$ **running over powers of two**, with $L$ even of order $`\sqrt{\log r}`$ and $k$ maximal such that $`L(2^k-1)+(r\bmod2)\le r`$. Leave an optional sign for odd $r$ and pin the remaining balanced signs. Equality and pinning are quadratic penalties. Conditioning the competitor on these constraints can only increase overlap with the tied target. Identifying each tied set as one sign leaves quadratic scores, including conditional limits for positive event masses. Thus the fair reference in this application is over these independent representatives before imposing the band.

For even $m$, collision of the symmetric half sums gives central mass $`\Omega(1/(r^2\sqrt m))`$ using their variance bound $`mr^4`$. For an odd extra pair, split the $L$ copies in halves in each group. A collision of the two halves, negating one by symmetry, gives sum zero before the optional sign with probability at least $`1/(2r+1)`$. Thus hitting the central value still gives $`b=O(\log r+\log m)=o(m\log r)`$. Take $`h=r`$.

Within either fragment of each group, each binary weight is missing independently across weights with probability $`2^{-L}`$. Both fragments retain at least $`(1-\eta/3)k`$ distinct weights except with probability $`\exp(-\Omega_\eta(kL))`$. One sign per retained weight gives distinct binary sums, so every such fragment has atom at most $`r^{-1+\eta}`$ for large $r$ since $`k\sim\log_2 r`$. Thus $`d\ge2m(1-\eta)`$ selected coordinates in whole pairs have this bound except on masks of fair probability $`\exp(-\Omega_\eta(mkL))`$. The latter is $`\exp(-\omega(m\log r))`$. Take $`R_0=r`$ deterministically in (3). Throughout $`w=O(S)`$ this implies

```math
 \log(D_XD_Y)\ge d\big((1-2\eta)\log r-O(1)\big).
```

Equation (5) proves the second lower bound by taking $`\eta`$ arbitrarily small. The tied target belongs to the stipulated restricted closure. Finite quadratic scores give the same lower order and leading coefficient by taking positive approximations with fixed slack in TV.

## The fluctuation scale and verification scope

If $`w/S\to\lambda\in(0,\infty)`$, [the dense profile theorem](j20-mix-dense.md) at `bdf00afc4` gives a complementary comparison, subject to that proof's review. Here $`T/S`$ has variance one and stable rank $2m$. The moving indicator can be replaced in TV after normalization by the fixed profile $`1_{[-\lambda,\lambda]}`$ by the uniform CLT and zero Gaussian boundary mass. Let $`a=\Pr(|G|\le\lambda)`$ for $G$ standard normal. Every translate of this normal puts mass at most $a$ on the interval by unimodality, and the centered normal attains TV $`1-a`$ from the interval-conditioned normal. Thus for $`\epsilon\lt1-a`$ the uniform log count is $`\Theta(m)`$, using (2) for the upper bound. For $`\epsilon\gt1-a`$ the fair law itself works eventually. No assertion at equality. Neither this comparison nor (1) bounds estimation cost from data.

Searches for determinant leverage and Gaussian level approximation identified the exchange and Berry–Esseen calculations cited above. The [formal checks](j20-mix-resolution.lean) cover the small inside leverage from the trace inequality, the outside bound from the swap inequality, and the perturbed sum of squared slab errors. Trust zero with only the standard axioms. The determinant formula, entropy transfer, volume, concentration and construction arguments remain handwritten. The [finite tests](j20-mix-resolution.py) check 2,340 exact swap inequalities including singular designs before regularization and columns scaled by $`2^{80}`$, and 14,742 exact noise second moments with offsets. Five exact histograms of $`(T,\|B\|^2)`$ test Gaussian smoothing in floating point. These use noninteger widths to avoid treating numerical convergence at a boundary atom as evidence. Reopen for restrictions on the background that rule out ties or force different dependence on width. No claim of independent verification or novelty.
