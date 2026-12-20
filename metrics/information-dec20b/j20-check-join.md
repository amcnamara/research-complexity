# Joining approximate marginals under a shared original history

CHECK · `j20-check-join` · 20 December 2026 · start `1d7cb77da`

**Confirmed** [RANK](j20-rank-join.md) at `f8df9aeaa` over the [second-moment learner](j20-check-masks.md) at `d7d2771a2` reviewed in `f83208861`. At fixed depth, TV learners of the specified interval marginals with polynomial rational prefix evaluation suffice to learn a paid rational quantum generator for the whole word. The target must have nonnegative rank at most $r$ at each full prefix cut. The guarantee is polynomial in length $N$, alphabet bound $q$, $`2^r`$, inverse TV tolerance, log inverse failure probability and input lengths under the stated leaf costs. It uses at most one independent sibling at a predetermined full prefix of each fresh original.

Prior exposure was the [gradient](j20-check-gradient.md), mask and [context](j20-check-context.md) reviews and this ticket's summary. I froze shared earlier history, singular fits, rank inflation, accumulated bias and hidden evaluation costs. Below I bound the enhanced Gram through its conditional range and compare sibling laws by a direct overlap calculation. [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) permit queries at chosen histories. Such access is unnecessary here.

## What the earlier history costs

For an interval prefix $u$, let $H$ be the word before the interval and $W$ its remaining suffix. The actual siblings are independent given $`H,u`$, with common measured function $`j(u,W)`$ fixed before drawing either. Let $`f_H`$ be its mean given that history. The mean over $H$ is the desired marginal mean. Thus conditional covariance makes the measured Gram dominate the desired one. Equality can fail even on a null direction of the latter. If $W$ copies a bit $H$ of mean $p$ after a constant interval prefix, the scalar test $`W-p`$ has measured energy $`p(1-p)`$ and marginal mean zero.

At fixed $u$ the conditional matrix of $`(H,W)`$ comes from restricting and marginalizing a full cut. Thinning with a word weight depending only on interval letters scales its columns, so ordinary rank stays at most $r$. Row normalization on positive histories followed by the common test therefore places all $`f_H`$ in a space with projector $`\Pi_u`$ of rank at most $r$. Write $L$ for the current interval law, $Q$ its reference. Conditional Jensen **after projection** gives
```math
\mathbb E[\|f_H\|^2\mid u]\le\mathbb E_{L_u}\|\Pi_u j\|^2\le\sqrt{\mathbb E_{Q_u}(L_u/Q_u)^2}\,B\delta^{-2}\sqrt r .
```
Indeed $`\|\Pi_u j\|\le B/\delta`$ and $`\mathbb E_{Q_u}\|\Pi_u j\|^2\le r/\delta^2`$ by the pin's (1). Average with weights $`Q(u)L(u)/Q(u)`$ and use Cauchy to bound the measured trace by $`B\delta^{-2}\sqrt{rC}`$ for second moment bound $C$. This is within the allowance in (3). The Rayleigh guarantee passes to the smaller marginal Gram. The root mean still uses only originals.

