# Gate counts and substitution in Lean

[Lift.lean](Lift.lean) checks the finite circuit reduction in [the one-step comparison](reduction.md#one-circuit-for-all-prefix-values). Run from the repository root.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Lift.lean")
```

**Model.** A bank is the set of Boolean functions currently available on wires. The initial bank `raw n` contains individual projections and both constants. A `Run` is a straight-line computation. Each step reads two available wires for AND or OR, or one for NOT, and adds the result to the bank. Every step pays one unit and NOT steps also count towards a separate allowance. `Has` asks for membership of a single output at the end. Equal functions need only one name. In an ordinary DAG, label each wire by its function and follow topological order. Conversely realize a run by picking one earlier wire realizing each operand function. A gate is charged even when its function is already available. These interpretations need no test of functional equivalence by a circuit.

**Formal statements.** `Space k` appends $k$ independent Boolean coordinates. `Inputs k` adds the corresponding projection wires and `Order k` uses product order. `Run.extend` lifts a computation when old values are required only on a section of the new cube. `Has.subst` in the opposite direction permits actual wire substitution into any receiver.

* `repair` proves that if the answer and the guard are increasing and the continuation is correct when the new bit complements the guard, the four-gate correction is increasing on the whole product and correct on that section. No monotonicity is assumed of the continuation.
* `openPrefix` starts from any split with prefix size $p$ and $k$ prefix NOTs. Induct on physical prefix gates. Move a binary gate to the enlarged inputs. At a NOT free its output, extend the remaining prefix and suffix and append the correction to the **suffix**. The inductive step can then free later gates. On the return path the original prefix costs exactly $p$, excluding the correction gates. The induction gives a nested majority implementation without needing a numerical lexicographic rank.
* `reduction` splits a source with $k+q$ NOTs and size $s$. It gives an increasing function with $q$ NOTs and size $s+3k$. Any replacement of size $t$ with $j$ NOTs for that function yields the original output with $k+j$ NOTs and size $p+t$ where $`p+q\le s`$.
* `oneNot` specializes to raw inputs and a source using exactly $k+1$ NOTs. Any positive rewrite costing $t$ gives an output on the original inputs using $k$ NOTs and strictly fewer than $s+t$ gates.

Lean 4.19.0 with `Std` passed at trust level zero. `#print axioms` for all four listed results reported only `propext` and `Quot.sound`. The identification with ordinary DAGs above, the explicit lexicographic formula, minimization, the padding and same-length arguments, and the asymptotics are hand arguments. The Lean derivation imports no hardness assumption.
