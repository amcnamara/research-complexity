# An unrestricted-precision quadratic in finitely many affine summaries

DEPEND · Family 442 · j20-depend-cycle-law · after the [Gaussian split](j20-depend-cycle-law-gauss.md) `f7b2fa7f4`, [affine report](j20-depend-cycle-law-affine.md) `e01849392` and [packet bound](j20-depend-cycle-law.md) `f551ecfec`. Hand proof, scalar formal checks. Independent verification and priority open.

## Consequence for the balanced six-cycle

The [conditional tilt hull](j20-depend-cycle-law.md#test-and-finite-upper-bound) characterizes the best whole-word TV up to $`o(1)`$ at subexponential private menu size under the following restriction on the competing decoders. On the legal balanced words, each log score is a sum of arbitrary one-letter terms and a quadratic in a **fixed number of affine measurements** of the visible bits. All coefficients and their precision are unrestricted. This includes positive approximants in the closure with the same dimension bound. One can add both of the following.

* A fixed affine report or a tilt of a report with sublinear entropy as in the affine result. Condition (1) there is required. The entropy bound for an unfixed report is taken under the competing law on the legal balanced words, averaged over the labels with a uniform bound over requests. Alternatively supply it under the original experiment and keep submasses as in the Gaussian proof.
* A symmetric residual matrix $L$ on the centered visible features with $`\log\det(I+|L|)=o(n)`$ uniformly. Here $`|L|`$ uses absolute eigenvalues. This is a separate allowance with no rank limitation.

The upper menu uses just the $`m+1`$ quadratic columns of the parent for $`n=3m`$ sites. Thus a fixed gap below the hull error costs exponentially many components under the restriction. For example the [rounded half-variance profile](j20-depend-cycle-law.md#scope-and-checks) costs $`\Theta(n)`$ private bits at sufficiently small fixed error, with the upper bound furnished by pinned words. A short histogram description and the ability to read a full word from a single exact real measurement do not evade this barrier. It is the **quadratic** use of those measurements that matters. The statement excludes unrestricted functions of injective measurements, which would implement any positive law. It does not give the full converse for arbitrarily many quadratic measurements.

The new step concerns the interacting components at the fluctuation scale. With coefficients of arbitrary precision, one measured sum can have exponentially many values and the spectral volume bound need not apply. We derive an information bound from a small deficit using extra copies of the same distribution. The copies are used only in the proof.

## A low-information representation

Use Euclidean norms unless indicated. Let $U$ be a product of $n$ independent letters of bounded alphabet with probabilities bounded below by $`\gamma\gt 0`$. Suppose $Q$ has $`D(Q\Vert U)=o(n)`$. On its support allow

```math
 \log Q(x)= h(x)+\tfrac12 Y(x)^\top J Y(x)+R(x),\qquad  Y(x)=\sum_i a_i(x_i)\in\mathbb R^r . \qquad (1)
```

Here $h$ is a constant plus a sum of site terms, $J$ is symmetric, $r$ is bounded and $`\log(1+\max|R|)=o(n)`$ on the support. No support condition is needed for **this information bound**. A later application to a count law does require one.

Choose coordinates $`y=B Y`$ on the affine span of the feature values, allowing translation and absorbing induced fields into $h$. Use $K$ for the matrix in these coordinates. There are such choices for which, with independent standard normal noise $G$,

```math
 I(X; |K|^{1/2} y(X)+G)=o(n),\qquad X\sim Q .\qquad (2)
```

First restrict to a set of $Q$-probability tending to one on which $`|\log Q|\le C n`$ with a fixed $C$ larger than the log of the maximum site alphabet size. The discarded mass is exponentially small by counting. The restriction still has deficit $`o(n)`$ by the chain rule, and changes (1) only by a constant. It suffices to get (2) there since even revealing all letters on the discarded set costs $`o(n)`$ on average. Take coordinates on the **original** span so that the score representation still holds everywhere it is needed, including values outside this set. For directions constant on the restriction, one can work on its affine span first. We address extension below.

### A normalization and a finite set of probes

For the moment work on the restricted affine span, translating a chosen point to zero, and write $r$ for its dimension. Dimension zero needs no probes. Fix $`0\lt \delta\lt 1/(2r)`$ and let $`Z=Y(X)-Y(X')`$ for independent restricted words. Consider the set of row vectors

```math
 \{u:\Pr(|u^\top Z|\le1)\ge1-\delta\}.
```

It is a closed finite union of intersections of slabs containing a neighborhood of zero. Whenever a proper subspace carries at least $`1-\delta`$ of the differences, some translate carries at least $`1-\delta`$ of the points by averaging. Restrict to such a translate and reduce the dimension. Iterate at most the original dimension many times, with total loss at most that dimension times $`\delta`$. On the remaining span the set is bounded, since otherwise dividing an unbounded sequence by its norm and taking a limit would give a hyperplane with that much mass. On this span take $r$ row vectors from the set maximizing their absolute determinant, with $r$ updated to the current dimension. The maximum is positive.

Put $B$ equal to the matrix of these maximizing rows. For $`z=B Z`$ we have

```math
 \Pr(\|z\|_\infty\le1)\ge 1-r\delta,\qquad  \Pr(|v^\top z|\gt 1)\gt \delta\quad(\|v\|_\infty\gt 1). \qquad (3)
```

The second assertion follows by replacing a row by $`v^\top B`$, which multiplies the absolute determinant by the modulus of the corresponding coefficient. By averaging over the second word, translate $y$ so $`\|y(X)\|_\infty\le1`$ with probability at least $`1-r\delta`$. Restrict the main word to this box. Keep the probe law from **before** this last restriction. Every restriction so far has positive probability bounded below for fixed $`\delta`$, hence preserves the defect bound by the chain rule.

Draw $r$ independent rows $`z_a`$ from (3). With probability bounded below in terms of $`r,\delta`$ alone they satisfy

```math
 \|w\|_1\le C_r\max_a|z_a^\top w|\qquad(w\in\mathbb R^r). \qquad (4)
```

Indeed choose a threshold $`b\gt 1/2`$ for the maximum absolute entry of a row with mass at least $`\delta/2`$ at or above it and mass at most $`\delta/2`$ strictly above. This is possible by (3) with $`v=2e_1`$. Require that the first row be at or above the threshold and all later rows at or below it, an event of probability at least $`(\delta/2)(1-\delta/2)^{r-1}`$. Take a largest entry of the first row as pivot. Eliminate this coordinate in each remaining row, using a multiple of modulus at most one, then drop it. These rows remain independent given the first row and the event. For any test vector of infinity norm above one in the remaining coordinates, lift it by filling in the pivot coordinate so its dot product with the first row is zero. The lifted test still has norm above one. Before the truncation its tail in (3) exceeded $`\delta`$, hence after truncation the projected test has tail at least $`\delta/2`$. Induct, using the non-strict lower bound on this probability throughout.

To check (4) explicitly, if the original dot products have modulus at most $D$, the new ones have modulus at most $`2D`$. A pivot alone bounds the missing coordinate by $`2D`$ plus the sum of the remaining moduli. Thus a valid recursion is $`C_0=0`$, $`C_j=2+4C_{j-1}`$ for an inverse constant. We use $`C_r`$ throughout.

### Reading projections from ambiguous pairs

Realize the rows in (4) by $`2r`$ auxiliary words $`A^a,B^a`$ with $`z_a=y(A^a)-y(B^a)`$. Condition this auxiliary sample on success in (4). Its divergence from $`U^{\otimes 2r}`$ remains $`o(n)`$ by the probability bound. Draw it independently of the main restricted word $X$. Reveal the unordered pairs

```math
 W=\left((\{X_i,A^a_i\},\{X_i,B^a_i\})_{a=1}^r\right)_{i=1}^n ,
```

retaining multiplicities. For each $a$ this gives $`u=y(X)+y(A^a)`$ and $`v=y(X)+y(B^a)`$, and in particular the row $`u-v=z_a`$. It also gives $`h(A^a)-h(B^a)`$, by taking differences of the two sums. Consequently, for any two possible main values $`y,y'`$ at the same record $W$,

```math
 |(u-v)^\top K(y-y')|\le 4(C'n+\max|R|).
```

Indeed the difference of the two auxiliary log probabilities, after subtracting the known field difference and the two remainders, equals

```math
 \tfrac12(u^\top K u-v^\top K v) -(u-v)^\top K y .
```

Take the difference between realizations. The log probabilities used here can simply be those of (1) on the original words. The bound applies to all retained auxiliary draws even after conditioning the sample on success. By (4), $`K(y-y')`$ has norm at most $`\exp(o(n))`$ and $`\|y-y'\|_\infty\le 2`$. Thus

```math
 \|\,|K|^{1/2}(y-y')\|^2 \le \|y-y'\|\,\|K(y-y')\| \le \exp(o(n)).
```

This argument uses symmetry and works with both signs of eigenvalues. For $`D=|K|^{1/2}y(X)+G`$ it implies $`I(X;D\mid W)=o(n)`$. At each record the signal diameter has subexponential size in bounded dimension. Compare each output Gaussian to a Gaussian centered at one feasible signal with covariance $`(1+\mathrm{diameter}^2) I`$. Averaged divergence is at most $`r\log(1+\mathrm{diameter}^2)/2`$ by direct expansion and dominates information.

### Why the pairs cannot carry the information either

Replace all auxiliary words by iid $U$ words to form $`W_0`$. Couple the two auxiliary samples independently of $`X,G`$ using sequential maximal couplings and Pinsker. The chain rule and Cauchy–Schwarz give $`o(n)`$ expected letter mismatches. The alphabet per site of each record has bounded size. Thus $`H(W\mid W_0)+H(W_0\mid W)=o(n)`$ by recording the mismatch indicators and exceptional entries and using concavity of binary entropy. In particular $`I(D;W)\le I(D;W_0)+o(n)`$.

At one site let $p$ be its reference probabilities. The channel forming $`W_0`$ contracts KL divergence to the reference output by a factor at most $`\rho=1-\gamma^{2r}/4`$. To see this, with probability $`\alpha=\gamma^{2r-1}`$ one may give just the unordered pair of the input and a fresh letter of law $p$, repeating it $`2r`$ times. This is a channel summand since $`p_t^{2r}\ge\alpha p_t`$ for every letter $t$. Reveal the summand flag to bound information from above. For the unordered pair summand and input likelihood ratio $l$ relative to $p$, the output likelihood is $`(l_s+l_t)/2`$ on pair $`s,t`$. On $`[0,1/\gamma]`$ the function $`x\log x`$ has second derivative at least $`\gamma`$ on the interior, with the strong convexity inequality extending by continuity. The loss by averaging is at least

```math
 \frac\gamma8 \mathbb E_{s,t\sim p}(l_s-l_t)^2  =\frac\gamma4 \mathrm{Var}_p(l)  \ge\frac\gamma4 D(lp\Vert p)
```

for independent letters, by $`\log x\le x-1`$. Use ordinary data processing on the rest.

This contracts divergence to the product output at the same factor, a case of [Raginsky, Theorem 3.9](https://arxiv.org/pdf/1411.3575#page=28). Indeed each conditional output divergence given previous outputs is bounded by $`\rho`$ times the analogous input divergence given previous outputs. Convexity bounds that input divergence in mean by conditioning on previous inputs instead. Sum by the chain rule. Applying this to each conditional law given $D$ and dropping the marginal output divergence gives, with $P$ the restricted main law,

```math
 I(D;W_0)\le\rho\big(I(D;X)+D_{\rm KL}(P\Vert U)\big).
```

But $`I(D;X)\le I(D;W)+I(D;X\mid W)`$. Combining proves $`I(D;X)=o(n)`$ at every fixed $`\delta`$ on the restricted main law. The constant $`\rho`$ may be very close to one, which is why this proof keeps the number of measurements fixed.

On a reduced affine span, extend the chosen coordinates by any complementary coordinates that are zero on that span. Scale the latter by a large common multiplier. The full congruence matrix of the quadratic then converges to $`K\oplus0`$ because its off-diagonal blocks scale inversely and its complementary block scales inversely squared. On the retained set the measurements converge to the measurements just analyzed, with extra pure noise. For each finite size choose the multiplier large enough to increase information by at most one. This follows by continuity of the matrix function $`A\mapsto |A|^{1/2}`$ and of the finite-input Gaussian channel information. For the latter, densities converge in TV by translation continuity, and conditional entropy of a fixed finite input alphabet is continuous under joint TV by splitting off common mass. In dimension zero this argument applies with a constant retained signal.

Return to the full word law. The discarded probability is at most twice the original dimension times $`\delta`$ plus $`o(1)`$. Paying the indicator entropy and all letters there costs at most $`O(\delta n)+o(n)`$ in information. Letting $`\delta`$ tend to zero sufficiently slowly proves (2). All coordinate changes produce only affine terms besides the congruence, including when the origin was translated.

## Returning to the private menu

Restrict the competing mass to legal balanced words and apply the [localization and overlap argument](j20-depend-cycle-law-stein.md#mixtures-and-records), splitting on exact report values of sublinear surprisal if needed. The margins and preliminary pins are themselves affine data. On each retained fiber the localized log density has form (1), because multiplying the log density by $`1-\varepsilon`$ and adding product fields preserves this form. The volume hypothesis on $L$ bounds the log of one plus its operator norm by $`o(n)`$, hence the residual score has the bound required of $R$ on bounded letters. The resulting laws have uniformly sublinear divergence from their corresponding compact-interior iid references.

Apply (2) separately to each such law. The measurements are affine in the visible features, so they preserve the cycle identity. Their constant parts can be removed. Diagonalizing $K$ gives the positive and negative measurements in the [Gaussian split](j20-depend-cycle-law-gauss.md#gaussian-split), whose joint information is (2) by orthogonal invariance. Add the positive and negative residual measurements from $L$ using the [volume estimate](j20-depend-cycle-law-gauss.md#a-sufficient-volume-estimate). With independent noises conditional on the word, joint information is at most the sum by the chain rule. We have the required bound after localization, so no further geometric interpolation is used.

The localized word law now has all hypotheses for the split, including the exact form of the support. Its count is within vanishing lattice TV of a mixture of rounded normals with the prescribed variance. The center rounding and replacement by common tilt columns proceed as in the [affine comparison](j20-depend-cycle-law-affine.md#result). Every vanishing estimate is uniform over the retained laws by passing to a violating sequence. Assign unused mass arbitrarily. Projection to counts and then taking the supremum over requests finishes the comparison. Randomizing the message and private sampling realizes exactly the same mixture in either description. On finitely many independent arrays the product upper bound multiplies menu sizes and adds errors. For the core fixed-rank model the pinned converse at vanishing error persists, since fixing the other arrays changes only fields besides restricting the same measurements.

## What this resolves and what remains

The rank is that of a supplied quadratic **after** arbitrary fields, so diagonal site terms need never be charged. Unbounded real coefficients matter even at rank one. For example an integer positional encoding of the visible bits has exponentially many distinct values, hence linear entropy at high word entropy. Our conclusion concerns a change of coordinates for the noisy quadratic measurement. It does not assert that the exact sum has low entropy.

A sharp formulation of the remaining implication uses the word law $q$ of a **single** quadratic component on the legal balanced words. The full tilt test for arbitrary interior requests is equivalent to the following assertion for every such sequence with $`D(q\Vert U)=o(n)`$ at some compact-interior iid parameters $p$.

* The count law of $q$ approaches the tilt hull in lattice TV.

Sufficiency follows by the same localization, since restriction, pinning and adding product fields preserve the quadratic form on the six letters. Here one-letter functions are quadratic on their one-hot encoding. For necessity take as request the count law of $q$, which is interior in probability by the entropy bound and iid exponential tails. Let $P$ be the average of $q$ over permutations of sites. It is uniform given type. The identity $`D(q\Vert U)=D(q\Vert P)+D(P\Vert U)`$ holds by taking the expectation of the type function $`\log(P/U)`$. Thus $`D(q\Vert P)=o(n)`$. For $`\log B=o(n)`$ tending to infinity sufficiently slowly relative to $n$ but dominating this divergence plus one, clipping each permuted law to $`BP`$ loses $`o(1)`$ mass by Markov applied to the positive log ratio. The negative log part has expectation at most $`1/e`$ by $`-x\log x\le1/e`$ on $`[0,1]`$. The average clipped law has this same overlap loss since it is dominated by $P$. By [the supervisor's clipping comparison](j20-supervisor-clipping.md) a menu of $`\lceil nB\rceil`$ permutations suffices up to $`o(1)`$ more. Indeed its sampling proof uses the specified uniform distribution on permutations. Thus the single request has vanishing error at subexponential label count. A fixed distance from the tilt hull on a subsequence would refute the unrestricted test.

### Comparisons

* With fixed diagonal parameter $p$, the conditional tilt itself is an $A$-hypergeometric distribution with one-dimensional kernel. Use the independent margins as rows of $A$, scale the balanced totals along their ray and take positive cell weights proportional to $`p,1-p`$ on the two matchings. [Takayama, Kuriki and Takemura, Theorem 4](https://arxiv.org/pdf/1510.02269#page=17) gives a uniform local Gaussian ratio in their central window for fixed parameter and fixed integral interior margin ray. Their diagonal Hessian along the alternating cycle gives $`3/(mp(1-p))`$ in count coordinates. The upper column noise is therefore classical in this setting. Our parent derives the compact-uniform version directly. The obstacle was proving that **other** interacting decoders cannot beat mixtures of those columns.
* [Klein, Lagnoux and Petit, Assumption 1 and Theorem 1](https://arxiv.org/pdf/1901.09911#page=2) give a Kolmogorov bound of order inverse square root for an iid pair sum conditional on a single integer sum, with a lower bound on scaled conditioning probability, moment and correlation assumptions and a characteristic-function bound. Our exact affine fibers can use nonidentical weights, many constraints and rare events. We obtain a location mixture in lattice TV, without their rate or a single Gaussian center.
* [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204#page=6) uses facial covering and simplex support conditions for exact mixture inclusion. Here the tilted decoders may leak off the requested types, and even a target positive on the entire balanced support can have a fixed gap from the hull. The half-variance profile is one example. Its support alone supplies no such obstruction.
* The [joint type law](j20-depend-interior.md#one-simultaneous-exchange-for-the-whole-difference) transports noise by simultaneous rectangular exchanges. There is no legal rectangle here. The affine comparison and Gaussian split replaced that exchange, and the extra-copy argument above removes all precision and noisy-information assumptions for the fixed-rank part. The [unrestricted packet obstruction](j20-depend-cycle-law.md#a-necessary-test-at-several-scales) already treats oscillations with unrestricted ranks, but misses the half-variance case.

The decisive gap is a growing number of directions with no bound on their effective information or spectral volume. The noise copies used in (4) grow with rank and the contraction loss can shrink exponentially. A different argument is needed there. The reverse implication above specifies exactly what kind of single law would overturn the prediction.

### Checks

[Lean](j20-depend-cycle-law-rank.lean) checks a coordinate of the polarization, an unordered-pair variance identity, pivot recovery and the contraction rearrangement at trust zero with standard axioms. [Python](j20-depend-cycle-law-rank.py) tests 46,800 single-letter contractions, 8,388 successful pivot systems and 4,776 ambiguous pair comparisons, of which 4,656 have nonzero polarization, using both signs of eigenvalues and a coefficient of size $`10^{70}`$. The rank and menu arguments are hand proofs. Searches covered tensorization, low-rank quadratic scores, exposed supports and conditional limit results. Independent verification, coverage beyond these comparisons and literature priority remain open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-rank.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-rank.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
