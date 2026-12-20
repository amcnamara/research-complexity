# One sibling learns a coupling of two evaluable marginals

RANK · `j20-rank` · 20 December 2026 · [paired amplitude update](j20-rank-gradient.md) at `0c82c20b9`

## Result

With one independent suffix at a predetermined original prefix per iid word, assume as before that all full prefix cut nonnegative ranks are at most $r$. Suppose the word splits into two consecutive nonempty parts whose **marginal laws** are known through polynomial-time rational prefix evaluation within each part. Then one can learn the unknown joint distribution up to whole-word TV $`\varepsilon`$ with confidence $`1-\beta`$ by rational quantum instruments. The number of samples, bit work, description length and dimension including all persistent labels are polynomial in

```math
N,\ q,\ 2^r,\ 1/\varepsilon,\ \log(1/\beta)
```

and evaluation cost and input lengths. The alphabet sizes are at most $q$ and $`0\lt\varepsilon,\beta\lt1/2`$. The two parts may have highly dependent letters. In particular we need no opportunity to choose the two halves jointly, condition on a selected half, sample another suffix at the same address, or evaluate any joint likelihood. Instruments may depend on time and horizon.

Indeed let $`Q=P_U\otimes P_W`$ be the product of the two marginals. It is prefix-evaluable and

```math
P\ll Q,\qquad
\mathbb E_Q(P/Q)^2=\sum_{u,w}\frac{P(u,w)^2}{P_U(u)P_W(w)}
\le \mathop{\mathrm{rank}}\nolimits(P_{U,W})\le r .
\qquad (1)
```

