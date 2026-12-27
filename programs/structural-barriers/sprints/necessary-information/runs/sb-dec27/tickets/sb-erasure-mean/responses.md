# Arbitrary counts with up to three extra transmissions

**Candidate theorem.** In the binary problem let $N-K\le3$. For every $L$ and every feasible reception count vector, averaging over independent uniform masks of those sizes gives $T\ge R$. Hence [the inequality in question](fibers.md) holds under arbitrary independent reception probabilities in that range.

More generally take any $N\ge K$. Remove one minimum count from the list. Ignore every count equal to $N$ or $N-1$ among the rest. It suffices that the remaining counts take **at most two different values**, with arbitrary multiplicities. This includes all count profiles for $N-K\le3$, since profiles containing a count below $K$ are trivial. It also includes an unlimited range of unequal counts for larger $N$.

## One fresh row

Apply [the center comparison](center.md) at a minimum count. Fix its rows with successful values. For $K\le m\le N$, write $h_m$ for the fraction of all $m$-subsets spanning on the complete common matrix. It suffices to show positive product correlation of the required $h_m$ over the unexposed rows. The already fixed matrix spans, and each remaining $m$ is at least the size of the center. Thus every $h_m$ here is strictly positive.

Given more rows if desired, write $X$ for the current list of fixed rows. Let $y$ be the next uniform row, and let $F_m(y)$ be the conditional mean of $h_m$ with the remaining fresh rows averaged out. If for every such stage

```math
\mathbb E_y\prod_i F_{m_i}(y)\ \ge\ \prod_i\mathbb E_y F_{m_i}(y), \qquad (1)
```

the expected product of the conditional means never decreases upon revealing a new row. Starting at the fixed center and ending at the complete matrix proves the desired result. It is important that the current row may or may not be included in a random subset of size $m$.

## Two different counts suffice for the covariance step

For each subset of positions and each fixing of all rows other than $y$, its success indicator as a function of $y$ is constant, or else the indicator of avoiding one binary hyperplane. In the latter case it equals $(1-(-1)^{u\cdot y})/2$ for a nonzero normal $u$. Thus

```math
F_m(y)/\mathbb E F_m=1-\sum_{u\ne0} a_m(u)(-1)^{u\cdot y},\qquad a_m(u)\ge0,\quad \sum_{u\ne0}a_m(u)\lt1 . \qquad (2)
```

Use strict positivity at zero for the last inequality. Consequently any two such functions have nonnegative covariance by character orthogonality. For their normalized versions $f,g$ and multiplicities $a\ge b\ge1$, the arithmetic-geometric mean inequality gives

```math
a f g\le f^a g^b+(a-b)g+(b-1).
```

Use one copy of $f^a g^b$, then $a-b$ copies of $g$ and $b-1$ copies of one. Taking expectations proves $\mathbb E f^a g^b\ge1$. [Powers.lean](Powers.lean) proves the numerical inequality. A single count uses ordinary Jensen. This proves (1) for the indicated two values before restoring $N-1,N$.

## Separating counts one below the maximum

The factor $F_N$ is identically one. Call a row of $X$ a coloop if removing it destroys full rank. All coloops belong to every row basis of $X$. Take such a basis, and use the coordinates of $y$ in it. The coloop coordinates are independent fair bits independent of all remaining coordinates.

Fix one coloop. Every other row of $X$ has zero component at that coloop, since the span of the other rows is a hyperplane and contains the other basis vectors. For a specified sample including $y$, average the fresh tail rows **after** computing the rank of the sampled fixed rows with $y$. If the coloop was included, changing the corresponding bit of $y$ does not affect this rank. If it was left out, changing the bit from zero to one can only increase the rank, since every sampled fixed row has zero there. Fresh uniform completion is nondecreasing in rank. Every $F_m$ is therefore nondecreasing in each coloop bit with other bits fixed.

For $F_{N-1}$ the only omissions affecting success are individual coloops. Its value depends only on those bits, since after omitting a coloop all other fixed rows already span its complementary hyperplane. Conditional on the other bits, the power of $F_{N-1}$ and the product of all other factors have nonnegative covariance. Indeed this is Harris's inequality on independent bits, or induct on the bits using the covariance of increasing functions of one bit and monotonicity of the conditional means. The conditional mean of the power of $F_{N-1}$ is independent of the other bits. Thus it factors off as a lower bound, and Jensen bounds its mean by the required power of its mean from below. Apply the preceding two-count argument to the remaining product. This proves (1).

## A sufficient condition for the other profiles

At every stage let $m_0$ be the smallest remaining count after discarding $N,N-1$. Suppose the coefficients in (2) satisfy $a_{m_0}(u)\ge a_m(u)$ for every other count $m$ used and every $u\ne0$. Put $f_m=F_m/\mathbb E F_m$. Then

```math
\mathbb E[f_{m_0}/f_m]\le1.
```

Indeed $1/f_m=\sum_{r\ge0}(1-f_m)^r$ converges uniformly by (2) and has all Fourier coefficients nonnegative, since every term does. All coefficients of $f_{m_0}-f_m$ are nonpositive with mean zero. Orthogonality gives the claim by multiplying these two expansions. Under weighting by $f_{m_0}$, the reciprocal argument of [the center proof](center.md#the-center-comparison-for-fixed-masks) now gives (1) with arbitrary multiplicities, using one copy of $f_{m_0}$ as density. This is a sufficient test. Its general validity is unproved.

[response.py](response.py) evaluates the coefficients by summing over subsets of the fixed rows and numbers of selected tail rows. If their fixed subset leaves dimension $d\gt0$ and $r$ fresh tail rows will be sampled, a current row outside the fixed span helps by $s(r,d-1)-s(r,d)$. Its contribution to the magnitude at each nonzero annihilator is this quantity divided by $2^d$ before normalizing, by the character expansion of a subspace indicator. The script compares against direct row and subset enumeration on three cases. It tests all 2418 combinations of spanning prefix multisets and tail lengths zero through two for dimensions one, two and three up to prefix lengths five, six and five respectively. The coloop checks and coefficient order hold there. No such empirical inequality is assumed in the three-extra-transmission proof.
