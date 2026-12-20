# Independent check of learning through balanced interval splits

CHECK · `j20-check-balanced` · 20 December 2026 · start `27f9f96cb`

**Confirmed** [RANK](j20-rank-balanced.md) at `ae5383f6f`. For fixed integer $`C\ge2`$, assume upper joint-to-product ratio $C$ at every full prefix cut and lower ratio $`1/C`$ on the positive support of the prescribed splits in every balanced suffix tree. Ordinary full cut rank at most $r$ suffices to learn an evaluable reverse sampler in polynomial bit work and samples in $`N,q,r,1/\varepsilon,\log(1/\beta)`$ and input lengths. Nonnegative rank at most $r$ additionally gives rational forward instruments with all persistent memory, work and samples polynomial in the same parameters with $r$ replaced by $`2^r`$. Both statements concern whole-word TV $`\varepsilon`$ and failure probability $`\beta`$.

I knew the title and ticket and had reviewed [fixed-depth joining](j20-check-join.md) at `0d5ea9017` over `f8df9aeaa` and [reverse compilation](../information-dec20/i20-check-reverse.md) at `cf212a380`. I froze null pairs, normalization bias, dependence through inherited tests, repeated polynomial losses and the deployment cost. My tests use a projection in the right argument of the **joint** function, a weighted normalization bound and an exact merge with tied modes.

## Projection before division

Use the parent's notation for $`A=(i,k],B=(k,j]`$ and tail $Y$. Keep actual full-prefix spaces with their true weights throughout. Positive prefix row scaling preserves rank and conditional suffix columns span a space of dimension at most $r$ containing the constant. Extending a prefix by a prescribed segment and multiplying by its conditional mass carries each such column to the corresponding longer suffix column at the earlier cut. Null extensions contribute zero.

Write $`T_a=D_a/\mu_A(a)`$ on positive marginal letters and define $`\mathcal T h=(T_a h)_a`$. One likelihood ratio factor is bounded by $C$ by marginalizing the full cut, the other integrates against the actual prefix and segment law. Hence $`\|\mathcal T\|\le\sqrt C`$ between the indicated weighted spaces. This holds columnwise with the same bound for matrix functions. Conditional integration of the terminal tests maps their moment bound $`2I`$ to vector norm at most $`\sqrt{2C}`$ by duality against a unit vector and conditional likelihood second moment. Thus the population block matrices have Frobenius norm at most $`C^2`$.

Freeze the learned right child. Regard the retained rows of $`\Phi`$ as vectors in the Hilbert space of row functions of $b$ under $`\mu_B`$, and write $S$ for synthesis from coefficients. Then $`S^*S`$ differs from identity by at most $`M^{-55}`$ since the covariance error at most $`M^{-80}`$ is amplified by at most $`4M^{22}`$ before relative rounding. Write $P$ for the orthogonal projector onto the retained span. On that span $`SS^*`$ differs from identity by at most the same tolerance, and vanishes on its complement. The dropped part of the learned matrix has norm at most $`\sqrt{r(M^{-22}+M^{-80})}`$ in weighted Frobenius norm. This includes the empty span. Hence

```math
\|(I-P)H_B\|\le e_B+\sqrt{r(M^{-22}+M^{-80})},\qquad \|(P-SS^*)H_B\|\le C^2 M^{-55}.
```

For the joint matrix $`J=\mathcal T H_B`$ under the product marginals, both right operations commute with $`\mathcal T`$. Therefore

```math
\|J-SS^*J\|\le\sqrt C\,(e_B+M^{-9}).
```

This step does not compare singular vectors learned in different calls. The gap at the retention threshold may be zero. The coefficient array $`S^*J`$ is exactly $`\mathcal T`$ applied to the conditional expectation of $`\Phi(B)g(Y)`$ given the **entire** prefix at $k$, by cancellation of the right marginal in $`H_B`$. Its coefficient index is the observed list index.

Under independent marginals the second moment matrix of this test is bounded by $`2S^*S\preceq4I`$. Restoring the joint law costs a factor $C$ by the full cut at $j$. Whole-vector deletion above norm $`M^{20}`$ decreases this bound. With scaling $`1/\alpha=1/(4C)`$ and constant adjoining, the new moment operator is bounded by $`1+4C/\alpha^2\le2`$ by the triangle inequality in scalar mean square. Before scaling, the change in each prefix's conditional mean has norm at most $`4C^2r/M^{20}`$ by domination at $k$. Synthesizing from the left child and using $`\|S\|\le\sqrt2`$ thus costs at most

```math
\|\widehat J-J\|\le \sqrt C(e_B+M^{-9})+\sqrt2\left(\alpha e_A+\sqrt C\,4C^2r/M^{20}\right).
```

## Product holes and normalization

The ratio $z$ is the constant-prefix component of the first column of $J$. On true positive pairs clip the computed ratio to $`w\in[1/C,C]`$. Since the returned constant has error $`M^{-80}`$ and $`\|\widehat J\|_{\rm F}\le2\alpha C^2 M^{14}`$, we have $`|z-w|\le\|\widehat J-J\|_{\rm F}+M^{-60}`$. The true conditional matrix $H$ satisfies $`J=zH`$ there. For the projection $D$ of $`\widehat J/w`$ onto the ball of radius $`R=C^2`$, the triangle inequality gives

