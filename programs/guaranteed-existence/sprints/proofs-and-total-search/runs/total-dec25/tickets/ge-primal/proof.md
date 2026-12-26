# Sharing a tournament correction by subtracting the old block

**Candidate for the upper-bound part of [Potechin and Zhang, ICALP 2024, §4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117).** On $`n\ge3`$ labels, there is an explicit static ordering identity of degree $n$ with each surviving coefficient $`+1`$ or $`-1`$. Its support and total absolute coefficient sum are both

```math
2^{\frac12(\log_2 n)^2+O(\log n)}.
```

This replaces the exponential size in Appendix C. The proof below gives exact counts and a strict saving over that construction at every $`n\ge6`$. Signed integer terms are allowed. Some terms now hold even when there is a global minimum. Their cancellation matters.

## Columns and the old recurrence

Use [Definitions 5–9, 30 and Theorem 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18). A tournament on $V$ has $`\binom n2`$ independent bits. The literal $`x_{ij}`$ says $i$ beats $j$, with $`x_{ji}=1-x_{ij}`$. For a nonempty set $S$, write

```math
s_i(S)=\prod_{j\in S\setminus\{i\}}x_{ij},
\qquad F(S)=1-\sum_{i\in S}s_i(S).
```

At most one vertex beats every other vertex in $S$. Thus $F$ indicates that there is no such vertex. We expand $F(V)$ using only directed triangles multiplied by additional literals, then append the $n$ full stars with coefficient one. These are precisely allowed violation columns with literal refinements. A local star in a multiplier is just a list of literals. No local star is treated as a new axiom. Equality is pointwise on **all** tournaments. Use $S+i$ for adjoining a fresh vertex.

For distinct external vertices $`u,v`$ put

```math
M(u,v;S)=\sum_{k\in S}s_k(S)
  (x_{ku}x_{uv}x_{vk}+x_{kv}x_{vu}x_{uk}).
```

Reconstruct the two-copy step of Appendix C as

```math
F(S+u+v)=x_{uv}F(S+u)+x_{vu}F(S+v)+M(u,v;S). \qquad (1)
```

If $u$ beats $v$, then $v$ cannot win globally. With no winner on $`S+u`$, there is none globally. Otherwise the winner survives unless it is some $k$ in $S$ beaten by $v$. This last event is exactly the first orientation in $M$. Interchange $`u,v`$ for the other direction. Mixed terms therefore use the star on $S$ only. The triangle count starts at zero on one or two vertices, and satisfies $`L_n=2L_{n-1}+2(n-2)=2^n-2n`$. Each term contains a unique directed triangle, has $n$ edges and touches every vertex. Indeed a recursive copy attaches a leaf and a mixed term attaches leaves at $k$. The two copies have opposite comparison literals and neither has both external vertices on its triangle, so there are no duplicates. Including stars gives the published $`2^n-n`$.

## One correction shared across insertions

Split $V$ into disjoint blocks $`B,R`$ of sizes $`a=\lceil n/2\rceil`$ and $`b=\lfloor n/2\rfloor`$. Abbreviate $`B_i=s_i(B)`$, $`R_j=s_j(R)`$. First separate the common contribution from the change caused by inserting any local winner $i$ into $R$.

```math
F(V)= F(R)
 +\sum_{i\in B} B_i \big(F(R+i)-F(R)\big)
 +\sum_{j\in R} R_j F(B+j). \qquad (2)
```

Indeed, the change in parentheses is $`\sum_{j\in R}R_j x_{ij}-\prod_{j\in R}x_{ij}`$. The last sum in (2) contributes $`\sum_j R_j-\sum_{i,j} B_iR_j x_{ij}-\sum_j s_j(V)`$. This cancels both the mixed sum and the old negative stars, leaving exactly $F(V)$. In particular, if both blocks have winners their comparison is charged once. Even without a winner in either block the first term gives one. Dropping the subtracted copy inside the sum would overcount by $`(\sum_i B_i)F(R)`$, for instance on a transitive $B$ alongside a cyclic triple $R$.

Choose a pivot $r$ in $R$, and write $`S=R\setminus\{r\}`$. Subtract $F(R)$ from (1) with $u=i,v=r$. The portion with $r$ beating $i$ cancels exactly, using the same expansion for the repeated copy. Thus use

```math
F(R+i)-F(R)=
 x_{ir}\big(F(S+i)-F(R)\big) + M(i,r;S). \qquad (3)
```

Every summand in (3) has a cross edge. Even when $r$ beats $i$ the mixed term can survive. Take $k$ winning $S$ with $`k\to r\to i\to k`$. Then $k$ wins $R$ and no one wins $R+i$. Guarding the entire difference by $`x_{ir}`$ would miss one.

## Exact support after merging

