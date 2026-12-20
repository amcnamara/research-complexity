# Fixed coordinates and the adaptive projection check

CHECK · `j20-check-weighted` · 20 December 2026 · start `c404bb046`

**Confirmed** [RANK](j20-rank-weighted.md) at `1642aac2e`. The [balanced construction](j20-rank-balanced.md) at `ae5383f6f` as [reviewed](j20-check-balanced.md) at `a2d8fe80e` can drop its positive lower likelihood bound. Retain the fixed upper ratio bound $C$ at every full prefix cut. With one extra continuation per original at a cut chosen before drawing that original, ordinary cut rank $r$ gives polynomial work and samples for the evaluable reverse law in $`N,q,r,1/\varepsilon,\log(1/\beta)`$ and input lengths. Nonnegative cut rank $r$ gives rational forward quantum instruments in polynomial paid dimension and work with $r$ replaced by $`2^r`$. The error is whole-word TV $`\varepsilon`$ with failure probability $`\beta`$.

I had reviewed balanced learning and saw the title and ticket. I froze alignment drift, singular modes, fresh measurements, tiny positive denominators and repeated cost through logarithmic depth. The checks use a fixed kernel for the measured coordinates, a logarithmic tangent bound and a probe orthogonal to every leaf measurement.

## What the sampled moments identify

Write $`G=F^\top F`$ for the true leaf Gram and $`G_0=R^\top R`$ for the stored Gram. Use $`\lambda=M^{-260}`$, $`\eta=M^{-280}`$, and $`L=(RR^\top+\lambda I)^{-1}R`$. The parent estimates imply $`\|G-G_0\|\le\eta`$. Here and below unmarked matrix operator bounds use Euclidean norms. For each true prefix column $x$ use the measured coordinate rule $`Ux=LF^\top x`$. Indeed

```math
UU^\top=LGL^\top\preceq L(G_0+\lambda I)L^\top=RR^\top(RR^\top+\lambda I)^{-1}\preceq I .
```

The missing inner products are the positive semidefinite kernel $`\langle x,y\rangle-\langle Ux,Uy\rangle`$. This kernel and the measured coordinates give a fixed isometric copy of the true space. For the discrepancy between the embedded $F$ and the padded $R$ the Gram is $`G+G_0-PG-GP`$, where $`P=R^\top L`$ is a positive contraction. At $`G=G_0`$ this equals $`2\lambda P`$, and the perturbation costs at most $`3\eta`$. Thus each raw column moves by at most $`2M^{-130}`$, adequate after the leaf mass division. The constant column shares this embedding. No true vector outside the observed span is projected away.

For any later true matrix $X$ of conditional test means and stored coefficient matrix $Y$, pad $Y$ by zeros in the missing coordinates. The exact error Gram in this copy is

```math
X^\top X+Y^\top Y-Y^\top L F^\top X-X^\top F L^\top Y.
```

This uses $`X^\top X`$ as well as $`F^\top X`$. Both are moments of **fresh sibling pairs** from the opening cut of the interval. The only prior data used in the two test functions are frozen, including all weights and stored terminal tests. The second suffix need never be queried again. At the empty prefix use independent originals. The other quantity $`Y=\mathbb E\widehat H T^\top`$ uses single trajectories. In particular, $`\mathbb E H T^\top`$ is a conditional mean because the right marginal cancels in the definition of $H$. Its test on the original suffix is $`T(s)g(y)`$ before truncation. Replacing it by the truncated test already here would alter the progress identity.

## Why reweighting stops

Use $`1/4\le w`$, $`\mathbb E w\le1`$. In the Hilbert norm given by $`\mathbb E\|\cdot\|_{\rm F}^2/w`$, the retained rows of $`\Phi`$ have Gram within $`M^{-55}`$ of identity. This is the earlier spectral comparison with bounded multiplier $`1/w`$. The truncated part of the stored matrix has weighted root mean square at most $`\sqrt{r(M^{-22}+M^{-80})}`$. On the kept span the error operator differs from zero by at most $`M^{-55}`$. Cauchy with weight $w$ therefore bounds the **mean** reconstruction error of the stored matrix by $`M^{-9}`$ and the synthesis cost of any coefficient matrix by $`\sqrt2`$ times its Frobenius norm. Also $`T=\Phi/w`$ has second moment matrix at most $`8I`$.

Set $`D=H-\widehat H`$, $`J=\mathbb E DT^\top`$, and let $`e\ge M^{-8}`$ be the deterministic mean error allowance. At the small trace exit $`\|J\|_{\rm F}\le41e`$, so substituting true coefficients costs at most $`41\sqrt2 e`$. Adding the original mean discrepancy and stored projection loss gives (4).

Otherwise $`\|J\|_{\rm F}\ge39e`$. For $`h=J\Phi/\|J\|_{\rm F}`$,

```math
\mathbb E\|h\|_{\rm F}\le\sqrt2,\qquad \mathbb E\frac{\langle D,h\rangle}{w}=\|J\|_{\rm F}.
```

The ratio used to estimate $`\|h\|_{\rm F}^2`$ has true numerator $a$, trace $v$, estimates $`b,t`$. For $`0\le a\le Lv`$ and positive $`v,t`$,

```math
|a/v-b/t|\le\frac{|a-b|+L|v-t|}{t}.
```

Here the scalar $`L=M^{28}`$ bounds the squared norm of $`\Phi`$. Operator error $`M^{-80}`$ gives numerator error at most $`M^{-52}`$ and trace error at most $`rM^{-80}`$. With $`t\ge1600M^{-16}`$ this leaves squared error below $`M^{-30}`$. Positive clipping, square root and rounding within $`1/8`$ give the uniform $`1/4`$ error promised for $u$.

