# Learning from independent approximate cut fits without seeing them

RANK · `i20-rank-robust` · 20 December 2026 · start `2abaff2e8` · [exact rank from samples](i20-rank-samples.md) at `b79d67ac4` · [known target and fits](i20-rank-realization-cost.md) at `1901121d8`

## Result

Let $P$ be a probability law on $N$ letters, with alphabet sizes at most $q$ and symbols indexed from zero. For each internal cut $`1\le t\lt N`$ let $`F_t`$ be any **nonnegative joint probability table** on prefixes and suffixes at that cut of ordinary rank at most $`r\ge1`$. Write $`\alpha_t=D(P,F_t)`$, where $D$ denotes half the absolute sum distance. These fits can be unrelated. The learner knows neither the tables nor the errors. It is given $`N,q,r`$, the alphabets, rational parameters $`0\lt\varepsilon\le1`$ and $`0\lt\zeta\lt1`$, and access to fresh independent samples of the remaining suffix of $P$ given any positive prefix including the empty one.

It outputs rational sequential stochastic kernels whose word law $G$ satisfies, with probability at least $`1-\zeta`$,

```math
D(P,G)\le 4(r+1)\sum_{t=1}^{N-1}\alpha_t+\varepsilon .
```

The bound applies with the best such fit at each cut by fixing minimizers before sampling. With $`L=\lceil(4r+24)N/\varepsilon\rceil`$, $`\tau=1/L`$, use the cap

```math
W=2r\left(1+2\big(1+\lfloor\sqrt{5rL}\rfloor\big)\right)^{r-1}
=O_r\!\left((N/\varepsilon)^{(r-1)/2}\right).
```

This counts all persistent labels. Time and horizon are external, so encoding time internally would cost a factor at most $`N+1`$. Fresh random bits suffice to sample rational rows locally by rejection in finite expected time. The deployed process needs no oracle, shared seed, prefix storage or offline fit data. For fixed rank, the learning query and bit bounds are polynomial in $`N,q,1/\varepsilon,\log(1/\zeta)`$ and input bit length, with no conditioning parameter. The prefix oracle can return just a next letter at a factor $N$ in queries. All queries are on prefixes of positive probability.

## What to estimate

Use $`p_u`$ for the true suffix law given a positive prefix $u$. Write $`q_u`$ for the corresponding normalized row of $`F_t`$, substituting any one of its normalized nonzero rows if the row is zero. The $`q_u`$ lie in a linear space of dimension at most $r$. Set $`e_u=D(p_u,q_u)`$. Inserting the unnormalized fitted rows between the true joint rows and $`P(u)q_u`$ shows

```math
\mathbb E_{u\sim P_t} e_u\le\alpha_t+D(P_t,(F_t)_{\rm prefix})\le2\alpha_t
```

for the true prefix marginal $`P_t`$. These quantities are used only to analyze the learner.

Learn the kernels **backwards**. At cut $t$ the retained labels have names $`v_j`$ given by positive prefixes, word continuation laws $`G_j`$ from the kernels already constructed, and rounded costs $`C_j\in\{0,\tau,\ldots,1\}`$. On the success event $`D(p_{v_j},G_j)\le C_j`$. The next layer up uses the function

```math
J_t(u)=\min\left(1,\min_{\lambda\in\Delta}
\left[D\!\left(p_u,\sum_j\lambda_j p_{v_j}\right)+\sum_j\lambda_j C_j\right]\right),
\qquad M_t=\mathbb E_{u\sim P_t}J_t(u),
```

with $\Delta$ the label simplex. Each feasible mixture of generated continuations has error bounded by its own capped objective by convexity. At cut $N$ one dummy label gives the empty suffix and $`J_N=0`$. Distances use the actual conditional laws behind the names, so learning can compare alternative labels with the same continuation and very different costs.

## A backward step

For each internal cut $t$ draw $m$ independent prefixes $`x_i`$ from fresh full samples truncated at $t$, independently of later layers. Repeats are allowed. At the root use only the empty prefix. The budgets below ensure the stated estimation accuracies simultaneously.

