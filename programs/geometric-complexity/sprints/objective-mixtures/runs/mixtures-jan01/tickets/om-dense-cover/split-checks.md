# Split and vertex checks

Author evidence for [the matching theorem](split.md) at `6d524660c1e5f1b5043b1499b1a4c1f7e013b2a7` and [the vertex test](vertices.md) at `96bd6dfaa3a60d1e297ca7440af6dd35d21850f3`. Independent review pending.

From the repository root with pinned Lean 4.19.0 and the adjacent Mathlib build, run

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-cover
python3 -B "$d/split.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Split.lean")
node graph/github_math.cjs "$d"/*.md
```

## Exact arithmetic

[split.py](split.py) checked 1,331 placements of three bits, including any matched orientations and unopposed multiplicities through three distributed over the two sides. Each has an additional opposite constant pair and an unused label. For the 2,165 displayed patterns across these placements the checks used four weight lists on all representatives, including a first weight of $`10^{30}`$ against unit weights. The 8,660 laws gave 121,268 tight saturation checks and 44,928 bounds on cross weights. The competitor was verified directly in the lift, along with the pattern estimate at a second feasible point with fractional signed levels and positive fractional cross entries. These examples do not replace the proof for arbitrary fractional preimages.

For the example with two copies on each side, start with $`10^{12}`$ units per matched triple. Add $`10^6`$ units on the indicated extra tight triple. For three through seven bits, all 280 signed patterns passed the strict endpoint comparisons and the common winner attained the proved bound. Each move used one unit, retaining every singleton and changing exactly four edge frequencies.

For the vertex count the program assigns to every pair one of four statuses. It allows both products, either individual product, or neither. All 1,052,736 arrays for three through five bits passed the degree and entry inequalities. This tests the count even on abstract statuses without asserting that all such arrays occur as faces.

## Lean scope

[Split.lean](Split.lean) passed with warnings fatal and trust zero. All ten `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The lemmas `mixed`, `competitor`, `cross` and `paired` check the capacity bound, comparison after removing arbitrary tight mass, the weight estimate and paired signs. The lemmas `total` and `dual` check a budget estimate and the endpoint identity. The lemmas `degrees` and `count` prove the summed degree estimate and the final inequality under the incidence and charge hypotheses. The last two lemmas check the numerical forest obstructions. The labeling cases, sign assignments, face and vertex structure, graph incidences, forest decompositions and passage to the actual contacts remain hand arguments.

## Comparison

Both proofs use the [direct comparison and earlier attribution](checks.md#comparisons). They do not assume any external bound on the size of a matching polytope. In particular the containment hypothesis in [Sinha, Theorem 1.2](https://arxiv.org/pdf/1711.10145#page=3), [proceedings](https://doi.org/10.1137/1.9781611975031.104), concerns approximations to the full matching polytope. The split body here need only have the prescribed readings on pure triples and certain competitors for a partial matching across one fixed cut.

For comparison [Gruslys and Letzter, Theorem 3](https://arxiv.org/pdf/1605.00528#page=4), [journal](https://doi.org/10.1017/S0963548317000189), treat the extremum for edges in no triangle in a graph of prescribed order and size. Here fixed edges can participate in triangles. Their triangle incidences in the graph with interior pairs removed are bounded by actual contacts. The elementary degree estimate in section 2 of the vertex proof suffices.

The public semantic searches included perfect matching extension complexity and nontriangular edges. The latter had weak matches, remedied in part by the title search for triangular edges. The [same snapshots](checks.md#comparisons) under both preprint and published identifiers gave nine S2AG citations for Sinha and three for Gruslys and Letzter, with no S2AG references for either. The Crossref subset returned one reference and one citation for the latter and none for the former. These are incomplete and the editions have not been reconciled throughout. Priority remains open.
