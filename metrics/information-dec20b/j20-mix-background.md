# Which weak interactions preserve the price of measurement width?

MIX · `j20-mix-background` · start `9485331ac`. [Collective geometry](../../PROGRAM.md#general-representation-theorem) after [the uniform band calculation](j20-mix-resolution.md) at `d53b9ee31` and [the grouped exact level](j20-mix-grouped.md) at `d1fc0e632`. Handwritten extension with partial Lean checks and finite controls. Independent review and priority open.

## A price from the supplied interaction matrix

On each side take $m$ groups of $r$ visible signs, with group sums $`A_i,B_i`$ and $`T=A^\top B`$. Let $`\Pi`$ be the product **between sides** of two zero-field Ising laws, each with log score $`x^\top Jx/2`$ up to a constant. The symmetric matrices may differ. Each can have arbitrary dense signed interactions within its side, even between groups. Assume each admits a diagonal adjustment with

```math
 0\preceq J\preceq\rho I,\qquad \rho\lt1
```

for a fixed $`\rho`$. A sufficient test is spectral width at most $`\rho`$ before a scalar diagonal shift. Diagonals have no effect on the law. Also allow one interaction across sides. The target is

```math
 P\ \propto\ \Pi\,\exp(\lambda T/r)\,1_{\{|T|\le w\}} .
```

Here $`|\lambda|\le C_0`$, $`1\le w\le C_0 S`$, $`S=r\sqrt m`$, and $`m,r`$ both diverge. Define

```math
 L=\sqrt{mr},\qquad h=\min(w,r/|\lambda|),\qquad s=\frac{S}{\max(h,L)}=\min(\sqrt r,S/h)
```

with $`r/0=+\infty`$. Whenever $`s\to\infty`$, at every fixed whole-word TV tolerance $`0\lt\epsilon\lt1`$ the least count in a mixture of arbitrary pairwise Gibbs laws satisfies

```math
 \log K_\epsilon(P)=(1+o(1))m\log s. \qquad (1)
```

A single hidden label selects a law on all visible signs. Each label is free to redesign every interaction, including across sides, with arbitrary graph and strengths. Limits are allowed. The grouping, band and all background entries are known before fitting. In canonical order the grouping and integer threshold use $`O(\log(mr))`$ bits. The dense input can require $`O((mr)^2)`$ real entries plus $`\lambda`$ and the diagonal certificate. These are supplied data. Only component count is priced. Precision, sampling and normalization are free, and there is no claim about learning the matrices or reconstructing them from measurements.

For $`\lambda=0`$, (1) recovers the uniform price at every $`w=o(S)`$. The earlier worst-case background uses arbitrarily strong ties. Even without ties, **small spectral width alone on the full system is insufficient**. For example take otherwise fair signs, $`m=r`$, $`w=S/\log r`$ and any fixed small $`\lambda\gt0`$. The cross matrix is $`\lambda/r`$ on each matched group rectangle, symmetric by reflection. Its full spectral width is $`2\lambda`$. The leading log count is $`\tfrac12 m\log r`$, versus $`m\log\log r`$ at zero tilt. Thus the placement of interactions matters even if the full spectral width is required to be arbitrarily small. An external comparison with bounded $s$ is the upper bound $`O(m)`$ in log count from the same construction. We do not assert a matching lower bound at that boundary.

## Background estimates

We work **before** tilting and imposing the band. This is important when the measured event has a small normalizing constant. The [earlier concentration proof](../information-dec20/i20-synth-concentration.md) at `14f5ec1ea` uses Gaussian fields on bounded blocks. Here we also need lattice probabilities and the behavior of fields after revealing agreements.

Write $`D=J^{1/2}`$ and introduce an auxiliary vector $z$ by the joint density and mass proportional to

```math
 \exp(-\|z\|^2/2+x^\top(Dz+a))
```

for arbitrary external field $a$. Gaussian integration gives the Ising law with this added field, by [Koehler, Lee and Risteski, Lemma 2.2](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=5). Given $z$ signs are independent, with means $`\tanh(g_i+a_i)`$ for $`g=Dz`$. The negative log density of $z$ has Hessian at least $`(1-\rho)I`$, since the derivative of $`\tanh`$ lies in $`[0,1]`$. By the [Brascamp–Lieb variance inequality, Carlen, Cordero-Erausquin and Lieb v2, (1.3)](https://arxiv.org/pdf/1106.0709v2#page=2), every linear functional of $z$ has variance bounded by its squared coefficient norm divided by $`1-\rho`$, including after linear tilts of $z$. For a linear functional of $x$, conditional variance is bounded by the squared coefficient norm and the conditional mean has gradient bounded by $`\sqrt\rho`$ times that norm. Total variance gives the same bound $`1/(1-\rho)`$ on covariance operator norm for $x$, at every $a$.

At zero field, symmetry centers $`x,z,g`$. Integrating the second derivative of linear log moment generating functions thus gives subgaussian bounds for all three vectors with constant depending only on $`\rho`$. In particular for $k$ orthonormal rows $V$ and any of these vectors $Z$, integrating against an independent standard normal in $k$ dimensions yields

```math
 \mathbb E\exp(c\|VZ\|^2)\le C^k. \qquad (2)
```

Constants below may depend on $`\rho,C_0`$ and fixed tolerance. All Euclidean norms are denoted by $`\|\cdot\|`$.

### Group atoms, both ways

For independent signs with means $`\tanh g_i`$ over a set $I$ of size $n$, the maximum atom of their sum is at most

```math
 C\left(\sum_{i\in I}\mathrm{sech}^2 g_i\right)^{-1/2} \le \frac C{\sqrt n}\exp\left(n^{-1}\sum_{i\in I}|g_i|\right). \qquad (3)
```

Indeed the absolute characteristic function is bounded by $`\exp(-\sin^2(t)\sum_i\mathrm{sech}^2 g_i/2)`$ and integration over one period proves the first inequality. Jensen and $`\cosh u\le e^{|u|}`$ give the second. On $`\|g\|^2\le Cmr`$ the product of these bounds for the $m$ sums of a side is at most $`(C/\sqrt r)^m`$, by Cauchy. The excluded probability is $`\exp(-\Omega(mr))`$ by (2). Thus the **joint** sum vector has maximum atom at most $`(C/\sqrt r)^m`$ after changing constants.

Conversely, each specified vector of compatible parity with $`|b_i|\le 2\sqrt r`$ has probability at least $`(c/\sqrt r)^m`$ for large $r$. For one group let $`p_g(b)`$ denote its conditional atom and $`M=\sum\tanh g_i`$. We show

```math
 \mathbb E[-\log p_g(b)]\le\tfrac12\log r+C . \qquad (4)
```

With failure probability $`\exp(-\Omega(r))`$, the group has $`\sum g_i^2\le C_1r`$ for large $`C_1`$, and $`|M|\le c_1 r`$ for any fixed small $`c_1`$. The first assertion uses (2). The second uses Jensen on the conditional mean and the subgaussian sign bound. On this good event a fixed positive fraction of sites have bounded $`|g_i|`$. Represent each sign by a fair refresh with probability $`1-|\tanh g_i|`$, otherwise its preferred deterministic value, independently over sites. Let $k$ count fair sites and $V$ be the sum on the remaining sites. There is $`c_2\gt0`$ depending on $`C_1`$ with $`k\ge c_2r`$ and $`|V-M|\le 4\sqrt r`$ jointly with probability at least one half, by the variance bounds $r$ for both variables and $`\mathbb E V=M`$. Choose $`c_1\lt c_2/4`$. For large $r$, $`|b-V|\le k/2`$ and parity is automatic. Stirling's binomial lower bound then gives

```math
 p_g(b)\ge c r^{-1/2}\exp(-C(1+M^2/r)).
```

Here one may use the bounded second derivative of binary relative entropy to the fair coin for proportions in $`[1/4,3/4]`$. On the exceptional fields a single word of the required sum gives $`-\log p_g(b)\le r\log 2+2\sum|g_i|`$. This has second moment $`O(r^2)`$ by (2), so the exceptional contribution is negligible. Since $`\mathbb E M^2=O(r)`$ this proves (4). Conditional on all fields the groups are independent. Apply Jensen to the exponential of the sum of log atoms to obtain the joint lower bound, with no independence assumption on the fields.

It follows that

```math
 \Pi(|T|\le1)\ge \exp(-Cm)/(r^2\sqrt m). \qquad (5)
```

To see this, use independent uniform choices of the compatible sums in $`[-2\sqrt r,2\sqrt r]`$. For even $m$ the difference of two identical half sums has probability at least $`c/(r\sqrt m)`$ of zero by variance and collision, as in the grouped proof. For odd $m$ an extra product is zero or one according to parity at cost at most a factor $Cr$. Each particular sum vector has $`\Pi`$ mass at least $`\exp(-Cm)`$ times this auxiliary product mass by (4).

### Intervals at and above the lattice smoothing scale

For intervals of length $`\ell\ge L`$ within $`[-C_0S,C_0S]`$, the background probability is comparable to $`\ell/S`$. To prove this, condition on $B$ and the left Gaussian field $g$. For $`B\ne0`$ the conditional variance is

```math
 \tau^2=\sum_i B_i^2\sum_{j\in i}\mathrm{sech}^2 g_j, \qquad R=\frac{\|B\|}{\sqrt{mr}},\qquad V=\frac{\tau}{\sqrt r\|B\|}.
```

The left sum index $`j\in i`$ ranges over the $r$ sites of group $i$. Given $B$, $`V^2`$ is a weighted average of the individual sign variances. By convexity and independence of $g$ from $B$, $`\mathbb E[V^{-2}\mid B]\le C`$ using the uniform bounds on $`\mathbb E\cosh^2 g_j`$ from (2). Also $`\Pr(B=0)\le(C/\sqrt r)^m`$ and $`\mathbb E[1_{\{R\gt0\}}/R]\le C`$ by the joint atom upper bound and the lattice ball argument in [the uniform proof](j20-mix-resolution.md#conditional-concentration-for-the-construction). Indeed $`\Pr(R\le u)\le(Cu)^m`$ for $`u\ge1/\sqrt r`$, while below that cutoff the nonzero reciprocal is at most $`\sqrt{mr}`$. Above a large fixed constant $R$ has exponentially small tail in $m$ by (2). Thus $R$ is between positive constants with high probability. Furthermore $`\max_i |B_i|/\|B\|\to0`$ in probability by subgaussian tails for each sum.

The conditional [Berry–Esseen bound, Theorem 0.1](https://arxiv.org/pdf/2602.06234v1#page=1) about the conditional mean $`M_T`$ is at most $`C\max_i|B_i|/\tau`$, since each centered summand is bounded by $`2\max_i|B_i|`$. Averaged over nonzero $B$ and $g$ this is $`o(1/\sqrt r)`$ by the inverse bound for $V$ and the bounded ratio just proved. The expected normal density upper bound is $`O(1/S)`$ by the inverse estimates. For the lower bound there is constant probability that $`\tau`$ lies between positive multiples of $S$ and $`|M_T|\le CS`$. Indeed $`\tau=SRV`$, $`V\le1`$, and $`\mathbb E[M_T^2\mid B]\le Cr\|B\|^2`$ by Jensen and independence of sides. Use Markov with large constants on typical $B$. On this event the normal density is bounded below by $`c/S`$ over the stated range. The CDF errors are negligible even at length $`L=S/\sqrt r`$. The interval estimate holds with any inclusion of endpoints. For arbitrary intervals the upper estimate is $`C\ell/S+o(1/\sqrt r)`$ uniformly.

## Tilting and the effective width

Flip the right side if necessary to have $`\lambda\ge0`$, using zero fields. Put $`a=\lambda/r`$ and write

```math
 f(t)=e^{a(t-w)}1_{\{|t|\le w\}},\qquad Z=\mathbb E_\Pi f(T),\qquad P=\Pi f(T)/Z .
```

Let $`u=\max(h,L)`$. We need two facts for the lower bound when $`s=S/u\to\infty`$,

```math
 \log(1/Z)=o(m\log s),\qquad P\{w-C_\xi u\le T\le w\}\ge1-\xi \qquad (6)
```

for each fixed $`\xi\gt0`$. The constants may depend on $`C_0,\rho`$. We separate three cases.

* If $`w\lt L`$, the whole band has length at most $2L$. By (5), $`Z\ge e^{-2aL-Cm}/(r^2\sqrt m)`$, sufficient since $`aL\le C_0\sqrt{m/r}`$ and $`s=\sqrt r`$.
* If $`w\ge L`$ and $`h\ge L`$, then $`Z\asymp h/S`$. The first strip of width $h$ below $w$ costs at most a factor $e$ under the tilt, giving the lower bound. If $`h=w`$, two strips cover the support. Otherwise $`ah=1`$, and strip number $j$ at distances between $jh$ and $`(j+1)h`$ contributes at most $`Ce^{-j}h/S`$ by interval comparison. This also proves (6). Use the arbitrary interval upper bound for an incomplete strip.
* If $`h\lt L\le w`$, then $`aL\gt1`$ and the first strip of width $L$ gives $`Z\ge c e^{-aL}L/S`$. The strip at distances $jL$ through $`(j+1)L`$ contributes at most $`Ce^{-jaL}L/S`$. After division by $Z$ this gives a summable tail for $`j\ge2`$, uniformly even when $aL$ diverges. Again $`s=\sqrt r`$.

## Upper bound

If $`h\lt L`$, pin the left sums and the exact integer value of $T$ as in [the grouped construction](j20-mix-grouped.md#constructions-and-central-mass). By (2), discarding $`\|A\|^2\gt mr\log r`$ has $`\Pi`$ cost $`\exp(-\Omega(m\log r))`$ and hence $P$ cost $`o(1)`$ by (6). The remaining number of left vectors is at most $`(C\sqrt{r\log r})^m`$ by unit cubes. Multiplying by $`2\lfloor w\rfloor+1`$ does not change the leading log cost. The tilt is constant on each pinned cell.

If $`h\ge L`$, use the Gaussian construction of [the uniform comparison, (2)](j20-mix-resolution.md#uniform-and-worst-case-upper-constructions) on the background $`\Pi`$, with $w$ as the domain endpoint but $h$ as the smoothing scale. Integrate the weights

```math
 f(v)\phi_\sigma(z-A)\phi_{\delta h}(z^\top B-v),\qquad \sigma=\delta h/\sqrt{mr}
```

over $`z\in\mathbb R^m`$ and $`v\in[-w,w]`$, where $`\phi_b`$ is the centered Gaussian density of covariance $`b^2 I`$ in the indicated dimension. The result is the average of $`f(T+\delta h\sqrt{1+R^2}\,G)`$ over a fresh standard normal $G$. To control its difference from $`f(T)`$ in $`L^1(\Pi)`$, decompose $f$ into superlevel indicators by integrating thresholds between zero and one. Every such set for positive thresholds is an interval or empty. Given $`B,g,G`$, a change is confined to at most two intervals of total length at most $`2\delta h\sqrt{1+R^2}|G|`$. Apply the conditional normal comparison above. The resulting bound is $`C\delta h/S+o(1/\sqrt r)`$ since $`\mathbb E[1_{\{B\ne0\}}\sqrt{1+R^2}/\tau]\le C/S`$. This can be made an arbitrarily small fixed fraction of $Z$.

Set $`s_0=\max(2,S/h)`$. Restrict $z$ to the ball of radius $`C_1\sqrt{mr\log s_0}`$, losing at most $`\exp(-\Omega(m\log s_0))`$ by (2) and a Gaussian tail bound for $`A+\sigma G_m`$. Here $`C_1`$ is sufficiently large and $`G_m`$ is a standard normal vector. Sample $z$ uniformly in this ball and independently sample $v$ proportional to $`f(v)`$ on its interval. Since $`\int f\le2h`$, dividing by the proposal density produces weights at most

```math
 D=(Cs_0\sqrt{\log s_0}/\delta)^m C/\delta .
```

Each weight times $`\Pi`$ is an unnormalized pairwise law. An average of $M$ such weights has expected integrated absolute deviation from its mean at most $`\sqrt{CDZ/M}`$ by the second moment bound $`W^2\le DW`$ and Cauchy. Take $`M=\lceil C_\epsilon D/Z\rceil`$ and normalize a good average, which changes TV by at most integrated error divided by $Z$. Choosing $`\delta`$ first gives the upper in (1), and also $`O(m)`$ in log count when $s$ stays bounded.

## Lower bound under dependent fragment sums

Assume $`s\to\infty`$ and $`\log M=O(m\log s)`$ as suffices for a contradiction to any smaller leading constant. Suppose $`Q=\sum_j\pi_j q_j`$ attains overlap $`\alpha=1-\epsilon`$ or more. Restrict the common mass to the strip (6) with $`\xi=\alpha/2`$. As in [the two-copy reduction](j20-mix-resolution.md#from-mixture-overlap-to-the-two-independent-vectors), one normalized retained label law $`R_*`$ satisfies

```math
 R_*\le(4/\alpha)q_j,\qquad R_*\le(4M/(\alpha Z))\Pi.
```

Indeed split by the label posterior and discard labels retaining less than $`\alpha/4`$ of their own mass. Some remaining weighted mass is at least $`\alpha/(4M)`$. Denote the square of the second comparison factor by $`D_0`$, with $`\log D_0=2\log M+o(m\log s)`$.

Take two independent copies and reveal their agreement mask. Call the first word's agreement and disagreement contributions to the sum vector $`X,Y`$ respectively. The second word has sums $`X-Y`$ and the first $`X+Y`$. Write $`J_0`$ for the permutation exchanging paired sums. Both totals lie in the strip, hence

```math
 |X^\top J_0Y|\le C_\xi u . \qquad (7)
```

For both $`q_j^{\otimes2}`$ and $`\Pi^{\otimes2}`$, given a positive mask the two fragments are independent by cancellation of mixed terms, with limits by continuity. **Within** either fragment sums need not be independent. The next estimates concern the unconditioned background copies and then their conditional laws given the mask, before the band restriction.

### Selecting the mask

Fix an arbitrarily large constant $K$, chosen above the bound on $`\log D_0/(m\log s)`$ by a large constant. We can require all three properties below outside masks of $`\Pi^{\otimes2}`$ probability $`o(1/D_0)`$.

1. At most $`m/\sqrt r`$ pairs have any fragment shorter than $`r/4`$. To see this, fix the first word. In each bad pair some group has absolute inner product with the corresponding group of the second word larger than $`r/2`$. For $l$ specified distinct pairs, choices of groups and signs give a linear witness exceeding $`lr/2`$ with squared coefficient norm $lr$. By the subgaussian bound for the independent second word the cost is $`\exp(-\Omega(lr))`$ per choice. A union over at most $`5^m`$ patterns gives failure at most $`\exp(-\Omega(m\sqrt r))`$. Keep all good pairs, giving $`d=2m(1-o(1))`$ selected coordinates closed under $`J_0`$. The number of possible exterior sums for either vector is at most $`(2r+1)^{2m-d}=\exp(o(m))`$.
2. Under the background conditional on the mask, each selected vector has joint atom at most $`(C/\sqrt r)^d`$. For this assertion generate the two **original** independent auxiliary fields $`g,g'`$ for the full words. Their total squared norm is at most $Cmr$ except with probability $`\exp(-c mr)`$ by (2). By Markov, except on masks of probability $`\exp(-c mr/2)`$, the conditional failure probability is at most $`\exp(-c mr/2)`$. Given the fields and the mask, first-word signs remain independent with logits $`g_i+g_i'`$ on agreements and $`g_i-g_i'`$ on disagreements. Apply (3) to the selected groups and use Cauchy with the total field energy bound. The product exponential loss is at most $`\exp(Cm)`$, and the exceptional conditional field probability is absorbed into the atom bound. This proof avoids imposing a spectral assumption on doubled couplings.
3. The background conditional probability that either selected norm exceeds $`C_2\sqrt{dr\log s}`$ is at most $`\exp(-K m\log s)`$. Before conditioning, both full fragment vectors are half sums or half differences of the two ordinary vectors of group sums. Apply (2) and the triangle inequality, then Markov over masks with sufficiently large $`C_2`$.

Under $`R_*^{\otimes2}`$ these properties hold with probability $`1-o(1)`$ by domination. Its conditional mutual information between $`X,Y`$ averages at most $`2\log(4/\alpha)`$ by comparison with $`q_j^{\otimes2}`$ and the KL chain rule. Choose a mask with all three properties, bounded conditional information, and retained-to-background probability ratio at least $`1/4`$. Markov and the ratio exclusion costing at most $`1/4`$ give existence.

### Applying the volume bound

The conditional joint law is dominated by $`4D_0`$ times the product of the two background fragment laws. Apply [the density split, (5)](j20-mix-resolution.md#from-mixture-overlap-to-the-two-independent-vectors) with any fixed $`\eta\gt0`$. That split needs only independence between the two reference fragments. Explicitly, on the region where the marginal density product exceeds $`16D_0`$ the retained mass is at most one fourth of the product-of-marginals mass. Bounded mutual information therefore gives positive product-of-marginals mass satisfying (7) with the density product at most $`16D_0`$. Discard densities below a small fixed constant and bin log densities with width $`\eta m\log s`$ as there. One pair of bins produces independent $`X,Y`$ satisfying (7) with probability bounded below and with marginal density caps $`D_X,D_Y`$ against the two background fragment laws obeying

```math
 \log(D_XD_Y)\le2\log M+2\eta m\log s+o(m\log s).
```

By the third property we can further restrict the two norms to the indicated bound separately, losing $`o(1)`$ probability and adding $`o(1)`$ to log caps.

To use [the determinant bound, (3)](j20-mix-resolution.md#lower-bound-for-a-bilinear-slab), only two atom estimates in its proof need checking. For the independent column draws the selected projection has joint atom at most $`D_Y(C/\sqrt r)^d`$ by property two, enough for the ellipsoid volume estimate. For the common row, fixing exterior sums could destroy the atom bound if one renormalized. Instead use the subprobability for each exterior assignment, whose selected atom is at most $`D_X(C/\sqrt r)^d`$. The translated ellipsoid estimate applies to each, uniformly in its offsets. Summing over property one's exterior assignments loses only $`\exp(o(m))`$. Thus with $`R_0=C_2\sqrt{r\log s}`$ and slab width $`C_\xi u`$ the same bound gives

```math
 1\le D_XD_Y\exp(o(m))\left[\frac C r\left(\sqrt{r\log s}+\frac u{\sqrt d}\right)\right]^d \le D_XD_Y\exp(o(m))\left(\frac{C\sqrt{\log s}}s\right)^d .
```

Constants here may depend on $`\eta`$. Since $`d\sim 2m`$, taking $`\eta`$ arbitrarily small proves the lower bound in (1). The restriction to a highly weighted strip is used only on the retained overlap. Competing labels are never required to imitate the background or its tilt.

## Checks and scope

[Lean](j20-mix-background.lean) checks a weighted inverse variance inequality, mask cancellation and averaging the conditional log loss. Trust zero, standard axioms. [Python](j20-mix-background.py) checks 16,384 dense agreement identities, 2,187 exact fair-refresh distributions and 20,480 rational variance comparisons. Four exact integer histograms with floating-point tilt illustrate the change in upper-edge mass for fixed group size three. These checks do not certify the limits. The probability arguments and application of the earlier determinant estimate are handwritten.

The search for Hubbard–Stratonovich and spectral arguments led to the sources above. Their Gaussian representation and covariance control alone do not bound the effect of imposing a thin band. Reopen for interactions across sides outside the one prescribed tilt, or for nonzero fields. No claim that full-system spectral width controls the price without structural information about the interaction with the measurement.
