# Scope and replay

The [dominance proof](chambers.md) is pinned at `d0f517154fe37b6bfc9234ad774eb2a1b815800c`. The [box bound](holes.md) treats a different quantifier, the least cost of passing a given family of contact tests while still failing full coverage. Both concern one fixed graph per size, arbitrary sharing and real prices. The opening test was recorded before the program evidence was read. It concerned simultaneous coverage with at most one singleton failing absolute incident dominance. The stronger interval version, arbitrary prescribed weak sets and the box bound are subsequent deductions.

## Lean

Run from the repository root with the pinned `lean/lean-toolchain` and Lean on the path.

```sh
ticket=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-escape
(cd lean && lean "../$ticket/Chambers.lean" && lean "../$ticket/Shear.lean")
node graph/github_math.cjs "$ticket/chambers.md" "$ticket/holes.md" "$ticket/checks.md"
node --test graph/test_markdown_math.cjs
```

Both files compiled with Lean 4.19.0 and only `Std`. The eight printed axiom lists were all `[propext, Quot.sound]`.

* [Chambers.lean](Chambers.lean) checks `digit_separates` and `label_separates` for arbitrary integer singleton derivatives of the unmarked term in $`[-k,k]`$. In `digit`, `positive` records the sign of the selected derivative of $`D_i`$. At a weak coordinate the derivative of the penalty for an unmarked label is the negative of that derivative, so the residual has a plus sign there. At a strong coordinate and a marked label it has a minus sign.
* `tree_clear` rules out zero projections of both internal comparisons by induction on any binary tree of distinct labels. `tree_zero` and `primitive_root` prove propagation of the matching label and height coefficient of magnitude one. A label is a function into `Option Bool`, unmarked or marked with either bit. The root theorem uses an abstract table of projected slopes with height coefficient one, including a zero projection at the matching label. Only leaves in the tree use actual wires. To extend the table off the tree one can use the singleton formula with unmarked derivative $`x_i`$, zero pair entries and height one. This supplies the zero reference even if the matching label is absent. No extra gates are assumed.
* The tree stores the two strict signs at each node. The hypothesis `valid` requires opposite signs when the first child has zero projection and equal signs when the second does, conditional on nonzero internal comparison projections. These implications follow because a zero projection makes the corresponding linear form vanish on the wall. Strictness follows from genericity as shown in the proof. The absolute value identity is unnecessary for the Lean induction.
* [Shear.lean](Shear.lean) checks `product_large`, `coordinate` and `no_parallel`. Given a nonzero integral shear gradient, the coefficient bound and a scale $`M\gt B+1`$, a vanishing projected difference requires the original difference to be zero. There is no bound on the number of vertex pairs.

The real-price face arguments, attribution of slopes to wires, sign and derivative premises, cost counts, box inradius, gap examples, padding and approximation comparison remain mathematical proofs or stated controls outside Lean. These checks are by the author. They give no independent verdict or priority determination. No numerical sampling or search was used.

## Remaining decision

Reopen the restricted charge if it uses simultaneous conditions not supplied here, for example arbitrary interactions in a growing unprescribed block. A large cost of failure, or lack of a cheap way to excise a tiny untested patch, does not establish a large cost of passing. The decisive missing estimate is for that latter cost in a test that every full graph passes.
