# What a mean price would require

Keep the [model, saturated targets and common block](cuts.md). This is a separate extension. The maximum-price result there uses no lower bound on any weight or approximation gap. Here allow only a polynomial **mean** joint binary cost and ask what survives.

## Removing expensive positions

Let $M$ be the balanced count and $`F=2Q-M`$. Write $p$ for the prescribed table. Allow success on each signed test to fall below its target by at most $`\xi\ge0`$. Fix a list on the lifted source. Omit positions of total probability $`\beta`$ chosen before the block. Replace their entries by ones on both signs for the analysis. In (4) use threshold $`p_e^+-\xi-\beta`$ on retained positive signals only. A low pivot always passes. At an accepting high pivot, the two signs of coverage including those free ones are each at least the corresponding target minus $`\xi`$ in the weighted table.

Take a block good for every retained position. A retained draw covers at most $M$ entries and if it hits $M$ its entire table is a balanced cut. Let $u$ be the total probability of retained positions covering fewer than $M$ entries. Since counts are integers, the weighted total lies between

```math
M-2Q\xi\qquad\text{and}\qquad M+F\beta-u .
```

Therefore $`u\le 2Q\xi+F\beta`$. Two implications follow.

1. Keep the attained cuts and give the other positions perfect coverage. This dominates $`p-\xi`$ entrywise, with at most $`2Q\xi+(F+1)\beta`$ probability exempted from the cut rule.
2. Instead give the other positions arbitrary balanced cuts. Before the change, an individual entry lay between $`p_e^\sigma-\xi`$ and $`p_e^\sigma+2Q\xi+F\beta`$ by summing the lower bounds on the other entries. Changing a mass at most $`u+\beta`$ gives a genuine mixture of cuts with the original weights and uniform absolute error at most

```math
2\big(2Q\xi+(F+1)\beta\big)
\qquad (26)
```

from $p$ on all signed pairs. [Robust.lean](Robust.lean) checks the noncut mass estimate and (26) from the total and individual inequalities.

If either conclusion is impossible, the good block rejects every high pivot for which it is good. Use (5)–(6) in [the price calculation](cuts.md#lengths-and-cost) with only the retained vectors. For a mean cost $U$ one can omit all draws costing more than $`U/\theta`$ for $`0\lt\theta\le1`$, leaving $`\beta\le\theta`$ by Markov's inequality. This also holds for $`U=0`$ by positivity of the original weights. The thresholds remain exact Boolean decisions with arbitrary real coefficients.

## Exact targets and exemptions

For each prescribed list and saturated target let $`\eta_N`$ be the least total weight of positions which can be given perfect coverage while assigning balanced cuts elsewhere, so that the resulting table dominates the targets. This is a minimum over a nonempty finite set of choices. It is zero exactly when a cut solution exists, since each cut row has total $M$.

* On any source the mean price can be at most $`NB+\eta_N S_0(f)`$. Use the individual replies for a minimizing assignment and broadcast the exact positive answer on the exempt draws.
* For $`\eta_N\gt0`$ and $`\xi=0`$, take $`\theta=\eta_N/(2(F+1))`$. The first conclusion above would contradict minimality. Thus on the lifted source a mean bound $U$ suffices for extraction at retained maximum price at most $`2(F+1)U/\eta_N`$. In particular an inverse-polynomial lower bound on $`\eta_N`$ on polynomially dense tested lengths suffices for the universal equivalence even under a mean bound.

**Smallest exempt mass can be tiny.** On dyadic $`N\ge16`$ use [the rational construction (9)](construction.md#split-into-equal-and-opposite-halves) at uniform targets. Multiply its masses by $`1-\delta`$ and add one atom of mass $`\delta=\sqrt{2}\,2^{-2N}`$. This still uses fewer than $`2(N-1)`$ positions. No subset has mass $`b_N`$. Its mass has form $`(1-\delta)a+\delta b`$ with rational $a$ and $`b\in\{0,1\}`$, and rationality would force $`a=b`$. Hence there is no cut solution. Exempting just the new atom suffices, and since it is the smallest mass, $`\eta_N=\delta`$. Positive DNF on the full cube costs at most $`(N+1)2^N`$ gates, so the universal mean price is polynomial. The maximum-price question at these same prescribed weights is equivalent to exact deletion. This control makes no separation claim for the circuit classes.

## Uniform targets near the smallest support

For each fixed $`0\lt\alpha\lt1`$, the following hypothesis is equivalent to polynomial exact deletion on all lengths. On every sufficiently large power of two, every source has a law with polynomial mean price, at most $`N+(1-\alpha)\log_2\log_2 N`$ positions and pointwise success at least $`b_N-N^{-6}`$ on every raw pair at every pivot. Here the probabilities can even be chosen **after** the source and before the pair and input.

Indeed use $`\xi=\theta=N^{-6}`$. Then $`2Q\le N^2`$, $`F+1\le N^2`$, and (26) is at most $`4N^{-4}`$. This contradicts [the robust obstruction (22)](robust.md). The retained maximum price is at most $`N^6 U`$. Take the next sufficiently large power of two at least $`n^2`$ in (5), with $`t\le N^2`$. All lengths and costs are polynomial as in (6). Conversely one exact broadcast suffices. Any polynomially dense set of even lengths works in place of the powers of two.

This extends the [supervisor comparison at support at most the raw length](https://github.com/amcnamara/research-complexity/blob/77469559ec350e727812844e7f4d445a8af7c65a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-004346-balance.md#claim) while preserving its tolerance, timing, mean cost and unrestricted redesign. At larger support [the construction](construction.md) reaches the exact target unconditionally with $`N+4\log_2 N-6`$ draws. The minimum unrestricted support between the growing bounds remains open.
