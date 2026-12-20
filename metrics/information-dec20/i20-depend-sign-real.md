# Arbitrary real slices when the contrast survives deletion of one complementary pair

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Binary affine tests](i20-depend-sign-walsh.md) at `94341c458`, [label costs](i20-depend-sign-choice.md) at `f4ca2f585`, [real slices](i20-depend-sign-slices.md) at `72bb7be25`. Author proof with partial checks. Independent review and priority open. No class obligation changes.

## Result

Use the [vanishing sign-drift setting](i20-depend-sign.md#sign-without-the-whole-conditional-row). A positive law $P$ on $r$ visible binary triples has a full conditional floor $`s\gt 0`$ and absolute alternating conditional log contrast at least $`d\gt 0`$ everywhere. Write $`\pi(t)=(-1)^{|t|}`$, let $`\bar v`$ complement all three bits of $v$, and let $`\sigma_i`$ be the sign of the contrast at the actual exterior. Mean sign disagreement after conditional resampling at a fixed independent free density $`p\gt 0`$ vanishes.

Impose this additional condition on the target. Leave a uniform set $S$ of $m$ triples free and test a uniform $`i\in S`$. Write $`V_i`$ for the product of the three bit marginals at $i$ under $P$ given the pins outside $S$, and $`p_i`$ for its **full** conditional row given all the other triples. Require that, with probability tending to one, for every $v$,

```math
\sigma_i \sum_{t\notin\{v,\bar v\}}\pi(t) \log\frac{p_i(t)}{V_i(t)}\ge d_*\gt 0. \qquad (1)
```

Here and below probabilities for this test use the actual target. Require the convergence uniformly for $`\alpha r\le m\le pr/3`$ for each fixed $`\alpha\gt 0`$. Thus no control on the rate at very small $m$ is needed. The condition allows exceptional exteriors and depends only on $P$.

Consider mixtures of $K$ laws on the visible bits. Each law is a product of arbitrary positive bit weights restricted to an arbitrary real affine solution set. Different labels may use unrelated equations, even a different direction at every position. These are limits of visible unary and pairwise laws by a squared penalty for each equation. No bounds on precision, number of equations or normalization are required. Only the label count is charged.

Assume at most a fixed number of positive components at each word. Then **fixed positive overlap requires $`\log K=\Omega(r)`$**. More generally let $`q_j`$ include its mixing mass and $`Q=\sum_j q_j`$. It suffices to have positive label costs $`c_j`$ with

```math
\sum_{j:q_j(x)\gt 0} c_j\le C,\qquad q_j(x)\le C c_j Q(x)\qquad\text{for all }x,j . \qquad (2)
```

This includes equal posterior probabilities on a fixed number of active labels at each word, even a number growing with $r$. Costs can be truncated at $C$. This bound improves the earlier polynomial obstruction on those real slices meeting the extra assumptions. The binary theorem needs no deletion assumption. The final example below tests why deletion matters for this proof.

## Choose a section

Assume to the contrary $`\log K=o(r)`$ and overlap at least $`a_0\gt 0`$. We can take uniform components. Round each univariate log odds coefficient to mesh $`1/r^2`$. The linear score changes by at most $`3/r`$. Within each original solution set split further by the rounded linear score, retaining scores within $`r^2`$ of the maximum. The omitted mass is at most $`8^r\exp(-r^2+6/r)`$ in each component. There are only polynomially many retained levels. Replacing weights at each level by their mean changes the positive densities by factors between $`e^{-6/r}`$ and $`e^{6/r}`$. Retain the original cost for each sublabel, since at most one is present at any word for each original label. Normalize the whole retained mixture. The first part of (2) stays valid. For the second part, rather than comparing to the potentially smaller new mixture at exceptional words, we may use the bound

```math
q'_j(x)\le 2 C c_j Q(x)
```

for each new subweight with its corresponding old cost and the **old** mixture. On the set $`Q'\ge Q/2`$ this gives the new inequality with $`4C`$, and the complementary set has vanishing $`Q'`$ mass by TV approximation. Below we simply discard this exceptional mass from lower estimates. Use $`Q,q_j`$ henceforth for the new mixture and its terms. Its overlap is still bounded below.

Let $`\mu`$ be the normalization of $`\min(P,Q)`$. Both $`D(\mu\Vert P)`$ and $`D(\mu\Vert Q)`$ are bounded. Choose a lower free size $`a\to\infty`$ with $`a/r\to0`$, $`\log K=o(a)`$ and the convergence in (1) uniform for $`a\le m\le pr/3`$. This is possible by a diagonal choice. Choose $m$ in this interval with probability proportional to $`1/m`$, and take $S$ as in (1). Two facts about the pins are useful.

1. The mean conditional total correlation per free triple under $Q$ tends to zero. The [harmonic entropy identity](i20-depend-orientation.md#pin-the-law-shared-by-target-and-proposal) bounds the sum of these means weighted by $`1/m`$ by $`\log 8`$ before dividing by the divergent normalizer.
2. The average TV discrepancy of the two coarse triple rows under $P$ and $Q$ vanishes for a random test with pins drawn under $`\mu`$. Compare each to the coarse $`\mu`$ row by the chain rule in random reveal order. The sum over free sizes of the mean divergences is bounded, hence the weighted means tend to zero. Apply Pinsker.

The mean sign prediction error from the pins tends to zero by [mask refinement](i20-depend-sign.md#a-lower-bound-for-arbitrary-mixtures). Choose fixed $S$ and pins with conditional overlap bounded below, both errors in (1) and sign prediction vanishing on average over $i$ under the conditional target, both properties above, and vanishing conditional $Q$ mass on the exceptional set from rounding. To justify simultaneous selection draw pins under $`\mu`$, which is dominated by fixed multiples of both laws. The mean conditional overlap is bounded below, since the mass shared at each pin is at most the sum of its two marginal probabilities times its conditional overlap. Equivalently, pins with conditional overlap below $`\epsilon`$ carry at most $`2\epsilon`$ of total shared mass before normalization. We can also require the ratio of the two pin probabilities bounded above and below by fixed positive constants, by the same domination. Conditionalizing the subweights on the $Q$ pins preserves (2) wherever it holds. Uniform components remain uniform on affine sections. From here all laws are conditional on the chosen pins and only $m$ free triples are used.

Let $U$ be the product of the $m$ coarse **triple** marginals under $P$ and $`V=\bigotimes_i V_i`$ the product of the individual bit marginals. All triple entries of $U$ are at least $s$, and the entries of each $`V_i`$ are at least $`s^3`$. By the two pin properties,

```math
D(Q\Vert U)=o(m).
```

Indeed the extra sum of the row divergences is $`o(m)`$ by uniform continuity with the floor. Hence with conditional mixing probability tending to one the component laws $`B_j`$ satisfy $`D(B_j\Vert U)=o(m)`$ uniformly on that collection. The mean is at most $`D(Q\Vert U)+\log K`$ by the chain rule. Call these labels good.

## An affine section cannot hide extensive within-triple correlation

We show for each good label with support $E$ that

```math
\log |E|=H(V)+o(m),\qquad D(B_j\Vert V)=o(m). \qquad (3)
```

First $`U(E)\ge\exp(-o(m))`$ by conditioning. Also $`\log |E|=H(U)+o(m)`$, since $`B_j`$ is uniform and the average TV discrepancy of its triple marginals from those of $U$ tends to zero by the product divergence bound. Thus its mean negative log $U$ differs from $`H(U)`$ by $`o(m)`$.

Here is an elementary independence comparison. For a product of paired variables $`(A_l,D_l)`$ with a fixed finite alphabet and fixed joint floor, there exists $`1\lt q\lt 2`$ depending only on the floor and alphabet such that for all nonnegative functions

```math
\mathbb E f(A)g(D)\le \|f\|_q \|g\|_q
```

using marginal probability norms. For one site, split off a fixed mass $`\epsilon\gt 0`$ of the independent coupling, leaving the same marginals in the remainder. The covariance is at most $`(1-\epsilon)`$ times the product of standard deviations. For $q$ sufficiently close to two,

```math
\|f\|_q^2\ge (\mathbb E f)^2+(1-\epsilon)\mathrm{Var}(f).
```

Indeed normalize $`\|f\|_q=1`$, so $`0\le f\le M`$ uniformly by the floor. Taylor's inequality for $`t^q`$ at the mean gives $`1-(\mathbb E f)^q\ge q(q-1) M^{q-2}\mathrm{Var}(f)/2`$. The left side is at most $`1-(\mathbb E f)^2`$. Choose $q$ near two and use Cauchy–Schwarz for the means and deviations. Tensorize by applying the one-site bound with all other arguments fixed and then applying the remaining product bound to the two fiber norms.

For any agreement event $`a(A)=b(D)`$ let $`\alpha_l,\beta_l`$ be the marginal probabilities of value $l$. Its joint probability is bounded by

```math
\sum_l(\alpha_l\beta_l)^{1/q} \le\left(\sum_l \alpha_l\beta_l\right)^{2/q-1},
```

by Hölder and $`\sum_l\sqrt{\alpha_l\beta_l}\le1`$. An affine solution set is such an agreement between the first column's contribution and the required complementary sum from the other two. Apply the comparison to separate the first bit from its partners at all sites, and again to separate the second from the other two. All intervening single-triple floors are bounded below. Thus $`V(E)\ge\exp(-o(m))`$.

Under $V$ the negative log density is a sum of independent bounded terms, so its fixed linear deviations from $`H(V)`$ have exponentially small probability. Therefore $`\log|E|\ge H(V)-o(m)`$. Together with the earlier identity and $`H(U)\le H(V)`$ this gives the first part of (3). The same marginal comparison as before gives the second, now using the bounded bit log weights. All estimates are uniform on good labels.

## A product phase expansion and its signed test

Fix a real frequency $y$. Use counting measure for all vector norms. Write $`z_0=1/2+iy`$. We need the vector

```math
F=\sum_{j\ \mathrm{good}} c_j^{1-z_0} q_j^{z_0}
```

with powers set to zero at zero. It has norm at most $`\sqrt C`$ by Cauchy–Schwarz and the first part of (2). Up to an error tending to zero in norm this vector is a sum of unit products

```math
\psi_\theta(x)=V(x)^{z_0} \exp(i\theta\cdot x)
```

with sum of absolute coefficients $`\exp(o(m))`$.

Here are details. On each good support $E$ keep only words with $`|\log (|E| V(x))|\le o(m)`$ for a suitably slowly shrinking relative tolerance. Under the uniform law on $E$ the omitted fraction tends to zero by (3) and the marginal bounds, or directly by transferring the exponential tails under $V$ using $`D(B_j\Vert V)=o(m)`$. For the latter, if $`V(A)\le e^{-cm}`$ then $`cm B_j(A)\le D(B_j\Vert V)+\log 2`$ by projecting to the event. The cutoff costs $`o(1)`$ in the norm of the whole vector by (2) and Cauchy–Schwarz on omitted terms.

For this expansion use a rounded negative log $V$ score, affine in the bits, with coefficients rounded to mesh $`m^{-2}`$ and the constant unchanged. It differs by $`O(1/m)`$, so the cutoff may equivalently be made on this rounded score with the same tail justification. There are polynomially many levels by the floor. On each retained level the scalar factor required to turn $`V^{z_0}`$ into $`|E|^{-z_0}`$ can be taken constant up to uniform relative complex error $`o(1)`$, and has magnitude $`\exp(o(m))`$. The total approximation error is still $`o(1)`$ by the same norm estimate.

The indicator of $E$ intersected with one level is an average of bitwise phases up to constant phase factors. Indeed express all coefficients of its equations and their right sides in a finite rational basis of their real span over the rationals. Clear denominators to obtain integer equations and use a modulus greater than every absolute residual on the finite domain. Averaging roots of unity for the equations gives the indicator exactly. There is no bound required on the number of terms of this average. The additional cost factors and the number of labels and levels contribute only $`\exp(o(m))`$ to the sum of coefficient moduli, proving the expansion.

Let $`\tau_i`$ be the sign predicted from the pins. On triple $i$ define a local matrix

```math
M_i(t,v)=\frac{\tau_i\pi(t)}{8} \mathbf1_{\{t\notin\{v,\bar v\}\}} V_i(t)^{-1/2+iy} V_i(v)^{-1/2-iy}.
```

Its norm is bounded by a constant depending only on $s$. In every product above the expectation of $`M_i`$ is zero. The marginal amplitude powers cancel, leaving the sum of $`\pi(t)\exp(i\theta_i\cdot(v-t))`$ on the retained pairs. For each allowed directed difference at least one coordinate agrees, and flipping both entries there cancels the term. Removing the diagonal is useful because now each column sums to zero before the marginal factors.

It follows that

```math
\left\|\frac1m\sum_i M_i F\right\|_2=o(1). \qquad (4)
```

For detail, first take the Hermitian parts, then the Hermitian matrices given by the skew parts divided by $i$. For either choice the local measurements commute on different sites. On each unit product the spectral law of their average is the law of the average of independent bounded centered variables, by the tensor product spectral decomposition. Its projection outside any fixed interval $`[-\epsilon,\epsilon]`$ has norm exponentially small in $m$ by Hoeffding. The expansion budget and triangle inequality give vanishing projected norm for $F$. The average operator norm is bounded everywhere, and on the remaining spectral subspace it is at most $`\epsilon`$. Since $`\|F\|\le\sqrt C`$, letting $`\epsilon`$ decrease proves (4) for both parts.

## Recover the deleted contrast

For a tested triple write the word as $`(t,z)`$ where $z$ is its exterior. Use the smooth test in [the signed average](i20-depend-sign-walsh.md#detecting-the-contrast-by-one-signed-average) with $`\phi'(h)=\min(1,\max(0,1+h/H))`$, $`\phi(-\infty)=0`$ and a large fixed parameter $H$. For good labels and $`q_j(v,z)\gt 0`$ set

```math
w=\frac{q_j(v,z)}{V_i(v)},\qquad h_t=\log\frac{P(t,z)c_j}{V_i(t) w}.
```

Consider

```math
A=\frac1{8m}\sum_i\sum_{z,v,j\ \mathrm{good}}\tau_i w \sum_{t\notin\{v,\bar v\}}\pi(t)\phi(h_t).
```

The inner sum of signed heights, with its multiplier, is precisely the one in (1) before applying $`\phi`$, with predicted sign. On a successful exterior the inner signed test is therefore at least $`d_* \phi'(h_v)-3L^2/H`$ for $`L=4\log(1/s)`$, since $`|h_t-h_v|\le L`$ and there are six Taylor errors. The total comparison weight at each test is at most $`s^{-3}`$.

For fixed overlap on this section, words with $`P\ge b Q`$ carry a positive constant of shared mass for sufficiently small fixed $`b\gt 0`$. The exceptional set in (2), bad labels, and unsuccessful exteriors cost $`o(1)`$ in shared mass split by the posterior. This uses domination by $Q$ for the first two losses and by $P$ for the third. On remaining roots $`h_v\ge\log(b/(4C))`$ by (2), so $`\phi'(h_v)\ge 1/2`$ for sufficiently large fixed $H$. The weights $w$ dominate the individual shared root weights. On unsuccessful exteriors the entire absolute contribution is $`o(1)`$ because

```math
w\phi(h_t)=\frac{\sqrt{P(t,z)}\sqrt{c_j q_j(v,z)}}{\sqrt{V_i(t)V_i(v)}}f(h_t), \qquad f(h)=e^{-h/2}\phi(h).
```

Indeed $f$ is bounded, $`\|\sum_j\sqrt{c_jq_j}\|_2\le\sqrt C`$, and we can apply Cauchy–Schwarz for each of the eight binary shifts between $t$ and $v$ as in the Walsh proof. Thus $A$ stays bounded below by a fixed positive constant.

Yet inserting the absolutely integrable [Fourier representation of the same test](i20-depend-sign-choice.md#apply-the-height-test-with-the-retained-terms) in frequencies $`e^{-iyh}`$ gives at each fixed $y$ exactly

```math
\left\langle P^{z_0},\frac1m\sum_i M_i F\right\rangle
```

with conjugation on the first argument. This tends to zero by (4) and is uniformly bounded. Dominated convergence gives a contradiction, proving the real-slice result.

## A nonproduct test case

In the [damped channel construction](i20-depend-bounded.md#list-cap-and-all-conditional-rows) take $`t\to\infty`$, $`t=o(r)`$ in its notation. Its maximum density ratio to uniform is $`\exp(o(r))`$. Thus the divergence from uniform is $`o(r)`$, and for every $`m\ge\alpha r`$ the mean divergence of the pinned triple marginals from uniform is $`o(1)`$ uniformly. This follows by conditioning and product subadditivity, dividing by $m$. Hence $`V_i`$ approaches uniform in probability on the required scales.

With probability tending to one every full row before damping has four even weights $`5/3`$, one odd weight $`11/3`$ and three unit odd weights up to scale. The smallest deleted log contrast is $`3\log(5/3)-\log(11/3)\gt 0.2`$. Damping changes it by at most $`3/64`$, since the range of the log correction is at most $`1/64`$. Thus (1) holds, for instance with $`d_*=0.1`$. The new conclusion applies even though the maximum density ratio to a single uniform proposal can be subexponential. This illustrates the difference between the two error criteria.

## Why the omitted term matters

Here is a finite obstruction to simply extending the signed test by changing its function of one pair of log heights. The [exact replay](i20-depend-sign-real.py) gives nine templates. Each assigns integer exponents $`a_t`$ to the four even words and their respective complements. Use all 24 simultaneous permutations of these four pairs. A row has probabilities $`p_t=8^{a_t}/Z`$ where $`Z=\sum_t8^{a_t}`$. Give each permuted row probability proportional to the integer weight in the script times its own $Z$. These 216 rows have floor at least $`8^{-5}`$ and all have contrast $`\log8`$.

For each ordered pair $`(t,v)`$, put mass $`p_v`$ at $`\log(p_t/p_v)`$ and average over rows. **The resulting measure depends only on the ordinary vector difference $`t-v`$.** This equality is checked by comparing integer histograms for all 64 pairs across the 27 directed differences. Thus for any matrix $B$ with $`\sum_{t-v=h}B(t,v)=0`$ at every difference $h$, and any scalar test $g$,

```math
\mathbb E\sum_{t,v}B(t,v)p_v\,g(\log(p_t/p_v))=0.
```

This cancellation constraint on $B$ is equivalent to zero expectation on all bitwise product phases with uniform moduli, by independence of Fourier modes on the torus. It includes the test used in (4) at uniform $`V_i`$ up to constants. The smallest deleted contrast in the example is $`-3\log 8`$. Thus the sign of the full contrast cannot alone give a positive lower bound for such a pair test. This is a local diagnostic counterexample only. It does not construct growing target laws with a cheap approximation.

## Checks

[Lean](i20-depend-sign-real.lean) checks the 48-term directed-difference cancellation, deletion arithmetic, a scalar correlation inequality and summation of projected tails with standard axioms on Lean 4.19.0 at trust zero. In addition to the exact histogram tests, the replay covers 64 fourth-root phase triples and 72 simultaneous equation checks. The tensorization, entropy, approximation, spectral and transfer arguments are handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-real.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-real.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
