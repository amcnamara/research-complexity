# A genuine average defeats low-degree rational proofs of the whole loss

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author method bound on the [registered grid](../../../../MODEL.md). This concerns proofs of signs at a *single decoded input*. Coefficients and square bases can depend on that entire input. No rank bound across inputs, prescribed lift or restriction on real coefficients is needed.

**Claim.** For all sufficiently large $r$ there is a genuine nonzero input with the following property. On the Boolean cut words, consider any finite family of identities

```math
 (F+\xi_j)\sum_a p_{ja}^2=\sum_b s_{jb}^2,\qquad 0\le\xi_j\le 1/1024 .
 \qquad (1)
```

Require just one nonvanishing left multiplier at the empty word. At least one square base on the two sides has degree $`\Omega(r^{1/7})`$. The family uses at least $`\exp(\Omega(r^{1/7}))`$ distinct ordinary multilinear monomials in the square bases, even with no degree restriction. Sharing a monomial across all tests costs one. In particular this applies to positive denominators, coverage by denominators that can vanish separately, and certificates of infeasibility of $`F\le-\delta`$ of the form $`-1=\sigma_0+(-\delta-F)\sigma_1`$ with sums of squares and $`0\lt\delta\le1/1024`$. In the last case move the product across and absorb the constant in the right sum. The registered separation scale may be used. A constant shift alone would be unsound for tiny losses.

This is a restriction on explicit square certificates. A circuit for a high-degree polynomial may be small. The argument does not price a general circuit, a sum of separately certified losses, or arbitrary linear lifts.

## A one-block functional

Work on ordinary real functions of $m$ Boolean bits with unique multilinear representatives. Put $`J=\sum_i x_i`$ and

```math
 g(J)=(J-1)(J-2)/2,\qquad B=g(J)+1/8=(J-3/2)^2/2 .
```

For $`1+256t^2\le m`$ and $`t\ge1`$ there exists a normalized linear functional $L$ strictly positive on squares of nonzero functions of degree at most $`t+1`$, with $`L(B)\lt3/25`$.

