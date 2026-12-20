# When cross edges leave the rate unchanged

MIX · i20-mix · [Rate formula and posterior converse](i20-mix.md) · [Single-law optimum](../../branches/optimal-pairwise-moment-on-triple-products.md). Handwritten proofs. These results apply to the fixed global cost on independent positive parity triples with visible pairwise components. Write $`R_1`$ for (1) with one triple per group. Every model below includes all block products and has limiting rate exactly $`R_1`$.

## Eliminating a triple through at most two exterior bits

Permit any component admitting an order in which summing out each triple leaves a pairwise law on all remaining sites. Different components can use different orders. In particular this holds when at each removal the triple's current neighbors outside it occupy at most two individual bits. Summation produces a positive function on those neighbors, so it may add a pair between them. Include these added edges in the next test.

For a proposal component $q$ and any posterior law $u$ of the visible word, use the chain rules in reverse removal order. They express $`H(u)`$ and $`D(u\Vert q)`$ as sums of conditional entropies and divergences averaged under $u$. Every comparison conditional of $q$ is a pairwise law on one triple, since it conditions a remaining pairwise marginal on all other bits. The conditional means also sum to $`\mathbb E_u S`$ after averaging. These are exactly feasible terms for $`G_1`$. Hence the same posterior converse applies. This includes connected graphs of unbounded size. For example, order a path of triples from one end, with arbitrary couplings into two bits of the next triple.

For two triples a potential strict saving therefore requires every bit of each triple to meet the other one, and both three-bit marginals to have nonzero alternating log odds. These tests are necessary for a component to escape this reduction. The first test alone would admit a perfect matching. To see the second can fail even for that matching, a globally spin-flip symmetric component has symmetric marginals on three spins and both cubic log coefficients vanish.

One may also first fix a component-dependent set of $`o(n)`$ exceptional triples, uniformly over labels. Split each component into at most $`8^{o(n)}`$ parts by their values. Pinned triples contribute point masses in the closure. If each remainder passes the test, the same rate follows, since the added log count is sublinear.

## Dense interactions with controlled spectrum

Use signs $`x\in\{-1,1\}^{3n}`$. Permit arbitrary within-triple scores $`f_i`$ of degree at most two and log weights

```math
 f(x)=\sum_i f_i(x_i)+x^\mathsf{T} A x,
 \qquad A=A^\mathsf{T}=A_+-A_- .
```

The positive and negative parts are positive semidefinite. One may choose any within-triple blocks of $A$ and absorb the balancing terms in $`f_i`$. Suppose uniformly over components

```math
 \mathrm{tr}(A_-)+\log\det(I+A_+)=o(n). \qquad (2)
```

This includes sublinear nuclear norm, in particular $`\|A\|_{\rm F}=o(\sqrt n)`$, by Cauchy–Schwarz on eigenvalues. It also includes a fixed number of positive rank-one interactions of polynomial strength, even if their norms grow faster than $n$. No boundedness of the $`f_i`$ is required.

**Compressing the positive directions.** For a fixed small $`\epsilon>0`$ retain eigenvalues $`\lambda>\epsilon`$ of $`A_+`$ and use the coordinates in these directions scaled by $`\sqrt\lambda`$. Their number $d$ is $`o(n)`$ by (2). Sign vectors map inside an ellipsoid with semiaxes $`\sqrt{3n\lambda}`$. Cover it by radius $`\sqrt{\epsilon n}`$ balls. A maximal separated set at that radius works. Balls of half the radius around the centers have disjoint interiors and fit in the ellipsoid with semiaxes twice the original axes plus the full radius. This follows by the triangle inequality after coordinate scaling. Comparing volumes gives at most

```math
 \prod_{\lambda>\epsilon}(2+4\sqrt{3\lambda/\epsilon})
```

balls, whose log is $`o(n)`$ for fixed $`\epsilon`$ by (2). Use one bin for the empty product. Assign each word to a covering center $Z$. A diagonal choice $`\epsilon\downarrow0`$ sufficiently slowly gives $`\log|\mathrm{range}(Z)|=o(n)`$ uniformly. Under any law $`u_z`$ supported in one bin, the trace of the covariance on retained scaled coordinates is at most $`\epsilon n`$ by comparison with the center. The other positive directions contribute at most $`3\epsilon n`$. Thus

```math
 \mathrm{tr}(A\,\mathrm{Cov}_{u_z}X)\le4\epsilon n .
```

**Comparing log normalizers.** For each triple marginal $`u_i`$ of $`u_z`$, let $`v_i`$ maximize entropy with the same unary and pair means. It lies in the pairwise closure and $`D(u_i\Vert v_i)=H(v_i)-H(u_i)`$. Indeed the moment vector lies in the relative interior of a minimal face of the polytope of moment vectors. Every representing law is supported on its preimage. A full-support law on that preimage exists by mixing a small uniform mass there into a representation of a nearby moment vector in the face. Entropy maximization then has a positive optimizer there by the infinite inward derivative at zero. Lagrange multipliers on the support give a log weight linear in the statistics plus a constant. Adding a growing multiple of a linear functional exposing the face realizes the optimizer as a limit and gives the divergence identity.

Take $`v=\bigotimes_i v_i`$. This law has the same mean vector as $`u_z`$ and covariance bounded above by $3I$ because the blocks are independent with trace at most three. Consequently

```math
 \mathbb E_{u_z}f-\mathbb E_v f
 \le 4\epsilon n+3\mathrm{tr}(A_-)=o(n).
```

The internal scores cancel exactly. Since $`\log\sum_x e^{f(x)}\ge H(v)+\mathbb E_v f`$, the normalized component $q$ satisfies

```math
 D(u_z\Vert q)\ge\sum_i D(u_i\Vert v_i)-o(n)
```

by subadditivity. For the original posterior $u$ given a component, splitting by its deterministic bin costs $`H_u(Z)=o(n)`$ in entropy and adds exactly that much to the average divergence to $q$. Thus the triple terms averaged over bins have summed entropy at least $`H(u)-o(n)`$ and divergence at most $`D(u\Vert q)+o(n)`$, preserving the mean count. Apply the slice converse and upper semicontinuity of $`G_1`$. This proves the rate equality under (2).

The exceptional-triple splitting also works here because conditioning only changes fields and restricts the matrix. Alternatively one can require (2) directly on each conditional remainder. Neither proof treats arbitrary sequences of extensive interactions, for instance a disjoint union of fully coupled six-bit groups with generic fixed coefficients. [The bounded-group formula](i20-mix.md) allows testing those directly.

## Verification of the packet bound used in the benchmark

[ParityPacket](i20-mix.lean) checks the second-moment bound for a bounded group count, sums the resulting variance estimates using the packet mean and proves the Gaussian expression is below two for ratios from one to seven. It assumes addition of independent variances and the group mean and second moment inputs. The construction, limiting integral and both cross-edge arguments remain handwritten. Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound` for each declaration. Replay with prebuilt dependencies in a pinned Mathlib environment using `lake env lean --trust=0 -DwarningAsError=true` and the absolute file path.
