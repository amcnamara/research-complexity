# Charging the calibration and all later masks

MIX · cr-steered-threshold · candidate hand proof

Fix an arbitrary physical input in [the click experiment](../cr-click/lower.md#experiment) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c` and any admissible partition independent of the experimental tape given this input. After disclosure comparisons with thresholds from one through $m$ are allowed, with $`m=\infty`$ meaning arbitrary positive integers. Keep the long cap $`24\ln n\le T\le n`$. Use

```math
 H=dn^2/T,\qquad L=d^2n^2/T^2,\qquad B_0=dn^3/T^2 .
```

## Blind stage

Use [the multiplicity screen](../cr-poisson/screen.md#multiplicity-instead-of-a-detection-probability) and [the long-cap inverse through (7)](../cr-poisson/early.md#long-cap) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`. Here is exactly which part is inherited. Constants in this proof may depend on fixed tolerance.

1. At each site take $`M\ge A d`$ independent singleton counts at time one. Use their sum $`Z_i`$ and retain positive labels. Abort with a fixed fallback if more than $`K_0 M`$ survive, with probability at most $`1/24`$ by the first moment. Without this abort the ideal screened masses $`Z_i p_i/(M q_{i,1})`$ on positive masses have expected absolute cell errors summing to $`O(\sqrt{d/M})`$.
2. On survivors use the original two median pilots (order $n$ singleton observations each at times one and two), damping inversion, acceptance and clipped multiplicity. With first pilot $`u_i`$, use $`\ell_i=\min(\ell_0,\lfloor\rho/u_i\rfloor)`$ on acceptance, $`\ell_0=\lfloor T/3\rfloor`$. Complete the accepted sites with $`\ell_i\lt\ell_0`$ by the original constant number of singleton trials at each of $`\ell_i,2\ell_i,3\ell_i`$. All are blind to cell membership.
3. For remaining sites set $`q_i=q_{i,1}`$. The original nonnegative weights $`w_i`$ multiply $`2q_{i,2\ell_0}-q_{i,\ell_0}-q_{i,3\ell_0}`$. Set unused weights to zero. At **every** such $M$, writing $`U=1+n/M`$, we use

```math
 w_i\le W=C n U/T^2,\qquad
 \mathbb E\sum_i w_i\ell_0 q_i\le C' n/T . \qquad (4)
```

In the pinned derivation the weight includes $`\min(Z_i,D_0(1+Mu_i))/(M u_i^2\ell_0^2)`$ times a bounded pilot factor, and $`u_i\ge a/n`$ on acceptance. For the second bound, $`w_i\ell_0 q_i`$ is bounded by $`C(Z_i/(M q_i))(q_i/u_i)^2/\ell_0`$ there. The untruncated normalized count has mean one on positive masses, independent of the pilots. The pilot fourth moment bounds the expected accepted squared ratio, even at bad pilots. Zero masses never survive. These facts also hold for the coupled analysis ignoring the abort. The pinned physical estimates, clipping and noise analysis make the expected sum of absolute cell errors with these remaining means inserted arbitrarily small. They use $`q_{i,t}\le C t q_i`$, $`q_i\asymp p_i`$ and $`0\le q_{i,t}\le1`$ under arbitrary allowed nuisances.

**Implementation.** All counts requested so far are singleton counts. For each one use [the fixed-pool sampler](../cr-click/conversion.md#one-fixed-pool) at the click revision. Repeat the same singleton until the first zero, adding one independently with probability $`1/j`$ on the $j$-th consecutive click. This gives the exact count with expected $`e^{q_{i,t}}\le e`$ shots including the zero. Use fresh observations and independent coins for each request. Thus even the adaptive singleton processing has its original law.

After determining all weights, for each remaining label obtain **one more** independent count at each of $`\ell_0,2\ell_0,3\ell_0`$ by this sampler. For finite $m$ obtain a second fresh table in the same way. Put these tables aside. Do not use them for any weights, screen decisions or primary mask selection. The number of labels after the abort check is at most $`K_0 M`$. These new tables cost $`O(MT)`$ expected duration, including their stopping shots. The entire blind stage therefore costs at most $`C_1 nM`$ in worst expectation, since $`T\le n`$.

## Masked sums

After disclosure take $`N=\lceil K_1 d W n/T\rceil`$ independent primary mask repetitions per cell for each of the three times. Within a cell include each remaining site independently with probability $`w_i/W`$. Replace the count on each primary mask by [the steered estimate](comparison.md) using the reserved table or tables at the matching time. Multiply by $W$, average over repetitions, then combine the three times with coefficients $`-1,2,-1`$. One physical bipartition costs $t$ even when its complementary bit is ignored. A known empty sum costs zero.

For the variance, condition first on input, partition and the original design data, **excluding** the reserved tables. Let $`\mu`$ denote the intensity of a random primary mask. Its mean is $`\sum_{i\text{ in cell}}w_i q_{i,t}/W`$. Its variance is at most its mean by independent inclusions and $`q_{i,t}\le1`$. Conditional on the masks, the estimates have zero cross-covariances, means $`\mu`$ and variances at most $`C\mu`$ by [reuse across masks](comparison.md#reuse-across-masks). Hence averaging also over masks gives at most $`C'\mathbb E_{\rm mask}\mu`$ variance per repetition, still with zero cross-covariances. In particular the possible negative values of the estimates have no effect on the earlier integrality argument.

Using (4), for one time and repetition,

```math
 \mathbb E\sum_{\rm cells}\mu\le C n/(TW)=O(T/U).
```

The expected sum of cell noise variances after the weighted averages at all three times is at most $`C W n/(NT)`$. The expected sum of absolute errors due to this step is at most $`\sqrt{C d W n/(NT)}\le C'/\sqrt{K_1}`$. This proof couples to the construction without the excess-survivor abort for error and uses zero requests on abort for cost.

Together with the inherited estimates tune the total expected absolute error below $`\varepsilon/48`$ before abort. By Markov and the abort allowance, with probability at least $`11/12`$ the vector has total absolute error at most $`\varepsilon/2`$. Truncate negative coordinates to zero, normalize (fixed fallback for zero sum) and round by largest remainders to denominator $`\lceil2d/\varepsilon\rceil`$. Normalization at most doubles the error and rounding adds at most $`\varepsilon/4`$ in total variation. The resulting **one** histogram answers every union simultaneously within $`\varepsilon`$. Counting weak compositions gives $`O(d\log_2(1/\varepsilon))`$ bits after disclosure, as in [the parent](../cr-poisson/screen.md#joint-success-and-storage).

## Exact prefix allowance

Write $`X,Y`$ for worst expected first and additional duration for this implementation. The expected shot count in [the scalar construction](comparison.md) yields

```math
 \begin{aligned}
 Y&\le C T N\left(d+\frac{T}{mU}\right)\\[0pt]
  &\le C'\left(dT+L U+\frac{H}{m}+\frac{T^2}{mU}\right). \qquad (5)
 \end{aligned}
```

Use $`1/\infty=0`$. In particular there is no charge proportional to the discarded complement intensity. Both ceilings and the extra tail queries are included.

* For $`x\ge C_2 H`$ take $`M=\lfloor x/(C_1 n)\rfloor`$, increasing $`C_1`$ to at least one and choosing $`C_2`$ large enough that $`M\ge A d`$. Thus $`X\le x`$. Here $`M\asymp x/n`$, $`L U=L+O(H^2/x)`$, and $`dT\le dn=H^2/B_0`$. For $`x\le c B_0`$ with $`c\le1`$, $`T^2/U\le M T^2/n\le dn\le H`$. Therefore (5) is $`O(\max\{L,H^2/(H+x),H/m\})`$.
* For $`0\le x\lt C_2 H`$ disclose immediately and run both stages **afterwards** with $`M=\lceil A d n/T\rceil`$. All earlier singleton requests use threshold one. Now $`nM=O(H)`$, $`L U=O(L+H)`$ and $`T/U\le TM/n=O(d)`$, so the entire duration is $`O(L+H)`$, within the same bound.

No realized stopping cost is erased by disclosure. The first case gives total expected duration bounded by $x$ plus (5). The second shows that the minimum total under a prefix **allowance** is always at most $`O(L+H)`$.
