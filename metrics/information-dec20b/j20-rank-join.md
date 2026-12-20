# Composing learned marginal laws under one-sibling access

RANK · `j20-rank` · 20 December 2026 · [coupling from evaluable marginals](j20-rank-mask.md) at `d7d2771a2` · [independent mask check](j20-check-masks.md) · [public contexts](j20-rank-context.md) at `0a66f1e95`

## Claim

Let $P$ be an unknown law of $N$ letters on alphabets of size at most $q$. At every full prefix cut assume nonnegative rank at most $r$. Each iid original supplies at most one fresh independent suffix conditioned on an actual prefix, at a cut fixed before drawing the original. Consider a binary tree splitting the whole word into consecutive nonempty intervals. At each leaf assume we can learn its **marginal law** to arbitrary TV tolerance with a rational prefix evaluator. Require polynomial work and samples in $`N,q,2^r`$, inverse tolerance and log inverse failure probability, and the input lengths. This assumption uses the same full-trajectory observations. In particular two suffixes obtained after a prefix of an interval share all the original letters before the interval too.

**At any fixed tree depth**, these leaf guarantees suffice for a polynomial-time learner of rational quantum instruments for $P$ to whole-word TV $`\varepsilon`$ with probability at least $`1-\beta`$, for rational $`0\lt\varepsilon,\beta\lt1/2`$. All persistent memory is counted and its dimension is polynomial in the same parameters. The instruments may vary with time and horizon. Correlations between the intervals are unrestricted subject to the full cut ranks. One may supply exact marginal evaluators instead of learning particular leaves. At positive depth the internal procedure learns the missing couplings. With just one leaf the second-moment procedure can be run once using a sufficiently accurate fit as a reference by the same thinning argument below.

A concrete instance allows any fixed number of consecutive intervals, each with a public context update and a polynomial third moment for its **own marginal**, with no variation requirement at the intervening cuts. More generally each leaf may have its own prefix-evaluable second-moment reference. Neither a whole-word bound nor knowledge of which earlier letter controls which later one is needed. The argument is not an application of the two-part result to the product of all the reference laws at once. Even three identical Bernoulli bits of one probability $h$ give a contribution $`h^{-1}`$ to the second moment against the product of their marginals.

The costs below expose the unresolved obstruction to taking the depth to grow like $`\log N`$ with one-letter leaves.

## Earlier conditioning can increase the Gram

Write $H$ for the word before a given interval. Consider its marginal $L$ on a prefix $U$ and a suffix $W$ of the interval. The law of $`(H,U,W)`$ may already have been modified for analysis. We require that for every fixed $u$, the matrix of $`(H,W)`$ given $`U=u`$ has ordinary rank at most $r$. This holds before modification by restriction to prefixes ending in $u$ at the corresponding full cut and marginalization of the letters after the interval.

