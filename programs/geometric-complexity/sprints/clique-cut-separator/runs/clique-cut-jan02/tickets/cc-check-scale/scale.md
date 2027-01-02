# How large can an optimal Hamming shift be?

For every disjoint nonempty pair of sets of $N$-bit strings, $`N\ge1`$, the minimum width of an exact real nonnegative factorization of $`H-eJ`$ over feasible $`e\gt0`$ is attained for some $`e\ge\Gamma_N^{-2}`$. This checks the scale in [the historical report](../../../../../tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-parabola.md#one-scale-for-every-cut-without-a-precision-hypothesis) at `2c97e9081444a2b8d20db1fb2552dd55402dad00`. A published theorem also gives the stronger floor $`\Gamma_N^{-1}`$.

Use the exact integers

```math
\begin{aligned}
 q&=2^N,& k_0&=q^2+2,& T&=N(q^2+1)+1,\\[0pt]
 C&=q^2(q+1+N)^2+(k_0+T)^2,& A&=11+8C,& L&=8k_0+1,\\[0pt]
 m_0&=9^{k_0},& \Gamma_N&=2^q m_0!(2A^L)^{m_0}.
\end{aligned}
```

## A compact factor set

Write $R,S$ for the two set sizes and $`w=\sigma(H)`$. The minimum exists because the possible ranks form a nonempty set of natural numbers, including zero when appropriate. The shift one is feasible. Factoring by rows or by columns gives $`w\le\min(R,S)`$. Disjointness gives $`R+S\le q`$, so $`2(R+S)w\le q^2`$.

Start from any witness at width $w$. For each product with nonzero table, divide its left factor by its maximum and multiply its right factor by the same maximum. Evaluating on a maximizing row bounds every new right entry by $N$, since each product is dominated by the whole residual. Replace both factors of a zero product by zero. Thus all factor entries and the shift belong to $`[0,N]`$ even if the supplied factors have arbitrary precision or unbounded rescalings.

## Independent check by a published minimum bound

Use the factor entries themselves and $e$ as the $`a=(R+S)w+1`$ coordinates of a box $`[0,N]^a`$. Intersect with all $RS$ equations

```math
\sum_{j=1}^w l_{xj}b_{jy}+e=H_{xy}.
```

These equations and the two weak inequalities per coordinate give $`m=RS+2a\le3k_0`$ constraints of degree at most two with integer coefficients of magnitude at most $N$. The connected component containing the positive witness is closed in a compact set. The minimum of $`g=-e`$ on this component is strictly negative, including when the box also contains feasible points with zero shift.

[Jeronimo, Perrucci and Tsigaridas, Theorem 1, p. 2, arXiv version](https://arxiv.org/pdf/1112.0544v1#page=2) ([journal article](https://doi.org/10.1137/110857751)) applies with even degree bound two and coefficient bound $N$ including the objective. With $`h=\max(N,2a+2m)`$, it gives a minimizing point with

```math
 e\ge(2^{4-a/2} h\,2^a)^{-a4^a}
 \ge(16h\,2^a)^{-a4^a}\ge\Gamma_N^{-1}.
```

Indeed $`a\le k_0`$, $`h\le A`$, $`2^{a+4}\le A^{8k_0}`$ and $`a4^a\le8^a\le m_0`$. The minimizing point still gives width at most $w$, hence exactly $w$ by minimality. This application to the factor equations and the comparison to the specified integer are deductions here. The theorem concerns general polynomial optimization.

## Check of the elementary argument

The following derivation is independent of the external theorem. Use real square roots of factor entries and shift, plus a coordinate for sphere slack. Let $z$ list those $`k=(R+S)w+2\le k_0`$ coordinates, with $u$ the shift root. Put

```math
 P(z)=\sum_{x,y}\left(\sum_{j=1}^w a_{xj}^2 b_{jy}^2+u^2-H_{xy}\right)^2
       +\left(\sum_{i=1}^k z_i^2-T\right)^2 .
```

Before adding slack the squared norm is at most $`N(q^2+1)`$, so a zero with $`u_0\gt0`$ exists. Every zero with positive $u$ supplies a feasible width $w$ at $`e=u^2`$. With the coefficient one-norm, a sum costs at most the sum of norms and a product at most their product. Thus $`\deg P\le8`$ and $`\lVert P\rVert_1\le RS(w+1+N)^2+(k+T)^2\le C`$.

For $`0\lt t\le1`$ minimize $`P-tu+t^2 B`$ on all of real space, with $`B=\sum_i z_i^{10}`$. Its lower bound $`(\lVert z\rVert^2-T)^2-\lVert z\rVert`$ tends to infinity uniformly, and evaluation at the fixed zero gives a uniform upper bound on minima. Minimizers exist and remain bounded. Comparing a minimizer to that zero, where $`B=B_0`$, gives

```math
 u_t\ge u_0-t B_0,\qquad
 0\le P(z_t)\le t(u_t-u_0)+t^2 B_0 .
```

Along a convergent subsequence as $`t\downarrow0`$ we get a zero with $`u_*\ge u_0\gt0`$. Stationarity at each perturbed minimizer gives, for the indicator $`\delta_{iu}`$ of the designated index,

```math
 10t^2 z_i^9 = t\delta_{iu}-\partial_iP .
```

The right side has degree at most seven in $z$ and joint coefficient one-norm at most $`1+8C`$.

### Pinned determinant

Let $v$ list the $`m=9^k`$ monomials with all exponents at most eight. For every term of $uv$ the starting total degree in $z$ is at most $`8k+1\le L`$. Multiply by $`10t^2`$ in each of $L$ rounds. On terms having an exponent at least nine use the stationarity equation at the first such index. Each child has total degree lower by at least two. Once all exponents are at most eight the multiplier stays scalar. Every path reaches that range, and each round costs a factor at most $A$ in joint coefficient norm. Collecting coefficients gives an integer polynomial matrix $M$ with entry norms at most $`A^L`$ and $`(10t^2)^L u_t v=M(t)v`$ at the minimizer.

The determinant of $`(10t^2)^L X I-M(t)`$ vanishes at $`X=u_t`$ since the evaluation vector contains one. Its leading coefficient in $X$ is $`(10t^2)^{Lm}`$. Its norm is at most $`m!(2A^L)^m\le\Gamma_N`$. The construction needs only pointwise equalities, even for a positive-dimensional solution set.

### Separate determinant without repeated substitution

For $`N=1`$ the sole Hamming entry is one and the optimal shift is one. Otherwise $`q\ge4`$. Index both rows and columns by all monomials of total degree at most $`8k+1`$. In row $`\alpha`$ use the coefficients in $z$ of

```math
\begin{cases}
 (X-u)z^\alpha & \text{if every exponent is at most eight},\\[0pt]
 10t^2z^\alpha+(\partial_iP-t\delta_{iu})z^{\alpha-9e_i}
 & \text{for the first index with }\alpha_i\ge9 .
\end{cases}
```

Here $`e_i`$ denotes the coordinate vector. The first type uses degrees at most $`8k+1`$. All off-diagonal terms in the second type have strictly lower total degree than the row. The evaluated monomial column is again a nonzero kernel vector at $`X=u_t`$. To get the highest possible power of $X$ in the determinant, take the diagonal $X$ from every first-type row. The remaining principal submatrix is triangular in increasing total degree with diagonal $`10t^2`$. Thus the coefficient of $`X^{9^k}`$ is $`(10t^2)^{s-9^k}`$ where $s$ is the number of rows.

There is room for these additional monomials. The $k$-th term in the expansion of $`(1+8)^{10k}`$ bounds $`\binom{10k}{k}8^{9k}`$ from above by the full sum, and $`9^{10}\le32\cdot8^9`$. From $`2k\le q^2+4`$ and $`q\ge4`$ follows $`5k\le3k_0`$. Consequently

```math
 s=\binom{9k+1}{k}\le\binom{10k}{k}\le32^k\le8^{k_0}\le m_0 .
```

Entry norms are at most $A$, so the new determinant has norm at most $`s!A^s\le\Gamma_N`$. This check keeps the perturbation and bypasses any choice of reduction order.

### Specialization for either determinant

In the nonzero integer polynomial $`F(t,X)`$, combine like terms and take the smallest exponent of $t$ still present. Divide by that power before setting $`t=0`$. Along the chosen sequence $`t\gt0`$, division preserves vanishing. Continuity now gives a nonzero integer polynomial vanishing at $`u_*`$, still of norm at most $`\Gamma_N`$. Remove its smallest power of $X$ because $`u_*\gt0`$. The constant term has magnitude at least one. For $`u_*\le1`$ all higher terms together have magnitude at most $`\Gamma_N u_*`$. For $`u_*\gt1`$ the same lower bound $`1\le\Gamma_N u_*`$ holds immediately. Squaring proves the required shift floor.

[Specialize.lean](Specialize.lean) checks this limiting-root inference from the support, norm bound and convergent sequence. [Budget.lean](Budget.lean) checks the variable and constraint counts, the two determinant budgets given their entry bounds, and the comparison after inserting the published bound. The compactness, stationarity and determinant constructions above are mathematical arguments outside those Lean checks.
