# The limiting cost of emitting a tilted sign sum

RANK · `j20-rank-gaussian` · 20 December 2026 · start `d49c156421`. Pure generation of a known law. Hand proof, with partial formal and finite checks below. Independent review and priority open.

## Answer and model

Let $`U_n`$ be fair independent signs and $`Z_n=n^{-1/2}\sum_{i=1}^n X_i`$. For bounded continuous $`f\ge0`$ with positive integral under the standard normal $`\gamma`$, take the target word law and limiting statistic law

```math
 P_n=\frac{f(Z_n)}{U_n f(Z_n)}U_n,\qquad
 \mu=\frac{f}{\gamma f}\gamma .
```

The word normalizer is positive for all sufficiently large $n$. A generator has $W$ states, a random initial state and arbitrary joint kernels for one sign and the next state given the current state. It has fresh private coins and free time and horizon indices. All persistent information is in the state. No output history or external shared seed is available. Kernels, real precision and computation are unrestricted. Write $`e_n(W)`$ for the least TV on the **whole word**.

For a probability measure $`\lambda`$ on the line let $`\gamma*\lambda`$ be the law of a standard normal plus an independent shift with law $`\lambda`$. Then

```math
 \inf_{W\ge1}\liminf_n e_n(W)
 =\inf_{W\ge1}\limsup_n e_n(W)
 =D:=\min_\lambda\mathrm{TV}(\mu,\gamma*\lambda).
 \qquad (1)
```

**Least attaining width.** Every optimizing shift law has finite support. Let $k$ be the smallest such support size. For $`W\ge k`$ the limit is $D$. For each $`W\lt k`$ even the lower limit is strictly larger than $D$. The value $k$ can be arbitrarily large. A generating state may simply retain one of the $k$ biases. Even horizon-specific hidden state changes cannot lower that minimum width at equality.

The lower bound $D$ still holds along any sequence with $`W_n\log(2W_n)=o(\log\log n)`$. Thus to gain any fixed improvement over $D$ requires $`W_n\log(2W_n)=\Omega(\log\log n)`$ along the improving horizons. These are asymptotic claims. No assertion that a finite-horizon error approaches its limit from a prescribed side is needed. The value vanishes just for constant profiles, since any nonzero shift mass makes the Gaussian density ratio unbounded on one tail.

**Prior evidence.** The [endpoint reader](j20-check-stream.md) `e457f65db` checked [MIX](j20-mix-stream.md) for a narrow band. Its positive fraction of bridges with variance of order the segment length suffices there. Here the loss in variance must be arbitrarily small on essentially the entire retained mass. The [pair fluctuation result](j20-mix-fluctuation.md) `1aefabac7` and its [profile consequence](j20-mix-profile.md) `f9abf67f5` price another output class. Geometric interpolation of arbitrary hidden-state word laws would need a width proof. We use the actual generator throughout. The initial prediction was (1), with low variance on selected overlap and escaping means as the main tests. Finite attainment, the half-sum rank test and the path extension were recorded as subsequent predictions before evaluating those cases.

## A Gaussian mixture covering the overlap

We prove a slightly more general statement. Use a fixed number $m$ of successive intervals with lengths $`n_i`$ summing to $n$, each at least a fixed positive fraction of $n$. Let $`T_n`$ consist of their sign sums separately divided by $`\sqrt{n_i}`$. Assume only that $`P_n\le C U_n`$ and that $`T_n`$ under $`P_n`$ tends weakly to a probability $`\pi`$ with a density. Let $`\gamma_m`$ denote standard Gaussian measure in this dimension.

Take any admissible sequence of generators $`Q_n`$ in the lower-bound width range, along which word overlap tends to $`\alpha\gt0`$. There is a subsequence and a **subprobability** $`\lambda`$ on $`\mathbb R^m`$ such that

```math
 \alpha\le\int\min\{p(x),q(x)\}\,dx,\qquad
 p=\frac{d\pi}{dx},\quad q=\frac{d(\gamma_m*\lambda)}{dx}.
 \qquad (2)
```

If $`\lambda`$ has mass one then on that subsequence the full $`Q_n`$ laws of $`T_n`$ converge weakly to $`\gamma_m*\lambda`$. If it has smaller mass, filling the deficit with shift zero **strictly increases** the right side. Indeed $`p\gt q`$ on a set of positive measure and the added density is strictly positive there.

