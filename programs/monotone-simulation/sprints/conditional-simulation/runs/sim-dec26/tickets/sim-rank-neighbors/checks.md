# Coverage and replay

The result is a candidate hand proof. These checks cover selected implications and finite examples. Independent review remains open.

## Lean

Lean 4.19.0 checked eleven new declarations with trust zero and warnings treated as errors. The printed dependencies were subsets of `propext`, `Classical.choice` and `Quot.sound`. In particular `disjoint_value` used just `propext` and `Quot.sound`.

* [Switch.lean](Switch.lean) proves the cardinality of an exchange and its exact row relation. Given four distinct labels and the two inserted edges, two absent edges and old containment away from the deletion, `reroute` produces a simple graph containing the old one, with all new labelled degrees and every row outside the four labels unchanged. `disjoint_value` deduces the inequality for a monotone score local to two such rows and the degree vector. Checking the availability of these labels on the constructed graphs is by hand.
* [Mirror.lean](Mirror.lean) checks space and prefix denominators, capacity through a block, edge costs, the stage support segment and the updates of anonymous copies. `inject_count` and `replacement` prove the filtered-count comparison for every cutoff given degree growth on surviving labels and a sufficiently large replacement degree. The identification of the relevant common vertices, their multiplicities and their degrees still uses the graph proof.
* Replayed [Split.lean](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/Split.lean) for the partial-exposure counting implications, [Payment.lean](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/Payment.lean) for placement, row comparisons and adding positive-part payments, and [Schedule.lean](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/Schedule.lean) for `obstruction`, the induction given a hit and a fill rule. The earlier graph sizes and costs in those files belong to the earlier constructions.

The attainable-order construction, full-profile realization, clique check, probability estimates, quantifier order, payment selection, circuit costs and combination into (6) remain hand arguments.

## Finite controls

[ordercheck.py](ordercheck.py) enumerates nested pairs of external row sets and nested pairs of graphs on the other $`w=v-2`$ labels independently. For each pair of intersection sizes it uses initial segments, by simultaneous relabelling of nested intersections. It compares all realized tuple pairs with all coordinatewise ordered pairs of attained tuples in (1). The counts include both values of the central bit and all possible internal degree thresholds $`0,\ldots,w`$, counting comparisons once per threshold.

| $v$ | Distinct nested external row count pairs | Nested internal graph pairs | Ordered tuple comparisons | Disagreements |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 406 | 729 | 16,038 | 0 |
| 7 | 966 | 59,049 | 60,717 | 0 |

Separately, for $`4\le w\le64`$ every one of 1,891 interior constructions achieved every high-set size from zero through $w$ by edge additions.

[family.py](family.py) uses the residual graph of [the earlier fixture](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/fixture.py) with the reserved triples, permutes all labels and installs the new padding and the three support sets. [compare.py](compare.py) uses [the earlier finite choice routine](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/moves.py) with the new reference values. The two numerical scores use labelled cutoffs with asymmetric row contributions and a column of weight $`10^8`$ on each side at cutoff $`D+1`$. A third test is a one-edge guard. At each of $`v=3072,3329`$ we ran once with all hits and again with omissions and overshoots. These reduced examples use $`b=3`$ and two steps per block. Their finite choices are checked directly, well below the sufficient asymptotic sizes.

| Check | Total |
| --- | ---: |
| Fresh cross and matching profiles checked against their references | 14,498 and 1,102 |
| Retained equalities, omissions and overshoots | 80, 10 and 10 |
| Explicit degree-preserving exchanges | 640 |
| Other incident profiles, with one representative for all universal vertices | 264,604 |
| Twin comparisons and companion comparisons | 1,768 and 10,608 |
| Side loss bounds at least $`10^8`$ | 138 |
| Negative formal differences before taking positive parts, direct and side | 78 and 764 |
| Successful evaluations of the promise masks | 230 |
| Isolated-clique false negatives | 4 |

The programs check equality of all step references across the two histories, weights at advances and synchronization, sorted degree domination for all cutoffs on the indicated pairs, covered row losses on the same columns and the raw guard. The switch checks include preservation of every changed degree and availability away from any two observed labels. [The promise control](control.md) is evaluated using its positive thresholds, including at additional deletions of arbitrary core edges. The checks do not establish the probability bound or general lower bounds on positive circuits.

## Replay from the checkout

Use the sibling math checkout for Lean and enable Python assertions. Python 3.14.0 was used for the reported runs.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-neighbors
p="$d/../sim-rank-dense"
pair="$d/../sim-rank-paired/Schedule.lean"
git diff --exit-code e7e98b8845b2cbc5ffb1d1559edadf53a1676420 -- "$p/fixture.py" "$p/moves.py" "$p/Split.lean" "$p/Payment.lean"
git diff --exit-code ece20ba8850bb4984c5a028081451f21ff71c476 -- "$pair"
for f in "$d/Switch.lean" "$d/Mirror.lean" "$p/Split.lean" "$p/Payment.lean" "$pair"
do
  sourceFile="$PWD/$f"
  (cd ../math && test "$(git -C .lake/packages/mathlib rev-parse --verify HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && ~/.elan/bin/lake env lean --version && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
done
python3 --version
python3 -B "$d/ordercheck.py"
python3 -B "$d/compare.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
