# Transfer record and checks

[Conclusion](result.md) · [Single-read counterexample](seam.md) · [Finite windows](windows.md) · [Packing](packing.md)

## Prior prediction and decision

The [receiving assignment](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/results/logic-symmetry-degree.json) first challenged the single-component strategy with extra cycles, missing marks and malformed boundaries. Its [published decision](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/result.md) allows nonempty sums of accepting squares. The proof needs exact balance to force coverage. Its [port argument](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) establishes disjointness earlier, before any vote count. The comparison here relies on that earlier property.

The receiving assignment had closed before this transfer. The recorded starting prediction was that enlarging the tails would absorb fixed loss but a single broken transition might defeat increasing slack. The first test was an empty source and unbounded false positives. The test succeeds against the old square rule. The decision here is to **retain the local decoder and replace the grid test**. Exact coverage is unnecessary for the inclusive reduction. No post-transfer decision by the receiving owner is known. Uptake and independent review are pending. The [prior small-minority result](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/result.md) supplied the competing explanation via bounded-degree locality.

For review, first try a missing bundle reached by many inverse walks, then a short diagonal displacement in a nearly unmarked window. The proof limits the preimages separately for each word, and excludes diagonal periods by recognizing the grid away from the boundary. A simple control for omitting the tile layer is a cutless torus with constant positive signs, all blank, no heads and a repeated loop index on every row. The loop machine in [the counterexample](seam.md) has no genuine acceptance. All the other tests pass even if both generators in a pair are the **same** arbitrarily long cycle. This explains the need for position information inside unmarked regions.

## Inputs and closest comparisons

* [Durand, Romashchenko and Shen, v7, Section 2.1, Proposition 1 and Theorem 2](https://arxiv.org/pdf/0910.2415v7#page=5) give the simulation definition, period descent on the plane and existence of self-simulating tiles. The [JCSS version](https://doi.org/10.1016/j.jcss.2011.11.001) also credits Ollinger for the existence theorem. The two finite radius tests, quantified window size and use with cut computations are deductions here. Their [Theorem 12](https://arxiv.org/pdf/0910.2415v7#page=36) concerns filling a square hole with a surrounding annulus. Here failures may be adversarial, the point set is finite and even the generator equations may fail.
* [Becker and Mosheiff, Theorem 1.16](https://arxiv.org/pdf/1811.00578#page=5) ([IMRN record](https://doi.org/10.1093/imrn/rnaa017)) bound the distance of approximate abelian actions from exact ones polynomially in their defect. Repairing commutators alone supplies no guarantee that letters still encode a valid computation. The path count works with the completed permutations directly and uses only local commutations.
* [Dawar and Kopczyński, v4, Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/1609.01789v4#page=4) ([LMCS](https://lmcs.episciences.org/4050)) give a linear degree-three encoding of spectra for partial injective functions with unary relations and unrestricted first-order sentences. Here every tag and plane letter costs graph vertices and all navigation uses two names from the chosen singleton. [Bednarczyk, Orłowska, Pacanowska and Tan, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) ([preprint](https://arxiv.org/pdf/2106.15250#page=8)) give undecidability of finite satisfiability with exact half available internally in two-variable formulas. The present comparison uses one external inequality, a degree cap and a unary horizon.
* [Chen and Flum, Definitions 5 and 6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=4) give the endpoint used here. [ECCC TR10-008, Theorem 7](https://eccc.weizmann.ac.il/report/2010/008/download/#page=5) has the same comparison. The first locator is the author copy, with the [conference record](https://doi.org/10.1007/978-3-642-14162-1_27) used for discovery. P-boundedness is distinct from effective P-boundedness. A p-optimal system requires polynomial-time translation per competitor. Length bounds alone do not settle the stated endpoint.

### Discovery coverage

The program index on 27 December 2026 returned the two degree results above. A broader lexical and semantic search for approximate local constraints, commuting permutations and tilings had stale local vectors and no decisive additional match. Academic searches used variants of fixed-point tile sets, sparse errors, robust tilings, almost commuting permutations, polynomial stability, bounded-degree spectra and two-variable counting. The local snapshot reported S2AG CS v2 dated 10 November 2026, with CS-to-CS edges for citing years from 2020 and abstracts from 2018, arXiv release 316 with updates through 25 December, and the July 2026 Crossref to arXiv data.

Both directions of the local citation graph were queried under the tile and stability preprints and journal identifiers, both graph-spectrum identifiers, the percentage preprint and conference identifier, and the Chen–Flum conference DOI. There are gaps. For example the tile preprint had twenty indexed citations and no outgoing S2AG references. The journal DOI did not resolve to an S2AG corpus entry. Neither stability identifier resolved there. Online searches checked the primary statements linked above, nearby work on errors in tilings and local graph constraints. No claim of priority follows. Any attribution decision should include comparison with quantitative local recognizability, error-tolerant tilings, graph spectra and related unpublished work.

## Reproduction

Run from the checkout root with Python 3.10 or later and the repository Lean 4.19.0 toolchain. For the finite cardinality proof the prebuilt [Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b) and its dependencies are used.

```sh
set -eo pipefail
r=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
p="$r/logic-synth-slack"
git diff --exit-code 65c92b2356fd6c203e4bb7815879cd642ee42c06 -- "$r/logic-symmetry-degree"
git diff --exit-code 19d696ed377e8dfcbc99e6f085cee1feb6da1e44 -- "$r/logic-synth-degree"
git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$r/logic-synth-orders/trace.md"
for f in seam bundles stress
do
  python3 -B "$p/$f.py"
done
(
  cd lean
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Transport.lean"
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Packing.lean"
)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

* [Single grid](seam.py) checked the one-read fault at 93,664 local cells on sides two through 65, with exactly one failing cell per square. It ran all 3,918 first vertices for two reduced letter tables and obtained 1,673 true votes. For the displayed full Cartesian alphabet, $`c=221275`$, the first qualifying side of this false family is 333 by integer arithmetic. No graph that large was materialized.
* [Bundles](bundles.py) reads all 14,880 starts in three degree-three graphs, using the pinned receiver decoder for cell structure and its sample equation replaced by the interpreted-generator tests. One tuple with eight tags suffices here. A fixture with the two port permutations noncommuting but all eight interpreted generators commuting gave 2,480 of 4,960 true. A tag error and a cycle of length sixteen with correct tag increments each gave zero. The Python readers verify the digests of the original ports and square controls.
* [Stress tests](stress.py) checked 525,824 threshold splits through size 1,024, 198 volume extremes and 2,268 boundary losses in zoom steps. On four points with three permutations and a binary plane field, 30,048 clean views passed, including 15,456 with failures elsewhere. An origin-only version gave 8,160 errors. After deleting points in products of eight cycles the test made 774,440 signed walk comparisons and counted 3,176 failures of commutation across the fixtures, within the charged bounds.
* [Transport](Transport.lean) proves the prefix swaps, horizontal edge consistency and path transport on overlapping windows, assuming the local tests on the required sites. [Packing](Packing.lean) proves the clean collision from the visit permutations, their cardinalities, the loss estimate and the vote assumptions. It also checks the scale inequality for period descent. Each file prints its theorem dependencies. Only `propext`, `Quot.sound` and in some proofs `Classical.choice` occur.
* The finite tests use smaller alphabets or numeric abstractions. They do not instantiate the self-simulation search or the full formula expansion. The external tile theorem, compactness, interpretation of graph walks, computation rectangles, conversion of a clean collision to a history, time analysis and logical reductions remain hand arguments. The prior exact-balance reviews do not certify this change.
