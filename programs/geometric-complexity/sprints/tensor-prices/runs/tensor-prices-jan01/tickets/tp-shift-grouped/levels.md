# Few values on one side force a larger square

Let $`M=2^n`$, $`K=M^{1/3}`$. Consider any nonconstant cut with accepting set $A$ and rejecting set $B$, the table $`X=H-eJ`$ with $`0\lt e\le1`$ and an exact decomposition

```math
 X(x,y)X(u,v)=\sum_{i=1}^R f_i(x,u)g_i(y,v)
```

into arbitrary nonnegative grouped functions. Fix any $`(u,v)`$ with $`X(u,v)\gt0`$. Set $`F_i(x)=f_i(x,u)`$ and $`G_i(y)=g_i(y,v)/X(u,v)`$. Positive rescaling of each $`F_i`$ with the reciprocal applied to $`G_i`$ is allowed. Choose **any** subset of the accepting words giving a basis of

```math
 E=\mathrm{span}\{(1,x,F_1(x),\ldots,F_R(x)):x\in A\}.
```

Call the number of distinct entries in coordinate $`F_i`$ on those basis words $`l_i`$, and let $`l_*`$ count distinct entries pooled over all $R$ such coordinates.

**Claim.** For all sufficiently large $n$, outside a fraction $`2^{-\Omega(M)}`$ of labelings, the following hold simultaneously at every width, shift, positive slice and choice of basis and scales,

```math
 R\sum_{i=1}^R l_i\gt M/256,\qquad
 R\,l_*\gt M/256\quad\text{if }R\le\sqrt{M/(1024n)}. \qquad (31)
```

Both statements also hold with the copies exchanged and on the column side by transposition and complementation. No public alphabet is assumed. There is no condition on the number of distinct values used on the opposite side.

* If each row function on this slice takes at most $L$ distinct values, then $`R\gt\sqrt{M/(256 L)}`$. Even adaptive binary row factors with arbitrary column factors thus require $`\Omega(2^{n/2})`$ products.
* At $`R\le CK`$ for any fixed $`C\ge1`$, each positive slice requires $`\Omega_C(K^2)`$ distinct entries even after pooling across coordinates and choosing scales. At least $`\Omega_C(K)`$ labels take $`\Omega_C(K)`$ different values each on the basis. Indeed each label has at most $`R+n+1\le2CK`$ basis entries. Labels with at most $`K/(512 C^2)`$ values contribute at most $`K^2/(512C)`$ in total, less than half the required sum. There is no assertion that the same labels witness the row and column estimates.
* These tests also apply after replacing the frozen second arguments by arbitrary separate nonnegative linear combinations of rows and of columns with a positive contracted target. The resulting one-copy equality suffices. A zero target cannot be used, in particular on a crossing edge at unit shift.

## Counting basis descriptions

It suffices to work with any one-copy equality $`X(x,y)=F(x)\cdot G(y)`$ with nonnegative factors. Use the [one-copy span test](../tp-check-threshold/review.md#lower-bounds-with-arbitrary-grouped-factors),

```math
 p\in A\quad\Longleftrightarrow\quad
 \exists w\ge0:\ (1,p,w)\in E . \qquad (32)
```

The forward implication uses $`F(p)`$. For $`p\in B`$ homogenize $`H(x,p)-e-w\cdot G(p)`$ in the first coordinate. The resulting linear functional vanishes on $E$ but at $`(1,p,w)`$ is strictly negative for all $`w\ge0`$. In particular neither the shift nor any of the $`G_i`$ need to be stored.

A violation of the first inequality in (31) requires $`R\le\sqrt M/16`$ since $`l_i\ge1`$. A violation at any width below $`K/64`$ is already excluded by [the slice assertion](slices.md) with the constant and bits as features. So restrict the count to $`K/64\le R\le\sqrt M/16`$. Put $`T=R+n+1\le2R`$ and pad the basis to $T$ vectors by zero vectors.

In the first case record $`l_1,\ldots,l_R`$ and choose an index among $`l_i`$ real numbers for each basis entry in coordinate $i$. In the second case use one common dictionary of $`l_*`$ real numbers. Padding rows are flagged and their entries are fixed at zero. Record the flag and word bits on each row. With $`q=\sum_i l_i`$ or $`q=l_*`$ respectively, violation of the corresponding bound gives $`q\le M/(256R)`$. The base-two logarithm of the number of discrete choices, including sizes and width, is at most

```math
 O(nR)+
 \begin{cases}
 T\sum_i\log_2 l_i\le Tq & \text{for individual dictionaries},\\[0pt]
 TR\log_2 l_*\le 2R^2n & \text{for the common dictionary}.
 \end{cases}
```

Here $`O(nR)=o(M)`$, and the second line uses $`R\le\sqrt{M/(1024n)}`$ to keep the term at most $`M/512`$. The first line costs at most $`M/128`$.

It remains to count all real values of the $q$ dictionary entries at once. Write (32) as equality of a linear combination of the padded basis vectors to $`(1,p,w)`$. Split each coefficient of the combination into the difference of two nonnegative numbers. This gives $T$ equations in at most $`2T+R\le3T`$ nonnegative variables. The entries of the augmented matrix are affine in the dictionary entries. Across all words the [minor criterion](slices.md#counting-the-tests-including-zero-signs) uses at most $`M2^{4T+1}`$ polynomials of degree at most $T$. By the [sign bound with zeros](https://arxiv.org/pdf/2105.11996v1#page=7), padding by repetitions if necessary, the log of the number of sign patterns is at most

```math
 q\big(\log_2(24T)+n+4T+1\big)
 \le6Tq\le12Rq\le 12M/256.
```

Thus even after allowing all choices of dictionaries the number of exceptional labelings for each count is below $`2^{M/8}`$ for large $n$. Taking the union with the small-width exception and its complement-color counterpart proves (31). This argument measures exact distinct values. It gives no rounding guarantee and does not charge the bit length of a real number.