Here are the constants for this use of the [layer estimate](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/intervals.md#a-robust-degree-test) and [separation argument](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/responses.md#an-input-from-positive-semidefinite-rank), both at `60b6b17981fd40c7e2126f7d24a3fea628649d0e`. If $`g+1/200`$ were a sum of squares of bases of degree at most $`t+1`$, take the vector of bases and project it on its unit direction at zero. Its mean on layer $j$ is a polynomial $P(j)$ of degree at most $`t+1`$ since a monomial of degree $a$ averages to $`\binom ja/\binom ma`$. Then

```math
 P(0)=\sqrt{201/200},\qquad |P(j)|\le\sqrt{g(j)+1/200}.
```

Thus $`Q(j)=(P(j)-P(0))/j`$ is a polynomial of degree at most $t$, bounded by three at integers from one through $m$, with $`Q(2)-Q(1)\gt 0.39`$ by the bounds at one and two. Interpolate $`Q-Q(1)`$ at $`1+256i^2`$ for $`0\le i\le t`$. At two the coefficient for $`i\ge1`$ has absolute value at most

```math
 \frac{1}{256i^2}\prod_{1\le h\le t,\ h\ne i}\frac{h^2}{|h^2-i^2|}
 =\frac{2(t!)^2}{256i^2(t-i)!(t+i)!}
 \le\frac{2}{256i^2}.
```

The zero-index value vanishes. The resulting bound on the absolute difference is $`6\cdot4/256`$, a contradiction. The cone of these sums of squares is closed. In a uniform orthonormal basis the trace of a positive semidefinite Gram matrix is the mean of the output, so converging outputs permit a converging subsequence of Gram matrices. Separate the outside point strictly from the cone, add a sufficiently small positive multiple of uniform expectation to the separating functional, then normalize at one. We get $`L(g)\lt-1/200`$ as claimed.

## The product retains a negative sign under every short square

Use $`q=65536m^2t`$ separate blocks, $`\Lambda=L^{\otimes q}`$ on all functions and $`G=q^{-1}\sum_i g(J_i)`$. Tensor products of one-block bases orthonormal under $`L(uv)`$ through degree $`t+1`$ give an orthonormal system under $`\Lambda(uv)`$. This proves square positivity on the whole span, including every function of degree at most $`t+1`$. Choose the one-block basis starting with one and increasing by degree. A polynomial $p$ of total degree at most $t$ uses tensors with at most $t$ nonconstant factors by expanding its monomials.

For block $i$ split $`p=u_i+v_i`$ into the terms constant there and the rest. Put $`Z=\Lambda(p^2)`$ and $`M_i=\Lambda(v_i^2)`$. Orthogonality gives

```math
 \sum_i M_i\le tZ,\qquad
 a_i=\Lambda(B_i u_i^2)=L(B)\Lambda(u_i^2)\le (3/25)Z .
```

Indeed each squared coefficient is counted once per nonconstant factor. Also $`d_i=\Lambda(B_i v_i^2)\le m^2 M_i`$. To see this, multiplication by each bit is a contraction on polynomials through degree $t$ into degree $`t+1`$, by the orthogonal splitting into the two literals. More directly $`\|(x_j-3/(2m))v_i\|\le\|v_i\|`$ by the same splitting. Sum over the block and square. This bound uses the tensor inner product, without treating $L$ as a probability.

Write $`c_i=\Lambda(B_i u_i v_i)`$. Positivity on the square of $`(J_i-3/2)(u_i-64v_i)`$ gives $`a_i-128c_i+4096d_i\ge0`$. Consequently

```math
 \Lambda(B_i p^2)=a_i+2c_i+d_i
 \le \frac{65}{64}a_i+65d_i
 \le \frac{39}{320}Z+65m^2 M_i .
```

For every nonzero such $p$ and $`\xi\le1/1024`$ it follows that

```math
 \Lambda((G+\xi)p^2)\le
 \left(\frac{39}{320}+\frac{65}{65536}+\frac{1}{1024}-\frac18\right)Z\lt0 .
 \qquad (2)
```

Even $`G+\xi`$ times a single nonzero sum of these squares cannot be a sum of squares of degree-$`(t+1)`$ bases. The negative value survives the whole multiplier, including cross-block dependence. Applying a one-block functional directly to the mixture without this estimate would only exclude ordinary squares.

## Realization and sparse bases

Take $`m=1+256t^2`$, choosing the largest $t$ with $`2mq\le r`$. Then $`t=\Theta(r^{1/7})`$. Use $q$ disjoint blocks of $`2m`$ labels and a disjoint common core of $`r-2m`$ labels. They fit on $`3r`$ labels. Give each block together with the core probability $`1/q`$. For the grid use the sum of the $q$ clique indicators, of mass $q$ and entries at most $`q\le r`$, well inside the fields. Any encoding of this integer array gives the same normalized $F$.

Fix all nonblock bits to zero, then independently keep a uniform $m$-subset of each block and set the other bits to zero. Every such restriction gives exactly $G$. The empty word survives. If all left bases had degree at most $t$ and all right bases degree at most $`t+1`$, (2) would contradict (1) for any test nonzero at the empty word. Moreover each ordinary multilinear monomial of degree greater than $t$ survives with probability at most $`2^{-(t+1)}`$ by sampling without replacement. If fewer than $`2^{t+1}`$ distinct such monomials occur, some restriction kills them all. This proves both claims. For a single high-degree multiplier the conclusion counts the **expanded** monomials in its square bases and those of its product, with no assumption of dense lists.

The same input is cheap with a different operation. Read off the core by singleton frequency one. The positive pair graph off the core consists of disjoint equal cliques apart from unused labels. Check these conditions and reconstruct the proposed pairs exactly. Then use the [pure identity](../../../../MODEL.md#an-alternative-to-reconstructing-the-law) separately on each block with its core and add the certified losses. This uses $q$ positive denominators, square bases of degree at most three and polynomial total bit work. Reconstructing and checking the array prevents any false acceptance by this branch. This explicitly separates multiplying the average from averaging the fractions.

## Verification boundary

[Localize.lean](Localize.lean) verifies the support double count, the one-block arithmetic and the strict aggregate estimate for arbitrary finite index sets and real readings satisfying the stated hypotheses. It assumes the tensor estimates, including the local square inequality, and does not formalize separation, grid realization or the sparse restriction. With the checkout's Lean 4.19.0 and adjacent Mathlib cache, all three printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. From the root run

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-rational
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Localize.lean")
```

The argument is an author derivation. For prior work compare [Lee, Prakash, de Wolf and Yuen, v2, Theorem 1.1](https://arxiv.org/pdf/1601.02311v2#page=3) on ordinary square approximation of twice the one-block function and [Blekherman, Gouveia and Pfeiffer, v1, Theorem 1.2](https://arxiv.org/pdf/1402.4199#page=3) on rational square lower bounds near the middle layer. The original [scalar price obstruction](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/multiplier.md) at the same checkout revision charges ordinary and nonnegative ranks, not degrees. Here the rational obstruction is for averages of individually easy endpoint quadratics. Priority and independent verification are open.
