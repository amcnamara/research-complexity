# Rank after independent affine changes within blocks

**Scope.** This is a hand argument about the dimension added by changes of coordinates. It allows an arbitrary common weight, including cancellations within each column or row, extending the [earlier product expansion test](../bit-common-weight/blocks.md). It does not bound the original dimension from below unless the cost of closure is controlled.

Use the [square mixtures](compression.md#resources-and-products) satisfying [the simultaneous image estimate (13)](../bit-common-weight/stack.md#image-dimension-of-the-polar-map). Let $`k=\Theta(r)`$ and select **any** $`K=2^{\Omega(r)}`$ reached diagonal labels $X$. Fix any partition of the column positions into blocks of lengths at most $b$ with number $`l=o(k)`$ and $`ab=o(k)`$, where $`a=\lceil64n/s\rceil`$. For example, use successive blocks of length $`\lfloor\sqrt{k}\rfloor`$ with one possible shorter block.

Take any common weight $G$ on the selected square with unit diagonal. For each row $x$ use any **one** extension $`f_x`$ of its entries to the column cube, the same at all frequencies. After dropping pure phases form the rows

```math
g_{\lambda,x}(y)=f_x(y)\omega^{x^\top B_\lambda y},
\qquad B_\lambda=\sum_j\lambda_j B_j ,
```

where the matrices here are the mixed parts on the paired sites. For each frequency take the span over four elements of these rows together with all their precompositions by independent invertible binary affine changes on the blocks. Write $`D_\lambda`$ for its dimension. Then

```math
\mathbb E_\lambda\log_2 D_\lambda\ge k-ab-(1+\log_2 e)l=k-o(k).
\qquad (24)
```

In particular take $G$ to be any support filling of rank $h$ extended by zero. Before closure the rank at **each** frequency is exactly $h$. Indeed the full phase is one wherever the filling is nonzero, and removing the pure terms just rescales rows and columns on the selected set. Thus a saving $`K/h\ge2^{\delta r}`$ would require exponential dimension growth under these changes. This also shows the cost of assuming such invariance on a sparse label set. For example, a single point mass has one-dimensional span and its translates alone span the cube.

## An averaging fact for correlated bases

Over a finite field, give each factor of a tensor product a randomly weighted basis, allowing arbitrary dependence between factors. The weight of a nonzero vector is the minimum weight used in its expansion. A tensor basis element has the sum of the factor weights. For a subspace define its degree as the sum of weights of a basis adapted to the decreasing filtration by weight, intersected with the subspace. Equivalently, start with the smallest weight times the dimension, then add each positive jump in weight times the dimension inside the corresponding upper level.

Suppose each factor has expected degree at most zero on every fixed subspace. Then every fixed nonzero tensor has expected weight at most zero. Here is a proof for the case of finite random choices used below. Compare the optimization in [Totaro, Propositions 1 and 2, Section 3](https://www.math.ucla.edu/~totaro/papers/public_html/tensor.pdf#page=6) and [journal record](https://doi.org/10.1215/S0012-7094-96-08304-0). We give the argument over the finite coefficient field directly.

For the tensor, maximize its weight over all factor bases with the combined list of real weights $t$ having Euclidean norm one. The maximum $M$ exists by finiteness of the bases and continuity for fixed bases. It is positive by taking constant positive weights. All maximizing weights are nonnegative, since setting negative ones to zero and renormalizing would improve the result.

For each outcome choose a basis in each factor splitting both the maximizing filtration and the sampled filtration. Two flags admit such a basis by extending bases of their intersections successively modulo the sum of the two preceding intersections. The tensor weight is unchanged by such splitting, since each upper level is the sum of products of local levels whose weights sum to at least its threshold. In the common splitting let $u$ be the list of sampled weights and $w$ the sampled tensor weight. Taking minima of sums and using maximality gives, for small positive $z$,

```math
M+zw\le M\|t+zu\|_2,
\qquad w\le M\langle t,u\rangle .
```

In each factor the inner product is the smallest maximizing weight times the sampled degree of the whole factor, plus the successive jumps times the sampled degrees of the **fixed** maximizing upper levels. Each coefficient is nonnegative. Taking expectations proves the assertion.

## One useful row

For a block $I$ call the row $x$ good there when $`(x^\top B_\lambda)_I`$ is uniform on the entire ternary block at uniform frequency. If a row is bad on $a$ blocks, there is a nonzero ternary direction in each such block pairing to zero with that row for every frequency. For fixed choices of those directions their common row annihilator has dimension below $`m_0=\lceil2^{16}(n/s)^2\rceil`$ by (13), extending the directions and the rows to their disjoint sites. Thus there are at most $`k^a 3^{ab}2^{m_0}=2^{o(k)}`$ such Boolean rows by projecting the annihilator onto pivots. Choose one row in $X$ with fewer than $a$ bad blocks. Its extension is nonzero.

On a good block of length $m$, take Boolean squarefree monomials as basis, with costs

```math
c(S)=\log_2 V(m,|S|),\qquad V(m,j)=\sum_{i=0}^j\binom mi .
```

Give them weights $`\bar c-c(S)`$, where $`\bar c`$ is the uniform mean over subsets. Pull back this filtration by the block's character modulation. Its expected degree is at most zero on every subspace. Indeed the whole space has degree zero. Each degree is supermodular on subspaces by the intersection formula for upper levels. A positive maximum of the expectation would therefore have a unique largest maximizing subspace, by taking sums. This subspace would be invariant under all ternary character modulations by uniformity, and under all XOR translations because translations preserve Boolean degree and conjugate modulations to modulations up to scalar. Character orthogonality gives every coordinate projector in the span of the modulations. An invariant subspace must therefore be coordinate, and translation invariance makes any nonzero one the whole space. This contradicts a positive maximum.

Use zero weights on bad blocks. Apply the averaging fact to the chosen extension. In the multilinear expansion of its modulated row, the expected maximum of the sum of the good block costs over monomials present is at least the sum of their means. For a uniform subset $S$ the probability that $`V(m,|S|)/2^m\le u`$ is at most $u$ for $`0\le u\le1`$, by taking the largest included layer. Integrating the logarithmic tail gives $`\bar c\ge m-\log_2 e`$. Thus the expectation is at least $`k-ab-l\log_2 e`$.

## From a monomial to a dimension

For each frequency take an inclusion-maximal monomial among those attaining maximum cost. No strict superset occurs by monotonicity. Write $`d_i`$ for its degrees on the blocks of sizes $`m_i`$. Its orbit span contains a monomial of degrees $`d_i'=d_i-[d_i=m_i]`$. In a full block first difference in one selected variable by translation, removing it and killing all terms missing it. For every remaining selected variable $p$ in a block fix one unused variable $j$ there. Apply the difference of the shear $`y_p\mapsto y_p+y_j`$ and the identity, then the difference for the reverse shear. This kills a monomial missing $p$ and otherwise retains it with $j$ removed if present, by multilinearization in characteristic two. Such operations stay inside the span. Only supersets of the originally selected monomial can survive, hence just that monomial with the stated removals.

Permutations and further differences in each block therefore supply all monomials of degrees at most $`d_i'`$ in those blocks. Their number is $`\prod_i V(m_i,d_i')`$. Relative to the maximum cost the logarithmic loss is at most one per block since $`2^m-1\ge2^{m-1}`$. This proves (24). The averaging, the orbit calculation and the application of (13) are hand proofs. No small upper bound on the cost of taking these spans is available here.
