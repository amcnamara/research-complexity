# How many layers can one global order serve after recounting?

**Claim.** Recounting ranks on different windows evades [the global impossibility](cylinder.md#full-validity-already-fails-for-one-layer). The number of **global** runs still limits how often such new end tests can help. In particular, for one globally exact signed source at one NOT order, suppose first cuts after recounting cover exterior no words on $h$ central layers. Different windows and polynomial lists of graph or ignored permutations may be used at every layer. If the global list has $M$ runs, there is a single positive answer (5) at width at least $`\lceil h/M\rceil`$ for the cost of one layer's list. The same assertion holds separately for last cuts.

## Fixed and variable choices

Use the [opposed exterior cube (3)](cylinder.md#a-full-graph-cube-outside-the-cones) simultaneously across the layers. For the stated polynomial lists of branch bounds we may take their union before choosing the pair. At each tested total weight include **all** graph and ignored words on this cube. Both labels occur. A change of the selected layer may change the promise, the tests used and the permutations. The claim concerns ranks of actual restrictions of fixed ordered lists. In each used image, count on a sublist containing the images of the whole required layer on (3). Every such image must have the right label. Extra keys in the sublist are unrestricted.

More generally allow finitely many fixed ordered sources with fixed positive label-preserving placements on this cube. Count different placements separately except that they may share one index if their sets of attained ranks on each label and layer coincide. This includes arbitrary graph vertex and ignored-coordinate permutations before a fixed placement, since they preserve each **entire** cylinder layer and both labels. These permutations need not preserve the individual placement pins of the original cones. Charge all circuits and substitutions actually used at a layer as in (2), even if many images share one index. New wiring depending on the layer without such a common set of ranks needs another index. New NOT orders count separately too.

Write $`M_i`$ for the full run count at index $i$ before restriction, using the same underlying rank numbering within a shared index. Put

```math
R=1+\sum_i (M_i-1).
```

At total price $S$ per selected layer, if $h$ distinct central weights are covered in one direction, with $`h\gt0`$, then [the indexed native circuit (5)](lift.md) exists at

```math
g\ge\lceil h/R\rceil,\qquad\text{price at most } S. \qquad (16)
```

With either direction allowed separately at each weight, replace $R$ by $`2R`$. This includes a decoder observing just the endpoint bits and the weight by the [joint decoder test](cylinder.md#distance-to-the-validity-boundary). It does not include new per-layer validity guards changing the ordering of scores. The hypothesis on the counted rows makes test (1) valid wherever it is used.

## Two monotone sequences per order

At weight $w$ let $`a_i(w)`$ be the minimum **global** rank of a yes image on (3), and $`b_i(w)`$ the maximum global rank of a no image. Both are nondecreasing in $w$. Delete ignored ones from a minimizing yes at the later layer or add them to a maximizing no at the earlier layer. Every graph can reach both weights on (3), the fixed preprocessing is positive, and global rank is increasing. Invariance of the rank sets lets us use the same representative placement for this comparison throughout.

Suppose a no has recounted rank zero in image $i$. In that sublist it precedes every yes, since an earlier yes would force a fall. Global scores preserve order, so its global rank is at most $`a_i(w)`$. Replace that first test by the **global** odd cut at threshold $`2a_i(w)+1`$. It rejects this no and accepts every yes on the layer. The same replacement works for every no covered by the same test. Dually a recounted maximum-rank yes follows every no, so use $`2b_i(w)+1`$ for the last test. These replacements on the required inputs are sufficient. The new thresholds need not be the globally first or last cut.

Now group first-covered layers by $`\sum_i a_i(w)`$. There are at most $R$ values and equality forces the same whole vector by monotonicity. At the **last** weight in any group take the AND of the corresponding replacement cuts, with just the images used at that last weight. Every yes at the **first** weight of the group passes each cut by equality of the minima. Every no at the last is rejected by coverage. By (4), this single AND answers the whole intervening strip on (3), including omitted weights. For last-covered layers use $`\sum_i b_i(w)`$ and the OR from the **first** weight. One group has at least $`\lceil h/R\rceil`$ distinct integer weights, proving (16). If using either direction, take the larger class. Neither the number of recountings nor the number of possible choices among permutations enters $R$.

In contrast, if a new positive substitution is paid for and allowed to encode each layer answer, [one edge suffices](prescribed.md#what-general-positive-substitution-can-do) for a saturated source. Rank sets may then differ by substitution, and the proof cannot count just the original order.

## A converse with one global source

Given (5) at width $g$ and cost $S$, take intervals of at most $g$ consecutive weights from zero through $n$. Split at the two boundaries of the middle third. This gives
```math
K'\le\lceil(n+1)/g\rceil+2.
```
Use [the lifted positive answers](lift.md#one-shifted-prefix-per-piece) and either of two schedules.

* Allocate one address per interval. Inside it both cuts after recounting are exact.
* Allocate two addresses per interval. On each central interval use [the full-window redesign](redesign.md#when-the-full-window-answer-is-given) with two ranks, both labels retained at both addresses on every mixed singleton. The **same** identity and permutation work throughout the middle third. The four-sets, data sets and code are fixed before choosing the interval. Use only the first address in noncentral intervals.

For completeness, write $`p=1`$ or $2$ for the allocation and $i$ for the zero-based interval index. If the local address is $c$, use the global address $`p\,i+c`$. For a threshold $`2p\,i+t`$, $`0\le t\lt2p`$, OR the test of being above interval $i$ with the local score threshold at $t$ AND the test of reaching that interval. The two boundary tests are positive. Lower intervals have smaller scores even at their largest address. At $`t=0`$ the local test is constant one. All local comparisons in the second schedule come directly from (13). One global binary readout gives a globally exact signed source with

```math
M\le pK',\qquad q=\lceil\log_2(pK')\rceil,\qquad
O\!\left(K'(b_*(S+n\log^2(n+2))+n^2)\right)
\text{ gates}. \qquad (17)
```

Indeed one address can have at most two keys in answer order. Recounting on each central interval discards all other addresses and retains the stated local ranks, even if some global addresses collapse to the same fall count. Thus one global circuit with true window recounting attains coverage in both directions.

## Implications and limits

For one fixed order, with fixed graph and ignored permutation access as above, sublinear actual runs and coverage of a positive fraction of central weights force a growing band at a single polynomial degree. This holds also for $`q\le\lceil\log_2 n\rceil-\omega(1)`$ since $`M\le2^q`$. Conversely (17) gives that budget with full central coverage from a growing (5), including the two-address variant. The assumption of a successful rank cover is essential to (16). [Prescribed failure](prescribed.md) explains why saturation alone supplies no such inference.

Under the separate [sparse matching cap (9)](lift.md#scope-and-scale), (16) requires $`R=\Omega_E(h/\log n)`$ at layer price $`n^E`$. For $`h=\Omega(n)`$ and a single order this forces at least $`\log_2 n-\log_2\log_2 n-O_E(1)`$ NOTs in that class. The count makes no claim for an ordinary exact signed source without the coverage property. No ordinary upper bound is assumed in the count itself.

## Checks

[Reuse.lean](Reuse.lean) verifies the two rank comparisons, endpoint inequalities, equality of ordered vectors with equal sums, the sum bound and block separation. Lean 4.19.0 at trust zero uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. [reuse.py](reuse.py) checked 162,456 choices of labels, observed keys and extra retained keys, and 388,962 cases of monotone ranks on four tracks, including 649,504 layer successes using a nontrivial permutation. The asymptotic and circuit claims use the hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Reuse.lean")
python3 -B "$dir/reuse.py"
node graph/github_math.cjs "$dir/reuse.md"
```
