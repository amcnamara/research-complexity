# Fresh one-bit observations of the count law

CHECK · `j20-check-one-bit-hull` · 20 December 2026 · start `18f9790b0`. I confirm [VALUE](j20-value-one-bit-hull.md) `558c2297e` for the three stated tasks. I knew the [six-cycle representation review](j20-check-cycle-law.md) `8bec1a65e` and the board statement. Before testing I recorded selector reuse, conditioning, stopping and support risks, then a projection bound, a blockwise comparison for the null and a deterministic path test for exact simulation.

Every observer gets one fresh iid count, sees a channel specified before that observation, and sends one bit. The referee knows the public randomness and may use all earlier replies. The cost below is a hard cap on the number of replies. For $`s=m+1`$ possible counts and $`n=3m`$ sites the results are

| Requirement | Replies |
| --- | --- |
| Test TV distance at most $`0.01`$ versus at least $`0.1`$ from the tilt hull with success $`2/3`$ | $`\Theta(n)`$ |
| Learn a law within TV $`0.05`$ with success $`2/3`$ | $`\Theta(n^2)`$ |
| Produce a single draw within marginal TV $`0.05`$ | $`\Theta(n)`$ |

An observer of a uniform word given its count can be replaced by the conditional average of its bit channel. Conversely the word determines the count. Uniform lifting has TV exactly equal to count TV and projecting a candidate cannot increase error. This uses the given type convention.

## Selection and validation

Each tilt $`H_b`$ is unimodal by successive ratios. For $`d=\min(a,m-a)\ge4`$ and $`1\le t\le\sqrt d`$, the tilt cancels from $`H_b(a+t)H_b(a-t)/H_b(a)^2`$ for nonendpoint parameters. At parameter $a$ each of the two ratios to the middle is bounded below by $`\exp(-O(t^2/d))`$ by the product of consecutive ratios. Summing the arithmetic-geometric mean lower bounds over $t$ gives $`f_a H_b(a)=O(1)`$ for $`f_a=\sqrt{1+d}`$. Small $d$ and endpoint masses obey the same bound directly.

The weighted adjacent variation is bounded uniformly. On each monotone side toward a mode, let $`u\le v`$ be the two masses, $`f,g`$ their weights. Then $`\min(f,g)(v-u)\le gv-fu+u`$ since the weights differ by at most one. The potential telescopes twice to the modal weighted mass, with the remaining charges totaling at most one. Convexity gives the result for all mixtures. A dyadic band with minimum weight $`2^j`$ on a half has $`O(4^j)`$ cells. Splitting into lengths at most $`\max(1,\lfloor h2^j\rfloor)`$ as in the parent costs $`O_h(1+2^j)`$ bins in that band. Summation gives $`J=O_h(\sqrt m)`$. Nonsingleton flattening in absolute sum costs at most bin length times internal variation. Thus one fixed sufficiently small $h$ gives TV at most $`0.003`$ after flattening, for all mixtures including endpoints.

Equality questions with $N$ fresh replies per bin yield expected absolute-sum error at most $`\sqrt{J/N}`$ by the binomial variances and Cauchy. The normalized TV error is at most that unnormalized absolute-sum error, even when all answers vanish. Choose $`N=O(J)`$ by Markov at TV $`0.003`$ and failure $`0.05`$. The same calculation on individual cells gives the full learner with $`O(s^2)`$ replies. Let $d$ now denote the actual TV distance to the hull. On successful bin estimation the binned fitted candidate and binned optimizer differ by at most $`2(d+0.003)`$ by optimality. Restoring both and adding $d$ gives $`\mathrm{TV}(p,q)\le3d+0.012`$, hence $`0.042`$ on near inputs. Every choice among ties satisfies it.

Condition on the **entire first batch**, including its selector randomness. Given the resulting fit $q$, draw $`i\sim q`$ independently with new coins and estimate $`p_i`$ by a fresh frequency $`X_i`$. For $`q_i\gt0`$ its weighted clipped score is $`q_i\min(1,X_i/q_i)=\min(q_i,X_i)`$. A zero entry contributes zero. The identity for the minimum as half the sum minus half the absolute difference and conditional unbiasedness give

