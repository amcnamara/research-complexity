# Evidence for the simultaneous restrictions

[Reader](decoder.md) · [Drawing and spectrum](spectrum.md) · [Both inspection problems](inspection.md)

## Finding and boundary

The supervisor's proposed transfer works in this derivation. The result for [symmetry](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/OBLIGATIONS.md) is a simulation of general inspectors, with the clock and endpoint conventions preserved. The [previous bipartite detour](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/units.md) contains a subdivision of $`K_{3,3}`$ after closing even a short unit by its site edge. The [earlier planar cubic drawing](https://github.com/amcnamara/research-complexity/blob/719e0c8337460fe2f62168d7c0c5fae3b3b9a4ba/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-planar/planarity.md) groups ports differently. This combination needs both a new detour and a simultaneous choice of the two cycle senses before clipping. Exact half forces a full decoder on the same graph. Each accepted time $t$ costs precisely $`(60(q_M+5)+50)(t+1)^2`$ vertices.

For these connected planar bipartite cubic inputs a prescribed inspector would imply $`\mathrm E=\mathrm{NE}`$ and follows from that equality. An inclusive inspector is equivalent to full bounded order inspection. Both results are **candidates for independent review**. They establish neither existence nor nonexistence of the inspectors. There is no priority claim.

## Comparison with published results