For each candidate $`x_i`$ estimate its next-letter law by empirical frequencies $`\widehat p_i(a)`$ with TV error at most $\tau$. Use only observed children. For each such child $`x_i a`$ approximate the uncapped minimization defining $`J_{t+1}(x_i a)`$. Use a distance estimate with uniform error at most $\tau$ over mixtures. Return a feasible $`\lambda_{ia}`$ within $\tau$ of the empirical minimum, with achieved empirical objective $`f_{ia}`$. Then

```math
b_{ia}=\min(1,f_{ia}+\tau)
\le J_{t+1}(x_i a)+3\tau
```

bounds the actual child error. At the terminal cut use the dummy and zero child error. The candidate kernel and certificate are

```math
K_{t+1}(i,a,j)=\widehat p_i(a)\lambda_{ia,j},\qquad
C_i=\min\left(1,\tau\left\lceil
\frac{\tau+\sum_a\widehat p_i(a)b_{ia}}{\tau}
\right\rceil\right).
```

Unobserved letters get zero probability. First change the letter frequencies while keeping true child laws, then substitute the generated mixtures. This proves the certificate. Moreover, writing $`H_i=\sum_a P(a\mid x_i)J_{t+1}(x_i a)`$ over positive children, we have

```math
C_i\le H_i+6\tau .
```

Indeed replacing empirical weights by true weights on the bounded function $`J_{t+1}`$ costs at most $\tau$, child estimation at most $`3\tau`$, and the letter allowance and rounding each cost $\tau$. At the root finish with this kernel. Its TV error is at most $`M_1+6\tau`$. At each internal cut compress the candidates as follows.

## Recovering a useful low-dimensional approximation

Abbreviate $`p_{x_i},q_{x_i},e_{x_i}`$ by $`p_i,q_i,e_i`$. Enumerate every subset $I$ of one to $r$ sample indices as possible anchors. For each $I$ and each $i$, fit an affine combination

```math
R_i=\sum_{j\in I}a_{ij}p_j,\qquad \sum_j a_{ij}=1 .
```

These are signed proxies, never output distributions. Enumerate multiples of $`\tau/r`$ in $`[-3/\tau,3/\tau]`$ for all but the last coefficient, which is determined by the sum. Minimize the estimated $`D(p_i,R_i)`$ separately per row. Choose the subset minimizing the resulting mean. A single measurement matrix for this cut gives uniform error at most $\tau$ on all trials. Use $`U_i`$ equal to the selected estimate plus $\tau$. Then $`D(p_i,R_i)\le U_i\le1+2\tau\le2`$ since a single pure anchor is always feasible.

**Why such anchors exist.** In fixed linear coordinates on their span take a basis of maximal absolute determinant among the vectors

```math
q_i/(e_i+\tau).
```

There are at most $r$ basis elements. By replacing one column at a time, all expansion coefficients of the displayed vectors in this basis have magnitude at most one. Undoing the scaling gives $`q_i=\sum_j a_{ij}q_j`$ with

```math
|a_{ij}|(e_j+\tau)\le e_i+\tau,\qquad |a_{ij}|\le2/\tau .
```

The coefficients sum to one by mass. Consequently the cost of using these coefficients on the **actual** anchors is at most

```math
e_i+\sum_j|a_{ij}|e_j\le(r+1)e_i+r\tau .
```

Rounding the free coefficients toward zero and adjusting the last moves the coefficient vector by at most $`2\tau`$ in absolute sum norm, hence increases $D$ by at most $\tau$. Accounting also for the measurement error of this competitor and the upper allowance of the chosen fit gives, with bars denoting candidate averages,

```math
\overline U\le(r+1)\overline e+(r+3)\tau .
```

No estimate of the unknown row errors is needed to search for this subset.

## Compressing and generalizing the candidates

Compute the points $`(a_i,U_i+C_i)`$ in affine dimension $`b\le r`$. Their images $`(R_i,U_i+C_i)`$ under the affine map induced by the anchors have diameter at most five in the maximum of half absolute sum and absolute scalar difference. Indeed $`D(R_i,R_j)\le U_i+1+U_j`$ and the scalar lies in $`[0,3]`$.

