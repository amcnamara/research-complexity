# Simultaneous scalar response spaces

**Signed · author theorem.** A different way to test cancellation allows arbitrary linear changes among **all scalar outputs** of each group, including orthonormalizing their entire function space after discarding all exact dependencies. The test in [(26)](conditioning.md) allows arbitrary overlapping sparse combinations of output vectors. The test here gives more directions and stronger dependence on the group size for a partition. Neither test assumes a bound on circuit coefficients.

## Grouping physical gates

Fix the actual full table, one reference and the participating labels $J$ as in [(12)](repair.md). Use the projection $`\Pi`$ removing separate terms, uniform measurement on the bank product, and at most $K$ affine lines per slot modulo separate terms as in [the vector test](conditioning.md). With $`N=de=tqm^2`$, let $W$ be the $N$-dimensional space of scalar functions spanned by the entries of

```math
                    Z_{ij,ab}=(2A_{ia}-1)(2C_{jb}-1).
```

These functions are orthonormal. For a nonempty group $`I\subseteq J`$ define

```math
       E_I=\mathop{\mathrm{span}}\nolimits
                     \{(\Pi v_g)_{ij}: g\in I,\ 1\le i\le t,\ 1\le j\le q\}.
```

Equation [(8)](advantage.md) projected by $`\Pi`$ gives $`W\subseteq E_J`$. Write $P$ with a subscript for orthogonal projection. Set $`p_0=\max(1,\lceil4\ln K\rceil)`$ and $`H=\exp(1)(5+2p_0)(1+2p_0)`$. For **every** group,

```math
                  \boxed{\displaystyle
                    \mathop{\mathrm{tr}}(P_W P_{E_I})
                          \le H |I|^2 .}                                   \qquad (35)
```

This bound controls the entire subspace, regardless of the scaling, basis or number of its scalar generators.

Partition $J$ arbitrarily into groups $I$ of size at most $s$. On $`E_J`$ consider the positive definite operator

```math
                     \mathcal F=\sum_I P_{E_I}.
```

