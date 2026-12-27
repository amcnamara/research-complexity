# Evidence and scope for bipartite balance

[Result](result.md) · [Units and votes](units.md) · [Cell checks](decoder.md) · [Reverse translation](reverse.md)

## What changes

The [symmetry obligation](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/OBLIGATIONS.md) calls for a simulation or separating case for general inspectors. The [specified comparison](https://github.com/amcnamara/research-complexity/blob/66019b44c9dbc976bdd75996d87e24873d4d6c94/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/result.md) already notes [the failure of one exit](https://github.com/amcnamara/research-complexity/blob/66019b44c9dbc976bdd75996d87e24873d4d6c94/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/evidence.md#next-decision). Here two exits and a different assignment of directions recover the comparison on **bipartite cubic inputs with no visible parts**. The key equality argument allows imperfect gluings in an arbitrary graph. At exact half the resulting global coloring is forced up to the usual choice of component flips. Even requiring bipartiteness of the witness does not relax the existence question in [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5).

This is a candidate derivation. There is no independent verdict on the new graph construction. No existence or nonexistence conclusion for the full inspector, class separation or priority claim follows here.

## External comparisons

* [Kopczyński and Tan, LMCS 14(2:4), Theorem 1.1](https://lmcs.episciences.org/4465/pdf#page=2) give an affine spectrum transformation from binary relations to undirected bipartite graphs using the same number of variables, with **at least three** variables. Their target uses ordinary satisfaction. The present interface uses two reusable names plus a singleton interpreted successively at every vertex of one graph, an external half test and degree exactly three.
* [Dawar and Kopczyński, LMCS 13(4:6), Definition 2.3 and Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) transfer spectra of partial injective functions to maximum degree three at linear cost, with unary colors and general first-order syntax. Exact cubicity, the bipartition constraint and recovery of all eligible positions from one start are additional requirements here.
* [Kopczyński and Tan, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) give semilinearity for two-variable logic with counting. The external condition here compares outcomes of changing a predicate on the same graph. The [sixteen-point pair](reverse.md#a-sixteen-vertex-test) illustrates the distinction from an unmarked counting test. Even the new compiled positive spectra are ultimately periodic as sets of numbers. If nonempty with least size $a$, each occurring residue modulo $a$ contains every size in that residue from its first occurrence onward by adjoining a graph of order $a$. This observation gives no uniform way to decide emptiness or compute the first size.

I searched the program and historical records, paper matches with semantic search, academic titles, references and citing records, and primary statements. Search terms included bipartite cubic graphs, two-variable logic, bounded degree spectra, first-order spectra over bipartite graphs and complete bipartite graphs minus an edge. The historical and DOI vectors were stale, leaving lexical matching there. The partial academic index reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and July 2026 Crossref links. For the three spectrum comparisons I checked both arXiv and publication identifiers. The indexed outgoing lists were empty and citation coverage was limited, including no citing matches for the first theorem. Neither the searches nor the elementary use of $`K_{3,3}`$ with one missing edge establishes novelty.

## Formal scope

Lean 4.19.0 checked the following files at trust zero. Printed dependencies were contained in `propext`, `Classical.choice` and `Quot.sound`.

* [Units.lean](Units.lean) proves the deficit obstruction from [Mathlib's two degree sums](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Combinatorics/SimpleGraph/Bipartite.lean#L203). It checks the exact eligible count, the strict detour inequality for eligible starts, the arithmetic of the two depth profiles and the two hub distances. Its printed statements use all three axioms.
* [Overlap.lean](Overlap.lean) proves disjointness from certificates for the four-cycle deletion, residual paths and identification at hubs. It permits the far endpoint to have arbitrary residual degree. Following a shared point to a survivor uses no axioms. Reaching a hub, forcing the nearer one and the final disjointness deduction use only `propext` and `Quot.sound`.
* [Odd.lean](Odd.lean) proves that the odd-walk relation is fixed and least without axioms, and proves the equivalence of no diagonal and existence of a two-coloring on symmetric inputs with all three axioms. A representative chosen in the proof for each component is unnecessary in the translated formula.

I replayed [coverage](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Cells.lean), [closed row totals](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ClosedRows.lean), [inclusive sums](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Inclusive.lean) and [rank matching](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/Ranks.lean) with the same axiom ceiling. The coverage and inclusive lemmas take $`C/2`$ as the half-cell parameter. The former uses [cardinality under injection](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Fintype/Card.lean#L226). The latter assumes the sum spectrum. Only the rank assertions in the last file enter the reverse proof.

The unary expansions and their agreement with the local graph operations, the layer profiles, the derivation of the disjointness certificates, the square and tape interpretations, and the full algorithms and resource bounds are hand arguments.

## Reproducible tests

The forward tests use shuffled adjacency tables and unary sets, directly exercising the proposed operations. The constructor knows the intended layout. The reader gets adjacency, alphabet size, the rule and one singleton at a time. No part, position or construction record is available to it. The diagnostics compare against the known layout or a predicted answer separately. These are finite controls. The tests do not parse an expanded sentence or quantify over all malformed graphs.

* [Unit profiles](blocks.py) used five graphs with both directions returning to the same cell. The tested alphabet sizes were $`1,2,2,8,13`$. The code checked both orientations of all units, both hub tables, all $1314$ eligible starts outside the hubs and the two-way ambiguity at all $1104$ short-unit middle vertices.
* [Complete cells](decoder.py) tested $93500$ starts in $90$ graphs. For one and two cells it covered every pair of permutations and all binary words. For three cells it covered every pair with the constant word and one distinguished letter. The entire map of successes to cell names agreed with the prediction from commutation and equality of adjacent letters. Exactly $34$ graphs balanced. A separate audit runs over every possible cell name, including those with a failed rule. It checks disjointness, sizes, which vertices lie on four-cycles and the residual distances along all arms.
* [Adverse joins](adverse.py) checked $32926$ starts. Reversing all six long detours changed twelve positions in the eligible set and retained half. Cross-linking two short detours defeated the check. For $`2,3,4`$ sheets, twisting a tip join or shifting both routes of one unit together gave $`326,489,652`$ successes respectively. Twisting only the direct edge, a single attachment or a single edge between twin groups gave zero in all nine cases. Each is a genuine graph cover obtained by matching copies of each edge cyclically, preserving the original coloring.
* The same file tests all three one-cell tip matchings, including a nonbipartite negative control. Matching two outgoing tips across components and likewise the incoming tips is globally bipartite after flipping a component. It leaves only a separate intact cell voting, with $163$ successes among $978$ starts. Of all $24$ bijections from outgoing to incoming tips of two cells, all bipartite, precisely the four respecting the two permutation types balanced.
* [History tests](histories_bipartite.py) checked $49014$ starts in fourteen graphs with alphabets restricted to the fixtures. The script checks digests of the [girth fixtures](https://github.com/amcnamara/research-complexity/blob/66019b44c9dbc976bdd75996d87e24873d4d6c94/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-girth/histories_girth.py) and dependencies, which in turn check [the degree fixtures](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/integration.py). Four graphs of side one used three letters and ten graphs of side two used thirteen. Single squares, disjoint repeats and a shifted join worked. Missing cuts, bad carries, a wrong join and an initial tape error defeated balance. In the joined pair a single initial error reduced $3608$ successes to $3157$ at order $7216$. Underlying controls included $4094$ single-field changes, $32$ timers and $79872$ unary comparisons.
* [Reverse tests](reverse.py) exercised all labelled cubic graphs on four, six and eight vertices, respectively $`1,70,19355`$ tables of which $`0,10,840`$ are bipartite. It compares the fixed point with an independent coloring traversal and the matching recurrence with zipped ranks. The two sixteen-vertex examples, the twelve-point guard failure and zero were checked separately. For the twin minimum it enumerated all bipartite tables up to permuting rows for part sizes three through seven, respectively $`1,1,22,550,16700`$ representatives with labelled columns. None balanced. The [argument for minimality](reverse.md#minimality-for-this-sentence) is independent of enumeration.

## Replay

From the repository root with Python 3.14 and the checked-in Lean toolchain, using the sibling Mathlib package cache, run the following.

```sh
set -eo pipefail
x=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t="$x/logic-symmetry-bipartite"
deg="$x/logic-symmetry-degree"
git diff --exit-code 66019b44c9dbc976bdd75996d87e24873d4d6c94 -- "$x/logic-symmetry-girth"
git diff --exit-code 6bccf8a91ff0ad0fd379e548d16a485af53ca1d9 -- "$x/logic-symmetry-regular/comparisons.md"
git diff --exit-code 65c92b2356fd6c203e4bb7815879cd642ee42c06 -- "$deg"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$x/logic-synth-orders/trace.md"
git diff --exit-code 651ce79259ccf27811277e491d95b28a2e394075 -- "$x/logic-check-balance/review.md" "$x/logic-check-balance/Ranks.lean"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in "$t/Units" "$t/Overlap" "$t/Odd" "$deg/Cells" "$deg/ClosedRows" "$deg/Inclusive" "$x/logic-check-balance/Ranks"
  do
    ~/.elan/bin/lean --trust=0 -j1 -DwarningAsError=true "../$f.lean"
  done
)
for f in blocks decoder adverse histories_bipartite reverse
do
  python3 -B "$t/$f.py"
done
for f in squares histories paths
do
  python3 -B "$deg/$f.py"
done
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

## Next decision

Seek an independent test of the [translation lemma](decoder.md). First try to make a deleted position belong to two checked cells with incompatible nearest hubs, or to make the short-unit ambiguity occur at a counted position. Either would reopen extraction or completeness. Reviews of earlier cost arguments do not cover these conditions.

A distinct successor would combine the bipartite promise with exclusion of four-cycles. The present copies force four-cycles, which both supply the twin groups and distinguish detours in the disjointness proof. The previous one-exit construction already fails by the two degree sums. Can a longer two-exit graph give a different intrinsic test for its interior and determine every group size? This question is outside the present claim.
