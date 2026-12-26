# Which masks cost extra when only clicks are available?

MIX · cr-click · candidate hand proof

Use [the unrestricted experiment](lower.md#experiment). The following reductions use the physical estimators of [cr-poisson](../cr-poisson/README.md) pinned at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`. I rely on the hand analysis there, including the three-time inverse, the short-cap tangent and the long-cap transient bound. The new issue is to pay for the virtual counts under the distribution of the masks that are **actually** used. Throughout, constants may depend on fixed tolerance.

## A single virtual schedule

Use [the exact simulation (2)](conversion.md#sequential-composition). The virtual policy never uses a complementary count. Consequently a large discarded complement does not enter the cost. The [physical bounds](../cr-timing/upper.md#common-checks) at `c876a5e045a36312e5b3babd6e7d37ccbe11e6e7` give $`q_{i,t}\le C t p_i`$, $`q_{i,t}\le1`$, $`q_{i,1}\asymp p_i`$. Every singleton count, even with a data-dependent time, has bounded expected overhead conditional on its request.

* **Blind.** The [screen and blind inverse](../cr-poisson/screen.md#blind-calibration-with-three-times) use only singleton counts. They choose $`M=\lceil A d\rceil`$ unit trials per label and estimate the ratio of mass to unit response at observed labels, using two short times and a chosen third time. Including the original abort when too many labels survive, the expected duration is $`O(B_0)`$ entirely before disclosure. Extra duration is zero.
* **Staged.** In [the early policy](../cr-poisson/early.md) take $M$ unit trials per site, retain the multiplicities, obtain independent pilots at times one and two on surviving labels, and clip the multiplicities as in that proof. For the long cap, sites requiring their own shorter steps are also processed here. These are all singleton shots and use no partition information. Only the final weighted sums require disclosure. An early policy can perform both stages knowing the partition, ignoring it until the sums.

For one final time $t$ let $`w_i`$ be the virtual coefficients and $W$ their common absolute ceiling. For each sign and cell, include labels with that sign independently with probabilities $`|w_i|/W`$. The count is multiplied by $W$ or $`W/t`$ as appropriate. Empty masks need no shot. Let $`\Lambda_t`$ be the sum of the intensities of all these requested pools over all cells and both signs in one repetition. Conditional on the virtual pilots and screen,

```math
 \mathbb E_{\rm mask}\Lambda_t=\frac1W\sum_i |w_i|q_{i,t}. \qquad (11)
```

A label can contribute to just one of these masks. If the policy has aborted, use zero coefficients. With $`N_t`$ repetitions, (2) gives expected additional duration at this time at most $`C t N_t(d+\mathbb E\Lambda_t)`$. This uses the sum over cells. No uniform upper bound on intensity for a realized mask, independence between cells or omission of rare pilots is needed.

## Long cap

For $`T\ge24\ln n`$ put $`M=\lceil A d n/T\rceil`$, $`U=1+n/M`$ and $`l_0=\lfloor T/3\rfloor`$. In [the long construction through (7)](../cr-poisson/early.md#long-cap), the remaining coefficients multiply $`2q_{2l_0}-q_{l_0}-q_{3l_0}`$. Include the fixed multipliers in the final combination. For each of the three times the unscaled coefficients satisfy

```math
 W=C n U/T^2,\qquad \mathbb E\sum_i |w_i|l_0 q_{i,1}\le C'n/T,\qquad
 N_t=\lceil K d W n/T\rceil .
```

In particular the intensity bound here uses the estimate on the **first absolute moment** of the weights. Before clipping the multiplicity has mean $`M q_{i,1}`$ independent of the pilots. On acceptance the weight times $`l_0 q_{i,1}`$ is bounded by a constant times the normalized multiplicity times the squared true-to-pilot ratio divided by $`l_0`$. The fourth-moment pilot estimate in the pinned proof bounds the expected product by an absolute multiple of $`1/l_0`$ per site, including false acceptances.

Thus (11) gives $`\mathbb E\Lambda_t\le Cn/(T W)=O(T/U)`$. At our chosen screen length $`T/U\le TM/n\le A d+1`$. With $`X,Y`$ denoting worst expected duration before and **additional** duration after disclosure, we get

```math
 X=O(nM)=O(H),\qquad
 Y=O(dT N_t)=O(dT+L U)=O(H+L),\qquad
 X+Y=O(H+L). \qquad (12)
```

Here $`Ln/M=O(H)`$ and $`dT\le H`$. The bound on $`T/U`$ need not persist when the prefix grows substantially. In that case (4) explains why redesigning the masks cannot recover the full-count saving in additional duration.

## Short cap

For $`3\le T\lt24\ln n`$ put $`M=\lceil A d\sqrt{n/T}\rceil`$ and again $`U=1+n/M`$. The [short construction through (8)](../cr-poisson/early.md#short-cap) combines $`q_{i,t}/t`$ for $`t=1,2,T`$. In particular the coefficient on the normalized second observation includes the factor two. For each time its estimates are

```math
 W=C n U/T,\qquad \mathbb E\sum_i |w_i|p_i\le C'n/T,\qquad
 J=K d W n/T,\qquad N_t=\lceil J/t\rceil .
```

The same normalized multiplicity and squared pilot ratio now enter with denominator $T$. Consequently $`\mathbb E\Lambda_t=O(t/U)`$, using $`q_{i,t}\le C t p_i`$ in (11). Since $`T/U\le TM/n\le A d\sqrt{T/n}+1`$,

```math
 \begin{aligned}
 X&=O(M n^2/T),\qquad Y=O(dJ+dT)=O(L U+dT),\\[0pt]
 X+Y&=O\left(B_0\left(d/n+\sqrt{T/n}\right)\right). \qquad (13)
 \end{aligned}
```

## Joint answers and duration tails

The virtual shot records and the cell vector have their original joint law for every input and partition. In particular the [histogram argument](../cr-poisson/screen.md#joint-success-and-storage) gives at least $`11/12`$ success before any new aborts. The original abort on excess retained labels is included. The real durations in (12)–(13) and the blind construction are expectations. To impose hard bounds, abort before a shot would exceed 24 times a uniform expected bound in its stage, using a fallback histogram. By coupling to the uncapped execution and Markov the total loss of success probability over both stages is at most $`1/12`$. All-union success still exceeds two thirds with one $`O(d\log_2(1/\varepsilon))`$-bit histogram after disclosure. These are implementations with feedback. No precommitted list or finite memory restriction was imposed.
