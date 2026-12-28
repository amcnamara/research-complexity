# Independent check of the link choices

CHECK · [Realization](../../../../../../OBLIGATIONS.md) · [Selector at the pin](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/selector.md)

**Verdict.** The selector supplies weight one on a connected singly anchored graph for each fixed true active list. Every accepted choice covers that list and has the stated intersection property, including on components without an anchor. The latter components need not have weight one.

## What can be seen in a walk tree

A step specifies both ports and is a partial injection. A role and its ordered description at a vertex determine the start by reversing a fixed arm prefix. A shared role of the same full type therefore gives the very same occurrence. Different orderings can have different types. Record the chosen canonical transformation as part of the type, including its direction, so ties cannot identify different descriptions.

Eight roles permit at most seven strict refinements. Some pair of successive depths starting between 32 and 39 has the same partition on these roles. For equal states, a used port then determines its next state and return port. Orientation distinguishes both ends of a loop of states. For two copies of one **full** type, a shared vertex must have the same state in both. The type includes the actual port data and trees in addition to the row number. The repeated states cannot see a unique anchor at the partition depth. The same word reaching the anchor from two distinct vertices would violate injectivity.

I checked the completeness argument for the finite table. Following an immersion in role order gives a first-use partition. A pattern edge either reuses an existing symbol with sign, or opens one fresh edge with two port charges, both at the same state for a loop. The only immediate restrictions are degree and injectivity at each role. Allowing impossible graph instances here enlarges the list. Arm permutation and reversal act on the whole pattern. I replayed both [the partition traversal](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/patterns.py) and [the signed-edge traversal](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/audit.py), the latter over 609,441 signed partitions. They agree on the 15 codes. These traversals share a canonical naming routine.

## Different tests of the finite deductions

[overlaps.py](overlaps.py) uses a transcription of the table. It does not import either traversal. For each of rows 1, 6, 7, 9 and 10 it first constructs the tree of **all reduced walks through depth eight** from state one, with inverse steps. Each state uses all three ports. The tree has 766 nodes, of which 94 have depth at most five. At each of these first 94 nodes of state one, identify the three arm ends. Propagate equality to targets of common signed steps to a fixed point. This is valid even at a leaf with only a return step. Every identification is forced, while actual vertices may coincide further.

These equations hold in the lift. A walk starting at the original first pole loses at most one tree level per step, so even at depth five the active lists and arm data are visible. For a reversed description go back along one arm to the stored start. Its active list and that arm's actual return force all three endpoints. The argument uses that every activated description is true. It makes no test for a missing one.

| Row | Remaining classes | Check |
| --- | ---: | --- |
| 1 | 12 | All three steps present |
| 6 | 16 | All three steps present |
| 7 | 12 | All three steps present |
| 9 | 14 | All three steps present |
| 10 | 16 | All three steps present |

Every class has a representative for every outgoing port. Its image therefore lies in a set closed under all neighbours. The image contains the entire connected component, and every image point is within eight steps of the starting pole. This contradicts an anchor in that component since the pole state repeats. Rejecting such rows outright is legitimate.

For each other row seed **one identification** at any pair of distinct equal-state roles in two copies. Whenever the same signed port occurs at two already equal roles the next roles must agree as well. The sets of forced pairs need only be subsets of actual overlaps. Extra coincidences cannot undo a forced identification.

| Rows | Distinct forced sets per row | Consequence |
| --- | ---: | --- |
| 15 | 0 | No different copies meet. |
| 13, 14 | 2 | A whole middle edge is shared. The spokes use the two other ports. |
| 3 | 1 | Both poles are exchanged. |
| 11 | 2 | All six roles of the alternating cycle are shared. |
| 2, 4, 5 | 2 | One last pole is the other first pole. |
| 12 | 2 | One start is the other start advanced by steps 4 and 5. |
| 8 | 6 | The two starts differ by one, two or three positions in either direction. |

For rows 13 and 14 the two occurrences use different pole roles adjacent to a common tip with distinct ports, and the pole states are singleton states. A third occurrence would repeat a tip role. For rows 3 and 11 the candidate starts are determined by the two poles or the three distinct alternate positions of the oriented cycle. The extra arm of row 11 has singleton tip states. Count eligible starts in that class and take exactly one with reciprocal weight. Eligibility excludes intersections with earlier choices and the count is required only on a nonempty class.

## Why a local rule suffices for long dependencies

In rows 2, 4 and 5 the directed transitions join successive poles. A directed circuit uses both matchings at every star and fills all ports. In row 12 name the positions by $`x_i`$ in state one, with $`y_i,z_i`$ reached by steps 1 then 2 and $`w_i`$ by step 4. On a circuit the edges to $`x_{i+1}`$ by step 5 and from $`w_{i-1}`$ to $`z_{i+1}`$ by step 6 complete the three incidences at every position. All four states repeat. In each of these rows the circuit would be closed under neighbours and could not contain the anchor.

In row 8 order the roles in pairs at offsets $`-1,0,1,2`$ using the first arm's two-step advance. The pairs are $`(5,4),(0,2),(3,1),(7,6)`$ in zero-based role order. The advance and its inverse are partial injections. A dependency cycle along eligible starts advances by at most three positions at a time, so it covers a circuit of positions. Even the skipped positions lie within six steps of a start. The third arm equality at every such copy forces step 3 from $`x_i`$ to $`y_{i+2}`$. This follows by reversing its last two steps from $`y_{i+1}`$. These edges together with steps 1 and 2 fill the ports on both sides of the circuit. This again leaves no way to reach an anchor. Homogeneity is needed only for the **active** descriptions at nearby copies. Their eligibility may differ.

For the resulting acyclic dependencies on eligible occurrences, rank by longest incoming path for the proof. The verifier need not read such a rank. [Choice.lean](Choice.lean) proves that the local condition

```math
\mathrm{chosen}(x)\ \Longleftrightarrow \forall y\,(\mathrm{before}(y,x)\ \Rightarrow\ \neg\mathrm{chosen}(y))
```

has a solution and that every solution agrees pointwise whenever the predecessor relation strictly decreases a natural rank. Without that premise every solution still gives independence and coverage. The script also tested all 512 eligibility patterns for eight positions and predecessor ranges one and three. Processing a fixed finite order of full types now preserves total weight one by conditioning on every prior choice.

**Coverage.** Lean 4.19.0 with `Std` checked `stable`, `valid`, `unique` and `cover` with `propext`, `Classical.choice` and `Quot.sound`. The declaration `independent` uses no axioms. The finite calculations check deductions from the displayed codes. The graph interpretation, reachability of the anchor, completeness of the code generation and the passage to the weighted sum are hand proofs. The inverse fold must verify actual active links separately.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-contacts
python3 -B "$here/overlaps.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin) < "$here/Choice.lean"
```
