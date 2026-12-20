# A prefix threshold check for the public context learner

CHECK · `j20-check-context` · 20 December 2026 · start `7d5e07303`

**Confirmed** for [RANK](j20-rank-context.md) at `0a66f1e95`. With exact ordinary cut ranks bounded by $r$, public deterministic context updates with at most $D$ states and the **global** population likelihood bound (1), one extra suffix at one predetermined cut per original suffices for (2). The signed representation has width at most $`Dr`$. With nonnegative cut ranks bounded by $r$ the stated paid quantum compilation is polynomial also in $`2^r`$. This uses prior compiler results. No claim for rank alone or for local reference laws.

I knew the assignment, title and earlier reviews of signed flow, paired access and reverse compilation. Before reading I froze extra branch access, pruning unknown visits, bias on unseen transitions, adaptation of probes, likelihood tails, precision and hidden deployment state. My independent loss test discards a heavy set of prefixes in the analysis only.

The [gap learner](../information-dec20/i20-rank-oneshot.md) at `e6a4beb88` uses an observable variation bound. [Generative Modeling via Tensor Train Sketching, v1, Theorem 3](https://arxiv.org/pdf/2202.11788v1#page=9) gives exact recovery under conditions on the sketched unfoldings. Neither assumption is imposed below. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allow conditional queries at chosen histories. All target suffixes in this review start at original sampled prefixes.

## The same reference works at every cut

Let $Q$ use the true next-letter frequencies conditional on time and public context. Each prefix with true mass has positive $Q$ probability. Assume $`\mathbb E_Q(P/Q)^3\le C`$ on full words of length $N$. Estimate all joint and visit probabilities from a separate batch of originals. With $`\nu=\eta/(16ND)`$ and $`\tau=\nu/(100Nq)`$ use simultaneous absolute error $`\tau`$. A visit estimate below $`2\nu`$ excludes true mass at most $`3\nu`$ there. Thus visiting only good contexts before the emitted letters defines an event $G$ losing at most $`3ND\nu`$. A good row has true visit probability $`p_s\ge\nu`$. Its smoothed transition for letter $a$ satisfies
```math
\frac{\widehat p_{sa}+\tau}{\sum_b(\widehat p_{sb}+\tau)}\ge\frac{p_{sa}}{p_s+2q\tau}\ge(1-1/(50N))Q(a\mid s).
```
The same sample for all cells makes each smoothed probability at least $`\tau/(1+q\tau)`$ even on empty rows. Use the stereographic parametrization in the pin to round to rational square roots. Nonlast parameters lie above half the square root of this floor. Rounding downward to relative accuracy $`1/(200N)`$ increases the last coordinate since the squared parameter norm decreases. Others keep at least $`1-1/(200N)`$ of their square root. The map preserves unit norm algebraically. All rows are positive, with singletons set to one. These inequalities imply $`H(u)\ge Q(u)/2`$ on any prefix $u$ with good visits before its letters, by multiplying the factors.

Write $`L=P\mathbf1_G/H`$, $`A=4C`$, and let $`d(u)=\pi(u)/H(u)`$ on those good prefixes and zero otherwise, where $`\pi`$ denotes the true prefix law. Then $`\mathbb E_H L^3,\mathbb E_H d^3\le A`$. Indeed the corresponding sums are true masses cubed over reference masses squared. Prefix marginalization under $Q$ contracts the cubic moment by Jensen before paying the factor four. No minimum positive probability of an original history occurs in this estimate.

## Conditional pairs and orthogonal losses

Condition on the fitted reference and all later basis choices. These use disjoint training batches from the one at the current cut. For a context $s$, the next space expanded by letter indicators divided by the corresponding reference square root is orthonormal in the reference suffix law. The updated context is determined by $s$ and the next letter. In the full word space a coefficient may be chosen independently for every prefix, so this expansion is exactly the next global space. Selecting combinations in it gives a nested subspace. This remains true when different prefixes merge into one context.

Use $g$ for the expanded column of at most $`k=qr`$ functions. Let $`f(u)`$ be the true conditional expectation of its coordinatewise clipping at $B$ multiplied by the indicator of good visits from the current context onward. For each fixed context the expectation matrix is a submatrix of the true cut followed by row scaling and a common right multiplication. Its rank is at most $r$. At null prefixes set the row to zero. For the current context, average the outer products of the two observed test vectors, symmetrized and multiplied by the original prefix context indicator. Its expectation is $`J_s=\sum_{u:s(u)=s}\pi(u) f(u) f(u)^\mathsf T`$. The two future visit indicators belong to their own trajectories. Neither is reused, and the rows are never divided by empirical visitation.

Compare the leading projector of rank at most $r$ $`\Pi_s`$ of a symmetric estimate with the true range padded to equal dimension. For algebraically largest eigenvalues the estimated trace captured is maximal. Each comparison with the true matrix costs at most $`k\zeta`$ at operator error $`\zeta`$. This proves the trace loss (4), unaffected by vanishing gaps and ties. Store the combinations of **unclipped** functions. The clipping is only for measuring them.

The actual projection coefficients at this cut are $`c(u)=\mathbb E_H[Lg\mid u]`$. Clipping inside this formula gives $`d(u)f(u)`$ exactly because the past and future visits jointly specify $G$. For each coordinate the conditional moment of $`|g_j|^{3/2}`$ on $`|g_j|\gt B`$ is at most $`B^{-1/2}`$ by the conditional unit square norm. Hölder followed by concavity therefore gives
```math
\mathbb E_H\|c-df\|^2\le k(A/B)^{2/3}\le b,\qquad b=\eta^2/(100N),\qquad B=\lceil A(k/b)^{3/2}\rceil.
```

**Alternate transfer.** Split at $`R=A/b`$. On $`E=\{d\gt R\}`$, Bessel bounds the entire discarded energy by
```math
\mathbb E_H[L^2\mathbf1_E]\le A^{2/3}\Pr_H(E)^{1/3}\le A/R=b.
```
On the complement, put $`e(u)=(I-\Pi_{s(u)})f(u)`$. With $`\zeta=b^2/(2ADk^2B^2)`$, the measured loss gives
```math
\mathbb E_H[\mathbf1_{E^c}d^2\|e\|^2]\le R\mathbb E_\pi\|e\|^2\le 2RDk\zeta=b/(kB^2)\le b/4 .
```
Here $`B\ge2`$. Combining the two errors on the complement then adding the heavy part costs at most $`(\sqrt b+\sqrt b/2)^2+b\le4b`$. No algorithm detects or estimates this split. The pin's (6) also follows by applying Cauchy to $`d^{3/2}`$ and $`d^{1/2}\|e\|^2`$, using $`\|e\|^2\le k B^2`$.

At the root all coordinates are retained and estimated to $`\sqrt{b/k}`$ each. Clipping and estimation cost at most $`4b`$ squared there. Orthogonality of successive discarded spaces and the final retained space makes the total squared cost at most $`4Nb`$. Multiplication by $H$ converts the root error to at most $`\eta/5`$ in absolute sum by Cauchy. Adding $`3ND\nu`$ of removed probability proves (2). Each step of the signed representation multiplies the basis block by the letter probability square root, canceling the inverse square root against the reference mass. Deterministic context updates need at most $D$ blocks of width $r$ at an internal cut.

## Precision, selection and deployment

1. Each Gram product has modulus at most $`B^2`$. Round each bounded observation toward zero within half the assigned entry budget and use fresh batches at half tolerance. At most $`10(N+1)(D+1)(q+k+1)^2`$ scalar estimates per fit suffice. Conditional Hoeffding for bounded variables and the stated union bound give the required confidence. An entry tolerance $`\zeta/(2k)`$ contributes at most $`\zeta/2`$ operator error. Rescale by $`kB^2`$ for [rational Jacobi rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) at `d014c20d4`, requesting off-diagonal Frobenius error $`\zeta/(2kB^2)`$. The empirical matrix has rescaled norm at most one. Rational orthogonality is exact and rational diagonal comparisons suffice. The observation rounding resets precision at each cut. Evaluating a suffix follows a single context path and multiplies matrices with common denominators per layer. Bit lengths add across layers plus polynomial overhead even when probabilities are tiny.

2. For a polynomial list of context systems condition on all fitted candidates. For every candidate, even under a false promise, its estimated clipped root entries have magnitude at most $B$ and its basis is orthonormal. Therefore $`\mathbb E_{H_i}\widehat L_i^2\le k B^2`$. Use originals and independent fitted-model samples to estimate target and candidate masses of all comparisons and their complements. Chebyshev at tolerance $`\eta/20`$ with $`\lceil3200kB^2/\eta^2\rceil`$ draws costs at most $`1/8`$ per batch. Independent median amplification and a union bound over all candidate/event combinations suffice. Exact rational comparisons handle ties. For a categorical row, sample a common-denominator integer by rejection with acceptance at least half. Cap the attempts logarithmically in the total number of draws divided by the allotted failure probability, comparing to ideal untruncated sampling on the no-abort event.

3. For a fit with absolute error $`\eta/10`$ its true maximum discrepancy is at most that large. Estimation perturbs each discrepancy by at most $`\eta/10`$, so the winner's true maximum is at most $`3\eta/10`$. On the event where its signed mass function exceeds the good one and on the complement, differences have opposite weak signs. Their absolute sums together are at most $`8\eta/10`$. Thus the returned absolute error is at most $`9\eta/10`$. The complement matters because signed masses need not sum to one. With one candidate simply return it.

4. For deployment take $`\eta=\varepsilon^2/10^4`$. Sum unrestricted matrix factors to evaluate suffix masses. Start at root mass at least $`1-\eta`$ and choose the preceding letter proportionally to the positive parts of the child masses. Every positive parent has normalizer at least its mass. Telescoping gives pointwise domination by $`M_+/(1-\eta)`$, giving TV at most $`2\eta/(1-\eta)`$ by summing the positive excess. Round the reverse transition probabilities to dyadics with at most $`\eta/N`$ TV per row, completing unvisited suffixes arbitrarily. A sequential coupling gives total TV below $`4\eta`$.

5. Under the additional nonnegative rank bound, use [the reverse transfer](../information-dec20/i20-rank-robustposterior-transfer.md) with [direct target projection](../information-dec20/i20-check-reverse.md) at `cf212a380`. At $`D_0=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil`$ the [squared target tails](../information-dec20/i20-rank-lifts-nonnegative.md) sum to at most $`\varepsilon^2/1024`$. Squared distance of square roots is at most $`8\eta`$. Thus the prior bound is at most
```math
\sqrt{8\eta+\varepsilon^2/1024}+(1/\sqrt8+1/5)\varepsilon/2\lt\varepsilon .
```
The paid width is $`\lceil64ND_0/\varepsilon^2\rceil`$. The reverse model alone supplies fresh repeated samples to this compilation. Its rational instrument completion uses the existing width, and neither a predictor state nor previous observations are stored for free. Split confidence between training and transfer. The overall polynomial work includes $`2^r`$ for deployment.

## Adverse checks

[Python](j20-check-context.py) uses two initial bits with both marginals $`t^3`$ and joint one probability $`t^4`$ for $`t=2^{-j}`$. A constant initial context gives the product reference. The prefix $11$ has ratio $`t^{-2}`$, contributing exactly one to the third moment and $`t^2`$ to the second. Append an independent Bernoulli bit of probability $`\gamma=1/4096`$ followed by its deterministic copy, remembering it only at the final step. The true global third moment remains below four. The test uses the population reference before smoothing. If the one-context branch of that bit is pruned, the two future guards have product mean $`(1-\gamma)^2`$. Reusing one guard would overcount by $`\gamma(1-\gamma)`$. Seven scales through $`j=1024`$ and 28 split thresholds passed. A signed comparison grid passed 189 two-event checks and found 3,275 failures of the one-event implication.

[Lean](j20-check-context.lean) checks the light-prefix inequality, heavy and light budget and signed comparison step at trust zero with standard axioms. All parent diagnostics passed. The projection, sampling and complexity analysis stays at hand-proof level, with the prior rational compiler and canonical tail bound used as inputs. No literature priority or unconditional rank-only learner claimed.

```sh
python3.13 -B metrics/information-dec20b/j20-check-context.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-context.lean)
```
