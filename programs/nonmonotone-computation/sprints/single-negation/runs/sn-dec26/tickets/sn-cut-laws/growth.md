# A growing gap above the rank bound

Take the uniform targets at any even $`N\ge4`$, with a cut solution on $t$ list positions of arbitrary positive real weights. Put $`r=t-N+1`$. I obtain

```math
N\le 4(r+1)^2(4r)^{2^r-1}.
\qquad (14)
```

In particular **no fixed additive overhead** over $N$ works indefinitely. More precisely $`t-N\ge (1-o(1))\log_2\log_2 N`$. If $`r\le\log_2\log_2 N`$, take two logarithms in (14) to see this, and larger $r$ already suffices. This is independent of [the finite obstruction](small.md) and concerns all balanced cuts.

## A low dimensional Gram matrix

Let $Y$ have the balanced sign vectors as columns $`y_j`$. Write $`c_j=(N-1)w_j`$, $`C=\mathrm{diag}(c_j)`$ and $`J=\mathbf1\mathbf1^\top`$. By [the two moments (8)](construction.md#sign-moments),

```math
Yc=0,\qquad YCY^\top=NI-J,\qquad \sum_j c_j=N-1 .
\qquad (15)
```

In particular $Y$ has rank $`N-1`$, and $`r\ge1`$ since $c$ is a nonzero kernel vector. Consider

```math
R=NC^{-1}-Y^\top Y.
```

For $`A=YC^{1/2}/\sqrt N`$ we have $`AA^\top=I-J/N`$ and $`AA^\top A=A`$. Thus $`A^\top A`$ is an orthogonal projection of rank $`N-1`$, and $`R=NC^{-1/2}(I-A^\top A)C^{-1/2}`$ is positive semidefinite of rank $r$. Write $`R_{ij}=u_i^\top u_j`$ with $`u_i\in\mathbb R^r`$. The **off-diagonal** entries are integers. The diagonal entries

```math
h_i=\|u_i\|^2=N(1/c_i-1)
```

need not be integers. We have $`0\lt c_i\le1`$ and $`\sum_i c_i h_i=Nr`$. The vectors also satisfy

```math
\sum_i c_i u_i u_i^\top=NI_r,\qquad
v=\frac1N\sum_i c_i u_i,\qquad
u_i^\top v=1,\qquad \|v\|^2=1-\frac1N .
\qquad (16)
```

Indeed $`RCR=NR`$ by the projection identity. Taking matrix elements between the spanning vectors $`u_i,u_j`$ gives the first equation. The others follow from $`Rc=N\mathbf1`$ and (15). The strict deficit from one in (16) will keep every projected squared norm below the same integer.

## Two disjoint bases

Start with the zero subspace $E$. Throughout, keep two disjoint index lists $I,J'$ whose corresponding vectors each form a basis of the **same** subspace $E$. Let

```math
B=(u_i^\top u_j)_{i\in I,j\in J'},\qquad D=|\det B|.
```

The empty determinant is one. Otherwise the matrix is invertible because both lists are bases of $E$. Disjointness makes every entry integral, so $`D\ge1`$ is an integer.

For the orthogonal projection $`v_E`$ of $v$ onto $E$, the coordinate vector in the second basis solves $`Bz=\mathbf1`$ by (16). Consequently

```math
\|v_E\|^2=v^\top v_E=\mathbf1^\top B^{-1}\mathbf1\le 1-\frac1D .
\qquad (17)
```

Indeed its product with $D$ is integral by the adjugate, and the squared norm is strictly below one. This includes the empty case with squared norm zero. By (16), $`N\|v_E\|^2=\sum_i c_i(u_i^\top v_E)^2`$. Every index whose vector belongs to $E$ contributes exactly $`c_i`$. Thus

```math
\sum_{i:u_i\notin E} c_i\ \ge\ N/D-1 .
\qquad (18)
```

This uses just the nonnegativity of all other contributions. No assumption of orthogonality outside $E$ is made.

## Extending both bases

Suppose $`N\gt 4(r+1)^2D`$. The mass with $`h_i\gt4rD`$ is at most $`N/(4D)`$ by the trace sum above. By (18), outside $E$ there are at least $`3N/(4D)-1`$ indices with $`h_i\le4rD`$, since each mass is at most one. This exceeds $`r(r+1)/2`$.

Project these vectors onto the orthogonal complement of $E$. All projections are nonzero. In any such list in dimension at most $r$ with more than $`r(r+1)/2`$ entries there are two disjoint bases for a common nonzero subspace. To see this, remove a basis of the current span. If the remaining span has the same dimension, take another basis there and finish. Otherwise repeat on the remainder. Strict dimension drops at every removal would exhaust at most $`r+(r-1)+\cdots+1`$ entries.

Let $k$ be the dimension obtained. Append the corresponding original indices to the two lists. They are still disjoint since all new indices were outside $E$. Both enlarged bases span $E$ plus the common projected subspace, an increase of $`k\ge1`$. For the new determinant $`D'`$,

```math
D'\le D(4rD)^k .
\qquad (19)
```

Indeed in each added vector subtract its projection onto $E$, using its own list's old basis. These row and column operations preserve the determinant and leave a block diagonal matrix. In orthonormal coordinates on the new $k$-space the second block is the transpose of one basis matrix times the other. Each absolute determinant is at most $`(4rD)^{k/2}`$ by the column norm bound. This proves (19) even when the projections are irrational.

After reaching dimension $s$, induction gives $`4rD\le (4r)^{2^s}`$. The initial value is $`4r`$, and (19) raises this bound to at most the power $`k+1\le2^k`$. The extension cannot continue past dimension $r$, so some stage has $`N\le4(r+1)^2 D`$. Use $`s\le r`$ to obtain (14).

The argument uses integrality only across distinct indices, so duplicated rows and nonrational probabilities cause no problem. The growth gap still lies between iterated logarithmic and logarithmic in the [dyadic construction](construction.md). Determinant growth in (19) is the first loss in this lower bound.

[Gap.lean](Gap.lean) checks the adjugate step in (17) from the integer matrix, its nonzero determinant, the real coordinate equations and strict upper bound one. It also checks the numerical induction after (19). [gram.py](gram.py) tracks two disjoint bases and successive determinants on the dyadic examples through $N=128$, with and without splitting one mass to make a diagonal nonintegral. It checks (17)–(19) at each applicable step. The numerical upper bound (14) is loose on these lengths, so the replay deliberately continues the extension whenever it finds the two bases. The linear algebra and dimension argument are hand proofs.
