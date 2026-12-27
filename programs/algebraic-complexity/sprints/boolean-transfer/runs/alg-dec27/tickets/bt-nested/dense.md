# A dense bottom sum defeats simultaneous rank compression

**Scope.** The common restriction in [equation (6)](nested.md#common-restriction-lemma) concerns products of sums of explicit monomials. If each such monomial can instead be a product of arbitrary **strictly positive** unary forms, then no polynomial bound of this kind holds, even for the merged sum. We give an explicit family for the simultaneous test and an existence argument for the merged test. This is a limitation of the rank conversion. The example is a cheap intermediate gate, with no assertion that it equals a whole shifted DNF output.

Take $D$ live bits in a pool of $Q$ positions, $`2D^2\le Q\lt4D^2`$ and $`D\ge2`$. For each partition $\pi$ of the positions into blocks $B$, use the product

```math
P_\pi(z)=
\prod_{B\in\pi}
\frac{1+\prod_{i\in B}(1+\tau z_i)}{2},
\qquad z_i\in\{-1,1\},\qquad \tau=Q^{-2}.
\qquad (14)
```

The constant one on a block is a product of all-ones unary forms. Each unary table is a positive linear form on the two formal variables of its bit. Thus (14) is $`\Pi\Sigma\Pi\Sigma`$ with at most $`4Q`$ variable leaves for weighted sums. Nonnegative scalar leaves can also be put at existing products. No selector is read. An extra product of all-ones unaries handles address bits if full formal scope is required. A pin of **any** unused bits or a uniform average of any others leaves both summands of every factor nonzero.

## Many isolated pairs under every live set

Use the following polynomial collection of partitions. Choose the first prime $p$ with $`Q\le p\le2Q`$ by trial division, using Bertrand's postulate. Identify positions with the first $Q$ residues. For all $`p^3`$ triples of coefficients evaluate the quadratic $`a x^2+b x+c`$ modulo $p$, then take the ordinary remainder of its canonical value modulo $`q=4D`$. Group locations by that remainder.

Fix **any** set of $D$ live positions before choosing a uniform triple. The polynomial values at any three distinct positions are independent uniform residues by interpolation. The bin probabilities $`p_j`$ are therefore the same for every position, with independence on triples and $`\max_j p_j\le1/q+1/p\le2/q`$. Each pair collides with probability $`s=\sum_j p_j^2\ge1/q`$. Each triple collides with probability $`\sum_j p_j^3\le2s/q`$. The expected number of bins containing exactly two live positions is at least

```math
\binom D2 s\left(1-\frac{2(D-2)}q\right)\ge\frac{D-1}{16}.
```

Indeed, for each pair subtract all events that one more live position joins it. Thus some partition has at least $`k=\lceil(D-1)/16\rceil`$ isolated live pairs. The same collection works for every choice of the live set. In particular a choice of outer addresses cannot avoid it.

## The rank persists under every pin

For that partition, take $k$ such pairs and fix all other live positions to zero bits. Split the two signs of each pair across the two matrix axes. Its block is a positive scalar times a matrix with entries $`1+d(1+\tau z_i)(1+\tau z_j)`$ for some $`d\gt0`$ depending on the other pins. The determinant before the scalar is $`4d\tau^2`$. All other blocks give a positive scalar. The Kronecker product therefore has rank $`2^k`$ over the reals. Any sum of unary products on the original live set would restrict to a sum of rank-one matrices, so needs at least $`2^k`$ terms. This disproves the simultaneous claim even with arbitrary pins selected after looking at all products.

There is also one **weighted sum** of these $`p^3`$ products for which every such restriction needs at least $`2^k`$ unary products. For each live set and each outside pin or uniform average, choose the matrix just described using one witnessing partition. Its determinant for the sum is a polynomial of degree at most $`2^k`$ in the scalar weights, nonzero by specializing to that single witness. Take the product of these determinant polynomials over at most $`4^Q`$ choices, since a position can be live, fixed either way, or averaged. The product is nonzero and has degree at most $`4^Q2^k`$. It cannot vanish everywhere on the grid $`\{1,\ldots,1+4^Q2^k\}`$ in each variable, by successive univariate interpolation. Normalize a successful vector of weights to sum to one. This uses positive rationals of polynomial bit length and polynomial formula size, with a sum at the root. The choice of simultaneous weights here is existential. The collection for the separate products is explicit.

## Why this does not settle another depth

The example can have tiny **charge** even with large rank. Expanding the products in (14) averages unary products of maximum at most $`(1+\tau)^Q\le e^{1/Q}`$. The same bound holds after the pins, after averaging and under a convex mixture of the products. In particular the obstruction cannot refute a charge argument by counting rank alone.

A second issue affects [the direct proof](direct.md#sampling-a-term-in-each-medium-factor). A block in (14) can have arbitrarily large width relative to the logarithm of the formula size, even with mean one and log maximum close to zero. For example the constant quadratic puts all positions in one block. Thus the inference from small log density to width at most $`3u`$ uses explicit sparsity. The bound on the mass of individual bit biases still holds. A continuation would have to control the **joint** marginal of many hits to a dense block, or avoid decomposing that block on the selected positions.