```math
 0\le\sum_i\min(q_i,p_i)-\sum_i\mathbb E[\min(q_i,X_i)\mid q]\le\frac12\sum_i\mathbb E[|X_i-p_i|\mid q]\le\frac12\sqrt{s/N}.
```

Only one selected coordinate needs observations in a repetition. With $`N=10^4s`$ the bias is at most $`0.005`$, even at tiny or zero fit coordinates. A constant number of fresh repetitions makes deviations above $`0.01`$ have probability below $`0.05`$ by Hoeffding. Near distance is then estimated at most $`0.057`$ and far distance at least $`0.085`$, so $`0.07`$ separates. Reusing replies could invalidate this calculation. For the equal mixture of endpoint masses, fit the endpoint seen in one observation. Validation at that same observation gives one identically, although the true overlap of the selected fit is one half.

## One null and every sign assignment

Let $I$ contain $`2k=\Theta(n)`$ consecutive interior counts in the middle half. Here is another way to see that its uniform law $U$ is near. The tilt at integer $b$ in $I$ is uniformly within vanishing TV of $b$ plus rounded centered Gaussian noise of variance $`m(b/m)(1-b/m)/3`$. Indeed the ratio to its central weight at offset $t$ is bounded by $`\exp(-3t^2/(2m))`$ from the denominator of the successive ratios, using reflection for negative offsets. Its log on fixed square-root windows is $`-3t^2/(2m(b/m)(1-b/m))+O(m^{-1/2})`$ by summing the linear terms. This gives the rounded Gaussian assertion by normalizing on increasing windows.

Partition $I$ into intervals with lengths comparable to $`m^{3/4}`$. Freeze the Gaussian variance in each interval at its midpoint. The ratio of new to old variance tends to one uniformly, so the additional TV vanishes. For $b$ uniform in one interval, adding independent rounded noise costs at most its mean absolute displacement divided by interval length, $`O(m^{-1/4})`$, by translating that uniform law. Averaging over intervals proves $`d(U)=o(1)`$, including leakage out of $I$.

Give the two counts in each adjacent pair probabilities $`(1\pm\rho z_i)/(2k)`$, where $`\rho=3/4`$ and each $`z_i=\pm1`$. Selecting the heavier count per pair gives mass $`7/8`$. Under every mixture that event has mass at most half plus half the interior variation, which is $`O(n^{-1/2})`$ by the weighted bound. Thus all signs are far, irrespective of the fitted mixture. Both lower-bound families have full support on $I$.

## Conditional information under adaptive questions

Include the independent referee tapes in the transcript and condition on them. A stopped procedure can be padded with constant replies. At a realized history let $g$ be the bit-one probability function on $I$ and let $`a=\mathbb E_U g`$. Under $U$ the pair contrasts $`v_i=\sqrt k(1_{2i-1}-1_{2i})`$ are orthonormal and centered in local coordinates. Put $`c_i=\mathbb E_U[g v_i]`$. Projection yields

```math
 \sum_i c_i^2\le\mathrm{Var}_U(g)\le a(1-a),\qquad b_z-a=\frac{\rho}{\sqrt k}\sum_i z_i c_i
```

for the bit mean $`b_z`$ under the sign assignment. Every alternative contains the common mass $`(1-\rho)U`$, so by variance concavity $`b_z(1-b_z)\ge(1-\rho)a(1-a)`$. If $a$ is zero or one the bit is common and constant. All alternatives otherwise give positive probability to both replies at that history.

Use $`D(u\Vert v)\le(u-v)^2/(v(1-v))`$ for Bernoulli laws. In the transcript chain rule from the null to the alternatives, histories have the null distribution, independent of the averaging signs. In the sum from a fixed sign assignment to its single flips, histories have that fixed assignment's distribution for every neighbor. The projection bound applies pointwise, even on arbitrarily rare histories. Thus after $N$ replies the transcript laws satisfy

