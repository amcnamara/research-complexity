# Paying for a reference made of the input sites

MIX · cr-fixed-sensor · candidate hand proof

Take $`d=10`$, $`T=\lfloor\sqrt n\rfloor`$, allowable blind duration $`x=n^{7/4}`$ and the [steered experiment](../cr-steered-threshold/README.md#experiment-and-result) at `a472c4abec2dcd8d97bfd817559db5a9212f7ee7`. The following policy sets

```math
 h=\lceil n^{1/4}\rceil
```

before seeing anything. It uses only positivity bits before disclosure and only the threshold $h$ afterwards, on **both** pools. Every bipartition at time $t$ costs $t$ once. We can fix all suffix masks and times after observing the prefix and the partition, before seeing even the first suffix bit.

## There is always enough background

Fix the entire physical input and one admissible partition, independent of the tape conditional on that input. Denote the site intensities by $`q_{i,t}`$. For every $`1\le t\le T`$ and all large $n$,

```math
 0\le q_{i,t}\le1,\qquad q_{i,t}\asymp t p_i,\qquad
 \sum_i q_{i,t}\asymp t.                                         \qquad (5)
```

Here $`p_i`$ is the site mass. To check the lower estimate uniformly, suppress the index, put $`\theta=\arcsin\sqrt p`$ and write the two rates as $`r\le R`$ with $`r+R=\gamma`$, $`rR=4\theta^2`$. Since $`\gamma\in[1,2]`$ and $`p\le n^{-1/2}`$, we have $`R-r\ge1/2`$, $`r\le C p`$ and $`rt\le C`$. The oscillator solution and its integrated equation give

```math
 Z(t)=\frac{R e^{-rt}-r e^{-Rt}}{R-r},\qquad
 q_t=2\eta\theta^2\int_0^t \frac{1-e^{-\gamma(t-u)}}{\gamma} Z(u)\,du .
```

The solution decreases from one and satisfies $`Z(u)\ge e^{-ru}\ge c`$ on this range. Integrating the lower bound on the first half of the interval, with $`\eta\ge1/2`$, proves (5), including the zero case by direct substitution. The total uses $`\sum_i p_i=1`$. For $`\ell=\lfloor T/3\rfloor`$ and $`t\in\{\ell,2\ell,3\ell\}`$ the total intensity is thus comparable to $`h^2`$. It is available even when the desired cell is almost empty or a few sites carry as much mass as permitted. Every background in this proof comes from the **same** input and is read at the same duration as its target. Background sites can belong to arbitrary cells.

## Blind duration

Use [the screen and long inverse](../cr-poisson/early.md#long-cap) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f` as implemented by [the parent blind stage](../cr-steered-threshold/upper.md#blind-stage) through its original singleton processing. **Replace** the extra tables from the last paragraph of that stage by the table below. For clarity, the imported statements are as follows, with constants allowed to depend on the fixed tolerance.

* With $`M\ge A d`$ unit counts per site, keep labels of positive multiplicity and use a fallback if more than $`K_0 M`$ survive. Use the original singleton median pilots at times one and two, damping estimate and clipped multiplicity. Finish the accepted labels requiring shorter steps individually before disclosure. Every required singleton count, at any time, is simulated using fresh clicks until the first zero, adding one independently with probability $`1/j`$ at the $j$-th successive click. This is [the exact singleton identity](../cr-click/conversion.md#one-fixed-pool) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c`. Its expected number of shots including the zero is $`e^{q_{i,t}}\le e`$. The first part therefore costs at most $`C_0 nM`$ in worst expectation.
* The only terms still needed are, per cell $P$, the sums $`\sum_{i\in P} w_i q_{i,t}`$ at the three long times with respective multipliers $`-1,2,-1`$. Here $`0\le w_i\le W=C n(1+n/M)/T^2`$ with zero on unused labels or abort. By [the first moment in (4)](../cr-steered-threshold/upper.md#blind-stage) and (5),

```math
                  \mathbb E\sum_i w_i q_{i,t}\le C' n/T .         \qquad (6)
```

With these exact terms inserted, the estimates before normalization have total absolute cell error at most $`\varepsilon/4`$ except with probability at most $`1/12`$ including abort. Use the parent tuning at half tolerance. This guarantee uses the fixed partition for the analysis, with no requirement to succeed for many partitions on the same tape.

Choose $`M=\lfloor x/(2 C_0 n)\rfloor`$, increasing $`C_0`$ to at least one. Then $`M\asymp n^{3/4}`$ eventually satisfies the minimum, $`W=O(h)`$ and $`n/T=O(h^2)`$. The prefix so far costs at most $`x/2`$ in expectation.

**Additional measurements before disclosure.** Independently simulate $`s=\lceil 256\ln n\rceil`$ further singleton counts at **every** site at each of the three long times. At time $t$ write $`\widehat q_{i,t}`$ for the resulting average, with law $`\mathrm{Pois}(s q_{i,t})/s`$. The observations are fresh across all site-time pairs. This includes sites discarded by the inverse. On abort skip all later work and analyze with an independent hypothetical table. The extra expected duration is at most $`en s(6\ell)\le 2en sT=O(n^{3/2}\log n)=o(x)`$. Thus for large $n$ the entire worst expected prefix price is at most $x$. None of these measurements uses the partition.

## Which subsets can depend on the table?

Set $`J=\lceil 2\log_2 n\rceil`$. Round $`w_i`$ down to $`w'_i=W\sum_{j=1}^J 2^{-j} b_{ij}`$ with bits $`b_{ij}`$, using the largest such value at most $`w_i`$. This includes the all-ones expansion when $`w_i=W`$. The absolute loss per weight is at most $`W2^{-J}`$. For a cell $P$ and digit $j$, order the sites with $`P_j=\{i\in P:b_{ij}=1\}`$ first and all others second, increasing in label within each part. View this as a cyclic order with specified start. Conditional on the earlier processing and partition these $dJ$ orders are fixed **independently** of the extra table.

For every time and order, consider all unions of at most two cyclic intervals. There are $`O(n^4)`$ per order. Write $`q(A),\widehat q(A)`$ at that time as on [the reference page](reference.md). With probability $`1-o(1)`$ simultaneously,

1. all site estimates are at most two, and at each time the total estimate is between $`8h`$ and $`C_1 h^2`$,
2. every such set with $`h-4\le\widehat q(A)\le h+2`$ has $`|q(A)-h|\le2\sqrt h`$.

Indeed the first assertion follows from (5) and Poisson tails, taking $`C_1`$ large. Each singleton upper tail is at most $`\exp(-(2\log 2-1)s)`$. For the second, at a fixed set the observed sum times $s$ is Poisson of mean $`s q(A)`$. When $`q(A)\le2h`$, the probability of error exceeding $`\sqrt h`$ is at most $`2e^{-s/6}`$ by the Poisson Bernstein bound. Otherwise the probability of reading at most $`h+2`$ is at most $`e^{-s h/16}`$ by a lower-tail bound. Union over the orders, times and sets proves the assertions. This is where the restriction to simple intervals in (1) matters. No concentration estimate for an arbitrary data-selected subset is presumed.

We also have, simultaneously for the three times except with probability at most $`1/24`$,

```math
                      \sum_i w_i\widehat q_{i,t}\le C_2 h^2 .      \qquad (7)
```

Take conditional expectation over the independent table and use (6) and Markov with $`C_2`$ sufficiently large. Check the observable bounds in item 1 and (7) and use a fixed fallback on failure. Item 2 is only an analysis event. Thus every executed schedule satisfies the resource bounds even on a misleading table.

## Combining the measurements

For each digit of each cell at each long time apply [the decomposition (1)](reference.md#a-decomposition-using-the-other-sites) to its prefix $`P_j`$, using the table at that time. Use depth $J$ and drop the last residual. Multiply each resulting term by $`W 2^{-j}`$ and by the corresponding time multiplier. The rounding error is at most $`W2^{-J} n`$ in each original cell sum. The residual error is at most $`\sum_j W 2^{-j} 2^{-J} n\le W2^{-J} n`$ there because $`q_i\le1`$. Their combined effect on all ten cells and three times is $`O(h/n)=o(1)`$ even at the true, unobserved intensities. The linear combination of true pool means otherwise agrees exactly with the target.

Let $m$ count the requested terms across all cells, digits and times, and $S$ sum their absolute coefficients. For each prefix the estimate is at most $`C_1 h^2`$. Thus (1) gives $`m=O(J(h+J))=O(h\log n)=o(h^{3/2})`$. For one time before multiplying by its coefficient, the absolute coefficient sum is bounded by

```math
 \begin{aligned}
 \sum_{P,j} W2^{-j}\big(\widehat q(P_j)/h+3\big)
 &\le h^{-1}\sum_i w'_i\widehat q_{i,t}+3dW\\[0pt]
 &\le C_2 h+3dW .
 \end{aligned}                                                       \qquad (8)
```

Consequently $`S=O(h)`$. The absolute coefficient sum needs the weighted estimate (7). A separate worst-case number of full pieces for every digit would give a much larger bound.

On surviving schedules implement [the inversion and allocation (3)–(4)](reference.md#inverting-a-fixed-threshold). The complementary output is also a bit at threshold $h$ and is ignored. All repetitions, including every repetition of a background, are charged. On **every** path the additional duration is at most

```math
                   T(m+K h^2 S)=O(T h^3)=O(n^{5/4}).               \qquad (9)
```

Condition on the entire prefix and partition at a fixed input. On the good design event, (4) bounds the sum of absolute biases by $`o(1)`$ and the variance sum by $`O(1/K)`$. The expected sum of absolute centered errors is at most the square root of ten times this variance sum. Choose $K$ sufficiently large at fixed tolerance and then $n$ large. With conditional probability at least $`11/12`$ the total absolute error from rounding, dropping residuals and measuring the remaining terms is at most $`\varepsilon/4`$.

The inherited failure, observable aborts, exceptional table and final noise together cost at most $`1/12+1/24+o(1)+1/12\lt1/3`$. On success the final unnormalized vector has total absolute error at most $`\varepsilon/2`$. Truncate negatives and normalize, with a fixed fallback at zero. This at most doubles that error, so total variation is at most $`\varepsilon/2`$. Largest-remainder rounding to denominator $`\lceil2d/\varepsilon\rceil`$ costs at most another $`\varepsilon/4`$ in total variation. The resulting histogram answers **every** union simultaneously. The same reasoning can reach any fixed smaller failure constant by tightening the tuning, including the original screen abort probability.
