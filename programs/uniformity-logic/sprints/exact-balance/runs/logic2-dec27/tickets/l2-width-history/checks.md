# Checks and comparison

WIDTH · [Projection](projection.md) · [Named observations](names.md) · [Cost](cost.md) · [Adverse controls](parity.md)

## What was checked

These are owner checks of candidate hand proofs. The underlying scans are specified by the [physical pass description](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). Both positive and negative directions use the [clock ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) and the one-isolate construction at its **actual** side. A mere reduction preserving yes sizes would give no measurement of a select instruction. The named proof uses the [earlier checked accounting and cut identity](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md#what-a-comparison-determines) and the lower bound uses the [shared-translation inventory lemma](https://github.com/amcnamara/research-complexity/blob/56de23728fc9b6a6741b4c11c5933472864c59c4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-inventory/balance.md). Their verification scopes remain separate.

[History.lean](History.lean) verifies three implications. All passed Lean 4.19.0 at trust zero with warnings as errors, Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Each declaration reported only `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | Conclusion | Hypotheses supplied by hand |
| --- | --- | --- |
| `glue` | A supported specified root tuple extends to one assignment supported on every bag. | Number parents before children. By connected occurrence, all overlap with earlier bags is in the parent. A positive separator restriction extends to a positive child tuple by the common marginal. Unused coordinates in local tuples can be filled arbitrarily, for example with idle. |
| `selectMass` | Idle plus the sum of the individual select masses equals the full exterior event mass. | On the active portion of one fixed conditioning the selection flag starts false, increases by the selected mass and ends true. |
| `noSlack` | Each positive measured edge has exact rise one with the wrap correction. | Sum over joint source, target and zero readings. Weak rise, vertical transport of first moments, first-column mass and corner mass are assumed. |

These lemmas establish neither the physical implementation nor the interpretation of conditional sums on named balls. In particular the induction that excludes a first spurious movement, preservation of copied data, cost of each reading, horizontal tie transfer, existence of a common graph for each observation in the lower example and applicability of the grouping lemma are hand arguments. No translation of the whole machine to Lean or independent confirmation is claimed.

[controls.py](controls.py) is a finite check on the relevant combinatorics.

* For counter lengths one through ten the folded visit traces totalled 86,282 ticks including 13 padding steps each. All 170,293 distinct per-trace edges were covered and each step's occurrence set was an interval. The largest bag was 115. A first test used $`12(m+1)`$ as an envelope and failed at $m=1$. Counting the two groups and initialization gives $`10m+15`$ for this trace, which the final test checks exactly. The linear estimate is unchanged.
* At two through eight stages, appending twice to the tape selected by the leading bit put all 7,168 edges in the correct incoming order. All 87,376 input-output paths together verified the $`N/2`$ per-edge congestion on their respective networks.
* For four inputs, all 65,536 edge assignments gave no solution, with 32 assignments for each single flipped equation. Testing up to three deletions checks more than the claimed quarter in this small example. On 697 observed sets the program compared 8,244 choices of defect, 1,936 immediate restrictions and 120 contained star tests by exact integer frequencies.
* Among 46,233 permutations of times for sides one through eight with a designated wrap, exactly eight passed weak rise. Every other order had both positive and negative slack. This test is on full cycles. The weighted Lean identity permits distributions on separate edges.

These tests inspect head traces, routing, finite frequencies and rank slack. They do not construct the very large universal tables or solve a marginal feasibility problem.

## Existing results and the additional argument

* [Li, Neuféglise, Torenvliet and van Emde Boas, *On Space Efficient Simulations*, CT-1989-03, p. 8](https://eprints.illc.uva.nl/id/eprint/1009/1/CT-1989-03.text.pdf#page=10), between Theorem 5 and Corollary 1, already give the time and next-visit edges and pairwise checks for a single tape. Their corollary treats space simulation on planar computation graphs. Here a common schedule fixes the positions across all legal prefixes of one multitape frame.
* [Wainwright and Jordan, Technical Report 671, pp. 7–9, Theorem 1(a)](https://people.eecs.berkeley.edu/~jordan/papers/671.pdf#page=8) give the junction tree criterion and a treewidth bound for Sherali–Adams on their binary polynomial formulation. [Kolman and Koutecký, Theorem 1.1, Section 2.3](https://kam.mff.cuni.cz/~kolman/papers/CSP-published_EJC.pdf#page=5) treat finite-domain constraint formulations. The latter is Theorem 1 in [v2](https://arxiv.org/pdf/1502.05361v2#page=4). The proof here uses direct support extension after recovering indexed record events from physical ticks. It charges the entire domain and every vertex in a bag.
* [Korhonen, v3, Theorem 1.1](https://arxiv.org/pdf/2104.07463v3#page=3) supplies the graph algorithm for the price of generating bags. The added step is recovery of a common schedule, testing all movements through the current prefix before relying on any one of them.
* [Bornstein et al., Lemma 3.1](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/phrensy/pub/papers/BornsteinLMSY97.pdf#page=16) use the same input-output congestion for butterfly bisection. [Thapper and Živný, v2, Theorem 7.1 and Lemma 7.4](https://arxiv.org/pdf/1606.02577v2#page=35) construct locally consistent laws for their equations. [Theorem 4.1 on read-once branching programs](https://logic.pdmi.ras.ru/~dmitrits/papers/tree_width.pdf#page=7) is about representation of satisfiable parity formulas. Here the moving defect on an inconsistent system comes from the [earlier stream construction](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#moving-one-parity-defect). The new test implements a deterministically routed butterfly with padding and activation choices that preserve every movement. This permits the lower bound **inside** the schedule promise.
* The [recent early-time measurement](https://github.com/amcnamara/research-complexity/blob/d966b9d680fa55d063f935f24d5848f1711fc31f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-choices/phase.md#a-finite-test) has a numerical separation premise and uses multiplier strips on the original ordered observations. The [column method](names.md) changes the observed information and obtains times at all rows by a sign and unit-mass argument. It gives no verdict on the earliest or cheapest time measurement from an unchanged preorder.

I searched the program, historical, formal, public and paper indices for computation graphs, consecutive tape accesses, tree decompositions, marginal consistency, parity width and butterfly routing. The historical index and its vectors were stale. The formal search returned, among other things, junction factorization from a global Markov law. Support extension here starts with separate local laws.

Academic metadata searches included treewidth and Sherali–Adams, Turing machine computation graphs, butterfly treewidth, Tseitin treewidth and single-exponential treewidth approximation. I queried references and citing records in both directions for preprints 1502.05361, 2104.07463 and 1606.02577 and their [CSP](https://doi.org/10.37236/5474), [treewidth](https://doi.org/10.1109/FOCS52979.2021.00026) and [relaxation](https://doi.org/10.1137/16M1079245) publication identifiers, plus the [butterfly](https://doi.org/10.1007/s00224-001-1026-2) and [branching program](https://doi.org/10.1007/s00224-020-10007-8) identifiers. I sampled the linked titles and inspected primary statements separately. The local snapshots were S2AG CS v2 of 10 November 2026 with CS citing years from 2020 and abstracts from 2018, arXiv 316 through 25 December 2026 and Crossref links to arXiv of July 2026. Older reports were poorly covered. Several publication records had no reference edges. I did not reconcile all editions. Priority of the combined deductions remains open.

## Replay

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-history
git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$here/History.lean"
)
python3 -B "$here/controls.py"
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
