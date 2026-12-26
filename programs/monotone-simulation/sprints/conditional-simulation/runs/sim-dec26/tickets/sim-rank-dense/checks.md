# What was checked

The argument is a candidate hand proof. The formal checks isolate the counting step and the payment inequalities. The finite controls use small graphs and exact integer arithmetic. Independent verification is open.

## Partial formal coverage

Lean 4.19.0 checked ten declarations in this ticket with trust zero. Each `#print axioms` output uses only `propext`, `Classical.choice` and `Quot.sound`, with `placement` using just `propext` and `Quot.sound`.

[Split.lean](Split.lean) treats the two ways of exposing marks in [the random split](split.md).

* `markedShare` complements marks off a fixed label. At least a quarter of mark sets leave that label unmarked and reveal half the mass on its other columns.
* `many` double counts row witnesses over trials, allowing arbitrary dependence between the rows.
* `scarce` proves that sufficiently many exposed bad rows force few companion labels in the prefix. The row sums on the prefix side use only marked main columns. In particular the endpoint itself is excluded.
* `exposure` combines the three for a fixed coloring. If $`8(l-1)`$ is less than the bad count for a positive prefix length $l$, then at least an eighth of all mark sets yield a full prefix with fewer than the required number of companions. It assumes a prefix satisfying the ordering and length rules. Its translation to the probability bound also needs a choice independent of unseen colors. The hand proof fixes label tie-breaking before revealing them.

[Payment.lean](Payment.lean) treats [the graph](graph.md), [the sum comparison](proof.md) and [the union repair](unions.md).

* `sizes` checks the full vertex budget and bound on $n$ at every $`v\ge640`$. `block` verifies that all scheduled steps fit within the weight of a block under the two advance budgets.
* `placement` checks that unused intersection space suffices for the two excess counts in (12). `references` checks all four comparisons with their new tuples, including either orientation of a changed endpoint. Their realization on the graph is by hand.
* `direct` compares one direct loss and one matching gain at ordered positive parts. `incident` combines two companion inequalities over exactly the same columns as the loss. It assumes the pointwise bounds on the changed rows and the two half-loss qualifications.

The induction itself also fits [the earlier `PairSchedule.obstruction`](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/Schedule.lean). It was replayed at that revision. Its graph hypotheses must be supplied anew here. Use the admissible yes states before each scheduled step, including the terminal state. A fill can include completion of a block. A retained equality uses the chosen name, the heavier no with preserved tests, and the restored yes after possible completion. The earlier graph's size and block lemmas are specific to that other construction.

The graph design, simultaneous labelling probability, joint application to all selected tests, scheduling transfer and size bounds on the circuits have no end-to-end formal verification here.

## Python controls

[exposure.py](exposure.py) ran the two exposures in opposite orders on nine labels with all 512 colorings and all 512 mark sets for each array. A single qualifying companion was required in this small experiment. The script checked the row and many-row fractions, then grouped by the marks and the marked colors alone. It checked the exact binomial counts in the first three hidden positions for each of 12,259 classes per array, covering 238,592 completions per array. The remaining cases have fewer than three hidden positions.

| Array | Bad row occurrences | Colorings with at least three bad rows | Mark sets meeting the eighth bound in those colorings, summed |
| --- | ---: | ---: | ---: |
| One column | 9 | 1 | 247 |
| Matching | 129 | 22 | 9,088 |
| Asymmetric | 175 | 15 | 5,604 |

[fixture.py](fixture.py) constructs the labelled graphs and checks the exact weights before and after synchronization. [moves.py](moves.py) runs every step at $`v=960,1025`$ once with all hits and once with supplied omission and overshoot flags. Take $`b=3`$, two steps per block and one raw edge guard. The other two scores use label-dependent cutoffs and a weight of $`10^8`$ on pairs touching a designated vertex on either side. The repaired variant adds the external union size and a one-sided row size with label-dependent multipliers, giving some negative formal differences before their positive parts are taken.

| Check summed over both orders and both flag patterns | Original | Repaired |
| --- | ---: | ---: |
| Retained equalities | 98 | 98 |
| Omissions and overshoots | 13 each | 13 each |
| Other pairs incident to deletion endpoints | 194,268 | 194,268 |
| Actual losses to fresh twins | 2,746 | 2,746 |
| Further violations of the union order | 3,004 | 0 |
| Payments with row loss bound at least $`10^8`$ | 184 | 184 |
| Negative direct and incident differences at tested losses | 0 and 0 | 56 and 660 |

At every hit the script verifies the exact changed tuples on the distinguished pairs, the applicable order on all other incident pairs, the individual payments and the total change on the tracked terms. For all remaining pairs it checks row containment away from the deleted endpoints, which guarantees nondecrease. The finite selection uses directly checked gains and may skip expensive candidates. It does not assume that the asymptotic prefix counts already hold here.

[boundary.py](boundary.py) checks [the paid positive masks](boundary.md) on the same fixtures with arbitrary partial advances and a deleted edge chosen anywhere in the core. For $`v=640,705,960,1025`$ there were 524 successful promise checks per variant. The test also rejected all eight isolated half-clique examples. These are false negatives on the cube.

## Replay from the checkout

Python 3.14.0 was used with assertions enabled. The sibling math checkout supplies the pinned Lean toolchain and Mathlib.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense
python3 --version
python3 -B "$d/exposure.py"
python3 -B "$d/moves.py"
python3 -B "$d/boundary.py"
for proofName in Split Payment
do
  sourceFile="$PWD/$d/$proofName.lean"
  (cd ../math && test "$(git -C .lake/packages/mathlib rev-parse --verify HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && ~/.elan/bin/lake env lean --version && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
done
parent="$d/../sim-rank-paired/Schedule.lean"
git diff --exit-code ece20ba8850bb4984c5a028081451f21ff71c476 -- "$parent"
sourceFile="$PWD/$parent"
(cd ../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
