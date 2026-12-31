# Testing directions separately from the responses

Here is a further weakening of the geometric hypothesis in [the group theorem](blocks.md). It tests a family of output directions before seeing any address rule or any real multipliers. It also gives a necessary approximation property of any putative construction. All measurements are still exact.

Keep the notation and hypotheses of [the quantitative statement](blocks.md#quantitative-statement), except for the bound on cross projections. Choose any linear maps $`R_g:E_g\to\mathbb R^j`$ such that $`P_g R_g=I_{E_g}`$. Define

```math
 \rho_g=\|R_g\|_{\mathrm{op}},\qquad
 b_g=\max_{h\ne g}\|P_h R_g\|_{\mathrm{op}}^2 ,
```

with empty maximum zero. For $`j=u`$, $`J=\Omega(u)`$, $`k=O(1)`$, $`n=O(u)`$, $`q\le u`$, $`H_0=O(\sqrt u\log u)`$ and $`e=O(u^{3/2}\log u)`$, it suffices that

```math
            \sum_g\rho_g^2=O(u),\qquad \sum_g b_g=O(1)              \qquad (1)
```

to force $`m=O(\sqrt u\log u)`$. Here and in the estimates below take the actual slot spaces, of dimensions at most $`k_g q`$ apiece. There is no bound on any decoder coefficient.

For example, start with subspaces $`E_g^0`$ satisfying the old cross projection condition and apply the same invertible map $S$ of bounded condition number to each, **leaving the targets fixed**. Write $`S_g:E_g^0\to E_g`$ for its restriction and set $`R_g=S^{-\top} S_g^*`$ where $`S_g^*:E_g\to E_g^0`$ is the adjoint between these spaces. Pairing against $`S y`$ for $`y\in E_g^0`$ proves the diagonal identity. Pairing against unit $`S y`$ for $`y\in E_h^0`$ bounds $`\|P_h R_g\|`$ by the old cross norm times $`\|S\|\|S^{-1}\|`$. Also $`\rho_g\le\|S\|\|S^{-1}\|`$. This allows large correlations in every pair of a matching. A fixed shear on each successive pair of coordinate vectors already gives such a matching.

## Rank test

Use the law, common weight, normalized group matrices $`A_g`$ and weighted target $T$ of [the group proof](blocks.md). Let $B$ concatenate the columns of $`R_g A_g`$ acting pointwise. The diagonal blocks of $`B^*A`$ are identities. The off-diagonal bound becomes

```math
 \|B^*A-I\|_{\mathrm F}^2
 \le F_R=2\sum_g b_g k_g\big(n+\kappa d_g\log(K k_g q^{k_g})\big).
 \qquad (2)
```

Indeed fix $g$ and compare $`R_g A_g`$ against all $`A_h`$ with $`h\ne g`$. Enlarge the latter ranges separately by their address letters, as in [the covariance argument](blocks.md#3-charge-group-overlaps-by-conditional-covariance). On any letter of $h$, projecting $`R_g A_g`$ into $`E_h`$ costs at most $`\sqrt{b_g}`$ relative to $`A_g`$. The same rank $`k_h`$ bound and (5)–(6) there prove (2) after summation. No bound comparing directions inside group $g$ is used.

Enlarging to the letter ranges of $`R_g A_g`$ when testing against $T$ gives

```math
 \|B^*T\|_{\mathrm F}^2+\|A^*T\|_{\mathrm F}^2
 \le M_R=\sum_g(1+\rho_g^2) k_g(4H_*+4k_g\log q+2).                \qquad (3)
```

The new range on each letter still has dimension at most $`k_g`$. The positive operator $`(R_g A_g)(R_g A_g)^*`$ is at most $`\rho_g^2`$ times the projector onto the enlarged range since $`A_g`$ is an isometry.

Put $`a=J/(4j)`$. Use as $Z$ the orthonormal left singular vectors of $T$ for squared singular values at least $a$, and let $r$ be their number. By the target energy estimate, $`mJ/2\le 4r+4jH_*+amj`$. Form the square matrix

```math
 C=\begin{bmatrix}B & Z\end{bmatrix}^*
   \begin{bmatrix}A & Z\end{bmatrix}.
```

Writing $`d=\sum_g d_g`$, its rank is at most $`d+e`$ because the target is in the joint recovery span. Its size is $`d+r`$. On the kernel, $`I-C`$ acts as the identity. Hence

```math
 r-e\le\|I-C\|_{\mathrm F}^2
 \le F_R+M_R/a,\qquad
 \frac{mJ}{16}\le e+F_R+M_R/a+jH_* .                              \qquad (4)
```

The cross terms use $`a ZZ^*\preceq TT^*`$. This works even if $C$ is nonsymmetric and the tests have arbitrarily poor mutual conditioning. With $`\kappa=\sqrt u`$ and $`L=nu`$, (1) bounds each term on the right of (4) by $`O(u^{3/2}\log u)`$.

## What an escaping family must permit

For singleton groups with unit directions $`v_g`$, the test $`\rho_g\le A_0`$, $`\sqrt{b_g}\le B_0/\sqrt u`$ for specified positive constants is equivalent to the following inequality for every choice of real coefficients:

```math
 1\le A_0\left\|v_g-\sum_{h\ne g}c_h v_h\right\|_2
        +\frac{B_0}{\sqrt u}\sum_{h\ne g}|c_h| .                  \qquad (5)
```

To see this, put $`y=R_g v_g`$. Then $`\langle y,v_g\rangle=1`$. Apply $y$ to the decomposition in (5) for necessity. Conversely, the infimum of the right side with $`v_g`$ replaced by a free vector is a norm. It is the quotient of the weighted sum of Euclidean and absolute-value norms by the kernel of the indicated sum map. A norming functional at $`v_g`$ has Euclidean norm at most $`A_0`$ and absolute value at most $`B_0/\sqrt u`$ on each other direction, by testing each summand alone. Its value on $`v_g`$ is at least one by (5). Scale to equality.

There is a quantitative necessary condition. In an escaping sequence with $`m/(\sqrt u\log u)\to\infty`$ and $`n=O(u)`$, for **each** fixed $`A_0,B_0\gt0`$ at least $`\Omega(m)`$ slots must violate (5) at all sufficiently large sizes in the sequence. Indeed omit the $f$ failing slots and pay at most $`fu`$ extra dimensions in (4). All previously valid tests still work after omission. For $`P=I`$ and all words, (4) gives $`m/16\le f+O(\sqrt u\log u)`$. If no slots remain, the target dimension alone gives $`mu\le fu`$. The same reasoning applies after any fixed prior splitting with total $`O(u)`$ slots. Thus many directions would have arbitrarily accurate approximations at arbitrarily small constant multiples of $`\sqrt u`$ in absolute coefficient sum, with quantifiers as above. These need not be sparse or exact.

This is a necessary condition only. For instance two copies of each direction violate the singleton test for large $u$ even in an orthogonal block example. Grouping the copies fixes that failure. More generally a single nonzero output functional on at most $w$ slots already implies $`m\le w(1+\log_2 q)`$ on the full cube. Keep one data column pairing nontrivially with it. On each of at most $`q^w`$ joint addresses the tagged sign row belongs to the span of $w$ fixed rows and hence the untagged sign row belongs there too. A space of dimension at most $w$ has at most $`2^w`$ sign rows, by injective projection onto pivot coordinates. Neither this observation nor (5) handles every family of directions.
