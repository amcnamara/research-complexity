# A local decision for polynomial mixtures with capped feature interactions

MIX · i20-mix-featurecap · Start `c191719ce` · Hand proof extending [the sign-pair decision](i20-mix-polynomial.md) at `381c41ef3`.

## Decision and a counterexample to the ambient test

Fix a finite nonempty alphabet $`\Omega`$, a strictly positive law $p$ on it, a map $`W:\Omega\to\mathbb R^d`$, and a finite entry cap $`a\ge0`$. The target is $`P=p^{\otimes n}`$. A single label drawn before generating the visible blocks selects a normalized component with log score

```math
 \mathrm{constant}+\sum_i h_i^\mathsf T W(x_i)+\space
 \sum_{i\lt j} W(x_i)^\mathsf T A_{ij}W(x_j),\qquad |(A_{ij})_{st}|\le a.
```

All unordered block pairs are allowed. The matrices can be nonsymmetric, the fields arbitrary, and all may vary across labels. A cap is on one combined matrix per edge in the prescribed features. If there are equivalent representations, any one satisfying the cap suffices. Sampling randomness is free and there are no other hidden variables. Use natural logs and fixed global TV tolerance $`0\lt\epsilon\lt1`$. Limits of components are allowed by continuity for the lower bound.

Let $V$ be the linear span of all differences $`W(x)-W(y)`$. **Polynomially many labels suffice if and only if** there are a symmetric real matrix $G$, a vector $h$ and a constant $c$ such that

```math
 \begin{aligned}
 |G_{st}|&\le a,\qquad v^\mathsf T Gv\ge0\quad(v\in V),\\[0pt]
 \log p(x)&=c+h^\mathsf T W(x)+\tfrac12 W(x)^\mathsf T G W(x)\quad(x\in\Omega).
 \end{aligned}\qquad (1)
```

When (1) holds one obtains vanishing uniform relative error. Otherwise the required number grows faster than every polynomial. This test uses a fixed finite set of linear constraints and one positive semidefinite constraint on the restriction to $V$. The cap stays in the original coordinates.

If the features together with the constant are linearly independent as functions, $`V=\mathbb R^d`$, giving the proposed full positive semidefinite test. With redundant features that test can fail. For example take the alphabet of seven vectors

```math
 0,\quad \pm(e_i-e_j)\quad(1\le i\lt j\le3).
```

Use $`W(x)=x`$, $`p(x)\propto\exp(\|x\|^2)`$ and $`a=1`$. Here $`V=\mathbf1^\perp`$. The matrix $`2I-\mathbf1\mathbf1^\mathsf T`$ works in (1), since its compression is $2I$ on the plane. Any symmetric solution has

```math
 G_{ii}+G_{jj}-2G_{ij}=4
```

by adding the two opposite log scores and subtracting twice the central value. Thus $`a\ge1`$. Summing these equations gives $`3\,\mathrm{tr}(G)-\mathbf1^\mathsf T G\mathbf1=12`$. Ambient positivity would imply $`\mathrm{tr}(G)\ge4`$, so $`a\ge4/3`$. The latter bound is attained under ambient positivity by $`2(I-\mathbf1\mathbf1^\mathsf T/3)`$. Thus the two tests disagree on an interval of fixed caps.

## Coordinates and the construction

Choose $`w_0`$ in the image of $W$ and an orthonormal basis matrix $B$ for $V$. Write $`W=w_0+BZ`$, where $Z$ has dimension $`r=\dim V`$. Its coordinates together with the constant are linearly independent. A cross matrix becomes $`B^\mathsf T A B`$ in these coordinates, up to free linear and constant terms. Define the compact convex set

```math
 K=\{B^\mathsf T G B:G=G^\mathsf T,\ |G_{st}|\le a\}.
```

It contains zero and is centrally symmetric. The symmetric part of every allowed compressed matrix belongs to $K$. Condition (1) now asks for a $`C\in K`$ with $`C\succeq0`$ and $`\log p`$ equal to $`Z^\mathsf T C Z/2`$ modulo constant and linear functions of $Z$. The case $`r=0`$ is immediate. All components are uniform, and affinity to a nonuniform target decreases exponentially by multiplication.

