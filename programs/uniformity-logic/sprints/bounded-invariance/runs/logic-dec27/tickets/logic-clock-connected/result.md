# Connected exact half at degree three

CLOCK · [clock, symmetry and endpoint](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Prescribed unary size has the criterion $`\mathrm E=\mathrm{NE}`$. Inclusive unary size has the full bounded order criterion.** The latter is [equivalent to p-optimality for tautologies](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). These equivalences leave the external existence questions and any separation between them open.

A witness is one connected simple undirected graph of maximum degree at most three. For each possible first vertex mark that vertex alone. Evaluate the same first-order sentence with two reusable variable names, adjacency, equality and this singleton. The sentence sees neither an order nor labels. Exactly half the first choices must succeed on this graph. Connectedness and the degree cap are **external**. One deterministic algorithm gets the description and the unary size or bound. All setup and writing count. A separate polynomial bound per fixed description suffices, with no given exponent.

## What changes

The [predecessor](../logic-clock-squares/corner.md) at `96da699cad6b69a26b11155aaf0a87ba2b5b401c` reserved an isolated vertex. Simply requiring the earlier total-permutation grids to be connected would also leave a seam through which multiple computations can join.

The [partial moves](ports.md) use real missing edges at grid boundaries. All cells have the same cost and each can contribute at most half that cost in votes. Equality covers every vertex by checked cells. A local sign test and row arithmetic force a corner in each component. The genuine boundary makes coordinates from this corner exhaustive and gives **one square** in a connected graph. [The exact calculation](squares.md) gives, for every finite blank machine $M$, a computable fixed sentence $`\theta_M`$ and positive integer $`c_M`$ with connected balanced sizes precisely

```math
 \{\,2c_M(t+1)^2 : M\text{ has an accepting run of exactly }t\text{ transitions}\,\}.
```

A legal initial stop costs zero. The compiler precedes the query and writing the size takes quadratic time per machine. Every connected balanced witness for these sentences is even planar and bipartite. A disconnected candidate would permit sums. No connected transformation can always double a witness preserving all first answers, since even the machine accepting at all times omits every doubled square size.

[The inspector proof](inspection.md) gives the deterministic upper implication and a converse using a single fixed sentence whose binary spectrum is $`\mathrm{NE}`$-complete under polynomial-time reductions of linear output length. The two inclusive reductions keep the witness shared and pay for the timer. [The cover test](covers.md) distinguishes short cycles, bridges, and seams. It also gives one machine for which each fixed multiplier greater than one eventually fails.

## Additional boundary

As a separate comparison, require an edge that is not a bridge and lies on no cycle of length at most $d(q)$, where $q$ is quantifier rank and $d$ is fixed and computable. [Switching two edges of matching type](switches.md) proves the following.

* For $`d(q)\ge 2q+3`$ at every rank, the prescribed criterion becomes full bounded order inspection. The spectrum for each sentence is ultimately periodic. The uniform upper direction uses bounded queries to obtain a period only on a guaranteed positive instance.
* Every sublinear $d(q)$, including a constant, still permits the fixed hard sentence with stretched arms. Inclusive inspection has the full order criterion in both cases and for arbitrary $d$.

## Verification and next decision

[Checks](checks.md) give Lean coverage for the finite coordinate argument and replay the adverse graph tests. [Sources](sources.md) separates the prior geometry, spectra, locality and clock results. Priority is open. This is evidence for the clock and symmetry obligations. It uses the published endpoint and supplies no decision of that endpoint.

The next decision is independent review of the exact connected spectrum, especially disjointness on malformed graphs with free tips and the projection from graph connectivity to coordinate coverage. The edge comparison can be assessed separately. A remaining research question is which linear cutoffs between the two proved regimes allow connected addition while preserving every answer. The boundary-edge example rules out extending the induced-ball argument unchanged.
