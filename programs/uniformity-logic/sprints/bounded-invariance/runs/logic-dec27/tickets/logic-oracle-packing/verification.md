# Verification and replay

Run from the repository root. The files use only Python's standard library and Lean's `Std.Tactic` at the repository's Lean 4.19.0 pin. The ticket's starting revision was `7afd23c708ec414d551f5ccc0daeb85e2bc2c337`.

```sh
set -eo pipefail
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
d=$p/tickets/logic-oracle-packing
old=917c07679082c4263cfe77982e199af5b9dc20a6
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Transfer.lean"
  "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Selection.lean"
  git show "$old:$p/tickets/logic-oracle-slack/Delay.lean" |
    "$HOME/.elan/bin/lean" -DwarningAsError=true --stdin
)
git show "$old:$p/tickets/logic-oracle-slack/checks.py" | python3 -B -
```

## Lean coverage

* [Transfer.lean](Transfer.lean) proves the index gap, both strict margins, and the implication from the additive time bound at **any** simulated acceptance to the correct side of the query window. The hypotheses are ordered, nonempty integer windows with consecutive intervals disjoint and the given error bound. The threshold $`n\ge2C`$ suffices for the indices used in [realization.md](realization.md). A separate low-bit-first list model proves termination, exact cost and target error for the countdown. Its charging rule gives two steps per trailing zero plus two for a successful decrement, and width plus one at the final scan.
* [Selection.lean](Selection.lean) proves simultaneous selection by summing row counts over the list of interior bins. For `chooseLow` use $`k+1`$ rows, $`u=4(k+1)`$, $`B-2`$ interior bins and the deterministic load bounds. For `chooseUncovered` the supplied hypotheses are disjoint event masses summing to at most the cube size and a bound on the number of points in a union of translated copies. The exclusion indicator is zero or one. Under these hypotheses the lemma finds a common survivor.
* The same file gives an integer alternative to the exponential estimate for translations. If $U$ points remain and the event occupies at least $1/p$ of the cube, each remaining point belongs to exactly as many translates as the event has elements, by bijectivity of translation. Thus the total incidence over shifts times $p$ is at least the number of shifts times $U$. The lemma `someLarge` finds a shift hitting at least $U/p$ of the points. Choosing such shifts gives $`U_i+pU_{i+1}\le pU_i`$. The lemma `covered` shows that from $`U_0\le2^b`$ this recurrence reaches zero within $`(b+1)p`$ shifts. Here $`b=b_r\le k^2+k`$, $`p=k^4`$ and $`(b+1)p\le k^7`$ for the chosen range. Repeat shifts if necessary.
* Both files passed with warnings treated as errors. The printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. [The correction](correction.md) reports the replay of the closed revision separately.

The files check finite statements. The oracle semantics, uniform compiler, simulation overhead, incidence hypotheses, hierarchy bounds, diagonal stages and asymptotic estimates are arguments in prose. No class inclusion or independence result is claimed as formalized.

## Finite computations

[checks.py](checks.py) printed the following counts with assertions enabled.

```text
delay recurrence, upper and leading-term gap 4608
countdown traces and charged band tests 4095 13500
parallel control slots, including block changes 65536
translation and greedy halving tests 255
small menu, equal full-array entries and adjacent ambiguous cuts 1081608 44
distinct formula addresses, exact inspector cases, slow fallbacks 16032 8928 4675
adaptive comparisons, reserved raw words, surviving lengths 182656 576 [10, 21]
```

The delay checks expand coefficients up to degree 144. Head traces cover every padded counter of width zero through eleven. The band test uses disjoint windows with varying positive and zero radii. The parallel test subtracts the exact fourth-degree elapsed time and checks the residual wait through the first 65,536 slots. Translation tests enumerate every nonempty event on three bits.

The deterministic test uses a small explicit menu and scaled blocks, including concentrated reports that force rejection of the first interior bin. It compares all horizons up to a quadratic cap within shared rank classes. The address tests check decoding, noncollision, write cost, availability probes, exact verdicts and the eligibility of all slow fallbacks. The final test fixes a scaled marker space and one variable monotone row, reserves all raw probes under each possible good table, and compares the resulting adaptive transcripts on the remaining candidates for every bound in the block. These computations test finite invariants. They do not run the unbounded oracle construction or decide any complexity assumption.
