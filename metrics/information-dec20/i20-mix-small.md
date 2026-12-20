# A uniform entropy bound for weak cross interactions

MIX · i20-mix · [Weak-bias criterion](i20-mix-weak.md) · [Earlier equality classes](i20-mix-cross.md). Handwritten derivation. Computations below distinguish a certified failure of a proof step from numerical searches on the full question.

Let $q$ be a positive pairwise Gibbs law on $n$ triples of signs. Use arbitrary unary and within-triple pair terms. For distinct triples write the cross term in the log weight as $`x_i^\mathsf{T}J_{ij}x_j`$, counted once, with $`J_{ji}=J_{ij}^\mathsf{T}`$. Put $`a_{ij}=\sum_{r,s}|(J_{ij})_{rs}|`$ and assume $`\sum_{j\ne i}a_{ij}\le b=1/256`$ for every $i$. Then

```math
 H(q)+c_1\mathbb E_q T_n\le n\log8 .
```

Here $`c_1`$ is the optimal one-triple entropy slope. The [small-divergence converse](i20-mix-weak.md#turning-small-divergence-per-triple-into-exact-gibbs-comparisons) applies verbatim because positive powers below one and conditioning preserve the bound. Hence such components have **exactly the factorized rate** on the initial bias interval there. Even a positive fraction of fully connected six-bit groups with sufficiently small fixed cross entries is covered. The constant is conservative.

## Variance of an additive statistic

Write $`p_i`$ for the triple marginals. All conditional laws of triple $i$ given the rest are within density ratios $`e^{\pm4b}`$ of one another and of $`p_i`$, since the change in log weights has oscillation at most $4b$. The same comparison holds for intermediate fields on a line segment between two conditioning configurations.

For arbitrary functions $`f_j(X_j)`$ of individual triples put $`B_j=\mathrm{Var}(f_j)`$ and $`R_j=f_j-\mathbb E[f_j\mid X_{-j}]`$. We claim

```math
 \sum_j B_j\le K\,\mathrm{Var}\left(\sum_j f_j\right),
 \qquad K=e^{8b}(1+2be^{2b}).
```

Indeed $`\mathbb E R_j^2\ge e^{-4b}B_j`$ by the minimum over constant centers in conditional variance. For $`j\ne k`$, $`\mathbb E R_j R_k=-\mathbb E R_j\mathbb E[f_k\mid X_{-k}]`$, where the outer expectation acts on the product. Changing $`X_j`$ changes that conditional mean by at most $`2a_{jk}e^{2b}\sqrt{B_k}`$. Interpolate the field at $k$ and differentiate the mean. The derivative is a covariance with a score bounded by $`2a_{jk}`$ in absolute value, and intermediate variance is at most $`e^{4b} B_k`$. Subtract a version with $`X_j`$ fixed inside the outer expectation. Cauchy–Schwarz bounds the absolute cross moment by $`2a_{jk}e^{2b}\sqrt{B_j B_k}`$. Hence

```math
 \mathbb E(\sum_j R_j)^2\le (1+2be^{2b})\sum_j B_j.
```

The covariance of the residual sum with $`\sum_j f_j`$ is $`\sum_j\mathbb E R_j^2`$ by conditional centering. Cauchy–Schwarz proves the claim.

## A random cut charges dependence

Fix $i$, abbreviate $`X=X_i`$, $`Y=X_{-i}`$, $`p=p_i`$, and let $`h(Y)=\sum_{j\ne i}J_{ij}X_j`$. Write $`\mu=\mathbb E X`$ and

```math
 W_i=\mathbb E_{p\otimes q_Y}
 \big[(X-\mu)^\mathsf{T}(h(Y)-\mathbb E h)\big]^2 .
```

First, $`C_i=\mathbb E_q (X-\mu)^\mathsf{T}h(Y)\ge e^{-4b} W_i`$. Indeed with $`h,h'`$ independent copies and $`m(h)`$ the conditional mean at field $h$, the covariance is half the expectation of $`(m(h)-m(h'))^\mathsf{T}(h-h')`$. Integrating the derivative along the field segment gives the conditional variance of $`(h-h')^\mathsf{T}X`$, at least $`e^{-4b}`$ times its variance under $p$. Averaging gives the assertion.

Independently retain each other index with probability one half in $A$. Use $`h_A`$ for the restricted field sum and $`W_{i,A},C_{i,A}`$ for the corresponding quantities with the **same** joint law. Then

```math
 \mathbb E_A C_{i,A}=C_i/2,\qquad
 \mathbb E_A W_{i,A}\le(1+K)W_i/4.
```

For the second formula, expanding the random sum gives one quarter of the full centered second moment plus one quarter of the sum of individual centered moments. Use the additive variance estimate at each fixed $X$ in the product expectation.

The density of $`(X,X_A)`$ relative to its product of marginals lies in $`[e^{-4b},e^{4b}]`$ by conditional averaging. Thus its chi-square divergence is at most $`2e^{4b}I(X;X_A)`$ by the second derivative of $`s\log s`$. Applying Cauchy–Schwarz against the density minus one gives $`|C_{i,A}|\le\sqrt{2e^{4b} I(X;X_A)W_{i,A}}`$. Average and use Cauchy–Schwarz again. Finally take a fair random subset of **all** indices. The sum of informations of excluded single triples with the included set is at most the total correlation by subadditivity and conditional subadditivity. Taking expectations yields

```math
 \sum_i H(p_i)-H(q)
 \ge\frac{e^{-12b}}{4(1+K)}\sum_i W_i . \qquad (1)
```

## The cubic remainder costs less than (1)

Fix a reference sign triple $`x_0`$. By summing the external configurations, $`\log p(x)`$ equals a polynomial of degree at most two in $x$ plus

```math
 \log\mathbb E_{Y\mid X=x_0}\exp((x-x_0)^\mathsf{T}h(Y)).
```

Expand the log moment generating function of $`D=(x-x_0)^\mathsf{T}h(Y)`$ at zero through order two, evaluating at one. Both retained terms have degree at most two. The third derivative is a third centered moment with absolute value at most $4b$ times the tilted variance, since $`|D|\le2b`$. Each tilted law on $Y$ has density at most $`e^{4b}`$ relative to $`q_Y`$. Indeed the interpolated triple lies in the sign cube's convex hull and comparison with any fixed triple changes the score by at most $2b$. Thus the remainder is at most $`(4b/6)e^{4b}\mathrm{Var}_{q_Y} D`$ in absolute value.

Let $`\Gamma=\sum_x s(x)\log p(x)`$ for parity sign $`s(x)`$. The alternating sum kills the polynomial. Multiply the absolute remainder bound by $`p_{\min}=\min_x p(x)`$ and dominate each summand using $`p(x)`$. Average over independent $`x_0`$ with law $p$. Since the average variance of the difference is $`2W_i`$,

```math
 p_{\min}|\Gamma|\le (4b/3)e^{4b}W_i .
```

Also $`|\Gamma|\le16b`$ by bounding the unexpanded logarithm by $2b$ at each atom. Adjust $p$ by a constant times $s$ until the alternating log sum vanishes, obtaining $r$. This is the maximum entropy law with the same unary and pair means. Indeed this one-dimensional motion preserves them, the entropy derivative is minus the alternating log sum and it has a unique interior zero. In the motion every signed log change has the same direction. Thus the absolute change of each log entry is at most $`|\Gamma|`$. Applying this to a smallest atom bounds the common absolute probability change by $`p_{\min}e^{16b}|\Gamma|`$. The one-triple inequality for $r$ now gives, using $`c_1\le1`$,

```math
 H(p_i)+c_1\mathbb E s(X_i)
 \le\log8+\frac{32b}{3}e^{20b}W_i .
```

At $`b=1/256`$ the last coefficient is below $`1/16`$ and the coefficient in (1) exceeds $`1/10`$, for example by $`e^t\le1/(1-t)`$ on $`0\le t\lt1`$. Summing proves the theorem.

## Why a simpler conditional bound fails

For two triples a tempting proof charges each marginal excess $`H(X)+c_1\mathbb E s(X)-\log8`$ at most half the mutual information with the other triple. The two charges would sum to the exact entropy deficit from dependence. This fails even for a single external bit and identical internal couplings.

First $`c_1\ge0.61`$. Along [the optimizing curve](i20-mix-weak.md#computing-the-block-product-threshold) the derivative of the divergence with respect to the mean parity $M$ is, with $`u=(1-z)/(1+z)`$,

```math
 \frac{\mathrm{arctanh}(u)}{u}\frac{1-2u+3u^2}{1+u^2}.
```

This follows by differentiating both functions of $z$. Use $`\mathrm{arctanh}(u)/u\ge1+u^2/3`$. Subtracting $`0.61(1+u^2)`$ from $`(1+u^2/3)(1-2u+3u^2)`$ and writing $`y=u-3/8`$ gives

```math
 y^2(y+5/12)^2+(6761/2400-25/144)y^2-89y/3200+777/102400>0
```

by the negative discriminant of the remaining quadratic. Integrate from the uniform endpoint.

Choose an external bit $B$ of probability $`1/12`$ for one. Given it, give each triple of $l$ positive signs weight $`a_B^l`$, divided by 13 if $`l=0`$ or $3$, where $`a_0=3/11`$ and $`a_1=167`$. This is pairwise because the all-equal indicator is quadratic and the field depends affinely on one bit. Two independent fair bits complete a second triple if desired. The [rational certificate](i20-mix-certificate.py) verifies positive mean parity and

```math
 \tfrac12(H(X)+H(X\mid B))+0.61\mathbb E s(X)>\log8 .
```

It uses the log series in $`(x-1)/(x+1)`$ through degree 19 after range reduction, bounding the positive remainder by a geometric tail. Run `python3.13 -B metrics/information-dec20/i20-mix-certificate.py`. The gap rounds to $`0.00082023`$. The joint law itself admits [elimination](i20-mix-cross.md) and hence gives no rate saving.

The separate [numerical search](i20-mix-search.py) found $`c_1\approx0.674262852`$ and $`M\approx0.410985`$. Optimizing all 21 parameters on six signs from 100 seeded starts found best excess below $`10^{-12}`$ at that estimated slope. This is a local search only. A strict violation at larger interaction strengths or group sizes remains open.