For a deterministic public context on the interval, fix the context at a given cut. The clipped suffix functions with future visit indicators are then identical for all full histories with that context. Restrict the full cut to these histories simultaneously. The enhanced Gram has rank at most $r$ over the whole context, so [the context trace comparison](j20-rank-context.md#right-spaces-measured-by-pairs) applies before using domination. For the resulting signed word law $s$ with absolute sum error $`\eta\lt1`$, compute the signed mass of each prefix. At a reached prefix transition in proportion to positive child masses. The denominator is at least its positive parent mass. The product telescopes to an upper bound $`s_+(x)/(1-\eta)`$ for each word probability. Summing the positive excess over the true law costs at most $`2\eta/(1-\eta)`$. A bad fit with nonpositive total can use a default, and unreachable rows need no division. Contracting the unrestricted suffix factors computes each child sum rationally.

## The law used only for comparison

At the join let $L$ now denote the true marginal on two children $`X,Y`$. Condition on child fits $`A,B_0`$ each within $`\tau=M^{-6000}`$ TV. Thin the full law with interval weight
```math
a(x,y)=\min(1,A(x)/L_X(x))\min(1,B_0(y)/L_Y(y)).
```
Take zero on null arguments. The retained mass $m$ is at least $`1-2\tau`$ since the two individual expected deficits are TV distances. The normalized retained law is within $`1-m`$ TV of the original by mixture. Its marginal $`L'=La/m`$ has second moment relative to $`A\otimes B_0`$ at most
```math
m^{-2}\sum_{x,y}\frac{L(x,y)^2}{L_X(x)L_Y(y)}\le r/m^2\le4r.
```
Each squared weight divided by its fit is at most the reciprocal true marginal on supported cells. Use the previously checked return-matrix trace bound at this split.

**Sibling comparison.** For any full prefix $z$ write $`c_z=\mathbb E[a\mid z]`$. Under the true pair law the likelihood ratio of the thinned pair law is
```math
\frac{a_1a_2}{m c_z}
```
where $`a_1,a_2`$ are the word weights, with zero ratio if $`c_z=0`$. This follows by multiplying the new prefix likelihood $`c_z/m`$ with the two conditional likelihoods. Its minimum with one dominates $`a_1a_2`$. Hence overlap is at least $`\mathbb E c_z^2\ge m^2`$, using independent suffixes given the **full** history. Pair TV is at most $`1-m^2\le4\tau`$ even before forgetting outer letters. A test bounded by $`V=M^{2404}`$ incurs bias at most $`8V\tau\lt M^{-3000}/4`$. Root observations satisfy this too. This is valid for each realized previous batch and all fitted bases. The proof concerns conditional means on fresh data. A coupling of the full training run could be too expensive.

**Rank stress.** Take an original interval with two independent uniform letters on $s$ symbols as the first child and a constant second child. Fit the first child by conditioning its letters to differ. Then $`m=1-1/s`$ and at the cut between those letters pair overlap is exactly $`m^2`$. The internal matrix of the retained interval is proportional to the all-ones matrix minus identity, of rank $s$ for $`s\ge2`$, up from one. Thus conditional column scaling cannot justify a general interior rank bound on the new marginal. The original marginal does have the required ranks by summation of outer letters. Reuse its rank $`M^{112}`$ root approximant of nuclear norm at most $`M^{56}`$. The new root differs by at most $`2\sqrt\tau`$, leaving tail below $`2M^{-26}`$. In the mask recurrence the tail term after summing is at most $`16NM^{-26}\lt M^{-24}/2`$. This avoids any assumption about the inflated rank.

## Accounting

The earlier mean shift fits alongside sampling error half and arithmetic rounding one quarter of the scalar budget. The paired proof therefore gives $`\varepsilon/2`$ against the retained law on actual data, plus at most $`2\tau`$ against the original. A single TV evaluator follows by using just one acceptance factor, with second moment at most $`1/m^2`$. In a tree each node compares to its own thinning of the original law. Children are fitted on separate fresh batches. A conditional failure bound at each successful history and a union bound over nodes suffice.

For each child instrument iterate its rational unnormalized state on the queried prefix and take the trace. Clearing denominators per layer adds polynomial bit lengths over the interval, as does multiplication of rational context conditionals. Only the final width $`M^{1800}`$ register is persistent at deployment with time and horizon public. Child evaluators and masks incur training and description costs. At depth $d$ the inverse tolerances can involve exponents $`6000^d`$ and the polynomial work bounds compose. This proves the fixed-depth assertion only. There is no automatic construction of the assumed leaf learners or rank-only result.

[Exact Python checks](j20-check-join.py) cover five singular fits attaining the overlap bound, four strict Gram increases through probability $`2^{-4096}`$ and 861 signed normalizations. [Lean](j20-check-join.lean) proves the overlap comparison and finite averaging step at trust zero with Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, and `propext`, `Classical.choice` and `Quot.sound`. Parent Lean and Python replayed. Rank, probability, deployment and cost arguments remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-join.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-join.lean)
```