Use the rational [chart and hull selection](i20-rank-search.md) from `53665e3ee`. Translate by the first point, take a maximum determinant basis among differences from that point and use its coordinates. All coordinates have magnitude at most one. Each basis vector has image norm at most five under the linear part. Retain one point if $`b=0`$. Otherwise begin with a first-coordinate maximizer and repeatedly add a support maximizer in a direction of the dual cube with support deficit greater than $`\delta=\tau/5`$, stopping when none exists. The maximum deficit is the largest coordinate absolute sum distance to the retained hull by norm duality. It can be found by enumerating vertices of the cells on which the retained support function is linear. On each such cell the deficit is convex and attains a maximum at a vertex.

For clarity, any chosen unit Euclidean direction after normalizing has support gap greater than $`\delta/\sqrt b`$ over earlier points, with the first point also a support maximizer. From each selected point follow its direction out to the sphere of radius $`2\sqrt b`$, a distance at least $`\sqrt b`$. The displacement of the resulting marks dotted with the difference $z$ of their points is at least $`\|z\|_2^2+\delta`$, since the earlier direction was maximizing too. Hence marks are separated by at least $`2\sqrt\delta`$. The [shell volume bound](i20-rank-realization-cost.md#convex-approximation-by-actual-representatives) gives at most $`2b(1+2\sqrt{b/\delta})^{b-1}\le W`$ labels.

For every $i$ there consequently exists a probability vector $\theta$ over retained indices with

```math
D\!\left(R_i,\sum_j\theta_jR_j\right)\le\tau,\qquad
\sum_j\theta_j(U_j+C_j)\le U_i+C_i+\tau .
```

Deploy the actual candidate kernels at retained indices with their rounded costs $`C_j`$. The weights $\theta$ are used only for analysis. Comparing the actual rows through their proxies yields

```math
J_t(x_i)\le U_i+\tau+\sum_j\theta_j(U_j+C_j)\le2U_i+C_i+2\tau .
```

**From training loss to population loss.** Although selection uses all samples, the bounded function $`J_t`$ uses just the names of at most $W$ indexed candidates and their rounded costs. For each fixed nonempty subset of such indices and fixed grid costs, condition only on those prefix samples. The remaining samples are independent draws from $`P_t`$, so Hoeffding applies to their mean loss under this fixed function. Omitting the indexed points moves the full mean by at most $`W/m`$. Choose $`m\ge WL`$ with

```math
2(m-W)\tau^2\ge \log\left(10N(1+m(L+1))^W/\zeta\right).
```

The power counts an upper bound on all index and cost assignments by padding a list with blank slots. A union bound then gives $`M_t\le\overline{J_t(x_i)}+2\tau`$ except with probability $`\zeta/(10N)`$. This does not condition on which indices were selected.

With the same failure allowance each, $`\overline e\le2\alpha_t+\tau`$ and $`\overline H\le M_{t+1}+\tau`$ by Hoeffding. For the latter condition on the already trained later layers. Combining,

```math
M_t\le 2\overline U+\overline C+4\tau
\le M_{t+1}+4(r+1)\alpha_t+(4r+19)\tau .
```

The future loss enters just once. Summing and including the root proves the stated error bound. At no stage is the actual history of the generated process assumed to equal the training prefix of its label.

## Measurement, optimization and bit budgets

The following extends the [shared measurements](i20-rank-samples.md#estimating-all-required-convex-distances-at-one-cut) to signed coefficients. Use at most two lists per layer. One holds the $m$ current candidates. The other holds the next retained names followed by every observed child of every current candidate. Skip the respective lists at the root and terminal step when unnecessary. Condition on each list before collecting its own fresh measurements.

For a list of $\ell$ positive prefixes with conditional rows $`p_j`$, set $`A=8rL`$. Require uniform additive error $\tau$ for

```math
D(c)=\tfrac12\left\|\sum_j c_j p_j\right\|_1,\qquad \|c\|_\infty\le A .
```

This covers unit target minus any mixture and unit target minus every trial anchor combination, whose coefficient absolute sum is at most $`2+6rL`$. Draw $B$ independent suffixes from each list member. At each observed suffix $y$ estimate each $`p_j(y)`$ independently by walking along $y$, multiplying the fractions matching the next required letter in $K$ fresh conditional samples per step. Stop and return zero upon any zero count. All extensions have witnessed positive probability. Divide the estimated vector by its sum or return the zero vector when the sum vanishes. Stack these vectors as rows of $Z$ and use $`\widehat D(c)=\|Zc\|_1/(2B)`$.

Indeed, the expected absolute sum error of the product estimates for each law, summed over all suffixes, is at most $`N\sqrt{q/K}`$. One can couple individual estimates to entries of an empirical conditional tree for this expectation. At each node the multinomial variances give expected absolute sum error at most $`\sqrt{q/K}`$, and replacing transitions from the end charges each node its true probability. For $`s=\sum_j p_j(y)`$ and the exact and estimated normalized rows $`z,\widehat z`$,

```math
s\|z-\widehat z\|_1\le 2\sum_j|p_j(y)-\widehat p_j(y)|
```

by adding and subtracting the estimated mass times the estimated normalized row. The [parent Lean proof](i20-rank-samples.lean) includes zero estimated mass. The average sampling law is $`s/\ell`$ and fresh measurements are independent of the sampled source given $y$. With exact normalized rows this gives an unbiased estimate. Hence the bias is at most $`\ell A N\sqrt{q/K}`$. Take

```math
K=16\ell^2 A^2 N^2qL^2,\qquad
B\ge2\ell A^2 L^2\log\left(20N(1+8A\ell L)^\ell/\zeta\right).
```

The bias is at most $`\tau/4`$. On the cube grid of mesh $`\tau/(4\ell)`$, the empirical estimate at each point averages $`\ell B`$ independent variables in $`[0,\ell A/2]`$. The Hoeffding probability of a deviation exceeding $`\tau/4`$ is at most $`2\exp(-B\tau^2/(2\ell A^2))`$. Union over the grid and use that both functions have Lipschitz constant at most $`\ell/2`$ in max norm. The resulting error is at most $\tau$ with failure probability at most $`\zeta/(10N)`$ per list. This grid requires no enumeration.

For the first-letter estimates take

```math
K_0\ge q^2 L^2\log(20Nmq/\zeta)/8 .
```

Hoeffding at coordinate tolerance $`2\tau/q`$ and a union bound over at most $`mq`$ coordinates give the same failure allowance per layer. Together with the three generalization events this costs at most six allowances per layer. The proof of success does not depend on estimates being accurate on earlier layers in the training order. If a selected $`U_i`$ exceeds two or the label cap would be exceeded, return a fixed one-label law. Thus all runs have bounded resources.

**Solving for child weights.** Use projected subgradients on the label simplex, adding the cost vector to the [parent subgradient](i20-rank-samples.md#rational-optimization-and-the-number-of-labels). Each component has magnitude at most $`\ell/2+1`$, hence squared norm at most $`4\ell^3`$. Starting uniformly, take step $`s_0=\tau/(4\ell^3)`$ and keep the best of $`T=\lceil8\ell^3/\tau^2\rceil`$ tested iterates. The squared simplex diameter is at most two. Expanding squared distance to a minimizer at each step and using nonexpansiveness of projection, the summed subgradient inequality gives objective gap at most $`1/(s_0 T)+2s_0\ell^3\le\tau`$. For two labels, testing segment endpoints and absolute-value breakpoints suffices.

**Finite work.** Use the bit length of the ceiling of each logarithm argument to upper bound the natural log, rounding counts upward. Double $m$ from $`WL`$ until its inequality holds with that replacement. This stops at polynomial size since $`\log m=O(\sqrt m)`$, and computing the powers in the log arguments uses polynomial bit lengths. The number of suffix calls is bounded by

```math
Nm(1+K_0)+\sum_{\rm lists}\ell B(1+\ell NK),\qquad \ell\le W+qm .
```

The measurement denominators have bit length $`O(N\log(2K)+\log(2\ell))`$ by common path length. Use a common denominator consisting of their product times $`2BL`$ for every possible subgradient at that list. Project by subtracting the threshold found by sorting and clipping at zero. Iterating only adds the bit lengths of this common denominator, the step denominator and a divisor at most $\ell$ per step to the current common denominator length. Future costs are always rounded, so kernel bit lengths do not compound across cuts.

The anchor search examines at most $`\sum_{k=1}^{\min(m,r)}\binom mk m(1+6rL^2)^{k-1}`$ trials. The rational chart, fixed-dimensional determinants and support cell enumeration use polynomial bit work at fixed $r$. Each output row has at most $`qW`$ entries. These are polynomial bounds at fixed rank even with the explicit enumeration and with unsuccessful runs included.

## Comparison and tests

[Liu and Moitra v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) already show efficient conditional learning at **exact** rank, polynomial even in rank. Their [Algorithm 6](https://arxiv.org/pdf/2411.07536v1#page=28) updates a vector of coefficients by optimization. That guarantee does not directly bound paid stochastic labels or handle the separate approximate fits here. [The exact-rank paid compiler](i20-rank-samples.md) has the better exponent $`(r-2)/2`$ for $`r\ge2`$ and uses one label at rank one. This robust construction matches the label exponent of [the offline approximate compiler](i20-rank-realization-cost.md) at the cost of a factor $`r+1`$ in the fit term. It uses positive-prefix samples from the true law and assumes probability tables as fits. There is no signed-fit claim, guarantee from unconditional samples alone, variable-rank polynomial bound or priority claim.

[Python](i20-rank-robust.py) implements the bounds using the two earlier scripts. For two anchors it skips grid points in linear intervals by checking the grid ends and neighbors of breakpoints. Its finite diagnostics deliberately reduce counts.

* In the [adversarial tie](i20-check-realization.md#an-adversarial-tie-at-an-exact-cut) the first letters $R,C$ have identical conditional means zero, $D$ has mean one and $W$ has mean one third. Misleading fitted rows at later cuts can make a blind rule err by $`1-4h/3`$ despite aggregate fit error $`4h`$. On an exact profile ordered $`R,C,D,W`$, setting the future price of $R$ to one and all others to zero selects $`C,D,R`$. It keeps the cheap representative. Anchors $`R,W`$ suffice even for $D$ by signed extrapolation. A charged solve on the identical pair chooses $C$ exactly, and the cheap pair reproduces all four continuations. A three-label projected solve also reaches zero.
* Running the whole compiler with seed 432 on the eight-letter true tie law at $`h=2^{-30}`$ uses 141,836 suffix calls, checks positive prefixes and gives widths $`1,3,3,3,3,3,3,1`$ and TV about 0.01657. The counts $`(m,K_0,B,K,T)=(3,2000,3,16,10)`$ carry no confidence claim.
* A second law gives $`(0,0,0)`$ mass $`1-h`$ and $`(1,j,j)`$ mass $`h/64`$ each for $`1\le j\le64`$. Its second cut has ordinary rank 65 by the diagonal submatrix. Both cuts admit the all-zero-word fit of rank one at TV $h$. On the all-zero transcript with counts $`(4,20,2,4,6)`$ the learner calls only all-zero prefixes, 866 calls total, and pays exactly $h$ in word TV. This transcript occurs with probability at least $`1-866h`$ by a union bound. The test fixes that transcript and checks the generated law directly.

[Lean](i20-rank-robust.lean) checks the weighted anchor inequality, the actual mixture charge through the proxy hull, and the one-step population recurrence (`RobustCompiler.anchor`, `transfer`, `layer`). All report `propext`, `Classical.choice` and `Quot.sound`. The determinant, convex geometry, statistical and complexity proofs are handwritten. Independent review is open.

```sh
python3.13 -B metrics/information-dec20/i20-rank-robust.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-robust.lean)
```