```math
z\|D-H\|\le w\|D-H\|+2R|z-w|\le\|\widehat J-J\|+3R|z-w|.
```

A sharper radial check gives coefficient $R$ in place of $`3R`$. Indeed compare with the projection of $`\widehat J/z`$. Along their common ray put $`l=\|\widehat J\|`$. After multiplication by $z$ the two lengths differ by $`|\min(zR,zl/w)-\min(zR,l)|\le R|z-w|`$ by splitting at $`l=wR,zR`$. The zero vector case is immediate.

Square the weaker inequality and divide by $`z\ge1/C`$. Integration against the product then bounds joint root mean square error by $`\sqrt C`$ times the right side in product root mean square. Cells with $`z=0`$ have no joint charge, even when the fitted ratio there is positive. A null marginal removes the whole product row or column. The positive clipping floor and radial cap still supply bounded values on all possible test inputs. Adding $`M^{-40}`$ for rounding fits (3) with $`A_0=10^5C^{10}`$. No factor depending on rank multiplies either child error.

## Frozen measurements and accumulated costs

The inherited test is fixed from already completed right subtrees before collecting a leaf batch. A Gram entry uses a bounded indicator times one test on the original and another on its single independent continuation from the same realized full prefix. The cut is predetermined. Empty-prefix independence can use two originals. A split covariance or final vector mean needs only fresh originals. There is no requirement to request a continuation on a truncated history. Compare the different access in [Liu and Moitra v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3).

Ignored leaf mass is at most $`2qM^{-30}`$. Its root mean square cost is at most $`C^2\sqrt{2qM^{-30}}`$. On retained entries a marginal error $`M^{-150}`$ multiplies the true normalized matrix and a column error $`M^{-120}`$ enters additively before division by at least $`M^{-30}`$. The leaf Gram has at most $`M^4`$ rows. With the specified entry and rotation errors, positive rank truncation costs less than $`M^{-790}`$ in Frobenius norm by comparison with the true Gram. The [square-root alignment bound](j20-check-regression.md#adaptive-costs-and-compilation) and root rounding suffice even at exact ties and include the constant in the same orientation. These estimates give the required $`M^{-8}`$ leaf budget.

At most $`2N^2`$ nodes with polynomial-size Gram and moment arrays fit the stated $`M^{20}`$ scalar budget. Products of clipped tests are below $`M^{42}`$. Conditional Hoeffding with the stated batch gives tail at most $`2\exp(-M^{16}\log(8M^{20}/\beta))`$ even reserving half the entry tolerance for rounding. Union bound over the first failed estimate suffices. Every stored leaf is a table. Inherited tests evaluate earlier right subtrees on disjoint intervals and multiply rational matrices with additive common denominator lengths along each path. Parent evaluation visits both children once, followed by division, projection and dyadic rounding. Squared norm comparisons require no algebraic oracle. Thus the huge polynomial batch does not recur as an exponentiation at each depth. Summing the errors over nodes with depth at most $`\lceil\log_2 N\rceil`$ costs at most $`2NA_0^{1+\lceil\log_2N\rceil}M^{-8}\le M^{-6}`$ for the chosen $M$ at fixed $C$.

The full suffix call with terminal one represents the posterior density on prefixes. Integrating over the partition by preceding letter converts its projection error to expected absolute row sum error by Cauchy–Schwarz. Its coefficient for each cell is the unconditional mean of the cell indicator times the learned right tests. Empirical error contributes at most $`M^{-10}`$ with the frozen estimates. The last letter needs a frequency table. Positive-part normalization costs at most twice the row error even for an all-nonpositive estimate. Sequential coupling under true suffix marginals gives TV below $`M^{-4}`$. Dyadic rounding doubles that upper bound. The reverse sampler is evaluable on every suffix including defaults.

For paid forward generation use $`D=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$ in [the reverse transfer](../information-dec20/i20-check-reverse.md). Under **nonnegative** rank the total squared tails are at most $`\varepsilon^2/1024`$, and the squared root distance at most $`4M^{-4}`$. Width $`\lceil64ND/\varepsilon^2\rceil`$, tolerance $`\varepsilon/2`$ and the remaining half failure budget suffice. Prefix resampling in compilation uses the fitted law. Deployment uses rational instruments with no retained training tests or extra classical registers.

## Adverse control

[Exact Python](j20-check-balanced.py) uses the word $`(x,x,y,t,y,z,0,z)`$ for independent fair bits $`x,y,z`$ and an independent tag $t$ of probability $`10^{-70}`$. Every split ratio is zero, one or two. At the middle merge with one letter outside each end and terminal tests one and the final sign, the right Gram is twice identity. A rotated orthonormal family reconstructs the exact joint matrix by the left test on all 32 product pairs, including 16 unsupported ones. A deterministic letter creates null child states. This tests the merge interface with allowed inherited moments. An additional 625 comparisons check the radial bound. [Lean](j20-check-balanced.lean) verifies weighted stability with coefficient $`3R`$ at trust zero with standard axioms. Parent Python and Lean replayed. Operator estimates, concentration and total costs are hand proofs. No necessity or priority claim.
