# Paired learning with only an upper bound on cut likelihood ratios

RANK · `j20-rank` · 20 December 2026 · [balanced interval construction](j20-rank-balanced.md) `ae5383f6f` · [classification transfer](j20-rank-classify.md) `5a28dbc8c`

## Result

Drop **all lower bounds** in the balanced interval construction. For an unknown law of $N$ letters on alphabets of size at most $q$, suppose every full prefix cut $`U\mid W`$ has ordinary rank at most $r$ and

```math
P(u,w)\le C P_U(u)P_W(w)
\qquad (1)
```

for fixed integer $`C\ge2`$. No probabilities, bases or support sets are supplied. With one independent extra suffix at a predetermined cut per iid original trajectory, the same polynomial bounds as in the parent hold. Learn an evaluable reverse law of whole-word TV error at most $`\varepsilon`$ with failure probability at most $`\beta`$, in polynomial samples and bit work in $`N,q,r,1/\varepsilon,\log(1/\beta)`$ and input lengths. At nonnegative rank at most $r$ at each full cut, learn rational forward quantum instruments in polynomial work and paid dimension in the same parameters with $r$ replaced by $`2^r`$. The instruments may depend on time and horizon. All persistent storage counts.

The problem at a split is that a product of child likelihoods can hugely overestimate the actual probability of a pair of child words. Use **mean** Frobenius error in place of root mean square. Division by the estimated ratio then has constant cost. But the old orthogonal expansion need not preserve this error. Below we learn the measure of the orthogonal expansion by testing its coefficient errors, without observing the individual errors or querying any resampled word.

## Fixed coordinates for repeated measurements

