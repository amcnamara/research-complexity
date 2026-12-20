# Learning a finite generator when the fitted rows can disagree

**CHECK · i20-check-robust · 20 December 2026.** I verified the [conditional learner](i20-rank-robust.md) at `2f7b0149b` against the [offline construction](i20-rank-realization-cost.md) at `1901121d8`. My earlier [offline review](i20-check-realization.md) covered representative switching. Before reading the new proof I flagged adaptive sample reuse, tiny rows, conflicting successors, ties and the choice of observations for assessing loss.

For the true law $P$ on $N$ letters of alphabet sizes at most $q$, assume only that each internal joint prefix-suffix table admits a probability table of ordinary rank at most $r$ at TV error $`\alpha_t`$. Give the learner fresh independent samples of the remaining suffix at any positive prefix. With probability at least $`1-\zeta`$ the learned stochastic kernels have word law $G$ satisfying

```math
D(P,G)\le4(r+1)\sum_{t=1}^{N-1}\alpha_t+\varepsilon.
```

Here $D$ is half the absolute sum, also used on signed vectors. For $`L=\lceil(4r+24)N/\varepsilon\rceil`$, $`\tau=1/L`$ the persistent label bound is

```math
W=2r\left(1+2(1+\lfloor\sqrt{5rL}\rfloor)\right)^{r-1}.
```

The transition layer and horizon are supplied externally. An internal clock costs at most another factor $`N+1`$. The learner uses polynomial bit work and queries at fixed rank. Deployment uses only the label and fresh coins, with rational row sampling by rejection in finite expected time.

