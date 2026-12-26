# What happens with few levels and polynomial positive cuts?

Here a common rank has $`O(N/R)`$ available values, polynomial positive cuts and polynomial positive agreement tests on every allowed projection and level, [as in the parent criterion](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md). Keep the same old witness, experiment, prices and designated sets as in [the construction](counterexample.md).

## Preserve any supplied rank on the actual inputs

Let $`\rho`$ be any such rank, with $L$ available values and agreement price $`s_\rho`$. Use $`\rho`$ in all three boxes of [the positive partition (6)](price.md#an-ordered-partition-by-positive-cuts), with the single, original implementation of $`B'`$. Let $`s_r`$ bound the original agreement price at the designated old levels. We get a common rank $s$ with
```math
2H+3L\ \text{ available values},\qquad
\text{agreement price}\le\max(s_r,s_\rho).
```
It admits the same bounded-error reader on every designated set. Since the entire actual comparison lies in the star box,
```math
s(x)=L+H+h+\rho(x) \qquad (8)
```
on both sides of every reset, under all labellings. Thus **every actual difference is preserved exactly**, before any averaging. This works for the same supplied rank on all allowed source laws, gaps and batch counts with the construction and starting weight fixed.

In fact (8) covers all forward components on their full flag cubes. On the sampled batch path the physical weight is nondecreasing. Each active pair gains $d$ and each step to the next pair in the batch gains one. The endpoint bounds in [(3)](counterexample.md#every-actual-reset-lies-in-the-open-interval) have lower slack at least $`M-q`$ and upper slack at least $`(M-1)(q-1)`$, both greater than $m$ eventually. In a component of [the original lift](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes), varying all active flags changes at most $m$ physical bits and leaves the array inside $`\mathcal A`$. This proves the assertion without conditioning the original laws.

For example, choosing $`\rho=r`$ preserves the old adverse behavior even though the new rank is observable with bounded error. The construction can also preserve **any** improvement found by full redesign. For a fixed family of such experiments the bounded-error requirement therefore puts no additional constraint on attainable actual losses after the stated additive and multiplicative changes of level capacity. This is not an identity of optima at a prescribed exact capacity. If $`L\le\lfloor(K-2H)/3\rfloor`$ then (7) fits even $K$ available values.

## A positive-cut example at bounded source gap

Assume a starting common rank as for the old witness. Take an arbitrary fixed length coefficient $c$ and fixed bound $`d\le D`$ independent of $m$. Let $`T=\lceil cN/(qR)\rceil`$. All actual weights, including all components on full flag cubes, fit an integer interval of length at most
```math
T\big(q(D+1)-1\big)+2m+1=O_{c,D}(N/R).
```
The left endpoint can be taken to be $`C+M(qa+1)-m`$ by the same accounting. Give each weight in this interval its own value, with separate ordered copies of the starting common rank below and above. The cuts of the copies use the corresponding weight guard or escape, as in [the outer rank construction](https://github.com/amcnamara/research-complexity/blob/685857b2dca21f2aaccef4bd97edf01340266f74/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-selection/strip.md#incorporating-the-original-ranks). Agreement on a private weight follows from the fixed-weight test. This gives a common $`\rho`$ with zero reset loss, and (8) supplies its bounded-error version at the same loss. One can instead split each private weight by the local bit $`1-B`$ as in [(4)](counterexample.md#every-actual-reset-lies-in-the-open-interval) for loss $`-1`$ at all resets. The interval argument by itself costs order $N$ when the gap and its bound grow proportionally to $R$.

## The unrestricted implication still needed

For general logarithmic source gaps, a uniformly low-loss common rank at the correct length parameters would imply [logarithmic matching bands](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#how-much-the-common-rank-must-change). Indeed if the selected rank has $`L_s\le C_0 N/R`$ values and price $`s_0`$, (33) on hard laws would imply
```math
(T-1)\mathcal L(s)\ge Tq(1-L_sN^{-2})-(L_s-1),
```
where $`\mathcal L`$ is the signed mean loss and the source drop must be at most $`N^{-2}`$ at price $`3s_0+2`$. Taking $`c\gt4(C_0+1)/\eta`$ and then a sufficiently small logarithmic gap coefficient contradicts $`\mathcal L(s)\le(1-\eta)q`$. The [finite vote argument](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#recovering-positive-separators) then applies. This uses a uniform fixed polynomial degree and a range coefficient fixed before choosing the length coefficient. The bounded-gap example above does not provide those hypotheses for logarithmic gaps.

Conversely, logarithmic bands supply the [weight-only common rank](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#when-the-common-rank-only-uses-weight) with zero loss. Use (8) on that rank to preserve the loss with the requested observations. With the old witness given, a change of fixed constants and polynomial degrees is allowed in these implications. There is no proof here of bands from mere common rank existence. Neither the linear number of levels in (4) nor the unpriced answer cuts in (7) settle that implication.
