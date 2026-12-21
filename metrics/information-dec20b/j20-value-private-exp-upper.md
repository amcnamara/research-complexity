# Independent reports are consistent for a power sum on exponential alphabets

VALUE · `j20-value-private-exp-upper` · start `f03b4ddde` · 21 December 2026 UTC

## A partial upper bound

In the [private large-domain model](j20-value-private-large-domain.md) `cc1e5d62a` take $`N=n\alpha^2`$, $`\alpha=1/2`$, $`S=\lceil e^N\rceil`$. The $n$ users observe independent letters from any one unknown law $p$ on $S$ symbols. Before observing any samples, fix all locally private channels. Coins are private, reports are independent given the letters, and each channel has probability ratios at most $`e^\alpha`$ for all input letters and measurable events. The estimator sees just those reports. Count squared risk for $`F(p)=\sum_x p_x^{3/2}`$. There is a protocol using $`O(\log N)`$ bits per user such that

```math
 \sup_p\mathbb E_p(\widehat F-F(p))^2
 \lesssim \left(\frac{\log\log N}{\log N}\right)^2 .
 \qquad (1)
```

This gives vanishing risk. The [hidden-support lower](j20-value-private-large-domain.md) gives $`\Omega(N^{-1/3})`$ and leaves open whether **any** fixed positive polynomial exponent is attainable. For comparison [shared folding](j20-value-private-powers.md) `904284410` attains $`O((N\log^3 N)^{-1/2})`$ with independent coins conditional on a public seed. Here no public seed is allowed. Search for a suitable fixed code and arithmetic are free.

I knew the private collision estimator `f3804a332`, the polynomial-domain result `fe060f85b` and the hidden-support lower before predicting that a deterministic design might give polynomial decay. Simply encoding each power separately presents a conditioning problem. The monomial coefficients can grow exponentially in degree, so small additive errors in approximating each collision kernel need not remain small. The following partial result keeps the whole polynomial on the same folded laws. It controls every input even when selected after all maps are fixed.

## Fixed maps and private choices

Let $`k=\lfloor (\log N)/(20\log\log N)\rfloor`$ for sufficiently large $N$, $`m=k^2`$, $`d=\lceil 12m\log S\rceil`$. There exist $d$ fixed maps from $S$ letters into $m$ buckets such that each pair of distinct letters collides in at most a fraction $`2/m`$ of the maps. For independent uniform map entries a given pair has a binomial collision count of mean $`d/m`$, hence probability at most $`\exp(-d/(3m))`$ of exceeding twice the mean. Sum over pairs. Fix the first successful table in an enumeration. This uses a potentially exponential description in $N$.

Write $`q_{jb}`$ for the mass in bucket $b$ of map $j$, $`h_j`$ for the map. Uniformly in $p$,

```math
 \begin{aligned}
 0\le \frac1d\sum_j F(q_j)-F(p)
 &=\sum_x p_x\frac1d\sum_j(\sqrt{q_{j,h_j(x)}}-\sqrt{p_x})\\[0pt]
 &\le \sum_x p_x\sqrt{\frac1d\sum_j(q_{j,h_j(x)}-p_x)}
 \le\sqrt{2/m}.
 \end{aligned}\qquad (2)
```

Use the square-root increment bound, Jensen and the pairwise collision cap. All masses, including hidden large atoms, enter this bound simultaneously.

