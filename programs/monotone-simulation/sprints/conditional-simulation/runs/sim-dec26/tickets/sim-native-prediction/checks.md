# Comparison and verification

## Related arguments

[The earlier adaptive criterion](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/prediction.md) is a sufficient hypothesis in the prior deficit proof. The present result refutes its automatic availability. That earlier proof remains valid under its stated hypotheses. [The two-stage sorts](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/overlap.md#two-stages-of-sorting) and [central interval calculation](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/bands.md#every-projection) provide the starting controls. The construction here combines a bipartite cyclic matching, different conditional laws for the different ranks of the **same** pivotal label, and a bound on every permitted noisy observation. It uses the full-cube conservation law and exact, fixed requirements. It has a polynomial-size positive implementation.

The reduction from adaptive tests to nonnegative combinations of small conjunctions of literals is standard. [Kaniewski, Lee and de Wolf, Definition 6 and Theorem 9](https://arxiv.org/pdf/1411.7280#page=6) characterize randomized query complexity in expectation by nonnegative literal degree. See also [Göös and Jayram, discussion after Theorem 2.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol050-ccc2016/LIPIcs.CCC.2016.5/LIPIcs.CCC.2016.5.pdf#page=2) on decision trees and conical juntas. We give the path calculation directly. Here each test identifies a collection with bounded **combined** support. Many tests may pass and their total expected number on the fair cube is charged. The local likelihood comparison, support cap per path and rank multiplicity are all needed for [the lower bound](ranks.md#summing-the-costs-of-all-tests).

The [new sufficient condition](aggregate.md) uses nonnegative local functions with a score guarantee only on words having many pivotal labels. The main additional step is that the contribution of a score restricts to cubes on which a new score may be used. The [cyclic application](neighbors.md) uses both a repeated test and a second nearby count to meet the fair budget. [Earlier block-length prediction](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#short-certificates-in-blocks) also handles this example since any one required OR reads just two blocks. Its structural hypothesis differs from a guarantee about noisy scores. We do not claim a larger placement bound for this particular two-block family.

Searches covered local prediction, subcube partitions, decision trees, conical juntas, nonnegative literal degree and average list size. The local graph was stale and searches lexical. The academic index reports S2AG CS as of 2026-11-10 with citing years from 2020, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. Identifier and citation lookups included arXiv 1411.7280 and both published conference identifiers. The S2AG reference lists for those identifiers were empty locally. The linked primary texts supply the comparisons. No priority claim or independent review is recorded.

## Replay

From this directory, use an already compiled Lean 4.19.0 project at the Mathlib revision below in `$mathlib_project`. A temporary shared-dependency outage had been reported in the run. The pin and required compiled imports were available for the checks on this ticket. No dependency update or restoration was performed.

```sh
set -e
python3 -B ranks.py
python3 -B neighbors.py
ticket="$PWD"
(
  cd "$mathlib_project"
  lib=".lake/packages/mathlib"
  test "$(git -C "$lib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test "$(cat lean-toolchain)" = leanprover/lean4:v4.19.0
  for dep in Data/Nat/Choose/Basic Data/Real/Sqrt \
    Algebra/Order/BigOperators/Ring/Finset Tactic/FieldSimp \
    Tactic/Linarith Tactic/Positivity Tactic/Ring
  do
    test -s "$lib/.lake/build/lib/lean/Mathlib/$dep.olean"
  done
  export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
  for module in Prediction Score
  do
    lean --trust=0 -DwarningAsError=true "$ticket/$module.lean"
  done
)
```

[Prediction.lean](Prediction.lean) proves the binomial index shift, the numerical posterior bound from its moment hypotheses and the inequality charging the passing paths. [Score.lean](Score.lean) proves the weighted count step, the forced rank inequality, a bound on an increase and its conversion to a variation bound. All seven axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`.

[The wiring and likelihood checks](ranks.md#checks) and [the cyclic and noise checks](neighbors.md#verification) report exact integer computations in [ranks.py](ranks.py) and [neighbors.py](neighbors.py). The full probability arguments, their applications and the asymptotic estimates remain hand proofs.
