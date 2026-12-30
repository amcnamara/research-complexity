# A support test from the projection onto nonlinear differences

**Author candidate for [faces](../../../../../../OBLIGATIONS.md).** Consider just the local [two-word identity (13)](../mf-one-product/basis.md) at `1f1a29160dd6f9fb59dd035f0c892c8b06ea1cc0`. We give an obstruction for overlapping supports, allowing arbitrary dependencies between factor spaces. We impose no condition on the magnitudes of the factors, their joint ranks, or the number of slots. The general local decision remains open.

## 1. Statement

Put $`d=m^2`$. Let $`p(x)=x-u`$ and $`q(y)=y-v`$ be the prescribed translated word maps on the two binary $m$-cubes. In the [sprint](../../../../SPRINT.md) one translation is zero and the other is the prescribed word. Keep one fixed subspace $H$ of dimension at most $d/8$ in the real matrix space, and write $`\pi`$ for the quotient. Suppose that on **all** pairs

```math
             \pi(p(x)\otimes q(y))=\sum_i f_i(x)g_i(y)w_i .               \qquad (1)
```

Here the slots are a finite physical list. Their output vectors $`w_i`$ are arbitrary but fixed across words. We even allow signed real factors. Ignore identically zero products. For independent uniform words let

```math
 X_i=1_{f_i(x)\ne0},\quad Y_i=1_{g_i(y)\ne0},\quad
 \alpha_i=\mathbb E X_i,\quad \beta_i=\mathbb E Y_i,\quad
 h_i=\alpha_i+\beta_i,\quad s=\sum_i h_i,\quad a=16s/d .
```

Assume for some $`K\ge1`$ that

```math
                   \mathbb E Y_i Y_j\le K\beta_i\beta_j
                      \quad (i\ne j).                                   \qquad (2)
```

If the $`X_i`$ are four-wise independent, then

```math
                     s=\Omega\left(m^{8/5}/K^{4/5}\right).              \qquad (3)
```

The same holds with the banks exchanged. Thus $`s=O(m^{3/2})`$ is impossible in this case even for $`K=o(m^{1/8})`$. No direct sum of rare function spaces or sparse change of basis is needed. We give a necessary fourth moment test without the independence hypothesis in §4. The hypotheses need only hold on the list left in §2. All density costs there are measured using the original $s$.

## 2. Rank deletion and simultaneous rescaling

The left side spans the quotient since both word maps span their entire respective spaces. Thus $`s\gt0`$. We work with $`a\le1/48`$, as the larger case already implies (3).

Successively discard any nonempty subset $J$ of slots with current output rank at most $`\sum_{i\in J}h_i/a`$. At each step project out that output span. The total additional loss is at most $`s/a=d/16`$, so a nonzero reading remains. Continue with these projected outputs denoted by the same letters, and index the surviving slots by $I$. For each nonempty $`J\subseteq I`$,

```math
            \dim\mathrm{span}\{w_i:i\in J\}\gt\sum_{i\in J}h_i/a.        \qquad (4)
```

In particular each $`h_i\lt a`$. The extra projection is a deduction from (1) and is common to every pair. It does not enlarge the error allowed to the designer.

For each $y$ take the matrix with columns $`e^{z_i/2}g_i(y)w_i`$, using orthonormal coordinates in the span of the active outputs. Write $`R_y`$ for the orthogonal projection in $`\mathbb R^I`$ onto its row space. There is a **single** real vector $z$ for which $`M=\mathbb E_y R_y`$ satisfies

```math
                         M_{ii}\ge\frac{\beta_i h_i}{2a}.               \qquad (5)
```

To see this, take the log determinant of the matrix times its transpose, interpreted as zero log determinant for empty span. By Cauchy–Binet this function $`L_y(z)`$ is the logarithm of

```math
               \sum_{B} c_{B,y}\exp\left(\sum_{i\in B} z_i\right)
```

