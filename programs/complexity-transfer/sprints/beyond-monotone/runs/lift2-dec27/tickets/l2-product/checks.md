# Checks of the one-bit projection and routing

The [main proof](product.md), [dense comparison](dense.md) and [high-girth argument](girth.md) are hand derivations. This record separates the formal implications from finite tests and the assumptions that remain.

## Lean

Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust level zero, warnings as errors. The names below are the printed declarations, omitting their namespace prefixes.

[Exterior.lean](Exterior.lean) represents each input tuple by an assignment zeroed outside its block star. A typed incidence condition ensures that variable edges incident to a vertex all belong to that vertex's block. A projected word queries just that block port when all exterior addresses are one. Raw row containment is existential. A negative word has a single Bob witness for all its present ports.

* `positive_all` chooses independent witnesses and combines them into one global row.
* `split_column` proves the product identity for an arbitrary present tuple and a single active block. All mask bits are applied on exterior edges.
* `negative_one` extends an arbitrary negative block regardless of the other words.
* `exact_test` proves the converse by taking the zero Bob column in the active block and top elsewhere. It assumes odd total charge and cancellation of every exterior edge in the sum of vertex equations. These are supplied by the graph model. It does not assume expansion or any connectedness. The component characterization of the resulting boundary condition is by hand.

[Routing.lean](Routing.lean) checks four steps of [the high-girth argument](girth.md).

* `fixed_component` derives equality of the reachable sets in the unused and fixed graphs away from the reserve, assuming each restored edge reaches it. Use both orientations of every edge.
* `span_surplus` checks the exact edge surplus identity after adding the first-to-last spans. The inputs are the degree sum in the fixed component, the total count of hits and the per-span relation between edges, hits and fresh vertices.
* `select_routes` proves simultaneous selection from per-component rate bounds by double counting, without independence between the bad events of different components. Apply it to the finite uniform space of hub, track and arc choices, with each event an indicator and the base paying for long paths.
* `surviving_cut` checks the loss from removing damaged source edges and a cycle edge when the smaller original shore has size at least a third of a component of at least half the original order. Its inputs include the original expansion inequality and $`h_0t\ge32`$.

All eight `#print axioms` reports use only `propext` and `Quot.sound`, with `Classical.choice` additionally used by `positive_all`, `exact_test`, `fixed_component`, `select_routes` and `surviving_cut`. These local proofs leave the construction of the paths, the entropy and probability bounds, and the circuit and lower-bound composition to the hand arguments. No local rebuild of the external lifting release is claimed.

## Exhaustive and symbolic tests

[verify.py](verify.py) runs these separate checks.

1. Use two disjoint edges as singleton-charged blocks in a four-cycle and a complete graph on five vertices. Enumerate **all** pairs of local port words for every odd charge. Check the entire positive fiber, all negatives, arbitrary inactive words, the external feasibility test and the converse from just one zero column. The cycle has four feasible and four infeasible charges. All sixteen charges on the complete graph work. Among 6,144 word and charge cases, 1,680 cases with one positive and one negative block show why this is a partial AND. Setting the exterior addresses to zero fails 36 of the feasible active zero-column tests.
2. For the five-vertex insertions, enumerate all $`2^{22}`$ pairs of local address and Bob assignments, including both links. Of these 82,944 satisfy every vertex. Every surviving pair gives a singleton intersection of the link masks. All six passing pairs occur. No empty mask survives. The analogous tests of the core vertices cover the single vertex and all $`2^{20}`$ pairs on the clique with four links, with 120 and 55,296 satisfying pairs respectively.
3. Test the reverse map at all nine single-edge letter pairs and all $`16\cdot6^4`$ orientations and passing letter pairs on a star for each core type. The parity equality holds at exactly 10,368 cases per type. Verify the explicit gate counts and the four-regular replacements of the complete graph of order five and the octahedron for all singleton choices. Their expanded orders are 55 and 69. This tests local witnesses in the [dense reduction](dense.md).
4. Reuse the [earlier finite host constructors](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/replay.py), checking the committed Git blob identity before loading them. Even after deleting **every** edge of the original tuple guest, the remaining graphs on 701, 2,367 and 781 vertices are connected. For each of four anchors in each host solve the exterior tree equations on affine forms in $`v-1`$ independent charge bits. The remaining core bit enforces odd total. The result is one singleton at the chosen anchor for all these charges, zero mask on every guest edge. This tests the correction used simultaneously at all scales.

## Reserve cycle

[reserve.py](reserve.py) realizes the larger cubic graph for a four-vertex complete guest. It checks every incidence, hub, track and arc direction locally. Every simultaneous hub assignment is then tested with seeded track and arc choices, followed by 64 additional seeded trials per value of $L$. These tests check exact edge and vertex counts, disjoint routes and reachability of every representative except the selected hubs on the unused edges of the larger graph.

The physical test host subdivides these edges, matches representatives and supplies cycles through segment interiors to make degree four. It deliberately includes short cycles meeting just one segment. The tests check fixed components, the first-to-last surplus identity, deletions of long segments and reconnection using at most one affected route per component outside the reserve. The fixed matching pairs candidates across two pairs of clusters. In the exhaustive hub sweep the number of isolated hub pairs summed over all choices is exactly $`2L^3`$, attaining the expected upper bound $`4/(2L)`$ per choice.

| Hubs per group | Larger cubic order | Physical order | Routing trials |
|---|---|---|---|
| 2 | 224 | 2,364 | 80 |
| 3 | 288 | 2,983 | 145 |
| 5 | 416 | 4,316 | 689 |

These 914 controls exercise the repair procedure. Their small girth does not test the asymptotic rate of surviving components in (9).

## Replay

From the repository root with the sibling Mathlib build available, run

```sh
(
set -eu
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product
python3 -B "$d/verify.py"
python3 -B "$d/reserve.py"
node graph/github_math.cjs "$d"/*.md
test "$(git -C "$HOME/Workspace/math/.lake/packages/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
"$HOME/.elan/bin/lean" --version
for file in Exterior Routing
do
  "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$d/$file.lean"
done
)
```
