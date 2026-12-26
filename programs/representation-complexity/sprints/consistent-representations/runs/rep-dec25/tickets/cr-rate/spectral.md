# Sharp rate under a bound on the signed interaction matrix

**VALUE · cr-rate · 26 December 2026 UTC.** For the [alternating source and price](single.md), allow all fields and all pairs inside each block. Write the cross-block part of the log weight on the visible signs as $`x^\top Jx/2`$, with $J$ real symmetric and zero within blocks. If

```math
\|J\|_{\mathrm{op}}\le .002, \qquad (1)
```

the limiting log list size per block is exactly $C$ bits at any fixed whole-word TV error strictly between zero and one. This holds uniformly over all labels and includes limits. There is a strong converse. The extension below permits larger interactions in exceptional directions.

For instance, join two halves of $m$ blocks each on one sign per block with rectangular matrix $`.002 H_m/\sqrt m`$, where $`H_m`$ is a sign Hadamard matrix, e.g. a tensor power of the two by two Hadamard matrix. The absolute row sums grow as $`.002\sqrt m`$ while (1) holds. The proof uses the signs of the entries. The [previous small-interaction proof](../../../../../../../../metrics/information-dec20/i20-mix-small.md) at `bf73a3e5fd0e2dd05ce072f9920fc081f4e1724f` used bounded absolute block row sums for a symmetric weak parity bias. I reuse its Taylor expansion and correction on a parity line. The new dependence bound interpolates at fixed block marginals. The [quartic spectral example](../../../../../../../../metrics/information-dec20b/j20-depend-quartic-spectral-pairs.md) at `69a0d55007c7f944cc7ba290a61104850119ab67` has a different, nonproduct target.

## A triple entropy inequality

Use natural logs. Pin the first sign of every block. The remaining relative signs form triples with a principal submatrix conjugated by sign changes, still satisfying (1). The entropy of the pinned signs is at most $`r\ln2`$. On triples it suffices to use **any** potential $w$ satisfying the one-triple bound $`F(q)=H(q)+q^\top w\le0`$ for positive quadratic laws and $`|s^\top w|\le6`$ for the parity vector $s$. Both hold for the certified potential, with contrast about $`-5.301`$.

Let $Q$ be a positive quadratic law on $r$ triples. Write $`q_i`$ for its marginals, $`B_i`$ for their covariance matrices on signs, and

```math
G(x)=\sum_{i\lt j}x_i^\top J_{ij}x_j,\qquad
S_{ij}=\mathrm{tr}(J_{ij}^\top B_i J_{ij} B_j),\qquad S=\sum_{i\lt j}S_{ij}.
```

We show

```math
D(Q\Vert\textstyle\bigotimes_i q_i)\ge .25 S,\qquad
F(q_i)\le .09\sum_{j\ne i} S_{ij}. \qquad (2)
```

Hence $`H(Q)+\sum_i q_i^\top w\le-.07S`$. Even an arbitrarily rare state is allowed. The first inequality holds for arbitrary local log weights, which will vary along an interpolation.

### Estimates uniform in the local weights

Take any finite local functions on the triples, together with the interaction $G$ as above. Write $`L^\top L=J+.002 I`$. Adding the diagonal shift changes the log weight by a constant. Introduce a standard Gaussian $Z$ and multiply the joint base weight by $`\exp(Z^\top Lx)`$. Integrating it out gives precisely the desired law on signs because $`\mathbb E\exp(Z^\top Lx)=\exp(\|Lx\|^2/2)`$ under the base Gaussian. This auxiliary variable is used only in the proof.