Assume temporarily an evaluable interval reference $Q$ with $`L\ll Q`$, $`\mathbb E_Q(L/Q)^2\le C`$. At the current cut of the [masked sweep](j20-rank-mask.md#one-mask-for-all-earlier-sweeps), let $`j(u,w)`$ be its measured vector. With $`B,\delta`$ as there, one has

```math
\|j(u,w)\|\le B/\delta,\qquad
\mathbb E_{Q(\cdot\mid u)} jj^\top\preceq\delta^{-2} I.
\qquad (1)
```

This follows by orthonormality in counting measure and the common scalar multiplier and mask on the observation. In particular both active suffixes are tested with functions depending on $u$ but **independent of the realized value of $H$** after conditioning on $u$ and freezing all earlier batches.

Define $`f(u)=\mathbb E[j\mid U=u]`$ under $L$ and $`f_H=\mathbb E[j\mid H,U]`$ in the full law. The expectation of the observed pair product is the second Gram below. The first is the one in the reference theorem.

```math
J=\mathbb E f f^\top \preceq \widetilde J=\mathbb E f_H f_H^\top.
\qquad (2)
```

The inequality is conditional Jensen. Importantly, at fixed $u$ the latter conditional Gram has **rank at most $r$**, by the hypothesis on the conditional table. Its operator norm is at most that of $`\mathbb E_{L(\cdot\mid u)} j j^\top`$, another application of Jensen. For any unit $a$ and $`L_u=L(\cdot\mid u)`$, $`Q_u=Q(\cdot\mid u)`$,

```math
\mathbb E_{L_u}(a^\top j)^2
\le
\sqrt{\mathbb E_{Q_u}(L_u/Q_u)^2}\sqrt{\mathbb E_{Q_u}(a^\top j)^4}
\le B\delta^{-2}\sqrt{\mathbb E_{Q_u}(L_u/Q_u)^2}.
```

Multiply by the rank and integrate under the prefix law of $L$. Cauchy–Schwarz with weights $`Q(u)`$ gives

```math
\mathrm{Tr}\,\widetilde J
\le r B\delta^{-2}
\sqrt{\sum_u Q(u)(L(u)/Q(u))^2\mathbb E_{Q_u}(L_u/Q_u)^2}
\le r B\delta^{-2}\sqrt C .
\qquad (3)
```

Use positive supports throughout. With the powers in the mask proof, this is at most $`M^{1206}`$. Thus the discarded Rayleigh bound $`M^{-590}`$ still holds with the measured Gram, and by (2) also for $J$. Every transfer from small $J$ to the target and every other step of the sweep is unchanged. At the interval root, a single original estimates the desired mean. This proves the leaf assertion for an available local second-moment reference. It is essential to bound the cost of the extra conditioning. Assuming (2) is equality can fail even for a copied bit.

The public context guarantee also works on such an interval. In [the direct context argument](j20-rank-context.md#right-spaces-measured-by-pairs) the Gram of test means given $`H,U`$ within each context still has rank at most $r$ by restriction at a **single full cut**, and dominates the Gram for $U$ alone. Its empirical principal space satisfies (4) there for the latter Gram too. The remaining projection and root estimates use only the interval marginal. Normalize the resulting signed law **forwards** by positive child sums, which gives a rational prefix evaluator with TV within $`2\eta/(1-\eta)`$ for absolute sum error $`\eta`$ by the same telescoping as for reverse normalization. The evaluation of each prefix multiplies polynomially many computed conditional probabilities, with rational lengths adding. No on-device memory claim is needed about this intermediate evaluator.

## From TV-accurate children to a second-moment comparison

For an internal node write $L$ for its true marginal on consecutive children $`X,Y`$. Run their learners to TV accuracy

```math
\tau=M^{-6000},\qquad
M=\left\lceil\max(10^6,N,q,2^r,4r,2/\varepsilon)\right\rceil
```

and let $`A,B_0`$ be the learned laws. In this paragraph $`\varepsilon`$ denotes the desired TV accuracy of the current node. Use $`Q=A\otimes B_0`$ in its paired learner. To account for arbitrarily inaccurate likelihood ratios on rare words, **in analysis only** thin the original law of the entire trajectory by the weights

```math
c(x)=\min(1,A(x)/L_X(x)),\qquad
e(y)=\min(1,B_0(y)/L_Y(y)).
```

Use zero on nulls. The retained mass $`m=\mathbb E_L[c e]`$ is at least $`1-2\tau`$ by the sum of the two TV errors. Normalize the thinned full law, calling its interval marginal $`L'=Lce/m`$. Its distance from the original full law, measured on full trajectories before marginalization, is at most $`1-m`$ by mixture. The conditional rank used in (3) survives because for fixed $u$ the product of the two weights depends only on the remaining interval suffix $w$. Thus one multiplies each column of the conditional matrix by a scalar before normalization.

The thinning ensures $`L'\ll Q`$. Since $`c(x)^2/A(x)\le1/L_X(x)`$ on positive supports, and similarly on the right, the [coupling inequality](j20-rank-mask.md#result) gives

```math
\mathbb E_Q(L'/Q)^2\le
\frac{1}{m^2}\sum_{x,y}\frac{L(x,y)^2}{L_X(x)L_Y(y)}
\le r/m^2\le4r.
\qquad (4)
```

This uses the ordinary rank of the **original** interval cut, at most $r$ by marginalization. There is no rank claim for the flattened thinned interval across an arbitrary interior cut. Instead, at each internal cut the [canonical bound](../information-dec20/i20-check-nonnegative.md) for the original marginal gives a rank $`M^{112}`$ approximation to $`\sqrt L`$ with Frobenius error at most $`M^{-26}`$ and nuclear norm at most $`M^{56}`$. By the distance bound, $`\|\sqrt L-\sqrt{L'}\|_2\le2\sqrt\tau`$. Use the same approximant with error at most $`2M^{-26}`$. The factor two still fits (6)–(7) of [the mask argument](j20-rank-mask.md#accounting-for-an-expensive-sweep), since $`16NM^{-26}\lt M^{-24}/2`$.

## Real observations suffice for the thinned proof

For full laws at TV distance $a$, the TV distance of the observed pair laws at any fixed cut is at most $`3a`$. Indeed keep a complete original and attach the independent conditional continuation. Replacing the original while keeping the first conditional kernel costs at most $a$. Replacing that kernel at the new prefix frequencies costs at most $`2a`$ by inserting the first joint law and using contraction to prefix marginals. Set arbitrary kernels at nulls. Restriction to the interval or to less data is a postprocessing.

Consequently a bounded observation of magnitude $`V=M^{2404}=(B/\delta)^2`$ at this node has expectation shift at most $`12 V\tau`$. This is less than $`M^{-3000}/4`$. The bound holds for every choice of frozen matrices, masks and child learners on their success events. In particular condition on the actual earlier data, without attempting to couple an entire adaptive transcript. At each step use fresh original trajectories and a single sibling at the designated cut. Give the empirical sampling error half the scalar budget $`M^{-3000}`$ and round within one quarter as in [the implementation](j20-rank-gradient.md#implementation-and-output), increasing sample ceilings by a factor four if needed. Only the pair **expectation** must change in the calculation. All cut tests continue to use a shared earlier history if present.

This proves the mask learner's accuracy $`\varepsilon/2`$ for $L'$ on real data with the indicated failure allocation. Adding at most $`2\tau`$ proves the promised node accuracy. The output is a rational quantum instrument, so its prefix probabilities are evaluated exactly by iterating the trace of the subnormalized state after the prefix. Each step is a rational linear transformation, so bit lengths are polynomial by a common denominator per site. The next node can therefore use this law as its child reference. A supplied TV-accurate evaluator for the entire current node alone also suffices by thinning with just one weight. Then the right side of (4) uses one in place of $r$ because $`L^2 c^2/A\le L`$ pointwise.

## Depth and tests

Allocate failure probability uniformly over the nodes. Conditioning on all previously successful calls and using fresh batches gives the claimed confidence. Each edge replaces an inverse tolerance by a fixed polynomial and composes a fixed polynomial work bound. At bounded depth this is polynomial. Only the last generator is deployed. Its paid width is at most $`M^{1800}`$ with the current root parameters. At growing depth the tolerance transformation is costly. At depth $d$ the inverse tolerances can include a power $`6000^d`$ of the root inverse tolerance. Repeating this construction down to single letters does not establish the unrestricted learner.

[Python](j20-rank-join.py) checks finite enhanced Grams, conditional rank, thinning and pair TV on distributions with missing and rare cells. [Lean](j20-rank-join.lean) checks scalar thinning and Gram transfer budgets at trust zero. Rank preservation, nested projections, composition, concentration and bit work are by hand. [Theorem 1.3 of Liu and Moitra, v1](https://arxiv.org/pdf/2411.07536v1#page=3) allows choosing prefix queries. No such access is used for the local learners in this composition and no priority claim is made.
