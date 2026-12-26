# Verification and earlier arguments

## Reproduction

Run from this ticket directory with an already built Lean 4.19.0 project in `$mathlib_project` at the pin below. The shared Mathlib dependency had been reported unavailable during a restoration. No restoration or dependency resolution was attempted here. The pinned revision and compiled imports were available at the checks of these files. No check below depends on an unverified replacement.

```sh
set -e
for script in spike bands pairs deletions overlap prediction
do
  python3 -B "$script.py"
done
ticket="$PWD"
(
  cd "$mathlib_project"
  lib=".lake/packages/mathlib"
  test "$(git -C "$lib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test "$(cat lean-toolchain)" = leanprover/lean4:v4.19.0
  for dep in Data/Fintype/Powerset Data/Finset/Attach \
    Algebra/Order/BigOperators/Group/Finset Data/Real/Sqrt \
    Algebra/Order/BigOperators/Ring/Finset Tactic/Linarith Tactic/Ring Tactic/Positivity
  do
    test -s "$lib/.lake/build/lib/lean/Mathlib/$dep.olean"
  done
  export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
  for module in Deficit Deletions Overlap
  do
    lean --trust=0 -DwarningAsError=true "$ticket/$module.lean"
  done
)
```

All seven printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.

| Evidence | Scope checked |
|---|---|
| [Deficit.lean](Deficit.lean) | Patching the three projections and the bound of two thirds |
| [Deletions.lean](Deletions.lean) | The scalar distinct-loss bound, matrix estimate from row and column bounds, and three-bias pattern comparison |
| [Overlap.lean](Overlap.lean) | The likelihood estimate when a flip is necessary and the sum with total comparison mass at most one |
| [pairs.py](pairs.py) | 92 three-input maps, 651 significant families, 2,496 triples and 2,656 four-bit resampling tests |
| [deletions.py](deletions.py) | 5,888 conjunctions and 11,500 high cases from those maps, plus 16,376 two-block entropy comparisons |
| [overlap.py](overlap.py) | 21,888 noise comparisons and seven sizes of the matching construction |
| [prediction.py](prediction.py) | Integer tail comparisons for 511 odd block sizes in the adaptive example |
| [spike.py](spike.py) and [bands.py](bands.py) | Pattern and count tests for the two threshold constructions through block size 2048 |

The hybrid entropy checks in `deletions.py` have tolerance $`10^{-10}`$. The remaining inequalities in the finite enumerations use integer comparisons. Printed logarithms and ratios are for orientation. Lean does not certify the entropy arguments, asymptotic deductions, native reduction or circuit costs. Those are hand arguments. No independent review is included.

## Comparison with earlier work

* [Göös, Pitassi and Watson, §3.3, Lemma 3.5](https://courses.cs.washington.edu/courses/cse599i/24sp/papers/GoosPitassiWatson_2020_journal.pdf#page=7) give a density-restoring partition. [The earlier pivotal argument](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md#one-scale) uses a single branch of pattern fixes. Here [the bands](bands.md) test the cost of fixing and comparing at one support scale. [The profile](deletions.md) avoids such fixes by paying for a succession of comparisons along one chain of exposures. The pair and overlap results do use fixes.
* [Gavinsky, Lovett, Saks and Srinivasan, Corollary 2.8](https://arxiv.org/pdf/1205.1478#page=5) give the relative entropy form of Shearer's inequality. [The pair calculation](pairs.md) applies that principle to projections of three incompatible derivative events. The repetition bound counts inputs shared by two output positions under the same insertion. The theorem on read-bounded families alone would need a bound on how many predicates each input enters.
* For earlier coding bounds see [the source comparison and derivation at fb40f758a](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/result.md#verification-and-comparisons) and [the block predictor at 549e5a48a](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#counting-many-pivotal-labels). The latter supplies the upper bound on the exceptional fraction for [two stages of sorting](overlap.md#two-stages-of-sorting), even though the large-overlap cover test fails there.
* [Gurumukhani, Künnemann and Paturi, Conjecture 2 and Theorem 3](https://arxiv.org/pdf/2412.20493#page=3) consider extremal counts at the minimum allowed weight. See also [the width-three theorem, Theorem 1.4](https://arxiv.org/pdf/2601.04072#page=4). A block of all central counts resembles the threshold examples. Our family may contain many weights, and a positive fraction of present labels may be nonpivotal. Our tests use a common monotone representation with a global bound on the number of changed outputs. No general bound for arbitrary growing-width CNFs follows.

Program, historical and public comparisons used pivotal counts, conservative maps, sorted blocks, isolated directions, density restoration, threshold counting, sensitivity and read-bounded families. The local search was lexical and the historical index was stale. The local academic coverage includes S2AG CS as of 2026-11-10 with citing years from 2020, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. Checks included the preprint and journal identifiers for read-bounded families and the reference list for the width-three preprint. Linked primary texts govern theorem scope. Priority remains unresolved.
