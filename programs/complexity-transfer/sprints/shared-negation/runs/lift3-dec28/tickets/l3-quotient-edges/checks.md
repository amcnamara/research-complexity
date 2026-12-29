# Verification and attribution

**WINDOW · circuit · candidate.** Replay from the checkout root. The local checks here used Lean 4.19.0 and the sibling Mathlib package at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-quotient-edges
for f in "$d/"*.py
do
  python3 -B "$f" || exit 1
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for f in "$d/"*.lean
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$f") || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## What is checked

* [Bin.lean](Bin.lean) checks the gain for large and small partners, the artificial-link comparison, the outside count guard and losing enough roots for the final comparison.
* [Orientation.lean](Orientation.lean) checks the orientation agreement from persistence of one-outputs, translation under a flip, the charge to a monotone transcript along a chain and the arithmetic of the centroid estimate.
* [Cover.lean](Cover.lean) checks the two density inequalities for the family, the inconsistent three-color constraints with binary choices, persistence on a pair and the conversion from the error allowance to a linear count.

The 14 lemmas all print their axioms. `orientation`, `flip`, `sixCycle` and `pairForcesOpposite` print `propext`. The lemmas `gain`, `smallGain`, `projected`, `sparseUnion`, `forced` and `errors` also print `Quot.sound`. The remaining four additionally print `Classical.choice`. The graph constructions, equivalence with feasibility, product entropy calculation, expansion and cycle selection, probability argument, installations and gate bounds are hand proofs. No end-to-end formalization or independent review is claimed.

* [directions.py](directions.py) checks 18,417 artificial joins in the partitions of seven points. For all matched affine systems on a triangle with widths two, two and one it compares agreement and odd classes in 4,125 feasible and 324 infeasible cases of relative codimension at most one. It separates 1,224 other systems. An initial test with only one width-two block could not exercise this exclusion since matched projections at a two-edge site force codimension at most the smaller width. The enlarged test includes 142,336 outside-count comparisons. A five-cycle test checks 512 evaluations using the universal first cover followed by the existential second cover, with one missing and one disagreeing origin. It uses all covers of single edges at this size.
* [cycles.py](cycles.py) checks all 4,094 nonconstant binary masks of the state graph, the color action and 5,184 directed extension steps for a particular input-dependent orientation on a three-socket cycle. It finds 864 raw orbits and 3,744 strict readout drops. It compares 13,824 actual projected affine relations to the sole boundary equation, including even and odd sums and the fourth binary point of a three-label hull. It checks the image of the cycle space under contraction for all 203 partitions of the triangular prism.
* [switches.py](switches.py) counts drops in each of the 64 completely oriented six-state tests. Twelve have one drop, forty have three, twelve have five. It checks local port inclusions on the synchronized moves. On a triangle of four-socket owners it checks the eight adjacent arc configurations, matched projections, unique relative witness support and twelve simultaneous releases. These are finite structural checks only.

## Nearby work

The [mixed calculation](https://github.com/amcnamara/research-complexity/blob/642400602e5a2a795358e39a32d0083dcc0ced0f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess/result.md) counts excess in an ambient space and gives the pinned countertest. The [earlier component calculation](https://github.com/amcnamara/research-complexity/blob/642400602e5a2a795358e39a32d0083dcc0ced0f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess/roots.md) uses positive guarded counts replicated along a witness, following the [comparison of two sums](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap). Here the increasing count measures size beyond a threshold, and the gains of artificial joins provide separation without recovering a representative of every class. The single outside count pays for all tested scales. The [ambient count](https://github.com/amcnamara/research-complexity/blob/19bde25d69ca3e17ee773ff0bf6461c13b6c589d/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes/deficit.md) supplies the last calculation after contraction. The [supported-sign receiver](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/receiver.md) uses a single separation family and a different exceptional set. Here every pair of covers must have small union components. This allows missing choices on positives and conflicting choices on negatives to be charged separately.

The [original separation method of Cai, Chan and Chan, Section 2](https://www.cse.cuhk.edu.hk/~lcai/papers/rndspr.pdf#page=4) isolates prescribed sites by a neighborhood coloring. The [entropy inequalities in Madiman and Tetali, Lemma IV](https://arxiv.org/pdf/0901.0044#page=4) give the chain rule and reduction under conditioning used for the product estimate. The [irregular Moore bound](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf#page=1) and [the walk proof by Babu and Radhakrishnan, Section 3.3](https://arxiv.org/pdf/1011.1058#page=3) give the short-cycle estimate. The new deductions being tested concern simultaneous choices of signs under inclusions, their change under even flips, and what a single decision can discard. These sources are methodological precedents. No priority claim is made.

The shared history and program indices were searched by operation including affine projections, common domains, slopes, monotone graph components and cycle-space entropy. The local history shard reported staleness. The academic searches included monotone matching, random separation, product entropy and influence, tensorization, joint information inequalities and irregular Moore bounds. The indexed snapshot reported S2AG CS through 10 November 2026 with restricted fields, citing papers from 2020 and abstracts from 2018, Crossref to arXiv July 2026 and arXiv metadata through 25 December 2026. Checked citation neighborhoods of the separation paper, the joint entropy paper under its arXiv and journal identifiers and both Moore sources. Outgoing references were absent in these filtered results. The primary versions above were checked separately. Matching printed pagination to every preprint, exhaustive attribution and the priority of the circuit arguments remain open.
