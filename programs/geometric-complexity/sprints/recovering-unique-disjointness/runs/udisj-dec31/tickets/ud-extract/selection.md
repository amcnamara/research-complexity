# Selecting coordinates with small quadratic errors

**EXTRACT · Selection lemma.** This is the linear algebra for the existence argument. A subspace of cut prices may measure mostly stars at a few vertices. The proof chooses a common word first. It uses the measurements of individual flips there to control the error from simultaneous flips. No hypothesis on which edges can have nonzero prices is needed.

## 1. Statement

Take $N$ labels including label zero. One additional label, if specified, is reserved. For $`i\lt j`$ let $`z_{ij}\in\mathbb R^r`$ be the columns of an $`r\times\binom N2`$ real matrix with orthonormal rows. Write $`z_{ji}=z_{ij}`$ and $`z_{ii}=0`$. Take an integer $`m\ge1`$, with

```math
 M=16\sqrt r,\qquad
 J=\left\lceil\log_2(32NM/r)\right\rceil,\qquad
 r\ge 2^{16},\qquad \sqrt r\ge 2^{13}m^2J.                    \qquad (2)
```

Here $`r\le\binom N2`$ implies $`J\ge1`$. Then there are a sign word $`\sigma\in\{-1,1\}^N`$, a linear contraction $K$ on Euclidean $`\mathbb R^r`$, and a set $I$ of $m$ distinct nonzero, unreserved labels with the following property. Put

```math
 v_i=\sigma_i K\sum_j \sigma_j z_{ij},\qquad
 u_{ij}=\sigma_i\sigma_j K z_{ij}.
```

Use $V$ for the matrix with columns $`v_i`$ on $I$, and $U$ for the matrix with columns $`u_{ij}`$ on the unordered pairs of $I$. For **all** real vectors $`d\in\mathbb R^I`$, $`f\in[-1,1]^{\binom m2}`$,

```math
 \big\|-2Vd+4Uf\big\|_2\le\frac{1}{4\sqrt m}\sqrt{\frac r{64N}}
 \quad\Longrightarrow\quad
 \|d\|_2\le\frac{1}{2\sqrt m}.                                  \qquad (3)
```

The scale permits a price of norm $`2\sqrt m`$ to lose at most one. The vector $f$ need not be a vector of products of the entries of $d$.

## 2. A sign word with many useful readings

For $`1\le a\le r`$ let $`A_a`$ be the symmetric matrix with zero diagonal and entries $`(z_{ij})_a`$. They are Frobenius orthogonal of squared norm two. Set $`G=\sum_a A_a^2`$, of trace $`2r`$. Let $P$ be the orthogonal projection onto its eigenvectors with eigenvalues at most $`4\sqrt r`$, $`H=\mathrm{Id}-P`$ the complementary projection, and $`h=\mathrm{rank}(H)\le\sqrt r/2`$.

The total squared norms of $`H A_a H`$ sum to at most $`2h^2`$ by Bessel's inequality on the matrix subspace of dimension $`h^2`$. The two off-diagonal blocks have equal norm. Consequently

```math
 \mathrm{tr}(PG)=\sum_a\|A_aP\|_F^2
 \ge r-h^2\ge 3r/4.                  \qquad (4)
```

Take independent uniform signs $`\sigma_j`$. Let $T$ have rows $`(A_a\sigma)^\top`$ and set $`B=TPT^\top`$. Then $`\mathbb E\,\mathrm{tr}(B)=\mathrm{tr}(PG)`$. For any real matrix $X$,

```math
 \mathbb E\,(\sigma^\top X\sigma)^2=
 (\mathrm{tr}X)^2+\sum_{i\lt j}(X_{ij}+X_{ji})^2
 \le(\mathrm{tr}X)^2+2\|X\|_F^2.
```

Indeed distinct unordered sign products are orthogonal in expectation. Apply this to $`X=A_a P A_b`$ and sum over $a,b$. The trace terms are bounded using Bessel on $`A_b/\sqrt2`$ against $`A_a P`$. The other terms sum by cyclicity of trace. This gives

```math
 \mathbb E\,\mathrm{tr}(B^2)
 \le 2\,\mathrm{tr}(PG)+2\,\mathrm{tr}(PGPG)
 \le 4r+16r^{3/2}\le 20r^{3/2}.                                  \qquad (5)
```

