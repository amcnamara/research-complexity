# Checks of the simultaneous matching obstruction

Author evidence for [the exact preservation test](erasure.md) at `d43445f4226cfaf99ee073b1333108120bbd55d6`. The price scope, graph comparisons, external comparator premise and earlier sources are in [the first record](checks.md) at `6e04739a0badbe0261e97d3d9e153cc7ca0fd771`. The erasure identity itself uses elementary linear algebra without a network size premise. It concerns actual contacts under the stated observation assumption. No width upper bound is inferred.

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/erasure.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Erasure.lean")
node graph/github_math.cjs "$d"/*.md
```

## Exact evidence

[erasure.py](erasure.py) checks each of the following sizes. It obtains the tight ranks independently by rational row reduction of the actual triple indicators.

| Labels | Tight triples | Tight rank | Hidden changes | Distinct moving patterns |
| --- | --- | --- | --- | --- |
| 16 | 208 | 113 | 7 | 16 |
| 24 | 504 | 260 | 16 | 80 |
| 32 | 928 | 467 | 29 | 224 |

The hidden changes preserved every matched edge, the incident sums and the full matched row differences. Their 1,146 pairings against the perpendicular basis gave the three identity matrices. Each matched pair initially received four unit completions. All other edges received at most two units. Adding distinct small powers of two on the tight list gave strictly ordered raw edges. For each of the 320 patterns, the test represented exactly the indicator minus the displayed hidden change on a basis of tight triples. The correction used at most 105 tight atoms in these examples. The signed coefficients had sum one and left **strictly positive** tight masses at the common scale. All raw orders and both stated matching inequalities persisted. Tests use one representative per pattern. The hand proof permits all representatives.

## Formal evidence and remaining scope

[Erasure.lean](Erasure.lean) passed with trust zero and warnings fatal. All seven `#print axioms` outputs contain only `propext`, `Classical.choice` and `Quot.sound`.

* `scalar`, `withinBlock` and `betweenBlocks` verify the scalar extraction, the within-block extraction after the other block averages to zero, and the product of the two bit differences. `fourProducts` proves separation by the four signed evaluations at a triple.
* `compensation` derives tight coefficients of total mass one from agreement on the annihilator and the mass identities. `uniform_step` chooses a single positive step under any positive cap, with all the remaining tight masses positive. `actual_row` proves the resulting law has mass one and the original observations when the change is invisible.

The description of the annihilator, the placement of the copies, all dimensions and ranks at general size, the common winning region and the conclusion for any later projection are hand proofs. [The review of the earlier edge reduction](../om-check-edges/review.md) does not cover these claims. Independent review and priority remain open.
