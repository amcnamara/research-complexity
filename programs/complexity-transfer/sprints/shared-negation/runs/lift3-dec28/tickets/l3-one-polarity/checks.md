# Replay and comparison for one joint polarity

**Candidate, partial.** The [handback](decision.md) is based on written deductions. The starting revision was `2c4ad35d97dae0c86c4a6c41534f4b0a4ec78fbd`. This addresses [compare](../../../../../../OBLIGATIONS.md) with no independent verdict.

## What the proof uses

* [The three lower inputs and placement](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd` remain assumptions for the common product. The [reviewed projections](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` define its residual. No particular output wires for them are required. The decision is deterministic and nonuniform. Random sampling of coordinates in the argument is a finite average, with no randomness at use.
* [The prior two-sign proof](../l3-simultaneous-changes/decision.md) at `bd683333bca2dc320428bf7e6526285a648eb8ea` needs successful lists separately for the two early constants for its full conclusion. We use its pooled predictor with both constants **zero**, its explicit list estimate and the full upper circuit. We retain [the individual count](../l3-essential-arcs/matching.md) at `6912fecee8f21e58ad20b01ae53bf831c64a82ce`. The new square restriction, cut sum, upper shadow and collision list concern one early sign. Applying [the lower-end calculation](../l3-omitted-arcs/variation.md) at `212b39e6d88f33b26c9d0a94d87458b1cef65727` uses its existing labels and moment estimate with a new abstention guarantee. The original [two-ended calculation](../l3-omitted-arcs/squares.md) assumes globally unwitnessed pairs. Its upper injection does not transfer directly.
* The [historical middle review](../l3-review-middle/review.md) and [interval review](../l3-review-images/review.md) apply to the seven-file and six-file pins `adc74c64a55af2b82e0eced3c945867b1d66b938` and `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f` respectively. The second supplier is used on the identity augmentation in the construction. Neither review certifies this ticket.

## Commands and results

With the pinned Lean toolchain and Mathlib on `LEAN_PATH`, from the checkout root run

```sh
set -e
T=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets
d="$PWD/$T/l3-one-polarity"
python3 -B "$d/collision.py"
python3 -B "$d/shadow.py"
for f in Sample Shadows
do
    (cd lean && lean -j2 --trust=0 -DwarningAsError=true --root="$d" "$d/$f.lean")
done
python3 -B "$T/l3-omitted-arcs/variation.py"
python3 -B "$T/l3-simultaneous-changes/pool.py"
python3 -B "$T/l3-simultaneous-changes/partners.py"
node graph/github_math.cjs "$d/"*.md
```

[collision.py](collision.py) builds the complemented list with $`(b,h)=(2,1),(4,2),(6,3),(8,4)`$. It derives marks from actual predictors, computes the decreasing extension, checks availability and the forced earlier errors, and obtains maximum multiplicities two through five. At the last size 28,672 unit-drop edges receive five charges each among 34,560 rows. At the two smaller physical tests, $`(b,h)=(2,1),(3,1)`$, it inserts gaps, reverses and complements, builds the positive producers and evaluates all singles and every intervention on a chosen subset including the variable targets. There were respectively 55 and 207 ranks, 114 and 292 trial runs including repeats. Each stable conjunction identifies precisely one rank. This tests the special block. The placement and the complete asymptotic receiver are hand arguments.

[shadow.py](shadow.py) tests all families for four positions and all their ordered matchings, then seeded examples with six, eight and ten positions. In 197,013 list and matching tests there were 255,055 upper incidences, 252,971 distinct ends and 2,152 forced exchanges. Seventeen representative charges exercised the complete three-choice test. The script checks the local hypotheses without claiming asymptotic estimates from small dimensions.

[Sample.lean](Sample.lean) checks the forced upper collision, smallest-count sampling inequality, corrected power balance and interval criterion at a cut. [Shadows.lean](Shadows.lean) checks the moment estimate, quadratic normalization and number of early representations. All seven declarations passed Lean 4.19.0 with trust zero, warnings as errors, and only `propext`, `Classical.choice` and `Quot.sound`. The product selection, asymptotic charge sums, realizations, prices and external inputs remain outside these formal checks. The three earlier replays in the command block passed on unchanged source directories.

## Literature boundary

[Gunby, He, Narayanan and Spiro, Theorem 1.1](https://arxiv.org/pdf/2212.08406#page=2) prove the exponent $3/2$ for a distance-three antichain code. [Their Lemma 2.1](https://arxiv.org/pdf/2212.08406#page=4) controls expansion over several ranks. Our selected words need neither form an antichain nor avoid distance two. The exchanges counted here are precisely distance-two pairs with an ordering and an available target bit. The full distance hypothesis is absent. [Kim, Agrawal and Saluja, Figure 5 and Table 2](https://www.eng.auburn.edu/~vagrawal/TALKS/vd02f.pdf#page=4) distinguish multiple detectable faults from single redundant faults in a fixed circuit. Here a positive density of specified joint trials must actually pass after one redesign, with a physical NOT budget and both promised signs.

I compared the program and historical index by asymmetric trials, matching, ordered variation and antichain codes, searched scholar metadata on asymmetric codes and sampled both citation directions for `arxiv:2212.08406` and `doi:10.1112/blms.12909`. The shared local graph was stale. The partial CS snapshot from 10 November 2026 has citing years starting in 2020, Crossref links are from July and arXiv titles extend through 25 December. The CS citing sample was empty. This is a limited comparison, with priority open.
