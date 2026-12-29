# Scope of verification

The proofs combine hand arguments with the following checks by the author. There is no independent review claim.

## Lean

[replay.py](replay.py) compiled the eight modules with Lean 4.19.0, the repository toolchain, trust zero and warnings treated as errors. It builds the modules in a new temporary directory and uses the sibling mathlib build. The printed axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

| Source | What is established |
|---|---|
| [Pairs.lean](Pairs.lean) | `retain` proves that at least one third of the matching distinct pairs stay matched after any next split with the stated slack. It counts ordered pairs, twice the unordered count. `triple` supplies three indices with the same column. |
| [Box.lean](Box.lean) | `run_iff`, `historyBox` and `historyCount` identify the product of possible latent choices after any adaptive vector of replies in the local model. `independent` gives the counting identity for events on disjoint factors. |
| [Loss.lean](Loss.lean) | `centered` and `secondMoment` sum the conditional variances. Given the displayed mean and product hypotheses, `oneLoss` bounds the chance that fewer than $Z/18$ remain by $324/Z$ at a step with $Z$ survivors. |
| [Lower.lean](Lower.lean) | `agree` and `pivots` give the adaptive trace and weighted error bound when changes affect a single record each. `countPairs` transfers a collision for at least half the latent samples to an error count on the full product. `exponent` checks the exponent $`62t^3`$. |
| [Mark.lean](Mark.lean) | `propagation` characterizes reachability of a mark in the triangle. `tapsInCone` and `exponentUpper` count the relevant positions. `spareUnique` gives the sole missing pattern of spare values conditional on parent bits. `trialTail` bounds the number of fair sequences with too few successes. |
| [Seeds.lean](Seeds.lean) | `heavy` bounds the mass of a specified set of heaviest seeds, `majority` proves correctness under the mass condition and `goodList` proves the finite union bound used for public lists. |
| [Closure.lean](Closure.lean) | `stepKnown` proves forward closure and agreement of the restricted observations for a mutuality test. `slots` bounds the number of named slots in one prefix bucket under joint use two. |
| [Peeling.lean](Peeling.lean) | `nested`, `trimmed` and `afterExit` prove the decreasing sets, the fixed coordinates on the trimmed mutual path and the bound after leaving the resulting face. `splitTest` characterizes separation of two essential inputs by the grouped truth table. |

The [whole-observation proof](whole.md#counting-placements-for-an-adaptive-tree) applies the box calculation with one factor per private set. After fixing outside pairs and a history, reconstruct outside replies and earlier choices by induction. Before the block is selected, each reply inside it reads only its designated factor. The mask can use all earlier replies. The two taps of one survivor define an intersection on two factors, disjoint from the factors for any other survivor. These facts supply the hand translation to the two product hypotheses in `oneLoss`. The bounds across stages, the consistency of the selected triples, the actual layouts, the lower bound from the earlier deterministic proof, the sampling estimates, cost conversions and final asymptotics remain hand arguments. The formal results do not on their own certify the full theorems.

## Finite checks

* [physical.py](physical.py) obtains `instances.py` and `edges.py` at [the parent ticket](../bit-binary-uses/coverage.md) revision `cf15e77f64cc51babab082a306d1ecd6664875d9` by `git show`. It checks both colours on the first proof scale $`(k,n)=(1,4096)`$ and smaller test layouts $`(2,32),(3,64),(4,128),(5,256)`$. All 680 map-bit runs classified the records and recovered the full vertex, with maximum trial count divided by $n$ equal to $6.765625$. The 25 incorrect whole-colour replies all matched the predicted absence of an initial mark in the final layers.
* The same file verifies a two-probe adaptive history against both physical completions, including arbitrary bits outside the path. The three candidate blocks each have 64 indices, with private sets of size 16, at $`(k,n)=(2,4096)`$. This tests the selection rule with reduced constants outside the proved range $`t\le k/6`$. It gives no empirical estimate of the tiny distributional lower bound.
* [finite.py](finite.py) checks 7,679 two-class splits with minimum retained fraction $1/3$. It enumerates 50,625 choices of four private pairs on six-element sets with three adaptive masks. The 2,550 nonempty histories including intermediate histories all have the predicted product counts. It also tests 96 conditional spare patterns and the trial tail through 220 trials.
* [relabel.py](relabel.py) checks eight simultaneous permutations at four scales, including $`(1,4096)`$. It uses ordered tables after sorting the permuted names. It tests the public partition, guard-copy disambiguation and printed reconstruction, counting requested name digits with reuse. Both endpoint colours and all full words agree.
* [peeling.py](peeling.py) tests 7,680 single-probe membership decodings after splitting and 720 whole-resampling probabilities on binary records with four possible names. At width two it checks all 31,504 ordered pairs of maps with the joint budget, including 23,936 with ignored arguments. It examines all simple mutual segments from each start up to termination or repetition, with 3,209 valid distinguished sources and 544 observed face exits across depths. It checks the surviving counts on six clock descriptions. No asymptotic assertion rests on these sizes.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-depth
python3 -B "$d/replay.py"
python3 -B "$d/physical.py"
python3 -B "$d/finite.py"
python3 -B "$d/relabel.py"
python3 -B "$d/peeling.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
