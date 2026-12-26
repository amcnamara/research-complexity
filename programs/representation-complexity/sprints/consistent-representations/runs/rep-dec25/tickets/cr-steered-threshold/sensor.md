# What a single sensor can do without a count pilot

MIX · cr-steered-threshold · external comparison · candidate

Use [Lau and Scarlett, Definitions 1–2 and the threshold model](https://arxiv.org/pdf/2604.07796#page=3) on the Poisson family. Each query compares a **fresh** sample to a threshold, reports one bit and costs one. The learner can use earlier bits and private randomness. Positive integer thresholds suffice since the samples are nonnegative integers and either bit can be complemented. This also describes one stationary jot under [Elgendy and Chan, (3)–(4)](https://arxiv.org/pdf/1704.03886v2#page=3) with independent temporal exposures and the option of updating the threshold between exposures as discussed in [Section IV](https://arxiv.org/pdf/1704.03886v2#page=7). Assume the mathematical comparator range, no read noise and no change in illumination during the experiment. There is no singleton subdivision, recorded pilot count, disclosed partition or choice of exposure time.

Let the unknown mean be $`0\le z\le A`$, for known $`A\ge256`$. For $`R\ge1`$ require absolute error at most $`e=\sqrt{A/R}`$ with probability at least two thirds uniformly, with a deterministic bound on the number of queries. For **thresholds** I get

```math
 n_{\rm adaptive}=\Theta(\log A+R),\qquad
 n_{\rm advance}=\Theta(\sqrt A\,R). \qquad (10)
```

The adaptive upper order at this confidence already follows from [Lau and Scarlett, Theorem 5 and (4)](https://arxiv.org/pdf/2604.07796#page=9), taking fourth moment since $`\mathbb E(N-z)^4=z+3z^2`$ and scale $`2\sqrt A`$. Their [Theorem 11](https://arxiv.org/pdf/2604.07796#page=10) gives the corresponding obstruction on a larger class via bounded-support alternatives. [Their subsequent Theorems 1–2](https://arxiv.org/pdf/2609.08564#page=16) distinguish arbitrary binary queries from sets with few interval components. The issue here is whether the exact Poisson family alone incurs the threshold penalty. We also obtain an exactly unbiased adaptive estimate with variance $`O(z/R)`$, including at zero and with no probability of localization failure charged to the bias. This is useful for aggregating many unknown means.

## Paid binary search

Use binary search on integers from zero to $`J_*=\lceil\sqrt A\rceil`$. At upper midpoint $j$ query whether $`N\ge j^2`$ and keep the upper part including $j$ on a one, the lower part otherwise. Use one fresh observation per comparison. After at most $`\lceil\log_2(J_*+1)\rceil`$ bits let $J$ be the surviving index, and put $`K=J^2`$.

For $`z\ge1`$, the distance $`|J-\sqrt z|`$ has moments of every fixed order bounded uniformly. Indeed at an integer $j$ the probability of a bit pointing away from $`\sqrt z`$, conditional on asking, is at most $`\exp(-(j-\sqrt z)^2)`$. This follows by Poisson Chernoff and $`u\log(u/z)-u+z\ge(\sqrt u-\sqrt z)^2`$ at $`u=j^2`$. An answer $`J\ge\sqrt z+t`$ for $`t\ge2`$ required accepting $J$ as a lower endpoint. An answer $`J\le\sqrt z-t`$ required rejecting $`J+1`$. Sum the tail bounds over those possible indices, giving $`C\exp(-c t^2)`$ without any factor for the search depth. Thus $`\mathbb E K=O(z)`$, $`\mathbb E[1/(1+K)]=O(1/z)`$ (split at $`\sqrt z/2`$), and $`\mathbb E|K-z|^6=O(z^3)`$ by factoring the difference of squares. For $`0\le z\le1`$, the accepting endpoint argument gives

```math
 \mathbb E J^6\le\sum_{j\ge1} j^6\Pr(N\ge j^2)
 \le \mathbb E N^4=O(z).
```

Apply [the comparison (1)](comparison.md#a-random-threshold) with this $K$ and unlimited thresholds to $`\lceil R\rceil`$ fresh samples, using independent radii and signs. For $`z\ge1`$ the sixth moment of the difference between a fresh sample and $K$ is $`O(z^3)`$ by the preceding bound and the Poisson sixth central moment $`z+25z^2+15z^3`$. Its second moment is $`O(z)`$. For $`z\le1`$ the first three raw moments of $`K+N`$ are $`O(z)`$. Thus exactly the Cauchy and small-mean estimates after (1) give averaged conditional variance $`O(z)`$ per repetition. The conditional mean is $z$ for each pilot, so averaging gives the claimed variance. Skips can be padded. A constant multiple of $R$ repetitions gives (10) by Chebyshev.

For the lower bound, pack $`[A/2,A]`$ with means spaced $`3e`$ apart. There are at least $`c\sqrt{AR}`$ possibilities. Fixing the independent tape, each leaf of the binary transcript tree can be successful on at most one of them. Summing success probabilities and then averaging the tape requires $`\Omega(\log A)`$ bits. For a pair separated by $`3e`$ even a fresh full count has KL at most $`C e^2/A=C/R`$. The chain rule and binary testing require $`\Omega(R)`$ observations.

## Thresholds chosen in advance

Use every threshold $`j^2`$, $`1\le j\le J_*`$, once per sweep, on separate samples. Let $`F(z)`$ be the expected sum of those bits. Their summed variance is at most $`\sum_j\exp(-(j-\sqrt z)^2)\le C`$ by the same tail estimate. Also

```math
 F'(z)=\sum_{j=1}^{J_*}\Pr_z(N=j^2-1)\ge c/\sqrt{1+z}.
```

For bounded $z$ take $`j=1`$. For large $z$ take $`j=\lceil\sqrt z\rceil`$. At $`k=j^2-1`$ the bound follows from Stirling since $`k\asymp z`$, $`|k-z|\le C\sqrt z`$ and $`k\log(k/z)-k+z\le(k-z)^2/z`$. Average the sums over $`\lceil C'R\rceil`$ sweeps, project onto the range of $F$ and invert. The Lipschitz bound for the inverse and Chebyshev give the required probability.

For a fixed positive threshold $h$, let $`I_h(z)`$ be the Fisher information in its bit. For $`z\ge1`$,

```math
 I_h(z)\le (C/z)\exp(-c(\sqrt h-\sqrt z)^2),\qquad
 \int_{A/2}^A I_h(z)\,dz\le C/\sqrt A . \qquad (11)
```

For the first inequality take the rarer bit event $B$ of probability $`p\le1/2`$. By the Poisson tail bound, $`p\le\exp(-(\sqrt h-\sqrt z)^2)`$. Projecting the score as in [the clipped bound](lower.md#a-scalar-bound),

```math
 z^2 I_h(z)=\frac{\mathbb E[(N-z)\mathbf1_B]^2}{p(1-p)}
 \le 2\mathbb E[(N-z)^2\mathbf1_B]
 \le 2\sqrt{(z+3z^2)p}.
```

Integrate using $`u=\sqrt z`$. Now form disjoint intervals of length $`3e`$ in $`[A/2,A]`$, at least $`c\sqrt{AR}`$ of them. For each interval, successful estimation implies TV at least $`1/3`$ between endpoint records, hence squared Hellinger distance at least $`1/9`$. For each fixed threshold the summed squared distances of its bit over all these endpoint pairs are at most

```math
 \frac{3e}{4}\int_{A/2}^A I_h(z)\,dz\le C/\sqrt R
```

by Cauchy along each interval of square-root probability vectors. Conditional on the advance list and independent coins, the bits are independent. Add the per-query upper bounds by the product affinity inequality and average the coins, which have the same law at both endpoints. This gives the $`\Omega(\sqrt A\,R)`$ lower bound even for random lists. General binary encoders with many transitions escape (11).

In the oscillator a separate search for **each** mask would require its own exposures. The [blind tables](upper.md#blind-stage) supply a center for every requested mask from one paid set of singleton observations. This distinction is why the scalar search cost is absent from the additional duration there.
