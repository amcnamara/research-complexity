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
