# Evidence and replay

WIDTH · [Marker](marker.md) · [Upper bound](prefix.md) · [Examples](examples.md)

## Inputs and comparisons

* The baseline is the [independently reviewed fixed winners](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#tests-and-scope) with the original ball extension and the joint root preorder. Its level $`\min(n,C(j+1))`$ is unaffected. The [previous width proof](https://github.com/amcnamara/research-complexity/blob/79497682bdd3452c92151649c11e0cef48aa0798/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-history/projection.md#statement) uses coordinate-indexed letters. Its [named variant](https://github.com/amcnamara/research-complexity/blob/79497682bdd3452c92151649c11e0cef48aa0798/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-history/names.md) adds information about columns. Those upper arguments cannot simply read the same fields in the current experiment.
* For the positive result the critical hand premises are the [weighting](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/setup.md), [phase test](https://github.com/amcnamara/research-complexity/blob/6bf1f2e892ab94ec7f0e7930cf371094b929af79/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/phase.md), [measured references](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/application.md#applying-the-measured-interval) and [word lemma](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/words.md#invariant-on-the-laws). The phase file is unchanged in the revision used for the other three. The earlier application fixes the indexed choices to obtain a deterministic comparison, or uses a [closed short projection](https://github.com/amcnamara/research-complexity/blob/8fad97ec40253013a4147748c2115911e4c5d6fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/counter.md#remaining-test). Here we couple each supported short description to a genuine prefix with the same **common masked tapes** and certify actual exterior reads by the window tests. We use only the elementary second-count condition. The preceding review of the original fixed winners does not independently verify these later arguments.
* [Kari, *A small aperiodic set of Wang tiles*, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) constructs a finite transducer by differences of consecutive floors and the corresponding rational-multiplier carry. [Siefken, v2, Propositions 7 and 8, pp. 8–9](https://arxiv.org/pdf/1410.1572v2#page=8) gives the rotation and the basic construction for Kari–Culik tilings, attributing them to Liousse and Robinson respectively. [Durand, Gamard and Grandjean, v2, Section 3 and Theorem 5](https://arxiv.org/pdf/1312.4126v2#page=6) use alternative patterns with a common boundary to obtain positive entropy for their tileset. Entropy or freedom to change a local pattern supplies no assertion about which **named** cell occupies a given position.
* The [actual finite rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit) has a common four-valued carry alphabet and free boundaries at the cuts. We use that alphabet even when a particular undeformed floor construction would use fewer values. For example an upward shift of the forward map can give a positive carry on doubling. Both possible directions must be checked against the printed rule. Compare CLOCK's [digit-row counts](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/rows.md) and [reversal of multipliers](https://github.com/amcnamara/research-complexity/blob/9efbb1dcaf6de1faef23e1a38c958e54c3e3ecec/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-relative/switch.md). These have counting objectives. The [canonical decoration](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/ruler.md) changes the vertical test. No claim here transfers to that change.
* The parity cancellation already appears in [the sprint control](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#matching-many-moments-on-actual-graph-families). The extra work is achieving bounded dependence for **all** requested named balls of the fixed compiler even as packets move between rows, while an interior slot changes its root and geometric digit according to a large sum. The two laws need not be compatible on the hidden answer. The positive selection argument uses a genuine mixture only for disproving a proposed reconstruction.

I searched the local program, history, literature and formal indices for multiplier and Kari–Culik tilings, hidden positions, consistency and visit schedules. I also checked neighbouring proof files directly. The history vectors were stale and some title searches returned only unrelated uses of coordinates. For the literature comparison I queried citation and reference metadata for [Kari](https://doi.org/10.1016/0012-365X(95)00120-L), the [entropy preprint](https://arxiv.org/abs/1312.4126), [conference](https://doi.org/10.1007/978-3-319-09698-8_15) and [journal](https://doi.org/10.1016/j.tcs.2016.12.013) identifiers, and the [minimal subsystem preprint](https://arxiv.org/abs/1410.1572) and [journal](https://doi.org/10.1017/etds.2015.118) identifiers. The local coverage was S2AG CS v2 of 10 November 2026 with CS citing years from 2020 and abstracts from 2018, arXiv 316 through 25 December and Crossref links to arXiv of July 2026. Kari's record returned 27 citing records and no reference edges. Some journal lookups were missing. I sampled titles and checked the primary constructions linked above. I have not reconciled all versions or established priority.

## Formal coverage

[Marker.lean](Marker.lean) passed Lean 4.19.0 at trust zero, warnings as errors, Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Each of the following reports only `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | Statement proved | Supplied separately |
| --- | --- | --- |
| `pointwise` | If a finite sum has mean one and its residual has zero weighted sum against every summand, the sum is one everywhere of positive weight. | The underlying finite mixture, transcript expansion and the conditional unit identities on each term. |
| `anchored` | On one graph, normalization at every column and compatibility of every pair of consecutive positive terms force all proposed names to follow the anchored walk. | A common index set by padding with zeros. Take the actual horizontal successor, all positive terms on that graph and the first-root condition. |
| `carries` | For two real inputs and their integer floors, the doubling and division errors with the stated signs and magnitude at most one half imply the required integer carry bounds. | The construction of the two inverse coordinates, derivative bounds and signs of their changes. |

These statements do not formalize the graph encoding, the local dependency trees, the application of the mixture to actual roots, the time or word arguments, or the physical examples. The conclusions about those parts are owner hand proofs.

## Finite checks

[controls.py](controls.py) uses integer interpolation and rational slopes. It uses the large block lengths in the proofs, samples individual rows and columns, and enumerates all switch assignments for each of three small cubes. Probes include boundaries, transferred and central names, both sides of a vertical move, intermediate amplitudes and the target. Consecutive floor differences, carry ranges, vertical equations, inverse naming, all four neighbours, slot residues, dependence by single-bit changes, parity frequencies, opposite target answers and conditional mean shifts are checked.

| Switches | Period | Times sampled | Cell and switch cases | Largest observed dependence |
| --- | --- | --- | --- | --- |
| 4 | 1 | 63 | 45,360 | 2 |
| 3 | 8 | 49 | 20,384 | 2 |
| 3 | 9 | 48 | 19,968 | 2 |

All four carries occurred at each period. The observed dependence is for the tested cell functions. A radius ball has the larger bound in [the proof](stretch.md#why-this-sum-is-hidden-on-the-whole-square). The central packet test includes all but one revealing switch on top of that packet's observation. These probes do not enumerate a full square, its compiled graph or all its laws.

For doubling stages one through fourteen the script produces explicit head traces up to the stationary final move. It adds time edges and independent next-visit edges from the positions, checks the index alternatives and intersection of the proposed intervals, then sweeps the endpoints. There were 197,030 ticks and 344,750 distinct edges summed over traces. The largest bag was 1,667. The script checks the schedule cover and does not implement the universal table or test feasibility of any law system.

## Replay

From the repository root with the pinned Lean toolchain and the indicated Mathlib checkout run

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-hidden
python3 -B "$here/controls.py"
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$here/Marker.lean"
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
