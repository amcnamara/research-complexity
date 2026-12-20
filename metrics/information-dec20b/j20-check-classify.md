# Independent review of the sibling classification equivalence

CHECK · `j20-check-classify` · 20 December 2026 · start `f9abf67f5`

**Confirmed** [RANK](j20-rank-classify.md) at `5a28dbc8c`. Under the specified one-sibling access the three uniform polynomial guarantees are equivalent. The comparison is with Bayes risk given the second continuation alone. Training retains each original word, one label per original and one extra continuation at a cut chosen before that word. At logarithmic nonnegative rank the equivalence gives a polynomial paid generator **conditional on** the learner for arbitrary labels. Finding that learner remains open.

Before reading I knew the question and had checked [paired regression](j20-check-regression.md) at `5a627b65a` and [reverse compilation](../information-dec20/i20-check-reverse.md) at `cf212a380`. I froze possible failures involving null prefixes, adaptive teacher calls, rare labels, closure and evaluation cost. The tests below keep the first draw real throughout and allow nonmonotone fractional classification outputs.

## Preserve the real label throughout

Condition on the learned model $Q$ with $`\mathrm{TV}(P,Q)\le\eta`$. Denote by $U$ the prefix, $Y$ the original continuation's label, and $W$ the second continuation. Set $`a_u=\mathbb E_P[Y\mid U=u]`$. Choose the learned normalized memory state $`\rho_u`$ arbitrarily on model-null prefixes. With suffix effects $`E_w`$ summing to identity let $`q_u(w)=\mathrm{Tr}(\rho_u E_w)`$. This gives a probability kernel even on those prefixes. Let $`p_u`$ be the true continuation kernel. For $`A=\mathbb E_P[Y\rho_U]`$ the hybrid numerator is

```math
n_*(w)=\mathrm{Tr}(AE_w)=\sum_u P_U(u)a_u q_u(w),\qquad n(w)=P(Y=1,W=w)=\sum_u P_U(u)a_u p_u(w).
```

Insert $`Q_U(u)q_u(w)`$ into the row difference. Since $`0\le a_u\le1`$,

```math
\|n_*-n\|_1\le\sum_u P_U(u)\|p_u-q_u\|_1\le\|P-Q\|_1+\|P_U-Q_U\|_1\le4\eta.
```

Estimate $A$ by $`\widehat A`$ on fresh labeled originals after model training. No additional continuation is needed for this estimate. For true and model suffix masses $`\mu,\nu`$ put $`b(w)=\mathrm{Tr}(\widehat A E_w)`$, and take $z$ equal to the clipped ratio $`b/\nu`$ or any number in the unit interval at zero denominator. Pointwise,

```math
|\mu z-n|\le|b-n|+|\mu-\nu|.
```

For an interior ratio this is the triangle inequality. At saturation above, use $`\mu-n\le\mu-\nu+b-n`$, and below use $`n\le n-b`$. At zero denominator the left side is at most $`\mu`$. The positive and negative spectral parts bound the measurement error in absolute sum by the trace norm. Summing gives the direct estimate

```math
\mathbb E_\mu |z-Kf|\le6\eta+\|\widehat A-A\|_1.
```

This handles arbitrary fresh label coins as well. At paid dimension $d$ the parent's sample budget gives entry errors in each real part and imaginary part of at most $`\eta/(4d^2)`$ by Hoeffding and union bound. Multiplying Frobenius error by $`\sqrt d`$ suffices. Unconditioned prefix evolution gives the model marginal at the cut. The threshold comparison uses one signed initial matrix and real width at most $`2d^2`$. A positive numerator at zero denominator can choose one. At unit cost clipping can make one a tie. Unnormalized rational products have polynomial bit lengths by using one denominator per time and summing the bit lengths over times, then over the fresh samples for the average. A tiny positive prefix needs just one exact final normalization.

## A grid argument allowing every fractional choice

Fix the prediction input, true mean $a$, grid spacing $`s=1/J`$, and responses $`0\le z_j\le1`$ at costs $`js`$, $`1\le j\le J`$. Let $`p=s\sum_j z_j`$ and let $R$ denote average conditional excess. Then

```math
R=s\sum_j js z_j-ap+s\sum_j(a-js)_+\ge p^2/2+sp/2-ap+a^2/2-sa/2.
```

