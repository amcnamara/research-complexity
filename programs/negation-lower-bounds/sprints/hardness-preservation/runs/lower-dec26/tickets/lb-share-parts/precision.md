# Arbitrary fixed polynomial precision on the full cube

**Candidate theorem.** For each fixed $`A\gt0`$ there is a fixed class bound $d$ such that at every sufficiently large length a single increasing count control on the original K3 cube has the following guarantees simultaneously.

1. After fixing either value of any named bit, **at every remaining weight**, each of the two output counts is within $`n^{-A}`$ times the target count of that color. Zero counts remain zero. This holds on the active cube and after padding. It also holds for the corresponding probabilities under any common bias.
2. The same relative bound holds for every named **tree pivotal count** at every weight. Padding remains irrelevant. For each named graph pivot at every weight the error as a fraction of the layer is at most $`n^{-A}`$ times the target fraction plus $`\exp(-B/2)`$, where $`B=10jm\ln w`$. The additive term matters. Some target graph pivotal counts are positive where this control gives zero.
3. At the sparse common biases in [the necessary test](directions.md), even the graph pivotal probabilities agree relatively to $`n^{-A}`$. In particular the means of the individual classes given rejection agree on the scale used in (1). The same deterministic table works for all these comparisons.

The graph vote uses $`O_d(Q^2)`$ positive gates as shown below. The construction retains both original branches and does **not** give polynomial positive cost for the whole output. No exact conclusion follows from sending $A$ to infinity. The partition can depend on $A$, and the first graph crossing is wrong for every choice.

## 1. A separate quantile for each remainder

Use $D$ equal classes of size $`N=\lfloor Q/D\rfloor`$ and a possible remainder class of size $`Q-DN\lt D`$. Thus $`d=D+1`$ suffices. At graph missing count $s$ and remainder count $l$ put $`h=s-l`$. At the active layers of [the two-sided growth estimate (22)](relative.md), take the upper quantile on [the refined score](refinement.md) under the uniform law on the large classes at $h$, with mass $`p_s`$. Round up to the support of that quantile. As before use zero and one respectively before and after the active range.

This is a **single ordered rule**. Increasing $s$ by one increases $h$ by either zero or one. If consecutive layers are active the old quantile has expectation strictly below $`p_{s+1}`$ on the new law. For the first case use (22) and for the second use (18) after refinement, choosing $D$ sufficiently large as in [the unrefined construction](relative.md). Thus the threshold score cannot increase. The input score cannot decrease, including when adding a missing edge in the remainder. This proves order even after rounding.

Write
```math
\epsilon=C_D(B/w)^{(D-1)/2},\qquad a_s=\min(p_s,1-p_s).
```
At **every fixed remainder pattern**, the new mean at active rank $s$ lies between $`p_s`$ and $`p_s+\epsilon a_s`$ by (24). Average over remainder patterns at total $s$, also allowing a pin. For a remainder pin the same bounds hold. Given the remainder pattern and $h$, the large positions are transitive under the permutations preserving the rule. For a fixed one of them the fraction missing conditional on either nonempty color is exactly $`h/(DN)`$ by summing over the positions. Thus even conditioning on its value leaves the color fraction unchanged at that pattern. Average using the conditional distribution of the remainder. In the target the fraction given any feasible single pin at $s$ is $`p_s`$ by edge transitivity. This argument does not require target symmetry at a fixed remainder pattern.

