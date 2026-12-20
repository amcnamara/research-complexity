# A square-root threshold for shifting products of three or more signs

MIX · `j20-mix-shifts` · Start `50c4c5502`. Parents [all Walsh profiles](j20-mix-walsh.md) at `50c4c5502`, [power estimate](j20-mix-profile.md) at `f9abf67f5` and [triple entropy bound](../information-dec20/i20-mix-positive.md) at `5fc541532`. Handwritten proof with partial Lean and finite checks. Independent review and priority open.

## Decision

Take $n$ disjoint triples of signs and write $`T=n^{-1/2}\sum_i x_{i1}x_{i2}x_{i3}`$. Let $`P_n`$ be uniform $`U_n`$ tilted by $`f(T)`$ and normalized, for a fixed bounded nonnegative Borel function continuous almost everywhere under standard normal $`\gamma`$, with $`\gamma f\gt0`$. A mixture draws one hidden label and then a pairwise Gibbs law on the full visible cube. All fields, graphs, interactions, strengths and limits are allowed, separately per label. Sampling and precision are free.

For **every** budget $`M_n\ge1`$ with $`\log M_n=o(\sqrt n)`$, optimal whole-word TV error tends to

```math
 \frac12\int \left|\frac{f(t)}{\gamma f}-1\right|\,d\gamma(t). \qquad (1)
```

Uniform alone achieves this limit. Even label entropy $`o(\sqrt n)`$ suffices for the converse. The same conclusion holds on replacing triples by disjoint blocks of any fixed size $`d\ge3`$, with $T$ the normalized sum of the full products. A bounded positive example below has minimum $`\log M=\Theta(\sqrt n)`$ at TV error $`1/10`$. This gives a regime in which the order matters despite the common subexponential profile formula.

## Reduction to a single component

The central assertion is that **every** sequence of individual pairwise laws $q$ with $`D(q\Vert U_n)=o(\sqrt n)`$ has $`T\Rightarrow\gamma`$. No initial tightness or moment convergence is assumed. We use divergence in nats.

