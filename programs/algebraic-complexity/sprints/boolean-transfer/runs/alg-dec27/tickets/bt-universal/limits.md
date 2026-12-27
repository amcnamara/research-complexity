# What the approximation discards

Let $`m=2^N`$, let $J$ denote all ones, and write $H$ for the full ordinary Hamming matrix. For a nonconstant predicate $f$ put $`X=f^{-1}(1)`$, $`Y=f^{-1}(0)`$ and $`M=H|_{X\times Y}`$. A nonnegative factorization of width $r$ has product $B$. Fix $`0\lt\epsilon\le1`$, $`0\lt\alpha\lt1`$. On an individual cut require

```math
 E=M-\epsilon J-B,\qquad
 \lVert E\rVert_{\max}\le\alpha\epsilon,\qquad
 p=\mathrm{rank}(E),\qquad
 R(f)=\min_{0\lt\eta\le1}\mathrm{rank}_+(M-\eta J).
```

Here $p$ is ordinary real rank. Factors and shifts can be chosen afresh for each predicate. We have $p\le N+1+r$ by expanding the distance in individual sign characters and the constant.

## The common requirement

For a **common** matrix use the same $B$ on the full cube square and require the error bound only off the diagonal. Every ordered unequal pair belongs to a cut, even if we allow only the $2N$ dictators and their complements. In this section $p$ is rank of the full residual including the induced diagonal. There is no constraint on the diagonal of $B$ beyond nonnegativity.

Put $`A=(B-H+\epsilon J)/\epsilon`$. Its diagonal entries are at least one. Normalize each row by its own diagonal entry. The resulting matrix has rank $p$, diagonal one and all other absolute entries at most $\alpha$. At zero error this forces $p=m$ and $r\ge m-N-1$. Yet each oriented dictator individually has an exact factorization at every shift with at most $2N-1$ terms, using the constant $1-\epsilon$ and both mismatch orientations on every other bit.