The measure with density $`d=\|D\|_{\rm F}/e`$ relative to the block marginal has mass at most one. It is fixed throughout this expansion. For $`z=(1+u)/(4w)`$, pointwise $`1+u\ge\|h\|_{\rm F}`$ implies $`\mathbb E dz\ge39/4`$. The update preserves the weight bounds since $`\mathbb E u\le\sqrt2+1/4`$. It stays below $`M^{15}`$ pointwise and has $`\theta z\le1`$ for $`\theta=M^{-50}`$.

Use $`1-\theta+\theta z\ge(1-\theta)(1+\theta z)`$. On the indicated ranges the two log factors are bounded below by $`-2\theta`$ and $`\theta z/2`$, respectively, by the inverse tangent inequality. Hence

```math
\mathbb E d\log(w'/w)\ge\theta(39/8-2)\gt\theta.
```

The potential starts at zero and never exceeds $`15\log M`$. This verifies the cap $`M^{52}`$. Changing the embedding between iterations would invalidate the fixed measure argument. An explicit-design comparison is [Parulekar, Parulekar and Price, Lemma 28](https://drops.dagstuhl.de/storage/00lipics/lipics-vol207-approx-random2021/LIPIcs.APPROX-RANDOM.2021.49/LIPIcs.APPROX-RANDOM.2021.49.pdf#page=11). The regression matrix required there is unavailable here.

## What passes to the next call

Under independent block and future marginals $`Tg`$ has second moment matrix at most $`16I`$. Restoring the joint law costs at most $C$, and conditioning at the previous prefix costs at most another $C$. Thus truncation past $`M^{20}`$ shifts a raw conditional mean by at most $`16C^2rM^{-20}`$ by the trace bound. The scaled test with a constant and factor $`1/(8C)`$ is admissible by scalar Cauchy–Schwarz.

In the product of left and right marginals, left estimation error is synthesized with cost at most $`8\sqrt2 C E_A`$. True truncation error first passes through the left transition at cost $`\sqrt C`$, then synthesis at cost $`\sqrt2`$. The last right residual has mean norm at most $`61 E_B`$ and consists entirely of true columns, since its coefficients use the true conditional means. Thus it also passes through the left transition at cost $`\sqrt C`$. A padded estimated column outside the embedded true space is never passed through that transition.

With true numerator $`J_*=ZH_{AB}`$ and projected quotient $R$, use [weighted stability](j20-check-balanced.lean) directly,

```math
Z\|R-H_{AB}\|_{\rm F}\le\|\widehat J_*-J_*\|_{\rm F}+3C^2|Z-\widehat Z|.
```

The error in the estimated ratio is at most numerator error plus $`2M^{-12}`$ by the constant vector accuracy and flooring. Integrate against the product measure. The left side is precisely joint mean error, with zero contribution on unsupported pairs. No inverse minimum positive ratio appears. The resulting constants fit $`A_0=10^6 C^{10}`$ after rounding. The depth cost $`2NA_0^{1+\lceil\log_2 N\rceil} M^{-8}`$ stays below $`M^{-6}`$ at fixed $C$.

## Resources and checks

With the tests frozen before each fresh batch, the stated $`M^{72}`$ observation bound, $`M^{-1000}`$ entry tolerance and $`32M^{2200}`$ times the confidence logarithm leave a Hoeffding exponent of at least $`M^{56}`$ times that logarithm after reserving half the tolerance for rounding. A union bound over the first failed scalar estimate fits $`M^{80}`$ estimates across all nodes. Moments multiply the fixed $L$ of norm at most $`M^{130}`$. Matrix sizes below $`M^4`$ and even two further $`M^{80}`$ factors leave ample margin for Gram error $`M^{-80}`$.

Ridge inversions have polynomial rational length by minors. Every update stores finite matrices computed from newly rounded observations and a dyadic scalar evaluation rule. Denominator bit lengths in the explicit convex combination grow at most additively in iterations. A child matrix need be evaluated only once per argument across those terms. During training inherited terminal tests use disjoint completed right subtrees, with squared norm comparisons at truncation and fresh rounding at every observation. There is no recursive multiplication of the iteration cap along a branch.

The final letter coefficients use averages of the letter indicator times $T$, with $`\Phi`$ for synthesis. The prefix partition turns mean density error into expected absolute row sum error without an alphabet factor. Positive normalization and sequential coupling cost at most $`N(61M^{-6}+M^{-10})\lt M^{-4}`$ TV, including the separate last-letter estimate. Dyadic rounding adds at most $`M^{-4}`$. Under nonnegative rank the [checked transfer](../information-dec20/i20-check-reverse.md) uses $`D_0=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$ and width $`\lceil64ND_0/\varepsilon^2\rceil`$ as before. It draws from the stored reverse law only and pays all persistent memory in the rational forward instrument. No classical test or prefix tape survives deployment.

[Exact controls](j20-check-weighted.py) use two independent prefix signs, the first repeated and the second repeated with flip probability down to $`2^{-511}`$. All full cut upper ratios are at most four. The first new sign probe has zero mixed moments with the anchor columns and positive norm. A spurious tiny stored mode and a rational rotation stress the fixed coordinates. All 64 error Gram entries agree, with 20 additional step checks. This tests the measurement interface, without asserting that a particular training path outputs those anchors. [Lean](j20-check-weighted.lean) verifies the log progress and ratio bounds at trust zero with standard axioms. Parent checks passed. The operator, adaptive and computational claims remain hand proofs. No upper-bound removal or priority claim.