Use the interval notation of [the parent](j20-rank-balanced.md#the-quantities-returned-by-an-interval). Its definitions of $M$ and of the test cap $`B=M^{20}`$ apply, with $`A_0=10^6 C^{10}`$ in $M$. At an interval $S$ keep the same returned matrix $`\widehat H_S`$ with $r$ rows and norm at most $`2C^2`$. Compare with the true $`H_S=D_s v_j/\mu_S(s)`$, of norm at most $`C^2`$, by padding the estimate with zero rows as necessary. Now set

```math
e_S=\mathbb E_{\mu_S}\|H_S-\widehat H_S\|_{\rm F}.
```

The left coordinates of any returned matrix come from its leftmost leaf. To test the error repeatedly we need a **single** embedding of the true prefix space fixed after the leaf construction. In particular changing an alignment arbitrarily from one new batch to the next would invalidate the progress argument below.

Write $F$ for the true matrix of leaf columns (one and the conditional means of the indicated tests), and $R$ for the estimated $r$-row matrix before division by letter frequencies. Use the parent's arithmetic precisions with square-root rounding tightened to $`M^{-400}`$ in this leaf step. Then

```math
\|F^\top F-R^\top R\|_{\rm op}\le M^{-280}.
```

Indeed the diagonalization and positive truncation precede rounding of square roots to $`M^{-400}`$ with fewer than $`M^4`$ columns and column norms at most $`M^{21}`$. In analysis set

```math
\lambda=M^{-260},\qquad
A=FR^\top(RR^\top+\lambda I)^{-1}.
```

Then $`A^\top A\preceq I`$ by inserting the Gram bound and using $`M^{-280}\le\lambda`$. Embed a true column $x$ by

```math
x\longmapsto(A^\top x,(I-AA^\top)^{1/2}x).
\qquad (2)
```

This preserves inner products. Each column of $F$ is within $`2M^{-130}`$ of its padded estimate. To check, the matrix of inner products of the differences is

```math
F^\top F+R^\top R-F^\top A R-R^\top A^\top F .
```

Replacing $`F^\top F`$ by $`R^\top R`$ in the three occurrences costs at most $`3M^{-280}`$ in operator norm, since $`R^\top(RR^\top+\lambda I)^{-1}R`$ is a contraction. The resulting eigenvalues are $`2\lambda s^2/(s^2+\lambda)`$ for singular values $s$ of $R$, and zeros. This suffices for the old leaf bounds and its returned vector for one.

Crucially, for any new true column $x$ which is a conditional test mean, we can estimate its first $r$ coordinates from the measured cross moments $`F^\top x`$. The matrix multiplying these moments in (2) has norm at most $`1/\sqrt\lambda`$. Pairwise inner products of new true columns are estimated directly. Thus we can recover Grams of **differences** from known padded columns in this one embedding, even if the leaf columns did not span the true space. The extra coordinates are never computed or passed to the other call.

## Expansion with an adaptively chosen weight

Fix one already learned interval, abbreviate its matrices by $`H,\widehat H`$, its marginal by $`\mu`$, and put $`D=H-\widehat H`$. Use a deterministic upper bound

```math
\mathbb E_\mu\|D\|_{\rm F}\le e,\qquad e\ge M^{-8},
```

from the induction below. Begin with $w=1$ on the words of the interval. Maintain

```math
w\ge 1/4,\qquad \mathbb E_\mu w\le1.
```

Given this weight, whiten the returned rows as in [the parent's expansion](j20-rank-balanced.md#an-orthogonal-expansion-for-a-returned-right-half), now using $`\mathbb E_\mu\widehat H\widehat H^\top/w`$. Keep the same threshold $`M^{-22}`$ and relative inverse square-root precision. This gives $`\Phi=L\widehat H`$ and the test matrix $`T=\Phi/w`$. As before,

```math
\begin{aligned}
\|\Phi(s)\|_{\rm F}&\le M^{14},\quad
\|\mathbb E_\mu\Phi\Phi^\top/w-I\|_{\rm op}\le M^{-55},
\quad \mathbb E_\mu TT^\top\preceq8I,\\[0pt]
\mathbb E_\mu\|Y\Phi\|_{\rm F}
&\le\sqrt2\|Y\|_{\rm F},\\[0pt]
\mathbb E_\mu\|\widehat H-(\mathbb E_\mu\widehat H T^\top)\Phi\|_{\rm F}
&\le M^{-9}.
\end{aligned}
\qquad (3)
```

The last two estimates follow by Cauchy–Schwarz with $`\mathbb E_\mu w\le1`$ from their weighted mean square versions. The projection in the last estimate is applied to the **computed** rows only.

Set $`X=\mathbb E_\mu H T^\top`$ and

```math
J=X-\mathbb E_\mu\widehat H T^\top.
```

Estimate $`J^\top J`$ to operator error $`M^{-80}`$. This is possible from (2). For a right block with terminal tests $g$ on the later word $y$, the columns of $X$ are conditional means of the components of $`T(s)g(y)`$ given the prefix before this block. Indeed this is the same summation as in (6) of the parent, before any pointwise truncation. The second term in $J$ uses only ordinary samples. In particular the comparison does not use the true marginal as a density evaluator.

If the estimated trace is at most $`(40e)^2`$, then $`\|J\|_{\rm F}\le41e`$. By (3) and the triangle inequality the returned tests and reconstruction satisfy

```math
\mathbb E_\mu\|H-X\Phi\|_{\rm F}
\le e+41\sqrt2 e+M^{-9}\le 61e .
\qquad (4)
```

An empty kept set is allowed. The alternative, a larger estimated trace, gives $`\|J\|_{\rm F}\ge39e`$. For analysis put $`h(s)=J\Phi(s)/\|J\|_{\rm F}`$. Then

```math
\mathbb E_\mu\|h\|_{\rm F}\le\sqrt2,\qquad
\mathbb E_\mu\frac{\langle D,h\rangle_{\rm F}}{w}
=\|J\|_{\rm F}.
\qquad (5)
```

We need only a scalar $`u(s)`$ within $`1/4`$ of $`\|h(s)\|_{\rm F}`$, chosen nonnegative. Use the square root of the ratio of $`\mathrm{Tr}(\Phi^\top J^\top J\Phi)`$ to $`\mathrm{Tr}(J^\top J)`$ with the computed Gram, clipping a negative numerator to zero. Round the square root to within $`1/8`$. The squared ratio error before rounding is below $`M^{-30}`$, using the trace error at most $`rM^{-80}`$, true trace at least $`(39e)^2`$, and $`\|\Phi\|_{\rm F}\le M^{14}`$. This works uniformly on all arguments, independent of conditioning at individual words.

Update with $`\theta=M^{-50}`$ by

```math
w'=(1-\theta)w+\theta(1+u)/4.
```

This retains the two weight bounds by (5) and keeps $`w\le M^{15}`$ even on unobserved arguments. To see progress, use the **fixed** subprobability density $`d=\|D\|_{\rm F}/e`$ relative to $`\mu`$. It need not be known. Writing $`z=(1+u)/(4w)`$, (5) implies

```math
\mathbb E_\mu d z\ge39/4,\quad 0\le z\le M^{16},
\qquad
\mathbb E_\mu d\log(w'/w)
\ge \theta(39/4-1)-\theta^2 M^{32}\ge\theta .
```

Use $`\log(1+x)\ge x-x^2`$ for $`x\ge-1/2`$. The potential started at zero and is at most $`15\log M`$. Thus fewer than $`M^{52}`$ updates are needed. Each term of the weight uses just a stored small matrix applied to $`\widehat H(s)`$ followed by scalar arithmetic. It does not call earlier weight evaluators. The previous weights enter through the explicit convex combination only.


## Merging without any positive lower bound

Use (3)–(4) on a right block $B$. Its tests for the left call are

```math
g_k(b,y)=(1,\alpha^{-1}T_{\rm cap}(T(b)g(y))),\qquad \alpha=8C.
```

Here $`T_{\rm cap}`$ keeps vectors of norm at most $`M^{20}`$ and sends larger vectors to zero. By (3) and the covariance bound two on $g$, the second moment matrix of the raw product is at most $`16 I`$ under independent blocks. It is at most $`16 C I`$ under the joint law by (1). Hence the new input including the constant has second moment matrix at most $`2I`$ as in (5) of the parent. Again by (1), for every positive prefix the zeroing shifts the raw conditional column vector by at most $`16 C^2r/M^{20}`$. The raw column vector has coefficients $X$ in (4).

Use deterministic error budgets $`E_S`$ defined by $`E_{\rm leaf}=M^{-8}`$ and

```math
E_{AB}=A_0(E_A+E_B+M^{-8}).
```

In the expansion take $`e=E_B`$. Assume inductively $`e_B\le E_B,e_A\le E_A`$. Leaves follow from the parent, (2) and Jensen. The product-space target and estimate are again

```math
J_*(a,b)=\frac{D_{ab}v_j}{\mu_A(a)\mu_B(b)},
\qquad \widehat J_*(a,b)=\alpha\widehat H_A^{\rm tail}(a)\Phi(b).
```

The transition over $A$ satisfies for any fixed vector-valued input $x$

```math
\mathbb E_{\mu_A}\|D_a x/\mu_A(a)\|_{\rm F}\le\sqrt C\|x\|_{\rm F}
```

by Jensen and (1) of the parent. Both norms use the appropriate prefix Hilbert space for their row coordinates. In the product measure we thus have

```math
\mathbb E_{\mu_A\otimes\mu_B}\|\widehat J_*-J_*\|_{\rm F}
\le \sqrt2\alpha E_A
+\sqrt{2C}\,16 C^2r/M^{20}
+61\sqrt C E_B.
\qquad (6)
```

The first term uses the synthesis estimate (3) at each left word. The second propagates zeroing through the left transition and then uses (3). The last applies the transition estimate at each right word to the error in (4). The isometric embedding does not change any of these norms. Only **true** columns are transported by a true transition.

The true ratio $`Z=\mu_{AB}/(\mu_A\mu_B)`$ is the inner product of the first column of $`J_*`$ with one. Estimate it using the corresponding returned quantities, flooring at $`M^{-12}`$. Pointwise

```math
|\widehat Z-Z|\le\|\widehat J_*-J_*\|_{\rm F}+2M^{-12}
```

using the returned accuracy on one and the uniform bounds in (3). Write $R$ for the projection of $`\widehat J_*/\widehat Z`$ onto the Frobenius ball of radius $C^2$. On the joint support $`J_*=ZH_{AB}`$, so

```math
\begin{aligned}
\widehat Z\|R-H_{AB}\|_{\rm F}
&\le\|\widehat J_*-J_*\|_{\rm F}+C^2|\widehat Z-Z|,\\[0pt]
Z\|R-H_{AB}\|_{\rm F}
&\le\|\widehat J_*-J_*\|_{\rm F}+3C^2|\widehat Z-Z|.
\end{aligned}
```

The second inequality integrates in the **product** measure to give the desired mean error in the joint law. Round $R$ to error $`M^{-40}`$. Together with (6) this proves $`e_{AB}\le E_{AB}`$. Division only ever uses the computational floor, and no error bound pays its reciprocal.

## Final predictions and resources

The same depth bound gives $`E_S\le M^{-6}`$ on every suffix. At the final expansion for the next-letter prediction in reverse order, estimate the row coefficients by

```math
\mathbb E_P\left[\mathbf1_{\{X_i=a\}} T(S)\right].
```

Use $`\Phi`$ to synthesize the row and normalize positive parts as in the parent. The mean absolute sum error before normalization is at most $`61M^{-6}+M^{-10}`$ by (4) and the sampling precision. In fact the sum of absolute errors in the letter partition is at most the prefix mean of the absolute density error, bounded by its prefix Hilbert norm, before averaging over the suffix. Thus the sampler TV error is below $`M^{-4}`$. [The same rounding and paid transfer](j20-rank-balanced.md#from-suffix-calls-to-a-paid-generator) apply unchanged.

Each expansion uses at most $`M^{52}`$ failed iterations plus a final one, with at most $`M^{80}`$ estimated scalars altogether. New test vectors have norm below $`M^{36}`$ since $`w\ge1/4`$. All products observed in the new Grams have magnitude at most $`M^{72}`$. Use fresh batches of $`\lceil 32M^{2200}\log(8M^{80}/\beta)\rceil`$ or a conservative larger integer, with observation rounding within $`M^{-1000}/4`$. Conditional Hoeffding gives simultaneous absolute accuracy $`M^{-1000}`$ with failure probability below $`\beta/2`$. Each batch uses at most one sibling at a predetermined original cut. In particular a later test's cross moments with the leaf columns are obtained on **new pairs**, evaluating both specified functions on the same batch. A leaf function may use stored tests of later blocks that were already fixed when that leaf was learned. It has no dependence on tests from an enclosing interval created later.

To see the numerical margins in the Gram of $J$, its terms are the Gram of true columns, ordinary means of $`\widehat H T^\top`$, and cross terms between those means and the first coordinates of true columns. The latter coordinates use a matrix of norm at most $`M^{130}`$ times cross moments of order at most $`M^4`$. Even with matrix factors of norm $`M^{80}`$ on either side these errors are below $`M^{-80}`$. All inverse matrices in (2) are rational with a regularizer, of polynomial bit lengths by minors. The weights use rational steps and dyadic scalar outputs. Rounding the square roots in the update to within $`1/8`$ by rational comparison gives bounded bit lengths; use a cap $`M^{15}`$ on $u$ as well. The denominator lengths of the convex combination add over the iterations. Values passed as empirical observations are freshly rounded. The synthesis and quotient functions are again evaluated by descending once through the two learned children. For a given argument, store the child's returned matrix once while evaluating every term in the expression for the weight. This prevents a multiplication of evaluation costs by the iteration cap at each level. Use the parent's guards and an explicit iteration cap, with arbitrary fallback on failure.

## Comparison and scope

In particular independent pairs with arbitrarily small positive mismatch probability are covered, including cases outside the old lower ratio hypothesis. The general gain is a theorem over all hidden balanced splits with (1). [The signed sampling comparison](j20-synth.md) treats row sensitivity for an explicitly known matrix. [Parulekar, Parulekar and Price, Lemma 28](https://drops.dagstuhl.de/storage/00lipics/lipics-vol207-approx-random2021/LIPIcs.APPROX-RANDOM.2021.49/LIPIcs.APPROX-RANDOM.2021.49.pdf#page=5) concerns a Lewis-weight projection-cost guarantee for absolute regression. Here the discrepancy against which we update is inaccessible pointwise. Only its aggregate inner products with test functions are used. No priority claim.

The remaining upper bound has several uses. It controls marginal-to-conditional change in test truncation, the size of the returned functions, and the cost of transporting a right error through a block in (6). The present proof leaves unrestricted rank-only learning open.

[Python](j20-rank-weighted.py) checks fixed coordinates, weight updates, the difference from ordinary orthogonal projection and rare split normalization. [Lean](j20-rank-weighted.lean) checks scalar cost estimates at trust zero. Operator inequalities, adaptivity and the learner transfer are hand proofs.