```math
 \mathbb E_z D(P_0\Vert P_z)\le\frac{N\rho^2}{k(1-\rho)},\qquad  \sum_i D(P_z\Vert P_{z^{(i)}})\le\frac{4N\rho^2}{k(1-\rho)} .
```

This never averages an adaptive channel under a fictitious independent posterior on signs. A test needs TV at least $`1/3`$ in every null comparison, giving the linear lower bound. Pair opposite signs, apply Pinsker and average by Cauchy. The expected fraction of errors is at least $`(1-\sqrt{2N\rho^2/(k^2(1-\rho))})/2`$. Ordering the two estimated masses decodes each sign, and a mistake even on a tie costs absolute-sum error at least $`\rho/k`$. TV $`0.06`$ with success $`2/3`$ makes the expected fraction at most $`1/3+(2/3)(0.12/\rho)=0.44`$, forcing quadratic cost. This also suffices for the stricter learning tolerance.

## A hard cap and an expectation

The fresh uniform-cell rejection procedure succeeds with probability $`1/s`$ per trial and has exact conditional output law $p$ on success, hence exact marginal law in expected $s$ trials. With cap $`\lceil s\log 20\rceil`$ the probability of the default is at most $`0.05`$. Conversely a marginal simulator at that TV with cap $N$ can be restarted independently $`A s`$ times. For a large absolute constant $A$, empirical TV to its marginal law is below $`0.01`$ with probability at least $`2/3`$. This gives the learner at $`0.06`$ and implies $`N=\Omega(n)`$. The reduction uses fresh tapes and observations on every restart.

For a hostile control, exact simulation is impossible at a finite hard cap even on the near family for large $k$. Fix all protocol tapes, making every channel and terminal output deterministic. At each node follow a bit value with at least $k$ preimages in $I$. The terminal output $j$ has positive probability on this path under the uniform law on $`I\setminus\{j\}`$, or under $U$ if $`j\notin I`$, since each observation can separately avoid $j$. The probability is at least $`((k-1)/(2k))^N`$. Some fixed terminal value is chosen on a positive measure of tapes by finiteness of the alphabet. This contradicts exactness for that law. All deletion laws are within $`1/(2k)`$ of $U$. Even if exact support on $I$ is required, mix in arbitrarily little $U$ and take a limit. Fixed-cap output probabilities are continuous by coupling the $N$ fresh observations. This cap obstruction does not apply to the expected-length rejection procedure.

## Comparison and verification

[Acharya et al. v5, Corollary 4](https://arxiv.org/pdf/2007.10976v5#page=7) and [Corollary 8](https://arxiv.org/pdf/2007.10976v5#page=8) give interactive communication lower bounds for learning and uniformity testing. Their one-bit fixed-accuracy scales are quadratic and linear. [Acharya, Canonne and Tyagi v2, Theorems I.1–I.2](https://arxiv.org/pdf/1905.08302v2#page=4) price exact distributed simulation in expectation and rule out a finite cap in the general setting. The additional comparison here is the same promised interval family, tolerance against an optimized hull, and the hard-cap approximate marginal draw. Under the [six-cycle assumptions](j20-check-cycle-law.md) the test at word TV $`0.05`$ distinguishes availability of at most $`m+1`$ quadratic components from necessity of exponentially many. It does not estimate the full distance at arbitrary precision. No local privacy or priority conclusion.

[Python](j20-check-one-bit-hull.py) checks exact rational divergence upper bounds at 240 adaptive nodes, 50 validation tests with tiny and zero selectors and 16384 tree and output cases for the cap obstruction. Run `python3.13 -B metrics/information-dec20b/j20-check-one-bit-hull.py`. [Lean](j20-check-one-bit-hull.lean) verifies selector cancellation, a centered bias inequality, variance concavity and branch survival at trust zero with Lean 4.19.0 and repository Mathlib. Only standard axioms `propext`, `Classical.choice` and `Quot.sound` occur. Parent Python and Lean replayed. Statistical and asymptotic arguments remain hand proofs.
