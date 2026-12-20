# When a collective statistic is cheap to impose

Coordinator argument, second information window. This builds on the [population-count deduction](../2026-12-20-information-literature.md#depend--population-counts-and-k-pairwise-models-in-retinal-neuroscience), the [centered-count example](j20-depend.md) and the [product contrast inequality](../information-dec20/i20-mix-order.md#product-lemma), independently reviewed [here](../information-dec20/i20-check-order.md). New deductions below are handwritten and await independent review. No empirical claim or priority claim follows.

## The price of a level set

Let $`L_\epsilon(P)`$ be the smallest number of visible pairwise Gibbs laws, allowing limits, whose mixture comes within total variation $`\epsilon`$ of $P$. Allow any edges, strengths and mixing weights, with no latent variables except the component label. This prices representation. Training, sampling and numerical precision are separate questions.

Fix a quadratic log weight $Q$ on binary words and a statistic $T$ with $M$ attainable values. For a value $t$ let $`R_t`$ be the law proportional to $`\exp Q`$ on the level set $`T=t`$, zero elsewhere. For a potential $f$ let $`P_f`$ be proportional to $`\exp(Q+f(T))`$. Then

```math
\max_t L_\epsilon(R_t)
\ \le\ \sup_f L_\epsilon(P_f)
\ \le\ \sum_t L_\epsilon(R_t)
\ \le\ M\max_t L_\epsilon(R_t). \qquad (1)
```

For the upper bound mix conditional approximations with the actual masses of the levels. Errors average. For the lower bound send the potential on the desired level to positive infinity. The set of mixtures with at most a fixed number of components is compact, since we include limits on a finite cube. Thus a uniform bound at tolerance $`\epsilon`$ passes to the limiting target. The statement is about the **worst potential**. A single law can avoid paying for its rare levels.

Consequently for polynomially many levels, a uniform polynomial bound over potentials is equivalent to a uniform polynomial bound for imposing each level on that background. For a positive law this also applies when the pairwise parameters themselves change with the level, taking the relevant background on each level. A nonnegative quadratic penalty vanishing exactly on a level set makes it cost one in closure. Affine statistics admit the squared-distance penalty. A partition of a level into a polynomial number of such pieces still suffices. This gives a geometric sufficient test beyond linear measurements.

At fixed error, one can discard levels with combined probability at most $`\eta`$, paying at most $`\eta`$ extra TV after renormalization. Thus the effective number of needed values can be much smaller than the range.

## One statistic with few values can still be expensive

Fix an interaction order $`d\ge3`$, $`0\lt\rho\lt1`$ and $`n=(d+1)m`$. Split the bits into $m$ groups, each containing a pair $`u,v`$ and $`d-1`$ other bits $`z_j`$. Write

```math
 h=(u-v)(-1)^{\sum_j z_j},\qquad H=\sum_{i=1}^m h_i,\qquad K=\sum_{j=1}^n x_j .
```

Let $U$ be uniform and give the second distribution $P$ density $`\prod_i(1+\rho h_i)`$ relative to $U$. It is strictly positive. Since $`h\in\{-1,0,1\}`$ and $`h^2=(u-v)^2`$,

```math
\log P(x)=\text{constant}+\tfrac12\log(1-\rho^2)\sum_i(u_i-v_i)^2
+\lambda H(x),\qquad
\lambda=\tfrac12\log\frac{1+\rho}{1-\rho}.
```

This is a quadratic background and **one integer statistic with exactly $`2m+1`$ values**, with a linear potential. Its log density has degree exactly $d$.

* Every marginal on fewer than $d$ bits is the same under $P$ and $U$. In one block, averaging out any unobserved $`z_j`$ kills $h$. If every $`z_j`$ is observed, fewer than $d$ observed bits leave both $u,v$ unobserved, so the swap kills $h$. Apply independence across blocks.
* The entire population-count histogram is the same, even jointly for the vector of separate block counts. Swapping $u,v$ preserves each count and negates $h$, so the perturbation sums to zero on each count level.
* The residual contrast is directly observable. Under $U$ the conditional mean of $H$ given $`K=k`$ is zero. Under $P$ it is $`m\rho\,2k(n-k)/(n(n-1))`$. To see this, fix each unordered pair and all other bits. The orientation average of each factor is one and the perturbed average of $`h_i`$ is $`\rho(u_i-v_i)^2`$. The uniform conditional chance of a split pair is the displayed fraction.

Thus even for $`d=4`$ all triples and the full count law can agree while the two distributions require radically different mixture sizes.

## Hardness survives a broad class of count potentials

For any distribution $`\pi`$ on counts, form $`P^\pi`$ and $`U^\pi`$ by giving the count law $`\pi`$ and preserving the respective conditional laws. They still match on the histogram. Matching of all low-order marginals above is asserted only before this reweighting.

Let $`0\lt\delta\lt1/2`$, and let $`\eta`$ denote the mass outside $`[\delta n,(1-\delta)n]`$ under $`\pi`$. For any mixture $R$ of $L$ visible laws with factors of order at most $`d-1`$,

```math
1-\mathrm{TV}(P^\pi,R)\le \eta+(n+1)\sqrt L\,e^{-cn},\qquad
c=\frac{(1-\rho)\delta^{d+1}}{(d+1)2^{d+1}}
\left(1-\frac1{\cosh(2^{d-2}\lambda)}\right)\gt0. \qquad (2)
```

**Proof.** For each interior count $k$, start from independent Bernoulli bits with parameter $`a=k/n`$. Apply the same density $`\prod_i(1+\rho h_i)`$, giving a product of blocks $`P_a`$. The swap preserves Bernoulli mass at fixed count, so the count law is binomial, its mass at its mode $k$ is at least $`1/(n+1)`$, and the conditional at $k$ is exactly that of $P$.

In every block fix $`v=0`$ and vary $u$ and the $`d-1`$ other bits. The face has minimum cell mass at least $`(1-\rho)\delta^{d+1}`$ and absolute alternating log contrast $`2^{d-1}\lambda`$. Indeed the product base and quadratic terms cancel, and the half-face where $`u=1`$ contributes with one sign. The product inequality cited above gives affinity $`\mathcal A(P_a,R)\le\sqrt L\,e^{-cn}`$, even allowing arbitrary cross-block terms of the stated orders.

Restricting the affinity sum to count $k$ and dividing by $`\sqrt{P_a(K=k)}`$ bounds $`\mathcal A(P(\cdot\mid K=k),R)`$ by $`\sqrt{(n+1)L}\,e^{-cn}`$. Here $R$ stays **unconditioned**. Bound overlap outside the interior by $`\eta`$. Inside, sum the conditional affinity bounds with weights $`\sqrt{\pi_k}`$. Their sum of weights is at most $`\sqrt{n+1}`$ by Cauchy–Schwarz, proving (2).

In particular, if interior mass exceeds the TV tolerance by a fixed positive amount, exponentially many components are required. In contrast $`U^\pi`$ always costs at most $`n+1`$ pairwise components. As a boundary check, concentrating entirely at count zero makes both laws identical point masses. If $`\min(K,n-K)=o(n)`$ in probability, a subexponential number of point masses suffices at vanishing TV by truncating to a suitable shrinking fraction of the two tails and counting words.

### A matched fourth-order comparison

Set $`d=4`$. Multiply **both** original laws by the same centered weight $`2^{-(K-\lfloor n/2\rfloor)^4}`$ and normalize. Both now have log degree four and exactly the same centered-count law. Its exterior mass tends to zero for every fixed interior fraction by the [centered tail bound](j20-depend.md#centered-counts). At each fixed positive TV error below one, the easy law has bounded mixture size independent of $n$ by retaining finitely many central counts. The other requires exponentially many components even with three-site factors. In both laws all singleton log odds have uniformly bounded mean absolute value since the centered count has uniformly bounded third moment and the additional log perturbation changes by a bounded amount per bit.

The fourth-order coefficients on each set of four sites are also bounded away from zero in both examples if $`8\lambda\lt24\log2`$. The common centered potential contributes $`-24\log2`$ and the disjoint perturbation adds at most $`8\lambda`$ in magnitude. Thus a dense collection of strong fourth-order coefficients and the entire collective count histogram together still miss the distinction.

After centering, **all marginal TV differences through order three are uniformly $`O(1/n)`$**. Fix an event on at most three bits and let $J$ be the union of their entire five-bit blocks, so $`r=|J|\le15`$. At count $k$ the probability difference is the expectation under the uniform slice of the event indicator times $`\prod_{i:\,B_i\subseteq J}(1+\rho h_i)-1`$, where $`B_i`$ denotes block $i$. Untouched factors integrate to one by independent swaps, even on the slice. The integrand is bounded by eight in magnitude and has zero mean under independent fair bits by the exact marginal identity. Sampling the $r$ bits with replacement from the slice changes their law by TV at most $`\binom r2/n`$ by the collision union bound. Replacing the resulting independent bias $`k/n`$ by one half costs at most $`r|k/n-1/2|`$ more by coupling. Average over the shared count, whose mean absolute displacement from half the length is bounded. This is a small-marginal statement. The global TV gap tends to one by (2).

### Which levels are hard?

For the original $P$, any event $E$ of positive probability satisfies

```math
\mathcal A(P(\cdot\mid E),R)\le
\frac{\mathcal A(P,R)}{\sqrt{P(E)}}.
```

The direct product bound at $`a=1/2`$ gives $`\mathcal A(P,R)\le\sqrt L\,e^{-cn}`$. For any statistic with $`M=\exp(o(n))`$ possible values, all but at most $`M e^{-cn}`$ target mass lies on levels of probability at least $`e^{-cn}`$. Each such conditional law requires exponentially many components at fixed error. This applies to $H$ itself. A low-range summary may specify which constraint is active while leaving an expensive conditional distribution.

## Checks and open question

[Exact enumeration](j20-collective.py) checks 3,876 marginal cells, 51 count bins and 18 tilted face ratios for the fourth-order construction. [Lean](j20-collective.lean) checks the swap identities and the TV recombination inequality on finite spaces. Both declarations use standard axioms at trust zero. The asymptotic argument uses the previously reviewed product bound. A useful next question is whether a checkable condition on a statistic's level sets predicts polynomial cost uniformly over quadratic backgrounds, beyond the sufficient quadratic-penalty and partition tests.

```sh
python3.13 -B metrics/information-dec20b/j20-collective.py
file="$PWD/metrics/information-dec20b/j20-collective.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