over bases of active outputs, with strictly positive coefficients. For $`z_i\ge0`$, insert active outputs in order of decreasing $`z_i`$, retaining the independent increments. The retained basis on every positive threshold set contains exactly its rank there. Integrating the thresholds and using (4), its weight is at least $`\sum_i Y_i h_i z_i/a`$. The logarithms of the positive coefficients have a finite common lower bound. Consequently

```math
                  \mathbb E_y L_y(z) - \sum_i\frac{\beta_i h_i}{2a}z_i
```

tends to infinity as $`\|z\|`$ tends to infinity in the closed nonnegative orthant. At a minimum every positive coordinate direction has nonnegative derivative. For the column matrix $A$, differentiating $`\ln\det(AA^\top)`$ in $`z_i`$ gives the corresponding diagonal of $`A^\top(AA^\top)^{-1}A=R_y`$, including zero on inactive columns. This proves (5). Only existence is used.

## 3. One projection controls every nonlinear difference

Use the scaled left column

```math
               F_i(x)=\sqrt{\beta_i}\,e^{-z_i/2}f_i(x).
```

Let $U$ span $`\sum_x c_x F(x)`$ for every real list with $`\sum_x c_x=0`$ and $`\sum_x c_x x=0`$. Let $P$ be orthogonal projection onto $U$ and write $`\ell_i=P_{ii}`$. For each $`b\in U`$ the vector $`t_i=b_i/\sqrt{\beta_i}`$ is in the kernel of every $`R_y`$, by (1) and affinity in $x$. Thus $`Mt=0`$.

The off-diagonal entry $`(R_y)_{ij}`$ vanishes unless both slots are active. By Cauchy–Schwarz and (2),

```math
 \sum_{j\ne i}\frac{M_{ij}^2}{\beta_j}
 \le K\beta_i\sum_{j\ne i}\mathbb E_y (R_y)_{ij}^2
 \le K\beta_i M_{ii}.
```

The last step uses $`R_y^2=R_y`$. Isolate coordinate $i$ in $`Mt=0`$, square and apply Cauchy–Schwarz again. This gives

```math
 \frac{M_{ii}^2 b_i^2}{\beta_i}\le K\beta_i M_{ii}\|b\|^2,
 \qquad
               \ell_i\le \frac{K\beta_i^2}{M_{ii}}
                   \le 2Ka\,\frac{\beta_i}{h_i}\le 2Ka.                 \qquad (6)
```

Indeed the largest squared coordinate of a unit vector in $U$ is $`\ell_i`$ at position $i$, with zero bound for the zero space. The factor $`\sqrt{\beta_i}`$ in $F$ is important when there are many very rare slots. Without any uniform (2), one can replace $K$ in (6) by the maximum coincidence ratio with this particular $i$, taking at least one.

Set $`V(x)=(1-P)F(x)`$. This is affine by the definition of $U$, as is seen by interpolating at zero and the units. It is not identically zero. Otherwise all $`F(x)`$ would lie in $U$, forcing every projected output in (1) to vanish. Let $`D_x=\mathrm{diag}(X_i)`$. We claim

```math
            \Pr_x\big[\|P D_x P\|_{\rm op}\gt 1/2\big]\ge 1/12.         \qquad (7)
```

On the complementary event, since $`D_x F(x)=F(x)`$ and $`\|P D_x\|_{\rm op}^2=\|P D_x P\|_{\rm op}`$, we have $`\|V(x)\|^2\ge\|F(x)\|^2/2`$. Also $`\|V(x)\|^2=\langle F(x),D_x V(x)\rangle`$, so there $`\|V(x)\|^2\le2\|D_x V(x)\|^2`$.

Every real affine coordinate $Z$ on a uniform cube has $`\mathbb E Z^4\le3(\mathbb E Z^2)^2`$. Center the bits to signs and expand, counting the pairings and allowing the constant coefficient as an extra independent sign by multiplying the whole expression by that sign. Cauchy–Schwarz on each coordinate gives, for any event $E$ of probability $r$,

