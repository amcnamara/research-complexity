# When an independent one-quarter estimate would decide exact matching

The earlier [two-class comparison (9)](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/geometry.md#a-consequence-across-a-whole-interval-of-biases) gave an exclusion below one quarter. Reaching or exceeding that bound at one bias gives no construction. Here is a positive implication under a **uniform quadratic law**. It uses the exact integer construction and the graph smoothing estimate. The earlier slope result alone only matched a limiting rate and leading shifts.

Use $`T=j\ln m`$ and $`L=t\ln w`$ as in [the fixed-count criterion](smooth.md). Let $`C(q)`$ denote the true graph rejection probability for independent missing edges of probability $q$. Suppose for a constant $`0\lt B\lt1/2`$ and **each** pair of positive fixed $c,K$, uniformly for positive real $z$ in the indicated range along a sequence of lengths,
```math
-\ln C\big((s_0-z)/Q\big)=(B+o(1))z^2/s_0,
\qquad cT\le z^2/s_0\le K L . \qquad (50)
```
Then for this sequence the exact full single-pin match eventually exists if $`B\gt1/4`$ and eventually fails if $`B\lt1/4`$. The equality case remains open. In (50) the symbol $B$ is a rate coefficient, independent of the two class sizes.

In fact (50) and [equation (40)](smooth.md) are equivalent for
```math
\kappa=\frac{2B}{1-2B},\qquad B=\frac{\kappa}{2(1+\kappa)} . \qquad (51)
```
This comparison concerns logarithmic probabilities. Neither approximation is by itself used to round an integer. After transferring (50) to (40), the curvature argument gives exact finite quantile inequalities, and the ordered lift pays for the remaining errors.

## From independent probabilities to fixed counts

Fix any sequence of positive integral displacements $y$ in the range of (40) and put $`D=y^2/s_0`$. Then $`D/\ln w\to\infty`$ and $`D=O(L)`$. Set $`a_s=(s_0-s)/y`$, $`h_s=-\ln p_s/D`$. At bias $`q=(s_0-u y)/Q`$ for each fixed $`u\gt0`$, binomial point masses at bounded $`a_s`$ have scaled cost $`(u-a_s)^2/2+o(1)`$ by Stirling, since $`y=o(w)`$ and $`\ln w=o(D)`$. Each such bias lies in (50), with constants allowed to depend on $u$. As in [the prior contributing-count calculation](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/secant.md#the-two-costs), a largest summand therefore gives a count satisfying
```math
Bu^2=h_s+(u-a_s)^2/2+o(1).
```
The count lies in a fixed bounded box by binomial tails. The number of summands is polynomial.

Every limiting pair $`(a,h)`$ from those counts also satisfies $`Bv^2\le h+(v-a)^2/2`$ for every fixed $`v\gt0`$, since the same count is available at that bias. Equality holds at $u$, so differentiating the touching quadratics gives
```math
a=(1-2B)u,\qquad h=\kappa a^2/2.
```
The limits are unique. Given fixed small $`\delta\gt0`$ choose $`u=(1+\delta)/(1-2B)`$ and $`u=(1-\delta)/(1-2B)`$. The first contributing count has displacement eventually greater than $y$, the second less than $y$. By monotonicity of the actual $`p_s`$,
```math
\kappa(1-\delta)^2/2-o(1)\le -\ln p_{s_0-y}/D
\le\kappa(1+\delta)^2/2+o(1).
```
Let $`\delta`$ decrease to zero. Since the original sequence of displacements was arbitrary, this proves (40) with its full uniformity. The argument does not assume an inversion formula for a general smoothed profile.

## From fixed counts to independent probabilities

Take an arbitrary $z$ in (50). Set $`D=z^2/s_0`$ and $`a_s=(s_0-s)/z`$. A single term with $`a_s\to1/(1+\kappa)`$ gives limiting upper cost at most $B$ by (40). Again any largest term has bounded displacement. At a positive limiting displacement $a$, the limiting cost is
```math
\kappa a^2/2+(1-a)^2/2
=B+\frac{1+\kappa}2\left(a-\frac{1}{1+\kappa}\right)^2.
```
At a nonpositive limit, even the binomial cost is at least one half in the limit. This yields (50) and proves (51). The positive claim for $`B\gt1/4`$ now follows from [equations (41)–(43)](smooth.md) and the negative claim from [equation (37)](rates.md). For exclusion a single strict violation of the earlier one-quarter lower bound still suffices without the uniformity of (50).

No estimate in this argument assigns such a coefficient to HALF-CLIQUE. In particular a curve limit tested only at fixed fractions of $`\sqrt{s_0L}`$ need not control the smaller scales in (50).
