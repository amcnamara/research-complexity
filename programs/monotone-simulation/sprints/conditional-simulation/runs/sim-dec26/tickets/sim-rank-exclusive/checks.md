# Verification coverage

This is a candidate hand proof. The formal and finite checks below isolate parts of the argument. Independent review and priority are open.

## Eleven new Lean declarations

Lean 4.19.0 checked these files with trust zero and warnings as errors. All printed axiom sets were subsets of `propext`, `Classical.choice` and `Quot.sound`. The declarations `separate`, `step_cost`, `growth` and `repair` used just `propext` and `Quot.sound`.

* [Linked.lean](Linked.lean) checks disjointness of the three-slot sets, one hit per window and the aggregate count `spent` for **any** previous set of central choices. It also proves the boundary prefix comparison, the step cost and the two bank capacity inequalities under the stated step budget.
* [Incident.lean](Incident.lean) proves `exchange`, matching the full observed rows and every vertex degree by a permutation fixing the pair. It assumes the switched row and the equal degrees, as well as the required status at the second row. `growth` then transfers the inequality given a supergraph and locality. `excess` counts the two exclusive departures and three replacements.
* [Deficit.lean](Deficit.lean) checks `repair` and `choose` in [the degree-order lemma](degrees.md#choosing-the-next-two-labels). Given the paired ends of the trails with the specified deficit multiplicities, valid paired increments and the unit-transfer property, it finds distinct labels with a valid increment and proves that all residual deficits lie between zero and the reduced budget. Its assumptions still require the trail decomposition and the interpretation of realizability for simple graphs.

Replayed [the earlier simple graph exchange](https://github.com/amcnamara/research-complexity/blob/c96282fde0e31d3c2f4b89f2f1a1432595fe79da/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-neighbors/Switch.lean), [the direct positive-part inequality](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/Payment.lean) and [the retained induction](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/Schedule.lean). The old graph parameters and costs do not apply here. The full construction, all profile identities and their joint use, exposure tail bounds, graphicality and circuit arguments remain hand proofs. No end-to-end formal theorem is claimed.

## Graph fixtures

[fixture.py](fixture.py) stores the actual residual rows and a permutation of all labels. It includes all universal vertices implicitly in the degree and weight calculations. [exercise.py](exercise.py) materializes the full rows for the promise circuit. The two orders $`v=16384`$ and $`16897`$ each have a complete run and a run with omissions and overshoots. We use two labelled numerical scores, one with unrelated cutoffs and one including an external union term, plus one raw edge guard. For these reduced schedules $`b=3`$ and $`T=2`$. The finite selection checks actual available gains instead of invoking (6). These schedules fit the slot and bank capacities directly, outside the asymptotic sufficient bound.

| Check | Total |
| --- | ---: |
| Main profiles compared with the formula | 1,612 |
| Central matching profiles compared with the formula | 192 |
| Retained responses, omissions and overshoots | 16, 4 and 4 |
| Explicit exchanges, nine cyclic and two boundary choices per response | 176 |
| Incident pairs including the common universal case with multiplicity | 532,432 |
| Strictly positive and strictly negative formal gaps before taking positive parts | 19 and 11 |
| Promise circuit checks including additional core deletions | 64 |
| Isolated-clique false negatives | 4 |

The programs test synchronization weights, the deleted weight, the availability of the matching boundary type at every other residual vertex, degree preservation of the exchanges, both reference dominations and the direct payment for each score. They check the masks by evaluating the positive circuit itself. The example choices are evidence about the construction, with no estimate of the asymptotic probability from finite data.

## Independent enumerations for the price

[reach.py](reach.py) enumerates every simple graph through six labels. It computes the transitive closure of one-edge increases after identifying equal degree vectors and separately tests (12) on all pairs. It also computes the closure after identifying equal qualifying sets at adjacent cutoffs, testing all splits of the labels between the two thresholds up to permutation.

| Labels | Degree vectors | Ordered comparisons satisfying (12) | False comparisons with degrees alone | Adjacent-cutoff comparisons |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 2 | 3 | 0 | 14 |
| 3 | 8 | 27 | 3 | 102 |
| 4 | 54 | 748 | 104 | 766 |
| 5 | 533 | 46,426 | 4,165 | 4,474 |
| 6 | 6,944 | 4,909,416 | 210,372 | 21,280 |

All characterizations tested in the code agreed. The adjacent-cutoff tests here are additional small orders below the sufficient size in [the hand proof](adjacent.md).

[bins.py](bins.py) compares the balanced-load criterion with direct enumeration of graphs having an independent slack class for every sorted degree vector and every partition into consecutive bins. On six vertices 1,519 of 14,784 cases passed, with no discrepancy. It also propagates the slack counters of [the implementation](tables.md) on labelled bin assignments, holding the observed rows fixed. It tests self-acceptance and that every certificate leads to an allowed bin comparison by the closure of actual additions and bin ties. On five internal vertices it tested 572,232 successful comparisons across partitions and labelled inputs. The counters for the rows, the sum of pair maps and the final selector are outside this simulation.

## Replay from the checkout

Python 3.14.0 was used with assertions enabled. The sibling math checkout supplies the pinned Lean toolchain.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-exclusive
p="$d/../sim-rank-neighbors/Switch.lean"
q="$d/../sim-rank-paired/Schedule.lean"
u="$d/../sim-rank-dense/Payment.lean"
git diff --exit-code c96282fde0e31d3c2f4b89f2f1a1432595fe79da -- "$p"
git diff --exit-code ece20ba8850bb4984c5a028081451f21ff71c476 -- "$q"
git diff --exit-code e7e98b8845b2cbc5ffb1d1559edadf53a1676420 -- "$u"
python3 --version
python3 -B "$d/exercise.py"
python3 -B "$d/reach.py"
python3 -B "$d/bins.py"
for f in "$d/Linked.lean" "$d/Incident.lean" "$d/Deficit.lean" "$p" "$q" "$u"
do
  sourceFile="$PWD/$f"
  (cd ../math && test "$(git -C .lake/packages/mathlib rev-parse --verify HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && ~/.elan/bin/lake env lean --version && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