For sufficiency use a Gaussian field with covariance identity and conditional mean $`\sum_i C^{1/2} Z(x_i)`$ given the word. Conditioning the word on a field value cancels the local quadratic terms of $`\log p`$ and creates cross matrix $`-C`$ in the reduced coordinates. This is implemented by a capped representative $`-G`$ in (1). The field-dependent linear terms are free. The Gaussian integration producing a local quadratic term is familiar, for example [Nussbaum and Giesen, ALT 2019, page 3](https://proceedings.mlr.press/v98/nussbaum19a/nussbaum19a.pdf#page=3). Their latent Gaussian marginal calculation does not give the converse for arbitrary discrete labels considered here.

To get a finite label set, discretize as in [the finite-block construction](i20-mix-blockgram.md#construction-on-every-supported-gram) at `7ea6486de`, [checked](i20-check-blockgram.md) at `8d33ab1f2`. In detail the mean has norm at most $`nL_0`$ for a fixed $`L_0`$. Take proposal covariance $`(1+n^2)I`$ and mean zero. Completing the square bounds the conditional field density divided by proposal density by $`R=(1+n^2)^{r/2}\exp(L_0^2/2)`$. For $`O_\Omega(R(n+1)^3)`$ independent proposal draws, multiplicative Chernoff and a union bound over $`|\Omega|^n`$ words give some set with all mean ratios within $`1/(n+1)`$ of one. Weight each draw by its unconditional field density divided by proposal density and normalize. This gives the required finite mixture. At any finite exceptional size precision can be increased with more draws.

## Failure gives a signed entropy test

Assume (1) fails. For matrices use the Frobenius pairing and write $`h_K(L)=\max_{C\in K}\langle C,L\rangle`$. We claim there are real weights $v$ on $`\Omega`$ and a symmetric $r$ by $r$ matrix $L$ satisfying

```math
 \begin{aligned}
 &\sum_x v(x)=0,\qquad \sum_x v(x) Z(x)=0,\\[0pt]
 &M=\sum_x v(x)Z(x)Z(x)^\mathsf T,\qquad M+L\succeq0,\\[0pt]
 &b=-\sum_x v(x)\log p(x)\gt h_K(L)/2 .
 \end{aligned} \qquad (2)
```

First project functions orthogonally off the span of the constant and coordinates of $Z$. Strictly separate the projected $`\log p`$ from the compact convex set of projected quadratics $`Z^\mathsf T C Z/2`$ for $`C\in K`$ positive semidefinite. With sign chosen so $`\log p`$ has smaller pairing, the separating functional gives $v$ annihilating those linear and constant functions, with $`2b\gt\max_{C\in K,\ C\succeq0}-\langle M,C\rangle`$.

Next strictly separate the compact convex set of pairs $`(C,-\langle M,C\rangle)`$ for $`C\in K`$ from the closed convex set of pairs $`(D,t)`$ with $`D\succeq0`$ and $`t\ge2b`$. They are disjoint by the first separation. Take the functional $`(R,s)`$ smaller on the compact side. Finiteness of the infimum on the other side forces $`R\succeq0`$ and $`s\ge0`$. Since zero belongs to the compact side and $`(0,2b)`$ to the other, $`s\gt0`$. Dividing the separation by $s$ gives (2) with $`L=R/s-M`$.

The compensation cost in (2) is explicit,

```math
 h_K(L)= a\sum_{i,j}|(B L B^\mathsf T)_{ij}|.
```

The sign pattern attaining the bound can be taken symmetric. Skew parts of other matrices have zero pairing with $L$. Requiring $`L=-M`$ would sometimes overcharge the correction. The nonnegative part $`M+L`$ on group-constant vectors will be harmless.

## Extracting a section

Suppose on a growing sequence some component $Q$ has affinity $`\mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}\ge n^{-O(1)}`$. Use positive approximants if necessary. As in [the bounded information section](i20-mix-polynomial.md#a-section-with-bounded-total-pair-information), put $`\nu=\sqrt{PQ}/\mathcal A(P,Q)`$. Its divergences to the two parents sum to $`O(\log n)`$.

For clarity, use the deterministic version suggested by CHECK from [the total correlation proof](i20-check-strength.md) at `757dd72ae`. In a section on $m$ remaining blocks denote the conditional laws by $`u,q`$ under $`\nu,Q`$. Use potential

```math
 \Phi=D(u\Vert p^{\otimes m})+D(u\Vert q)+\sum_i H(u_i)-H(u).
```

Initially it is $`O(\log n)`$ since the last difference is at most the first term. On revealing block $j$ the expected decrease under $u$ is

```math
 D(u_j\Vert p)+D(u_j\Vert q_j)+\sum_{i\ne j} I_u(X_i;X_j)
```

by the chain rule and cancellation in the entropy difference. Choose $j$ maximizing the last sum, then choose a positive-probability child with at least this expected decrease. The potential stays nonnegative. Summing until fewer than $`\sqrt n`$ blocks remain gives a section with

```math
 m\ge\sqrt n,\qquad \sum_{i\lt j} I_u(X_i;X_j)=O(1),\qquad\space
 \Phi=O(\log n)=o(m), \qquad (3)
```

since the harmonic sum on these sizes is of order $`\log n`$.

Write $`\Sigma=D+E`$ for the covariance of the stacked reduced features, with $D$ its block diagonal. Pinsker and boundedness give $`\|E\|_F\le K_0`$ for a fixed constant $`K_0\ge1`$. Remove $`o(m)`$ blocks so the remaining marginal laws $`u_i`$ converge uniformly to $p$ and every remaining row of $E$ has norm at most $`m^{-1/4}`$. This is possible by $`\sum_i D(u_i\Vert p)\le\Phi`$ and the Frobenius bound. Use the same symbols for principal restrictions. Then $`D\succeq c I`$ for fixed $`c\gt0`$ by positivity and the affine span of $Z$.

Use a fixed constant $`K_1\ge1`$ bounding the Frobenius norm of each compressed score matrix. The full upper block triangular array has norm at most $`K_1m`$. Restoring the removed blocks independently with unchanged marginals in the trial below costs at most $`K_0K_1\sqrt{m\cdot o(m)}=o(m)`$ in score, by Cauchy–Schwarz on affected edges. The retained covariance comes from a marginal, without conditioning away the removed blocks.

## Using the compensation without paying for positive directions

Let $`g=b-h_K(L)/2\gt0`$. Choose a small fixed $`t\gt0`$ such that

```math
 t(\|M\|_{\rm op}+\|L\|_{\rm op})\le c/4.
```

At selected blocks use the new marginal $`p_i'=u_i+tv`$. It preserves all feature means, and its covariance changes by $tM$. Its entropy derivative at the target in direction $v$ is $b$. After decreasing $t$ it gains at least $`(b-g/4)t`$ per changed block for all large $m$ and has a uniform positive floor. Elsewhere keep $`p_i'=u_i`$. The preserved means are essential since the coefficients of the linear terms of $q$ can be arbitrarily large.

Use groups of $`s\ge2`$ selected blocks. On each group the additive covariance matrix $F$ has $tM$ on all diagonal blocks and $`tL/(s-1)`$ on all off-diagonal blocks. Between groups and on unchanged blocks it is zero. Let $`F_0`$ denote the block diagonal part. For $N$ selected blocks the total score loss from $`F-F_0`$ is at most $`tN h_K(L)/2`$, since each group contains $`s(s-1)/2`$ unordered terms and the support function bounds every one. This uses both signs of the compact cap set and allows unrelated matrices on different edges.

Write $`P_s`$ for the projection onto the constant vector on a group. The essential identity is

```math
 F_{\rm group}\space
 =t(I-P_s)\otimes\left(M-\frac{L}{s-1}\right)\space
 + tP_s\otimes(M+L). \qquad (4)
```

The second summand is positive semidefinite and need not be charged in a lower bound on the quadratic form. Denote the direct sum of the first terms by $`F_*`$. It has operator norm at most $`c/4`$ and kills group-constant vectors. The groups can now be chosen as in [the sign-pair argument](i20-mix-polynomial.md#grouping-by-the-small-eigenvectors). We include the estimates.

Fix $`0\lt\lambda\lt1`$ with $`\lambda K_0K_1\le gt/16`$. Take orthonormal columns of $U$ spanning the eigenvectors of $`\Sigma`$ of eigenvalue below $`c/2`$. Each such unit eigenvector $z$ satisfies $`\|Ez\|\ge c/2`$, so the column count $k$ is at most $`4K_0^2/c^2`$. Group the block rows of $`\sqrt m\,U`$ as vectors in $`\mathbb R^{rk}`$. Their sum of squared norms is $mk$. Ignore the rows beyond a fixed ball containing all but at most $`m/8`$ blocks. Divide the ball into a bounded number of cells of diameter at most $`\lambda`$. Keep one group per cell of at least $`\sqrt m`$ blocks. If $`k=0`$ keep a single group. Thus for all large $m$, $`N\ge m/2`$. Replacing grouped rows of $U$ by representatives scaled by $`1/\sqrt m`$ costs at most $`\lambda`$ in Frobenius norm. Therefore $`\|F_*U\|_{\rm op}\le e=\lambda c/4`$.

For a vector of projected lengths $`x,y`$ on the column space of $U$ and its orthogonal complement, respectively, the quadratic form of $`\Sigma+F`$ is at least $`c y^2/4-e(x^2+2xy)\ge-2e(x^2+y^2)`$. Since $`D'=D+F_0\succeq(c/2) I`$, we have

```math
 S=(1-\lambda)(\Sigma+F)+\lambda D'\succeq0 . \qquad (5)
```

This damping costs at most $`\lambda K_0K_1m`$ on the old cross covariances, and the same bound $`tN h_K(L)/2`$ still applies to the new terms. Each group contributes $`t^2s\|L\|_F^2/(s-1)`$ to $`\|F-F_0\|_F^2`$. Each of its rows has off-block norm at most $`t\|L\|_F/\sqrt{s-1}`$. Consequently the off-block part of $S$ has bounded Frobenius norm and maximum row norm tending to zero.

## Turning the matrix into a law

We spell out the finite-feature version of [the Frobenius refresh](i20-mix-polynomial.md#realizing-the-covariance-to-vanishing-frobenius-error), which builds on [SYNTH](i20-synth-round.md) at `f033a1203`. Start from independent letters with marginals $`p_i'`$ on the retained blocks. Center and whiten $Z$ within each block to get the stacked vector $Y$ with identity covariance. Its features remain uniformly bounded by (5) and the floor on $`D'`$. Set

```math
 T=(D')^{-1/2}S(D')^{-1/2},\qquad A=I-\sqrt T.
```

The difference $`T-I`$ has bounded Frobenius norm and vanishing maximum row norm by bounded block dimension and bounded inverse covariance. The same holds for $A$ since $`A^2\preceq(I-T)^2`$. If $`\ell_j`$ are its row norms choose $`\delta\downarrow0`$ slowly enough that $`\sum_j\ell_j^4=o(\delta^2)`$.

Clip each entry of $AY$ to $`[-b_0\delta,b_0\delta]`$ and subtract its mean, calling the result $`G_0`$. Here $`b_0\gt0`$ is a sufficiently small fixed constant. With $`H_0=AY-G_0`$, the mean squared error satisfies

```math
 \mathbb E\|H_0\|^2\space
 \le (b_0\delta)^{-2}\sum_j\mathbb E(AY)_j^4\space
 \le C_0(b_0\delta)^{-2}\sum_j\ell_j^4=o(1).
```

Indeed centering reduces squared error, clipping contributes only above its cutoff, and expanding each fourth moment leaves only fourth moments and paired second moments of independent centered bounded block contributions with coefficients from that row.

Given the input, update blocks independently. Keep each letter with probability $`1-\delta`$ and otherwise sample $z$ with law

```math
 p_i'(z)\left[1-\frac{1-\delta}{\delta}\space
 \langle (G_0)_i,Y_i(z)\rangle\right].
```

Choose $`b_0`$ so the bracket is in $`[1/2,3/2]`$, using bounded whitened features and fixed $r$. This is normalized by centering of $`Y_i`$, and the marginal is $`p_i'`$ by centering of $`G_0`$. Comparing full records to independent refresh from the new marginal laws gives divergence at most $`m\delta\log(3/2)`$ from the product after marginalization. The entropy deficit from that product is therefore $`o(m)`$.

The updated conditional mean in whitened coordinates is $`(1-\delta)(\sqrt T Y+H_0)`$. Conditional independence makes its off-block covariance exactly that of the updated features. The covariance of $`H_0`$ has Frobenius norm at most its trace, which tends to zero. The mixed terms have vanishing Frobenius norm by $`\|\mathbb E H_0Y^\mathsf T\|_F^2\le\mathbb E\|H_0\|^2`$ from Bessel's inequality and bounded operator norm of $`\sqrt T`$. Replacing the scalar attenuation $`(1-\delta)^2`$ by one costs $`o(1)`$ on the off-block part because $`\|T-I\|_F=O(1)`$. Thus after undoing the whitening the covariance agrees with $S$ up to $`o(1)`$ in Frobenius norm. The diagonal blocks agree exactly.

Restore the removed blocks as specified, giving a trial law $`u'`$. The covariance approximation costs only $`o(m)`$ in expected log score by the coefficient bound. Using subadditivity for the old entropy, the gain in entropy plus expected log $q$ is at least

```math
 (b-g/4)tN-tN h_K(L)/2-gtm/16-o(m)\space
 \ \ge\ 5gtm/16-o(m).
```

But this gain equals $`D(u\Vert q)-D(u'\Vert q)\le o(m)`$ by (3). This contradiction proves that the largest affinity is smaller than every inverse polynomial. Any mixture with $`M_n`$ labels has affinity at most $`\sqrt{M_n}`$ times the largest component affinity by subadditivity of square root and Cauchy–Schwarz. Fixed positive overlap forces at least that much affinity, proving the necessity in (1).

## Binary control at every order

On $`d_0\ge2`$ signs take all nonempty proper products $`\chi_A(x)=\prod_{j\in A}x_j`$ as the coordinates of $W$. Write $J$ for the full-product coefficient of $`\log p`$ in this sign basis. The exact polynomial threshold is

```math
 a\ge \frac{|J|}{2^{d_0-1}-1}. \qquad (6)
```

The products and the constant are orthogonal under uniform measure, so the affine span has full dimension. The full coefficient of the quadratic in (1) is the sum of $`G_{A,A^c}`$ over the $`2^{d_0-1}-1`$ unordered complementary pairs, as only complementary subsets multiply to the full product. This proves the lower threshold. For sufficiency use a separate positive semidefinite two-by-two block for each pair. Set its off-diagonal to $`J/(2^{d_0-1}-1)`$ and both diagonals to its absolute value. Its diagonal contribution is constant and the linear terms handle every proper coefficient. In particular (6) gives $`|J|`$ for two signs and $`|J|/3`$ for three. This cap applies to coefficients in the specified product basis.

## Verification boundary

[Lean](i20-mix-featurecap.lean) verifies `FeatureMix.ambient` for the three-distance trace obstruction, `FeatureMix.split` for the entry identity in (4), and `FeatureMix.surplus` for the final arithmetic. Lean 4.19.0 with prebuilt Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. Separation, the comparison of distributions and the limiting proof are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-featurecap.py`. The [exact checks](i20-mix-featurecap.py) compare all 49 scores in the dependent example and 2,040 binary evaluations at orders two through nine. A second control uses the nonorthonormal embedding with columns $`e_1-e_3,e_2-e_3`$, testing all 512 corners at unit cap, including 352 nonsymmetric compressions. In those coordinates $`M=\mathrm{diag}(1,-1)`$, $`L=\mathrm{diag}(0,1)`$ has $`M+L\succeq0`$ and costs four in the support function, compared with six for $`-M`$. It checks (4) at 5,456 group vectors. These are finite identities. Independent verification and priority remain open.

The result concerns fixed positive tables, fixed features and fixed caps on complete graphs. Variable caps, exact simulation and arbitrary support zeros are separate decisions. No class obligation changes.
