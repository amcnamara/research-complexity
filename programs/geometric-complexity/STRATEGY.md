# How the geometry program chooses problems

[Decision](CONTROL.md) · [Frontier](FRONTIER.md) · [Proof register](OBLIGATIONS.md) · [Source comparison](LITERATURE.md)

## Work from both ends

The central unknown is whether a polynomial-time generator can supply $Q_n$ and $R_n$ for $C_n+Q_n=R_n$. Take the two directions seriously.

**Toward a lower bound.** Every proposed obstruction must survive the freedom to pick $Q_n$ after seeing $C_n$. A low-cost pair can have exponentially many faces, an inconvenient projection and no relation to the natural coordinates. Test one geometric operation whose cost can be bounded by the actual number of inequalities or bits. Demand the same bound for the [odd-component example](../../branches/charged-cut-proofs.md) and matching. If it would forbid those efficient pairs, find the invalid step before iterating.

**Toward an algorithm.** Seek a family of summands that makes both descriptions cheap. Specify an exact generator, prove all objective directions simultaneously, and bound the growth in dimensions, coefficients and bit complexity under composition. A recurrence which doubles the state at every one of $n$ steps already fails this test. A small example can still refute a proposed obstruction.

**Alternative route through circuits.** V3 and V4 allow a different test. Follow signed changes of slope in unrestricted max, addition and subtraction circuits. Count physical gates once, including reconvergent paths. A bound for this circuit model can use the forward compilation theorem directly. It need not imply any lower bound on arbitrary virtual formulations.

## Give each topological idea a mathematical job

| Tool | Object to measure | Required transfer | Cheapest way it can fail |
|---|---|---|---|
| Filling complexity | Minimum number of triangles for a marked cycle or minimum cost of completing consistent local data | Construct cheap completions from arbitrary small representations, then prove an incompatible cost on a hard family | A cheap witness exists outside the chosen triangulation. |
| Topological cancellation | Signed changes of optimizing vertices across adjacent cones | Bound their residual structure after adding the same summand to all regions | A projected cube produces exponentially many optimizers. |
| Persistence | Which inconsistencies survive changing an allowed repair budget | Relate a critical scale to bit or inequality cost uniformly over refinements | Subdividing one triangle changes cost with the same barcode. |
| Bordism | Transformations between two decompositions with a fixed boundary | Charge the map and its intermediate descriptions to both endpoints | An unrestricted filling leaves the admissible domain. |
| Rigidity | Freedom to perturb active faces while preserving all support differences | Deduce a forced expensive face or formulate a constructive deformation | The obstruction uses a generic position assumption which a solver may avoid. |
| Renormalization | The minimum cost for each possible external boundary after eliminating a region | Compose the resulting functions with controlled description length, errors and construction time | Hidden degeneracy reverses a sign or a shortcut reads the omitted data. |

Preimages, promise extensions, exact values, signed counts and single-bit decisions carry different costs. Moving between them requires a written map. The grid is a stress test, not an assumed instance of a polyhedral theorem.

## How to allocate the next hour

Prioritize an argument about all summands or arbitrary circuits over another bound for one triangulation. Protect a high-risk line when a specific counterexample has clarified the next test. Pair it with a competing construction. Once a direct prior implication is found, record the source and move the remaining effort to the first unproved step. Never translate the same result into more terminology to keep a line alive.

Use exact arithmetic for examples. Formalize a short lemma in Lean when it will be reused in a live proof. Separate a finite stress test, a proof of the general statement, an independent verdict and the state of attribution. The [sprint](sprints/cost-of-cancellation/SPRINT.md) gives the first allocation and review decisions.