It is the operator of a frame of subspaces with unit weights, equivalently the operator of the concatenation of orthonormal bases inside the separate groups. Compare [Casazza and Kutyniok, Definition 3.15 and Propositions 3.16–3.17](https://arxiv.org/pdf/math/0311384#page=9). For every $`0\lt\epsilon\lt1`$, at least $`(1-\epsilon)N`$ eigenvalues of $`\mathcal F`$ are at most

```math
                 \frac{H\sum_I |I|^2}{\epsilon N}
                       \le \frac{HsG}{\epsilon N}.                         \qquad (36)
```

Indeed the trace of the compression to $W$ is at most $`H\sum_I |I|^2`$ by (35). Apply the subspace intersection argument of [(26)](conditioning.md#proof). The cutoff here is **absolute**. The bound also holds for a sum of arbitrary positive semidefinite operators dominated by the respective projectors, on the span of their ranges, provided that span contains $W$. In particular a designer can choose a list of scalar functions in each group and normalize the synthesis operator of each list to have norm one. For overlapping groups use the first cutoff in (36) with the actual sum of squared sizes. The second cutoff assumes a partition.

At balanced sizes, polynomial $K$ and counting cost, the cutoff in (36) is $`O_\epsilon(s\log^3 n/n^2)`$. Consequently, if even one partition with maximum size $s$ leaves fewer than $`N/2`$ eigenvalues at or below $`1/n`$, then

```math
                    G=\Omega\left(\frac{n^3}{s\log^2 n}\right).             \qquad (37)
```

For example, if the group projectors commute, each eigenvalue on their joint span is at least one by simultaneous diagonalization. Then $`N\le HsG`$ already by the trace, giving a near-quartic count for bounded $s$. A grouping into larger blocks can absorb any poor conditioning internal to a block at the stated cost.

## Proof of (35)

On scalar functions centered on both banks, the map

```math
       f\longmapsto \widehat f
       =\tfrac12\big(f(A,C)-f(A,C')-f(A',C)+f(A',C')\big)
```

is an isometry in mean square by orthogonality of the four terms, using independent copies. It sends each entry of $Z$ to a product of two independent normalized sign differences, one on each bank. In particular the vector $`\widehat Z`$ of all $N$ transformed entries still has identity second moment matrix. The same moment estimate as [(29)](conditioning.md) applies to the orthogonal projection onto every fixed $k$-dimensional subspace $S$ of $`\mathbb R^N`$,

```math
        \mathbb E\|P_S\widehat Z\|_2^{2p}
                 \le\prod_{j=0}^{p-1}(k+2j)(1+2j).                          \qquad (38)
```

Indeed for each unit vector the scalar form has a coefficient matrix of Frobenius norm one on the two enlarged sign vectors. Taking differences divided by $`\sqrt2`$ on each side is a map with orthonormal rows. The proof by Gaussian substitution in (29) then applies verbatim.

Put $`u=|I|`$. Choose affine lines for the four corners of each label. Break any ambiguity by a fixed ordering. This partitions the enlarged sample space into at most $`K^{4u}`$ cells. On any one cell, the **restrictions** of all functions in $`\widehat E_I`$ span a space of dimension at most $`5u`$. In fact the separate terms vanish pointwise. Each label's transformed vector is a fixed vector plus a combination of four fixed directions. Its scalar coordinates therefore lie in the span of a constant and at most four scalar functions on that cell.

Orthogonally project each entry of $`\widehat Z`$ as a scalar function onto $`\widehat E_I`$, forming one vector of functions $Y$. By the isometry and the orthonormal basis of $W$,

```math
    \mathop{\mathrm{tr}}(P_WP_{E_I})
                 =\mathbb E\|Y\|_2^2=\mathbb E\langle Y,\widehat Z\rangle .
```

On a cell $T$, the evaluations of $Y$ lie in a **fixed** subspace $`S_T`$ of $`\mathbb R^N`$ of dimension at most $`5u`$, by expanding all entries in a basis of the restricted scalar space. Thus Cauchy–Schwarz gives

```math
                 \mathbb E\|Y\|_2^2
                    \le\mathbb E\max_T\|P_{S_T}\widehat Z\|_2^2 .
```

Take $`p=u p_0`$ in (38) and bound the maximum of the $`2p`$ powers by the sum. Taking the root of order $p$ costs at most $`\exp(1)`$ for the cell count. The remaining factor is at most $`(5u+2p)(1+2p)\le u^2(5+2p_0)(1+2p_0)`$. This proves (35). In particular there is no extra multiplicative charge for the number of scalar coordinates or for the condition number of a basis inside $`E_I`$.

## An ordered version excluding exact intersections

Order the groups in any way. At group $I$ let $R$ denote the sum of the preceding spaces. Inside $`E_I`$ remove the exact intersection with $R$ by taking its orthogonal complement within $`E_I`$. Call the remainder $`F_I`$. Define

```math
      Q=\sum_I \mathop{\mathrm{tr}}(P_{F_I}P_R).
```

Here $R$ changes with the group. Exact dependencies incur zero charge. The sum counts the remaining squared cosines of principal angles with the earlier span. Then

```math
                       \sqrt{N}\le \sqrt{HsG}+\sqrt Q.                     \qquad (39)
```

For each $`F_I`$ choose an orthonormal basis $`f_j`$ diagonalizing the compression of $`P_R`$, with eigenvalues $`c_j^2\in[0,1)`$. The normalized residuals $`y_j=(f_j-P_R f_j)/\sqrt{1-c_j^2}`$ form an orthonormal basis of the new part orthogonal to $R$. Taken over all groups these form an orthonormal basis of $`E_J`$. Each $`y_j`$ has inner product $`\sqrt{1-c_j^2}`$ with $`f_j`$, so its component perpendicular to $`f_j`$ has norm $`c_j`$. Hence

```math
       \|P_W y_j\|\le\|P_W f_j\|+c_j .
```

Take the Euclidean norm over the combined list. The squared norm on the left is $N$. The first squared norm on the right is at most $HsG$ by (35). The last is $Q$. This proves (39). At counting cost and $`s=o(n^2/\log^3 n)`$, every ordering therefore requires $`Q\ge (1-o(1))N`$. Conversely if $`Q\le(1-\eta)N`$ for fixed $`0\lt\eta\lt1`$ in even one such grouping and order, the lower bound is $`\Omega_\eta(n^4/(s\log^2 n))`$ for polynomial $K$.

The shared raw kernel can still allow arbitrarily close subspaces. Neither a reverse inequality on these angles nor a uniform lower bound on the spectrum in (36) has been established for an unrestricted redesign.
