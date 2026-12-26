# What the particular truncated construction misses

The [polynomial propagation argument](padding.md) tests any rule agreeing on both active intervals. For the specific rule constructed in [equation (24)](band.md), one can determine the sign separately. Here take the actual truncation at $`\tau`$ and the prescribed rounding down in the intervening band, regardless of whether a better choice is possible.

**Strict deficit.** For every integer $`v_0-Kx\lt v\lt v_0`$ this output gives strictly fewer active rejections than K3, unpinned and at **each value of every named graph pin**. Consequently all these statistics are strictly too small at **every padded total** from the first such integer through $`100w`$.

Indeed $`s=\sigma+1`$ has $`p_s\gt p_\sigma`$ but $`p_s\le C p_\sigma+e^{-c w}\lt w^{-100}`$ by (12), so $`s\lt\tau`$. At every total in the intervening band, $`h=v-s=\beta s_0+O_K(x)=\Theta(w)`$, and $`D_h\gt0`$ by (4). Before rounding, the three observations there agree with the truncated real target by the first corrections of [section 1](band.md#1-truncate-one-graph-response). Relative to that target the true counts include at least the additional amount
```math
\binom Qs D_h(1-\lambda)(p_s-p_\sigma)\qquad (47)
```
in the unpinned total. The same term times $`s/Q`$ or $`1-s/Q`$ occurs for the corresponding pin value. All are positive. Taking floors can only decrease every one of these counts since their cell coefficients are nonnegative, including for the complementary pin value. The other active totals through $`100w`$ have zero discrepancy. Convolution now preserves the strict deficit from the first discrepant total onward since the ignored length $P$ exceeds $`100w`$.

## Relative error at genuinely padded totals

There are even $`\Omega(x)`$ consecutive padded totals **above** the active transition $`v_0`$ where the constructed rejection counts divided by the true counts tend uniformly to zero for every one of these statistics. Use the integers nearest to
```math
v'=\alpha(s_0-u x),\qquad
\alpha=n/Q=16+o(1),\qquad 1/4\le u\le1/2 . \qquad (48)
```
For this comparison $`s_0\le4w`$ eventually. At $`4w`$ edges the expected number of independent sets of size $`\lceil .49w\rceil`$ is at most $`2^w(1-.49^2+o(1))^{4w}`$, exponentially small. This puts (48) below $`100w`$.

Take a uniform padded word of the rounded total. Write $S,H,J$ for the graph, tree and active zero counts, so $`J=S+H`$. Set $`\gamma'=\alpha/(\alpha-1)`$. The fixed-rank expansion used in [equation (38)](rates.md#1-the-contributing-counts) applies to $S$ with all $`n-Q`$ other positions combined. At $`s=s_0-a x+O(1)`$, for bounded $a$,
```math
\ln\Pr(S=s)=-\tfrac12\gamma'(u-a)^2 L+o(L).
```
The conditional tree weight given this count is $`\Theta(w)`$ with probability tending to one by hypergeometric concentration. On these tree ranks $`d_H=e^{-L+o(L)}`$. The component argument in [section 3 of the curvature estimate](smooth.md#3-from-values-to-the-required-jump) gives $`p_s\ge e^{-C a^2 L-o(L)}`$ uniformly for bounded positive $a$. Take one sufficiently small fixed $`a\gt0`$. There is then $`\delta\gt0`$ such that the target rejection probability is at least
```math
\exp\big(-(1+\gamma' u^2/2-\delta)L\big)
```
uniformly in (48), because the saving linear in $a$ dominates both quadratic costs. The same lower bound with a smaller $`\delta`$ holds for the joint probability of rejection and either value of each fixed graph pin. For this chosen count the extra factors $`s/Q,1-s/Q`$ cost only $`O(\ln w)=o(L)`$ in the logarithm.

For the constructed output we can use just its unpinned probability as an upper bound for all these joint events. At each $J$ the active total is exactly that of the target outside the band. Inside the band it is at most that of the truncated profile, whose graph fraction below $`\tau`$ is at most $`2e^{-8L}`$. These are comparisons of **averages given the active total**, so we can bound them using the target variables $`S,H`$ without any assumption about the actual response at a particular split of the new rule. Uniformly through the requested range $`u_H\le e^{-2L+o(L)}`$, $`d_H\le e^{-L+o(L)}`$ by the witness bound. Hence the constructed probability is at most
```math
e^{-2L+o(L)}+
e^{-L+o(L)}\Big(2e^{-8L}+\Pr(S\ge\tau)+
\Pr(J\ge v_0)+\Pr(J\le v_0-Kx)\Big). \qquad (49)
```
Here $`\tau=s_0+o(x)`$. Indeed $`p_{s_0}`$ is bounded below, whereas (15) of [the deviation estimate](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md) gives $`p_{\lfloor s_0-a x\rfloor}\lt w^{-100}`$ for every fixed $`a\gt0`$. The graph tail in (49) is at most $`e^{-\gamma'u^2L/2+o(L)}`$ by the displayed expansion and unimodality of the hypergeometric mass.

For $J$ the population fraction is $`(1+\beta)/\alpha`$, with mean $`(1+\beta)(s_0-u x)+O(1)`$. The same expansion gives an upper tail with scaled cost
```math
\frac{(1+\beta)u^2}{2(1-(1+\beta)/\alpha)}+o(1)
\gt\frac{\gamma' u^2}2
```
with a fixed margin since $`\beta\ge1-o(1)`$. The lower tail is even smaller for the sufficiently large fixed $K$ of (24). In both expansions one may sum a polynomial number of masses bounded by the first tail mass, since the adjacent ratios decrease past the mode. Thus (49) is at most $`\exp(-(1+\gamma'u^2/2)L+o(L))`$, using $`\gamma'u^2/2\lt1`$. Dividing by the true lower bounds proves the assertion.

These deficits describe the particular construction. No sign restriction on a different output or on a repair of the intervening ranks follows.
