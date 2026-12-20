# Pair intersections determine the state exponent for sparse word targets

VALUE · `i20-value-size` · seat 3 · 20 December 2026 · follows [polynomial sampling](i20-value-size.md) at `efcd2cb2a` and the [list experiment](i20-value.md) at `cd41227be`.

## A sharp state count for the word construction

Keep the binary promise and reusable overlap of the [parent model](i20-value.md#result-and-model). Write $`\varepsilon`$ for the optimum overlap of a pair with $N$ states and $K$ target reports. Assume each target row has all but $`K^{-1/2}`$ mass in a set $`S_x`$, and distinct sets indexed by different states satisfy $`|S_x\cap S_v|\le C=K^{o(1)}`$ for $`x\ne v`$. Then

```math
\varepsilon=K^{-1/2+o(1)}\qquad\Longrightarrow\qquad N\ge K^{3/2-o(1)}.
```

This allows any first sensor with any number of observations. Conversely, on the sequence $`K=4^n`$, there are such targets with $`C=O(\log K)`$, $`N=O(K^{3/2}(\log K)^3)`$, only $`O(K^6(\log K)^3)`$ first-sensor observations and $`\varepsilon=O(K^{-1/2}(\log K)^5)`$. The target rows are smoothed empirical laws of words as before. The estimates on the words hold with probability tending to one under independent sampling. Padding with zero reports extends the power result to intermediate counts if the allowed outside mass is $`2/\sqrt K`$.

The lower bound rules out near-linear restrictions to typical sampled words. Highly intersecting families and the sharp number of observations remain separate questions.

## Necessity by testing a fraction of each good set

By the [finite minimax comparison](../decision-comparison/dc-payoff.md), there exist a prior $`\pi`$ and payoffs $`0\le f_{xi}\le1`$ such that

```math
\sum_{x,i}\pi_x B_{xi}(1-f_{xi})+
\sum_y \max_i \sum_x \pi_x A_{xy}f_{xi}=\varepsilon .
```

Indeed $`1-\mathrm{TV}`$ minimizes the sum of target mass outside an event and simulated mass inside it. Mix over state-event pairs against the common rule and invoke finite minimax. Conditional inclusion probabilities are $f$, and the decoder optimizes separately at each observation.

Set $`G_x=\{i\in S_x:f_{xi}\ge1/2\}`$, let $Y$ be the observation under the prior, and write $`q_y(i)=\Pr(i\in G_X\mid Y=y)`$, $`q_y=\max_i q_y(i)`$. Null observations can be ignored. Since $`\varepsilon\ge K^{-1/2}`$ by the sign bound, even with outside mass up to $`2/\sqrt K`$ we have

```math
\sum_x\pi_x B_x(G_x^c)\le4\varepsilon,\qquad \mathbb E q_Y\le2\varepsilon.
```

Only test states in $`J=\{x:\pi_x\ge1/(4N),\ G_x\ne\varnothing\}`$. They carry at least $`3/4-4\varepsilon`$ in prior-weighted good target mass. Each letter occurs in at most $`8N\varepsilon`$ of their good sets, since its prior inclusion probability is at most $`2\varepsilon`$.

Take $`C\ge1`$, $`\lambda=1/(16C)`$, $`\eta=32\varepsilon/\lambda`$. For each $`x\in J`$ draw $T$ by independently retaining each element of $`G_x`$ with probability $`\lambda`$. This auxiliary choice is independent of the sensor. Write $`h_T(y)`$ for one exact promised answer chosen for each event. The demand, summed with the original prior weights, is

```math
\sum_{x\in J}\pi_x\mathbb E_T B_x(T)
=\lambda\sum_{x\in J}\pi_x B_x(G_x)\ge\lambda/2
```

for sufficiently small $`\varepsilon`$. Here and below the subset law depends on the tested state, but the answer depends only on the resulting event and observation.

Replace $`B_x(T)`$ by its sensor mean. Observations with $`q_y\gt\eta`$ contribute at most $`2\varepsilon/\eta=\lambda/16`$. For a remaining observation and fixed tested $x$, the posterior probability of hitting $T$ in the good set of a random posterior state $V$ is bounded by

```math
\Pr(G_V\cap T\ne\varnothing\mid y,T)
\le \eta+\sum_{i\in T} w_i,\qquad
w_i=\Pr(V\ne x,\ i\in G_V\mid y).
```

Indeed $`\Pr(V=x\mid y)\le q_y`$ since $`G_x`$ is nonempty. Over $`i\in G_x`$, $`\sum w_i\le C`$ by the intersection hypothesis, and each $`w_i\le\eta`$. The random sum has mean at most $`1/16`$ and variance at most $`\lambda C\eta=\eta/16`$. For $`\eta\le\lambda/16`$, the chance that the displayed upper bound exceeds $1/2$ is at most $`\eta`$ by Chebyshev with deviation $1/4$. These tests contribute at most $`\lambda/16`$ more to demand.

For the remaining terms, the posterior misses $T$ with probability at least half. Use $`\Pr(V=x\mid y)\le\eta`$ and charge $`h_T(y)`$ to the posterior misses. After dropping the restrictions on the nonnegative charge, the demand left is bounded above by

```math
\begin{aligned}
2\eta\sum_{x\in J}\mathbb E_T\sum_v \pi_v 1_{\{G_v\cap T=\varnothing\}} B_v(T)\space
&\le 2\eta\lambda\sum_v\pi_v\sum_{x\in J}B_v(G_x\setminus G_v) \\[0pt]
&\le 2\eta\lambda(8N\varepsilon)(4\varepsilon).
\end{aligned}
```

The first expression uses exactness of the **same** event function in state $v$. The last line counts the appearances of each letter outside $`G_v`$. Thus $`3\lambda/8\le64\eta\lambda N\varepsilon^2`$, giving $`N\ge 3\lambda/(16384\varepsilon^3)`$. The conditions on $`\varepsilon`$ and $`\eta`$ hold eventually at the claimed power. No rank, independence or uniform-prior assumption on the experiments entered this argument.

## Sufficiency with fewer sampled states

Take $`n\ge64`$, $`r=2^n`$, $`K=r^2`$, $`N=2^{32}n^3r^3\le r^4`$. Choose $N$ independent uniform words of length $r$ in $`[K]`$. Index them by states, and use target $`(1-1/r)b_x+(1/r)U`$ with $`b_x`$ the empirical distribution and $U$ uniform. Put $`S_x`$ equal to the letters present. Given one word, the number of positions in a second hitting that support is binomial with mean at most one. Its exponential moment at one is at most $`\exp(e-1)`$. Hence all pair intersections are at most $`32n`$ except with probability at most $`N^2\exp(e-1-32n)`$.

### A uniform tail estimate with a cost proportional to event size

Fix an event of size $`t\in[1,K/2]`$, let $`p=t/K`$, and abbreviate $`b=b_x(T)`$ for the event frequency in one word. Use

```math
W=\frac{r(b-p)^2}{\max(p,b)}.
```

Then $`\Pr(W\ge v)\le2\exp(-v/4)`$ for $`v\gt0`$. Indeed $`W\ge v`$ implies the hit count deviates from $rp$ by at least both $`\sqrt{vrp}`$ and $v$, so the [parent binomial estimate](i20-value.md#each-advance-event-is-exactly-reproducible) applies. Integrating the tail above $`512n`$ gives

```math
\mathbb E\exp\left(W1_{\{W\ge512n\}}/8\right)\le1+4e^{-64n}.
```

By independence and Markov, except with probability at most $`\sum_{t=1}^{K/2}K^t\exp(4Ne^{-64n}-8nt)`$, simultaneously for all events we have

```math
\sum_x W_x 1_{\{W_x\ge512n\}}\le64nt. \qquad (1)
```

The two failure probabilities above are each below $1/8$ and vanish with $n$. Fix words satisfying (1). Put

```math
\tau=2^{24}n^3/r,\qquad u=\max(p,\tau),\qquad a=2u.
```

Call a word exceptional when $`|b-p|\gt u/(128n)`$. Then $`\max(p,b)\le129n|b-p|`$ and $`W\ge ru/(128\cdot129 n^2)\ge512n`$. Thus

```math
\sum_{\rm exceptional}\max(p,b)\le(129n)^2(64nt)/r
\le2^{21}n^3t/r.
```

For a uniform state index, write $`P_*`$ for the exceptional probability. Dividing by $N$ gives

```math
\mathbb E[b1_{\rm exceptional}]\le p/(2048r^2),\qquad
P_*\le 1/(2048r^2). \qquad (2)
```

For $`p\ge\tau`$, on ordinary words $`\max(p,b)\le2p`$. By (1) the unconditional mean of $W$ is at most $`512n+64nt/N`$. Hence the variance of $b$ conditional on an ordinary word is at most $`2048np/r`$, by comparison with the mean square deviation from $p$ and division by $`1-P_*`$. Let $`\mu`$ be the conditional mean of $b$ for ordinary words, defined for all $p$.

### A table with uniform hidden positions

Reveal the state in a tagged branch of probability $`1/r`$. Otherwise choose uniformly among $`R=r^9`$ fixed trials. Each trial independently draws $z$ uniform in $`[K]`$ and makes a table with $N$ rows and

```math
m=1+\left\lfloor\frac{z}{2^{26}n^3r}\right\rfloor\le r
```

columns. Each column is an independent uniform permutation of the state indices. At use time the sensor chooses a column uniformly and shows the trial number and the **row number** where the chosen column contains the state. This specifies at most $`N+RN`$ observations. The table is public and fixed across all events.

With uniform state, each trial row and hidden column has conditional probability $`1/(Nm)`$ given the trial. The posterior counts multiplicities exactly. In the other direction, when averaging over table generation at a fixed state and $z$, condition on the chosen column and the row number it selects. The remaining columns are independent, so the other positions on that row give independent uniform state indices **with replacement**.

### Event answers and the two repair margins

On the observed row answer with the first exceptional frequency if any, even on an inactive trial. Otherwise answer zero if $`z\gt aK`$. On active trials $`z\le aK`$ with no exceptions, clip the following number to the unit interval, summing with multiplicities.

```math
\frac{\mu+\sum_{v\ {\rm on\ row}}(b_v(T)-\mu)}{a}.
```

The active fraction in generation is exactly $a$, since $`aK`$ is integral and $`\tau\le1/4`$. Let $`g^*`$ be the list-branch mean over trial generation and hidden column for fixed words, fixed true state and event. Compare it to a version in which **decoys only** are resampled whenever exceptional, independently until ordinary.

* For an exceptional true word this comparison gives exactly $b$ on every trial.
* For an ordinary true word the comparison before clipping has mean $b$, since the ordinary decoys have conditional mean $`\mu`$. On an active trial of size one the numerator is $`b\le p+u/(128n)\le a`$. On an active trial of size at least two, $`p\gt\tau`$ and $`m-1\le rp/(2^{25}n^3)`$. The decoy noise about $b$ has independent centered terms of magnitude at most $`p/(64n)`$ and total variance at most $`p^2/(2^{14}n^2)`$. A clip requires noise of magnitude at least $`p/2`$. At either sign of $`s=32n/p`$ the centered log moment generating function is at most $`s^2`$ times the total variance by $`e^v\le1+v+v^2`$ for $`|v|\le1`$. Markov bounds the clipping probability by $`2e^{-16n+1/16}`$. The change on clipping is at most $`m/a\le r^2`$, so its mean cost is at most $`r^{-5}`$.

If a decoy is exceptional, reverting to the actual row can lower the answer by at most one. An increase is at most the sum of exceptional decoy frequencies. Indeed either the exceptional true word still wins, or the rule uses one of those decoys instead of a nonnegative answer. These statements also cover inactive trials. By (2),

```math
g^*-b\le p/(2048r)+r^{-5},\qquad b-g^*\le1/(2048r)+r^{-5}.
```

Conditional on the word table, average the actual answers over the hidden column within each trial. These bounded variables are independent across trials. As in [polynomial sampling](i20-value-size.md#exact-answers-survive-sampling), the empirical mean $g$ differs from $`g^*`$ by at most $`1/(8r^3)`$ simultaneously for every index and event, except with probability at most $`2N2^K\exp(-r^3/32)\lt1/8`$. Since $`p\ge1/r^2`$ and $`1-p\ge1/2`$, we obtain

```math
g-b\le p/(r-1),\qquad b-g\le(1-p)/(r-1).
```

Consequently $`p+(r-1)(b-g)`$ is a valid reveal probability, yielding exactly the target mean. This evaluation uses the observed index only on the tagged branch. Larger events use complements and trivial events use constants.

### Cost against a common reporting rule

Average over words and trials before fixing the table. In a uniform observed row, the probability of any repeated index is at most $`r^2/N`$. Charge a full hit in that case. Otherwise the listed words are independent uniform words, since their indices were drawn independently of their contents. The [occupancy bound](i20-value.md#every-reusable-rule-has-small-overlap) upper bounds the expected largest posterior support hit on a row by $`(\log K+e-1)/m`$ in this case. Averaging over $z$, the expected bound on the list branch is therefore at most

```math
H=\frac{r^2}{N}+(\log K+e-1)\frac{2^{26}n^3}{r}(1+\log K).
```

This includes all one-column trials, of probability at most $`2^{26}n^3/r`$. The chance of a direct reveal is $`1/r`$. By Markov, except with probability at most $1/4$ the posterior bound averaged over trial and row is at most $4H$. Intersect this with the two good word properties and the conditional sampling guarantee above. They hold together with positive probability. For such a fixed table every common decoder has minimum overlap at most $`2/r+4H`$, charging the target smoothing in addition to the direct reveal. The estimate uses the prior only to bound a minimum by an average. This concludes the upper construction.

## Verification and limits

```sh
python3.13 -B metrics/information-dec20/i20-value-intersections.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-value-intersections.lean)
```

The [rational controls](i20-value-intersections.py) checked 648 posterior rows including 504 with repeated indices, the conditional decoy counts, 56 subset tests and 30 parameter cases. [Lean 4.19.0](i20-value-intersections.lean) verified the asymmetric correction, its two error margins and the weighted count inequality used in the charge, with `propext`, `Classical.choice` and `Quot.sound` only. These checks do not formalize concentration, minimax or either theorem. The supervisor separately checked the permutation posterior and decoy conditioning. Full replication and literature priority are separate.

A direct test on the whole set $`G_x`$ can meet every other good set even when pairs intersect only once. Independent thinning is needed for the posterior miss estimate used here. The proof also works if the posterior-weighted sum of intersections excluding the tested state is at most $C$ on every retained observation. Without such control, the random sum can have large mean and the charge can fail. A general state lower bound would need to handle that case or rule it out.
