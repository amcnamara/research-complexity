# Prescribed laws at the balanced total

**Both implications hold in the stated model.** For all sufficiently large lengths with cut solutions, every source has the required law at maximum cost at most $NB$. If cuts are infeasible at every sufficiently large length, universal polynomial maximum price is equivalent to polynomial exact deletion of the last NOT. Infeasibility on all large powers of two also suffices. These are candidate results for [reuse](../../../../../../OBLIGATIONS.md), awaiting independent review.

## What the equivalence compares

A source computes one increasing bit $`f(x)=H(x,\neg G(x))`$ on all $N$ raw inputs, with positive $H,G$, joint binary AND/OR count $B$ and one shared NOT. At a pivot $`H(x,0)=0,H(x,1)=1`$, replace just the two bits of a tested pair by the zero indicators of their own signals in a common positive vector. Test whether the supplied guard keeps its value. Require pointwise success at least $`p_e^+`$ at guard zero and $`p_e^-`$ at guard one. Each length prescribes a polynomial list of positive real probabilities summing to one and targets in the unit interval with

```math
\sum_e(p_e^++p_e^-)=2\binom N2 b_N,\qquad
b_N=\frac12+\frac{\lfloor N^2/4\rfloor}{N(N-1)}.
```

The list of vectors may depend on the source and may repeat entries. It precedes the input and pair. Count all physical gates once per draw. Allow nonuniform redesign, free constants, wires, inputs and fan-out and arbitrary depth. Both the maximum price hypothesis and the exact positive size conclusion use one fixed polynomial in the corresponding raw length plus supplied binary size plus one.

A cut solution assigns each list entry a balanced coloring, part sizes differing by at most one. The weighted mass giving a pair at least one endpoint of sign $`\sigma`$ must equal $`p_e^\sigma`$ for every pair and sign. This finite condition depends only on prescribed data.

## Why ties decide the question

* [Cut construction](cuts.md#when-the-cuts-exist). At pivots, the assigned positive endpoint can only delete and the negative endpoint can only insert under the two frozen replies. One endpoint of the requested sign suffices for guard preservation.
* [Rigidity](cuts.md#equality-for-a-sampled-row). On the common good block the number of missing preferred marks across the two parts is at least five quarters of the minority count when both parts have size at least $`N/4`$. A smaller part loses strictly in total. Thus attaining the balanced total forces a balanced coloring and the entire ideal signed table for that draw.
* [Weak tests](cuts.md#weak-comparisons-suffice). A positive circuit compares the actual weighted positive coverage on **each** raw pair to its weak target, then takes their AND. Every low pivot passes. On a good block at an accepting high pivot the negative targets hold as well. Equality of total mass forces equality in every column and in every positive-weight row. This supplies a cut solution. The contradiction when cuts are infeasible has no margin loss.
* [Price and lengths](cuts.md#lengths-and-cost). At obstructed lengths use (5) and the lifted source there. For a seed of length $n$ take $`n+1`$ independent blocks and fix their AND simultaneously on every pivot. Broadcast that one positive decision to all uses. The precise joint bound is (6), with $`O(t^2\log^3(2t))`$ ordinary positive gates per real comparison. For a universal implication it suffices that each interval $`[m,m^c]`$ for all large $m$ and one fixed $c$ contains a tested obstructed length. Take $`m=n^2`$. Unbounded gaps beyond this scale only give the displayed local bound by this proof. Exact positive deletion conversely permits a perfect repeated broadcast at every length.

**Two failure tests.** On four positions with one draw, request positive coverage everywhere except pair $`\{1,3\}`$ and negative coverage everywhere except $`\{1,2\}`$. The numerical total is ten, yet no cut realizes the table. Its two missing pairs would have to be disjoint. The cut with positive side $`\{1,2\}`$ meets every negative target and ties the positive **sum** at five, while missing the required positive entry on $`\{3,4\}`$. Thus the ceiling alone and a single aggregate comparison each lose an essential implication. [laws.py](laws.py) replays both failures.

## Uniform target on powers of two

Write $`T(N)`$ for the minimum number of balanced rows with **freely chosen** positive weights at the target $`p_e^\pm=b_N`$. On powers of two $`N\ge16`$,

```math
N+8\le T(N)\le N+4\log_2 N-6\lt 2(N-1),\qquad
T(N)-N\ge (1-o(1))\log_2\log_2 N .
```

| Question | Finding |
|---|---|
| Can unequal weights beat the two orientations of every nonzero linear form? | [Yes](construction.md). Split into equal and opposite halves using pairwise independent signs from explicit Hadamard arrays of order $`m+4`$ at each dyadic scale $`m\ge4`$. Equation (9) gives the prescribed weights. They attain the exact [minimum for this fixed layout](small.md#exact-minimum-within-one-fixed-recursive-layout). |
| What rules out smaller lists? | [Seven extra positions](small.md) force a divisibility condition contradicted at these lengths. [Integer determinants](growth.md) of two disjoint bases give the growing lower bound. Both apply to arbitrary balanced cuts. |
| Does the list length decide feasibility? | [No](weights.md). Equal probabilities fail throughout the open interval by the reduced denominator. The dispersion test (20) even rejects certain lists realizing every pair separately with the right four masses. For weights of rational dimension $d$, (21) requires $`t\ge T(N)+d-1`$. |
| How robust is the lower bound? | For fixed $`0\lt\alpha\lt1`$, [the support obstruction](robust.md) survives absolute signed errors $`4N^{-4}`$ at $`t\le N+(1-\alpha)\log_2\log_2 N`$ for all large even $N$. [Truncation](mean.md) then makes universal success $`b_N-N^{-6}`$ at polynomial **mean** price and this support cap equivalent to exact deletion on polynomially dense even lengths. |

The last row is a separate stronger transfer at small support. With general prescribed probabilities [a rare perfect atom](mean.md#exact-targets-and-exemptions) can pay for the target at polynomial mean price with no cut solution. A cut obstruction by itself supplies **no superpolynomial lower bound** against redesigned positive circuits.

**Next decision.** Seek a lower bound of order $`\log N`$ on the excess number of cuts, or a smaller construction mixing the scales. The [fixed layout lower bound](small.md#exact-minimum-within-one-fixed-recursive-layout) allows arbitrary weights but requires one order of the raw coordinates. The determinant argument loses precision when adjoining a vector can square the bound in (24). Independently audit the common-block equality and the perturbed Gram argument before promoting either implication. The universal existence or obstruction of cheap laws in the no-cut regime remains the open circuit question.

[Reproduction, source comparisons and scope of verification](checks.md)
