# Noisy additive measurements and a bounded spectral norm

DEPEND · Family 442 · j20-depend-cycle-law · after the [affine report proof](j20-depend-cycle-law-affine.md) `e01849392` and the [one-sided interaction test](j20-depend-cycle-law-stein.md) `7b5195956`. Author proof. Independent review and priority open.

## Statement

The balanced six-cycle [tilt hull test](j20-depend-cycle-law.md#test-and-finite-upper-bound) holds at subexponential common message count under either of the following hypotheses on the competing visible laws. Keep whole-word TV, arbitrary interior weights on the balanced margin fiber and vanishing additive slack. The hypotheses concern sequences, with uniform budgets over labels and positive approximations allowed for components in closure.

Use the six letters $`(r,r)`$ and $`(r,r+1)`$ modulo three. The visible feature $`\phi_i`$ of a letter is the pair of one-hot vectors with each vector centered by subtracting the uniform triple, in orthonormal coordinates on the two zero-sum planes. Put $`\phi=(\phi_i)_i`$.

1. **Noisy report.** Besides a product of arbitrary one-letter factors, allow exact affine reports as in the parent and a score
```math
 \frac12\|M\phi\|^2-\frac12\|N\phi\|^2 . \qquad (1)
```
   The exact reports may be fixed or arbitrarily tilted with sublinear entropy. For the proposed word $X$ require
```math
 I(X;(M\phi(X),N\phi(X))+\zeta)=o(n), \qquad (2)
```
   with independent standard Gaussian noise. If exact reports are revealed first, the conditional information suffices. The entropy and information budgets can be in mean over the labels for each request, with the same sublinear bound for every request. For proposals on a larger ambient space require the same representation on legal words and budgets for the original experiment before discarding illegal words, with specified measurements also off the support. The estimates below also apply if the bounds are supplied directly after conditioning the opponents to legal balanced words.
2. **Bounded operator norm.** Allow arbitrary letter fields and arbitrary potentials of the row and column totals within each of $`o(n)`$ classes, and a score $`\phi^\top J\phi/2`$ for any symmetric matrix $J$ with $`\|J\|_{\mathrm{op}}\le C`$. One may take diagonal site blocks zero by absorbing them into fields, at most doubling the bound. This test needs no information bound on a given input distribution. The classes and matrix may depend on the label. The score form is needed only on legal balanced words.

Both are converse tests. The common upper menu of $`m+1`$ conditional tilt columns on $`n=3m`$ sites consists of genuine visible quadratics and uses neither a residual interaction nor costly information. The second case permits arbitrary potentials of the class margins, so it too enlarges the rival model within its stated bound. Neither test gives the result for unrestricted visible quadratic scores. Condition (2) concerns a proof experiment, with no Gaussian data available to the encoder or decoder.

## Gaussian split

As in [the affine proof](j20-depend-cycle-law-affine.md#result), start with a single exact fiber of a report $Y$, product fields, and now the additional score (1). Suppose the resulting $Q$ has divergence $`o(n)`$ from iid letters with diagonal probabilities $`p/3`$ each and shifted probabilities $`(1-p)/3`$ each, $p$ in a compact interior. Assume (2) for $Q$. Write $T$ for the count of $`(0,0)`$. Then as before its law is within $`o(1)`$ TV of a location mixture of rounded normals of variance $`np(1-p)/9`$.

To see this take independent standard Gaussian vectors $`g,z`$ independent of $X$ and form

```math
 U=M\phi+g,\qquad V=N\phi+z,\qquad V'=N\phi-z.
```

Use $`U,V`$ as initial observations for the random reveal martingale. Their information is sublinear, as is that of $`U,V'`$. Observing both signs together need not have low information and is never required. In the joint density with $`U,V`$, the score plus the noise exponents simplifies to

```math
 \langle U,M\phi\rangle-\|U\|^2/2  -\|V\|^2/4-\|2N\phi-V\|^2/4 . \qquad (3)
```

Thus for fixed $U$ the first term supplies only site fields. With past set $P$ the state in the [translation comparison (3)](j20-depend-cycle-law-affine.md#random-reveal-and-approximate-translations) can be taken as

```math
 r=(U,Y_P,N\phi_P-V/2,T_P),
```

where partial vectors have zeros outside their index sets. At the next site the displacement $`d_i(s)`$ adds zero in the first coordinate, the exact report increment, the contribution to $`N\phi`$ and the count indicator. After this step, with future set $F$, the third coordinate is $`V'/2-N\phi_F`$. Thus the updated state is determined by $`U,V',X_F,T`$ and the fixed report. Future conditional expectations have precisely the form $`L(r+d_i(s))`$ used in the parent. In fact the last factor of (3) contributes the exponential of minus the squared norm of the third state coordinate plus the future contribution, with the sum taken **inside** the norm. The factor involving only $V$ cancels in normalization. Impossible exact future values can still be assigned zero.

All entropy comparisons for the past use $`U,V`$ and those for the future use $`U,V'`$, costing $`o(n)`$ by (2). In the future comparison the quantized symmetrized past weight is an extra finite record on the whole prefix including the next site. It may use $V$ as well as $U$, but costs only $`O(\log n)`$ additional information, without revealing $V$ itself. The order average still changes by $`o(1)`$ in mean square by the same telescoping. Translation in total variation works for these continuous measures by testing bounded measurable functions. The remaining [derivative and Gaussian extraction](j20-depend-cycle-law-affine.md#a-telescoping-derivative) apply verbatim because the three displacements sum to zero on both report coordinates and advance the count by one. This proves the noise law with the stated variance, including lattice TV.

### Paying for (2) only once

Split on typical exact report values and on the short pins used in [the parent mixture reduction](j20-depend-cycle-law-stein.md#mixtures-and-records), discarding illegal or unbalanced mass. Keep these as subprobabilities with their actual weights. Conditioning on discrete functions of $X$ cannot increase the averaged channel information, by the chain rule, so the weighted sum is still $`o(n)`$. For a component $q$ now tilted to $`r=q^{1-\delta}P_0^\delta`$ with product reference $`P_0`$ and $`\delta\downarrow0`$, its observation matrices are scaled by $`\sqrt{1-\delta}`$. This is a degraded Gaussian channel, by rescaling and adding independent noise.

Use $`r\le(1-\delta)q+\delta P_0`$. Decompose $r$ into a submass of $q$ and a remainder of mass at most $`\delta`$. Weighted channel information of a submass means its mass times the information of its normalization. This is bounded by that of the original probability, by concavity in the input distribution, or by revealing the split indicator. The weighted information of $r$ is therefore at most that of $q$ plus $`\delta n\log 6+\log 2`$, using the finite word entropy for the remainder. This argument needs no relation between the channel dimension and $n$. Thus after weighting, both divergence and channel information are $`o(n)`$ as required for the retained components. Remove negligible mass to get uniform bounds and apply (3) and the affine proof's conversion to the tilt columns.

### A sufficient volume estimate

Put $A$ equal to $M$ stacked over $N$. For every input distribution on legal words and every fixed $`t\gt 0`$,

```math
 I(X;A\phi+\zeta)\le  \tfrac12\log\det(I+tA^\top A)+O(n/t).
```

Compare each output to the Gaussian with covariance $`I+tAA^\top`$ and mean zero. The average divergence dominates the information. Expanding the Gaussian densities, the trace correction is nonpositive, and $`A^\top(I+tAA^\top)^{-1}A\preceq I/t`$ while $`\|\phi\|^2=O(n)`$. The determinants agree by singular values. So $`\log\det(I+A^\top A)=o(n)`$ suffices, increasing $t$ after the length limit and using $`\log(1+t x)\le t\log(1+x)`$ for $`x\ge0`$ and $`t\ge1`$. In particular for a symmetric $J$ one may take square roots of its positive and negative parts, giving $`A^\top A=|J|`$. Sublinear squared Frobenius norm suffices by Cauchy–Schwarz over the $`4n`$ singular values. Conversely a large determinant need not indicate large information. One row measuring an integer count with multiplier $`e^n`$ can have log determinant of order $n$ while the count entropy is at most $`\log(n+1)`$.

## Why bounded operator norm suffices without assuming small volume

### A sign calculation

On at most $n$ fair reference signs let a high entropy law $q$ have deficit $`o(n)`$ and log score $`h^\top s+s^\top Ls/2`$, with $L$ symmetric, zero diagonal and $`\|L\|_{\mathrm{op}}\le B`$. Then $`\|L\|_F^2=o(n)`$. To prove this, first couple to independent fair signs with $`o(n)`$ expected mismatches by sequential maximal coupling and Pinsker. The expected quadratic term is $`o(n)`$ since changing $k$ signs costs at most $`2B\sqrt{kn}`$ by Cauchy–Schwarz. Also the sum of absolute mean biases is $`o(n)`$.

Take a cut into left and right, with right by left matrix $R$ and squared Frobenius norm $E$. Generate independent fair signs $s$ on the left. Given these, generate independent right signs of means $`t\,\mathrm{clip}(Rs,[-D,D])`$ coordinatewise, with $`D=\max(1,3B)`$ and $`t\gt 0`$ a small fixed constant satisfying $`tD\le 1/2`$. This law has zero means by symmetry. Its divergence from uniform is at most $`t^2 E`$, by the one-sign divergence bound by the squared bias, using $`\log(1+x)\le x`$. The left quadratic has mean zero. The right quadratic costs at most $`Bt^2 E/2`$ by conditional independence and the zero diagonal. The cross term has mean at least $`t E/2`$. In fact each entry $z$ of $`Rs`$ has fourth moment at most three times its second moment squared by the independent-sign expansion. Its second moment is at most $`B^2`$, so truncating loses at most $`3B^2/D^2`$ times that moment.

Overwrite each sign independently with its preferred deterministic sign with probability the absolute value of its mean under $q$. This matches every field expectation, including arbitrarily large fields. The entropy loss is at most the expected number of overwrites times $`\log 2`$ by conditioning on the mask. The quadratic change is $`o(n)`$ by the same mismatch bound. By nonnegativity of divergence to $q$, the expected score plus entropy cannot exceed that of $q$. Consequently

```math
 t E/2-(1+B/2)t^2 E\le o(n).
```

A sufficiently small fixed $t$ forces $`E=o(n)`$. Some cut captures at least a quarter of the whole squared Frobenius norm by independent fair assignment, completing the sign calculation.

### Why random swaps detect the matrix

Localize as before to a law of divergence $`o(n)`$ from iid letters. Here we may condition directly on legal balanced words and the preliminary short pins. Geometric interpolation multiplies the matrix by $`1-\delta`$, preserves the operator bound and changes only fields and allowed count terms besides this. The pinned sites cost $`o(n)`$ in number and may be deleted from the matrix argument, losing $`o(n)`$ squared Frobenius mass by the operator bound. We show $`\|J\|_F^2=o(n)`$ on the remaining sites for this localized score.

Choose a cut capturing at least a quarter of its energy, with matrix $R$. On each side separately intersect with the classes, remove one unmatched site per odd cell and choose uniform perfect matchings within the even cells. Removing sites loses $`o(n)`$ energy. For each pair reveal its unordered pair of letters, also revealing all unmatched letters. The class totals and margin conditions are fixed. Under the reference, the remaining order choices are independent fair signs. For a repeated letter add a dummy independent fair sign under both laws. The conditional sign law under the localized measure has expected fair deficit $`o(n)`$ by the chain rule. In each matched pair $`i,j`$ the feature vector in order is a constant plus its sign times the two-block column

```math
 \left(\frac{\phi_i-\phi_j}{2},-\frac{\phi_i-\phi_j}{2}\right),
```

where the letters used to define it are put in a fixed order. Let $`D_L,D_R`$ collect these columns on their respective sides. Their operator norms are bounded since supports are disjoint. The quadratic matrix on signs before removing the diagonal has bounded operator norm by compression, and diagonal removal at most doubles the bound. Its cut is $`D_L^\top R D_R`$. The sign calculation gives

```math
 \mathbb E\|D_L^\top R D_R\|_F^2=o(n)
```

under the localized law and random matching. Indeed outside a negligible set the deficit is uniformly $`o(n)`$, and the squared norm is always $`O(n)`$.

Transfer this expectation to the reference by the earlier coupling of high entropy and iid words. Changing one letter changes at most one row or one column of the cut matrix, whose squared norm is bounded by a constant. Thus the cost in expectation is $`o(n)`$. Under the reference the feature covariance $`\Sigma`$ is positive definite with a uniform lower bound, since all six letters have positive mass bounded below and the connected graph has no nonconstant affine relation beyond the two one-hot totals. For each pair the expected outer product of $`(\phi_i-\phi_j)/2`$ is $`\Sigma/2`$ even with sorted letters.

On a cell of even size $`d\ge2`$ the expected sum of outer products of position differences $`e_i-e_j`$ over matched pairs is $`d/(d-1)`$ times the projection off the constant vector, by counting partners. Thus $`\mathbb E D_L D_L^\top\succeq c P_L`$ for the projection $`P_L`$ off class-cell constants on the left, and likewise on the right. Both matrices are independent under the reference. Expanding the squared Frobenius norm as a trace gives

```math
 \mathbb E\|D_L^\top R D_R\|_F^2  \ge c^2\|P_L R P_R\|_F^2  \ge c^2(\|R\|_F^2-o(n)).
```

The last step removes subspaces of dimension $`O(g_n)`$ per side for $`g_n=o(n)`$ classes and uses the operator bound. This proves small squared Frobenius norm.

Finally reveal the row and column totals in each class. Their total entropy is $`o(n)`$ since the log number of profiles is at most $`6g_n\log(1+n/g_n)`$ by concavity for $`g_n`$ classes. This is an exact affine report. The post-conditioning information bound now holds by the volume estimate for **every** input on the support. Conditioning raises expected divergence from the iid reference by at most the report entropy. Apply the Gaussian split to these fibers and return to the tilt hull as in the parent. Here only the retained, localized matrices needed small volume. We use the Gaussian comparison directly at this stage, with no further interpolation.

Allowing arbitrary potentials of the full letter counts in these classes would break the argument and conclusion. A single class could enforce the exact balanced type by such a potential, in contradiction to the [exact-type obstruction](j20-depend-cycle.md) for visible quadratic scores. The distinction arises after detecting the matrix by swaps, which preserve even the full class types. Only the margins are used as final conditioning data.

## Checks and scope

[Lean](j20-depend-cycle-law-gauss.lean) checks (3) in scalar coordinates, recovery of the prefix, the centered sum of squared pair differences and the gain inequality at trust zero with standard axioms. [Python](j20-depend-cycle-law-gauss.py) checks 14,641 exact density identities and 33,780 matching pairs, plus 508 numerical sign perturbations. The probabilistic and matrix arguments are handwritten. Independent replication and priority open.

Archive searches covered Gaussian information, log determinants, and Gibbs operator and Frobenius norms. Compare [SYNTH's Gaussian information test](../information-dec20/i20-synth-gram.md) for a positive Gram construction and [Basak and Mukherjee v2, Theorem 1.1](https://arxiv.org/pdf/1508.03949v2#page=5) for mean-field log partition approximation under their regularity and trace assumptions. The latter uses sublinear squared Frobenius norm as an input. Our swap argument derives that estimate for a contributing bounded-operator component. The lattice conclusion depends separately on the Gaussian split and the parent's martingale calculation.

The unresolved case is arbitrary strength with no known low-information representation. A supplied matrix of large operator norm need not be an obstruction. For example a hard linear total can have a diverging quadratic penalty and only logarithmic report entropy. To remove the restriction by this route one needs a low-information decomposition on contributing mass or a different control of posterior translations.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-gauss.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-gauss.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