```math
 \mathbb E\,1_E\|V\|^2\le\sqrt{3r}\,\mathbb E\|V\|^2,\qquad
 \mathbb E\|D_x V\|^2\le\sqrt{3a}\,\mathbb E\|V\|^2 .
```

Taking $E$ to be the event in (7) gives $`1\le\sqrt{3r}+2\sqrt{3a}`$, proving (7).

## 4. The fourth moment obstruction

Write $`u_i=P e_i`$, $`A_i=u_i u_i^\top`$, $`Z_i=X_i-\alpha_i`$ and

```math
             B=\sum_i Z_i A_i = P(D_x-\mathbb E D_x)P .
```

Since $`\|P(\mathbb E D_x)P\|_{\rm op}\le a`$, (7) implies

```math
                       \mathbb E\,\mathrm{tr}(B^4)\ge1/3072.            \qquad (8)
```

In fact on the indicated event the real symmetric matrix has some eigenvalue of absolute value at least $1/4$.

Let $`Z'_i`$ be centered indicators with the same marginals and fully independent coordinates. Define $`B'`$ accordingly. Put $`L=2Ka`$. Expanding the independent trace leaves only four equal indices or two pairs. We have $`\mathbb E (Z'_i)^4\le\alpha_i`$, $`\mathrm{tr}(A_i^4)=\ell_i^4`$, and

```math
  \mathrm{tr}(A_i A_j A_i A_j)=P_{ij}^4
          \le\ell_i\ell_j P_{ij}^2=\mathrm{tr}(A_i^2 A_j^2).
```

By cyclicity this bounds every pairing. Summing three pairings over ordered distinct indices and using $`\sum_j P_{ij}^2=\ell_i`$ gives

```math
 \begin{aligned}
 \mathbb E\,\mathrm{tr}((B')^4)
 &\le \sum_i\alpha_i\ell_i^4+
       3\sum_{i,j}\alpha_i\alpha_j\ell_i\ell_j P_{ij}^2\\[0pt]
 &\le (L^4+3a L^3)s\le40K^4 a^4 s .                                   \qquad (9)
 \end{aligned}
```

In particular four-wise independence suffices to equate (8)'s moment with (9)'s. Substitution of $`a=16s/d`$ proves (3).

For the general case put

```math
 \Delta_{ijkl}=\mathbb E Z_i Z_j Z_k Z_l-\mathbb E Z'_i Z'_j Z'_k Z'_l .
```

Even when supports or spans repeat, (8) and (9) require

```math
 \sum_{i,j,k,l}\Delta_{ijkl}P_{ij}P_{jk}P_{kl}P_{li}
                 \ge 1/3072-40K^4 a^4 s.                             \qquad (10)
```

Thus at $`O(m^{3/2})`$ cost and bounded right coincidence ratios, a left fourth moment must differ by a constant **in the direction of a single projection** obeying (6). The second term on the right tends to zero as $`O(m^{-1/2})`$. The analogous conclusion holds on the other bank when the left ratios are bounded. A support-only sufficient test is to upper bound the absolute value of the sum uniformly over orthogonal projections satisfying (6). The projection supplied here is specific to the actual numerical realization. Pairwise independence alone does not make the sum zero.

### Relation to the earlier grouping test

The [signed grouping inequality (22)](../mf-one-product/groups.md) at the opening revision counts the union of a group's supports against all slots touched by its dual functionals. The argument here instead uses a common projection for all signed combinations annihilating affine functions. It does not choose bases separately in intersecting spaces. Neither the low diagonal bound (6) nor the moment requirement (8) requires any independence on the left. The missing step in the general case is controlling the correlations in (10) or excluding their simultaneous realization with the actual decoder and both banks. A chance to close this gap would be to exploit correlations that force large repeated spans using the grouping test.
