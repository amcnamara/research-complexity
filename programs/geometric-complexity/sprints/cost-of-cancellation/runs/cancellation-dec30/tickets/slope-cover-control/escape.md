# A common price after the whole list

Use the [matching image](construction.md), including its notation. Fix $`0\lt\lambda\le1`$. Let $k$ be the largest even integer at most $`\lambda D-8D/\log_2 D`$, positive and at most $2L$ for sufficiently large $D$. Put

```math
R=bk/2=(\lambda-o(1))D\log_2 D .
```

Let the adversary see any finite exact scalar graph for the support. It can give **one list** of at most $`\exp(D/\log_2 D)`$ arbitrary real linear subspaces of the slope space, each of dimension at most $`(1-\lambda)D`$. The graph and list can depend on $D$. We will choose **one nonzero price**. At least $R$ distinct physical maxima will tie there. Each has the same nonzero slot-difference slope on two open cells incident to the price, one on either strict side, outside every listed space. One cell can be common to the $R$ comparisons, with a possibly different opposite cell for each.

The price exposes a face with $`2^R`$ vertices. At least $R$ maxima are needed even after arbitrary redesign of its full directional derivative. [Minimum graphs](labels.md) have a stronger guarantee, with the labels fixed before seeing the list.

## Selecting a whole space of slopes

Choose independently and uniformly one of the $q$ intervals in each coordinate of the front. On this product of open intervals at $z=1$, let $`s_i`$ be the slope of $`F_i`$ in $`x_i`$. Let $A$ be the span in price-dual space of the gradients of the first $k$ mixed coordinates, including their $z$ entries. With $`B_k`$ the first $k$ columns, the projection of these gradient columns onto the first $m$ entries is

```math
\mathop{\mathrm{diag}}(s) B_k.
```

It has rank $k$. Fix a listed space $V$ and project it onto the same entries. The projected space has codimension $`r\ge\lambda D-1`$. Apply a rank $r$ quotient map with that space as kernel. By row operations choose $r$ pivot columns equal to the identity. Condition on all slopes off those pivots. The quotient of the gradient matrix now has form

```math
C+\mathop{\mathrm{diag}}(y) M, \qquad (1)
```

where $M$ consists of the pivot rows of $`B_k`$ in order, $C$ is fixed and $y$ contains the remaining $r$ independent slopes. Each has $q$ distinct equiprobable values. Full column rank implies $`A\cap V=\{0\}`$.

**Grid bound.** For any $C$ and any $M$ whose every $k$ rows are independent, the probability of rank below $k$ in (1) is at most

```math
q^{-r}\sum_{j=0}^{k-1}\binom rj(q-1)^j. \qquad (2)
```

Here is the [classical footprint bound](https://arxiv.org/pdf/1707.01354#page=6) in this application. On the bad grid points every $k$-row minor vanishes. Its leading term by total degree is a nonzero constant times the product of those $k$ row variables. All other monomials are products on proper subsets of those rows. On the full grid, monomials of individual degrees below $q$ span all functions by Lagrange interpolation, hence their restrictions span all functions on the bad set. For any such monomial involving at least $k$ variables, reduce one product of $k$ distinct variables by that minor. Individual degrees do not increase and total degree drops. This leaves a spanning set of at most the numerator of (2) monomials, by choosing the support and then its positive exponents. The dimension being spanned is the number of bad points. This proves (2). It is sharp for general offsets, by taking $`C=-\mathop{\mathrm{diag}}(y^0)M`$ at a fixed grid point $`y^0`$. We only need the upper bound for the actual quotient.

With $`a=r-k+1\ge 8D/\log_2 D`$, (2) is the probability of at least $a$ misses in $r$ trials of miss probability $`1/q`$. It is bounded by

```math
\binom ra q^{-a}\le\left(\frac{er}{a q}\right)^a
\le(e/8)^a .
```

Here $`q\ge\log_2 D`$. The bound holds for every conditioning. Even summed over the entire list it is less than one since $`8\ln(8/e)\gt1`$. Fix the resulting **single** choice of all front intervals. Randomness certifies existence only. No sampling, subspace list or choice of price enters the graph.

## The exposed face

Set $z=1$. As in the construction, prescribe the first $`k/2`$ pairs to be zero and the remaining pairs to expose strict vertices. Scale into the open intervals and invert. In the displayed graph exactly the $R$ polygon comparisons of the selected blocks tie. The front and all other comparisons are strict. The $`2^R`$ exposed vertices comprise a translate of an injective linear image of the vertex set of a product of $`k/2`$ polygons. Indeed the front is locally linear, so the exposed gradients are a common vector plus the chosen vertex coefficients times the first $k$ mixed gradients. Those gradients have rank $k$ and each polygon spans a plane. Thus the exposed face $E$ satisfies

```math
\mathop{\mathrm{span}}(E-E)=A,\qquad A\cap V=\{0\}\quad\text{for every listed }V.
```

The same winners persist on a nonempty relatively open cone in $`A^\perp`$ by strictness for all other vertices. This gives a choice of prices **before** looking at any extra degeneracies of an alternative graph.

## Arbitrary exact graphs, including redundant comparisons

Fix any finite signed graph with the correct output on all real prices. In the cone just described choose $`u\ne0`$ avoiding the zero hyperplanes of all formal affine slot differences unless the hyperplane contains $`A^\perp`$. There are finitely many after freezing earlier bits. An identically zero form imposes no condition. This choice works simultaneously for any fixed finite collection of graphs.

Consider any comparison tied at $u$ and an incident full-dimensional earlier cell with strict sign on an open part. Its slot difference there is affine and vanishes at $u$ by continuity. Its slope is nonzero. By the generic choice its zero hyperplane contains $`A^\perp`$, hence the slope belongs to $A$ and escapes the entire list. This also handles graphs with biases.

To count such labels, take one nearby full-dimensional execution for each vertex of $E$, uniquely exposing that vertex and incident to $u$. For instance move a small distance from $u$ along a direction strictly exposing the vertex, generic for the finite affine arrangement. Resolve identically equal slots consistently to the zero bit. The $`2^R`$ resulting bit strings are distinct because a frozen output is one affine form on its open cell. In topological order build the binary tree of these strings, suppressing every nonbranching node. Some path has at least $R$ branchings. Each is a **different physical label** on that one path. A witness on the other branch agrees in all earlier bits. Consequently the earlier slot form is identical for these two witnesses, and neither sign can come from an open equality, which would make the form identical to zero for both. Opposite strict signs on cells incident to $u$ imply a tie there. The preceding paragraph gives the same escaping slope on both cells. This count compares distinct scalar outputs. In a redundant graph it does not assign the entire output change to the first differing comparison.

Finally, the one-sided directional derivative at $u$ as a function of all directions is exactly $`h_E`$, by maximizing the tied vertex forms. In the graph, strict comparisons become wires and tied ones compare the slot derivatives. Any comparison weakly one-sided everywhere in direction space can be replaced by a winning slot, preserving the function even on ties. The vertex count forces at least $R$ remaining maxima under **any** further exact simplification, deletion or replacement. In a simplification by winning slots each two-sided remaining label has both strict signs realized near $u$ in the original graph, by moving a small distance in the respective directions. Those nonzero slopes escape by the same genericity. A newly designed derivative graph has its own labels. The size bound alone does not identify them with original ones.

In the constructed graph retaining just the selected comparisons suffices for this derivative. Its minimum is exactly $R$.
