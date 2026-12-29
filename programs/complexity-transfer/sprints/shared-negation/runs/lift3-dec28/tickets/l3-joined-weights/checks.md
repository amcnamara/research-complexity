# Verification of the prefix update and the transfer

**WINDOW · circuit · author checks.** The [supplier proof](supplier.md), [transfer](transfer.md) and [two reductions in size](packing.md) are hand arguments. Here are the verified pieces and the scope of the adverse tests. Independent verification is open.

## Reproduce

From the checkout root with Python 3, Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights
for f in "$d"/*.py; do python3 -B "$f"; done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for f in "../$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f"
done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## What Lean checks

[Rows.lean](Rows.lean) proves the pointwise table bounds for the [include update](supplier.md#changing-the-auxiliary-columns-in-a-single-step). Coordinates take values in a commutative additive group. The old map and the label map are additive and the ambient subgroup restricts the supported positions. A complete row below the true table is forced to be a single actual vector when the label map is injective on the kernel. Addition preserves the upper bound **even at a colliding label**. Each single flag only needs a witness in its coordinate. It is the later whole-vector read that requires injectivity. The chain lemmas add arbitrarily many terms with assumptions on just the names actually used. They visit the list after the first term in reverse order, which can be the circuit order.

For `transitionUpper` and `transitionLower` fix one destination flag, including its new label. Choose $z$ in the Lean statement to stand for the pair $`(\lambda,c)`$ in the hand argument. Its list contains the active column names of (7) after the initial term. The reader checks the old auxiliary zero condition, the new equation, the label and the specified flag after replacement. Its only specification is agreement on exact vectors. Behavior on colliding rows can be arbitrary. All readers require complete source rows. Presence can be taken as the OR of the two flags at the first coordinate, since the coordinate set is nonempty. Indeed on a true table these flags give exactly presence. For an upper bound any asserted coordinate implies true presence, and on the exact layer all true flags survive. This convention also works when suppressing incomplete rows.

Here is the quantifier order that the two lemmas verify.

1. For each old list and label map, OR over new values and source labels. Then take a strict majority over old maps. Then OR over old lists. If the resulting bit is high, a true old vector passes the test for some old list and choice. Different votes need not exhibit the same vector or choice.
2. For a required bit, it suffices that a single onto old list has exact source tables and the old vector for the chosen new values passes the test. The majority and outer OR retain that bit. In both directions each list may have its own good majority.

[Lift.lean](Lift.lean) proves the vector identity behind changing lists, for a nonempty list of summands with repetitions. The leading term absorbs the freedom to choose any prescribed total in the required fiber. In `replaceAux` the map `erase` puts zero in the old auxiliary coordinates. The remaining terms sum to the negative increment, which equals the increment over the binary field. The last equation is a separate predicate.

[Residues.lean](Residues.lean) checks the live range, exact count at the guessed layer, uniqueness modulo $g$, the source count with a guarded arc of either kind, kernel budget and exponent calculation. [Grid.lean](Grid.lean) checks the choice of a winning guess on a feasible input and rejection of all guesses on an infeasible input from the required majorities alone. Its suffix lemma needs the starting guess to be on the grid. For example with $`g=16`$, $`n=64`$, $`R=r=1`$ and an off-grid start $`q=15`$, the large-dimension inequality holds with equality. The last eligible grid point is zero, below that start. An initial statement missing grid membership failed. The implemented guesses are grid points throughout.

All 27 statements print their axioms.

| File | Uses `propext` only | Adds `Quot.sound` | Adds both `Quot.sound` and `Classical.choice` |
|---|---|---|---|
| Rows | — | `sameFiber`, `readRow`, `addUpper`, `addLower`, `voteLower`, `emitUpper`, `emitLower` | `vote`, `voteUpper`, `chainUpper`, `chainLower`, `transitionUpper`, `transitionLower` |
| Lift | `joinedSound`, `joinedExists`, `joinedExact`, `replaceAux` | — | — |
| Residues | — | `lowerExact`, `kernelBudget`, `exponent` | `rangeOfCounts`, `residueUnique`, `guardedArc` |
| Grid | — | `roundDown`, `suffix`, `accept`, `reject` | — |

The instantiation with binary vectors, positive equality and parity gates, induction over prefixes, random choices, error estimates, simultaneous fixing, size count, graph and lower-bound application remain in the written argument. There is no end-to-end formal circuit theorem.

## Adverse tests

* [toy.py](toy.py) checks the actual flag operations on the [four-position fixture](stress.md#where-each-internal-check-matters). All ten masks at the two weights agree with the truth sets, four positives and six negatives. The script checks 6,930 intermediate tables and sees 41,241 nonunanimous row votes. The failing label maps are just the constant on 168 checks, the first quotient and constant on 12, and the other quotient and constant on 18. At the saturated failure two maps vote to accept the low guess and all five reject the exact guess. One cannot trust a single arbitrary label map.
* [change.py](change.py) isolates the opposite risk, loss of a true vector. Use real columns $`0,e_1,e_2`$ in that order, a zero third equation, target $`e_1+e_2`$, exact labels and one auxiliary column equal to $`e_1`$ or $`e_2`$. The second list loses the target at the first step and the first list loses it at the second step if each can only use its own history. Both miss every real solution at the end. With changes, each destination list contains every true vector at every step and ends with both real vectors, encoded as $6$ and $7$. This test measures the specific list update. It gives no lower bound for other algorithms.
* [routing.py](routing.py) checks 9,331 input and anchor pairs through nine positions, comparing entire histories under guarded residue routing with separate counts. It covers 7,684 wraparound inclusions and 25,878 other inclusions. Guards block 1,941 possible copies of a wrong old count. For example at four positions with bits $0111$ read from the least significant end, width and anchor both two, at prefix two the live count two shares residue zero with the previous live count zero. An unguarded skip would copy that zero history. An initial test also sought a wrong inclusion when the current count is positive and the new bit high. There can be none. The old prefix has at least $`w-1`$ ones and its suffix has at least $`a-w+1`$. The test now asserts that implication.
* The same script checks the bottom-coordinate [failure family](stress.md#a-simultaneous-family) at widths two through eleven, with 1,023 lower masks and 21,503 retained-count checks. It also checks 27,730 instances of the integer estimates on kernel dimension, label exponent and failure probabilities through $`u=250`$. These are diagnostics. The existence of full matrices and all-order inequalities is proved separately.

All Python data are small fixed structural examples or arithmetic checks. No measured running time is used in the physical gate bound.
