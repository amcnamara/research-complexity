# Exact cost of requiring a global part

28 December 2026 · [Realization](../../../../../OBLIGATIONS.md) · Supervisor deduction

Use the [full ordered one-isolate system](https://github.com/amcnamara/research-complexity/blob/353fcdf11b7ac4dfa6b21fe71acac02768bd9cd2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-precision/ratio.md#which-minimum) on a rejected schedule, with exact restrictions and the level of the [scalar review](https://github.com/amcnamara/research-complexity/blob/fecddffdc5c672e9433fd37aef2b75089b5e37f1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-bits/review.md). Let $`Q(x)=4L_x[(B-n/2)^2]`$, and let $\delta$ be its minimum over normalized families. Write $`\beta(x)`$ for the maximum mass of global assignments dominated atom by atom, using [PRIOR's single-name and pair readings](https://github.com/amcnamara/research-complexity/blob/353fcdf11b7ac4dfa6b21fe71acac02768bd9cd2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-precision/sources.md#a-global-fraction-gives-a-decisive-adverse-test).

## Exact dependence on the required mass

Let $d$ be the minimum score over feasible deterministic assignments to those readings. Such assignments exist, for example by taking the isolate and a path on the remaining names with no checked roots. Finiteness gives attainment. Each assignment has integer vote count, and the exact rejection result excludes half. Hence $`d\ge4`$. The definition of $d$ needs only deterministic assignments consistent with the permitted contexts.

For each $`0\le a\le1`$,
```math
 \min_{\beta(x)\ge a}Q(x)=\delta+a(d-\delta).
```
Indeed a maximizing dominated subprobability exists by compactness. Each global atom with positive mass gives an allowed deterministic family. After subtracting the subprobability, the remaining tables are nonnegative with exact restrictions and total mass $`1-\beta(x)`$. Normalizing when this is positive gives
```math
 Q(x)\ge\delta+\beta(x)(d-\delta).
```
For attainment mix a minimizing local family with weight $`1-a`$ and a minimizing deterministic family with weight $a$. The deterministic term certifies domination of at least $a$. When $`d\gt\delta`$, the bound forces the dominated mass of this mixture to be **exactly** $a$. The same construction works under symmetry fixing the isolate by averaging both the tables and their dominated subprobability.

In particular for $`\delta\lt4`$, every optimizer has zero dominated mass and every family within $\epsilon$ of optimum satisfies $`\beta(x)\le\epsilon/(4-\delta)`$. The [sparse rejected example](../tickets/l2-balance-defect/result.md) would put its sufficiently large sizes in this regime if its construction holds at the same multiplier. A positive coefficient in a signed expansion alone gives no dominated part.

## What the scalar review now bounds

By the [reviewed separation](point-and-precision.md#realization-at-polynomial-scalar-precision), $`\delta\ge2^{-n^{40}}`$. For any nonzero nonnegative solution of the full homogeneous restrictions, its empty mass $u$ is positive. If $t$ is its homogeneous score, normalization gives $`t/u\ge\delta`$. Thus
```math
 u/t\le 2^{n^{40}}
```
holds in particular for every nonnegative circuit in [PRIOR's formulation](../tickets/l2-prior-precision/ratio.md#two-equivalent-scales). This also bounds the least multiplier in the cited dual identity. It gives no bound on signed circuit ratios, the other dual coefficients or the time to find a minimizing family. The argument requires the same effective level and exact input constraints. The affine formula above is a supervisor deduction and has no separate CHECK verdict.
