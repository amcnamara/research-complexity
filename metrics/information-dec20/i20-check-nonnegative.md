# Independent cut fits through a discrete square-root approximation

**CHECK · i20-check-nonnegative · 20 December 2026.** I confirm (1) of [RANK](i20-rank-lifts-nonnegative.md) `98af541fc`, using the pure case of [SYNTH](i20-synth-realization.md#rounding-unrelated-spaces) `5ff16c718`. Before reading the proof I knew the title, [cut spacing](i20-rank-spacing.md) and the [canonical amplitude example](i20-check-amplitude.md). I flagged inconsistent fits, triangular projection constants, whole-word error and hidden control. Below a finite random count construction replaces the integral, a test supported on the singular tail checks its exponent, and conflicting fits attain additive squared projection loss.

Let $P$ be a probability law on $N$ ordered finite alphabets. Each proper nonempty prefix cut $t$ has an independently chosen probability table $`F_t`$ with nonnegative rank at most $`r_t`$ and whole-word TV error $`\alpha_t`$. For any integer $`D\ge1`$, I get a paid quantum generator of dimension at most $D$ with

```math
 \mathrm{TV}(P,Q)\le \sqrt{2\sum_t\alpha_t}+(D+1)^{-1/4}\left(\sum_t r_t(1+2^{r_t/2})^2\right)^{1/2}.
```

This implies the stated bound. In particular, logarithmic ranks and exact fits suffice for polynomial dimension at fixed positive error. Approximate fits pay the **sum** of errors under the root.

## Uniform multiplier via counts

Use the Schatten fourth norm. For a nested zero-one mask applied to a real rectangular matrix $A$, let $B$ be the result. For each unordered column pair choose the smaller support first, breaking ties arbitrarily. The corresponding Gram entry equals the entry of $`B^\top A`$ since the second column retains the full smaller support. Counting each chosen entry twice at most gives

```math
 \|B\|_4^4\le2\|B^\top A\|_F^2=2\langle BB^\top,AA^\top\rangle\le2\|B\|_4^2\|A\|_4^2.
```

Thus a mask in the convex hull costs at most $`\sqrt2`$ as an entrywise multiplier. This includes every mask with entries in the unit interval whose columns are jointly ordered in each row by one common permutation, by thresholding. Different multipliers may use different permutations.

For probability vectors $`f(u),g(v)`$ of length $r$ put $`S_{uv}=\langle f(u),g(v)\rangle`$ and $`X_{uv}=1-S_{uv}`$. For each row draw $k$ independent labels according to $`f(u)`$. Write $`N_i(u)`$ for their counts. For every integer $`k\ge0`$,

```math
 X_{uv}^k=\mathbb E\prod_{i=1}^r (1-g_i(v))^{N_i(u)} .
```

Use $`0^0=1`$. Indeed each draw contributes expected factor $`1-S_{uv}`$. For fixed counts the factor at index $i$ orders columns by $`1-g_i(v)`$. Composition and averaging therefore bound every entrywise power multiplier by $`C=2^{r/2}`$, regardless of $k$. The counts themselves can be highly dependent across labels.

Start with $`B_0(x)=0`$ and iterate $`B_{n+1}(x)=(x+B_n(x)^2)/2`$. These polynomials have nonnegative coefficients of sum at most one by evaluation at one. On the unit interval let $`b=1-\sqrt{1-x}`$, so $`2b=x+b^2`$. Then $`0\le B_n\le B_{n+1}\le b`$ and

```math
 2(B_{n+1}-B_n)=(b-B_n)^2+2(1-b)(b-B_n),\qquad n(b-B_n)^2\le2B_n .
```

Thus $`1-B_n(X)`$ converges entrywise to $`\sqrt S`$. Every approximant costs at most $`1+C`$ by the power estimate. The limit inherits that bound for every fixed matrix size, including zero cells.

For comparison the pin's exponential mask is also a composition of $r$ ordered masks. Multiplication by $S$ contracts by averaging diagonal sign contractions, using independent signs of mean zero and variance one. This validates the two bounds $`tC`$ and $`1+C`$ for the complementary exponential at time $t$. Integrating against $`t^{-3/2}/(2\sqrt\pi)`$ on either side of one gives $`(1+2C)/\sqrt\pi\le2C`$. The square-root identity follows by parts with vanishing endpoints, including at scalar input zero by direct evaluation.

## Rank and tail without a minimum weight

Write $`F=\sum_i\lambda_i a_i b_i^\top`$ at one cut with normalized nonnegative factors, discarding zero terms first. Use $`\mu=\sum_i\lambda_i a_i`$, $`\nu=\sum_i b_i/r`$ and normalize the component lists at each row and column separately. Thus $`f_i(u)=\lambda_i a_i(u)/\mu(u)`$ and $`g_i(v)=b_i(v)/(r\nu(v))`$, with any probability vector on a null section. Then $`F_{uv}=r\mu(u)\nu(v)S_{uv}`$. In the pin's symmetric normalization both lists use square-root weights and the prefactor is $`(\sum_i\sqrt{\lambda_i})^2\le r`$. Both choices work even with arbitrarily small positive weights.

The unit Euclidean norms of $`\sqrt\mu`$ and $`\sqrt\nu`$, and domination of operator norm by fourth norm, give

```math
 |\langle\sqrt F,A\rangle|\le K\|A\|_4,\qquad K=\sqrt r(1+C).
```

Let $`s_i`$ be descending singular values of the entrywise root. Test first with the partial isometry on the first $`D+1`$ singular directions. This gives $`s_{D+1}\le K(D+1)^{-3/4}`$. If fewer directions exist the tail vanishes. Test next with the entire tail matrix itself. For $`L=\sum_{i\gt D}s_i^2`$ this gives

```math
 L\le K\left(\sum_{i\gt D}s_i^4\right)^{1/4}\le K(s_{D+1}^2 L)^{1/4},\qquad L\le K^2(D+1)^{-1/2}.
```

The final bound includes $`L=0`$. This verifies the required tail directly.

## Accumulated loss and actual memory

Fix the single vector $`\psi=\sqrt P`$. At each cut the leading left space of the fitted root gives extended projector $`H_t`$ with residual norm on $`\psi`$ at most $`\sqrt{2\alpha_t}+K_t(D+1)^{-1/4}`$, using the scalar square-root inequality. Let $`J_0=I`$. Successively take $`J_t`$ to project onto the image of $`J_{t-1}H_t`$. This is a prefix space of dimension at most $D$ tensored with the entire suffix. The new loss increment is the squared norm of the projection onto the part of the old range orthogonal to this image. Any vector $z$ in that part satisfies $`H_t z=H_tJ_{t-1} z=0`$. Consequently the increment is bounded by $`\|(I-H_t)\psi\|^2`$, with no commutativity or lower bound on projection angles. Sum and apply the triangle inequality to the two lists of residual bounds.

When the resulting bound reaches one a constant word suffices. Otherwise normalize the final projection to $`\phi`$. Its inner product with $`\psi`$ is the projection norm. Half the product of the norms of their sum and difference equals the final residual and dominates the TV of the squared amplitudes by Cauchy–Schwarz. This also covers no internal cuts, when the residual vanishes.

At time $t$ use as memory the span of suffix slices of $`\phi`$. By nesting each span has dimension at most $D$. Expanding a vector of the preceding span in the emitted symbol basis gives linear maps $`K_{t,a}`$ into the new span, with $`\sum_a K_{t,a}^* K_{t,a}=I`$ on the preceding span by Parseval. Extend them by zero and give each unused basis input its own reset Kraus map with a fixed letter and unit output. This makes the sum trace preserving on the full memory, including coherences across the occupied and unused spaces. On the scalar initial input the product for a word yields its final scalar amplitude. No stored past outputs, fit indices, postselection or free random seed are needed. Bases and maps depend on time and horizon and may be computed offline. No conclusion here concerns sample access, exact zero-error width, or a classical resource comparison.

## Controls and verification

Let $`N=9`$ with letters zero through nine. Use constant words with masses $`2^{-9t}`$ for letters $`1\le t\le8`$, splitting the rest in proportions $`9/25,16/25`$ between zero and nine. At cut $t$ delete word $t$ and renormalize. These rank-nine fits are incompatible even on the first letter. Their left supports retain every remaining constant prefix, including the one just discarded by the previous fit. The projected image keeps exactly the labels surviving all cuts so far. The squared residual at the end equals the sum of individual rejected masses. The last two amplitudes after normalization are $`3/5,4/5`$. The resulting whole-word TV equals the squared residual in this example.

Run `python3.13 -B metrics/information-dec20/i20-check-nonnegative.py`. The [exact script](i20-check-nonnegative.py) checks 140 power identities, eight polynomial depths, all conflicting cuts down to weight $`2^{-72}`$ and the occupied isometries and full output support. Both parent Python and Lean checks also passed. [CutMixture.iteration](i20-check-nonnegative.lean) proves the finite scalar approximation estimate in Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` under `lean --trust=0 -DwarningAsError=true` using only `propext`, `Classical.choice` and `Quot.sound`. The multiplier, matrix, limit and generator arguments are hand proofs. No priority claim.
