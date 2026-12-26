# One comparison around a reusable count

MIX · cr-steered-threshold · candidate hand derivation

Fix a mask and duration. Its fresh physical count $Y$ is Poisson with unknown mean $`\mu=\sum_{i\in A}q_i`$, $`0\le q_i\le1`$. Independent earlier singleton counts of means $`q_i`$ sum on this mask to another Poisson draw $K$ of mean $`\mu`$. Mask selection is independent of these auxiliary counts given the input and the earlier design data. The application charges every singleton even when its label never contributes. Ignore the complement. Empty queries have known result.

Take a ceiling $`m\in\{1,2,\ldots\}\cup\{\infty\}`$ on the permissible positive integer threshold. Write $`a(y)=\min(y,m)`$. We want the *mean* of $Y$ with variance at most $`C\mu`$ and expected shot count $`O(1+\mu/m)`$ after paying for calibration. A final linear combination does not require exact simulation of the law of $Y$.

## A random threshold

On seeing $`K=k`$ put $`b=a(k)`$, $`s=\sqrt{k+1}`$. Choose a fair sign and, independently, a nonnegative integer $r$ with probabilities

```math
 p_r=\frac{s}{(s+r)(s+r+1)}
     =\frac{s}{s+r}-\frac{s}{s+r+1}.
```

The probabilities sum to one. For example take $`\lfloor sU/(1-U)\rfloor`$ for a fresh uniform $`U\in[0,1)`$. Choose **before** observing the new count.

| Sign | Threshold $h$ | Output $Z$ |
|---|---|---|
| plus | $`b+r+1`$ | $`b+(2/p_r)\mathbf 1_{\{Y\ge h\}}`$ |
| minus | $`b-r`$ | $`b-(2/p_r)\mathbf 1_{\{Y\lt h\}}`$ |

When $`h\le0`$ or $`h\gt m`$, output $b$ and skip the shot. Above the ceiling this implements comparison to $`a(Y)`$ even if the physical count would be larger. In the analysis sample a latent $Y$ also on a skip.

Given $`Y=y,K=k`$, exactly the radii $`0\le r\lt D=|a(y)-b|`$ on the appropriate side contribute. Each contributes one in absolute expectation. Hence

```math
 \begin{aligned}
 \mathbb E[Z\mid y,k]&=a(y),\\[0pt]
 \mathbb E[(Z-b)^2\mid y,k]
 &=2\sum_{r=0}^{D-1}p_r^{-1}
 =2sD+2D^2+\frac{2(D^3-D)}{3s}. \qquad (1)
 \end{aligned}
```

In particular $`\mathbb E[Z\mid K]=\mathbb E a(Y)`$ for **every** center. For the variance average over the pilot. Let $`V=Y-K`$. Since $`D\le |V|`$, $`\mathbb E V^2=2\mu`$ and

```math
 \mathbb E V^6=2\mu+60\mu^2+120\mu^3,\qquad
 \mathbb E\frac1{K+1}=\frac{1-e^{-\mu}}{\mu}\quad(\mu\gt0),
```

Cauchy gives $`\mathbb E sD\le\sqrt{(1+\mu)2\mu}`$ and $`\mathbb E D^3/s\le\sqrt{\mathbb E V^6/\mu}`$. The sixth moment follows by expanding $`\exp(2\mu(\cosh t-1))`$ at zero. Both bounds are $`O(\mu)`$ for $`\mu\ge1`$. For $`\mu\le1`$ bound $s$ by $`1+K`$ and $D$ by $`Y+K\sim\mathrm{Pois}(2\mu)`$. Its first three raw moments are $`O(\mu)`$, including at zero. Consequently

```math
 \mathbb E\mathrm{Var}(Z\mid K)\le \mathbb E(Z-b)^2\le C\mu . \qquad (2)
```