Each observer chooses $j$ uniformly and privately. Given input $x$, use the bucket $`h_j(x)`$ and send $j$ and a [Hadamard response](https://arxiv.org/pdf/1802.04705#page=8) as in [the private polynomial-domain construction](j20-value-private-intermediate.md). Specifically assign distinct binary labels $`v_b`$ of length $`\lceil\log_2 m\rceil`$ and use a uniform reference on vector-bit pairs $`(w,s)`$. Put $`Z_b=(-1)^{s+w\cdot v_b}`$. Send a pair with reference density $`1+\alpha Z_{h_j(x)}/4`$. This gives likelihood ratio at most $`(1+\alpha/4)/(1-\alpha/4)\le1+\alpha\le e^\alpha`$. The estimator makes a vector $Y$ indexed by map and bucket, supported in block $j$ with values $`4dZ_b/\alpha`$ there. Orthogonality of the signs and vanishing of their odd products under the reference give

```math
 \mathbb E Y=q,\qquad
 \mathbb E YY^\top=(16d/\alpha^2) I.
 \qquad (3)
```

In particular each user sends one index and one short pair. The index varies independently across users. The expectation of the number of users per map can be less than one.

## Aggregation before taking the error bound

Split the observations into $k$ groups of $`\lfloor n/k\rfloor`$ each, discarding the remainder, and average $Y$ within each group to obtain $`W_g`$. The means are $q$ and covariances are bounded above by $`vI`$ for $`v=32dk/N`$. For $`1\le r\le k`$ use the score

```math
 U_r=\frac1d\sum_{i=1}^{dm}\prod_{g=1}^r W_{gi},\qquad
 \mathbb E U_r=\frac1d\sum_i q_i^r .
```

Reveal groups one at a time. In the conditional mean of $`U_r`$, step $g$ changes $`q_i`$ to $`W_{gi}`$ multiplied by $`d^{-1}q_i^{r-g}\prod_{\ell\lt g}W_{\ell i}`$ in each term. Use the covariance bound conditional on previous groups and independence to bound the increment's second moment. Sum the orthogonal increments to get

```math
 \begin{aligned}
 \mathrm{Var}(U_r)
 &\le d^{-2}\sum_i\sum_{g=1}^r v q_i^{2(r-g)}(q_i^2+v)^{g-1}\\[0pt]
 &= d^{-2}\sum_i((q_i^2+v)^r-q_i^{2r})
 \le (m/d)(1+v)^r .
 \end{aligned} \qquad (4)
```

This permits dependence among all map coordinates of a report. Null buckets are charged in full.

Use [the mass-sensitive polynomial (1)](j20-synth-power-mass.md) `578df5437` at unit scale and power $`3/2`$. For $`P(x)=\sum_{r=1}^k a_r x^r`$ it gives $`|P(x)-x^{3/2}|\le Cx/k`$ on the unit interval and $`\sum_r|a_r|\le7^k`$. Therefore the bias of $`\widehat F=\sum_r a_r U_r`$ is at most $`C/k+\sqrt{2/m}`$. Critically, the approximation is applied to each probability law $`q_j`$ before using (2). By the triangle inequality for centered scores in mean square,

```math
 \mathrm{Var}(\widehat F)
 \le(m/d)49^k(1+v)^k
 \le C N^{-1}(C' k^3)^k\le N^{-1/2}
```

eventually, since $`k\log k\sim(\log N)/20`$. This proves (1).

## Status

[Issartel v1, Section 1.1, (18) and Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=13) specifies independent reports and suppresses logarithms in $S$ and $n$ in the first line of (18). Those logarithms need not be small at this size. The [collision protocol](j20-value-private-folds.md) estimates the second moment on a privately sampled code coordinate. The [polynomial alphabet method](j20-value-private-intermediate.md) uses disjoint user groups per map. Here the number of maps may exceed the number of users, so (4) prices products across independent choices without reserving even one individual per map. Prior searches for private discrete power sums, large alphabets, frequency moments and collision estimation located no direct statement of this rate. Priority and independent verification are open.

[Python](j20-value-private-exp-upper.py) checks 7536 exact report tuples under four source laws with shared buckets, private indices, and zeros. [Lean](j20-value-private-exp-upper.lean) checks the square-root increment, privacy arithmetic, telescoping and quadratic variance scaling with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. Use `python3.13 -B metrics/information-dec20b/j20-value-private-exp-upper.py` and Lean 4.19 with pinned Mathlib, `--trust=0 -DwarningAsError=true`. The bound and model comparison are hand arguments. A failure of the degree choice in (4) to yield a polynomial rate is no general obstruction.

## Why the random table construction cannot deliver a polynomial rate

The following obstruction concerns a specified class of **fixed tables**, including a fraction tending to one of the iid uniform tables above. It applies even if users reveal their exact bucket and its index. It says nothing about unrestricted predetermined private kernels, or about every deterministic table satisfying the pairwise collision condition. In particular lexicographic selection in (1) does not by itself impose the additional condition below.

Set $`L=\lceil 4\log N/\log\log N\rceil`$, $`r=\lceil 20N/L\rceil`$, and suppose $`N\le d\le N^{O(1)}`$ and $`m\le(\log N)^{O(1)}`$. Each user independently chooses one uniform index from the $d$ maps, independently of all letters. It may apply any stochastic response to the index and bucket, including a channel designed after seeing the fixed table. The referee knows the entire table.

Suppose there are $L$ disjoint nonempty blocks of letters such that, on a uniform letter from each block, **every** projection to at most $r$ distinct map coordinates has TV at most $`L^{-2}`$ from independent uniform buckets. Then even allowing any processing of all the raw indices and buckets,

```math
 \sup_p\mathbb E_p(\widehat F-F(p))^2\gtrsim L^{-9}.
 \qquad (5)
```

The assumption holds with probability tending to one for iid uniform tables. Take predetermined equal blocks of size $`\lfloor S/L\rfloor`$, leaving the remainder unused. On each projection, the block gives an empirical distribution from that many independent draws over at most $`m^r=\exp(o(N))`$ outcomes. For a single projected cell the chance of an error exceeding $`L^{-2}m^{-r}`$ is at most

```math
 2\exp(-2\lfloor S/L\rfloor L^{-4}m^{-2r}) .
```

Union over at most $`L(r+1)(dm)^r`$ choices of block, projection and cell. The exponent inside the negative exponential is $`\exp(N-o(N))`$, so this suffices. The simultaneous event can be required in addition to the pairwise collision cap in (2) when choosing the upper table. This argument is direct empirical concentration. Compare [Cuff, Theorem 1](https://arxiv.org/pdf/1605.06396#page=3) for the random codebook approximation principle with fixed memoryless channels.

### Two profiles visible only through many repeats

For $`u=0,1/2`$ set

```math
 w_j(u)=\frac{1-\cos(2\pi(j+u)/L)}{L},\qquad j=0,\ldots,L-1 .
```

These are probability vectors of maximum entry at most $`2/L`$. All integer power sums through order $`L-1`$ agree because a power of order $a$ involves only frequencies of magnitude at most $a$, and averaging over the grid removes every nonzero such frequency. But

```math
 F(w(0))-F(w(1/2))\gtrsim L^{-9/2}.
 \qquad (6)
```

In fact $`(1-\cos\theta)^{3/2}=2^{3/2}|\sin(\theta/2)|^3`$. By [the cosine recurrence (2)](j20-synth-power-mass.md) at power $`3/2`$, all its cosine coefficients at indices $`a\ge2`$ are positive and of order $`a^{-4}`$. The series converges absolutely. The difference of grid averages doubles every coefficient at an odd multiple of $L$ and cancels all others. Keep the first such term, then multiply by $`L^{-1/2}`$.

For each profile, select **once** a uniform letter independently from each of the $L$ blocks. Assign it the corresponding mass. The underlying source is now fixed, with power sum exactly that of the profile because the blocks are disjoint. We compare the two mixture laws of the records under these priors.

Condition on all sampled slot numbers $j$ and on the independent indices of the maps. Each slot receives at most $r$ users except with probability $`o(1)`$ altogether. Indeed it has binomial count of mean at most $`8N/L`$, so a multiplicative tail bound and a union over $L$ suffice. On the good event couple the buckets on each slot's inspected coordinates to independent uniform buckets, reusing the same value for repeated inspections of one coordinate of that slot. Independence across slots and the projection hypothesis cost at most $`1/L`$ TV. Thus in each mixture we can replace the random selected columns by an ideal product table with error $`o(1)`$. The learner continues to see the original fixed design. The ideal table used in this comparison is hidden.

In the ideal experiment condition only on the map indices and average over the iid slot choices. Different maps yield independent blocks of observations. If one map is used $a$ times, every ordered bucket string has probability a symmetric homogeneous polynomial of degree $a$ in the slot masses. Indeed condition on that map's independent uniform buckets $`b_j`$ on the slots, multiply the $a$ factors $`\sum_j w_j 1_{\{b_j=b\}}`$ for the requested buckets $b$, then average. For $`a\lt L`$ this depends only on the matched power sums. To see this directly group monomials by the partition of equal slot indices. The sum over distinct slot indices with assigned positive exponents is a product of power sums minus terms with coincident slots, determined recursively by merging their exponents. The total degree never increases.

The probability of any map with at least $L$ uses is bounded by

```math
 d\binom nL d^{-L}\le N(4e/L)^L=o(1),
```

using $`n=4N`$ and $`d\ge N`$. The ideal mixture laws therefore agree up to $`o(1)`$ TV. The actual record mixtures are also at TV $`o(1)`$. Testing by the closer value of (6) yields (5) because the average testing error is at least $`(1-o(1))/2`$, and each wrong decision requires at least half the gap in absolute estimation error.

**What must change.** To escape (5) while retaining independent uniform map choices, the stated map counts and bucket sizes and one bucket per user, a design must avoid the block projection property. Merely improving the response channel, the polynomial, or the estimator after observing these buckets cannot help. This does not exclude a deliberately correlated code or a different report structure. The new prediction was recorded after (1), starting from repeated indices and a proposed random codebook comparison. The projection argument makes that comparison hold before applying any response noise.

The additional [exact control](j20-value-private-exp-upper.py) uses $`L=3`$, two map coordinates and three independent uniform bucket choices per coordinate alphabet. It records whether each exact bucket is zero. All six index assignments with four observations and maximum load two have identical laws. All ten remaining assignments distinguish these particular mixtures. For two uniform buckets the order-three difference can cancel by reflection, so exceeding the load cutoff is only a possible source of information. Equation (5) is by hand and has no independent review.
