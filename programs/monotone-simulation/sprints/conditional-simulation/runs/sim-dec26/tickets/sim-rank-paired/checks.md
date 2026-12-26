# Evidence for the paired comparisons

The results are hand arguments with the following partial checks. No independent verdict is claimed.

## Lean coverage

Lean 4.19.0 checked the three files with trust zero. The nine `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The final induction uses just `propext` and `Quot.sound`.

* [Partners.lean](Partners.lean) checks `preserve`, the OR extension and deletion-order implication for one pair function given a comparison with a fresh edge. The lemma `expose` checks the product bound after averaging a joint event over independent intersections. The event may depend on the entire tuple of intersections. The upper bounds multiplied to estimate it must each depend on one intersection. The needed conditional laws and estimates (5) and (16) are established by hand in [partners](partners.md) and [combined](combined.md).
* [Payment.lean](Payment.lean) checks the coefficient adjustment and whole-basis domination in `adjust` and `dominates`. The coordinate calculation `bracket` uses the old target bounds and exact balance of the new integral and pending terms to prove both inequalities and the new invariant. The finite sum in `simultaneous` checks the payment for one score under the target inequalities and order of the gaps. The determinant argument, existence of disjoint bases, fractional reduction, graph choices and applicability at every advance in [vectors](vectors.md) and [weighted](weighted.md) remain hand proofs.
* [Schedule.lean](Schedule.lean) checks `roles` for every $`v\ge4096`$. This includes the corrected equality $`s+3H+B=v`$, the two-sided bank size bounds, the prefix bounds, $`2048a^2\ge Bv`$ and $`n\le64H^2`$ for [the mixed proof](combined.md#an-outside-matching-with-a-common-degree). The lemma `block` checks synchronized degree equality, the weight difference to the next block and sufficient space for the steps given a positive batch size and the two endpoint budgets. The lemma `obstruction` checks the rank induction for arbitrary retention flags. It takes an initial state and an admissible fill as hypotheses. A retained equality must supply a yes name, heavier no, preserved lower cut, same-rank name implication and admissible successor dominating the no in rank. The graph moves supplying these facts remain hand proofs.

The probability estimates, transfer to actual leaf domains, comparison and receiver prices, and adverse comparisons on the planted promises have no end-to-end formal verification here.

## Finite controls

Python 3.14.0 with assertions enabled gave these results.

* [partners.py](partners.py) enumerated 12,060 row configurations on eight vertices. Within 4,584 outside-partner and 225 core-partner conditional classes, all placements of the prescribed core counts in the two cells had equal mass. For three batches with overlapping sets of nominees it enumerated 3,375 choices in 32 intersection classes. The remaining choices formed the conditional product even when the tested positions depended on all intersections. There were 1,000 joint misses, probability $`8/27`$.
* [vectors.py](vectors.py) ran 125 exact rational paths in two coordinates, including collinear, changing-rank and zero tails. It used 3,323 two-dimensional, 2,077 one-dimensional and 975 empty bases. It checked 6,366 dependence moves, 750 targets, 625 advances and 2,800 temporary deletions.
* [plants.py](plants.py) ran [the ordinary blocks](degree.md#advancing-two-alternating-groups) at $`v=384,385`$, with $`b=2,g=6,t=2`$. The two labelled direct gaps are those of a weight times the sum of an edge indicator and the indicator of the edge with both degrees above a lower cutoff, saturating at twice the weight when both meet the higher cutoff. All 96 deletions retained degree domination and sufficient direct payments, including 104 positive direct losses. The old high-degree count accepted every deleted graph. The [common-neighbor comparison](escape.md) distinguished every tested deletion. On noisy graphs at $`v=512,513`$ the largest common-neighbor counts for pairs meeting the outside were 225 and 228, below 254 and 255. It also checked 23 balanced four-partite false positives and 23 isolated-clique false negatives at a shifted threshold.
* [combined.py](combined.py) tested $`v=5120,5121`$, $`H=512`$, $`B=1536`$, $`m=16`$, $`b=2`$, $`t=12`$ with six blocks each. The two sparse lists use common-neighbor counts with a core hub and bank partners. The two dense direct scores use labelled weights and saturation cutoffs. Checking only the sparse lists at the smaller order first left a direct loss of 249 versus a largest gain of 246 in block two, step eight, numbered from zero. This defeats the particular payment rule. With a direct gap limit of 200 at the proposed deletion, all 144 steps succeeded, including 215 positive losses and 147,168 sparse value comparisons. Initial bank minimum degrees were 559 and 562. Maximum residual outsider codegrees were 357 and 361, below 510. The checks cover the exact initial and intermediate weights and the completions in (15).

**Correction.** The first run of the mixed weight check exposed an inconsistent vertex count in `58a69e9d4`. The [corrected proof at `42c23ef09`](https://github.com/amcnamara/research-complexity/blob/42c23ef09e55d30f115151fb014e1d084c22e6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/combined.md) subtracts both outside sets and uses $`H=\lfloor v/10\rfloor`$. The Lean role check and final fixtures use this revision.

The finite tests use reduced parameters and chosen orders. Gap comparisons and componentwise growth suffice for the indicated scores. The experiments do not test concentration at the asymptotic constants, simultaneous success over a polynomial pool or the existence of a global rank. The full weighted graph and its spread-helper variant were analyzed by hand.

## Replay from the repository root

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired
python3 --version
python3 -B "$d/vectors.py"
python3 -B "$d/partners.py"
python3 -B "$d/plants.py"
python3 -B "$d/combined.py"
for proofName in Payment Partners Schedule
do
  sourceFile="$PWD/$d/$proofName.lean"
  (cd ../math && test "$(git -C .lake/packages/mathlib rev-parse --verify HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && ~/.elan/bin/lake env lean --version && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
