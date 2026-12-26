# A total row-mask selector preserves the matching budget

**SHARE · reuse.** A mask can do more than pick a single bit. The following total function reads every incidence bit by restriction and preserves the exact joint NOT lower bound. The proof uses a property of the chosen matching on successive graphs. Merely fixing the index in several copies would lose the shared gates.

Use exact Boolean DAGs with binary AND and OR, every NOT charged, free constants, inputs and output wires, arbitrary depth and fan-out. Fix once and for all the **total** incidence word $W(G)$ of the archived forest-parity circuit on a bipartite graph with $n\ge1$ vertices per shore. Even on infeasible graphs take its actual output bits. With $n^2$ mask bits $A$ and $n$ bypass bits $b$, ask for the single bit

```math
S(G,A,b)=\bigwedge_{i=1}^n\left(b_i\ \lor\ \bigvee_{j=1}^n (A_{ij}\land W_{ij}(G))\right).
```

Every mask is legal. To read $`W_{ij}`$ bypass every row except $i$ and permit only column $j$ there. This is a total extension of one-bit addressing with explicit semantics when multiple rows or columns are enabled. It does **not** say that a binary address naming exactly one wire has the same lower bound.

Put $D=(n-1)^2$. The minimum number of NOT gates for $S$ is

```math
\left\lceil\log_2(D+1)\right\rceil,
```

even allowing unrestricted size in the lower bound. The upper bound adds $2n^2+n-1$ binary gates to the uniform $O(n^5)$ vector circuit. The same lower bound holds for any fixed total word $W$ returning a permitted perfect matching whenever one exists.

**Why the lower bound survives.** Starting from the complete graph, use the archived facet deletion argument to obtain a descending chain $`G_0,\ldots,G_D`$ of feasible graphs. At step $i$ delete an edge used by $`W(G_i)`$ while losing exactly one dimension of the face of feasible doubly stochastic matrices. Indeed the starting dimension is $D$ by the row and column equations and a strictly positive matrix. Every vertex of a positive-dimensional bounded polytope misses a facet, since if all facets contained it the polytope would be a cone about that vertex. In this face every facet is induced by a nonconstant coordinate becoming zero. A missed facet thus deletes a selected edge and still contains a permutation by integrality of the assignment polytope.

Set all bypasses to zero. At each step lower the mask **first**, then lower the input graph.

```math
(G_i,G_i)\ \longrightarrow\ (G_i,G_{i+1})\ \longrightarrow\ (G_{i+1},G_{i+1}).
```

The answers are $1,0,1$. The middle mask excludes the unique chosen edge in one row. Reversing the whole chain forces $D$ falls. On an increasing chain, the word of inputs to the NOT gates in topological order is lexicographically nondecreasing. At the first difference, all earlier complemented signals agree and the next gate input increases. Equal words allow only a nondecreasing output, by freezing the NOTs. Thus $q$ NOT gates give at most $2^q-1$ falls regardless of implementation.

The chain requires **one coherent choice** at each graph across masks. Allowing a fresh matching for every mask could keep the middle answer high by using a matching from the smaller graph. That would change the problem.

**Inputs and checks.** At revision `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1` see [the deletion proof](../../../../../../../../branches/the-inversion-cost-of-returning-a-perfect-matching.md), [the polynomial construction](../../../../../../../../branches/optimal-shared-inversions-for-matching-by-forest-parity.md) and [its actual gate emitter](../../../../../../../../experiments/optimal_shared_inversions_for_matching_by_forest_parity.py). The vector result and the chain are prior project work. This argument inserts the intermediate requests and implements the total scalar function. It assumes the archived matching construction, with finite replay here, and makes no claim about literature priority. No Lean proof of the facet argument or full circuit is claimed.

Run [forest.py](forest.py) from the repository root with the following command.

```sh
PYTHONPATH=experiments uv run --no-project --with networkx==3.7 python -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share/forest.py
```

The checker replays the adaptive deletions on the emitted circuit and evaluates the new binary gates. It also checks all 1,024 combinations of an arbitrary incidence word, mask and bypasses at side two, plus all projections on every graph through side three and on the chains and empty graphs at the two larger sides.

| Side | Forced falls | NOTs | Added gates | Singleton readings |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 2 | 2 |
| 2 | 1 | 1 | 9 | 64 |
| 3 | 4 | 3 | 20 | 4,608 |
| 4 | 9 | 4 | 35 | 176 |
| 7 | 36 | 6 | 104 | 1,862 |
