# Reading the active-rank test on the target profile

Use [the fixed-rank notation](ranks.md). Along a subsequence write $`\gamma`$ for the limit of $`1+Q/r`$, so $`3/2\le\gamma\le2`$. Define
```math
a_s=(s_0-s)/x,\qquad H_s=-\ln p_s/L.
```
Here $`H_s`$ denotes a graph cost, infinite at zero probability. The scaled negative log $`I_v`$ at the nearest active rank for $u$ has, after extraction, a uniform limit $`I(u)`$ on bounded nonnegative intervals. A full match requires, throughout the region $`I(u)\lt1`$,
```math
\sqrt{2I(u)}-\sqrt{2I(b)}
\ \ge\ \sqrt{\frac{\gamma}{1+\gamma}}\,(u-b),
\qquad 0\le b\le u . \qquad (36)
```
In particular one can test just **one graph count**. Whenever $`a_s\to a`$ with $`0\le a\le\sqrt{2\gamma/(1+\gamma)}`$, a full match requires
```math
\liminf H_s\ge a^2/2 . \qquad (37)
```
Any strict violation along a sequence excludes full matches along that sequence. The present graph estimates do not decide (37).

## 1. The contributing counts

Fix $`0\le u\le U`$. Uniformly there,
```math
I_v=\min_{s:\,|a_s|\le K}\left(H_s+\frac{\gamma}{2}(u-a_s)^2\right)+o(1) \qquad (38)
```
for a large fixed $K$ depending on $U$. Indeed the graph total has the hypergeometric expansion of [section 2](ranks.md#2-a-cost-sphere-for-the-hypergeometric-law), summing over the split, whose central value attains the exponent. The single count $`s_0`$ has $`H_{s_0}=o(1)`$ by [the graph estimate](lift.md#1-graph-estimates-used-for-the-lift). The tails can therefore be neglected by increasing $K$, and there are only polynomially many terms. The displayed minimum has bounded Lipschitz constant on that interval. Uniform subsequential convergence follows, using a diagonal subsequence as needed. The limit is nondecreasing since $`p_s`$ is nondecreasing and graph totals couple across active ranks. It vanishes at zero and is positive for every $`u\gt0`$, by splitting at $`s_0-u x/2`$ and using the drift and bounded differences in the graph estimate. In particular $`I`$ is locally Lipschitz.

Call a limit $`(a,H)`$ of $`(a_s,H_s)`$ on a further subsequence contributing at $u$ if
```math
I(u)=H+\frac{\gamma}{2}(u-a)^2.
```
There is always such a pair by (38). The same counts give an upper bound on $`I(t)`$ by this quadratic at every $t$ (using a larger box if necessary). At an interior differentiability point, all contributing pairs therefore have $`I'(u)=\gamma(u-a)`$. In particular the displacement $`D_v`$ of [equation (31)](ranks.md) tends to $`I'(u)/\gamma`$. Otherwise the conditional graph law would put nonvanishing mass away from that single displacement. By the negligible tails and polynomial number of terms some count away from it would contribute along a further subsequence.

Thus (31) implies $`(\sqrt{2I})'\ge\sqrt{\gamma/(1+\gamma)}`$ at differentiability points with $`0\lt I\lt1`$. Integrate on compact interior intervals and use continuity at zero to prove (36). Equivalently at **every** contributing pair at any positive interior $u$ with $`I(u)\lt1`$,
```math
H\le\gamma^2(u-a)^2/2 . \qquad (39)
```
For necessity bound right secants from above by the supporting quadratic, obtaining $`\gamma(u-a)/\sqrt{2I(u)}\ge\sqrt{\gamma/(1+\gamma)}`$, and square. Conversely (39) at differentiability points implies that derivative bound since $`I'\ge0`$. This includes the cost of reaching a split with the actual active-rank law. Compare [SYNTH's independent-bias contributing test (1)](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/secant.md), which has coefficient one in (38) and (39).

In particular $`I(u)\ge\min(1,\gamma u^2/(2(1+\gamma)))`$ by (36). For (37) put $`u=(1+1/\gamma)a`$ in that lower bound and use the chosen count in (38). The right side of (37) results by subtraction, even if the chosen count never contributes. This is where the upper endpoint on $a$ arises.

There is also a direct comparison with [the sufficient growth test (17)](quantiles.md). If the fixed-count costs converge locally uniformly to a differentiable function $`H(a)`$, at an interior contributing displacement $a$ the minimum in (38) forces $`H'(a)=\gamma(u-a)`$. Then (39) requires $`H'(a)\ge\sqrt{2H(a)}`$. In (17), $`x^2=s_0L`$ and $`s/s_0\to1`$. Consequently the corresponding finite difference $`x(H_s-H_{s+1})`$ must exceed $`\sqrt{2H_s}`$ by a fixed relative margin to use that sufficient test, up to vanishing relative errors from the logarithm and $`s/s_0`$. The latter test covers the whole stated probability range. A limiting derivative on contributing counts alone cannot justify that finite-difference bound.

## 2. An obstruction hidden by independent sampling

Here is a scalar comparison, using the idea of a rare alternative in [the prior test](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/secant.md#why-the-extension-matters). It distinguishes the two rate tests even if the independent one is extended to every bounded bias displacement where its cost is below one.

Let $`\Phi`$ be the standard normal distribution function. With $`b=53/100`$ take the increasing scalar fractions
```math
p_s^*=(1-e^{-bL})\Phi(-\sqrt{2L}\,a_s)
+e^{-bL}\Phi(-\sqrt{L/2}\,a_s).
```
This example compares tests on profiles. It carries no assertion of graph realizability or integer counts. On bounded displacements the two scaled costs are $`(a_+)^2`$ and $`b+(a_+)^2/4`$ up to $`o(1)`$, by normal tail bounds with $`a_+=\max(a,0)`$. The minimum in (38) gives
```math
I_\gamma(u)=\min\left\{\frac{2\gamma}{\gamma+2}\,\frac{u^2}{2},
\ b+\frac{\gamma}{2\gamma+1}\,\frac{u^2}{2}\right\}.
```
Indeed a cost $`C a^2/2`$ is minimized together with the sampling cost at $`a=\gamma u/(\gamma+C)`$ for $`u\ge0`$. Independent graph bias gives exactly this same formula with $`\gamma=1`$ by the binomial expansion.

At the switch the common cost is $`(4b/3)(1+1/(2\gamma))`$. For independent bias this equals $`2b\gt1`$, so until cost one the first quadratic alone applies and the square root slope is $`\sqrt{2/3}\gt1/\sqrt2`$. For every $`3/2\le\gamma\le2`$ the switch occurs strictly below one. Immediately after it the derivative of $`\sqrt{2I_\gamma}`$ is at most $`\sqrt{\gamma/(2\gamma+1)}\lt\sqrt{\gamma/(1+\gamma)}`$. Thus (36) fails at active ranks where the tree contribution remains visible. Averaging first at independent bias would miss this obstruction.

## 3. Equality with a genuine two-class response

On lengths with even $Q$ take as a separate comparison the graph vote
```math
\max(i,l)\ge\lceil s_0/2\rceil.
```
Both halves have exactly the same size. This one increasing rule is transitive on graph positions. Replacing the graph vote in the majority by it gives exact labeled counts for that **changed target**, with a positive polynomial realization of those observations by [compression](cost.md). Its center is the supplied threshold $s_0$.

In the active-rank expansion (33) the rejecting constraint is $`y+|z|\ge u+o(1)`$ in the bounded region. Minimize $`\gamma y^2+z^2`$ there. For $`u\ge0`$ the minimizing coordinates have $`y=u/(1+\gamma)`$ and $`|z|=\gamma u/(1+\gamma)`$. The same exponent is attained by rounding the corresponding counts up, paying $`O(1)`$ extra positions from the tree. This gives $`I(u)=\gamma u^2/(2(1+\gamma))`$ and equality in the limiting displacement test. At fixed graph count the split alone pays $`a^2/2`$ for $`a\ge0`$, by the two-class hypergeometric expansion. This saturates (37) as well. Thus the rate comparisons are sharp for a graph vote using just the two specified counts. This example supplies no identity with the actual HALF-CLIQUE profile.
