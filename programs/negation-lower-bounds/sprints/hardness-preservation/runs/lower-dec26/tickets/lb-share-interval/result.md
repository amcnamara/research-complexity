# Matching the graph pins over a whole interval

**Transfer decision, candidate.** Full deterministic matching on the two prescribed halves through total zero weight $`100w`$ remains open for the actual K3 graph profile. Short intervals of graph dependence fail. Even with arbitrarily long intervals, a common graph score with interval upper level sets on every fixed-count line fails. There is one positive circuit giving an exact padded prefix and exact active counts on the other side of one narrow band. **That particular circuit falls short on every later padded total.**

A uniform quadratic law for the independent graph rejection probability would decide the full question on either strict side of one quarter. This is a conditional positive result as well as an exclusion. None of the graph estimates here establishes the required law or the side of the threshold.

## The exact observations

Keep [the original K3 host](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output) at every sufficiently large full length $n$. Let $`w=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom w2`$, $`r=2m(2^j-1)`$ tree positions and $`P=n-Q-r`$ ignored positions. The candidate is one deterministic increasing rejection rule in the tree zeros and the two missing-edge counts of classes $`\lfloor Q/2\rfloor,\lceil Q/2\rceil`$. A total counts any pinned zero. Observations are labeled integer counts, unpinned and with either value of each named graph bit separately. There is no requirement on tree pins.

[Equation (2)](layers.md) uses three integer columns per cell for the total and the two class incidences per label. Subtraction gives the complementary pin values. It characterizes the problem with a common lexicographic order on tree sets and upper-shadow inequalities. Any feasible table can be [implemented](cost.md) with $`O(n^2)`$ positive gates after compression. The comparison counts each physical binary AND and OR once, allows free constants, wires and fan-out, and uses no NOT gates. It preserves the observed counts. It gives no value agreement with K3 on arbitrary inputs and no change to the [lower-budget obligation](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/negation-lower-bounds/OBLIGATIONS.md).

## Intervals and their limits

Let $t$ be the minimum zeros defeating a branch, $`L=t\ln w`$, $`s_0`$ the first graph count where the expected independence number of the missing graph is at most $`\lceil w/2\rceil`$, $`x=\sqrt{s_0L}`$ and $`v_0=(1+r/Q)s_0`$.

* [The prior excess control (22)](https://github.com/amcnamara/research-complexity/blob/5274b5d7030248068b085c71e40c5c0499f7b3a3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-crossings/excess.md) overcounts all graph pins simultaneously for chains of graph-dependent rows of length $`o(\sqrt w)`$. [Equation (20)](persist.md) now forces one fixed graph distinction throughout a tree subcube of dimension at least $`(1-o(1))(r/Q)x`$. Only the aggregate tree pivotal sum is needed. This permits the precise adjacent pivot to move.
* [The split test](splits.md) forces an interval of $`\Omega(x)`$ graph totals with large left and right rejecting blocks separated by an accepting middle, all on one tree subcube of dimension $`\Omega(x)`$, or opposite responses on two cross-incomparable subcubes of that dimension. Compression forces the first alternative. Nested rows with interval rejection in the split therefore cannot suffice.
* [The unconditional construction (24)](band.md) matches every active observation through $`v_0-Kx`$ and from $`v_0`$ through $`100w`$ for one sufficiently large fixed $K$. Each named graph edge even admits a fixed adjacent pivot on a tree subcube of dimension $w$. Padding preserves the exact lower prefix. [The omitted contribution (47)](deficit.md) makes both pin values and the total strictly low at every later padded weight through $`100w`$. The ratios to the true counts tend to zero on a growing interval near the padded transition.
* [The supervisor's padding argument and its rank refinement](padding.md) apply to any output agreeing on the two active intervals. For any nonempty discrepancy matrix with $k$ nonzero rows of rank $b$, simultaneous agreement can occur at most $`k-b`$ times above the band through the tested padded range. A different choice of the intervening rows could change the discrepancy itself.

The [supervisor's joint-pin comparison](https://github.com/amcnamara/research-complexity/blob/ac1706fd723c9dc7d3c96fec0b5ce3e3df5424fd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/2026-12-26-223717-staffing.md#one-sparse-layer-suffices) limits extensions. Write $u$ for the first rejecting graph rank. The [exact prefix](lift.md) includes $`t+u`$ since $`u\le\sigma`$. There a single fixed edge paired with each other edge already distinguishes incident from disjoint pairs. A half containing an incident edge also contains a disjoint one by size. Requiring those joint counts would thus rule out the very symmetry used here.

## What would settle the band

For actual graph rejection fraction $`p_s`$ at $s$ missing edges, [the active-rank test (31)](ranks.md) compares its hypergeometric average with its conditional displacement. The [single-count consequence (37)](rates.md) requires
```math
\liminf\frac{-\ln p_s}{L}\ge\frac{a^2}2
\quad\text{if}\quad
\frac{s_0-s}{x}\to a,\qquad
0\le a\le\sqrt{\frac{2\gamma}{1+\gamma}},\qquad
\gamma=\lim(1+Q/r).
```
One strict violation along a subsequence suffices for exclusion there. A scalar comparison detects a failure missed by the independent-bias slope test. A changed graph vote on equal halves attains the bound.

For the other direction, [the rare jumps](rare.md) pay for the earliest graph incidences with the actual binomial weights. [The integer lift](lift.md) reduces exact matching to one increasing real array on graph counts. [The quantile test](quantiles.md) realizes it under the finite growth inequality (17), including odd $Q$ by omitting one position and averaging orientations **before** deterministic rounding. [The curvature argument](smooth.md) trades isolated edges for four-vertex paths at fixed independence number. It bounds the actual jump from above in (44) and converts a uniform quadratic cost estimate into the needed lower jump estimate on the positive side.

In particular let $`C(q)`$ be the graph rejection probability for independent missing edges of probability $q$. Suppose, uniformly for each pair of fixed positive $c,K$,
```math
-\ln C((s_0-z)/Q)=(B+o(1))z^2/s_0,
\qquad z\gt0,\qquad c\,j\ln m\le z^2/s_0\le K L,\qquad 0\lt B\lt1/2 .
```
Then [the transfer in (50)–(51)](quarter.md) and (40) give the following comparison.

| Uniform coefficient | Full matching on the specified sequence of lengths |
|---|---|
| $`B\lt1/4`$ | Impossible for all sufficiently large lengths |
| $`B\gt1/4`$ | Possible for all sufficiently large lengths with one positive polynomial circuit per length |
| $`B=1/4`$ | Undecided |

The [earlier leading-rate comparison](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/curve.md) and [SYNTH's contributing-count test](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/secant.md) motivate this comparison. For the positive conclusion it takes the uniform law down to the stated smaller scale. A single upper estimate above one quarter cannot justify it.

**Next decision.** Test (31)–(39) against sharper fixed-count independence estimates and independently check the shadow margins, rare-jump payments and curvature transfer. Reopen full feasibility on evidence for an actual slope violation, for (17) on (42), or for a different ordered realization of the missing ranks. [Source comparison, nineteen Lean checks, finite tests and reproduction](verification.md) are separate from the mathematical claim. Priority is unresolved and the full arguments await independent review.
