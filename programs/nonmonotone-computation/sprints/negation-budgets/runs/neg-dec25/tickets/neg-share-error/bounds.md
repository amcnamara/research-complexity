# An explicit precision choice for simultaneous correction

The [receiving assessment](https://github.com/amcnamara/research-complexity/blob/dab3055f048090b2f44b79aaf80ba29b4f49f4b7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-085058-alignment.md#the-constant-error-comparison-changed) isolates the step from approximate row laws to one exact signed law. Here is an explicit choice of the exponent in [the stability lemma (9)](repair.md), for checking its quantifiers and the magnitude of each operation. This supplements the algebra and agreement proof there.

Fix $`k\ge1`$. Define

```math
\begin{aligned}
q&=k+1,\quad K=2q,\quad b=(2K+1)2^{K-1},\quad J=K+b,\\[0pt]
H&=b+J+K+1,\qquad R=H+K(b+2),\\[0pt]
C&=2\big(K(R+1)+2q+2\big).
\end{aligned}
```

For every $`m\ge J`$, write $`N=4m`$ and $`e=e_J(\lambda)`$ in the notation of (9). We may take

```math
\|\lambda'-\lambda\|_1\le m^C e. \qquad (16)
```

Here is the estimate, before any deletion of winners.

## Gap step

Let $`\Delta_t=|\widehat P_t-P_t|_c`$, so $`\Delta_0=0`$. The projections $`T_i`$ in (11) have norm at most $`A=N^b`$. Indeed $`\sum_{r\lt b}2^r\binom mr\le\sum_{r\lt b}(2m)^r\le (4m)^b`$. For the original tables (10) gives

```math
|T_i(P_t-B_i(P_{t-1}))|_c
\le (m+1)^{K+1}\,2m^J e\sum_{r\lt b}2^r/r!
\le N^H e.
```

There are at most $`(m+1)^{K+1}`$ old gap vectors. For each, the coefficient at power $r$ of the split difference is a moment discrepancy divided by $`r!`$, and $`t+r\le J`$. Conversion back to ordinary coefficients costs at most $`2^r`$. The last inequality uses $`\sum_{r\lt b}2^r/r!\le2^b`$ and $`m\ge J`$.

Now use the already corrected previous level. The additional discrepancy is at most $`Am\Delta_{t-1}`$ since $`B_i`$ costs at most $m$. The [ordered correction theorem](Correction.lean) applies with $`x=P_t`$, target $`B_i(\widehat P_{t-1})`$ and projections $`T_i`$ in increasing order, reindexing from zero in the formal statement. For the normed group use the real coefficient space on degree $`m-t`$ monomials with the sum norm. The compatibility and triangularity hypotheses are established at (12)–(13). Idempotence follows by truncating the same expansion twice. Thus

```math
\begin{aligned}
\Delta_t
&\le (N^H e+Am\Delta_{t-1})\sum_{i=0}^{t-1}(1+A)^i\\[0pt]
&\le N^R(e+\Delta_{t-1})\le N^{t(R+1)}e.
\end{aligned}
```

The second inequality uses $`Am\le N^H`$ and $`\sum_{i\lt K}(1+A)^i\le K(1+A)^K\le N^{K(b+2)}`$. The last follows by induction since $`2\le N`$. No bound on the auxiliary simultaneous solution is needed.

## Global step

A transcript ending with $`t\le K`$ matched endpoints uses a row difference of norm at most

```math
e+\frac{t!}{(m)_t}\Delta_t
\ \le\ N^{K(R+1)+1} e .
```

Indeed for each gap vector and specified order there are $`(m-t)!`$ permutations and each receives the coefficient difference divided by $`m!`$. Dropping permutations down to observations is a contraction. The bad observations contribute at most $e$. Lifting the difference by uniform independent values on the remaining comparisons preserves the norm exactly. Every row atom is split into equal parts of the same sign.

Apply [the filtering theorem](Filter.lean) with one path per accepting transcript. Its sign function is membership of each comparison in the index of the character. A queried edge flip is a permutation of the full cube, preserving or negating that character according to the sign function. The paths partition the accepted indices since the next edge asked is determined by earlier replies. Paths can have quadratic length, but each contraction costs at most one. There are at most $`(q+1)m^{2q}\le N^{2q+1}`$ paths by their lists of positive replies. Sum the norms. The cost is at most

```math
N^{K(R+1)+2q+2}e\le m^C e
```

because $`4m\le m^2`$. This bounds the **one global change**, including all cancellations and every covered column simultaneously. The moment agreement argument of (9) gives the exact zeros. Equation (16) follows.

## Order of parameters and normalization

Choose the [induction (7)](blocks.md) with $`j=J`$, allowance $`\eta/2`$ and precision exponent $`P=C+2`$. For example at $`k=2`$ we can take $`J=422`$, $`C=40264`$, $`P=40266`$. The constants are intentionally loose. No part of the correction depends on the number of scales or the interpolation degree in that induction.

The initial law has no winner atoms. Put $`\delta=m^{-2}`$. The corrected law has norm at most $`1+\eta/2+\delta`$ and total absolute weight at most $`\delta`$ on all winner atoms together. Removing them leaves mass at least $`1-\delta`$ and does not change any of the zero triangle evaluations covered by $k$ rows, since the disjoint winner intersections use at most $q$ rows. Dividing by the remaining mass costs at most the indicated ratio,

```math
\|\nu\|_1\le\frac{1+\eta/2+\delta}{1-\delta}\le1+\eta
\quad\text{when}\quad
\delta\le\frac{\eta}{2(2+\eta)}.
```

This chooses $m$ only after $`k,\eta`$ and the resulting precision are fixed, and before choosing $n$ in (14). The argument gives no small numerical threshold on $m$ at which the block induction starts.
