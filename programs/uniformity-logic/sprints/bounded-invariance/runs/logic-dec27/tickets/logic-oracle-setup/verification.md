# Proof coverage and replay

**Candidate for independent review.** The [first proof](setup.md), [linear variant](linear.md) and [fixed-oracle converse](quantifiers.md) are mathematical arguments with partial Lean coverage. The oracle varies with the prescribed growth rate. The first and linear layouts are alternative constructions. All inspectors and sources within each construction use its single oracle. [Priority](prior.md) remains open.

## Reproduction from the repository root

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-setup
python3 -B "$d/checks.py"
python3 -B "$d/weighted.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean || exit 1
  lean --version
  for file in Setup Layout Weighted
  do
    lean -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
```

Use the Elan toolchain pinned by `lean/lean-toolchain`. All three files passed on Lean 4.19.0 with warnings as errors. They import `Std.Tactic` only.

## What Lean checks

* [Setup.lean](Setup.lean) represents a capped deterministic computation by a query tree, including a timeout result. Fixing the choices on one nondeterministic branch gives another tree. `reserve` checks the aggregate list budget and fresh raw choice. `step` proves the lexicographic count argument and preservation of all bits at equal rank from the selected branches and protected paths. `Chain.plateau` samples at stride $2w$ and `Chain.diagonal` proves the wrong extreme or simultaneous timeout alternative. The post-insertion times are $`2m-3-4j`$ starting at $`j=0`$. The room hypothesis $`4D(2w)+4\le m`$ follows from $`16Dw\le m`$ and $`m\ge 8`$. The proof takes the finite chain and its protection, witness, width and size hypotheses as inputs.
* [Layout.lean](Layout.lean) checks the quadratic layout. `Slot.injective` recovers the pair of horizon index and integer description from the address. `Slot.cost`, `Slot.visible` and `Slot.previous` verify the numerical bounds, including the truncated last layer. Recovering the underlying description uses its leading one. `Signals` starts with monotone finite signal times later than their stage numbers. It proves the growth, delay and clock inequalities for the converse. Existence and simulation of the ordinary generator are proved on paper.
* [Weighted.lean](Weighted.lean) verifies the wider packing inequality for the linear variant. To instantiate `Grid`, put each eligible long slot in row $`L-L_0`$ and column $`v=\lfloor(k-z)/B\rfloor`$. Use its height as a list item, with repetitions for distinct slots. Each group has size at most $`B2^L`$ and heights at least $`z+B(2L+v)`$. Empty groups are allowed, and $`K+1`$ rows and columns suffice. `ratio` and `band` bound a single slot and a group. `half` proves the finite double sum estimate using natural numbers. `advance` concludes strict increase when the score gains one minimal-height weight up to losses covered by the grid. The argument that the grid contains every falling slot for any two completions with the same short table is on paper.

For `#print axioms`, `SetupClock.step` and all five printed `SetupWeighted` results reported `propext` and `Quot.sound`. The other three printed `SetupClock` results and all eight printed `SetupLayout` results also reported `Classical.choice`. No additional axioms were reported.

The files do not formalize the underlying machine model, the compilation or printing costs, the infinite recursive oracle construction, the asymptotics, or the conversion from actual runs to the finite hypotheses. In particular the conditional finite diagonal theorem alone is insufficient to conclude the oracle separation.

## Finite tests

[checks.py](checks.py) passed 52,173 basic slot round trips across three growth rates, 402,480 description, first-time and bound triples, five symbolic scale tests and 327,936 ordered pairs of abstract tables. The address tests include every index within the small range, with no discount for a code containing bits of its intended bound. The small-horizon tests charge even an unused upper endpoint as an upper estimate. The scale tests manipulate exponents without constructing the enormous markers.

The adaptive example examines 512 paths per step across 128 descending insertions. Four changes of the summary vector caused four individual bit drops in total. The total true count decreased once. A constant piece lasted 45 insertions. The test checks that a negative raw probe is preserved, every loss has an earlier cause, and paths agree at unchanged steps. Ten mock stages also test the delayed signals with nonmonotone witness sizes.

[weighted.py](weighted.py) passed 197,757 linear-layout address tests, including 161,718 outside the original $`k\le b`$ range. It checks 4,706 upper envelopes for the loss using all hypothetical codes at minimum height. Of 7,040 admitted changes in a small abstract table, 1,728 kept the short table fixed and 884 of these included drops. A three-table excursion checks that a short table can return while the long score increases between its two appearances.

The finite predicates and tables are synthetic. They check the combinatorics and query lengths without claiming that these predicates fit particular short codes. The scripts do not execute the full recursive construction or test asymptotic complexity empirically.

## Decision for further review

First check the same-step protection argument against a proposed inspector that uses negative replies and descriptions carrying some of the bound. For the linear variant, compare **nonadjacent** completions with the same short table. For the converse, allow a completely different inspector for each slow function and check that the delay is measured at the compiled length.

A distinct remaining question is whether one can obtain $`O_g(2^{Lg(L)}+n)`$ on empty sources, keeping the same separation and an absolute coefficient of $n$ across descriptions for fixed $g$. The earlier computable-setup example has the absolute coefficient. The present linear coefficient can grow with the description. With height near $`\max(a(L),k)`$, a large $k$ can eliminate the delay $`h-k\ge 2BL`$ needed in the loss estimate. This identifies a limit of this proof, with no impossibility claim about other layouts.
