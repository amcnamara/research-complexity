# Replaying the correction tests

The [interface](interface.md) and [matching argument](matching.md) are candidate hand proofs. Use Python 3.12 or newer and the checkout's Lean toolchain. From the repository root run

```sh
ticket=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair
python3 -B "$ticket/replay.py"
(cd lean && ~/.elan/bin/lean -t0 -DwarningAsError=true "../$ticket/Repair.lean")
(cd lean && ~/.elan/bin/lean -t0 -DwarningAsError=true "../$ticket/Padding.lean")
node graph/github_math.cjs "$ticket"/*.md
```

## Finite controls

[The checker](replay.py) uses the disjunction of permutation masks for matching. It takes no samples. Counts below are from Python 3.14.0 with assertions enabled.

| Test | Coverage | Result |
|---|---|---|
| Shared wire | All legal combinations of signal, answer, test bit and two possible replies satisfying (1) | 12 cases passed, including every nondecreasing reply among them. The split variant is tested separately. |
| Arbitrary constants | Every rectangular overlap and square placement in the first panel at sides two and three. Exchange of panels and transposition cover the other orientations. | 24,684,816 comparisons of original OR with the free target, 782,654 legal exteriors out of 6,580,454. The weight checks passed on 632,320 points at or above half the input positions. |
| Dense comparison | Every matrix on sides one through four. A separate pass propagates the minimum number of missing edges in **any** negative supergraph, without Hall tests. | 66,066 Hall checks and 66,616 embedded matrices. All 110 cutoffs for diagonal cores matched the formula in (4). |
| Three common rows, five common columns | All matrices missing at most seven of 25 entries and all 120 permutations | Row and column nonemptiness gave the right answer on all 726,206 dense matrices, including 2,110 negatives. On a permutation and the complete graph all 360 monotone replacement pairs failed bare substitution in the reconverging control. The corrected output passed. |
| Single common cell | Every cell and all core assignments through side four | 8,344 ordered pairs passed. |
| Nested majority | All named placements above the cap through side seven, apart from the stated exceptional parameter choices. Take the worst exterior and core at each endpoint. Test preservation of matching separately up to relabeling. | 4,015 placements, 199,697 paired assignments. All core inputs through side four, then every permutation plus empty and complete. The degree implication passed on 50,937 negative matrix and threshold pairs through side four. |
| Odd exception | The prescribed alternative completion for every exceptional overlap through side seven | All 182 free permutations forced the signal high. The original OR was also recomputed on 132,112 inputs covering all free matrices through side four. |

These are falsification tests on finite domains. They establish no size lower bound by themselves.

## Lean boundary

Both local files passed with Lean 4.19.0 at trust zero and warnings treated as errors. [Repair.lean](Repair.lean) verifies the Boolean interface and the program interpreting adaptive calls. See the [axiom list](interface.md#prior-statements-and-verification). In [Padding.lean](Padding.lean), `preserve` proves invariance of a matching saturating the left shore under adjoining dummy rows with arbitrary extra edges when the dummy diagonal is present and core rows cannot leave the core. On equal finite shores saturation gives a perfect matching. Its only reported axiom is `propext`.

`majority_margins` checks the dichotomy for placing the padding columns. `exception_dimensions` checks the exceptional counts. `median_margins` checks the median inequalities assuming the exterior counts and at least as many exterior zeros as free rows. The coincident full-panel case is handled directly by hand. All three report `propext`, `Classical.choice` and `Quot.sound`. `small_shore` checks the final arithmetic of the Hall dichotomy with `propext` and `Quot.sound`.

The graph choices, counting disjoint shifts, application of Hall's theorem, physical wiring and asymptotic deductions remain hand proofs. No independent review or formalization of the entire extraction is claimed. The [external source audit and build](matching.md#dependencies-and-scope) are separate from this replay.

## Literature boundary and next decision

The nearest operations are [Dunne's pseudo-complement and Cruz's one-sided correction](interface.md#prior-statements-and-verification). The dense comparison uses the earlier project result on [visible edge counts](https://github.com/amcnamara/research-complexity/blob/bc2e3e66e254a389460b2be0dd24cb67bd12f316/branches/monotone-matching-between-two-edge-count-layers.md). The candidate changes are the cost criterion for an internal signal with arbitrary later negations and repeated calls, the minimization over legal installations and the paired lower bounds including the odd boundary. [Nunley, sections 13–14](https://hexagonmath.org/pdf/2612.04373v1) also considers other circuit operations and randomization. No such extension is used here.

The search covered the shared project index, academic metadata and public searches for pseudo-complements, monotone circuits, correction of the first negation and the single-output reduction. The academic snapshot reported S2AG CS v2 dated 10 November 2026 and arXiv metadata through 25 December, with incomplete reference coverage. Direct searches located Dunne's thesis. The local index did not resolve every recent preprint or edition. The cited Thompson proof supplied the Cruz comparison. Priority remains open.

The obstruction survives repeated use of the same data with access to the continuation's output alone. For a stronger extraction test, impose a genuine budget on the later NOTs or permit a specified internal wire and recheck the size inequality. The adverse continuation exposes why this matters. Tapping its internal target calculation would already defeat this particular lower bound.