On an inactive layer the absolute error of each graph color fraction, also with either feasible pin, is at most $`e^{-B}`$. On the full cube the proof of [the relative estimate (21), section 4](relative.md#4-transferring-the-error-to-every-full-count) now gives relative error at most
```math
\epsilon+\exp(-7jm\ln w).
```
Choose $D$ large enough for the drift estimate and $`(D-1)/2\gt 2A+6`$. Since $`n=\Theta(w^2)`$, this proves the first assertion with room for polynomial losses.

## 2. Tree pivotals at every weight

For a pin in one tree its pivotal event factors into its pivotal event in that branch and disagreement of the **other** branch and the graph. The first event is identical in both outputs. It suffices to bound the relative error in the disagreement profile of the remaining two blocks at each combined weight. The convolution with the first event and the ignored suffix then preserves the estimate.

Active graph layers contribute at most $`\epsilon`$ times the true total disagreement count in absolute error. Fix a combined weight and an inactive graph layer with nonzero error. Call the rarer graph color there $c$. Its fraction is positive and below $`e^{-B}`$. Count input bits favoring $c$, using zeros for rejection and ones for acceptance. Let $v$ count these in the graph and $u$ in the other branch. Necessarily $`v\ge w/3`$ by the clique and independent set tests. For branch length $`r/2`$ let
```math
M_{u,v}=\binom{r/2}u\binom Qv.
```
The error at this pair is at most $`M_{u,v}e^{-B}`$. For a lower bound on the target disagreement count at the same combined weight, move $`l=\max(0,jm-u)`$ favoring positions from graph weight to branch weight. This is feasible and
```math
M_{u+l,v-l}\ge n^{-2jm} M_{u,v}
```
by adjacent binomial ratios. At branch weight $`u+l`$, force $c$ on a specified path of at most $`jm`$ bits, with probability at least $`n^{-jm}`$. At graph weight $`v-l`$ the opposite color has probability at least $`1/2`$ by monotonicity. Hence the target disagreement count is at least $`M_{u,v} n^{-3jm}/2`$. Even summing the error over $`Q+1`$ pairs costs a relative
```math
2(Q+1)n^{3jm}e^{-B}=o(n^{-A}).
```
This proves the second assertion for tree positions, including when no disagreements occur.

## 3. Each graph pivot

At a fixed graph edge, with exactly $s$ other missing edges, the true pivotal fraction is $`p_{s+1}-p_s`$ by transitivity and monotonicity. The new pivotal fraction is the difference of its two pinned fractions at adjacent ranks. For consecutive active layers their combined error is at most $`\epsilon(a_s+a_{s+1})`$. Since $`a_{s+1}\le a_s+p_{s+1}-p_s`$, (22) bounds the error by
```math
O(\sqrt w)\epsilon(p_{s+1}-p_s).
```
If a layer is inactive its own contribution is at most $`e^{-B}`$. At a transition to or from an active layer the active $`a`$ is bounded by $`p_{s+1}-p_s+e^{-B}`$. These give the claimed relative bound plus an additive $`3e^{-B}`$ on graph fractions. Multiply by the unchanged tree disagreement profile and sum under any total weight or common bias. The additive error is still at most $`3e^{-B}`$ on fractions. The [extremal layer](entry.md) has $`0\lt p_s\lt e^{-B}`$ at the first rejection, so the first graph pivot disappears even in the full table at the least possible total for such a pivot.

At the sparse biases $`q=(s_0-u x)/Q`$, $`u_0\le u\le1`$ of (2), the true graph rejection probability $C$ is at least $`e^{-L}`$ and at most $`1/2`$ eventually. A single graph-edge pivotal probability of the graph vote alone is at least $`C(1-C)/Q`$. Indeed conditional variance on one bit is $`q(1-q)`$ times its pivotal indicator given the rest. Sum expectations and use variance tensorization and edge transitivity. Equivalently telescope the variance by revealing bits and apply Jensen to the conditional differences. Multiplying by branch disagreement gives a full pivotal probability at least $`e^{-3L}`$ by (3). Since $`B\ge10L`$ and $`L/\ln w\to\infty`$, the additive error is absorbed into the spare precision. This proves the third assertion. The mean shift of an individual zero indicator conditional on rejection is $`q(1-q)`$ times its pivotal probability divided by the rejection probability, so it too agrees relatively. The bounds are uniform in the edge and the indicated bias interval.

## 4. A positive graph circuit

Precompute all lower thresholds on each class, their full total and their total outside the remainder by prefix recurrences. For any row $`(h,l)`$ one needs just the threshold comparison to one fixed score. A lower bound on an order statistic costs $`O_D(1)`$ gates by taking a union of intersections of class thresholds. A lower bound on the sum of the extremes costs $`O_D(Q)`$ gates by splitting it in all ways. Lexicographic comparison with a fixed tuple uses only these lower thresholds. Take the OR of the tests that all preceding entries are at least the corresponding constants and the next is strictly larger, also allowing all entries at least their constants. This is correct even with ties.

Conjoin each score test with the two lower bounds for $h$ and $l$ and take the OR over rows. To justify use of lower bounds, the row thresholds are nonincreasing when either index increases, including constant rows interpreted as infinite thresholds of either sign. The exact row is included, and every earlier row in this partial order gives a sufficient condition. There are $`O_D(Q)`$ rows. The graph cost is $`O_D(Q^2)`$ with one charge per physical binary gate and free reuse. Dualize to the original ones convention. The full cost and the restriction to a hard seed are as in [section 5 of the first construction](relative.md#5-resources-and-the-remaining-exact-requirement).
