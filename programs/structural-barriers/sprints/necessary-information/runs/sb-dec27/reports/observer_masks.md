# How many different question sets can the observer admit?

**Supervisor candidate for [chain](../../../../../OBLIGATIONS.md).** Fix the exact second length $`b\ge1`$. For a nonempty supplier relation of fractional rectangle weight $w$, let $M$ count the distinct sets of questions allowed by the observer predicate. Put $`h=\lceil\log_2(M+1)\rceil`$. With first length $a$ and pointwise error at most $1/3$, a chain with pointwise error at most $1/3$ has larger message length bounded by

```math
O_b\left(a\log_2(2w)+\sqrt{wh}+(w^2\log_2(2w))^{1/3}\right)
\qquad (1)
```

when $`h\le w`$. In particular, for fixed separate budgets, linear cost as $`w\to\infty`$ requires $`\log_2 M=\Omega(w)`$. Many different observers with the same allowed set count just once. The bound permits arbitrary dependence of the answer on their remaining data.

**Decision.** Thinning the list of allowed sets to polynomial size cannot retain the linear obstruction of the [restriction task](https://github.com/amcnamara/research-complexity/blob/22a74dbec8575523faf3008000edecd18cd23a1a/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-constant/proof.md). A polynomial limit on the *bits naming an input* still allows every subset of $[N]$ when $N=w$. Preserve that distinct test in `sb-short-input`. The NECESSITY investigation also identified the greedy obstacle in the singleton case. Here we allow multiple hits, overlapping tiles, arbitrary answers and several exact profiles.

## Fixed contract and random reduction

Use the [sampled cover argument](https://github.com/amcnamara/research-complexity/blob/189b86e5dfcbbd1bf0571d997693b8305ea1e90b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-cover/proof.md). The finite Boolean task is defined precisely on $`P(x,z)\land Q(y,z)`$. The separate decoders are $`D_1(\alpha(x),y,z)`$ and $`D_2(\beta(x,y),z)`$. Their messages have fixed binary lengths $a,b$. Freeze the exact second code on a tape good everywhere, possible by finiteness. In the chain only the observer sees the supplier message and $y$. The reader sees just the observer report and $z$. Public coins follow the choice of a fixed legal triple. All maps and local work are free. Charge every control and padding bit. There is no other channel.

Draw $`r=\lceil6w\rceil`$ independent rectangles $`L_i\times R_i`$ inside $P$ from an optimal fractional cover, using normalized weights. Finite fair bits suffice by rounding down to at least half of each positive probability and assigning spare mass arbitrarily. Put $`S=\{i:x\in L_i\}`$. For the actual question $z$, except with probability at most $`e^{-3}\lt1/16`$, some $`i\in S`$ satisfies $`z\in R_i`$.

There are $`K=\binom{2^b}{2}`$ unordered pairs of second labels. For each pair define its relevant questions as the set $E$ where $Q(y,z)$ holds and its two public profiles disagree. Form the mask

```math
G=\{i:R_i\cap E\ne\varnothing\}.
```

The aggregate public dictionary over all pairs and observers has at most $KM$ masks. Use $`H=\lceil\log_2(KM+1)\rceil`$ bits for a name including a blank and $`L=\lceil\log_2(r+1)\rceil`$ bits for an index including a blank. A comparison at a question in $E$ chooses the label predicting the majority answer from independent copies of the first code. If the pair contains the actual second label and the question is legal, a correct majority identifies that label.

## Describing the informative part of the supplier mask

Choose integers $`1\le t,B\le r`$. Start with $`U=\varnothing`$. While a dictionary mask satisfies

```math
|G\setminus U|\ge B,\qquad |S\cap G|\lt t,
```

append its name and its entire list $`S\cap G`$, then adjoin $G$ to $U$. Break ties publicly. There are at most $`d=\lfloor r/B\rfloor`$ steps, each costing $H+tL$ bits after padding. The observer can now recover $U$ and $`S\cap U`$ exactly. The supplier also sends its membership bits at $`n=\lceil(2r/t)\ln(16K)\rceil`$ independent public indices, each drawn with probabilities at least $1/(2r)$. Fix the tiles and any of the $K$ actual masks with at least $t$ hits. The chance that every index draw misses its hits is at most $`(1-t/(2r))^n\le1/(16K)`$.

For each pair the observer can now act as follows.

1. If it knows a hit in $`S\cap G`$ from either source, choose one. Compare the labels on one fixed question in the intersection of that tile's right side with $E$. Send that winner for the whole pair.
2. Otherwise if $`|G\setminus U|\ge B`$, send a default winner. On the successful sampling event this case is impossible. The stopping rule forces at least $t$ hits.
3. Otherwise use the following comparison on the residual set $`T=G\setminus U`$, whose size is below $B$. Every true hit for this pair belongs to $T$.

## Decoding overlapping tiles

For each $`i\in T`$ compare on one question in $`R_i\cap E`$. For each distinct pair $`i,j\in T`$ meeting on $E$ compare once on a common question. Choose all questions in public order before the first-code tapes. Retain a tile if all its incident comparisons agree with its own. Send the mask name and, in residual index order, two bits per tile indicating rejection or one of the two labels. Forward the selected dictionary names once so the reader can recover $U$ and identify the residual indices. The reader does not need $y$, $E$ or the supplier's hit list.

Consider two labels with different predictions at the actual question, one of them the true label. Under coverage, some true hit covers this question. In case 3 every comparison incident to this tile is on a legal question, by completeness of the rectangle. When all such majorities succeed, the tile is retained with the right label. Any other retained tile containing the actual question must agree, since the two meet on $E$. The reader uses any retained tile containing the question, with an arbitrary default if none. This last default cannot occur for the pair under consideration. A pair whose labels agree at the actual question eliminates neither label. Each disagreeing pair eliminates its loser. The true label survives and every label predicting the wrong answer loses to it. Return any survivor's bit, defaulting arbitrarily on an empty list.

## Error and lengths

The supplier also sends $l$ independent copies of the first message, with fresh tapes independent of the two samples. Use these same copies for every comparison. Take $l$ to be the least odd integer at least $`18\ln(16K(r+1)^2)`$. Conditional on the tile and index samples, each legal comparison errs with probability at most $`e^{-l/18}`$ by the majority bound. There are at most $`K(r+1)^2`$ comparisons. A union bound over legal comparisons, missed dense masks and failure of coverage gives error at most $3/16$. No accuracy was assumed on illegal comparisons. The fixed lengths, with a mode and winner for each pair, suffice at

```math
p=d(H+tL)+n+la,\qquad q=dH+K(2+H+2B).
\qquad (2)
```

Take $`t=\lceil(r/L)^{1/3}\rceil`$ and $`B=\min(r,\lceil\sqrt{r(H+tL)}\rceil)`$. For fixed $b$ and $`h\le w`$, we have $`H=O_b(h)`$, $`tL=O(r^{1/3}L^{2/3})`$ and $`n=O_b(r^{2/3}L^{1/3})`$. If the cap binds, $d=1$ and $`H+tL=O_b(r)`$, while $`\sqrt{r(H+tL)}`$ is of order at least $r$. This proves (1). The implication for linear cost follows also on any subsequence with $h=o(w)$. The unrestricted sampled-mask bound remains available when $h$ is large.

## Checks and limits

[Small controls](observer_masks.py) use every family of masks on four indices at $B=t=2$. There are 3,892,288 known-hit cases, 870,400 dense cases and 971,712 residual cases among intersecting queries. The overlap test covers 19,584 assignments on all four-tile graphs with arbitrary errors away from true tiles. Blindly allowing an earlier tile without checking shared comparisons gives 7,872 wrong ordered choices. There are 208 four-label trials with arbitrary outcomes away from the true label.

[Lean](ObserverMasks.lean) verifies the shared-comparison implication and the survivor rule. The first uses no axioms. The second uses only `propext`, `Classical.choice` and `Quot.sound`. Sampling, encoding, costs and asymptotic assembly are hand arguments. Independent review, optimal rates and priority remain open. The result assumes the chain order throughout.

```sh
base=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$base/observer_masks.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$base/ObserverMasks.lean"
```