This solves the case $`m=\infty`$. A very bad fixed center can give very large conditional variance. The point of (1) is that reusing the center creates no shared **mean** error.

## A finite ceiling

For $`m\lt\infty`$ use a second independent table of singleton counts, also paid for in advance. Sum its entries in the mask to obtain $`Q\sim\mathrm{Pois}(\mu)`$. Independently assign each label in the mask uniformly to one of

```math
 g=1+\lfloor64Q/m\rfloor
```

bins. Denote their true intensities by $`\mu_j`$. On each nonempty bin perform the preceding comparison using the sum of the **first** table restricted to that bin. In addition, with independent probability $`1/m`$, obtain a fresh exact $`Y'_j\sim\mathrm{Pois}(\mu_j)`$ using only clicks on subsets of that bin. Add $`m(Y'_j-m)_+`$ on this event and zero otherwise. Use independent coins and observations in every bin and repetition. Sum the bin outputs.

The exact auxiliary draw uses [cr-click, learning how finely to split and sequential composition](../cr-click/conversion.md#learning-how-finely-to-split), revision `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c`. It takes $`O(1+\mu_j)`$ expected same-duration shots, including learning the split, for arbitrary intensities in the stated box. These are legal bipartitions since each original mask is inside one proper cell. Thus the comparison and the correction together use at most $`C(g+(g+\mu)/m)`$ expected shots given the split, or $`O(1+\mu/m)`$ averaged over $Q$.

Conditional on **both** tables and the split, the output mean is exactly $`\sum_j\mu_j=\mu`$ by (1) and $`Y=\min(Y,m)+(Y-m)_+`$. Given just the second table and split, the first table has its original law. By (2) the comparison part therefore contributes at most $`C\mu`$ to the averaged conditional variance. The independent corrections contribute at most

```math
 m\,\mathbb E_{Q,\mathrm{split}}\sum_j\mathbb E[(Y'_j-m)_+^2\mid Q,\mathrm{split}]. \qquad (3)
```

There is no bias allowance for dropped tails. To bound (3), use two cases.

* If $`\mu/g\le m/16`$, then for each bin, averaging over the split at fixed $g$,

```math
 \mathbb E[e^{Y'_j}\mid g]=
 \prod_{i\in A}\left(1+\frac{\exp((e-1)q_i)-1}{g}\right)
 \le \exp(5\mu/g).
```

The bound uses convexity on $`[0,1]`$ and $`\exp(e-1)-1\lt5`$. Since $`(y-m)_+^2\le C e^{-m}(e^y-1)`$ for $`y\ge0`$, this part is bounded by $`Cmg e^{-m}(\exp(5\mu/g)-1)\le C' m\mu\exp(-11m/16)\le C''\mu`$.

* Otherwise $`m\lt16\mu`$ and $`Q\lt\mu/4`$, an event of probability at most $`e^{-c\mu}`$ by the Poisson lower tail. At any split use $`m\sum_j(\mu_j+\mu_j^2)\le m(\mu+\mu^2)`$. Its product with the probability bound is $`O(\mu)`$.

This proves the shot and variance claims uniformly, including $`m=1`$. A receiver of $`\min(Y,m)`$ can implement any of these bits.

## Reuse across masks

Condition on the physical input, partition and the design data that specify the law of the final masks. For a list of realized masks independent of the two tables, each requested estimate has the right mean even conditional on the tables and splits. Conditional on these variables the new random signs, radii, correction coins and all physical subroutines use disjoint fresh randomness. Thus off-diagonal conditional covariances vanish, and integrating out the tables introduces no covariance of the means. Bounds (2)–(3) average separately in each diagonal term. No independence of table sums across overlapping requests is assumed. For independently redrawn masks there remains the ordinary variance of their intensities.

Choosing later masks from these auxiliary tables or from the new estimates could invalidate the marginal pilot law. The construction only replaces the final, independently randomized linear measurements. It does not simulate an adaptive full-count transcript.
