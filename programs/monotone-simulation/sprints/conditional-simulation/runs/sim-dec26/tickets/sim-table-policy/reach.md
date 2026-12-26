# How spread out can the list be?

The [forest condition (16)](forest.md) allows a different winning entry on each low yes. The following comparisons use the same exactness and gate model as [(1)](alternatives.md), including the single rejection gap.

## Few alternatives with arbitrary sets

Suppose $`L\le N^\lambda`$, every price set has at least $`M=\lceil N^\beta\rceil`$ members, and on each low yes some candidate has an accepting proof using at most $`N^\tau`$ of its priced labels. Assume $`\beta\gt0`$, $`\lambda,\tau\ge0`$ and

```math
\lambda+\tau\lt\beta/2.
\qquad (23)
```

No geometry is assumed of the sets. Retain $`h=\lfloor\sqrt M/(10L)\rfloor`$ links per set. First mark a center of degree at least $`\sqrt M`$ in each set with such a vertex. Reserve all marked centers, at most $L$. For each marked set, choose $h$ leaves at its center avoiding all marked centers and all previously chosen leaves. This is possible since $`L+Lh\lt\sqrt M`$ eventually. Centers may repeat.

In each remaining set choose a matching of $h$ edges disjoint from all used vertices, adding its endpoints to the used vertices as the procedure goes. At any step at most $`L+2Lh\lt\sqrt M`$ vertices are excluded. Each excludes fewer than $`\sqrt M`$ edges in the current set, leaving an available edge. The retained links lie in one star forest. Their request fraction on a winning proof is at most $`N^\tau/h=O(N^{\tau+\lambda-\beta/2})`$. The size $h$ is polynomially large, so (16) applies. In particular a polynomial list of individually upper-sound, jointly complete alternatives, each entirely positive on its own $M$ positions, suffices when $`L\le N^{\beta/2-\delta}`$ for a fixed $`\delta\gt0`$. The sampling guarantee (4) does not give so short a list.

## Large sets, even with many alternatives

There is a second sufficient regime for arbitrary polynomial lists, with no relation between $L$ and the size of the individual sets. Suppose every set has size $`m_j\ge N^\beta`$ and on every low yes some candidate has price fraction at most $`N^{-\gamma}`$ on its set, where

```math
\beta\gt1/2,\qquad \gamma\gt1/2.
\qquad (24)
```

Use the following random star forest $F$. Give each vertex an independent fair choice between center and leaf. If both classes occur, each leaf independently chooses one uniform center. Otherwise use the empty forest. For any fixed set $E$ of size $m$,

```math
\Pr[|E\cap F|\lt m/(8V)]\le 2\exp(-m/(32V)).
\qquad (25)
```

Indeed the expected crossing count is $`m/2`$. Changing one vertex's class changes the count by at most its degree in $E$. The sum of squared degrees is at most $`2Vm`$. Bounded differences gives probability at most $`\exp(-m/(16V))`$ for fewer than $`m/4`$ crossing edges. For completeness, the conditional mean martingale exposing vertices has differences of conditional range length at most each vertex's degree by pairing completions. The bounded-variable exponential moment bound with parameter $t$ contributes at most $`\exp(t^2\deg(i)^2/8)`$ per difference. Multiplication and optimization give this estimate. Conditional on a good crossing count, the sum of the independent leaf successes has mean at least $`m/(4V)`$, giving the remaining bound by the binomial-type half-mean tail.

Apply (25) to all the listed sets. With positive probability every intersection size is at least $`m_j/(8V)`$. Restrict the price sets to those intersections. Their sizes are $`\Omega(N^{\beta-1/2})`$. The request fractions are at most $`8VN^{-\gamma}=O(N^{1/2-\gamma})`$. Thus (16) applies. In particular an unrestricted $`W_m\le N^{-\gamma}`$ witness with $`m\ge N^\beta`$ in (24) works via the polynomial sampled list (2) and the best entry on each input. The [ordinary-size construction (9)](count.md) lies outside this regime.

## An existence equivalence at the assigned span

Let $`d_N=1+\lceil\sqrt{\log_2 N}\rceil`$. Under the ordinary size premise, the following additional existence statements are equivalent. Each concerns every sufficiently large order, and all polynomial degrees and power exponents are fixed across lengths. Costs can change by a fixed polynomial during conversion.

1. A signed answer at one central start and the one upper no weight has the common-policy power bound of (1) for some fixed positive support and mass exponents.
2. There is a list satisfying (16) on some fixed star forest at each order.
3. At every start where it fits, a positive circuit is correct on the $`d_N`$ consecutive weights beginning there.

The implication from 1 to 3 uses [TABLE at d3730bf6a, (23)](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/redesign.md). Its fixed enlargement fits because the specified gap is nondecreasing and polylogarithmic, with $`g\le m/1024`$ and $`g\varepsilon=o(1)`$ eventually. The implication from 2 to 3 is (17)–(22). From 3, pick a central start, use a single positive answer and take any matching of size $`\lfloor V/2\rfloor`$ for (16). The same answer witnesses 1 with $`m=N`$ and zero requests. Thus even (23) with a single positive-on-a-set candidate, and separately (24) for feasible exponents, follow back from 3.

This is also equivalent to [assertion 2 of LIMIT at 4dfaefff9](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence) at the square-root logarithmic rate, including when its coefficient is small. For that last direction take order $`V=\lceil r^B\rceil`$ with $B$ a fixed sufficiently large constant. The supplied positive span there exceeds $`\lceil\sqrt{\log_2 r}\rceil`$. Use its central answer on just that many old steps by a subinterval and the positive order shift of [LIMIT at 392ace1af](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#native-hc), enlarging $B$ also for the record count. The distinction between upper and lower spans remains essential when only a single rejection weight is promised. The randomized-circuit assertion 1 of LIMIT would follow subject to its separate candidate proof.
