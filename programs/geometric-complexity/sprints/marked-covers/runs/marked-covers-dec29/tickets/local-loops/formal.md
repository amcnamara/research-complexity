# Formal coverage

Run from the repository root. The directory change selects the repository toolchain in `lean/lean-toolchain`.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops
(cd lean && lean "../$ticket/Elimination.lean" && lean "../$ticket/Penalty.lean")
```

Lean 4.19.0 (commit `6caaee842e94`), using `Std`. All five `#print axioms` calls gave `[propext, Classical.choice, Quot.sound]`. No proof holes.

* [Elimination.lean](Elimination.lean) proves both word eliminations from [the routing proof, Section 1](routing.md). Group laws are explicit hypotheses. Each relation starts with a conjugate of one signed pivot letter. The other letters admit arbitrary signs, conjugators and repetitions within the allowed index range. Start reading the punctured sphere at the distinguished boundary circle. `exteriorMeridians` takes the remaining indices strictly larger. After passing to the graph group and imposing the new slopes, start each relation at its non-tree edge. `filledTrivial` takes the remaining indices strictly smaller and assumes normal generation by the named loops. An empty generator list is allowed. The proof works in two different groups, as required.
* [Penalty.lean](Penalty.lean) proves the discrete steps of [the face and signed-score argument](family.md). `zeroPenalty` identifies independence exactly. `repair` produces an independent subset of the selected weighted vertices with loss at most the number of edges induced on the full support. `sameBounds` identifies all natural upper bounds on the binary weighted stable-set scores with those on the signed scores, writing subtraction on the other side of the inequality. This suffices for the maxima since the empty support scores zero and every score is integral.

The topological sources of the presentations, the marked triangulation, the monodromy calculation, the graph hierarchy, the convex hull and formulation deductions and the external lower bound are outside these Lean statements. The files are author checks. Independent review remains separate.