Given $Z$ under the new law the triples are independent with covariance $`D=\mathrm{diag}(D_i)\preceq 3I`$ by the trace bound. The negative log density of $Z$ has Hessian $`I-LDL^\top\succeq .988 I`$, by twice differentiating the log partition functions and using $`\|L\|_{\mathrm{op}}^2\le.004`$. The [Brascamp–Lieb variance inequality, Carlen, Cordero-Erausquin and Lieb (1.3)](https://www.numdam.org/item/AIHPB_2013__49_1_1_0.pdf#page=2) gives

```math
\mathrm{Var}(g(Z))\le1.02\,\mathbb E\|\nabla g(Z)\|^2
```

for the smooth bounded functions used below. Compare [Koehler, Lee and Risteski, Lemma 2.2](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=5) and [Eldan, Koehler and Zeitouni v2, Theorem 1](https://arxiv.org/pdf/2007.08200v2#page=4) on Gaussian representations and spectral bounds for individual spins.

For a conditional atom probability $`h=\Pr(X_i=x\mid Z)`$ its gradient is $h$ times $L$ applied to the vector supported at $i$ with value $`x-\mathbb E[X_i\mid Z]`$. Thus $`\|\nabla h\|^2\le.048 h^2`$ and

```math
\mathrm{Var}(h)\le .052(\mathbb E h)^2,\qquad
\mathbb E\prod_{\ell=1}^4 h_\ell\ge\tfrac12\prod_{\ell=1}^4\mathbb E h_\ell . \qquad (3)
```

For the second inequality divide by each mean, cap at one and bound the product below by one minus the sum of the deficits. Each expected deficit is half the mean absolute deviation of the ratio, at most $`\sqrt{.052}/2`$. Repetitions and dependence are allowed.

For $`f=u^\top X`$ put $`m=\mathbb E[f\mid Z]`$, $`t=\mathrm{Var}(f\mid Z)=u^\top D u`$ and $`\Delta=m-\mathbb E m`$. Then $`\nabla m=LDu`$ so $`\|\nabla m\|^2\le .012t`$ and

```math
\mathrm{Var}(m)\le .013\mathbb E t,\qquad
\mathbb E t\le\sum_j u_j^\top B_j u_j\le 3\|u\|^2,\qquad
\mathrm{Var}(f)\le4\|u\|^2. \qquad (4)
```

Here and below $`B_j`$ refers to the current marginal. Applying the variance inequality to $`\Delta^2`$ and using $`t\le3\|u\|^2`$ gives

```math
\mathbb E\Delta^4\le (\mathrm{Var}(m))^2+
4\cdot1.02\cdot.012\cdot 3\|u\|^2\mathrm{Var}(m)
\le .19\|u\|^2\mathrm{Var}(m).
```

Consequently

```math
\left|\mathbb E(f-\mathbb E f)^3\right|\le5\|u\|\mathbb E t,\qquad
\left|\frac{d}{da}\ln q_{j,a}(x)\right|\le4\|u\|, \qquad (5)
```

where the last derivative uses an extra field $af$ and $`q_{j,a}`$ is its marginal at $j$. Indeed the conditional centered third moment adds over independent triples and is bounded in absolute value by $`2\sqrt3\|u\|t`$. The two remaining contributions after averaging are $`3\mathbb E\Delta t`$ and $`\mathbb E\Delta^3`$. Cauchy–Schwarz bounds them by $`3\sqrt{.013\cdot3}\|u\|\mathbb E t`$ and $`\sqrt{.19}\|u\|\mathrm{Var}(m)`$. For the derivative use the covariance of the atom indicator with $f$ divided by its probability under the tilted law. The conditional covariance costs at most $`2\sqrt3\|u\|`$ after averaging and dividing. The covariance of the two conditional means $`h,m`$ costs at most $`\sqrt{.052\cdot.039}\|u\|`$ by (3) and (4). The field is unrestricted so these estimates hold at every tilt.

### Charging total correlation

Fix the marginals $`q_i`$ of $Q$ and set $`\rho=\bigotimes_i q_i`$. Define on $`0\le a\le1`$

```math
B(a)=\max_{R:\,R_i=q_i}\{a\mathbb E_R G-D(R\Vert\rho)\}.
```

The unique optimizer $`Q_a`$ is positive by mixing toward $`\rho`$ if necessary. It has density relative to $`\rho`$ proportional to $`\exp(aG+\sum_i g_{i,a}(x_i))`$ by the finite Lagrange equations. Choose a basis of single-site indicators omitting one atom per site. Their covariance is positive definite by full support and independence modulo constants as functions. The implicit function theorem applied to the marginal constraints gives smooth local weights in this basis. The endpoints are $`\rho,Q`$ by the same equations and strict concavity.

Write $`W_a=\partial_a\ln Q_a`$. This is $G$ plus local terms and a constant. Differentiating fixed marginals shows $`W_a`$ is orthogonal in $`L^2(Q_a)`$ to every sum of local functions. Differentiating the objective then gives $`B'(a)=\mathbb E_{Q_a}G`$ and

```math
B''(a)=\mathbb E_{Q_a} W_a G=\mathbb E_{Q_a} W_a^2.
```

Use the Gaussian representation above with $aJ$ and arbitrary local weights. Given $Z$, subtract the conditional mean from every triple and expand $G$. The terms involving two centered triples are pairwise orthogonal and orthogonal to all local functions and constants by conditional independence. Thus

```math
B''(a)\ge\sum_{i\lt j}\mathbb E\mathrm{tr}(J_{ij}^\top D_i J_{ij} D_j)\ge S/2 .
```

To see the last inequality, express each conditional covariance as half the expectation of the outer square of a difference of two independent draws. Each summand is then a sum of squared bilinear differences times products of four conditional atom probabilities divided by four. Use (3) term by term. The means are the fixed marginals. Since $`B(0)=0`$,

```math
D(Q\Vert\rho)=B'(1)-B(1)=\int_0^1 aB''(a)\,da\ge S/4 .
```

### Bounding the local gain

Return to quadratic local weights. Fix a triple $i$ and a reference atom $z$. For any atom $x$ of this triple set $`u_j=J_{ji}(x-z)`$ on its exterior. Then $`\|u\|\le .002\cdot2\sqrt3\lt .007`$. Up to a polynomial of degree at most two in $x$, $`\ln q_i(x)`$ is

```math
\ln\mathbb E_{Q(\cdot\mid X_i=z)}\exp(u^\top X_{-i}).
```

Taylor expand the log moment generating function along the segment from zero to $u$. The first two terms have degree at most two. At any tilt on this segment each exterior single-triple probability is at most $`1.03`$ times its unconditioned value. Indeed the field corresponds to a pin at a convex combination of $`z,x`$. From any other vertex pin the field distance is at most $`.007`$, so integrate (5), use $`\exp(.028)\lt1.03`$ and average over the other pin. The tilted marginal covariance at $j$ is therefore at most $`1.03 B_j`$ by minimizing over constant centers. The third derivative is the centered third moment. By (4) and (5) the absolute Taylor remainder is bounded by

```math
|R_z(x)|\le(5\cdot.007\cdot1.03/6)\sum_j u_j^\top B_j u_j
\le .007\sum_j u_j^\top B_j u_j .
```

Let $`\Gamma=s^\top\ln q_i`$ and $`b=\min_x q_i(x)`$. Since parity kills all terms through degree two, $`|\Gamma|\le\sum_x |R_z(x)|\le8\cdot.007\cdot3\cdot.007^2\lt .002`$. Multiply by $b$, replace it in each summand by $`q_i(x)`$ and average also over $z$ drawn independently from $`q_i`$. The outer square of $`x-z`$ averages to $`2B_i`$, so

```math
b|\Gamma|\le .014\sum_{j\ne i}S_{ij}.
```

Move on the line $`q_i+\delta s`$ until the log contrast vanishes at a positive law $`q_*`$. This point exists uniquely and maximizes entropy on the line since the contrast increases from negative to positive infinity and is the negative entropy derivative. Every absolute log change is at most $`|\Gamma|`$, as all changes enter the contrast with the same sign. Use the coordinate attaining $b$ to obtain $`|\delta|\le b\exp(.002)|\Gamma|`$. Now

```math
F(q_i)\le F(q_*)+|\delta|\,|s^\top w|\le 6|\delta|\le .09\sum_{j\ne i}S_{ij},
```

completing (2).

## Exceptional directions and the fixed-error transfer

More generally allow deletion of $`o(r)`$ whole blocks and write the remaining interaction as

```math
J=J_0+UU^\top-NN^\top,\quad
\|J_0\|_{\mathrm{op}}\le.002,\qquad
\ln\det(I+U^\top U)+\mathrm{tr}(N^\top N)=o(r). \qquad (6)
```

Here $`J_0`$ has zero within-block entries. One may absorb the within-block terms on the right into the local weights. The choices can depend on the label with uniform little-oh bounds. Pin the deleted blocks, paying $`o(r)`$ in entropy and bounded potential, then the first signs as before. Restriction and sign conjugation preserve the bounds. So do further pins and positive powers at most one, scaling $`U,N`$ by the square root of the power. This extends [the sublinear spectral cost argument](../../../../../../../../metrics/information-dec20/i20-mix-cross.md) at `3fce801e43d788a587420134531fab174f124fc9` to a signed background with a fixed operator norm allowance.

**Positive part.** On the remaining triples draw $Z$ conditionally Gaussian with mean $`U^\top X`$ and identity covariance. Given $Z$ the interaction $`UU^\top`$ cancels, leaving an extra linear field. Entropy lost by conditioning is

```math
I(X;Z)\le\tfrac12\ln\det(I+U^\top\mathrm{Cov}(X)U)=o(r).
```

The first inequality follows by Gaussian entropy maximization. In singular coordinates use Hadamard's determinant inequality to bound twice the information by $`\sum_j\ln(1+\lambda_j c_j)`$, where $`\lambda_j`$ are nonzero squared singular values of $U$ and $`c_j`$ the variances along the corresponding orthonormal visible directions. Their sum $`\sum_j c_j`$ is at most $3r$. The terms with $`\lambda_j\le\epsilon`$ cost at most $`3\epsilon r`$. The other $`k=o(r)`$ terms cost at most $`\ln\det(I+U^\top U)+k\ln(1+3r/k)`$ by concavity, interpreted as zero for $`k=0`$. Let $`\epsilon`$ tend to zero after taking the rate limit.

**Negative part.** For each fixed field let $`Q_-`$ have interaction $`J_0-NN^\top`$. Define $`Q_0`$ with interaction $`J_0`$ and additional field $`-NN^\top\mu`$, choosing $`\mu=\mathbb E_{Q_0}X`$ by Brouwer's theorem applied to the continuous mean map of the closed cube into itself. Then $`Q_-`$ is $`Q_0`$ reweighted by $`\exp(-\|N^\top(X-\mu)\|^2/2)`$ and normalized. By Jensen and (4),

```math
D(Q_-\Vert Q_0)\le\tfrac12\mathrm{tr}(N^\top\mathrm{Cov}_{Q_0}(X)N)
\le 2\mathrm{tr}(N^\top N)=o(r).
```

Apply the [power and pin argument](dilution.md#from-a-universal-score-inequality-to-a-strong-converse) to this pair of laws on triples, using $`Q_-`$ in place of $u$ and $`Q_0`$ in place of $q$. Its conditional comparison on the remaining triples needs only $`D(u\Vert q)=o(r)`$ and a bounded potential. The entropy inequality (2) holds for every pinned power of $`Q_0`$ with the same norm bound. Thus $`H(Q_-)+\mathbb E_{Q_-}\sum_i w_{X_i}\le o(r)`$ uniformly in the fields. The proof also works if only $`o(r)`$ triples remain by bounded entropy and potential.

After averaging and paying the conditioning costs we have the [four-bit score inequality](dilution.md) with additive error $`o(r)`$. The same bound holds for the conditional powered laws after a prefix of $`o(r)`$ blocks. Consequently a second application of the power and pin argument, now to the mixture posterior on the full words, gives exponential loss of overlap at rates separated below $C$. For closure one may approximate each component with the same bounds at the given length before the comparisons. The upper bound uses no cross edges.

## Verification

Run `python3 -B spectral.py` for the rational inequalities and outward enclosures of the two exponential bounds and the contrast of $w$, using [single.py](single.py). [Curvature.lean](Curvature.lean) checks the four-factor inequality in (3), the score orthogonality identity for the curvature given its premise, and the variance lower bound given orthogonality. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The analytic estimates and their use for the rate are hand arguments. Neither (1) nor (6) is imposed by the unrestricted question.
