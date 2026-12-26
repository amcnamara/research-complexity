# Formal verification of the sparse graph argument

The checked conclusion is `EmptySupport.Board.many_rows` in [Graph.lean](Graph.lean). This formalizes the deterministic part of the [independent reconstruction](independent.md#a-linear-obstruction-on-a-sparse-graph). It uses no degree lower bound from the literature.

## Precise interface

Take arbitrary finite types $R$ and $C$ as rows and columns, and a graph given by $`G:R\to\mathcal P(C)`$. Suppose every row has at most six neighbors and every set $A$ of up to $r$ rows has at least $`2|A|`$ neighbors. The predicate `Board.family G` requires a marked set to use only edges of $G$ and be injective in both coordinates.

The list uses a finite set of indices, arbitrary coefficients in a common field, positive and negative cell sets $`P_j,Z_j`$ and a chosen row $`i_j`$ for each term. Every cell of that row is negative. The function `cube` is the indicator of containing $`P_j`$ and avoiding $`Z_j`$. The sole equality hypothesis says the sum is one on all allowed partial matchings.

The conclusion gives an index with nonzero coefficient for which

```math
\left|\{i_j\}\cup\{a:\exists b,\ (a,b)\in P_j\cup Z_j\}\right|
  \gt\lfloor r/10\rfloor .
```

Thus arbitrary repeated masks and identically vanishing terms cause no difficulty. Use the theorem on the surviving list before any new merging. In applying it to the random restriction, remove the trivially satisfied literals outside $G$ and drop terms falsified by the fixed assignment. Restore every negative cell in the designated row. All such off-graph cells are zero and every residual row has a sampled edge. Restoring them does not increase the number of touched rows. Therefore the displayed quantity equals the touched-row count of the retained mask.

## Proof map

| File | Declarations and checked step |
|---|---|
| [Greedy.lean](Greedy.lean) | `exists_greedy` constructs the normalized linear functional by adding one direction at a time. For a new direction, a dual vector on the quotient by the earlier span permits correction without altering earlier values. `compatible` proves agreement on earlier and new directions in two spaces related by forgetting and specializing. |
| [Local.lean](Local.lean) | `ordering` gives a common order on all finite cell sets. `Family.coherence` implements pullback and specialization on actual saturations. Substitution erases the fixed added cells from a monomial. If any other outside cell remains, the specialized function is zero. `Family.weights` glues the evaluations via the union of two closures. |
| [Cubes.lean](Cubes.lean) | `Family.kill` uses inclusion and exclusion over all negative literals. `Family.obstruction` applies a single linear functional to the identity, respecting the downward closed input domain and arbitrary characteristic. The alternating-sum calculation adapts the [previous board proof](https://github.com/amcnamara/research-complexity/blob/392e34f72bd53289550c252c72f25da9a7a490a1/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-board/Exact.lean) from reals to an arbitrary field. Its factorial weights are not used. |
| [Graph.lean](Graph.lean) | `choose_matching` applies Mathlib's finite Hall theorem. `fixed` combines a fresh matching with every old saturation. `closure` chooses a largest superset $T$ under the neighborhood budget $`\lvert N(T)\rvert\le5\lvert S\rvert+\lvert T\rvert`$ within the expansion range. Any violation of the fresh Hall condition would enlarge it. `many_rows` supplies this construction to the obstruction theorem. |

## Application after opening the source

[Rank.lean](Rank.lean) uses the same graph lemma for the stronger neighbor counts in [the pinned comparison](review.md#recovering-the-large-matching-in-an-original-term). `projected` expands only off the named row, drops nonmatchings and keeps the original signs. `large_matching` uses a temporary index pairing an original term with a subset of its off-row zeros. It returns a nonzero original index with a supported matching of size at least $`\lfloor s/5\rfloor`$ under the stronger neighborhood hypothesis. This check was motivated by the pinned proof. It has no role in the earlier independent derivation.

## Boundary

The formal result concerns the exact sparse graph obstruction used in the independent proof. Expansion probability, the weighted survival calculation, and the union bound lifting this to the original complete rectangle are mathematical arguments in [independent.md](independent.md#a-random-restriction-with-a-uniform-price-per-input-cube). Neither the external polynomial calculus theorem nor the pinned proof's concentration argument is a Lean hypothesis or a Lean conclusion here. The [finite controls](controls.md) test separate calculations.

## Replay

Run `python3 -B programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-empty/replay.py` from the repository root. The [replay](replay.py) uses Python with assertions enabled, the pinned Git objects, the repository math renderer, Lean 4.19.0 from the project toolchain and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling build. It checks the frozen file contents, executes both sets of finite tests, and checks Lean files with `--trust=0 -DwarningAsError=true` in separate temporary builds. All twelve local and two source axiom reports used only `propext`, `Classical.choice` and `Quot.sound`.