To see why this suffices, start with arbitrary proposals of label entropy $`H=o(\sqrt n)`$. The target density is uniformly bounded for large $n$ by the ordinary CLT. Put $`b_n=1+D(P_n\Vert U_n)+H`$ and use [geometric interpolation with uniform pooling, (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) with $`\delta=(b_n\sqrt n)^{-1/2}`$. The TV increase is at most $`\delta b_n=o(1)`$ and the resulting deficit at most $`1/\delta=o(\sqrt n)`$. The new label entropy is at most $`H+\log2`$. Thus even the **average component** deficit is $`o(\sqrt n)`$ by the entropy chain rule. Discard a vanishing total label probability by Markov so that all remaining individual deficits are uniformly $`o(\sqrt n)`$. The central assertion applies uniformly there by subsequence selection. Therefore the new proposal statistic converges to $`\gamma`$. The target statistic converges to the tilted normal. Data processing and weak lower semicontinuity of TV prove the lower bound. For uniform as proposal the word TV is exactly the mean absolute difference of the two densities against $`U_n`$, divided by two. The CLT gives (1).

The [earlier entropy inequality](../information-dec20/i20-mix-positive.md#result) already bounds the signed triple mean in this regime. A symmetric mixture of positive and negative shifts could have mean zero. We need the full law.

## A replacement lemma for two independent vectors

Let $`X,Y`$ be independent vectors organized into at most $n$ blocks each. Their deficits against independent fair bits are $`d_X,d_Y=o(\sqrt n)`$. Within either vector allow all dependence. At each block $i$ use any fixed nonempty set of its bits on each side, with sign products $`p_i(X),q_i(Y)`$. For fair independent vectors $`U,V`$ there is a coupling such that

```math
 \mathbb E\left|\sum_i p_i(X)q_i(Y)-\sum_i p_i(U)q_i(V)\right| =o(\sqrt n). \qquad (2)
```

The same coupling works for any fixed finite collection of these sums. It also works for conditional independent sides when the deficits meet the bounds in expectation. The uniform vectors then have their joint uniform law given the conditioning data.

To prove this, expose $X$ in block order. Given the past use a maximal coupling of the next conditional block with a fresh uniform block, independently of $Y$. If $`h_i`$ is its conditional divergence, the mismatch chance is at most $`\sqrt{h_i/2}`$ and $`\sum_i\mathbb E h_i=d_X`$. Let $`a_i`$ be the conditional mean of $`p_i(X)-p_i(U)`$ given the coupled past, and $`\xi_i`$ the remaining martingale difference. Then

```math
 \mathbb E\sum_i a_i^2\le2d_X,\qquad \mathbb E\sum_i\xi_i^2\le 4\sqrt{nd_X/2}. \qquad (3)
```

The first bound uses the range two of the sign. The second uses squared error at most four on a mismatch and Cauchy–Schwarz. Conditional on $Y$, weighting the $`\xi_i`$ by the fixed signs $`q_i(Y)`$ preserves the martingale variance bound.

For any deterministic vector $a$, under fair bits the $`q_i`$ are independent signs. The exponential moment of $`|\sum_i a_i q_i|`$ at parameter $`t\gt0`$ is at most $`2e^{t^2\|a\|^2/2}`$. By the entropy inequality and optimization over $t$,

```math
 \mathbb E_Y\left|\sum_i a_i q_i(Y)\right|\le \|a\|\sqrt{2(d_Y+\log2)} .
```

This also applies given the random drift vector because its construction is independent of $Y$. Averaging bounds the drift cost by $`2\sqrt{d_X(d_Y+\log2)}=o(\sqrt n)`$. The centered cost is at most $`2(nd_X/2)^{1/4}=o(\sqrt n)`$ by (3). Replace $Y$ on its side independently in the same way, now testing against fair $U$. The conditional version follows by Cauchy–Schwarz and Jensen on these bounds. This proves (2). In particular no covariance or mean assumption is needed beyond the two entropy budgets.

## One mask, two different ways to evaluate its contribution

Draw independent $`X,Y`$ from the **same** low-deficit component $q$. Reveal the sign mask $`z_{ij}=X_{ij}Y_{ij}`$. Call block $i$ crossed if its $d$ mask signs are not all equal. Write

```math
 C=n^{-1/2}\sum_{i\ \mathrm{crossed}}\prod_{j=1}^d X_{ij},\qquad b=2^{d-1},\qquad a=b-1,\qquad e=\mathbf1_{\{d\ \mathrm{even}\}} .
```

Under a uniform mask the crossing probability is $`a/b`$ independently per block. As in [the one-mask proof](j20-mix-band.md#from-overlap-to-one-product-distribution), the mask deficit plus the mean conditional first-word deficit equals $`2D(q\Vert U_n)=o(\sqrt n)`$ by a bijection of two words. Thus the actual crossing fraction tends in probability to $`a/b`$ by Hoeffding and binary data processing.

**Given the mask**, the first word factors across the agreeing and differing sites. Indeed the product of scores in probability scale has log score with each quadratic coefficient multiplied by $`1+z_i z_j`$ where the two indices here denote sites. Opposite mask signs cancel. This holds by continuity on positive masks for limits. This is the overlap division of [Houdayer, section 2.1](https://arxiv.org/pdf/cond-mat/0101116v3#page=2) used in [the earlier triple proof](../information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask).

Each crossed product has a nonempty fragment on either side. Keep just these sites in the conditional product and apply (2) to the fragments, with the mean conditional deficit bound above. Fair replacement gives independent fair signs on the crossed blocks. Consequently

```math
 C\ \Rightarrow\ N(0,a/b). \qquad (4)
```

**Without conditioning on the mask**, for every proper nonempty even-cardinality subset $`J\subset[d]`$ put

```math
 M_J=n^{-1/2}\sum_i\prod_{j\notin J} X_{ij}\prod_{j\in J}Y_{ij},\qquad R=\sum_J M_J .
```

There are $`a-e`$ such subsets. The sum of the even Walsh characters on the mask of a block is $b$ when all signs agree, zero otherwise. It equals half the sum of the two products $`\prod_j(1+z_{ij})`$ and $`\prod_j(1-z_{ij})`$. Multiply by the first word's block product. The empty subset gives that product, and for even $d$ the full subset contributes the second word's product. Subtracting internal blocks gives the identity suggested by the supervisor,

```math
 bC=aT(X)-eT(Y)-R . \qquad (5)
```

Now condition **only on** $`T(X),T(Y)`$. The words are independent under this conditioning. The average deficit on each side increases by at most $`\log(n+1)`$, as each statistic has at most $`n+1`$ values. Apply (2) simultaneously to all the mixed terms. Each replacement is a sum of fair Walsh products of the two fresh blocks, independent of the two revealed statistics. At one block the distinct products are centered and orthogonal. Thus the replacement sum for $R$ tends to $`N(0,a-e)`$, while the mean absolute difference from $R$ tends to zero. No independence of the original mixed terms is asserted.

Let $`L=aT(X)-eT(Y)`$. For every fixed $t$, (5) now yields

```math
 \mathbb E e^{itbC}=(\mathbb E e^{itL})e^{-(a-e)t^2/2}+o(1).
```

By (4) the left side tends to $`e^{-ab t^2/2}`$. Division by a nonzero factor gives

```math
 L\ \Rightarrow\ N(0,ab-(a-e))=N(0,a^2+e). \qquad (6)
```

For triples, $`4C=3T(X)-R`$ with three mixed terms and (6) gives $`3T(X)\Rightarrow N(0,9)`$. For every odd order $`d\ge3`$, simply divide by $a$.

## Even orders and escape

If $`d\ge4`$ is even, then $`a\gt1`$. The reversed expression $`L'=aT(Y)-T(X)`$ has the same distribution as $L$. Both are tight and $`(a^2-1)T(X)=aL+L'`$, so $`T(X)`$ is tight as well. For a subsequential limit with characteristic function $`\varphi`$, independence of the original two copies and (6) give

```math
 \varphi(at)\overline{\varphi(t)}=e^{-(a^2+1)t^2/2}.
```

Write $`r(t)=\varphi(t)e^{t^2/2}`$. Then $`r(at)\overline{r(t)}=1`$, hence $`r(a^2t)=r(t)`$. Iterating toward zero and using continuity gives $`r(t)=1`$ everywhere. This proves the central assertion for even orders. At $`d=2`$ one has $`a=1`$, so neither inversion works. Indeed the pairwise tilt by $`e^{cT}`$ yields a translated normal for any fixed $c$, at bounded deficit.

## Explicit cost separation

For all fixed $`d\ge3`$ use the positive bounded continuous profile

```math
 f(t)=\min\left(e^{t-1/2},e^{7/2}\right).
```

The limiting tilted law is within $`e^{-9/2}`$ in TV of $`N(1,1)`$. Before renormalizing the clipped density loses at most the shifted normal probability above four, bounded by $`e^{-9/2}`$ via the exponential moment. Renormalization preserves at least the unclipped common mass. The TV between $`N(1,1)`$ and $`N(0,1)`$ is $`2\Phi(1/2)-1\gt0.3`$, where $`\Phi`$ is the standard normal distribution function. Thus (1) is strictly above $`1/10`$.

A single shift by one in the full product coordinate, leaving all other Gaussian coordinates unchanged, has limiting error below $`1/10`$ in the [joint Walsh comparison](j20-mix-walsh.md#producing-all-the-shifts-at-once). Its sparse block construction gives $`\log M=O(\sqrt n)`$ at that tolerance. Conversely any subsequence with label entropy $`o(\sqrt n)`$ contradicts (1). Hence both the minimum entropy and minimum log count at TV $`1/10`$ have order $`\sqrt n`$.

## Verification

The prior [simultaneous expansion](j20-mix-walsh.md#accounting-for-products-of-higher-order) left a record shift even when the fraction of exposed blocks vanished. Here the mixed sums are replaced jointly with both original totals kept as records. The entropy argument in (3) concerns the drift of each fragment and its centered remainder, beyond just the total number of bit errors. No bound on a tail moment of the original totals was used.

[Lean](j20-mix-shifts.lean) verifies (5) on a single triple, the variance subtraction, inversion for tightness and complex two-step phase recovery. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound` for all four declarations. The general character identity, coupling, entropy estimates and convergence arguments are handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-shifts.py` with NumPy. The [checks](j20-mix-shifts.py) verify the mask expansion on 1,016 masks at orders three through nine, 56 fragment couplings with rational mass, the phase exception at order two, and 484 recovery identities. Numerical binomial comparisons at $`n=1024`$ give target TV about 0.38270 to uniform and 0.00029 to the exponential tilt, before approximating the latter by legal components.