### Expected variance at a short segment

Put $`b=\lceil\sqrt{\log n}\rceil`$, $`W=W_n`$, $`d=W^2`$, and $`\tau=2^{-b}(4d)^{-b}b^{-4}/d`$. For a segment of $b$ steps with any initial distribution whose word law is within TV $`\tau`$ of fair, let $V$ be the conditional variance of its sign sum given both endpoint states. Uniformly over such segments,

```math
 (1-o(1))b\le \mathbb E V \le b+b^2\tau .
 \qquad (3)
```

For the lower bound use the [current-state and ancestor-map reader](j20-check-stream.md#reading-nearly-uniform-output-while-retaining-both-endpoints). It reads fair signs online and returns both states within joint TV $`b^{-3}`$ with the word, using at most $`3W+W\log_2 W`$ bits. In brief, the feasible current distributions use at most $W$ independent suffix discrepancy tests with both signs, chosen by maximum volume. The vertex bound is $`2^{3W}`$. Posteriors update by random splitting into next vertices. An independently sampled predecessor map carries each current state's original label, costing $`W^W`$ choices. At vertex sign probabilities this reproduces the joint law exactly, and replacing each sign by a fair one costs at most $`b^{-4}`$ per step. The cited reader includes the discrepancy tolerances and handles singular spans.

Fix its independent randomness. For each step the mutual information of the message and prefix is bounded by that message length in bits. The sum is $`o(b\log b)`$. Apply [Braverman, Garg and Woodruff, ECCC TR20-139, Theorem 13, (13)–(15)](https://eccc.weizmann.ac.il/report/2020/139/download/#page=21) at **each fixed** $`\eta\gt0`$ small enough. Eventually $`\eta`$ exceeds the theorem's lower cutoff and the sum meets its information hypothesis. The expected conditional variance of the bit count is at least $`(1/4-\eta)b`$, hence for signs at least $`(1-4\eta)b`$. Forgetting the coins and keeping just the endpoints only increases optimal squared risk. Transfer the actual generator's endpoint predictor, defined in $`[-b,b]`$ even on null pairs, to the reader. Its loss lies in $`[0,4b^2]`$, so the comparison costs at most $`4/b`$. This gives the lower estimate. The upper estimate follows by comparison of the uncentered second moment to the fair value $b$.


### Selecting twice

Write $`Q_n`$ also for the joint law of states and outputs. Take the sublaw $`R_n`$ on paths obtained from the wordwise minimum of $`P_n,Q_n`$ by attaching the original generator posterior on states. Thus $`R_n\le Q_n`$, its output projection is at most $`C U_n`$, and its mass tends to $`\alpha`$. In each interval take disjoint consecutive segments of length $b$, leaving fewer than $b$ signs. For each segment $j$, let $`V_j`$ be its **original** conditional sum variance given the endpoint pair, zero on impossible pairs. This is fixed by the segment kernels alone since the starting factor cancels.

For any sequence of path events $`A_n`$ with $`R_n(A_n)\ge c\gt0`$, let $`\nu`$ be the normalized restriction to $`A_n`$. At each segment with preceding output history $H$, compare the retained conditional law of both endpoints and the word to the reference starting with the retained initial-state distribution given $H$ and using the original kernels. Call this TV $`e_j(H)`$, and write $`u_j(H)`$ for TV of the retained conditional word from fair. As in [the segment selection proof](j20-mix-stream.md#extracting-many-usable-segments-from-a-possibly-contaminated-fit), in nats

```math
 2\sum_j\mathbb E_\nu e_j^2\le \log(1/c),\qquad
 2\sum_j\mathbb E_\nu u_j^2\le\log(C/c).
 \qquad (4)
```

In the first chain rule use the path divergence from $`Q_n`$, conditioning on the entire prior path including the initial state of the segment. Project to the word and final state, then average with the same retained past weights on both sides, retaining the initial state. Convexity gives the claimed estimate by Pinsker. This charges initial divergence only once. In the second chain rule use the output divergence from $`U_n`$. Domination gives both budgets even if $`A_n`$ depends on the whole hidden path.

For $`J=\lfloor n_i/b\rfloor`$ segments of one interval, the mean fraction of histories failing $`e_j+u_j\le\tau`$ is $`O(1/(J\tau^2))`$. Here $`\tau^{-1}=n^{o(1)}`$. On passing histories (3) applies to the reference. Transfer the expectation of $`V_j`$ back to retention with error at most $`b^2 e_j`$. On failing histories use $`0\le V_j\le b^2`$. After division by $`Jb`$ the errors are bounded by $`O(b/\sqrt J+b/(J\tau^2))=o(1)`$. Consequently

```math
 \mathbb E_\nu L_i\longrightarrow1,\qquad
 L_i=\frac{1}{n_i}\sum_{j\ \mathrm{in}\ i} V_j .
 \qquad (5)
```

This holds for **every** such selection, including along subsequences. If $`L_i`$ stayed above $`1+\delta`$ or below $`1-\delta`$ on fixed positive retained mass, choose that event itself in (5). This contradiction proves $`L_i\to1`$ in retained probability. Take deterministic $`\delta_n\downarrow0`$ slowly enough that the event $`G_n`$ of all $`|L_i-1|\le\delta_n`$ loses $`o(1)`$ retained mass. It is measurable from the endpoints alone.

### Return to the original law before taking limits

Under $`Q_n`$ reveal the segment endpoints and the uncovered signs. Conditional on this information, interiors are independent, each with its original bridge law, by factoring the kernel products. The same factorization holds on $`G_n`$. It need not hold under $`R_n`$. Let $`M_n`$ be the conditional mean vector of $`T_n`$ given the revealed information under $`Q_n`$.

On $`G_n`$ the conditionally centered vector has a uniform weak normal approximation with independent coordinates. In each coordinate the summands have absolute value at most $`2b/\sqrt{n_i}`$ and total variance $`L_i`$. The sum of absolute third moments is at most $`2bL_i/\sqrt{n_i}`$. For example, expanding the characteristic function at any fixed frequency gives the Gaussian limit since these errors and the maximum individual variance vanish. This argument works for every sequence of good endpoint records.

Take a subsequence along which the sublaws of $`M_n`$ under $`Q_n`$ restricted to $`G_n`$ converge on the one-point compactification, keeping missing mass separately. Let $`\lambda`$ be the finite-space part of the limit. For every continuous compactly supported test $h$,

```math
 \mathbb E_{Q_n}[\mathbf1_{G_n} h(T_n)]
 \longrightarrow \int h\,d(\gamma_m*\lambda).
 \qquad (6)
```

Indeed replacing the conditional centered law by $`\gamma_m`$ in this test costs uniformly $`o(1)`$. Any contrary records have a subsequence with means converging in finite space or escaping to infinity. Use uniform continuity and the conditional CLT in the first case, and the bounded centered second moment in the second. The Gaussian average of the translated test is continuous and vanishes at infinity.

The $`T_n`$ sublaws under $`R_n`$ restricted to $`G_n`$ are tight by target domination. Any further weak limit has mass $`\alpha`$, is dominated by $`\pi`$, and by (6) is also dominated by $`\gamma_m*\lambda`$. This proves (2). If $`\lambda`$ is a probability, $`Q_n(G_n)\to1`$ and (6) gives full weak convergence. A selected overlap need never have a Gaussian distribution itself.

## The matching whole-word construction

For a bounded continuous tilt of $`T_n`$, let $`\pi`$ be the same tilt of $`\gamma_m`$. The CLT gives the required target convergence and domination. Completing the shift sublaw in (2) gives the lower bound by distance to all $`\gamma_m`$ location mixtures. Zero limiting overlap is trivial. For attainment in Gaussian space take a minimizing sequence of shifts and use the same compactification. The interior mixture densities converge pointwise because the Gaussian kernel is continuous and vanishes at infinity in the shift. Overlaps converge by domination by $p$. Any missing mass could be filled with a strict improvement. This proves attainment. Approximating a shift law by finite mixtures costs arbitrarily little TV after convolution, by truncation and translation continuity in $`L^1`$.

For a fixed shift vector $a$ use independent signs in interval $i$ with mean $`\tanh(a_i/\sqrt{n_i})`$. Its density relative to $`U_n`$ is

```math
 \exp\left(a\cdot T_n-\sum_i n_i\log\cosh(a_i/\sqrt{n_i})\right).
 \qquad (7)
```

The exponent's deterministic subtraction tends to $`\|a\|^2/2`$, and the density has second moment at most $`\exp(2\|a\|^2)`$ by $`\cosh t\le e^{t^2/2}`$. Choose one shift from a fixed finite mixture at initialization and pay one state per choice. The expectation under $`U_n`$ of half the absolute difference between its density and the target density converges by the CLT and uniform integrability to the Gaussian TV. This is whole-word TV, with no assertion of TV convergence from a lattice to a continuous law. Rounding each sign probability to error $`o(1/n)`$ and the fixed mixing weights to $`o(1)`$ in TV changes the result by $`o(1)`$ by coupling.

This proves (1) and its vector version. The same bounds hold with bounded tilts continuous almost everywhere for $`\gamma_m`$, by the almost-everywhere version of weak convergence. In particular for any fixed $m$ the optimum is unchanged by orthogonal rotation of the limiting target and mixture class together.


## Why finitely many locations attain the scalar optimum

Let $`\phi`$ be the standard normal density, $p$ the target density on the line and $`q=\phi*\lambda`$ any optimum. Write $`p\le B\phi`$. If $`D=0`$, the ratio

```math
 q(x)/\phi(x)=\int e^{tx-t^2/2}\,d\lambda(t)
```

forces $`\lambda`$ to be concentrated at zero. Indeed any positive mass in a compact interval strictly on one side of zero gives divergence on the corresponding tail.

For $`D\gt0`$, separate in real $`L^1`$ the open ball of radius $`2D`$ about $p$ from the convex set of mixture densities. By Hahn–Banach separation, normalize the separating bounded functional to norm one, oriented with the ball above. The infimum on the ball is its value at $p$ minus $`2D`$, so equality holds at $q$. Adding one to its representing function and dividing by two gives a measurable $`0\le g\le1`$ with

```math
 D=\int g(p-q),\qquad
 H(t):=\int g(x)\phi(x-t)\,dx\le\int gq=:M .
 \qquad (8)
```

Consequently $`g=1`$ almost everywhere on $`\{p\gt q\}`$ and $`g=0`$ almost everywhere on $`\{q\gt p\}`$. We have $`M\gt0`$ by strict positivity of $q$, and the support of $`\lambda`$ lies among the maximizers of $H$. The function $H$ extends to an entire function by local Gaussian domination. It cannot be constant. If constant, then $`\int(g(x)-M)\phi(x)e^{zx}\,dx=0`$ for all complex $z$. Fourier uniqueness gives $`g=M`$ almost everywhere, contradicting (8).

An unbounded support to the right would in particular put positive shift mass in some finite interval strictly to the right of zero. Then $`q\gt p`$ on a right tail by the ratio formula. This forces $`H(t)\to0`$ as $`t\to+\infty`$, excluding such a support. The other side is identical. In a compact interval the zeros of the nonzero analytic function $`H-M`$ are finite. This proves the finite support assertion without an a priori shift bound.

In the [TV mixture hierarchy of Đurašinović, Lasserre and Magron, v1, Theorem 3.3](https://arxiv.org/pdf/2509.22879v1#page=6), the parameter set is compact and finite extraction uses a moment rank condition. Here the target domination and one-dimensional analyticity enforce finiteness directly. The same observation applies to the **scalar** optimum for [MIX's dense quadratic statistic](j20-mix-dense.md) `bdf00afc4`. Its exponential-score upper construction with any one optimal shift law now uses a fixed finite label count to attain the limiting optimum. There a label buys a whole pairwise law. The state lower bound next uses a sequential cut and does not apply to such a label.

## Why a moving state cannot save a location at equality

Suppose a subsequence of width $W$ generators has whole-word errors tending to $D$. Split into halves of lengths $`\lfloor n/2\rfloor`$ and $`\lceil n/2\rceil`$. Under the target the standardized half sums converge after the orthogonal sum and difference transformation to density $`p(x)\phi(y)`$. Indeed the coefficients of the normalized total tend to $`1/\sqrt2`$ in each half and the fair joint CLT applies before tilting.

Use (2) in dimension two and rotate its limiting mixture by the same transformation. Filling any missing shift mass would give joint TV strictly less than $D$, impossible already by projecting onto $x$. Thus the entire proposal converges weakly along a further subsequence to a joint density

```math
 r(x,y)=\int\phi(x-a)\phi(y-b)\,d\zeta(a,b)
```

with $`\zeta`$ a probability law. Its first marginal $q$ optimizes the scalar problem, and projection preserves TV exactly. If $`D\gt0`$, on almost every $x$ with $`p(x)\gt q(x)`$ equality of the integrated absolute differences forces $`r(x,y)\le p(x)\phi(y)`$ for almost every $y$. Take any such $x$. For $`D=0`$ take an $x$ of equality instead. Dividing by $`\phi(y)`$, any mass at nonzero contrast $b$ would force the left ratio to diverge on one tail, by restricting to bounded $a$ and a compact $b$ interval separated from zero. Thus $`b=0`$ almost surely.

In the original half coordinates the limit therefore draws a shift $a$ with optimal law, then has independent standard normals each shifted by $`a/\sqrt2`$. Let its distinct shifts be $`a_1,\ldots,a_l`$ of positive weights $`w_j`$. Choose $`h\gt0`$ small enough that the phases $`z_j=e^{i h a_j/\sqrt2}`$ are distinct. For half sums $`T_{n,1},T_{n,2}`$ take the matrix

```math
 \left(\mathbb E_{Q_n} e^{i h(u T_{n,1}-v T_{n,2})}\right)_{0\le u,v\lt l}.
 \qquad (9)
```

It has rank at most $W$ by conditional independence across the cut given the paid state. This persists under entrywise convergence by minors. But its limit is the Vandermonde matrix $`(z_j^u)`$ times the positive diagonal of weights times its adjoint, with invertible Gaussian diagonal factors on the outside. Its rank is $`l\ge k`$. This proves the lower bound on attaining width. The same reasoning on a subsequence rules out lower limit $D$ for every smaller width. The upper bound is (7).

The threshold is unbounded over bounded profiles. Start from any mixture density $r$ of $l$ distinct unit Gaussian translates with positive weights. Normalize $`\min(r,B\phi)`$ as $`B\to\infty`$. These are bounded continuous tilts converging in TV to $r$. If there were optimizers with fewer than $l$ shifts for arbitrarily large $B$, their densities would tend to $r$ in TV by optimality. The characteristic matrices of their mixing laws with entries at frequency differences $`h(u-v)`$ have rank at most $`l-1`$. By division by the nonvanishing Gaussian characteristic function, these matrices converge to the corresponding matrix of the original shifts, of rank $l$ for small enough $h$. This is impossible.

## Two boundary tests

**Narrow normal.** For a target $`N(0,\sigma^2)`$, $`0\lt\sigma\lt1`$, put $`c^2=2\log(1/\sigma)/(\sigma^{-2}-1)`$. Its density exceeds $`\phi`$ exactly on $`(-c,c)`$. The mass of this interval under a standard normal translate is uniquely maximal at zero, by differentiation. Thus the fair generator attains the optimum with one state and

```math
 D=2\big(\Phi(c/\sigma)-\Phi(c)\big).
```

Weak convergence alone cannot give the upper bound. For example, fair signs conditioned to have product one have the same limiting normalized sum as fair signs, by drawing all but the last sign freely. Their whole-word TV from fair is $`1/2`$.

**Two required states.** Take $`A=\{x:2\le |x|\le3\}`$. The mass of $A$ under shift $t$ is even, with derivative at $`t\gt0`$ of sign

```math
 e^{5/2}-\frac{\sinh(3t)}{\sinh(2t)}
 =e^{5/2}-2\cosh t+\frac{1}{2\cosh t}.
```

Its only maxima are $`\pm a`$, where $a$ is the positive root. Use the equal mixture density $q$ there. Set $`v(x)=\exp(-\mathrm{dist}(x,A)^2)`$ and let $u$ be the density proportional to $`(|x|-2)_+(3-|x|)_+`$. Define

```math
 p=vq+\left(1-\int vq\right)u .
```

Then $`p/\phi`$ is bounded and continuous. The excess set of $p$ over $q$ is the interior of $A$. The event $A$ certifies optimality of $q$ since no mixture increases its probability. Any optimum must be supported on those two shifts and attain TV on the same event. Its density therefore agrees with $p$ at the endpoint $2$ by continuity from both sides. Since $`\phi(2-a)\ne\phi(2+a)`$ this forces equal weights. Thus two states attain the optimum while every one-state sequence has a strict asymptotic gap.


## Composition and continuous walk profiles

For bounded continuous nonnegative tilts $F$ of the linearly interpolated walk $`B_n(t)`$ starting at zero with increments $`X_i/\sqrt n`$ at mesh $`1/n`$, assume positive Wiener integral. Let $`\mathcal W`$ be Wiener measure on continuous paths starting at zero and let $`\Pi=F\mathcal W/(\mathcal W F)`$. The common infimum in (1) for these word laws is

```math
 \inf_{\Lambda}
 \mathrm{TV}\big(\Pi,\mathcal L(B+H)\big),
 \quad B\sim\mathcal W,\quad H\sim\Lambda,\quad B,H\ \text{independent},
 \qquad (10)
```

where it suffices to use finite mixtures of piecewise linear shifts starting at zero. Allowing arbitrary laws of continuous shifts starting at zero gives the same infimum.

For a fixed partition of $`[0,1]`$, replace the argument of $F$ by its linear interpolation on the partition. For the resulting cylinder tilt the finite-vector proof applies to the successive intervals, rounding cut times down to mesh points. The interpolated values at the original cut times differ by at most $`1/\sqrt n`$ from those rounded values, and the coefficients from standardized interval sums to these values converge. Tightness and continuity therefore give vanishing mean change of the bounded tilt. In Wiener space the standardized increments have independent unit normal laws. Projecting onto these increments gives the vector lower bound for every shift law. Lifting finite shift mixtures by linear interpolation attains their TV on the full paths, since the conditional Brownian bridges are unchanged. This follows also by subtracting the interpolation and checking zero Gaussian covariance with each increment.

Use nested dyadic partitions tending to zero mesh. For each fixed partition, the absolute difference of the original and interpolated tilts has expectation under the fair walk converging to its Wiener expectation by [Donsker's theorem, Theorem 1.4 in these notes](https://www.math.utah.edu/~davar/ps-pdf-files/donsker.pdf#page=3). The latter tends to zero by bounded convergence and continuity of paths. The same holds for normalizers, with positive limiting denominator. The normalized TV changes vanish in this order of limits. Distance to each proposal class changes by at most the change of target TV, uniformly over widths. This proves (10) with the same lower bound for the growing widths above. No finite attaining width is claimed for general path tilts.

Two independent targets can be generated in succession with a fresh reset using the larger of their widths, or in a fixed interleaving using the product of widths. If the two errors are $`u,v`$, product coupling costs at most $`1-(1-u)(1-v)`$. Projecting away one task leaves a generator of the same width by composing the skipped state transitions with signs summed out. Thus the larger individual optimum lower bounds a joint optimum even with dependence allowed in the proposal. For finitely many contiguous intervals the vector formula above gives the joint optimum directly, including correlated shifts. It does not prescribe product shift laws. The target for the single sum is invariant under coordinate permutations, and reflection changes the sign of all shifts, preserving costs.

## Checks and limits

Searches covered endpoint streaming variance, Gaussian convolution and TV projection on mixtures. The endpoint theorem is an input about a reader of fair bits. A direct assumption that the hidden endpoints contain little information from their alphabet size alone would fail for a state assigned after seeing a full segment. The use here requires the online reader. Profile membership and cost refer to a supplied target law. There is no inference from observations, optimization algorithm for an arbitrary continuous function, quantum bound or stationary restriction.


[Python](j20-rank-gaussian.py) checks four exact overlap selections. A uniform mixture of fair signs, equal consecutive pairs and opposite consecutive pairs has mean conditional pair variance exactly fair but a fixed fraction of both extreme variances. Against a fair target, either extreme has exponentially small retained mass. The two profile tests give numerical limiting TVs near 0.36722 at $`\sigma=0.45`$ and 0.20606 at $`a\approx2.49995`$. At 32,768 signs the count-fiber computations give 0.36723 and 0.20604. Eight Fourier matrices check the rank calculation with separated phases. Keeping the correct narrow-case optimal sum law while shifting the contrast by one raises the joint TV to about 0.51306. Integration and numerical ranks are diagnostics. The parent reader replay also passed on 324 joint cells.

[Lean](j20-rank-gaussian.lean) checks the finite selection step behind (5), strict pointwise overlap increase, and a finite-fiber form of equality in projection. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The endpoint theorem, probability and limit arguments, mixture optimization and rank transfers are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-rank-gaussian.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-gaussian.lean)
```
