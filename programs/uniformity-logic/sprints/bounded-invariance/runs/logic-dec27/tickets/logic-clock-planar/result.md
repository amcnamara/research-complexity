# Exact half on one connected planar graph

CLOCK · [clock and symmetry](../../../../../../OBLIGATIONS.md) · candidate for independent review

**A uniform inspector at a prescribed unary size exists if and only if $`\mathrm E=\mathrm{NE}`$.** The graph is connected, planar, simple, undirected and of maximum degree at most three. Exactly half of its vertices must make the same ordinary two-variable first-order sentence true when chosen as the singleton. Only equality, adjacency and that singleton are visible. Reject zero. The same equivalence holds with the added requirement of bipartiteness, and separately with all degrees exactly three.

The inspector is one deterministic algorithm with polynomial time per fixed explicit description. Setup, rewriting, queries and unary writing all count. No exponent or embedding is supplied. One fixed sentence already suffices for the hard direction in each class. The result leaves the complexity-class equality open.

## Why the planar restriction works

[The previous connected proof](../logic-clock-connected/squares.md#machine-and-exact-cost) already sketched planarity for the free tips. The key point is global. A grid split into two linked hubs per site, each serving at most two directions, has a planar drawing exactly when every interior pair is consecutive in cyclic order. A single opposite pair forces a $`K_{3,3}`$ minor on a three-by-three neighborhood, even with unrestricted redrawing.

[The layout proof](planarity.md) gives an integer straight-line drawing of linear area per fixed description for the free-tip encoding. The cubic parity rule gives consecutive pairs as well. Its transpositions can route both strands down the same strip, and its fixed points close inside a site disk. This resolves the boundary cases without changing the graph, its sizes or any first-point answers.

[The inspection proof](inspection.md) separates recognition of arbitrary inputs from realization. The binary-size verifier guesses a rotation and checks Euler's equation on one graph before evaluating all starts. In the other direction the prescribed spectrum of one compiled blank machine $M$ consists precisely of

```math
 K(t+1)^2\qquad\text{for exact accepting times }t\text{ of }M,
```

including an allowed initial stop. The cost $K$ and whole sentence are fixed before the size. The strictly increasing timer applied to one universal bounded test yields a fixed binary spectrum complete for $`\mathrm{NE}`$ under reductions of linear output length.

## What planarity can replace

[An alternative compilation](euler.md) drops the digit, multiplier and carry fields. Require distinct actual directions to give different neighbors and forbid logical triangles by comparing walks of lengths one and two. At balance contract the cells. Without a sign zero the quotient would be a finite simple four-regular triangle-free planar graph, impossible by Euler's formula. Thus a corner exists and the sign and history tests recover one accepting square. This removes a factor of $192$ from the raw product alphabet. This version needs external planarity for soundness. The original argument uses the row sums to handle arbitrary graphs in its degree class.

[The checks](checks.md) include planar false witnesses for each omitted safeguard in the general free-tip case, all rotations of the reduced obstruction, 100 cubic drawing tests and 50,260 starts on positive history examples. [Geometry.lean](Geometry.lean) checks local drawing inequalities and the parity split. [Euler.lean](Euler.lean) proves square cardinality given the logical board, signs, short-walk tests and the face data of a planar drawing in the closed case. [Prior work](sources.md) already uses planar restrictions to exclude periodic computation components. Priority is open.

**Next decision**

Review the transfer from covered physical graphs to the plane quotient on arbitrary inputs, including opposite moves with a common endpoint, and the two directions of the fixed-sentence argument. The geometric and clock implications still include hand proofs. A separate restriction worth testing is absence of bridges. Every current free-tip witness has pendant paths and every cubic witness has caps attached by single edges. Both constructions fail that additional condition even at one cell.
