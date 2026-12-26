# Evidence and replay

The [new bank](bank.md), [profile comparisons](local.md) and [rank argument](bound.md) were first published at `568a1659fcc09c331bb895439f934730eee01ec2`. All three are hand proofs. The following checks cover parts of the argument. No formal theorem joins the incidence facts about all observed pairs to the fixed permutation, the directional rank induction or the circuit prices. Independent review remains open.

## Lean

[verify.py](verify.py) builds the pinned [previous balancing lemmas](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/Balance.lean) in a temporary directory. It checks the Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout. Lean 4.19.0, trust zero and warnings as errors passed the dependency and fourteen new declarations.

* [Split.lean](Split.lean) checks the triangular adjacency across offsets (`triangle`), the polynomial identities of (2)–(5) (`equalities`, `bank`), the arithmetic bounds for the three incidence supplies (`supplies`), existence of first-row counts satisfying (9) (`split`), the residual rectangle (`rectangle`) and the capacity implication in (10) (`budget`). The split requires $`q\le h_0+h_1`$, since these are the columns where the original $q$ neighbors lie. These declarations take the underlying graph counts or inequalities as premises.
* [Protected.lean](Protected.lean) proves invariance of the high graph and high degrees under a low transfer (`protect`) and the low sum invariant (`low_sum`). Given the average bound, `cap_low` minimizes total excess over the bound and changes only low degrees. The theorem `tails` proves equality of every doubled minimum tail for the prescribed degrees from the high graph and total degree sum. This applies on $L$ before adding the new rows.
* [Direct.lean](Direct.lean) checks the [shorter argument (14)](capacity.md). The declarations `nowrap` and `window` supply a missing index in a translated interval. Given nine distinct omitted labels and the two excluded core positions, `direct` proves the stronger capacity bound.

All printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`. The six declarations `triangle`, `equalities`, `bank`, `tails`, `nowrap` and `window` use just `propext` and `Quot.sound`.

## Whole graph histories

[graphs.py](graphs.py) checks the bytes of four imported Python files against the pinned parent at `fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0`. It replaces the old internal bank and its supports, checking degrees, forbidden pairs, introduced edges, promotions and weights at the relevant steps. Adjacency bit sets represent every active row. The joined clique and inactive vertices have known incidences and are handled by multiplicity. The first order also passed full symmetry checks at start and finish by bit matrix transposition.

[replay.py](replay.py) uses one shuffle of all labels per history. At every step it checks an opposite crossing covering all fresh central main slots, and all fresh central matching pairs. The deletion is checked separately. Each comparison uses a labelled weight times the central bit gated by a filtered threshold, plus twelve times the union size. Cutoffs depend on the pair and test and refer to the current position. At the larger budget there is also a raw guard. The test uses direct choices at these small orders, outside the asymptotic range (11).

| Order $v$ | Bound $b$ | Steps $T$ | Initial weight | Terminal weight | Responses |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 49,152 | 1 | 1 | 661,395,105 | 661,505,937 | 3 |
| 98,305 | 1 | 3 | 2,645,648,729 | 2,646,018,049 | 9 |
| 98,304 | 3 | 1 | 2,645,568,953 | 2,645,938,273 | 5 |

The checks covered 286 main and 286 matching reference profiles, three omissions, three overshoots, five raw guards and 22 assigned comparisons. Eight differences were positive and fourteen nonpositive. This does not estimate success probabilities for arbitrary pools.

[observe.py](observe.py) computes the complete histogram of minima by visiting vertices in descending degree order. It tested the following facts.

* Across the 17 responses, 1,560,936 incident observations saw the other endpoint, and 1,486,438 missed it. This includes multiplicities of uniform classes. The split inequalities were evaluated for all active incident cases seeing that endpoint, and a representative in $S$. The direct capacity bound passed 39,264 checks on the larger rows. For six observer classes in each run the program constructs both nested graphs including the spare edges and compares both profiles, 18 instances in total. No low transfers were required.
* Candidate masks for observers seeing both deleted endpoints covered 18,265,619,085 disjoint pair occurrences including multiplicity. This tests simultaneous availability by row unions. It does not evaluate that many separate functions. In all 17 joined-clique switch tests the uncorrected extra edge moved one minimum from $D$ to $`D+1`$. The corrected construction preserved both complete histograms and all active degrees.

[rounds.py](rounds.py) checked [the promise rule (15)–(16)](control.md) on 39 intact examples and 117 deletions across main, mixed and remainder pairs. Some bank supports survived the first round, as allowed. On 78 deletions the second round returned the empty graph. The earlier one-round rule accepted all nine tested main deletions. The isolated-clique failure follows at each order from the first degree threshold.

## The price test

[cuts.py](cuts.py) enumerates labelled graphs with one observed pair. The full positive coordinates are the central bit and the four row counts and induced counts at every degree threshold in [the price table](price.md#all-cutoffs-in-one-table). They determine the exact new profile. For every single edge addition put an arc from the old profile to the resulting profile. Reachability includes equality and allows changing realizations at an identical profile. Exactly the reachable comparisons are forced on all graph-monotone profile functions, since the reachable set from any profile is itself increasing. Coordinate comparisons alone can impose extra inequalities.

| Order | Graphs | Profiles before and after adding all filtered counts | Forced ordered pairs | Additional coordinate comparisons |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 8 | 8 | 27 | 0 |
| 4 | 64 | 38 | 354 | 33 |
| 5 | 1,024 | 206 | 6,918 | 1,161 |
| 6 | 32,768 | 1,374 | 212,880 | 57,906 |

Through order six the new profile determines the old one and the cardinalities agree, so there is no extra information at any cutoff. At order two there is no third vertex. [The seven-label separation (25)](tie.md) is therefore minimal for variation at fixed old data. It also shows a limitation even if all old functions are available. The program evaluates the positive implementation of (25) in parallel by truth tables on all 2,097,152 graphs. It agreed with the raw predicate on each graph, accepted 1,485,129, separated masks 854478 and 631246 as specified and passed all 22,020,096 single additions. Pairs are in lexicographic order from the least significant bit.

## Replay

From the repository root with Python 3.14.0, assertions enabled and the pinned sibling math checkout, use

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered
python3 -B "$d/verify.py"
python3 -B "$d/replay.py"
python3 -B "$d/rounds.py"
python3 -B "$d/cuts.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
