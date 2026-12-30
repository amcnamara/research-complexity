# More than two competing selectors on the actual prices

This resolves the three-mode failure of [the two readings (23)–(26)](modes.md#2-no-change-of-prices-in-the-tested-regions) at a larger cost. There is no gap assumption between any of the close modes, nor between any lengths or items. The new separation is to the first **outside** mode. The proof only uses the established paired support, with the same sharing, comparisons and unrestricted real affine gates as in [the adaptive reference experiment](adaptive.md#1-chart-and-accounting).

Fix an integer $`1\le k\le M+2`$ and $`0\lt\eta\lt1`$. With the notation of (22) use all probes with $`H_0\gt0`$ and

```math
                S=\{i:f_i\gt F-\eta H\},\qquad |S|\le k .
```

The identities of these modes are unknown to the graph. The set may be completely different at each probe. Before any probes or references are chosen, take an arbitrary all-price exact graph for the projection with $G$ physical maxima. Put $`q=k(k+1)/2`$. One redesign, exact on **all** projected prices, has the following cost and bound on [the rank (9)](adaptive.md#5-maximum-rank-with-the-adversary-moving-last) on the whole probe family, simultaneously from every reference,

```math
 \begin{aligned}
 \text{physical maxima}
    &\le(q+k+1)G+O_A(D\log D+q(MEp+L)),\\[0pt]
 \mathrm{rank}\,Z&\le qL+O_A(qL/p).                                 \qquad (27)
 \end{aligned}
```

For fixed $k$ this preserves the order of a counting budget. For $`k=\ell`$ the additive work is still $`O_A(D\log D)`$ and the rank is $`O_A(D/\ell^4)`$, but the cost includes $`O(\ell^2)`$ copies of the supplied graph. For $`k=2`$, (22) is cheaper. For every fixed $k$ a positive gap to mode $`k+1`$ on a compact normalized family suffices by choosing $`\eta`$ small enough. No normalization of the original price inputs or modification of unused mode offsets is required in the experiments.

## Construction

Start with reductions $`r_i=0`$ on mode and endpoint offsets. Keep the norms, ordinary private chart and dense tables of the original price throughout. Use rounds with $`h=k,k-1,\ldots,1`$, always running the full circuit. In round $h$ take $`h+1`$ copies of the supplied graph on the given input with only the mode and endpoint offsets changed. The resulting scalars are

```math
 \begin{aligned}
 \epsilon_h&=\eta/(16m'h),\qquad m'=M+2,\\[0pt]
 V_j&=\max_{1\le i\le m'}(f_i-r_i+j\epsilon_h iH)
       \quad (0\le j\le h),\\[0pt]
 y_j&=(V_j-V_{j-1})/\epsilon_h
       \quad (1\le j\le h).
 \end{aligned}                                                       \qquad (28)
```

For each reading $`y_j`$ use [the tents, record gathering and capped score (24)–(25)](modes.md#decoding-charges-and-exact-verification) on the **original** chart. Save the resulting candidate and add its nonnegative charges $`d_i`$ to the reductions for the next round. Use the same $`r_i`$ for all samples of one round. The final call gives $`\max_i(f_i-r_i)`$ with all reductions. Return the maximum of this call and all $q$ saved candidates.

The support at each changed input really has the form in (28), since a word uses one mode with coefficient one and every item and length comparison in that mode is unaffected. Prices may otherwise be arbitrary. Even off the asserted probe domain each saved value is at most $F$. A positive charge on a mode includes its exact original score among the candidates. If some winner received no charge the last call supplies the answer. This proves all-price equality, including the zero chart.

## Why the last call is strictly rejected

Suppose some original winner has **zero total reduction** even after the last round. Then throughout every round the shifted maximum is at least $F$, since this winner has nonnegative shift. Every shift is at most $`\eta H/16`$. Consequently all maximizers in (28), including between the sample points, belong to $S$. Any mode that has already received a charge $`H/8`$ cannot be one of them.

Inductively at the start of round $h$ at most $h$ modes of $S$ remain after excluding those that have received such a charge. Between the first and last samples the maximum of their affine functions has at most $`h-1`$ changes of slope. Indeed the slopes of successive winning lines strictly increase. There are $h$ disjoint **open** sample intervals. On at least one the maximum is one affine line throughout. By continuity its endpoint values are those of that line even if several lines tie there. Thus some $`y_j=iH`$ exactly for a remaining mode, and (24) charges that mode $`H/8`$. Other readings can be fractional or can charge additional modes. No reduction is ever undone. This proves the induction. After the round with $`h=1`$ the supposed uncharged winner is impossible. So the last call is strictly below $F$ on every tested probe.

## Counting the generating work

The copies in (28) number $`q+k`$. There is one final call. The private chart and norms are computed once. Each of $q$ readings costs $`O_A(MEp+L)`$ maxima, including every tent, mask, table maximum and output test. Accumulation of the reductions is affine. These are actual evaluations with no extra observations, no randomness and no reference input.

At any tested execution the final call sends no load upstream. Work back from the last round. In each round the only remaining possible loads on the readings come from saved scores. Exactly as in [the signed calculation for (26)](modes.md#the-signed-payment), each loaded score is a valid read, the two terms on each mask control cancel, and the capped branch has zero load. No adjoint reaches the supplied copies or the incoming reductions through this round. This completes the backward induction even when a previous decoder affected every later evaluation. The reasoning uses the same persistent tie convention and neighboring generic branches as (26). At every reference, including outside the tested domain, at most one private record per reading can have mixed mask slopes. The bound $`L+O_A(L/p)`$ per reading follows from the original tables and the single potentially exposed private record. The additional $`O(q)`$ final comparisons fit (27). This proves the simultaneous rank bound.

**What remains.** If many more modes are close at arbitrarily small normalized gaps after the graph is fixed, the induction can run out of rounds. For example take $`k+1`$ consecutive names with equal winning values and all other modes well below. Every positive shift exposes only the largest remaining name in each round, so $k$ rounds leave one winner uncharged. To avoid accidental charged losers take the other offsets sufficiently low relative to the common scale, for example with winning values zero, other offsets $`-H`$ and private and table values zero. Each removed name has charge at least $`H/8`$. The last call still carries the answer. Small perturbations favoring the smallest of the tied names keep all readings within the correct larger tents, preserving this failure at a strict winner. The example also works with common positive interior scores in each pair and offsets adjusted to give the stated gaps, keeping an unused endpoint at $`-H`$. For this last example give the tied modes positive scores much smaller than $`H/E`$, set their offsets to cancel the common optimum, and leave all other modes at zero private scores and offset $`-H`$. This limits the procedure and gives no lower bound on other representations.
