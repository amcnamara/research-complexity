# Scope and verification for the cubic comparison

[Result](result.md) · [Diamond encoding](diamonds.md) · [Nearby cases](comparisons.md)

## Prior work and external significance

The ticket concerns [symmetry at the uniform model-checking endpoint](https://github.com/amcnamara/research-complexity/blob/05d818df6f714f94660e71442ed027776faa230d/programs/uniformity-logic/OBLIGATIONS.md). The candidate change is that exact balance on **cubic** inputs still suffices. The regularity constraint removes the earlier leaf test and the degree-two tail. The same graph must now provide a recoverable direction from each of half its vertices, with no extra predicate encoding position. An inspector may use any deterministic algorithm with a polynomial for each description. The comparison does not assume symmetric access or a computable polynomial degree.

* [Dawar and Kopczyński, LMCS 13(4:6), Definition 2.3 and Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) transfer spectra of partial injective functions to graphs of maximum degree three with a linear size change. Their formulation allows unary predicates and unrestricted first-order syntax. Exact degree at every vertex, no unary colours except the moving singleton, two names, and the external exact-half count all matter here.
* [Oum, Perfect Matchings in Claw-Free Cubic Graphs, p. 3](https://mathsci.kaist.ac.kr/~sangil/pdf/2009claw.pdf#page=3) ([published record](https://doi.org/10.37236/549)) describes strings of diamonds replacing edges. The elementary graph operation is established. We use distance layers from one marked point, exact neighborhood tests and an accounting of which vertices can vote. Our hubs can have three pairwise nonadjacent neighbors. We use no decomposition theorem requiring claw-freeness.
* [Kopczyński and Tan, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) proves semilinearity of ordinary two-variable counting spectra. The external test here ranges over interpretations of a retained singleton. The [twelve-point example](comparisons.md#an-instance-on-twelve-vertices) distinguishes the operations on individual graphs. Even the new compiled spectra are ultimately periodic as sets of numbers. For a nonempty such spectrum with least element $a$, each represented residue modulo $a$ contains every number in that residue from its first occurrence onward by adding copies of $a$. This argument supplies no uniform means to find $a$ or decide emptiness.
* [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) give undecidability for finite satisfiability with repeated exact-half quantification. Our question concerns one external comparison and all unary horizons. The clock and expense of writing queries are separate requirements.
* The imported row comparison uses [Kari's rational multiplication construction, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) and the multipliers and telescoping principle in [Siefken, v2, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4). The [pinned square argument](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) supplies the finite cut and carry conditions and checks the two limiting cases of closed rows and finite squares.
* [Chen and Flum, Definition 5](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4), [Definition 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) give the uniform endpoint in the author version. The connection in [the result](result.md#consequences-and-limits) is a deduction from the two translations. No existence verdict, class separation or identification of statement numbers across editions is claimed.

I compared the program index and historical graph, semantic paper matches, academic title searches, references and citing records and primary texts. Terms included cubic and regular graphs, two-variable logic, bounded-degree spectra, strings of diamonds and percentage quantification. The historical vectors were stale, leaving lexical matches there. The partial academic sources reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December 2026 and July 2026 Crossref links. I checked both preprint and publication identifiers for the two spectra results and the diamond paper. Their indexed reference lists were empty despite some citing matches. One broad full-text query was incomplete and I repeated the search by titles and identifiers. Priority is unresolved.

## Published inputs and formal scope

This extends [logic-symmetry-degree](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/result.md) at the requested revision. Its [old ports](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) were known before this assignment. The [timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) and [rank comparison](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/review.md#reverse-sizes-and-uniformity) are also reused. Reviews of earlier results give no independent verdict on the new encoding.

Lean 4.19.0 checked the new statements with `import Std`.

* [Recovery.lean](Recovery.lean) proves the size identities, bounds on the marker depth, injectivity of the terminal code and the inequality for the two lengths. Its `recover` proof checks the plain-layer arithmetic for all eligible positions, including both middle vertices by their common offset. It assumes the layer profiles derived from the graph. The cap can imitate three plain layers but fails the continuation condition.
* [Geometry.lean](Geometry.lean) permits several listed occurrences of a vertex. Given the two route lengths, local lifting and endpoint properties, `forced` proves that every path reaching a hub in at most the shorter length ends at the designated hub. Given a walk attaining that length, `closest` supplies uniqueness of the closest hub. From such anchors and identification at a shared hub, `noOverlap` identifies the cells.

I replayed [coverage](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Cells.lean), [closed rows](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ClosedRows.lean), [increasing costs and sums](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Inclusive.lean) and [matching ranks](https://github.com/amcnamara/research-complexity/blob/651ce79259ccf27811277e491d95b28a2e394075/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-balance/Ranks.lean) with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The coverage step uses [finite cardinality under injections](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Data/Fintype/Card.lean#L226) with $`c=C/2`$. The inclusive step assumes the sum spectrum. Only the rank statements of the last file enter the present comparison.

The printed axioms are at most `propext`, `Classical.choice` and `Quot.sound`. The new `unique` and `noOverlap` need none. The new code injectivity, nearer-end inequality, cap exclusion, forced-path and closest-hub statements use only `propext` and `Quot.sound`. The unary formula expansions, layer profiles, verification of local lift conditions from actual neighborhoods, shared-hub decoding, square and tape interpretation, compilers and costs are hand arguments.

## Finite controls

* [Cubic decoder](cubic.py) evaluated 15,616 starts on nine shuffled graphs. The decoder receives adjacency, alphabet size and a local rule. The general port tests use commutation and agreement of labels along links, including fixed points, mixed labels and noncommuting permutations. The initial single-cell runs used alphabet sizes $`1,2,4,11`$ and the longest allowed label code. The intended 1,984 voting starts all recovered their own hub.
* [Marker tests](mutations.py) tested all 260 legal switches of two internal edges in a 14-vertex window at a marker with its cap and adjacent diamonds. Among 199,680 starts, fourteen switched graphs retained exactly the intended set of votes and 246 yielded no votes. A separate shift of the marker by one diamond changed the recovered label, with 1,664 starts checked under the two label requirements. A cross between the two permutation types, a broken component beside a correct component and an extra clique gave another 3,076 starts with no balanced graph.
* [History integration](histories_cubic.py) checks digests and uses the earlier two-tape and carry tests with the new decoder. It tested every start on fourteen cubic graphs for sides one through three, respectively 2,688, 59,136 and 46,656 starts. Correct single, joined and separate squares passed. Missing cuts, a changed initial symbol, a wrong carry, a mixture with a defective history and incorrect vertical joins failed. The alphabet is limited to each group of fixtures. These scripts implement unary set tests on examples. They do not produce textual formulas for arbitrary input sentences.
* [Inspection](inspection.py) tested 66,066 positive-size binary tables through four vertices, the empty table separately, 33,867 simple graphs through six vertices including 71 cubic graphs, 50,362 order and start-set comparisons, the two connected twelve-vertex graphs and 106,496 inclusive comparisons. Pinned checks also passed for 983 commuting permutation pairs, 4,094 single-field history changes, 32 timer examples and 2,163 graphs of degree at most two.

## Replay

Run from the repository root with Python 3.14, the checked-in Lean toolchain and the pinned Mathlib environment. These commands use the package cache of the sibling math workspace.

```sh
set -eo pipefail
x=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t="$x/logic-symmetry-regular"
d="$x/logic-symmetry-degree"
git diff --exit-code 65c92b2356fd6c203e4bb7815879cd642ee42c06 -- "$d"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$x/logic-synth-orders/trace.md"
git diff --exit-code 651ce79259ccf27811277e491d95b28a2e394075 -- "$x/logic-check-balance/review.md" "$x/logic-check-balance/Ranks.lean"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in "$t/Recovery" "$t/Geometry" "$d/Cells" "$d/ClosedRows" "$d/Inclusive" "$x/logic-check-balance/Ranks"
  do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$f.lean"
  done
)
for f in cubic mutations histories_cubic inspection
do
  python3 -B "$t/$f.py"
done
for f in squares histories paths
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

**Next decision.** Independently test direction recovery and the no-overlap claim on malformed cubic graphs with returning joins. A failure to lift a path across a reverse arm would reopen the proof. A distinct further question is whether requiring a connected cubic graph **without bridges** still permits the same comparison. Each present cap has a single attachment edge, and cutting it disconnects that cap.