Since $`TT^\top\succeq B`$, each ordered eigenvalue dominates the corresponding one of $B$ by the min-max principle. Cap the eigenvalues of $`TT^\top`$ at $M$. The sum after capping is at least $`\mathrm{tr}(B)-\mathrm{tr}(B^2)/(4M)`$, by $`\min(x,M)\ge x-x^2/(4M)`$ for $`x\ge0`$. Its expectation is at least $`3r/4-5r/16\ge 3r/8`$. Fix a word attaining at least $`3r/8`$. On each eigenspace of $`TT^\top`$ of eigenvalue $`x\gt M`$ scale by $`\sqrt{M/x}`$ and leave the others unchanged. This defines $K$. The signed columns $`v_i`$ of $KT$ now satisfy

```math
 \sum_i\|v_i\|_2^2\ge 3r/8,\qquad
 \sum_i v_i v_i^\top\preceq M\,\mathrm{Id},\qquad
 \sum_{i\lt j}u_{ij}u_{ij}^\top\preceq\mathrm{Id}.              \qquad (6)
```

The last inequality uses the orthonormal input rows and the contraction. Capping the full matrix keeps the columns indexed by genuine labels. Projecting the labels by $P$ was only for the estimate.

## 3. Select one set for both kinds of error

Omit label zero and any reserved label, losing at most $`2M\le r/8`$ in squared norm. Discard squared norms at most $`M/2^J`$, losing at most $`r/32`$. One of the $J$ dyadic intervals $`(s,2s]`$ from $`M/2^J`$ to $M$ thus has at least $`r/(8J)`$ total squared norm. Denote its label set by $S$, of size $p$. In particular

```math
 s\ge r/(64N),\qquad R_0=sp\ge r/(16J),\qquad
 R_0\ge32m^2 M,\qquad R_0\ge8192m^4.                             \qquad (7)
```

The last two bounds follow from (2). Thus $`p\ge m`$. Draw $I$ uniformly among its $m$-subsets. For distinct $j,l$ in $I$ use $`C_{i,jl}=v_i^\top u_{jl}/s`$, with $`j\lt l`$ for indexing. Define three sums of squares

```math
 \begin{aligned}
 F&=\sum_{i,j\in I,\ i\ne j}(v_i^\top v_j/s)^2,\\[0pt]
 B_1&=\sum_{i\in I}\sum_{j\lt l\text{ in }I,\ i\in\{j,l\}} C_{i,jl}^2,\\[0pt]
 B_2&=\sum_{i\in I}\sum_{j\lt l\text{ in }I,\ i\notin\{j,l\}} C_{i,jl}^2 .
 \end{aligned}
```

Each prescribed set of $t$ distinct labels survives with probability at most $`(m/p)^t`$. On the full band $S$, the squared inner products of any one $`v_i`$ with the $`v_j`$ sum to at most $`2sM`$, and with the $`u_{jl}`$ to at most $`2s`$, by (6). Apply survival with two labels for $F$ and $`B_1`$, three for $`B_2`$. Hence

```math
 \mathbb E F\le\frac{2m^2M}{R_0},\qquad
 \mathbb E B_1\le\frac{2m^2}{R_0},\qquad
 \mathbb E B_2\le\frac{2m^3M}{R_0^2}.
```

The last estimate uses $`s\le M`$. By (7) the expectation of $`F+256m^2B_1+256m^3B_2`$ is at most $`1/16+1/16+1/512\lt1/4`$. Choose a single set for which the sum is at most $`1/4`$. This separates errors from pairs incident to the measured label from those requiring a third label.

## 4. Uniform error after the selection

Write $`H_0=V^\top V/s`$. Its diagonal is at least one and the off-diagonal part has operator norm at most $`\sqrt F\le1/2`$. Therefore $`H_0\succeq\mathrm{Id}/2`$, and $V$ has least singular value at least $`\sqrt{s/2}`$. For $`\|f\|_\infty\le1`$, Cauchy–Schwarz row by row and the triangle inequality give

```math
 \|Cf\|_2\le \sqrt{mB_1}+m\sqrt{B_2}\le\frac{1}{16\sqrt m}.
```

Indeed there are at most $m$ incident pairs and at most $`m^2`$ remaining pairs per row. For $`e=-2Vd+4Uf`$, multiply by the left inverse $`V^\dagger=(V^\top V)^{-1}V^\top`$ to obtain

```math
 d=2H_0^{-1}Cf-\tfrac12 V^\dagger e,\qquad
 \|d\|_2\le4\|Cf\|_2+\|e\|_2/\sqrt s\le\frac1{2\sqrt m}.
```

This is (3). The signs and labels are fixed before $d$ or $f$ is chosen.
