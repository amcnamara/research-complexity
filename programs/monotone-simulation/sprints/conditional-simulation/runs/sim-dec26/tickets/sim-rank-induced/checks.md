# What was checked

This is a candidate hand proof. Independent review and priority are open. The [rank proof](bound.md), [construction](graphs.md) and [local comparisons](comparisons.md) are pinned at `2ce4dc03e7787c9e6731c35408e07d75da91ed9f`. The circuit arguments and the use of all the local inequalities on the same graph remain hand deductions.

## Lean coverage

Lean 4.19.0 checked nine new declarations with trust zero and warnings as errors.

* [Balance.lean](Balance.lean) encodes a simple graph by its finite neighbor sets. `donor` gives a movable neighbor. `move_simple` proves simplicity after the transfer and `sums` gives the change in any total of a natural-valued degree function. `cap` then proves that an average degree at most $B$ permits a realization on the same vertices with the same degree sum and maximum degree at most $B$. It minimizes total excess over $B$. This supplies exactly the cap needed at [the old common set](comparisons.md#two-nested-realizations).
* [Counts.lean](Counts.lean) proves the slot identity (4) as `cancel` and the change of (3) as `increment`. The two equations in (5) are `costs`. Given the intersection bounds in the graph argument, `places` verifies (9) and splits the additional edges between the two promoted labels and their mutual pair. Given the missing incidences in the large-set case, `avg` proves the degree sum hypothesis for `cap`.

All printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`. The declarations `increment` and `costs` use only `propext` and `Quot.sound`. Replayed [the linked slot calculation](https://github.com/amcnamara/research-complexity/blob/33e95e6b328ac6adc353c9a37507778c22e7cc3a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-exclusive/Linked.lean) and [the retained induction](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/Schedule.lean). The reusable declarations are `separate`, `one`, `spent`, `boundary` and `obstruction`. The earlier numerical budgets do not apply. No formal theorem connects all these statements with the graph semantics or the probabilistic selection argument.

## Actual graph histories

[fixture.py](fixture.py) constructs every active row, accounting for the joined clique and isolated labels without expanding them. It shuffles all labels, checks support feasibility, all degree synchronizations, the forbidden matching, the common bank's induced counts and the edge weights. [exercise.py](exercise.py) checks a crossing of fresh slots touching each slot on each side and all central matching positions before every step. It then checks the chosen deletion separately. Its scores are labelled multiples of the central bit conjoined with an induced threshold plus twelve times the union size. The larger budget also includes a raw guard.

| Order $v$ | Budget $b$ | Steps per block $T$ | First weight | Final weight | Responses |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 49,152 | 1 | 1 | 661,395,105 | 661,505,937 | 3 |
| 98,305 | 1 | 3 | 2,645,648,729 | 2,646,018,049 | 9 |
| 98,304 | 3 | 1 | 2,645,568,953 | 2,645,938,273 | 5 |

There were 286 main and 286 matching reference checks, three omissions, three overshoots, five raw guards and 22 score comparisons. Eight direct differences were positive, fourteen nonpositive. These small schedules satisfy the construction capacity and use direct choices for the supplied scores. They are **outside** (10) and do not estimate the asymptotic success probability.

[local.py](local.py) checks candidate availability using the actual adjacency masks. Across the seventeen responses, 1,560,936 incident cases saw the opposite endpoint and 1,486,438 missed it, including the multiplicities of the uniform classes. For the disjoint case with both deleted endpoints common, the union of the candidate rows seen by each observer covers the other observers. The mask checks cover 18,265,619,085 pair occurrences with multiplicity. These are coverage checks, not independent evaluations of that many summands. For each run the program also constructs both nested realizations in (8) for five types of observer, including an observed member of $S$. It checks edge inclusion and both profiles. It uses a circulant graph and part of the next distance class, checking capacity directly.

[control.py](control.py) evaluates (13) at every synchronization and after every step. It groups equal masks and uses the actual edges between the groups, discarding masks too small even if complete. It passed 39 yes tests and 117 no tests with main, mixed and remainder deletions. Each order also exhibited the isolated-clique failure by its degree bound.

## Price before degree filters

[order.py](order.py) enumerates every graph through six vertices with one fixed observed pair. For each graph it propagates the set of attained tuples on actual subgraphs **before** merging graphs of equal tuple. It compares this relation with the six simultaneous inequalities in [the price calculation](price.md#paying-for-the-induced-count). All agreed. The last two columns count spurious ordered comparisons if the indicated inequality alone is dropped.

| Vertices | Graphs | Tuples | Realized comparisons | Drop union | Drop induced |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 2 | 2 | 3 | 0 | 0 |
| 3 | 8 | 8 | 27 | 0 | 0 |
| 4 | 64 | 22 | 162 | 3 | 3 |
| 5 | 1,024 | 52 | 807 | 27 | 42 |
| 6 | 32,768 | 112 | 3,459 | 159 | 309 |

## Replay

Python 3.14.0 with assertions enabled. Run from the repository root with the pinned sibling math checkout.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced
p="$d/../sim-rank-exclusive/Linked.lean"
q="$d/../sim-rank-paired/Schedule.lean"
git diff --exit-code 33e95e6b328ac6adc353c9a37507778c22e7cc3a -- "$p"
git diff --exit-code ece20ba8850bb4984c5a028081451f21ff71c476 -- "$q"
python3 --version
python3 -B "$d/exercise.py"
python3 -B "$d/control.py"
python3 -B "$d/order.py"
for f in "$d/Counts.lean" "$d/Balance.lean" "$p" "$q"
do
  sourceFile="$PWD/$f"
  (cd ../math && test "$(git -C .lake/packages/mathlib rev-parse --verify HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && ~/.elan/bin/lake env lean --version && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
