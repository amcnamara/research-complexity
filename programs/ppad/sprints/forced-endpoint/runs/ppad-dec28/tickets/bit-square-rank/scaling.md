# The opposite test without certificates over the real and complex fields

On the [square banks with simultaneous ranks](offsets.md) we can require an additional property at the same cost. On **every** choice of tree, disjoint linkage with $`k\ge r/4`$ active paths and prescribed responses, take all the reached diagonals, or any $`K=2^{k-o(r)}`$ of them. Then every opposite block filling over the reals or complex numbers has

```math
\frac{\mathrm{rank}\, R}{b}
 \ge (2/\sqrt{3})^{k/2} 2^{-o(r)} .
\qquad (15)
```

This also holds for the support zero pattern. It is a lower bound for separate directed matrices of arbitrary block size with no bounds on entry magnitude or computation of the unconstrained blocks. In particular a subexponential opposite witness over four elements would need a loss exponential in $r$ in **any** conversion to a complex representation of this pattern. The proof uses real or complex subspaces throughout. Its positive definite scaling and projections supply no such conversion.

## A spectral inequality for fractional rank

Let $A$ be any zero-one matrix with unit diagonal on $K$ labels, with $A=1$ denoting the reached entries. For $`0\lt p\lt 1`$ set $`L=\|A-p\mathbf 1\mathbf 1^\top\|`$ in spectral norm. The two block minima of [the rank tests](compression.md#resources-and-products), taken over the complex numbers, satisfy

```math
\beta_{\mathbb C}\ge\frac{pK}{L+1},
\qquad
L\alpha_{\mathbb C}\ge(1-p)K.
\qquad (16)
```

For the second inequality interpret the display as applying to each feasible cost. No symmetry, transitivity or regularity is required. Real matrices have the same rank over the complex numbers.

Take a feasible factorization of rank $D$. Each column map from $`\mathbb C^b`$ has image $`V_y\subseteq\mathbb C^D`$ of dimension $b$. The corresponding row map $`C_y`$ is injective on that image and kills the spaces at its forced zeros. Choose a nonzero subspace $W$ maximizing

```math
\rho=\frac{\sum_y\dim(V_y\cap W)}{\dim W}\ge Kb/D
```

and of smallest dimension among maximizers. The ratio has finitely many possibilities. Write $`U_y=V_y\cap W`$, $`b_y=\dim U_y`$, $`B=\sum_y b_y`$. The crucial point is that there is one invertible change of coordinates on $W$ after which the orthogonal projections $`P_y`$ onto the changed $`U_y`$ satisfy

```math
\sum_y P_y=\rho I_W .
\qquad (17)
```

We prove this below. Apply the inverse coordinate change inside every restricted row map. For each $x$ choose an orthogonal projection $`T_x`$ onto a $`b_x`$-dimensional subspace of the orthogonal complement of its kernel. This is possible by injectivity on the changed $`U_x`$. Now $`M_{xy}=\mathrm{tr}(T_x P_y)`$ is nonnegative, is zero on the prescribed zeros, and is at most $`b_x`$. Moreover

```math
\sum_{xy}M_{xy}=\rho B,\qquad
\left|\sum_{xy}(A_{xy}-p)M_{xy}\right|\le LB .
```

The bound is Cauchy–Schwarz applied to lists of matrices with the Hilbert–Schmidt inner product. Both sums of squared norms equal $B$ and the scalar operator on lists has norm $L$. In the opposite case only diagonal entries can contribute to $`\sum A_{xy}M_{xy}`$, so $`p\rho B\le (1+L)B`$. For the support case this sum is $`\rho B`$, hence $`(1-p)\rho B\le LB`$. This proves (16) since $`B>0`$.

## Why the projections can be balanced

Put $`m=\dim W`$ and let $`E_y`$ be a matrix whose columns are an orthonormal basis of $`U_y`$. Ignore zero spaces. Minimize over invertible maps $g$ on $W$ the function

```math
\Phi(g)=\sum_y\ln\det(E_y^*g^*gE_y)-2\rho\ln|\det g|.
```

It is invariant under scalar multiplication. Restrict to $`|\det g|=1`$. A minimum exists. To see this, consider a sequence with singular values $`\exp(t_1),\ldots,\exp(t_m)`$ in decreasing order, $`\sum_i t_i=0`$, and $`t_1-t_m\to\infty`$. Pass to a subsequence along which the right singular bases converge. In the limiting basis choose for each $`E_y`$ the first independent rows in order until its column rank is exhausted. The square minor on these indices stays bounded away from zero in magnitude in the approaching bases.

Let $`n_i`$ count how often index $i$ was chosen. For every $`1\le j\lt m`$,

```math
\sum_{i\le j} n_i
 = B-\sum_y\dim(U_y\cap W_j) > \rho j,
```

where $`W_j`$ is spanned by the last $`m-j`$ limiting basis vectors. The strict inequality uses minimality of the maximizer's dimension. Using just the chosen minor in each Gram determinant by Cauchy–Binet gives

```math
\Phi(g)\ge -C+2\sum_i n_i t_i
 = -C+2\sum_{j\lt m}(t_j-t_{j+1})\sum_{i\le j}(n_i-\rho)
 \longrightarrow+\infty .
```

Here $C$ is fixed along the subsequence. This rules out escape of minimizing sequences. With bounded spread the determinant normalization bounds both the map and its inverse, so compactness gives a minimizer. The one-dimensional case holds directly.

Vary a minimizer by left multiplication by $`\exp(tH)`$ for arbitrary Hermitian $H$. The derivative at zero is $`2\mathrm{tr}(H(\sum_y P_y-\rho I))`$, using $`P_y=gE_y(E_y^*g^*gE_y)^{-1}E_y^*g^*`$. Vanishing for all $H$ proves (17).

This is the simple-data scaling argument of Brascamp–Lieb theory. Compare [Bennett, Carbery, Christ and Tao, Definition 1.12 and Theorem 1.13](https://arxiv.org/pdf/math/0505065#page=6) and [journal version](https://doi.org/10.1007/s00039-007-0619-6). Apply the dimension conditions to the projections from $W$ onto the $`U_y`$ with weights $`1/\rho`$, taking orthogonal complements in the strict intersection inequality. [Dvir and Hu, Theorem 1.4](https://arxiv.org/pdf/1412.0795#page=3), [journal record](https://doi.org/10.1007/s00454-016-9781-7), also balance projections, with a hypothesis involving a convex hull of whole-subspace basis selections. The proof above only uses the intersection counts and allows unequal remaining dimensions after restriction. The scaling principle is prior work.

## Applying the spectrum on the actual product

Add to the simultaneous event in [the construction](offsets.md#physical-construction-for-simultaneous-ranks) the requirement that **every** nonzero frequency have mixed rank at least $`k/2`$ on the full $`k\times k`$ paired data sites. This holds by exactly the same $H$-frame count there with $`u=w=k`$ and a union over at most $`2^n3^s`$ choices before orientation. No further wires, products or replies are needed.

For one such frequency drop pure phases by unitary row and column scaling. The full complex phase matrix $P$ has entries $`\zeta^{x^\top M y}`$ with $`t=\mathrm{rank}_3 M\ge k/2`$. The absolute entries of $`PP^*`$ are

```math
2^k\,2^{-|\mathrm{supp}((x-x')^\top M)|}.
```

For fixed $x$, with $`x'`$ uniform, the average of the second factor is at most $`(3/4)^t`$ by the pivot argument in [the bias proof](bias.md#a-bias-bound-before-differencing), using only $t$ independent columns. Thus the maximum absolute row sum of $`PP^*`$ is at most $`2^{2k}(3/4)^t`$. The norm of $P$ is at most $`2^k(\sqrt{3}/2)^t`$.

Take $`A=[Q=0]`$ on any selected labels and $`p=3^{-s}`$. Character averaging over the complex numbers with the trivial term removed, followed by restriction of rows and columns, yields $`L\le 2^k(\sqrt{3}/2)^{k/2}`$. Now (16) proves (15). With the general right sides of (16) the same estimate is available on smaller sets but may be vacuous.

In fact on this product the support pattern has **subexponential fractional cost over the ternary field**, by the scalar polynomial $`\prod_j(1-Q_j^2)`$ and the count of row monomials. The complex lower bound applies to precisely the same pattern. This exhibits a field change of exponential size on the actual labels. It leaves unresolved where the four-element field lies and whether one can choose a better product there. All proofs in this note are by hand.