For $`m^{-1/2}\le\alpha\le1/4`$, [Alon, Theorem 2.1](https://web.stanford.edu/class/cs114/readings/JL-Alon.pdf#page=2) gives

```math
 p\ge c\,N/(\alpha^2\log(1/\alpha)).
```

The theorem permits nonsymmetric matrices. Below this range the squared Frobenius norm of the normalized matrix is at most $`m+m(m-1)\alpha^2\lt2m`$. The absolute trace is at most the sum of the singular values, itself at most $\sqrt p$ times the Frobenius norm. Thus $p\ge m/2$. For all $\alpha\lt1$, the normalized rows lie in the unit ball of their span in maximum norm with pairwise distance at least $1-\alpha$. Packing disjoint open balls of radius $(1-\alpha)/2$ bounds $m$ by $`(1+2/(1-\alpha))^p`$.

There is also a linear width lower bound without the rank subtraction. Restrict to opposite first bits. The target $`1-\epsilon+H_{N-1}`$ on the remaining bits has $N$ singular values at least $`2^{N-1}/2`$ for $N\ge2$, by the constant and the $N-1$ individual sign characters. Squared Frobenius error is at most $`(2^{N-1}\alpha\epsilon)^2`$. An approximation of rank $r$ therefore needs $`r\ge N-4(\alpha\epsilon)^2`$. Indeed, on the span of those right singular vectors its kernel has dimension at least $N-r$, and each orthonormal kernel direction incurs the corresponding minimum squared loss.

Together with [the tree](tree.md), for all sufficiently large $N$ the minimum common width at any fixed admissible shift satisfies

```math
 \Omega\left(\min\left\{m,\frac{N}{\alpha^2\log(2/\alpha)}\right\}\right)
 \le r_{\rm common}\le
 O\left(\min\left\{m,\frac{N\log(2N)}{\alpha^2}\right\}\right). \qquad (4)
```

For the left side use $p\le r+N+1=O(r)$ and use the linear bound alone for $\alpha\gt1/4$. Thus polynomial common width is possible for inverse polynomial error fractions. At superpolynomially small error fractions it is impossible. A common matrix at one shift is the quantity in (4). The [construction](tree.md) even shares its unweighted factors across all shifts.

## Exact counting for individual predicates

For $`N\ge30`$, set $`w=2^{\lfloor N/3\rfloor-3}`$ and $K=N+1+w$. At most $`2^{m/16}`$ predicates can have $R(f)\le w$. The proof allows arbitrary real coefficients, arbitrary auxiliary dimension and any admissible positive shift chosen for the predicate.

Suppose $`M-\eta J=UV`$ has width at most $w$ with nonnegative factors. Pad to width $w$ and write $v_y$ for column $y$ of $V$. For each Boolean $x$ the test

```math
 \exists u\in\mathbb R^w_{\ge0}:\quad
 \langle u,v_y\rangle=H(x,y)-\eta\quad (y\in Y)
```

recovers precisely $X$. A yes word uses its row factor. A no word fails its own equation since $\eta\gt0$. All the equations are homogeneous in $(1,x,u)$, since distance from a fixed word is affine on the cube.

The count now follows from [the finite sign argument](https://github.com/amcnamara/research-complexity/blob/b694f3d802ce72928ccc1ec1c5a136698529d043/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-repair/cutoff.md#a-counting-bound-with-no-positive-margin-assumption). For clarity, take a spanning subset of the equations and pad to a real $K\times K$ matrix. For each fixed $x$ the signs of all minors of the resulting augmented system $Au=b(x)$ determine feasibility with $u\ge0$. A feasible vector of minimum support uses independent columns, by subtracting a dependence until some coordinate vanishes. Consistency and the signs of the unique coefficients on each independent support are determined by minors, including the zero signs. The zero right side allows empty support. There are at most $`m\,2^{K+w+1}`$ polynomials of degree at most $w+1$ in $K^2$ variables. Thus by [Warren–Alon as stated in Hrubeš and Talebanfard, Theorem 10](https://arxiv.org/pdf/2105.11996v1#page=7), the logarithm to base two of the labeling count is at most

```math
 K^2\big(\log_2(24(w+1))+N+K+w+1\big)
 \le20 w^3\lt m/16 . \qquad (5)
```

Here $N+1\le w$, $K\le2w$ and $\log_2(24(w+1))\le w$. The variables of the matrix absorb the choice of $\eta$. No union bound over possible shifts is taken. Unrestricted linear separators with $w$ inequalities have the same form after introducing nonnegative slacks and eliminating free variables. This is a direct version of the [finite-set count of Hrubeš, CCC 2024, Theorem 13](https://users.math.cas.cz/~hrubes/PDFs/HardSub.pdf#page=8).

Consequently most predicates have $`R(f)=\Omega(2^{N/3})`$. This also holds within the family fixing every word starting with two zeros to yes and every word starting with zero then one to no. There are $`2^{m/2}`$ completions. On those two subcubes the previous singular-value argument forces $`r\ge N-1-4(\alpha\epsilon)^2`$. Thus the exact and approximate scales can be separated exponentially on one predicate even when its approximation can be redesigned without regard to any other cut.

This use of counting is nonconstructive. The existence of exponentially hard predicates was already part of [Hrubeš, 2020, Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6). See also [Hrubeš and Talebanfard, v1, Theorem 16](https://arxiv.org/pdf/2105.11996v1#page=9) for the exponent up to a lower-order loss.

## Error rank after arbitrary refactorization

Use [the priced tensor correction](https://github.com/amcnamara/research-complexity/blob/b694f3d802ce72928ccc1ec1c5a136698529d043/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-repair/transfer.md#upper-bounds) as a **necessary test on any chosen approximation**. There is no prescribed initial product. For any $p\ge1$ and integer $k\ge1$ put $`d_k=\binom{p+k-1}{k}`$. If $`\alpha(2d_k)^{1/(2k)}\lt1`$ then $R(f)\le r+4d_k$. Indeed one can append the correction for $E$ at spend $`t=\alpha\epsilon(2d_k)^{1/(2k)}\lt\epsilon`$, giving an exact product at an admissible shift. For $p=0$ already $R(f)\le r$.

Write $R=R(f)$. Suppose $R\gt8$, $r\le R/2$ and $`0\lt\alpha\le1/4`$. Then

```math
 p\ge\min\left\{\frac R8,\frac{\log_2(R/8)}{128\alpha^2\log_2(1/\alpha)}\right\}. \qquad (6)
```

Take $`k=\lceil32\alpha^2p\rceil`$. The binomial estimate gives

```math
 \alpha^2 d_k^{1/k}\le e\alpha^2(p+k-1)/k
 \le e(\alpha^2+1/32)\le9/32 .
```

Thus $`2\alpha^{2k}d_k\le2(9/32)^k\lt1`$, verifying strictness, and $`R/8\le d_k\le\alpha^{-2k}`$. At $k=1$ this gives $p\ge R/8$. Otherwise $`k\le64\alpha^2p`$, giving (6) by logarithms.

There is a weaker estimate for every $`0\lt\alpha\lt1`$. In the column span of $E$ cover the maximum-norm unit ball by a net of radius $`\gamma=(1-\alpha)/2`$ with centers in that ball. A maximal separated set has size at most $`(1+2/\gamma)^p`$ by volume. Its convex hull contains the ball scaled by $1-\gamma$, by testing each real linear functional at a maximizing point and its nearest center. Thus at $`t=\alpha\epsilon/(1-\gamma)\lt\epsilon`$, each column of $E/t$ is in the hull. Add the all-ones vector to the centers to give nonnegative generators and scale the weights by $t$. This proves

```math
 R\le r+\left(1+\frac4{1-\alpha}\right)^p . \qquad (7)
```

In particular, for the predicates counted above any polynomial-width approximation at fixed $\alpha$ has $p=\Omega_\alpha(N)$. The tree achieves $p=O_\alpha(N)$. For inverse polynomial $\alpha\le1/4$, (6) gives $`p=\Omega(N/(\alpha^2\log(1/\alpha)))`$. This also lower-bounds width up to subtracting $N+1$, which is negligible if $\alpha$ tends to zero. For $`\alpha=2^{-\kappa N}`$ with fixed $`0\lt\kappa\lt1/6`$, the tree still gives an exponential separation from $R$ and the lower and upper exponents for approximate width both equal $2\kappa$. For $`\alpha\le2^{-N/6}`$, (6) and $p\le r+N+1$ already force width $`\Omega(2^{N/3})`$ on those predicates, also when $r\gt R/2$ by the exact bound. Here one uses that $`\alpha^2\log(1/\alpha)`$ increases for $`0\lt\alpha\le1/4`$.

These conclusions concern the rank of the actual error of an arbitrarily chosen small approximation. A hard correction for a particular supplied product would not alone imply any of them.
