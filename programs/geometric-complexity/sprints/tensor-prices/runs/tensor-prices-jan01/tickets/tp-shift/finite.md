# How many copies erase an exponential lower bound?

Let $`R_p(e)=r(X_e^{\otimes p})^{1/p}`$ with the [same exact real nonnegative rank and Hamming table](blocks.md). Here $p$ is finite. The question is how the cost per copy changes before reaching the asymptotic limit. Assume $`N\ge3`$.

**Upper bound for all predicates.** Simultaneously for every $`p\ge1`$, at any **single fixed** $`0\lt e\le1/N`$,

```math
 R_p(e)\le(2N+1)\,2^{(N/p)\lceil p/N\rceil}
 \le 2(2N+1)\,2^{N/p}.\qquad (6)
```

Split $p$ into $`\lceil p/N\rceil`$ positive blocks of lengths at most $N$. For each block of length $b$, [inequality (1)](blocks.md#one-expensive-factor-per-product) gives cost at most $`(2N+1)^b 2^N`$, since $`1+bm/(2N+1)\le2^N`$ for smaller side $`m\le2^{N-1}`$. Multiply and take roots.

**Matching order in the logarithm.** Use external input H below. For its nonexplicit family, some $`\alpha\gt0`$ and every sufficiently large $N$,

```math
 \max\{\alpha N,2^{\alpha N/p}\}\le\inf_{0\lt e\le1}R_p(e)
 \le R_p(1/N)\le 2(2N+1)\,2^{N/p}.\qquad (7)
```

Indeed $`r(X_e)\ge 2^{\alpha N}`$ for every admissible shift. Fix a positive entry on the other $p-1$ coordinates to recover a positive multiple of $`X_e`$ by restriction. This proves the exponential term.

For the linear term, each side has at least $`2^{\alpha N}`$ words by the row and column upper bounds, and the larger has at least $`2^{N-1}`$. Any affine subspace of dimension $d$ contains at most $`2^d`$ sign words, since some $d$ coordinate functions have independent restrictions to its direction space and give an injective projection. Thus the matrices with rows $`(1,x)`$ on the two sides have ordinary ranks at least $`1+\alpha N`$ and $N$, respectively, in some order. The matrix $`2X_e`$ is their product with the second matrix transposed and the invertible diagonal form $`(N-2e,-1,\ldots,-1)`$ inserted. At most the nullity of the left factor acting on the intermediate space is lost, so the ordinary rank is at least $`1+\alpha N+N-(N+1)=\alpha N`$. It multiplies on powers and lower-bounds every nonnegative count.

Hence $`\log_2\inf_e R_p(e)=\Theta(\log N+N/p)`$ on that family, uniformly in $p$. At $`p=\Omega(N/\log N)`$ every predicate has a polynomial bound with the same shift $1/N$. At $`p=o(N/\log N)`$, the nonexplicit family retains superpolynomial cost per copy even after minimizing over shifts. For a **named** control, parity on $`N\ge3`$ bits has ordinary rank $N+1$ for every shift. On either parity class all first moments and cross moments of distinct signs vanish under the uniform law, by flipping a chosen sign and a spare sign. Thus the two augmented sign matrices have orthogonal nonzero columns. This gives $`N+1\le I(L)\le2N`$ for parity without a one-copy lower bound from another project.

## A large gap already at two copies

Even without choosing a minimizing real shift, take $`e_j=2^{-j}/N`$ for $`0\le j\le N`$. For every predicate, some $`1\le j\le N`$ has $`r(X_{2e_j})\le2r(X_{e_j})`$. Otherwise telescoping would give $`r(X_{1/N})\gt2^N`$ since $`X_{e_N}`$ is positive. Fix this $e=e_j$ once. Then

```math
 X_e^{\otimes2}=\frac12(L\otimes X_{2e}+X_{2e}\otimes L)+e^2J^{\otimes2},
 \qquad r(X_e^{\otimes2})\le8N r(X_e)+1.
```

This exact identity has no negative terms. On the family of (7), the square rank divided by the square of the one-copy rank is $`2^{-\Omega(N)}`$. Restricting one factor still costs at least $`r(X_e)`$, so the estimate is within a factor $`8N+1`$ of that elementary lower bound. This is an existence argument with an $O(N)$-bit shift. It supplies no explicit hard predicate. It does not rely on the stronger monotonicity proof.

## External input for the existential assertions only

**H · ESTABLISHED, published, used at statement level.** [Pavel Hrubeš, On ε-sensitive monotone computations, Computational Complexity 29, 2020](https://doi.org/10.1007/s00037-020-00196-6), [Theorem 2.3, page 6](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6), gives an exponential lower bound on the minimum one-copy rank for some nonexplicit Boolean functions. Transposition is immaterial. The one-copy circuit comparison is also in that theorem. This input supplies only the hard family in (7) and its square consequence. The upper estimates, parity calculation and algebraic identities here are author arguments. They do not need the external counting result.
