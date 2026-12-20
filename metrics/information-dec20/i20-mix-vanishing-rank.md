# A rank estimate for many nearby dense components

MIX · i20-mix-vanishing · [Two-component analysis](i20-mix-vanishing-contrast.md) · [SYNTH's spectral estimate](i20-synth-concentration.md) · [Transition notation](i20-mix-vanishing.md). Handwritten derivation. All distances below are for the nonconstant parts of **log densities** in the uniform second norm.

Suppose $`n\rho^2`$ is bounded and each of $M$ visible pairwise components is within $`K\rho^{1/3}`$ of a common quadratic log weight. Then

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}\le O_K(M\rho^2).
```

The constant can also depend on the bound for $`n\rho^2`$. There is no restriction on the common quadratic, the location of the fields, the positive weights, or the support of the couplings. In particular the linear coefficients need not be diffuse. The [product construction by opposite choices](i20-mix-vanishing.md#upper-bound-just-above-the-first-transition) need not have nearby components, so this statement is a necessary test for an improvement over that construction.

## A cubic diagonal in the quadratic approximation

Write $`F=Q/U`$ relative to uniform and express

```math
 \log F=g+A(p),\quad A(p)=\log\sum_{j=1}^M w_j e^{p_j},
 \quad p_j=L_j+H_j,\quad \|p_j\|_2\le\delta=K\rho^{1/3},
```

with $g$ quadratic and $`L_j,H_j`$ homogeneous Walsh parts of degrees one and two. Intercepts are absorbed into positive weights summing to one and the constant of $g$. Use $`\bar p=\sum_j w_jp_j`$ and put

```math
 B=g+\bar p+\tfrac12\sum_j w_j(p_j-\bar p)^2,\qquad E=\log F-B .
```

We show below that $`\|E\|_1\le C\delta^3`$ under uniform and $`|\mathbb E_{R_b} E-\mathbb E_U E|\le C b\delta^3`$, where $`R_b`$ is the parity product of mean $`b=2\rho/(1+\rho^2)`$.

The test $T$ is the sum of the disjoint triple parities. The degree-three part of $B$ comes solely from $`\sum_j w_j(L_j-\bar L)(H_j-\bar H)`$. Split the sites into first, second and third positions within triples. Form a tensor $D$ of Fourier coefficients of $B$ using one position of each kind. If $`V_i`$ is the span of the $M$ linear coefficient vectors on the positions of kind $i$, then

```math
 (\Pi_1^\perp\otimes\Pi_2^\perp\otimes\Pi_3^\perp)D=0 ,
```

with $`\Pi_i`$ the orthogonal projector onto $`V_i`$. Indeed each term contains a linear factor from one of the spans. In the tensor of coefficients of $T$, namely $`\sum_r e_r\otimes e_r\otimes e_r`$, projection on $`V_i`$ in a single leg retains squared norm $`\mathrm{tr}(\Pi_i)\le M`$. The three leg projections commute, so their union retains squared norm at most $3M$. Consequently

```math
 |\mathbb E_U TB|\le\sqrt{3M}\,\|B\|_2
 \le C\sqrt M\,(\|\log F\|_1+\delta^3).
```

The second inequality uses degree-four norm comparison as proved in [the two-component calculation](i20-mix-vanishing-contrast.md#odd-and-even-taylor-estimates). Since $B$ has degree at most four, $`\mathbb E_{R_b}B-\mathbb E_U B=b\mathbb E_U TB`$ exactly.

Writing $`d=D(U\Vert Q)`$, Jensen and $`\|\log F\|_1\le d+2\sqrt{2d}`$ give

```math
 \log\frac{(1+\rho^2)^n}{C(P,Q)}
 \le\mathbb E_{R_b}\log F
 \le-d+C b\sqrt M(d+\sqrt d+\delta^3).
```

For $`b\sqrt M`$ sufficiently small, completing the square proves the claim. Otherwise the trivial bound $`n\log(1+\rho^2)=O(1)`$ suffices.

## Dimension-free remainder

Here are details avoiding any maximum over the number of parameters. Under a softmax weight $`\pi_j=w_j e^{z_j}/\sum_k w_k e^{z_k}`$ we have $`\pi_j\le w_j e^{z_j-\bar z}`$ by Jensen. The Hessian of $A$ is the covariance form under these weights. Its third derivative on three directions is their centered joint third moment, by differentiation. In particular its absolute value is bounded by eight times the product of their third norms under $`\pi`$.

All vectors of scores below are evaluated on uniform signs with a possible common scalar in $`[0,1]`$ multiplying the three signs of one triple, and a further scalar in $`[0,1]`$ multiplying all scores. For any fixed finite exponent, the exponential moments of $`z_j-\bar z`$ are uniformly bounded for small enough $`\delta`$ by the [quadratic exponential estimate](i20-mix-vanishing-contrast.md#odd-and-even-taylor-estimates). Thus the random variable $`(\sum_j\pi_j |p_j|^3)^{1/3}`$ has any required fixed norm at most $`C\delta`$. Indeed take the norm after cubing, use the triangle inequality and then Hölder on each weighted term. This also holds under a partial parity product of bias at most $b$ by Cauchy–Schwarz since its density relative to uniform has bounded second norm. Taylor's formula through order two now gives the claimed first-norm bound for $E$.

For the tilted difference differentiate in the common bias $z$ from zero to $b$. Each of the $n$ derivative terms uses parity on one uniform triple against the tilted law on the others. Write $`p=p^0+u`$ by separating monomials hitting this triple into $u$. As a function of the score vector, $E$ has Hessian $`A''(p)-A''(0)`$, the integral of $`A'''(s p)[p,\cdot,\cdot]`$ over $`0\le s\le1`$. Subtract the value and linear term of $E$ at $`p^0`$. They have zero correlation with the tested parity. The contribution is therefore bounded by an integral of absolute expectations of

```math
 A'''(s v)[v,u,u],\qquad v=p^0+r u,\quad 0\le r,s\le1.
```

Here multiplying all monomials hitting the triple by $r$ also preserves the required norm bounds, since the coefficient second norms only decrease. For each component put $`d_j=\|u_j\|_2`$ under uniform. A direct third-norm estimate on both copies of $u$ would lose summability. Instead use the centered moment identity

```math
 A'''(s v)[v,u,u]=\sum_j\pi_j(v_j-\bar v_\pi)(u_j-\bar u_\pi)^2 .
```

Its expected absolute value is at most $`C\delta\sum_j w_j d_j^2`$. Indeed expand the right side into sums of products of at most three weights, one $v$ and two $u$ factors. Bound each weight by its original weight times an exponential as above. Hölder bounds each expectation after removal of original weights by $`C\delta d_i d_k`$ for the two increment indices, including repeated indices. Use $`2d_i d_k\le d_i^2+d_k^2`$ and sum. Each monomial in a fixed $`p_j`$ hits at most two triples. Thus the sum of $`d_j^2`$ across the derivative terms is at most $`2\delta^2`$ per label. Integrating gives the required $`O(b\delta^3)`$ bound.

This argument reaches contrasts of order $`\rho^{1/3}`$ without the spectral smallness needed by the group projection test. It does not constrain components far from every common log density, including mixtures of rare or nearly disjoint components.
