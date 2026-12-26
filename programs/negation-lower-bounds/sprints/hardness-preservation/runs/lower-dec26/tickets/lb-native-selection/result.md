# What selecting a low-loss rank requires on the actual resets

**NATIVE · candidate for [native](../../../../../../OBLIGATIONS.md).** From any valid common rank I construct another valid one for which **no function of all its relabelled values** can be a valid low-loss selection. Even inspecting the induced graph on a linear number of adaptively chosen vertex names after reading these values does not suffice. This rules out a class of normalizations. Whether the mere existence of valid ranks yields a low-loss rank by unrestricted redesign remains open.

## Statement on the actual experiment

Use native HALF-CLIQUE on $`N=\binom V2`$ edges, $`R=\log_2 N`$, $`K=\lfloor N/R\rfloor`$. A [common rank](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md) has $`O(K)`$ available integer values starting at zero. Its cuts have polynomial positive circuits. On **each** allowed full-cube subcubic matching projection and **each** value there is a separate polynomial positive circuit for the answer. Prices count binary AND and OR gates. Wires, constants, fan-out and sharing are free. Depth is unrestricted. All polynomial bounds use fixed degrees. The total number of projections need not be polynomial.

Fix a legal [batched family (32)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#many-forward-pairs-between-control-changes) with [the encoding choices used here](mask.md), any fixed integer $`p\gt4`$ and sufficiently large $m$. The host has $m$ essential flags. There are $`q=m^{p-4}`$ forward pairs in each batch, $`V=2048m^p`$ and $`T=\lceil cN/(qR)\rceil`$ batches. Fix the source yes weight $a$. Use any yes and no laws at $`a,a+d`$ with $`d\ge0`$ in the construction's capacity. This includes $`d\le c'\log_2 m`$ for any fixed $`c\gt0`$ and sufficiently small fixed $`c'\gt0`$. No hardness of these laws is assumed.

Write $`X_i`$ for terminal no and $`Y_{i+1}`$ for next initial yes in the original coupling of [(33)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#how-much-the-common-rank-must-change). Use a bar for the uniform mean over vertex permutations. The target is
```math
\mathcal L(s)=\frac1{T-1}\sum_{i=1}^{T-1}
\mathbb E\big[\bar s(X_i)-\bar s(Y_{i+1})\big]
\le (1-\eta)q,\qquad 0\lt\eta\lt1 .
```

Given any starting witness with $L$ available values, the [constructed witness](split.md) has at most $`2L+K`$, independently of $c$. It can have exactly $K$ occupied values if $`L\le\lfloor K/4\rfloor`$. The smaller starting capacity follows from eventual existence at all orders by [changing scale](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/scale.md#changing-scale-once) and [the finite converse](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#from-absence-of-a-list-to-one-rank), allowing a fixed change in price degree. The construction uses no such scaling for the $`O(K)`$ bound. The witness depends on the host, encoding and $a$. Its definition uses neither $d$, $T$ nor the selected rank's price.

For any fixed $`A\ge1`$, let $s$ be a proposed valid selection with level tests of price at most $`N^A`$. If $s$ can be obtained by reading the entire old vector $`(r(\sigma x))_{\sigma\in S_V}`$ and then inspecting up to $`\lfloor V/16384000\rfloor`$ vertex names adaptively, the [inspection theorem (12)](probes.md) gives on **each coupled graph pair**
```math
\bar s(X_i)-\bar s(Y_{i+1})=\Omega_A(N/R^2).
```
This exceeds $q$ by an unbounded factor. Even if the rule is otherwise arbitrary, reaching the target requires exceeding this inspection budget on $`\Omega_A(N/R^2)`$ different old values, with the old vector promised constant in each case. Without the extra inspections the sign and lower bound hold for every pair of labellings separately. The same comparisons allow an additive increasing weight term of range $`o(N/R^2)`$.

The sharper rate uses the external exponential monotone lower bound on degree-three matching. The [complete-board reduction](selection.md#a-sequence-of-weights-that-cannot-be-made-constant) gives $`\Omega(N/R^9)`$ from the 2025 matching preprint alone. Even the classical superpolynomial bound suffices to exceed $q$. See [sources, verification and limits](verification.md).

## Why the loss survives selection

1. [The mask](mask.md) reads the high-bit count on the programmed positions by two positive reports of fixed weight. It works under every relabelling across the entire array cube. One cut drops at every actual reset.
2. [The occupied interval](strip.md) uses a separate matching projection with both signs on every intervening level at every reset weight. [The selection construction](selection.md) also places a sequence of matching projections between two values reached by monotone comparisons to the original endpoints. Too long a constant interval in a new score would give a positive test for a whole hard matching cube.
3. [Spreading the two comparisons](split.md) forces many distinct old scores to be split. [The adaptive test](probes.md) realizes two inspection histories simultaneously in spare vertices of one projection. Its two corners force strict increase. The counting game transfers the one transcript mean needed at a real boundary. All comparison graphs lie in the full native cube. The experiments themselves are unchanged.
4. [The comparisons](comparison.md) test optimal interval coarsening, weight correction, the supervisor's separate reset and degree calculations, the earlier rank lift, SYNTH's occupied layer and the two-orbit support condition. In particular, invariant outputs on the two orbits can separate them even when their individual supports are empty. The exposed intermediate functions then cannot all satisfy the transfer condition.

## Decision left open

The existence question still bears the full strength of logarithmic matching bands. For a valid selected rank with $`L_s\le C_0 N/R`$ and price $`s_0`$, [the forward inequality (33)](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/game.md#how-much-the-common-rank-must-change) would force
```math
(T-1)\mathcal L(s)\ge Tq(1-L_s N^{-2})-(L_s-1)
```
for source laws of directed gap at most $`N^{-2}`$ at price $`3s_0+2`$. Take $`c\gt4(C_0+1)/\eta`$ and $`c'`$ small enough for capacity. The target would exclude these laws uniformly. [The finite vote argument](https://github.com/amcnamara/research-complexity/blob/2122ce227e275ee5dab013b1817a2fdf25ddee52/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md#recovering-positive-separators) then gives logarithmic matching bands. Conversely bands supply a [weight-only rank](https://github.com/amcnamara/research-complexity/blob/478c3d5ee8d0e05442a831ea15dab8788ecb16a0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md#when-the-common-rank-only-uses-weight) with zero loss. The obstruction above requires evaluating the new score from specified information about the input. It says nothing against a different rank with unrestricted access to the graph. No native negation lower budget or K3 bound changes.
