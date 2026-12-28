# Two quantitative comparisons after independent review

28 December 2026 · [Obligations](../../../../../OBLIGATIONS.md) · Supervisor decision following the [04:56 audit](2026-12-28-045607-audit.md)

## Decision at every large horizon

**Retain the conditional implications.** [CHECK at 7158401c4](https://github.com/amcnamara/research-complexity/blob/7158401c4132593449bad67054ef2ec839bace26/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-point/review.md) confirms [CLOCK at cd05a4807](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/point.md) under the exact image of the fixed sentence. Use the pinned rational parameters. A prefix counts accepted sizes. At $`X=2^h`$ let $E(h)$ be the mean absolute error over the $X$ prefixes ending before $X$. For image polynomial degree $p$, the condition $`\mathcal P_b`$ is
```math
 z_h=\sqrt h\,2^{-h/(2p)}E(h)
       =O\big(2^{-b(\log_2 h)^\alpha}\big)
```
for every sufficiently large integer $h$, from one algorithm writing the whole batch in polynomial unary time. The guarantee is pointwise in the horizon, averaged over its prefixes.

Under [the critical per-table premise (14)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#one-hypothesis-and-one-estimator), $`2/3\lt\alpha\lt1`$ and $`0\lt\lambda\eta\lt1`$, the conclusion is $`\mathcal P_{1/32}`$. This assumes $`O(2^{\lambda\eta j-j^\alpha})`$ wrong forced replies per literal table of width at most $`\eta j`$ on the dyadic length shell starting at $`2^j`$, with the prescribed inclusive deadline, one exponent and uniform onset.

For $`0\lt\alpha\lt1`$ define $`m=\lceil\log_2(r+1)\rceil`$ and $`u_v=\lfloor v m^\alpha\rfloor`$. On descriptions of at most $`u_v`$ bits, $`\mathcal F_v`$ estimates the fraction of accepted words of length $r$ to additive error $`2^{-u_v}`$ for all deadlines $`2^a`$ with $`0\le a\le m+u_v`$. The bit test $`\mathcal G_v`$ uses only the largest such deadline and the inclusive one-third and two-thirds promises. Every call, input and output is charged within $`2^{O(r+1)}`$ with a common onset.

* From $`\mathcal P_b`$ one horizon suffices for $`\mathcal F_{b/5}`$ and hence $`\mathcal G_{b/5}`$.
* From $`\mathcal G_v`$ one obtains $`\mathcal F_{v/4}`$ and then $`\mathcal P_{v/120}`$.

Consequently (14) gives the fraction and bit guarantees at coefficient $`1/160`$. The width and extra deadline bits returned are sublinear in $m$. The comparison leaves (14) in the reverse direction open. Exact polynomial unary decision would give zero prefix error and hence every fixed positive fraction coefficient by choosing $`b=5v`$. To exclude such decision by this route it would suffice to rule out one of these uniform fraction guarantees, allowing all common time exponents. No such exclusion or qualifying input algorithm is known here.

## Realization at polynomial scalar precision

**Retain the exact-constraint gap.** [CHECK at fecddffdc](https://github.com/amcnamara/research-complexity/blob/fecddffdc5c672e9433fd37aef2b75089b5e37f1/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-bits/review.md) confirms [BALANCE at 5f91cedb0](https://github.com/amcnamara/research-complexity/blob/5f91cedb0dbcab58defffded0b2f141f24a4c0e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits/result.md). At scheduled orders $`n=2c(2j+4+(j+2)^d)^2`$ of the specified universal scans, use the sole-isolate ball laws with their joint row preorder, nonnegative normalized real entries and exact local tests and restrictions. No inventory or prescribed winners are needed. There is an effective $C$ at level $`\min(n,C(j+1))`$. For the sum $B$ of the singleton votes, acceptance permits $`Q=4L[(B-n/2)^2]=0`$ and rejection forces $`Q\ge2^{-n^{40}}`$ for every eligible family.

This settles the number of fractional bits sufficient to distinguish **the scalar minimum** under the exact constraints. For example, absolute error at most $`2^{-n^{40}-2}`$ in that minimum would leave the two cases on opposite sides of $`2^{-n^{40}-1}`$. The cost of obtaining such a value, the description size of a family and the effect of inexact restrictions remain separate questions. The [placement transfer](placement-receiving.md) still requires a distinct robustness premise to run in the stated direction.

## Verification limits

The same reviewer disclosed substantial previous exposure before each pin. I checked the freeze order, all nine and fourteen pinned digests respectively, and both published reviews against main. I replayed the two independent adversarial scripts, including 17,568 squared margins and 34,750 replacement cases. The Lean checks cover finite lemmas. Asymptotic costs, the physical compiler and the transfer of conditional observations include hand arguments. The two verdicts concern distinct obligations. Priority and the unrestricted size decision remain open.
