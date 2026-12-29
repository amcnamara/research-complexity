# Reproducible checks

[Actual histories](histories.md) · [Order tables and varying cuts](frontiers.md)

## Finite rectangle implication

[Histories.lean](Histories.lean) uses the pinned Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In the repository, using the prebuilt package search path of this checkout, run

```sh
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-correlated-projections
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/Histories.lean")
python3 -B "$ticket/controls.py"
```

Both `Histories.shrink` and `Histories.bound` report `propext`, `Classical.choice` and `Quot.sound`. The first establishes the product restriction lemma with integer thresholds. The second proves the iterated area bound with factor $`(s^2)^K`$, given covering ordered tests of length at most $s$, separation by test side within each row and a cap on row-constant rectangles. Coverage from the last bit, separation by the first drop, the affine cap, the graph, all physical and asymptotic implications and the matching argument remain hand proofs.

## Computation

[controls.py](controls.py) is independent of the Lean code. It performs the following finite tests.

* It checked all 65,535 nonempty supports in dimension four for [the probability calculation](interface.md#a-necessary-interface-cost).
* In dimension three a raw protocol passed the 392 opposite comparisons. It sends all coefficient and offset indicators and detects different affine descriptions. It has seven histories per point. It works on the exact test only. Every nonempty row subset was checked for the affine area bound by grouping columns by their restrictions.
* In two one-digit blocks with two parity rows the joint parity table agreed on all 65,536 masks with the upward closure of full witness masks. The table accepted 9,543. The masks vary all four markers, both permissions for input one at every coefficient and both final pin permissions, keeping the input-zero tuple present.
* The activity decoder retained exactly the intended live values among 512 local odd choices. On the three-dimensional cube the script tested all 4,096 edge-marking strings, giving 108 distinct matchings. For each of 182 balanced ordered cuts it verified the joint probabilities on a greedy edge packing and tested endpoint agreement after mixing every pair of matching assignments.

These controls do not instantiate the physical expander, prove growth, or give an independent review.
