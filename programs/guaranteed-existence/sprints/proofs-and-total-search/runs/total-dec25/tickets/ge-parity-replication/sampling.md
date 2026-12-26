# Sampling a common restriction

This is an independent count for the hypothesis in (14) of `ge-primal-degree/transfer.md` at `9318f471a171c8acfdc23f81676d5007264b76a6`. It also applies to any smaller terminal size used in the dual argument. The [Lean proof](Placement.lean) uses one uniform permutation for the whole experiment.

## Event to be bounded

Place each of $N$ labels in a different position using a uniform permutation $`\sigma`$. Keep the first $s$ positions free. Each of these leaders beats each remaining label, and earlier positions beat later ones in the tail. Write $`p=s/N`$.

Consider any fixed consistent conjunction, including extra comparisons from a star multiplier. Choose a maximal matching of size $q$ among its fixed pairs. Its endpoint set $P$ covers every fixed pair, since an uncovered one could be added. For a given $`S\subseteq P`$ of size $h$, let $`U(S)`$ contain all labels outside $P$ required to beat some member of $S$, and put $`u=|U(S)|`$. These labels are determined before the draw.

Let $E$ be the event that exactly $S$ of the endpoints become leaders and that the conjunction survives as a nonzero function of the free edges. Then

* All $`h+u`$ labels of $`R=S\cup U(S)`$ must occupy leading positions. An outsider cannot beat a leader.
* List the $d$ matched pairs disjoint from $S$, directed as required. Both endpoints of every such pair are in the tail on $E$. Each must be ranked in its prescribed direction. These pairs are mutually disjoint, avoid $R$, and $`d\ge q-h`$.

After these implications, relax the event to just the compulsory positions and the $d$ rank comparisons. In the larger event the pair endpoints can occupy any positions. This relaxation avoids any need to condition a uniform sampling law on survival.

## Counting by swaps

Let $`H(R)`$ count permutations placing all labels in $R$ among the leaders. For $`a\notin R`$, the count $`H(R\cup\{a\})`$ is the same for every fresh label by a transposition. It is at most $`H(R\cup\{b\})`$ for every $`b\in R`$ as well, by inclusion. Sum over all $b$. Each successful permutation contributes exactly $s$ times, giving

```math
N H(R\cup\{a\})\le s H(R),\qquad H(R)\le N!\,p^{|R|}.
```

Swap the endpoints of the first prescribed pair in the permutation. This preserves the compulsory positions and every other required rank comparison. It exchanges the two possible directions bijectively. Iterating yields exactly $`2^{-d}H(R)`$ permutations for the relaxed event. Therefore

```math
\Pr(E)\le p^{h+u}2^{-d}\le p^{h+u}2^{h-q}.
```

If each surviving column costs at most $`B^h 2^u`$ and $`B\ge1`$, $`64Bp\le1`$, the total expected charge over all endpoint sets is at most

```math
2^{-q}\sum_{S\subseteq P}(2Bp)^{|S|}(2p)^{|U(S)|}
\le 2^{-q}(1+2Bp)^{2q}
\le (1089/2048)^q.
```

For $`1\le r\le N-2`$ take $`0\to1\to2\to0`$ and require every label from three through $`r+1`$ to beat zero. The single pair $`\{0,1\}`$ is a maximal matching. With both endpoints leading, all $r$ remaining specified labels are compulsory. Survival here requires all $`r+2`$ specified labels in the leading positions, which is also sufficient. Merely bounding the probability of the two endpoints gives no compensation for the factor $`2^r`$ in the estimate.

## Formal boundary

`TournamentPlacement.inclusion` proves the bound on compulsory placements. `orientations` proves the exact factor for any list satisfying `separate`, using an arbitrary injective ranking of the positions. `joint` proves the bound on a subevent after multiplication by $`2^d N!`$ when expressed as a probability. It works with sums of indicators, so no division or positive event probability is required. In the file `T` is the set of designated positions and `S` is the entire compulsory set $R$. The event implication, extraction of pairs from a maximal matching, the count $`d\ge q-h`$ and application to the column price are hand arguments. The source file `Charge.lean` starts from class bounds and checks the later sum.

The checks use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All three `#print axioms` reports list `propext`, `Classical.choice` and `Quot.sound`. From the repository root with the sibling Mathlib checkout, run

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-replication
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Placement.lean")
```
