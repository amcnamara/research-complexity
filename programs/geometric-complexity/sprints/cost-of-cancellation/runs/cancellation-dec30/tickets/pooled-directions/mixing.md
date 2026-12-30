# A rank obstruction after arbitrary mixing of the signed readings

The high-degree count in [(5)](fibers.md) at `609c8cc26a74c3374bf55f7063e0d717ead6743b` permits cancellations within each group of identical permissions. Here we allow **arbitrary linear combinations across the groups** for measuring dimension. We can discard every coefficient of degree at most $d$, including the entire affine target. A full solution would still have large rank on each side. This makes [the supervisor's displacement test](../../reports/2026-12-30-090827-displacement.md) at `99a6e8206e2293620fb1d5f613ff71047fe139a4` robust to arbitrarily many polynomial corrections for these permissions.

Use [(1)](fibers.md) with $`F_A`$ the stack of the signed input rows. Fix any parity fiber $C$ of codimension $a$ as in that proof, and any $`B\in C`$. Choose a vector $u$ of length $m$ with **all entries nonzero**, and a subspace $V$ of dimension $k$ in the space of right labels. Restrict to $`X=u v^\top`$ with $`v\in V`$. Complex probes are allowed by linear extension. Consider the functions

```math
      A\longmapsto \big(v\longmapsto u_\ell(A)(u v^\top)\big),
               \qquad A\in C,\qquad v_\ell(B)\ne0 .
```

Here $`u_\ell(A)`$ and $`v_\ell(B)`$ are the physical slot row and column, distinct from the probe variables $u,v$. Take their row-function span **modulo all functions of degree at most $d$** on $C$ with values in $`V^*`$, where $`d\ge1`$. Denote its dimension by $h$.

* With the two pooled lists, at most $b$ positions per directed raw cell, and every other position unable to contribute on $C$, one has

```math
               k\gt b\quad\Longrightarrow\quad
                 h\ge N-(2d+1)a .                                  \qquad (15)
```

* With all residual products open, more generally with a zero certificate of at most $`c\ge1`$ parity equations per active column as in [(2)](fibers.md), one has

```math
              k\big(N-2d(c+1)(a+ch)\big)\le 2dcr .                   \qquad (16)
```

The transposed versions hold with a dense vector on the output rows. In (15) the sampled bits and total parity must be fixed. In (16) the whole cube is also allowed.

## Freeze a basis before extending

Choose $h$ actual active positions giving a basis modulo the polynomials. In (15) freeze their raw cells at the values of $B$, at most $h$ cells. Every chosen row now vanishes. All the other active rows on these probes reduce to polynomials of degree at most $d$, since their differences from linear combinations of the basis already had that property. The fixed signature gives equations of codimension at most $a$ among the unfrozen cells. Unless (15) holds there is a retained cell at which the argument preceding (4) extends the whole equation. Only its own $b$ positions can contribute there. Yet changing cell $(i,j)$ from $B$ has output $`\pm u_j e_i v^\top`$ of rank $k$ as a function of $v$. This is impossible. The same reasoning works if a probe is any $k$-dimensional space of matrices on which every single input row projection is injective.

In (16) instead impose the zero certificates of the chosen positions, raising codimension to at most $a+ch$. All active probe rows again reduce to polynomials. In the argument for (2) there is no further space to project out. Each virtual edge costs rank $k$ and each slot serves at most $2dc$ edges. This proves (16). The character argument applies entry by entry to real and imaginary parts. No polynomial degree assumption on the original solution was made.

## Consequence for a common linear implementation of a cyclic shift

Let $S$ be the span of **all** the rows $`A\mapsto F_A`$ considered as functions on $C$ valued in linear forms on the full matrix space, again modulo degree at most $d$. Write $T$ for precomposition on such functions with a fixed linear change of $X$. It preserves the subspace being discarded. Define

```math
    e=\dim(S+ST)-\dim S,\qquad Z=S+ST+\cdots+ST^{m-1}.
```

Equivalently $e$ is the minimum joint row rank of $`F_A\circ T_{\rm in}-M F_A-Q(A)`$ over **one** matrix $M$ mixing the slots and any polynomial matrix $Q$ of degree at most $d$ on $C$. Here $`T_{\rm in}`$ denotes the change of $X$, and the residual is concatenated over all $`A\in C`$. For equality choose a complement of $S$ in the quotient, and lift the residual classes by one linear section. Real matrices suffice for real $`T_{\rm in}`$. Complexification below preserves dimensions.

As in the cited report, choose a complement of $S$ in $S+ST$, of dimension $e$. Iterating the inclusion bounds $`\dim Z`$ by $r+(m-1)e$. Use the cyclic permutation $P$ of length $m$ and let $H(k)$ be any nonnegative uniform lower bound for $h$ from (15) or (16) at dimension $k$. Then

```math
\begin{aligned}
 T_{\rm in}(X)=PX &\quad\Longrightarrow\quad r+(m-1)e\ge m H(m),\\[0pt]
 T_{\rm in}(X)=XP &\quad\Longrightarrow\quad r+(m-1)e\ge\lfloor m/k\rfloor H(k).
\end{aligned}                                                       \qquad (17)
```

Indeed $Z$ is invariant and contains every spectral projection of $S$, since $`T^m=1`$. On the left shift the $m$ eigenvectors of $P$ are dense, with coordinates the successive powers of roots of unity. Restrict each projected part to $`u v^\top`$ with its eigenvector $u$ and arbitrary $v$. The other parts vanish there. Each part has dimension at least $H(m)$. On the right shift group distinct eigenvectors of $`P^\top`$ into disjoint sets of $k$ and restrict to their spans in the right factor with one dense $u$. In either case the projected parts are in direct sum, also after taking the polynomial quotient. This proves (17).

At $`L=\Theta(\log m)`$ on the two lists use $`a\le w+1`$, $b=2L$ and $`d=o(L/\ln L)`$. An implementation of the left shift requires $`r+(m-1)e\ge(1-o(1))m^3`$. For the right shift it requires $`\Omega(m^3/L)`$ by $k=b+1$. These estimates hold on **every** fiber, including after resampling. The left shift acts on the first argument coordinate. It need not be a symmetry of the target. The right shift is the one that commutes with all left multiplications.

With every residual open, $c=2$ and fixed $d$, (16) and the left shift give

```math
             16dr+12d(m-1)e\ge m(N-6da).                      \qquad (18)
```

Thus even a redesign with these two-equation zero certificates on the whole cube costs $`\Omega(m^3)`$ if $e=o(N)$ there. For the right shift at $r=O(NL)$ use $`k=\lceil 8dr/N\rceil`$ and $a=o(N)$. Then (16) gives $`H(k)=\Omega(N)`$ and (17) requires $`e=\Omega(N/L)`$.

The report's unrestricted bound on the ordinary right displacement at counting width is stronger in order than this last estimate. Its correction is measured **before** discarding arbitrary polynomial matrices. A whole collection of quadratic augmentations of the kind in that report disappears when $`d\ge2`$. The report imposes no affine zero certificates. Neither argument proves that optimizing the numerical payment will make either displacement small. Large displacement is consistent with the physical slot cost.