Use positive marginal supports. The sum is the squared Hilbert–Schmidt norm of conditional expectation between the two probability spaces. The matrix after weighting by the square roots of the respective marginal probabilities is the joint matrix divided by their product of square roots. By Jensen every singular value is at most one, giving the inequality as in [the paired posterior scale bound](../information-dec20/i20-rank-access.md#exact-rank-with-a-single-sibling). This holds even for very rare rows. The same conclusion holds for any available evaluators whose product dominates these marginals' product up to a polynomial factor.

The [third moment hypothesis](j20-rank-gradient.md#result-and-model) does not follow. Two identical bits with one probability $`2^{-N}`$, padded by deterministic letters and separated by the chosen cut, have all nonnegative ranks at most two. Their second moment against the product is two, while just the rare diagonal contributes $`2^N`$ to the third moment. This distinction motivates the following more general theorem.

**Reference theorem.** The paired amplitude result holds for any polynomial-time rational prefix-evaluable $Q$ with $`P\ll Q`$ and $`\mathbb E_Q R^2\le C`$, $`R=P/Q`$, paying polynomial dependence on $C$. There is no hypothesis about the reference representation or the singular spectrum of the target. A persistent exclusion of earlier truncated observations controls the total error. This is a training operation only.

## One mask for all earlier sweeps

Follow [the amplitude proof](j20-rank-gradient.md) with its parameter $M$ and powers for $`\delta=M^{-2}`$, $`K=M^{1800}`$, $`B=M^{1200}`$. Decrease the step size and increase the number of steps to

```math
\alpha=M^{-20},\qquad T=M^{22}.
```

Write $`p=\sqrt P`$. At the start of sweep $i$ the stored amplitude is $s$ and the set of excluded words is $`F_{i-1}`$, initially empty. Freeze the ideal update

```math
G_i(x)=\mathbf1_{\{x\notin F_{i-1}\}}
\frac{P(x)}{\max(s(x),\delta\sqrt{Q(x)})},
\qquad
Y_i=(1-\alpha)s+\alpha G_i .
```

Use zero on reference nulls. As before $`\|G_i\|\le M^3`$. At each cut use the same orthonormal expanded basis $v$ of size $`k\le qK`$, with the history $u$, suffix $w$, conditional reference $`Q_u`$ and

```math
z(u,w)=v(w)/\sqrt{Q_u(w)},\qquad
a(u,w)=\sqrt{Q(uw)}/\max(s(uw),\delta\sqrt{Q(uw)}).
```

Define the event $`A_{i,t}=\{\|z(u,w)\|\gt B\}`$ in this sweep at cut $t$, taking zero vectors on nulls. This includes the root event after the last expansion. In the empirical observation use

```math
j(u,w)=a(u,w)z(u,w)\mathbf1_{\{uw\notin F_{i-1}\cup A_{i,t}\}} .
\qquad (2)
```

Evaluate both indicators separately on each member of a pair. All cuts of this sweep use the same **old** exclusion set. Only after completing the sweep update

```math
F_i=F_{i-1}\cup\bigcup_t A_{i,t},\qquad
b_i^2=\mathbb E_Q[R^2\mathbf1_{F_i\setminus F_{i-1}}].
```

The sets are stored as lists of basis row tests on the **whole word**. Neither the $b_i$ nor any mass of those sets has to be estimated. Pathwise for every run of the algorithm,

```math
\sum_i b_i^2\le C,\qquad
P(F_T)\le\sqrt{C Q(F_T)}
\le\sqrt{C T N q K/B^2}\le M^{-280}.
\qquad (3)
```

Indeed $`\mathbb E_Q\|z\|^2\le k`$ for each frozen basis. Markov and the union bound apply on the word space with all learned matrices fixed, with no statistical independence of these events assumed. The first bound uses disjoint differences. This is the reason for carrying the set between sweeps.

## The measured subspace

Let $`f(u)=\mathbb E_P[j(u,W)\mid u]`$, $`J=\mathbb E_{u\sim P} f(u)f(u)^\top`$, and $`d=P(u)/Q(u)`$. Write $Z$ for the expanded coefficients of $`G_i`$ as in [equation (5)](j20-rank-gradient.md#what-a-paired-measurement-estimates) and $`Z_B`$ for the same after zeroing the additional current event $`A_{i,t}`$. Then

```math
Z_B(u,:)=\sqrt{Q(u)}\,d\,f(u)^\top,
\qquad
\|Z-Z_B\|_{\rm F}\le\delta^{-1}b_i .
\qquad (4)
```

The second assertion uses Bessel on each prefix and the fact that newly removed nonzero entries lie in $`F_i\setminus F_{i-1}`$. The error can be large in a particular sweep.

Write $`L_u=\mathbb E_{Q_u} R^2`$. Again by Bessel, $`d^2\|f(u)\|^2\le\delta^{-2} L_u`$, while $`\|f(u)\|\le B/\delta`$. Taking the geometric mean gives

```math
\mathrm{Tr}(J)=\mathbb E_{u\sim Q}d\|f(u)\|^2
\le\delta^{-2}B\sqrt C\le M^{1205}.
\qquad (5)
```

At each internal cut estimate $`S^\top S+J`$ to operator error $`M^{-1000}`$, with $S$ the expanded coefficients of $s$. Keep up to $K$ top eigenvectors. While $`\|s\|\le3`$, on any unit discarded direction $l$ the sum has Rayleigh quotient at most

```math
(9+M^{1205})/(K+1)+2M^{-1000}\le M^{-590}.
```

No transfer of this estimate to every prefix ratio is required. For this cut split the rows at $`H=M^{200}`$. On $`d\le H`$, (4) gives $`\|Z_B l\|_{\rm low}\le M^{-195}`$, and $`\|Sl\|\le M^{-295}`$. On $`d\gt H`$ it is instead the **target** that has small mass. Jensen gives $`\mathbb E_{u\sim Q} d^2\le C`$ and hence $`P(d\gt H)\le C/H`$. We never try to identify the two sets of prefixes in training.

## Accounting for an expensive sweep

Let $`E_t`$ be the projection discarded at this step in the backward sweep. Its action is on the suffix, so it commutes with restriction to the two row sets. Write $`J_*`$ for the final retained projection and $`D=M^{112}`$. As in [the original projection argument](j20-rank-gradient.md#why-a-small-discarded-operator-suffices), the target admits rank $D$ approximants at each cut with nuclear norm at most $`\sqrt D`$ and Frobenius error at most $`M^{-26}`$. Restricting the rows to a subset preserves both upper bounds.

Pair $`E_tY_i`$ with $p$. On low rows first replace the coefficients $Z$ by $`Z_B`$. This costs at most $`\alpha\delta^{-1}b_i`$ by (4) and the Frobenius norm of $p$. After replacement the discarded matrix restricted to these rows has operator norm at most $`2M^{-195}`$ and Frobenius norm at most four by the prior norm bounds and truncation. Use the low-rank approximant on this part. On high rows use only the Frobenius norm bound four and the small target mass there. Thus

```math
|\langle E_t Y_i,p\rangle|
\le\alpha\delta^{-1}b_i+2M^{-195}\sqrt D+4M^{-26}+4\sqrt{C/H}.
\qquad (6)
```

Dropping a squared norm from the projection identity as in (10) of the parent shows the loss increase at most $`2N\alpha\delta^{-1}b_i+M^{-24}`$. At the root, retain the full expansion and estimate the mean in (2), with all the same precisions as in the parent. The amplitude output differs from $`J_* Y_i`$ by at most $`e_i=\alpha\delta^{-1}b_i+2M^{-40}`$. This is less than one by (3), so the additional squared loss is at most $`11e_i`$ since $`\|J_*Y_i-p\|\le5`$.

On the previous mask, the pointwise direction inequality in (3) of the parent remains true with another subtraction of $`p(x)^2/2`$ on its right. Indeed there $`G_i=0`$ and $`2(p-s)(-s)=(p-s)^2+s^2-p^2`$. Summing and expanding the ideal step gives

```math
\|Y_i-p\|^2\le
(1-\alpha)\|s-p\|^2+\alpha(\delta^2+P(F_{i-1}))+4\alpha^2M^6 .
```

Denote by $`e'_i`$ the squared loss after the entire sweep. Combining estimates gives

```math
e'_i\le(1-\alpha)e'_{i-1}+4\alpha M^{-4}+20N\alpha\delta^{-1}b_i.
\qquad (7)
```

Here $`M^{-24}=\alpha M^{-4}`$. For every partial time $j$ the discounted contribution of the last term is bounded by

```math
20N\delta^{-1}\sqrt{\alpha C},
```

using Cauchy–Schwarz, (3) and $`\sum_{k\ge0}(1-\alpha)^{2k}\le1/\alpha`$. This is below $`M^{-5}`$. Since $`e'_0=1`$, the bound gives $`e'_j\le1+5M^{-4}`$, closing the induction on $`\|s\|\le3`$. At $T$ the initial term is at most $`\exp(-M^2)`$ and $`e'_T\le6M^{-4}`$. Normalize the first row and implement the [same paid rational instrument](j20-rank-gradient.md#implementation-and-output). The resulting TV is at most $`2\sqrt6 M^{-2}+\varepsilon/5\lt\varepsilon`$.

## Work and scope

The sample and bit budgets from the parent apply verbatim, including the scalar estimate cap $`M^{3700}`$, since $`TN(qK)^2\le M^{3625}`$. The indicator comparisons in (2) require only rational comparisons of squared norms and known prefix probabilities. Each membership check makes at most $`TN`$ previous basis evaluations on the given word. Those bases are already stored as rational matrices. A membership check neither reevaluates an earlier training batch nor makes a new call on the observed prefix. The masks never appear in the emitted model. All concentration arguments condition on earlier data before drawing a fresh batch.

This transfers an arbitrary low-rank coupling when its two marginals can be evaluated. It supplies no automatic recursion to unknown marginals. A TV approximation to a marginal may give an exponentially poor second moment, as seen by mixing mass $`1/N`$ onto one of $`2^N`$ uniform words. Applying the same argument with such an approximation would need a different way to pay for the overlap of the errors with the paired tests. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow prefix queries chosen by the learner. The [paired access calculation](../information-dec20/i20-rank-access.md) uses (1) at fixed rank for a different operation. These comparisons make no priority claim.

[Python](j20-rank-mask.py) tests adaptive masks, prefix restriction, repeated loss versus disjoint charging, and finite couplings. [Lean](j20-rank-mask.lean) checks scalar mask and discount inequalities at trust zero. The Hilbert-space, concentration and rank arguments are by hand.
