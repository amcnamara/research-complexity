# Testing the logarithmic construction

The [compiler](compiler.py) and [fixture generator](witness.py) use the unchanged routines for terms, layers, tiles and single histories at [the radix ticket](../logic-path-radix/result.md), revision `cfad8bd783934af14f5aa207414ef4dde196b6a7`. All tree roles are read by formulas on adjacency with one singleton. The tests compare inferred sets with the construction data **after** evaluation on a randomly relabelled graph. The formula has no access to the assignment of labels.

| Tile count | $a$ | $p$ | Sufficient $`m_0`$ | Shared terms | Expanded characters |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 1 | 28 | 14 | 4,321 | 98,081,847,449,312 |
| 12 | 2 | 34 | 25 | 5,457 | 422,914,363,370,537 |
| 138 | 2 | 160 | 28 | 44,726 | 28,888,425,505,065,270,511 |

Lengths use the ordinary printer's recurrence. Each node emits bounded text with at most three calls to earlier nodes. The full syntax therefore has a finite computable generation cost, including all writing. The tests use shared terms and do not emit these full trees.

## One graph with every start checked

With the stationary accepting machine, $`a=1`$ and $`m=8`$, the realized graph has 810 live vertices. The sufficient onset 14 uses an overestimate. At $`n=1024`$ checking all 1,024 starts gave exactly 11 true, the eight selectors and three fixed gate neighbors. The maximum degree is 11. At 1,023 the degree cap drops to ten, while at 2,048 the vote requirement rises to twelve. The intermediate sizes 1,025 and 2,047 pass.

[The other checks](cases.py) evaluate every eligible start plus the center, longest tip, empty word, zero address and an isolate. The count outside this sample uses the proof of frame agreement. In particular when the longest tip is duplicated, no reading can satisfy the prescribed header. A successful reading has exactly one unordered pair realizing distance $`2b-1`$, the two longest tips. Duplicating the tip gives two pairs at that distance.

| Change at size 1,024 | True among sampled starts | Maximum degree | Cause of failure |
| --- | ---: | ---: | --- |
| Add a second tip adjacent to the penultimate point of the longest arm | 0 | 11 | Last layer is ambiguous from each candidate |
| Duplicate the primary leaf at the zero address | 11 | 12 | Parent exceeds its degree budget |
| Equalize the first two column sets | 3 | 11 | Loss of a unique least selector |
| Give the second selector access to the first signal tree | 9 | 11 | Two conflicting letter readings |
| Redirect a parent to share a child with another parent | 3 | 11 | Missing parent elsewhere and two conflicting first digits |

## Controls of the inner formula below the padding scale

For $`m=4`$ and $`a=2`$ the $16$ by $16$ grid had 2,497 live points. Seven candidates voted. Swap two step targets in the second row, replacing the steps from positions three and four into four and five by steps from three and four into five and four. The target tiles are the same interior blank. All degrees, structural tests and tile checks still pass. Two letter checks now fail, leaving five votes.

With $`m=5`$, $`a=1`$ and a moving head, a branch writing a symbol, moving right and then returning left into acceptance gave all eight votes. The rejecting loop gave only the three fixed votes. The live counts are 3,291 and 3,078 since different tiles can use different numbers of auxiliary coding points. These small inner tests add just one isolate. They test address and tile semantics, and do not satisfy the joint numerical requirements at those sizes.

## Verification scope

[Gate.lean](Gate.lean) proves `LogDegree.gate` for vote saturation, `children` for the permutation of the alphabet at each parent given a single-valued last digit and coverage, and `lower` for the inclusive query given the spectrum implications. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. The frame, syntax, digit readings, interpretation of tiles and complexity bounds are mathematical arguments. The [earlier carry lemma](../logic-path-radix/Carry.lean) applies arithmetically at each base $m$, without requiring the base to occur as a constant in the formula.

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree
for f in compiler witness cases
do
  python3 -B "$p/$f.py"
done
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Gate.lean")
node graph/github_math.cjs "$p"/*.md
```