* [Dawar and Kopczyński, LMCS, definition 2.3 and theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) replace partial injective functions by graphs of maximum degree three with colors at linear cost. [Section 6, especially theorems 6.3 and 6.4](https://lmcs.episciences.org/4050/pdf#page=17) treats ordinary planar spectra and the need to respect a drawing when changing degree. Here the rule has only two variable names and gets no colors or drawing. Its external test counts singleton choices on one graph with every degree three and both connectivity and bipartiteness. Hardness under reductions allowing linear output length also permits a language-dependent expansion factor.
* [Kopczyński and Tan, LMCS, theorem 1.1](https://lmcs.episciences.org/4465/pdf#page=2) transfer binary-relation spectra to undirected bipartite graphs at affine cost with at least three variable names. The external count here is central. A new singleton interpretation is evaluated at each start while sharing the rest of the structure.
* [Esperet and Lévêque, sections 3.1–3.2](https://arxiv.org/pdf/2102.04133#page=4) recall the rotation criterion. [CLOCK's certificate](https://github.com/amcnamara/research-complexity/blob/1aa4544ace3aaf94fbc15da8aeb841f2c4290f4d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-planar/inspection.md#recognition-of-an-arbitrary-witness) supplies the centralized test. The reverse translation here counts orbits with fixed-point reachability and an ordered comparison of two sets of pairs. The endpoint uses [Chen and Flum, theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) with the bounded semantics and both polarities as detailed in [inspection](inspection.md).

I searched the shared program, historical and academic indexes and checked primary statements. Terms included planar spectra, bipartite graphs, degree three, two-variable spectra, rotation certificates and surface embeddings. Stale historical and DOI vectors limit those matches to lexical search. The academic snapshot reported arXiv release 316 through 25 December 2026, S2AG CS v2 of 10 November 2026 with citing years from 2020 and July 2026 Crossref links. Queries in both directions under publication and preprint identifiers for the two spectrum sources and the rotation source had partial coverage. Outgoing lists were missing for the spectrum sources. The negative search is inconclusive.

## What was tested

* [cubes.py](cubes.py) verifies both directions of the local reader, the distance table and diameters. In a closed ring the nearer-site continuation test ties at the two members of $A$ and at $c$ in a short unit, and at the first $w$ in a long unit. The missing-neighbor test selects just $p$ in all four cases.
* [drawing.py](drawing.py) checks both mirror choices for all 578 rectangle and orientation combinations with side lengths one through seventeen. It compares the permutation tables with [CLOCK](https://github.com/amcnamara/research-complexity/blob/3de535068cbeadb1d0d4fb7a66a988201ad43e3f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cubic/blocks.py) and checks every missing or present logical step. It then constructs 22 shuffled cubic graphs totaling 163,560 vertices, with both mirrors of squares of sides one through seven and four nonsquare rectangles. Every rotation passes [the face-walk test](https://github.com/amcnamara/research-complexity/blob/1aa4544ace3aaf94fbc15da8aeb841f2c4290f4d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-planar/certificate.py). Reversing one hub spoils the certificate in each. [orient.py](orient.py) exhausts 8,487 choices of full-face orientations through side six. Just the paired choices survive the opposite split test for every nonsingleton side.
* [reader.py](reader.py) uses adjacency and the start, with fixed rule parameters. It compares the decoded owner and vote against separate construction data on every one of 14,100 starts for squares of sides one through four at $`q=2`$. It audits the four-cycle deletion, degrees, disjointness and coverage bound. It reuses [the earlier layer operations](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/blocks.py). The Python tests implement the finite operations directly, without generating the fully expanded syntax.
* [experiments.py](experiments.py) rejects crossed permutation types even with a valid plane rotation, a misattachment between two short units and a switch splitting two cube interiors. A reversed long chain still passes with the correct new first copy. Swapping one internal perfect matching preserves votes. Two opposite three-cycles on three cells attain 615 of 1,230 votes under the empty rule, yet contraction gives $`K_{3,3}`$. This tests the need for a separate guard for arbitrary descriptions.
* With the [history fixtures](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/integration.py) that script tests one common 14-letter sample alphabet and instruction list on sides one through three, with 595, 2,380 and 5,355 votes. A disconnected union of sides two, two and one also attains 5,355 of 10,710. The joined four-by-two rectangle obtains only 2,975 of 9,520. Changing a parity, initial data or carry in the side-two example, extending its alphabet for that trial, gives respectively 0, 1,875 and 1,875 of 5,000. The common alphabet is a test fixture, independent of the size query on these examples.
* [guard.py](guard.py) compares ordered rank tests with the face count on every rotation of the cube, $`K_{3,3}`$ and $`K_4`$ under cyclic order shifts and reversals. Respectively two, zero and two rotations pass Euler. The last graph fails bipartiteness. All 40,320 vertex orders pass with one fixed plane rotation on the cube, with 20,160 successful first choices for a fixed half-set. Sorting neighbors by the auxiliary order yields **zero** plane certificates there.

## Formal coverage

Lean 4.19.0 at trust zero checked [Selector.lean](Selector.lean) and [Faces.lean](Faces.lean). The former proves uniqueness and existence of the chosen candidate from the rival and outside-neighbor conditions and derives tightness from the two counting bounds. The latter propagates opposite senses on diagonally adjacent selected faces to the entire square. The printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`.

I also replayed the [coordinate proof](https://github.com/amcnamara/research-complexity/blob/f7531c6fe49f247d65cfa2838e578a4c18265f39/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-connected/Grid.lean), [closed-row obstruction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ClosedRows.lean), [direction translation](https://github.com/amcnamara/research-complexity/blob/3de535068cbeadb1d0d4fb7a66a988201ad43e3f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cubic/Blocks.lean), [square assembly](https://github.com/amcnamara/research-complexity/blob/3de535068cbeadb1d0d4fb7a66a988201ad43e3f/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-cubic/Assembly.lean), [overlap](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/Overlap.lean), [odd-walk test](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/Odd.lean), [coverage](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Cells.lean) and [rank comparison](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/Ranks.lean) with that same axiom ceiling. Only the rank lemmas from the last file are needed. These are conditional mathematical steps. The unary expansions and their hypotheses on graphs, plane drawings and minor argument, machine compilation, certificate translation and running-time arguments are hand proofs.

## Replay

Run from the repository root with the pinned Lean toolchain, sibling Mathlib cache and Python 3.14. The Python imports check hashes of the neighboring scripts.

```sh
x=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t="$x/logic-symmetry-plane"
b="$x/logic-symmetry-bipartite"
c="$x/logic-clock-cubic"
deg="$x/logic-symmetry-degree"
set -eo pipefail
prev="$x/logic-clock-connected"
ranks="$x/logic-check-balance"
work="$(mktemp -d "$PWD/$t/.proof.XXXXXXXX")"
trap 'for name in Grid ClosedRows Blocks; do if test -f "$work/$name.olean"; then unlink "$work/$name.olean"; fi; done; rmdir "$work"' EXIT
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
export LEAN_PATH="$work:$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_module() {
  "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "$@"
}
(cd "$prev" && check_module -o "$work/Grid.olean" Grid.lean)
(cd "$deg" && check_module -o "$work/ClosedRows.olean" ClosedRows.lean)
(cd "$c" && check_module -o "$work/Blocks.olean" Blocks.lean)
for f in "$c/Assembly" "$b/Overlap" "$b/Odd" "$deg/Cells" "$ranks/Ranks" "$t/Selector" "$t/Faces"; do
  check_module "$f.lean"
done
for name in cubes drawing orient reader experiments guard; do
  python3 -B "$t/$name.py"
done
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

## Next decision

An independent check should attack tied starts on wrongly identified detours and the cyclic order of surviving stubs at a transposition. The scope includes a single cell with two fixed points. Earlier checks of closed rows or rank arithmetic leave these issues open.

A distinct further restriction would be three-edge-connectivity. Deleting the two attachment edges of any detour disconnects the present witness. A transfer would need to replace that interface and still recognize disjoint cells. No such claim is included here.
