# Verification scope

Run the combined [verification script](verify.py) from this directory with assertions enabled.

```sh
python3 -B verify.py
```

This runs four synthetic checks and uses [replay](replay.py) to compile seven Lean modules into a fresh temporary directory. The finite checks require only the Python standard library. Lean uses the repository toolchain, the built sibling mathlib workspace, `--trust=0` and warnings as errors. A clean run with Lean 4.19.0 passed. The printed axioms for the named theorems contain at most `propext`, `Classical.choice` and `Quot.sound`. This is author verification.

## What Lean establishes

* [Count](Count.lean) starts with the actual finite sets of tails, heads and endpoints. A mutual bijection and a count of three other endpoints force two sources and two sinks. Given an internal vertex, translation by the other source preserves internal vertices and carries a sink to a sink, by closure under ternary XOR. Equality of the sink colours forces the translating vector to be blue. `Three.rule` derives the exact decision from unary functions, the three source conditions, the literal cardinality and agreement. This bypasses the dimension argument in [the text](colour.md).
* [Chains](Chains.lean) proves the two alternatives for the fixed bits on a single directed dependency cycle and on a cycle broken at one row. It gives the literal maps of both search blocks, the action on the embedded coordinates and all tail equations in both directions. [Choices](Choices.lean) includes the zero colour bit and verifies the valid source. `Chains.endpoints` classifies all answers by an explicit list. `keys` and `inject` give three distinct codes in each case with an injective embedding. `disjoint` excludes a common answer and `sameEmbedding` verifies that changing the outer addresses preserves that embedding.
* [Pair](Pair.lean) verifies the paired colour construction including the live chain, private positions and the additional predecessor copies. [Colours](Colours.lean) lists exactly the three answers in either mode and checks distinctness and the three equal colours. [Signs](Signs.lean) verifies the [one-versus-three comparison](boundary.md) on the first search block, using two marked positions. Its conclusion is about the exact heads, tails and answer lists. The distinct-reader count and validity of this additional source are checked separately in the text and finite tests.
* [Projection](Projection.lean) fixes all other data and permits both constant replies and arbitrary single-row masks of the middle table. The second list is a function of the entire first reply list. Equality of first and second replies is equivalent to membership in the product of the indicated row cells. Cell equality suffices to reproduce any chosen third list. `Project.composition` proves the integer inequality for the final product in [equation (4)](hiding.md#second-projection-before-the-final-answers). In a fixed observation class the number of eligible tables times the product of used cell sizes is at most the total number times the product of used cell intersection sizes. Eligibility need only imply live composed targets.

The graph modules take as hypotheses the stated order, indexing and cycle or break conditions. In the search proof a specified live label distinguishes the embedded directions. The application to injections, joint occurrence counts, use of spare addresses, passage to arbitrary lists and exact probability laws, permanent bound, row estimates, asymptotic choices, cost conversions and padding are hand arguments. There is no formal proof here of the asymptotic lower bounds as a whole.

## Synthetic controls

[Triples](triples.py) ranges over every choice of live labels, injective outer addresses, dependency cycle and assignment of distinct dead labels to unused addresses at these sizes. Each intact case is tested against every row and spare. The printed count includes essential copies of private inputs, also tested with the private coordinate set to one.

| Core, group size, addresses | Intact cases | Paired changes |
|---|---:|---:|
| $`(1,2,2)`$ | 4 | 4 |
| $`(2,2,3)`$ | 48 | 96 |
| $`(2,2,4)`$ | 96 | 384 |
| $`(3,2,4)`$ | 1,152 | 3,456 |

Each of the 3,940 paired changes modifies exactly two predecessor records. Both sides have the asserted entire edge sets. At $`n=2,4`$ the printed tests give four and twelve disjoint pairs of changed positions in lengths 448 and 972.

[Blocks](blocks.py) checks all eight unit systems with two addresses in each inner alphabet, paired in reverse order, then 100 seeded pairs at $`(n,H,|B|,|A|)=(2,4,4,6)`$. The 16 and 800 respective breaks give exactly the disjoint triples. For the printed comparison it checks one and four disjoint changes per block at $`n=1,2`$, in lengths 368 and 810. The graph is checked on each factor and their mutual edges are combined by Cartesian product. The independent leading bit is fixed to zero.

The unit tests inspect the complete vertex cubes of the respective layouts or factors. Larger examples use the full image of a positive power of $`P\circ S`$, obtained by composing the literal records, then check each possible tail directly. A fixed point belongs to every such image. This includes every component.

[Laws](laws.py) uses $`n=2`$, three middle rows and four inner labels, with two live positions. These sizes test finite probability identities only. For specified first masks it checks the squared permutation estimate over 2,304 cases, including 2,016 zero ratios. For the second projection it enumerates 13,824 reference inputs in 2,304 classes and 288 intact inputs in 236 classes. Second-list masks depend on the first answers from all three tables. Exact fractions verify the size of every reference class and the ratio and arithmetic-geometric mean bounds on the intact classes.

[Boundary](boundary.py) checks the one-use full-search example on every word up to length five. The sets of three answers are disjoint across words of each length. It also tests 100 seeded intact systems at each of $`n=2,3`$, with 1,300 total breaks in the two-marked-reader variant. Each switches three blue answers to one red, preserving joint use two and the first two red proposals.
