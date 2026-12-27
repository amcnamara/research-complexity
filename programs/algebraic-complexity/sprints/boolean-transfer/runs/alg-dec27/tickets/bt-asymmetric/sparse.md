# Why the sparse columns control the threshold

FACE · `alg-dec27/bt-asymmetric` · [matrix and upper bound](cuts.md) · [source scope](sources.md)

Use the [same rectangle](cuts.md). Write $`R(n,\lambda,t)=\mathrm{rank}_+(A_{\lambda,t})`$. A positive semidefinite (PSD) rank bound below also lower-bounds nonnegative rank. Given a nonnegative factorization of width $r$, put its row and column factors on the diagonals of $r$ by $r$ PSD matrices. The product trace is the original entry.

## External input

Use [Claude, *Perfect Matching Has No Small Semidefinite Program*, December 2026, Theorem 5.3(a), pp. 8–9, and Proposition 6.2, pp. 14–15](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000154-matching-no-small-sdp/matching-no-small-sdp.pdf#page=9). The input used is the following preprint result, with [published Lean statement](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000154-matching-no-small-sdp/lean/MatchingSDP/Statements.lean#L32-L38).

There are $`c\gt0`$ and $`k_0`$ such that for every even $`k\ge k_0`$ there is a simple graph $G$ on $k$ vertices of maximum degree three for which, simultaneously for $`0\lt u\le1`$,

```math
\mathrm{rank}_{\mathrm{psd}}
  \big((|M\cap\delta(U)|-u)_{U,M}\big)
  \ \ge\ u\,2^{ck}. \qquad (1)
```

Here $U$ ranges over all odd sets of vertices and $M$ over the perfect matchings of $G$. This is the source parameter $`\varepsilon=1-u`$. The degree bound and the uniform dependence on $u$ are both useful. A lower bound only for the unshifted matching polytope would not give (1).

## Paying the reverse term by adding one column function

Take any even $`k_0\le k\le n`$ and suppose $`\lambda k\le t/2`$. Use $G$ on the first $k$ vertices. Fix a matching $P$ pairing off all remaining vertices. For each $M,U$ use

```math
x_M=M\cup P,\qquad
y_U=(E(G)\setminus\delta(U))\cup P .
```

Every $y_U$ is a reject. Its components inside $U$ partition an odd number of vertices. Different odd sets may induce the same column, which can be repeated freely. Every $x_M$ is a perfect matching. Put $`b_U=|y_U|-n/2`$. Since $`|E(G)|\le3k/2`$,

```math
b_U=|E(G)\setminus\delta(U)|-k/2\le k,\qquad
|x_M\setminus y_U|=|M\cap\delta(U)|.
```

The padding cancels from both distances. Normalize by $`1+\lambda`$ and set $`u=t/(2(1+\lambda))`$. Then

```math
|M\cap\delta(U)|-u
=\frac{A_{\lambda,t}(x_M,y_U)}{1+\lambda}
+\frac{t/2-\lambda b_U}{1+\lambda}. \qquad (2)
```

The last summand is nonnegative, even for negative $`b_U`$, and depends only on the column. **The direction of addition matters.** A factorization of the asymmetric matrix supplies one of the hard matrix by adding at most one term. Transposition does not change either rank. Consequently

```math
R(n,\lambda,t)+1\ \ge
\mathrm{rank}_{\mathrm{psd}}(A_{\lambda,t})+1
\ \ge\ \frac{t}{2(1+\lambda)}2^{ck}. \qquad (3)
```

The second inequality uses a scalar block for the extra term in (2). The same bound holds for the restricted rectangle just displayed. One may even delete all columns with isolated vertices at a loss of at most $N$ more terms for nonnegative rank, by restoring those columns separately with the [incidence features](cuts.md#column-arithmetic-and-inexpensive-cases). The remaining core has at most $k$ vertices, regardless of $n$. Motion of the core between columns is unnecessary for the lower bound.

## Rates and the order of optimization

Put $`K=\min\{n,t/\lambda\}`$, taking $K=n$ if $`\lambda=0`$. When $K$ is large choose the greatest even $k$ up to $`\min\{n,t/(2\lambda)\}`$, so $`k\ge K/2-2`$. Combining (3) with the incidence floor and [the cut upper bound](cuts.md#bound) gives, for any fixed $`C\ge0`$ and $`n^{-C}\le t\le1`$,

```math
\log R(n,\lambda,t)=\Theta_C\big(\log n+K\big).
```

Indeed if $K$ is at most a sufficiently large constant times $`(1+C)\log n`$, the incidence floor gives the needed logarithmic lower bound. Otherwise the term $`\log t`$ in (3) can consume only a fixed fraction of the linear exponent. This proves the unit-shift threshold and the following distinctions.

* A sequence at $t=1$ has polynomial width exactly when $`\lambda=\Omega(1/\log n)`$. The condition $`\lambda=o(1/\log n)`$ implies superpolynomial growth. For oscillating sequences failure of the former need only preclude a polynomial envelope.
* At each $`\lambda\gt0`$, allowing **any** positive shift gives

```math
N-n+1\le\min_{0\lt t\le1}R(n,\lambda,t)\le N .
```

Take $`t=\lambda`$ in the upper proof. This includes exponentially small positive prices. No uniform shift was imposed in this minimum.

* At $`\lambda=0`$, the lower input alone gives $`R(n,0,t)\ge t\,2^{cn}`$ for all sufficiently large even $n$ by taking $k=n$ directly in (1), without the extra term. A polynomial-width sequence would need $`t\le2^{-\Omega(n)}`$. This argument leaves the minimum over all positive shifts at zero reverse price open. The endpoint is the oriented odd-cut problem. Each reject is contained in the complement of an odd cut, so a factorization for these maximal rejects extends to the full oriented rectangle by adding at most $N$ incidence terms. Conversely those columns are already present.
* The ordinary choice $`\lambda=1`$ has the cheap incidence factorization at every legal shift. A restriction to these rows by itself gives no lower bound beyond that scale for arbitrary Boolean separation. The asymmetric transition is about these prescribed distances and the stated matching rows.