[Liu and Moitra v1, Definitions 1.1–1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) give polynomial conditional learning in the rank for exact conditional matrices, with an efficient sampler. Restricting to positive prefixes, transposing and scaling each conditional by its prefix mass preserve rank. Here the **true** conditional matrices can have arbitrarily large rank, as in the [rare diagonal example](i20-rank-robust.md#comparison-and-tests). Their theorem alone supplies neither a bound for this promise nor the displayed label count. The offline proof allows the fit term with coefficient four, given the target and fits. Learning here needs neither as explicit data.

## A path calculation for the measurements

Condition on the entire list of $`\ell`$ prefixes before taking fresh measurements. It can include repeated prefixes and previously selected labels. For a fixed positive suffix $y$ of any given row $p$, let $`d_i`$ be its true successive conditional probabilities along its path. Preassign independent random counts $`H_i\sim\mathrm{Binomial}(K,d_i)`$ for the analysis only. The product estimate divided by the true mass equals $`\prod_i T_i`$ for $`T_i=H_i/(Kd_i)`$, including paths stopped after a zero count. For a suffix with true mass zero the first impossible letter has zero count almost surely whenever reached. Later nodes need no oracle access.

For the positive case telescope the products, using independence and mean one for every earlier product. This gives

```math
\mathbb E|\widehat p(y)-p(y)|\le p(y)\sum_i\mathbb E|T_i-1|\le p(y)\sum_i\sqrt{\frac{1-d_i}{K d_i}} .
```

Summing in $y$ averages the last factors under the true next-letter laws. At each node with positive child probabilities $`d_a`$, Cauchy–Schwarz gives $`\sum_a\sqrt{d_a(1-d_a)}\le\sqrt{q-1}`$. Hence the expected absolute errors summed over all suffixes are at most $`N\sqrt{(q-1)/K}`$. There is no inverse minimum probability in this bound.

Let $`s(y)=\sum_j p_j(y)`$ and $`z_j(y)=p_j(y)/s(y)`$ on its support. Estimate and normalize afresh for each sampled occurrence, even when the same suffix recurs. Set the vector to zero at zero estimated total. The normalization inequality

```math
s(y)\|\widehat z(y)-z(y)\|_1\le 2\sum_j|\widehat p_j(y)-p_j(y)|
```

holds by inserting the estimated total times the estimated vector, also when it vanishes. For each coefficient vector $c$ in the cube of radius $`A=8rL`$, use $B$ independent suffixes per list member and divide the sum of $`|\widehat z\cdot c|`$ by $`2B`$. With exact rows the pooled sampling weights are $`s(y)`$ after division by $B$, yielding $`D(c)=\|\sum_j c_j p_j\|_1/2`$ in expectation. Fresh counts make their conditional law given $y$ independent of the source index, so bias is at most $`\ell A N\sqrt{q/K}\le\tau/4`$ for $`K=16\ell^2 A^2N^2qL^2`$.

Each of $`\ell B`$ summands rescaled to an average is in $`[0,\ell A/2]`$. At each grid point Hoeffding gives deviation above $`\tau/4`$ with probability at most $`2\exp(-B\tau^2/(2\ell A^2))`$. The mesh $`\tau/(4\ell)`$ gives at most $`(1+8A\ell L)^\ell`$ grid points. Both exact and measured distances are $`\ell/2`$ Lipschitz in max norm. Thus the [specified sample size](i20-rank-robust.md#measurement-optimization-and-bit-budgets) gives uniform error at most $\tau$ with failure probability at most $`\zeta/(10N)`$ per list. This includes adaptive signed extrapolations. There is no need to enumerate the measurement grid.

## Checking the backward construction

For each retained name $`v_j`$ its rounded price $`C_j`$ upper bounds the TV of its generated suffix from the true conditional $`p_{v_j}`$. Let $`J_t(u)`$ be the minimum over probability weights on retained names of

```math
\min\left(1,D\left(p_u,\sum_j\lambda_j p_{v_j}\right)+\sum_j\lambda_j C_j\right),
\qquad M_t=\mathbb E_{P_t}J_t .
```

Here $`P_t`$ is the true prefix marginal. The last dummy has cost zero. Given a sampled candidate $`x_i`$, use only observed child letters. Each child mixture has actual suffix error at most its measured objective plus $\tau$, capped at one, by convexity and the price invariant. A solve to additive $\tau$ and a second measurement allowance put that cap at most $`3\tau`$ above the minimum $`J_{t+1}`$. Let $`H_i=\mathbb E[J_{t+1}(x_i a)\mid x_i]`$ using true next-letter probabilities.

The candidate emits the empirical next letter and takes this child's stochastic mixture of successors. Changing the letter law costs at most $\tau$ on the simultaneous frequency event. Substituting the chosen mixtures then costs at most the empirical weighted capped errors. Round this sum including the letter allowance up on the $\tau$ grid and cap at one. This proves the price invariant. Comparing with $`H_i`$ spends $`3\tau`$ on the child minima, $\tau$ on changing weights of a unit-interval function, $\tau$ on the letter allowance and $\tau$ on rounding. Thus $`C_i\le H_i+6\tau`$. No comparison assumes that the generator has actually emitted the name of its label.

## Why signed pivots and prices suffice

Normalize each fitted row $`q_i`$, replacing any zero row by any normalized nonzero row. Write $`e_i=D(p_i,q_i)`$ for candidate error. Adding and subtracting the unnormalized fit costs the joint TV and the prefix marginal TV, so $`\mathbb E e_i\le2\alpha_t`$ even on missing rows.

Use the maximum absolute determinant of a basis selected from $`q_i/(e_i+\tau)`$ in coordinates of their span. A larger than unit expansion coefficient would increase that determinant by column replacement. Undo scaling to express $`q_i=\sum_j a_{ij}q_j`$. Unit masses imply $`\sum_j a_{ij}=1`$ and

```math
|a_{ij}|(e_j+\tau)\le e_i+\tau,\qquad D\left(p_i,\sum_j a_{ij}p_j\right)\le (r+1)e_i+r\tau.
```

Free coefficients have magnitude at most $`2/\tau`$. Rounding them towards zero at mesh $`\tau/r`$ and restoring the affine sum changes half the absolute sum by at most $\tau$. In all searched combinations including the dependent last coefficient, the difference from the target uses coefficient absolute sum at most $`2+6rL\le A`$. Optimizing the measured mean over subsets and rounded coefficients, then adding $\tau$ per row to the measured distance, therefore gives bounds $`U_i`$ on the true distances to the selected signed proxies $`R_i`$, with

```math
0\le U_i\le1+2\tau,\qquad \overline U\le(r+1)\overline e+(r+3)\tau .
```

The pointwise cap uses a pure anchor. The average comparison uses the weighted basis only as a competitor. The selection procedure need not know the fitted laws or their errors.

Use points $`(a_i,U_i+C_i)`$ in the affine coefficient space with one price coordinate. Its dimension $`b\le r`$ follows from the affine sum. Images $`(R_i,U_i+C_i)`$ have diameter at most five under the maximum of $D$ and absolute price difference, by comparison to the true rows. In the maximum-determinant chart on differences from one point all coordinates have magnitude at most one, and each basis difference maps to norm at most five. A coordinate absolute sum error $`\tau/5`$ therefore covers both images to $\tau$.

The support search in the dual cube gives that coordinate error by separation. Within each cell where the retained support is linear, the gap is convex so it suffices to check vertices. The first point maximizes a support direction. For every later point its direction after normalization beats all earlier points by more than $`\tau/(5\sqrt b)`$. Extend each direction to the sphere of radius $`2\sqrt b`$. The extension lengths are at least $`\sqrt b`$. For two points with difference $z$, dotting their sphere-mark difference against $z$ gives at least $`\|z\|_2^2+\tau/5`$, since the earlier point also maximized its own direction. Hence mark separation is at least $`2\sqrt{\tau/5}`$. Disjoint open balls of half this radius fit in the spherical shell, yielding $`2b(1+2\sqrt{5bL})^{b-1}\le W`$ by the [offline shell estimate](i20-check-realization.md). Dimension zero needs one point.

For each candidate, take hull weights $\theta$ on retained indices witnessing this error. They need not be used at deployment. By testing the event maximizing the row difference and paying the two proxy errors,

```math
J_t(x_i)\le U_i+\tau+\sum_j\theta_j(U_j+C_j)\le2U_i+C_i+2\tau .
```

The scalar includes both the anchor approximation error and the actual future charge. Only stochastic kernels at retained names enter the deployed law.

## Selection bias, whole-word error and cost

A fixed subset of at most $W$ **indices**, with fixed prices on the grid, determines the function $`J_t`$ once those sampled names are given. It does not require the actual successor kernels. Conditional on the indexed prefixes, all other prefix draws at this layer remain independent with law $`P_t`$. Hoeffding bounds the probability their mean loss undershoots the population by more than $\tau$ by $`\exp(-2(m-W)\tau^2)`$. Including the indexed points can reduce the full mean by at most $`W/m\le\tau`$. There are at most $`(1+m(L+1))^W`$ padded index-price lists, even allowing repeated names. Use the parent's bound on $m$ before choosing a list. This proves $`M_t\le\overline{J_t(x_i)}+2\tau`$ for the selected list. Conditioning directly on winning indices would invalidate the independence step.

The fit errors use a fixed comparison table chosen before sampling. For $`H_i`$ condition just on later trained layers, independent of this batch. Hoeffding gives $`\overline e\le2\alpha_t+\tau`$ and $`\overline H\le M_{t+1}+\tau`$. The two measurement lists each use fresh samples, including after child selection. The empirical letter estimate uses coordinate tolerance $`2\tau/q`$ and a union over at most $`mq`$ entries. With the parent's counts these three estimates and the three generalization events each cost at most $`\zeta/(10N)`$ per layer. Adaptive histories cause no additional factor because each fresh bound holds conditionally, without assuming the later layers succeeded. Aborted runs can use a fixed fallback and are unnecessary on the simultaneous event.

Thus on that event,

```math
M_t\le2\overline U+\overline C+4\tau\le M_{t+1}+4(r+1)\alpha_t+(4r+19)\tau .
```

The root adds at most $`6\tau`$ to $`M_1`$. Starting from zero terminal cost proves the claimed global bound, including a single letter without internal cuts.

The learner uses suffix calls bounded by $`Nm(1+K_0)+\sum_{\rm lists}\ell B(1+\ell NK)`$ with $`\ell\le W+qm`$. Positive prefixes arise by truncation or an observed next letter only. The logarithms in the counts can be bounded by integer bit lengths. At fixed rank the width, the doubling search for $m$, anchor enumeration and support-cell vertex enumeration are polynomial in the stated parameters. For the child objective the projected subgradient squared norm is at most $`4\ell^3`$ including prices. Squared simplex diameter two, step $`\tau/(4\ell^3)`$ and at least $`8\ell^3/\tau^2`$ iterations give the $\tau$ gap by summing squared-distance decreases. Each normalized measurement has denominator of bit length $`O(N\log(2K)+\log(2\ell))`$ since path denominators agree. A product of all such denominators times $`2BL`$ covers every subgradient. Projection adds only the step and common denominator lengths and an active count divisor of at most $\ell$ per iteration. Future prices are rounded, so these lengths do not multiply across training layers.

## Exact adversarial controls

[Python](i20-check-robust.py) uses independent finite calculations with rational arithmetic.

* At a cut five names have fitted ternary rows $`(1-u,u,0)`$ with parameters $`0,h,h,h/2,1`$. The last true row is instead $`(0,0,1)`$. Give the third prefix probability $`1-4m_0`$ and the other four probability $`m_0=2^{-40}`$ each. The fit error is $`m_0`$. The unique unweighted determinant choice uses the corrupted endpoint, leaving no mass on the second symbol in the actual span. The weighted choices use zero and either copy of $h$. At $`L=128`$ and $`h=1/4,1/128`$ they extrapolate with coefficients four and 128 respectively. Assign the second label continuation $`(0,0,1)`$ and price one, with other labels exact at price zero. Choosing that expensive copy blindly for both identical targets gives joint word TV $`1-3m_0`$. Choosing the cheap one gives zero. This local certificate test makes no claim about how often any training transcript occurs.
* Two repeated rows, a third different row and only two draws per path step give a zero estimated total with probability about 0.12347. Exhaustion of the count laws verifies unbiased raw entries, the path bound and the normalized bias inequality under signed coefficients $`(31,-32,1)`$. These deliberately low counts test the inequalities, without a success-probability claim.
* Use three equiprobable prefixes with pairwise disjoint point-mass suffixes, one retained name, zero price and six samples. Across all 729 batches the remaining five losses have mean $`2/3`$ for a fixed index and $`224/405`$ after choosing the most frequent name. The lower tail at one third occurs 33 and 39 times respectively. The union over indices covers the latter.

[Lean](i20-check-robust.lean) checks the one-step product deviation, omitted-sample inequality and maximizing-event proxy charge, with `propext`, `Classical.choice` and `Quot.sound`. The parent's Python and Lean checks passed. The probabilistic, geometric and bit-work arguments are handwritten. The result assumes full positive-prefix conditional access, nonnegative probability fits and a fixed rank for polynomial work. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-robust.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-robust.lean)
```