Apply (2) and (3) recursively from six vertices onward, using (1) below six. At each call with a prescribed vertex place it in $R$ as $r$. In the children $F(R)$ and $F(S+i)$ prescribe $r$ and $i$, respectively. In $F(B+j)$ one can prescribe $j$. The top choice is arbitrary. Every triangle term touches the prescribed vertex by induction. The bare copy does so by its prescription. In (3) the guard or the mixed triangle touches $r$. In the last sum of (2) the star on $R$ touches $r$.

Each new multiplier has edges disjoint from the child's, and each resulting term has exactly one directed triangle. Attaching a star by a single vertex, adding an edge between disconnected parts, or adding outward leaves cannot form another cycle. In the negative copy the guard reaches $r$ from outside $R$ even if an edge already enters $r$. There is no indegree-one assumption. The degree is at most $n$ since a child on $b$ gets $a$ new literals and a child on $`a+1`$ gets $`b-1`$. Mixed terms reach $n$.

The following distinctions prove that **no further merges occur**, even if only the edge set of a column is kept.

* The bare copy on $R$ is the only group with no internal $B$ edge. For the last sum in (2) the triangle uses at least two vertices in $B$, so has such an edge. The other groups include a full $B$ star.
* Only that last sum has at least two triangle vertices in $B$. Its internal $R$ edges are exactly the star of $j$, determining the child.
* In the middle sum of (2) the internal $B$ edges determine $i$. Mixed triangles contain both $`i,r`$ and identify their third vertex and orientation. Neither recursive triangle contains both.
* Remove the common $B$ star and guard from the two recursive groups in (3). The first residual edge set touches $i$ and avoids $r$, the second touches $r$ and avoids $i$. Within a group the child edge set is recovered exactly.

Full global stars have no triangle and are mutually distinct. Let $`P_n,Q_n`$ count positive and negative triangle terms and $`T_n=P_n+Q_n`$. Through five vertices take $`(P_n,Q_n)=(L_n,0)`$. The guarded copies have opposite signs on matching child indices. Hence

```math
\begin{aligned}
P_n &= P_b + a(T_b+2(b-1)) + bP_{a+1},\\[0pt]
Q_n &= Q_b + aT_b + bQ_{a+1},\\[0pt]
T_n &= (2a+1)T_b + 2a(b-1)+bT_{a+1}.
\end{aligned}
```

Total mass is $`n+T_n`$. For $`n\ge10`$ insert the inductive Appendix C bounds for both children. The exponential part divided by $`2^n`$ is $`(2a+1)/2^a+2b/2^b\le21/32`$ and the remaining part of $`T_n`$ is $`-4ab-4b-2a`$. The strict comparison follows with the first four rows below.

For the growth estimate let $`m=n-2`$. The largest child has shifted size $`\lceil m/2\rceil`$, with multiplicity at least $`m/2`$. For an upper bound, $`T_n+n`$ is bounded by a constant times $m$ times the maximum child cost including stars, absorbing the quadratic additive term since a child has at least $`m/2`$ stars. Iterate to shifted size at most three. At level $h$ the largest shifted size is $`\lceil m/2^h\rceil`$. Following just the largest child with its multiplicity gives the matching lower estimate for **this expansion**, since it ends with positive triangle count. Summing $`\log_2 m-h+O(1)`$ over $`\log_2 m+O(1)`$ levels gives the stated exponent.

One sign bit per unit suffices. A length and up to $n$ ordered label pairs per column use $`O(n\log n)`$ bits, including a triangle or star designation if required. Depth-first expansion writing attached edges and copying the output lists takes $`O((n+T_n)n\log n)`$ bit operations with labels of logarithmic length and regular array access. Each internal expansion has at least two productive outputs or children, with bounded base cases. There is no charge omitted for repeated uses of a subproof and no extension variable or dynamic inference.

## Checks and boundary

Run `python3 -B verify.py` in this directory. The [checker](verify.py) sums both constructions on every tournament through seven labels, including $`2^{21}`$ rows at seven. It independently merges edge sets and checks counts, degree, orientation consistency, pivot incidence and uniqueness of the triangle for the signed construction through sixteen. Selected counts include all global stars.

| Labels | Positive | Negative | Mass | Appendix C |
|---|---|---|---|---|
| 6 | 50 | 6 | 56 | 58 |
| 7 | 99 | 8 | 107 | 121 |
| 8 | 160 | 32 | 192 | 248 |
| 9 | 263 | 64 | 327 | 503 |
| 16 | 3784 | 2016 | 5800 | 65520 |

[Potechin and Zhang, v1, §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) report real optimum $`52`$ at six, cheaper than this integer construction. [Zhang's thesis, §5](https://knowledge.uchicago.edu/records/k1sd6-3ej49) distinguishes the all-assignment LP from the no-minimum restriction. The restricted $`40`$ there cannot simply be added to six stars. The natural comparison with the general Appendix C construction allows signed coefficients in the same basis. This proof leaves the polynomial upper bound and superpolynomial lower bound open. It gives no separation between binary and unary cost, and makes no claim of priority or independent verification.
