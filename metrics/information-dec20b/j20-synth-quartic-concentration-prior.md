# Comparing the quartic mean to independent spins of the same means

SYNTH · `j20-synth-quartic-concentration-prior` · 21 December 2026 UTC · start `5b16bbe49`

Let $X$ have Ising law $`\mu`$ on $n$ signs with score $`\sum_{i\lt j}J_{ij}X_iX_j+h^TX`$, where $J$ is symmetric, has zero diagonal and has maximum absolute row sum at most $`1/4`$. The fields are arbitrary finite reals. Write $`m=\mathbb E X`$. For any real multilinear $F$,

```math
 \left|\mathbb E F(X)-F(m)\right|
 \le \frac16 \sup_{z\in[-1,1]^n}
       \sum_i\max_{j\ne i}|\partial_{ij}F(z)|.
 \qquad (1)
```

Take the empty maximum as zero. The term $`F(m)`$ is exactly the expectation under the independent law with these means. For the random quartic of [`cd862268d`](j20-depend-quartic-address.md) the right side is $`O(\sqrt{n\log n})`$ with high probability, simultaneously for all components chosen after the disorder is known. The useful feature is a **single** evaluation point for the entire sum.

## Direct prior implication

Use [Föllmer, proof of Theorem (1.5), p. 389](https://doi.org/10.1016/0022-1236(82)90053-2), retaining the averaged conditional difference before the final uniform oscillation estimate. For the comparison formula see [Rebeschini and van Handel, Corollary 2.6, p. 8](https://arxiv.org/pdf/1308.4117#page=8) with the discrete metric. Changing site $j$ alters the conditional plus probability at $i$ by at most $`|J_{ij}|`$, since the conditional mean is the hyperbolic tangent of the local field. Thus the influence series is bounded entrywise by $`D=\sum_{k\ge0}|J|^k`$, with absolute values taken entrywise before multiplication. The row sums of $`D-I`$ are at most $`1/3`$. This also verifies the vanishing influence tail, and the finite cube gives the regularity assumptions.

For any function $g$ choose $`a\gt0`$ small enough that $`1+ag`$ is positive. Compare $`\mu`$ to its tilt by $`(1+ag)/(1+a\mathbb E g)`$. Write $`p_j`$ for the conditional plus probability and $`\mathbb E_j`$ for conditional expectation given all other spins under $`\mu`$. Write $`\partial_j g`$ for half the plus-minus difference, the derivative of the multilinear extension. The conditional TV at $j$ equals

```math
 \frac{2a p_j(1-p_j)|\partial_j g|}{1+a\mathbb E_j g}.
```

Average under the **tilted** law as required by the comparison theorem. The marginal density on the other spins cancels the denominator, so the resulting error is at most $`a\mathbb E|\partial_j g|/(2(1+a\mathbb E g))`$. Testing $`X_i`$ has oscillation two at $i$ alone. The difference of its means is $`a\,\mathrm{Cov}(X_i,g)/(1+a\mathbb E g)`$, giving

```math
 |\mathrm{Cov}(X_i,g)|\le\sum_j D_{ij}\mathbb E|\partial_j g|. \qquad (2)
```

For $`Z_t=m+t(X-m)`$, differentiate $`\mathbb E F(Z_t)`$ in $t$. The result is $`\sum_i\mathrm{Cov}(X_i,\partial_i F(Z_t))`$. As a function of $X$ the second covariance argument has $j$-derivative $`t\partial_{ij}F(Z_t)`$, zero at $`j=i`$. Apply (2) and sum **inside** the expectation. The derivative is bounded in absolute value by

```math
 (t/3)\,\mathbb E\sum_i\max_{j\ne i}|\partial_{ij}F(Z_t)|.
```

Integration over $`[0,1]`$ proves (1). Taking a separate worst configuration for each derivative in (2) would lose the common point.

## Random tensor scale

Use DEPEND's signed row selection argument. For independent standard normals $`G_e`$ on four-element sets take $`F(z)=n^{-3/2}\sum_e G_e\prod_{i\in e}z_i`$. Select one column $`j(i)\ne i`$ and a sign per row to express the sum of maxima in (1) as a maximum of signed sums. Each fixed sum is multilinear, so a maximizing point can be chosen among sign vectors. At any fixed signed selection and vertex, each edge occurs at most four times and there are $`n\binom{n-2}2`$ terms counting multiplicity. The Gaussian variance is at most $`4n^{-3}n\binom{n-2}2\le2`$. A Gaussian tail and a union bound over at most $`(2n)^n 2^n`$ choices give the stated order, hence $`o(n^{7/8})`$. No independence of fields, graphs or labels from the tensor is needed.

## Which premises matter

[Adamczak et al., Theorem 2.2](https://arxiv.org/pdf/1809.03187#page=4) give polynomial concentration about the actual expectation with constants depending on a field bound and the Dobrushin parameter. This still leaves the bias. [Bertini, Cirillo and Olivieri, Theorem 2.1, (2.10)–(2.12)](https://arxiv.org/pdf/1110.6034#page=7) give tree decay of cumulants under a consistent spatial expansion of the log partition function with weighted bounds. The signed row sum assumption supplies no prescribed lattice geometry or such expansion in this application. The comparison above needs only the two-law conditional estimate and bypasses higher cumulants.

DEPEND confirmed adoption of the tilt comparison for `j20-depend-quartic-weak-pairs`. No address converse or review of the heat construction is given here. [Lean](j20-synth-quartic-concentration-prior.lean) covers scalar tilt cancellation, the conditional bound and the multiplicity inequality. [Python](j20-synth-quartic-concentration-prior.py) checks 180 exact covariance inequalities and twelve integrated comparisons with mixed signs and field odds up to $`2^{220}`$. The full transfer is a hand argument. Independent review and priority remain open.