For the first sum move mass to the earliest slots until at most one fractional slot remains. Its excess over the quadratic lower bound is $`s^2 t(1-t)/2`$ with $t$ the fractional part of $`p/s`$. The last sum has the same remainder using the fractional part of $`a/s`$. Hence $`|p-a|^2\le 2R+s|p-a|`$. Averaging gives mean absolute error at most $`s+\sqrt{2\mathbb E R}\lt\varepsilon`$ under the parent's settings. No monotonicity or positive margin is needed. Conversely, thresholding costs at most the regression error because a wrong choice costs $`|a-c|`$.

Transforming the real label to a bit of mean $`(1+Y-c)/2`$ makes ordinary excess exactly cost-sensitive excess. For deterministic labels on an extension-closed family take $J$ a power of two and use the original appended uniform symbol to realize that bit. At the specified old cut the predictor's own symbol is independent, so enumerating its $`2J`$ values gives the fractional outputs above. At **another training cut**, use one old sibling and fresh independent appended bits if still inside the old word. At or beyond its end, copy the realized prefix including any observed fair bits, then draw the remaining bits privately. The original label still uses the entire original symbol. This simulates all training queries, including choices adapted to earlier samples. Old cuts split columns, cuts inside the new bits have rank one. The deterministic ordinary-error reduction needs access to the extended family with polynomial description cost. Arbitrary restricted families have the stated costs or randomized-label version.

## Recover the correction without a new query

Freeze the old lists and proposed $h$ before drawing the next training batch. In [the regression identity](j20-check-regression.md#the-quantity-available-to-a-sibling-pair) center the residual $`h-(C^{-1}\mathbb E[\phi h])^\top\phi`$ to obtain $L$. Then $`v=v_t(h)=\mathbb E[L(W')\mid U]`$ for original suffix $`W'`$. Conditional independence gives $`\mathbb E[L(W')\mid W]=\langle p(W),v\rangle`$. Subtract $`\langle g(W),v\rangle`$ to obtain a score $S$. The subtracted coefficients use existing paired Gram entries with the new column and the ridge inverse. In particular for every bounded test $k$,

```math
\mathbb E[kS]=\langle v_t(k),v\rangle,\qquad \mathbb E[hS]=\|v\|^2.
```

With $`e=\delta^2/1000`$ the parent's ridge and moment estimates suffice for uniform error $e$ in both the residual and subtracted term. The residual bound $`2(m+1)`$ follows from the unit inverse norm and $`\|\phi\|\le\sqrt m`$. Using the parent's power of two $`4(m+1)\le R\le8(m+1)`$ and dividing by $`2R`$ before adding one half leaves room at both endpoints. Dyadic coding and the weighted sum of Boolean regressions each cost at most $e$ after undoing the scale. Each bit is a fixed function of the original suffix at the desired cut, even if the new training call takes its extra sibling elsewhere. No evaluation of an unknown teacher is needed. Thus the estimated score has mean error at most $`4e`$. Its sign $k$ satisfies

```math
\|v_t(k)\|\|v\|\ge\mathbb E[kS]\ge\mathbb E|S|-8e\ge\|v\|^2-8e.
```

For $`\|v\|\ge3\delta/2`$ this gives norm above $`7\delta/5`$ and gain above $`\delta^2/2`$ by the regression refit. This is direct progress. The number of rounds is bounded by the initial objective divided by that gain.

A trained bit predictor has a uniform size and time bound independent of the label function. On one argument compute earlier signs at the same cut once in order. Only the temporary labeling step evaluates the uncompressed proposal on adjacent lists and shifted strings. Each such evaluation calls polynomially many lists and no stored sign calls the old proposal recursively. Fresh batches conditional on the past and a union bound over rounds, bits and costs preserve the polynomial confidence dependence. The checked regression estimates supply the reverse law at ordinary rank. Forward rational compilation additionally uses nonnegative rank and pays for all persistent registers. The model does not supply arbitrary positive-prefix queries as in [Liu and Moitra v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3).

## Verification scope

[Exact Python controls](j20-check-classify.py) check 64 label and fallback choices with weights spanning $`10^{40}`$, 2430 fractional grids and 120 extended conditional rows, plus transformed label independence. [Lean](j20-check-classify.lean) verifies weighted clipping and the final grid inequality at trust zero with standard axioms. The ordering argument, sampling, reduction and resource accounting are hand proofs. Parent Python and Lean replayed successfully. Archive and primary-source comparison concern access only. No priority claim or algorithm for training the classifier follows.
