# Verification record for the Hall schedule obstruction

**Status.** Hand proof, with finite tests and five local Lean lemmas. The [schedule decision](schedule.md) and all new extensions need independent review. The earlier [one-shape check](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) and the [common completion estimate](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md#the-same-completion-across-many-wires) are inputs. The comparisons to earlier growing-deletion results use their published statements. This ticket supplies no second verdict on those proofs.

## Finite replay

From the repository root, using Python 3.14.0 and the standard library, run

```sh
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/replay.py
```

The [script](replay.py) checks assertions and prints

```text
full permutations and partial histories (720, 8640)
shore pairs, prescriptions, moments (180, 924, 1048)
frozen comparisons 256
long intervals 153
scattered lists, injected steps, negatives (15, 10800, 54000)
side, intervals, injected steps, negatives 8 (646, 720, 3600)
side, intervals, injected steps, negatives 9 (1394, 720, 3600)
side, intervals, injected steps, negatives 11 (4243, 720, 3600)
```

* For (2) the histogram of full permutations is constant with the deficient rows confined to four of six positions. Exposing a uniform matching on the two sampled shores and completing it uses **all** columns. Restricting both shores at once could bias the histogram.
* For (9)–(12) the law on pairs of shores of sizes three and two uses a joint congruence filter including their intersection. The checks compare every unbalanced prescription with its balanced extensions where possible. They test moments of orders one, two, five and 100 against the product bound before exponential relaxation. The calculations use exact rational arithmetic. The law is a finite control, without any claim that it has the asymptotic densities in (10)–(11).
* For the even and odd transcript cuts the test enumerates every comparison word and input on a four-input example with three dependent NOT gates. It also checks that the reconstructed cuts are increasing.
* For (14) every pair of endpoints is tested at three ambient sides with two anchored rows and two panels of two rows. The script compares the existence of a filler count with the three inequalities, obtaining 6,283 feasible intervals. It separately checks (15) in 153 nonvacuous cases at side 16.
* For (16)–(17) the interior at ambient side 15 is $`[43,141]`$ and the spacing is 32. The 15 lists exhaust all four-weight choices with that spacing or more. For each list the script tries every injection of four rows into six columns and each panel step. It checks exact weights, containment of the negative in the current board, containment of the next board in the injection test, and a fixed reserve completion. Negative counts include repetitions from different histories.

These tests check the combinatorial maps and arithmetic, without inferring circuit bounds from small examples.

## Lean coverage

Use [Panel.lean](Panel.lean) as a standalone file in a Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with `leanprover/lean4:v4.19.0`. From the research root, with `MATH_WORKSPACE` pointing to a Lake project with that dependency, run

```sh
file="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/Panel.lean"
(cd "$MATH_WORKSPACE" && lake env lean -t0 -DwarningAsError=true "$file")
```

All five declarations in namespace `HallPanel` compiled. Each `#print axioms` returned `[propext, Classical.choice, Quot.sound]`.

| Declaration | Scope |
|---|---|
| `productBound` | One draw in (12), assuming subset incidence bounds for all subsets of the previously exposed vertices. |
| `iterate` | Product of conditional upper bounds for a finite tree with a history invariant. The choice of state and verification of the one-step hypotheses are on paper. |
| `filler` | Feasibility in (14) for an integer count with lower and upper limits. |
| `greedy` | More than $`jg`$ integer positions yield a decreasing list of length $`j+1`$ with gaps at least $g$, used with $`j=2t-1`$ in (16). |
| `nested` | Two spaced weights with ordered active counts differing by at most the spacing yield exact nonincreasing exterior counts in range, used in (17). |

The spread estimate for permutations, closure, circuit steering, laws of exposed histories, asymptotic estimates and price comparison remain mathematical arguments.

## Source comparison and priority

The nearest comparisons I found are as follows.

* [Kardeş, Lemma 5.1, v1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) gives a positive implementation of a clipped band. Its thickness price is an upper bound. Equations (14)–(18) instead test the cost of actually answering selected weights.
* [Sheshadri, Theorem 17, v2, p. 30, (35)](https://arxiv.org/pdf/2608.07611v2#page=30) charges an increasing transcript on an OR of disjoint blocks by conditioning on their common prefix. Here successive injections on a single board reduce the set of available columns for future rows. The negative distribution and the cut are chosen on the remaining columns. The conditional zero proof needs a second application of permutation spread to label members.
* [Fathi, A Computational Analogue of Arrow’s Theorem](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf?download=1), Lemma 7 and Theorem 9 on pp. 8–10, give transcript cuts and addition on disjoint ballots. We use the integer word in place of its index among attained words. Lemma 29 and Theorem 30 on pp. 21–22 concern truncation and selecting a split by actual costs with a size parameter chosen from that split. This distinction matters for the remaining all-length question.
* In the same text, [Proposition 89 and Theorem 90](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=82) constrain positive access to a score with a weight sandwich. [Theorem 104](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=94) charges several score calls for full matching. Our positive decoder needs no weight sandwich. It permits many increasing bits with separate size and NOT budgets, but the entire cone of each bit must qualify. [Lemma 106, Corollary 107 and Theorem 108](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=96) are the closest selection comparisons. The first two use monotone tests with a variable square. The last concerns layer variation in a circuit for the whole predicate. The proof of (16) allows arbitrary behavior outside each test's own weights.
* The [earlier interval classification](https://github.com/amcnamara/research-complexity/blob/e88fa28ab5b55ae32027882a0e62939eab948256/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-045058-alignment.md#statement) uses external bounded-degree matching for its converse, polynomial size in the board side and bounded NOT count. It handles different scales and a stronger hardness premise. No such premise enters the current obstruction.

For reproducibility the Fathi PDF consulted had 245 pages and SHA-256 `45d5ef2ff93d7d3ee5ed7b8c8db35dd3ceea352d321aad378d9ee7d0eec6236c`. I checked the shared program index and earlier matching and negation records, used terminology and semantic searches, inspected the primary texts and checked the offline academic graph in both citation directions. Search keys included `2612.00464`, `2608.07611`, `10.5281/zenodo.25582128` and `10.1016/j.ipl.2003.10.003`. Coverage includes arXiv metadata through 25 December 2026, the 10 November 2026 S2AG computer science snapshot and the July 2026 arXiv citation source. The local citation lookup did not resolve all editions of Kardeş or Fathi. An unrelated quintic-forms hit for `2608.07611` in the citation data was excluded using the actual preprint. Additional web searches on weight selection, matching and few negations give no completeness guarantee. Priority remains open.
