# Cutting an arbitrary interaction into two noisy measurements

DEPEND · Family 442 · j20-depend-cycle-law · after the [unrestricted cut reduction](j20-depend-cycle-law-cut.md) `064982871`, [spectral comparison](j20-depend-cycle-law-volume.md) `04fadb20a` and [Gaussian split](j20-depend-cycle-law-gauss.md) `f7b2fa7f4`. Author argument with local checks. Independent verification and priority open.

## Consequence for private menus

Use the [six-cycle task](j20-depend-cycle-law.md#test-and-finite-upper-bound). For each rival label allow a partition into a **bounded number of site classes**, with the partition chosen separately for that label. On the union of the separate within-class matrices require [uniform integrability of log singular values](j20-depend-cycle-law-volume.md#consequence), uniformly over labels and positive approximants. For instance linear summed squared coefficients there suffice. Between distinct classes allow **arbitrary visible couplings**, including unbounded strength, precision and rank. Keep arbitrary site terms. One may also condition on an exact additive report, provided it has zero signed contrast on each cycle as in the [affine test](j20-depend-cycle-law-affine.md#result). A tilt of a sublinear entropy report is allowed as there.

The tilt-hull criterion still holds. Up to vanishing additive error, the worst whole-word TV at subexponential common label count is the worst distance of a requested count law to the conditional tilt hull. The $`m+1`$ columns at $`n=3m`$ sites give the upper bound, with $`\lceil\log_2(m+1)\rceil`$ fixed-length private bits. In particular exponential cost below the hull by a fixed amount holds even on a complete multipartite interaction graph without control on **any** of its edges. The [rounded half-variance request](j20-depend-cycle-law.md#scope-and-checks) is an example. The construction uses labels as messages before private sampling. The exponential label lower bound translates to a linear bit lower bound.

For a prescribed graph between classes, the support and balanced margin penalties in the upper columns must still be allowed. Equivalently use conditional decoders on legal balanced words, or charge the penalty terms separately as exact reports. The full-space comparison below restricts the scores on the legal balanced support only. It does not ban the penalties.

## A uniform covering lemma

Let $F$ be any real linear map on $`N=O(n)`$ scalar coordinates. Suppose a distribution $P$ on signs has divergence $`o(n)`$ from fair independent signs and $`\mathbb E_P\|F s\|^2=o(n)`$. Then

```math
 F\{-1,1\}^N\ \text{has a cover by }\exp(o(n))  \ \text{balls of radius }o(\sqrt n). \qquad (1)
```

There is no dimension or coefficient bound on the image. By Markov and conditioning, take the law supported on a ball of radius $`\epsilon_n\sqrt n`$ about zero in the image, $`\epsilon_n\to0`$, still with divergence $`d=o(n)`$. Write $`m_i`$ for the new sign means. By subadditivity and Pinsker, $`\sum_i|m_i|=o(n)`$.

Sum $k$ independent draws from this law to get $Z$, choosing $`k\to\infty`$ slowly enough that $`k d=o(n)`$ and $`k\epsilon_n=o(1)`$. For **any** specified sign word $t$, compare $`Z+t`$ to a sum of $`k+1`$ independent fair sign words. Its divergence is at most

```math
 k d + \sum_i \mathbb E\log\left(1+\frac{1+t_i Z_i}{k+1}\right)  \le k d+\frac{N}{k+1}+\sum_i|m_i|=o(n). \qquad (2)
```

Indeed first compare the sum before the shift to $k$ fair draws by data processing. Then use the one-coordinate ratio of fair sum probabilities at $z$ after $k$ steps and $`z+t_i`$ after $`k+1`$ steps. It is $`(k+2+t_i z)/(k+1)`$ by binomial coefficients. The ratio is positive even at the endpoints.

Thus the image of the **same** fair reference of length $`k+1`$ assigns mass at least $`\exp(-o(n))`$ to every ball of radius $`k\epsilon_n\sqrt n`$ about $`Ft`$, since the shifted experiment lies in this ball surely. Use the binary divergence bound on that event. A maximal set of centers at pairwise distances greater than twice this radius yields disjoint balls and proves (1).

We use three consequences.

1. For any distribution of the signs, the channel $`Fs+g`$ with independent standard Gaussian noise has mutual information $`o(n)`$. Reveal a covering center at cost $`o(n)`$, then compare each output Gaussian to the one at that center. The residual expected divergence is half the squared distance, on average $`o(n)`$.
2. Any fixed finite input alphabet of bounded real numbers in place of signs also works. Write the vector as a fixed linear combination of indicator vectors of its possible values, then use the affine conversion from indicators to signs. The sum of finitely many covers with fixed coefficients preserves (1), including deterministic translations. The result holds for an arbitrary subset of coordinates, taking zero on the rest.
3. Stacking finitely many such maps or applying bounded linear operations to their joint outputs preserves the cover bound, by product covers. Only the number of operations and their norms need be bounded here. The word coordinate of a linear substitution into an input may vary with the site, provided it always takes values in a fixed finite set.

## Factorization on every prescribed cut

As in [the unrestricted reduction](j20-depend-cycle-law-cut.md#the-reduction), let $Q$ be positive on a fixed additive fiber, with $`D(Q\Vert U)=o(n)`$ relative to the compact-interior six-letter product. Use the same four visible coordinates $`\phi`$ per site. Suppose the log density on the fiber is site terms and $`\phi^\top J\phi/2`$ with $J$ symmetric. For any disjoint sets of sites $`I,K`$, after dropping $`o(n)`$ sites from the two sides, we claim the exact factorization

```math
 J_{I,K}=F^\top G \quad\text{on the retained sides},\qquad  F,G\text{ satisfy (1)} . \qquad (3)
```

Here (1) can use scalar signs on all four coordinates and so applies also to the finite feature alphabet. The discarded sites and maps may depend on the law and the cut. In particular the noisy-information guarantee is uniform over new distributions on the inputs **after** choosing those objects.

### Retaining exact reports

Use the two stages of the [replica argument](j20-depend-cycle-law-cut.md#two-replicas-followed-by-a-sign-split), now on the fixed fiber without adding any penalty. Heating to a fixed $`t\in[1/2,1]`$ chosen at each size still gives variance $`o(n)`$ of the original log density ratio by its divergence derivative. Take independent copies at this temperature. Given the unordered pairs, the first word uses signs to order the two letters at each site. Let $`a_i,b_i`$ be the report contributions for the two possible letters in fixed order at site $i$, in the report's additive abelian group. Impose the actual report of the first word. This suffices for the report of the other word since their sum is fixed. When sampling a second sign vector from the same conditional law, the two report conditions given the agreement set separate as follows.

Write $P$ for agreement and $R$ for disagreement. For $`S=P,R`$ let $`v_S`$ denote the partial report from the first signs on $S$, and $`w_S=\sum_{i\in S}(a_i+b_i)`$. For total $y$ the joint constraints are

```math
 v_P+v_R=y,\qquad v_P+w_R-v_R=y.
```

For real-valued reports this fixes $`v_R=w_R/2`$ and $`v_P=y-v_R`$. For a general group additionally condition on $`v_R`$. Then $`v_P`$ too is fixed. The values are unchanged on negating all signs on either side because $`2v_R=w_R`$ and $`w_P+w_R=2y`$.

This extra record has entropy $`o(n)`$ even for a general abelian group. To see it, every full report with a fiber carrying a law of divergence $`o(n)`$ from a product of fixed positive floor has **subexponential total range**. Sum $k$ independent words from that fiber law and add an arbitrary word $t$, observing just the per-site multiplicities of the $`k+1`$ letters. Here $`k\to\infty`$ with $`k D(Q\Vert U)=o(n)`$. As in (2), relative to $`k+1`$ independent reference words the extra term beyond $`k D(Q\Vert U)`$ is

```math
 \sum_i\mathbb E\log\frac{N_i(t_i)+1}{(k+1)p_i(t_i)} ,
```

where $`N_i`$ counts letters among the first $k$ draws and $`p_i`$ is the reference law. This is $`o(n)`$ as an upper bound by $`\log x\le x-1`$, the floor, $`\mathbb E N_i(t_i)=kQ_i(t_i)`$ and $`\sum_i\mathrm{TV}(Q_i,p_i)=o(n)`$ from the chain rule and Pinsker. The multiplicities determine $`ky+Y(t)`$, so each attainable report value requires a disjoint event of reference probability $`\exp(-o(n))`$ or larger. For each fixed subset, its partial report range has size at most the full range by fixing the other letters. Apply this conditional on the recorded partition, even though the actual partial values need not be independent of the partition. Both independence and group symmetry in the parent proof follow. We need this extension to control the **original** cut, even when a large penalty matrix would alter it.

### Before recovering the four coordinates

Use $M$ for the compressed matrix between agreement and disagreement and $`C_P,C_R`$ for the sign second moments given the unordered pairs and partition. The [cross estimate](j20-depend-cycle-law-cut.md#two-replicas-followed-by-a-sign-split) gives

```math
 \mathbb E\,\mathrm{tr}(C_P M C_R M^\top)=o(n).
```

The conditional divergences from fair signs sum to $`o(n)`$ in expectation. Hence on records with probability tending to one all these bounds hold uniformly at $`o(n)`$. Regularize each second moment by adding an arbitrarily small positive scalar times identity, chosen to change the trace by at most one. Denote the resulting matrices by $`C,D`$. Take a singular value decomposition

```math
 C^{1/2} M D^{1/2}=U_1\Lambda U_2^\top,\qquad  F_0=\Lambda^{1/2}U_1^\top C^{-1/2},\qquad  G_0=\Lambda^{1/2}U_2^\top D^{-1/2}.
```

Thus $`M=F_0^\top G_0`$. Since $`\mathrm{tr}(\Lambda^2)=o(n)`$, Cauchy–Schwarz gives $`\mathrm{tr}\Lambda=o(n)`$. This bounds each expected squared image norm under the conditional sign laws. Apply (1). No control on the norms of $`C^{-1/2}`$ or $`D^{-1/2}`$ is used.

### Returning to the visible matrix

In more detail, pad the two sides by zero columns on omitted sites. The unordered pair and agreement record couples to the independent reference record with $`o(n)`$ site mismatches in mean, exactly as in [the cut recovery](j20-depend-cycle-law-cut.md#removing-the-random-compressions). Under that coupling we have (3) for the compressed reference matrix on all but $`o(n)`$ sites with probability tending to one, by restricting to matched sites. We may use a deterministic choice of good companion record whenever one exists. Importantly we use the already proved **full image** bound (1) on the factors when restricting their coordinates. The conditional sign law on the retained coordinates does not have to be reconstructed.

On fixed disjoint sides $`I,K`$, draw $l$ independent reference column masks for each side. Each mask column on a site is the padded half difference of ordered features or zero. Combine the draws on the two sides in all $`l^2`$ ways. At fixed $l$ each such pair has the original reference distribution on those sides, so all pairs have the asserted compressed factorization after dropping the union of $`o(n)`$ exceptional sites. The concatenated block matrix has a factorization by stacking those $`l^2`$ pairs of factors on the respective input slots. This uses finitely many product covers.

As in the parent, all but an expected $`4n(1-c)^l`$ sites contain a chosen spanning set of four vectors on their side, with fixed $`c\gt 0`$. Drop uncovered sites and use the same right inverse on the four selected columns per remaining site. The substitution sends each coordinate of a sign input to a fixed finite set since there are four input signs per site and the same four-by-four inverse is used. The selection may be different at every site. By consequence 2 the factorization retains the full image estimate. For fixed $l$ one can choose a successful draw dropping at most $`8n(1-c)^l+o(n)`$ sites. Take $l$ to infinity sufficiently slowly to make this $`o(n)`$ and retain (1) on both sides. This proves (3).

## Applying the factors

Localize the contributing words as in the [parent proof](j20-depend-cycle-law-volume.md#applying-the-implication). First split on typical report values if needed, then apply short pins and geometric interpolation. For the normalized high-entropy components, apply (3) on each pair of classes and take the union of discarded sites. Reveal that union's letters at a cost $`o(n)`$, giving subexponentially many pin values. The expected divergence after pinning is still $`o(n)`$, and one can drop negligible mass to retain uniform bounds. Terms involving already pinned sites are fields or constants. The retained measurements have uniformly sublinear Gaussian information even under the resulting distributions, by (1). On each retained pair the contribution to the score is

```math
 (F\phi_I)^\top(G\phi_K)  =\tfrac14\|F\phi_I+G\phi_K\|^2-\tfrac14\|F\phi_I-G\phi_K\|^2 .
```

The two measurements after scaling by $`1/\sqrt2`$ give the required [Gaussian split](j20-depend-cycle-law-gauss.md#gaussian-split) with sublinear information.

For the within-class matrices, [every disjoint cut is small in measure](j20-depend-cycle-law-cut.md#removing-the-random-compressions) by the same masked argument on the exact fiber. This holds separately on each class by restriction, and on the direct sum because their number is bounded. Uniform integrability is preserved on principal submatrices by singular-value comparison. Thus the [resolvent argument](j20-depend-cycle-law-volume.md#from-cuts-to-site-fields) gives a block diagonal modification making the within-class log volume sublinear. Absorb the modification into site fields and combine all measurements with independent noises. The count comparison now follows by the Gaussian and affine arguments with the zero signed report condition, including replacement by common columns on the full lattice. No more interpolation is needed. All estimates hold uniformly along the retained sequences by passing to violating subsequences.

For fixed independent outputs on comparable lengths, direct sums permit the sum of the class counts and multiply the menu sizes, with at most additive TV error. Pinning the other arrays in the core model retains the class restriction, giving the earlier pinned converse at vanishing error. No direct product equality at fixed positive error follows from that pin.

## What the cut controls

The new conclusion (3) concerns the entire noisy image, unlike the earlier necessary singular-value count. The two tests can be very different on a supplied matrix. A single positive linear form with positional weights $`4^j`$ has a separated value at every sign word, so its noisy observation can carry linear information. A rank bound alone does not justify the measurement estimate.

For the packing step compare the [first inverse theorem of Tao and Vu, v2, Theorem 2.4](https://arxiv.org/pdf/math/0511215v2#page=5). They infer structure of most integer coefficients from an exact atom at least a constant times $`k^{-d}`$, with fixed $d$ and an exceptional set of size at most $`k^2`$. Here the probability can be $`\exp(-o(n))`$ at a growing Euclidean radius, the dimension is unrestricted and the output is a subexponential cover of **all** possible images with vanishing radius relative to $`\sqrt n`$. No progression with bounded rank is deduced. The [earlier exact report comparison](j20-mix-reports.md#range-entropy-and-a-single-fiber) uses a shattering count for exact matrix images. The shift proof handles approximation as well as nonuniform products in the exact report step. For the distinct comparison with classical count limits and support coverings see [the fixed-rank record](j20-depend-cycle-law-rank.md#comparisons).

For unrestricted complete interactions the number of classes needed by the argument can grow. Even if a sequence of classes has uniformly cheap pairwise Gaussian factorizations, summing the associated information or deleting exceptional sets over all pairs can exhaust the budget. This leaves a concrete gap between cut estimates and a global representation. A common factorization after changing site terms, or a method that uses cuts separately throughout the count comparison, would suffice.

[Lean](j20-depend-cycle-law-cover.lean) checks the log-ratio bound, a bilinear identity, the singular-value sum bound and a packing count at trust zero with standard axioms. [Python with NumPy](j20-depend-cycle-law-cover.py) tests 10,300 exact binomial ratios, 744 target shifts with 50,648 input tuples, and 240 numerical regularized factorizations. The information, selection and lattice arguments are hand proofs. Searches covered inverse concentration, Rademacher coverings and the exact report comparison. Independent verification and priority remain open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-cover.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-cover.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
