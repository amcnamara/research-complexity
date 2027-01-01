# A polynomial redesign can require exponential degree in the pinned values

SQUARE · [transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

Here the **same** strictly positive Boolean product has the following properties, with $`k=2^q`$ factors, $`q\ge2`$ and $`m\ge2`$ bits per integer.

* An explicit interleaved solution has polynomial total cost. Pinning all but any one factor yields output span exactly $`q+1`$. The product of those dimensions is $`(q+1)^k`$.
* Every exact redesign of individual degree **below** $`2^{m-1}`$ in these integers supports simultaneous norm composition in $`q+1`$ dimensions on **every** factor, even after every common linear readout preserving the observed lengths. This includes multilinear regrouping of pinned vectors. A local statement below also covers unrestricted computations on the remaining factors.
* An exact redesign using the original bits prevents simultaneous dimension three on any two original factors after **any** such map. Its total cost is polynomial, even on the supplied tree. With a generic parameter, a single signed scalar square root requires exponential cost on every tree.

Taking $`m=k`$ makes the degree obstruction superpolynomial in all supplied sizes. It is an obstruction to a particular use of the supplied amplitudes. A circuit allowed to use their internal Boolean inputs can pay very little to escape it.

## Source and supplied vector

On one factor let $`u_1,\ldots,u_q`$ each range over $`1,\ldots,2^m`$ by adding one to a disjoint $m$-bit integer. Use $`H=2^{m+1}`$, $`0\lt\delta\le1/k`$ and

```math
 U=\sum_{j=1}^q H^{-2j}u_j^2,\qquad f_i=1+\delta U,
 \qquad f=\prod_{i=1}^k f_i .
 \qquad (1)
```

The $k$ copies have disjoint words. The notation $U$ denotes a different local function on each copy. Expanding bits and using idempotence gives a positive combination of $`O(qm^2)`$ squarefree monomials of degree at most two. Padding with ones makes this a polynomial-size smooth monotone source on a tree grouping the factors. Also $`0\lt U\lt1`$, since $`\sum_j 2^{2m}H^{-2j}\lt1`$. The values are all distinct within a factor since the positive integer squares are digits in base $`H^2`$.

Every proper split within a factor separates two bits from different integers. Otherwise every bit lies on the same side as every bit from each other integer. Pin all other bits. The two-by-two table is a constant plus a strictly increasing term in each bit, so its determinant is the negative product of the increments. Thus each $`f_i`$ is multiplicatively indecomposable, and these are the original factors, even if the analyst seeks a different product partition.

Use the local vector

```math
 a_i=(1,\sqrt\delta H^{-1}u_1,\ldots,\sqrt\delta H^{-q}u_q).
```

With the real matrices from [the register construction](reserve.md#circuit-and-obstruction) of order $`D=2^{1+\lfloor q/2\rfloor}`$, supply one vector $`T(a_k)\cdots T(a_1)e_1`$. Its squared length is exactly $f$. Pin every site but one arbitrarily. The state entering that site is nonzero and all later operations are scaled orthogonal. Varying the $`q+1`$ formal coordinates there is a scaled isometry, and the observed affine grid spans their whole space. Hence pinning always gives rank $`q+1`$, and its coordinates linearly recover the local features. The same holds after rescaling by a fixed exterior length.

To make the tree interleaved, pair successive factors, alternating bits of the two factors in each pair's leaf order on a chain. Put the pair subtrees on an outer chain. Build each two-step transition entry directly as a sum of products on the pair's bits. There are at most $`(q+1)^2`$ signed choices of feature indices per entry, since their coefficient matrices are signed permutations. Each has $`O((m+1)^2)`$ unary products with constants and masks. With $`n=kqm`$, a loose amplitude bound is

```math
 A=O(kD^2(q+1)^2(m+1)^2(qm+1)+kD^2).
```

The second term pays the successive matrix-vector multiplications. Computing the first column initializes the chain. Separate explicit squares and final links cost $`O(D(A+1)^2)`$, polynomial in $n$. For $`m=k`$, even compressing each pinned list to its rank before tensoring would pay $`(q+1)^k`$ links and this exceeds every polynomial in $n$. Sharing cannot delete the independent outputs of that tensor product.

## What the pinned values force

Fix some factors to test, leaving $`p_i\ge1`$ integer coordinates free on tested factor $i$. Pin all other inputs. Suppose that, after optionally removing one common **local sign per factor** from the vector, each coordinate of a proposed redesign on this grid has a polynomial expression in the free integers, of degree less than $`2^{m-1}`$ **in each integer**. Coefficients may depend arbitrarily on the pinned data. This assumption also holds when using such a polynomial in any fixed collection of the supplied pinned amplitudes, provided the resulting individual degrees obey the bound. A linear output map cannot increase the degrees.

Assume only exact lengths **on the grid** after the map. Subtract the product of the prescribed local quadratic polynomials from the sum of squared output polynomials. The difference vanishes on the grid and has degree below $`2^m`$ in each integer. Univariate root counting in one axis at a time makes the identity formal. For each block of free integers, every output must have **total** degree at most one in that block. Otherwise, at the highest total block degree the sum of the squares of the leading homogeneous parts must be identically zero over the reals. Evaluating at all real tuples kills every such part, a contradiction.

Homogenize in each block with one new formal coordinate. This gives an actual multilinear composition of positive definite quadratic forms of dimensions $`p_i+1`$. The constant coefficient is strictly positive after any pins, and each free square has positive coefficient. This formal identity is accessible by linear combinations of the original word rows. The vectors consisting of one followed by the free integers span the full homogenized space, by taking a base word and its single increments. Choose linear right inverses on those words, restore any removed local signs by multiplying row coefficients by those signs, and change basis to Euclidean metrics. The scalar from the pinned inputs is harmless. Multilinearity gives the identity on the chosen synthetic spaces. Passing to postmap row quotients loses no dimensions because a nonzero test input cannot vanish against all the other nonzero test inputs.

For instance, if two factors have at least two coordinates each whose individual degrees in all outputs are below threshold jointly on a pinned grid, simultaneous dimension three follows. Thus a successful obstruction must break this low-degree property on every such grid. Arbitrary sign choices within the definition of the redesign remain allowed. The low-degree obstruction concerns the functions after any such choices, even allowing a common sign on each factor to be removed. It does not constrain arbitrary functions of raw bit gates.

## Two ordinary features suffice on the bits

Take $`R=D_0`$ in [the quadratic reserve formula](reserve.md#exact-threshold). On every original factor put

```math
 A=(1+\delta U/2)^2,\qquad B=(\delta U/2)^2,\qquad
 \gamma=(R-1)\delta^2/4 .
```

Then $`A-B=f_i`$, and

```math
 C=A-RB=(1-\gamma)+\delta U+\gamma(1-U^2).
 \qquad (2)
```

Here $`R\le k^2`$ so $`0\le\gamma\le1/4`$. The coefficient sum of the positive monomials for $U$ is its value at all ones, below one. Add the identically zero function with the remaining weight. The complement $`1-U^2`$ is the weighted average of the complements of the pair products. Each pair product is zero or a monomial of at most four bits, and its complement is a sum of disjoint indicators for the first failed bit. Each indicator is its own square. Thus (2) has $`M=O((qm^2+1)^2)`$ explicit weighted indicator squares, each a unary product on any local tree. This step uses the actual Boolean input. The short features $`1,U`$ are independent of the quadrature node. Equation (3) in [the proof](reserve.md#exact-threshold) gives at most $`2(1+k(r+\alpha)M)`$ outputs with total polynomial edge cost. Its two-kernel argument rules out **any two factors** of dimension at least three, even if the other inputs are arbitrary synthetic vectors.

### Preserving any supplied tree

In fact let $W$ bound the joint ranks on **any** tree supporting an exact vector for (1). A compiled solution of cost $S$ gives $`W=O((S+1)^2)`$ by copying roots as in [the square convention](https://github.com/amcnamara/research-complexity/blob/53fe687748feab72029df70c98ab5ecc5ab58c3d/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-scope/scope.md#edges-and-sharing) and expanding to the gates on the scope. Fix an edge. Let $`r_i`$ be the rank at its induced cut of the **scalar** $`f_i`$. The Kronecker product and pairwise expansion of the joint rows give

```math
 \prod_i r_i=\mathrm{rank}(f)\le W(W+1)/2 .
```

The rank here is across this edge. For each ordinary factor, take a single complex coordinate with real and imaginary parts given by the two square terms of $`L_i(u)`$. It is affine in $`f_i`$. It has complex rank at most $`r_i+1`$ if split and one otherwise. Each split has $`r_i\ge2`$, so $`r_i+1\le r_i^{\log_2 3}`$. The exceptional indicator has rank at most one. Complex multiplication across the factors now shows that **the same** real or imaginary output has ranks at all edges bounded by

```math
 V=2\big(W(W+1)/2\big)^{\log_2 3}.
```

This count uses commutativity of complex multiplication. It does not require the interleaved factors to sit inside separate subtrees. Use the [tree basis argument](https://github.com/amcnamara/research-complexity/blob/0314ffca1c88029f2c2bc79f733201fbd62f1ee6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-growing-bond/fourth.md#contract-each-split-in-orthonormal-coordinates) on each scalar. The subspace of functions generated by fixing its exterior at a node lies in the tensor product of the two child spaces, by expanding in bases on each child. Thus each node needs at most $`O(V^3)`$ edges. With $`J=1+k(r+\alpha)M`$ one pays $`O(Jn^2(V+1)^6)`$ for the self-products and sum even with separate copies. The joint width is at most $`2JV`$. The word table is unchanged by this realization, so the simultaneous obstruction is unchanged too.

### A hard scalar root is optional

The choices above include $`\delta=1/k`$. To additionally forbid cheap scalar roots, choose a positive transcendental $`\delta\le 1/k`$. On one factor all entries $`1+\delta U(x)`$ are distinct linear polynomials in the parameter, with distinct roots and rational coefficients. In any signed square-root minor, distinct permutations have distinct sets of entries. Each entry has its own simple zero, so the square classes are independent. Hence the products of square roots for the permutations are linearly independent over the rational function field. Equivalently, continuation around that zero flips just that root, and averaging over the independent flips isolates each term. Thus the determinant is a nonzero algebraic function. Multiplying over the sign flips gives a nonzero polynomial over the rationals. It cannot vanish at a transcendental number. This is the mechanism of the [earlier all-minors tilt](https://github.com/amcnamara/research-complexity/blob/0669c5d9937e94db635d4e95c3d74c44fa842342/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/tilt.md).

Pinning other factors preserves a scalar square up to scaling on the induced tree. A binary tree on $`qm`$ leaves has a split with both sides of size at least $`qm/3`$, obtained by descending into the larger child until its size is at most $`2qm/3`$. The full-rank minor there costs at least $`2^{qm/3}`$ in rank. This is exponential in the factor size even though the vector redesign is polynomial. No scalar hardness claim at the rational sample parameter is needed.

## Checks

[Lean](Grid.lean) proves the one-axis polynomial test, the leading-coefficient implication for a sum of real squares, (2), the first-failure step and complex multiplication in real coordinates. The reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](grid.py) takes $`k=4,q=m=2,\delta=1/4`$. It checks a quaternion register on all 65,536 words, all 3,876 distinct multisets of factor inputs in the quadrature identity using [polynomial remainders](reserve.py), the local indicator expansion and 2,352 two-kernel cancellations. The full grid lifting, general coefficient comparison, tree compilation and scalar minor argument are by hand. Independent review and priority remain open.
