# Which shell bits remove the cost of a second read?

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md) with consequences for alternative.** For exact membership at a proposed triangle, selecting just **14 of 144** truthful bits at radius nine can eliminate all repeats in the original encoding. Moving one selected bit can restore a linear cost. With whole two-bit labels the minimum is **12 of 72 sites**. These are worst-case guarantees over the printed descriptions. The placement criterion covers every single informative square-corner radius of the original rim.

## Decision and proof

Keep the exact [address, selector and observation model](windows.md). A mask is fixed before the input. The three centre labels are withheld. Give all positions their full cost and allow arbitrary responses on untruthful observations. A deterministic scan uses one common sequence for the fixed description and has width $w$ and $D$ distinct reread positions.

* In raw names a mask works for **all** valid graphs at constant width with no repeats if and only if it intersects every row of the [difference table](windows.md#a-test-on-the-positions-alone) for its radius. In [Packing.lean](Packing.lean) the lists `bits2Rows` through `bits9Rows` give the exact tests. Number positions from the southwest corner counterclockwise, starting at zero. At position $i$, bits $`2i,2i+1`$ test labels one and two respectively, both set outside. Use `sites2Rows` through `sites9Rows` for whole labels. A mask containing any one of the corresponding optimal sets suffices. The intersection test also handles masks containing no minimum set.
* The [placement counts and raw upper bound](windows.md#minimum-local-observations) follow by an exact diagonal test and finite classification. For radii two through nine the minimum bit counts in order are $`6,9,14,9,10,8,10,14`$. They need not increase with radius. More than one site can supply the same information and the site giving a needed distinction can change with the radius.
* The converse requires a [six-local realization](realize.md) of each missed test and [a width bound](segments.md) using the **same** graph for both possible answers. A missed row allows a family with $`D+\log_2 w=\Omega(m)`$. The bare scan has $`O_K(m)`$ extra reads at fixed proposal locality $K$. The lower bound survives any fixed number of true absolute coordinates, chosen before the construction. A single family independent of the failed row suffices at locality twelve. All descriptions in the lower bound have a constant common colour.
* At radius nine [two masks differing by one exchange](exchange.md) give the same contrast on the earlier paired family, even after every bounded two-way change if we start with the sixteen-bit choice. **On that family** one absolute coordinate permits zero repeats in raw names and a change of row sizes two in both directions can remove the saving. For the general lower bound under changes of names we impose a forward occurrence cap as well as a row cap, with the degree chosen for those caps. [A paired XOR of coordinates](segments.md#directions-of-transfer) preserves the entire raw classification.

Here is a direct way to see why a gap length by itself loses information. Start with a full shell, remove both bits at every position on a consecutive arc and use raw names. One lost site is always safe. Of the $`8t`$ possible starting points, the second column counts those where losing the next site too already permits linear distinct repeats. The third column is the longest gap that is safe **somewhere**.

| Radius | Bad starts for length two | Longest safe gap | Number of starts attaining it |
|---:|---:|---:|---:|
| 2 | 4 | 5 | 3 |
| 3 | 10 | 5 | 1 |
| 4 | 14 | 5 | 1 |
| 5 | 6 | 8 | 2 |
| 6 | 8 | 9 | 2 |
| 7 | 8 | 11 | 2 |
| 8 | 6 | 13 | 2 |
| 9 | 12 | 12 | 2 |

At radius nine the two safe starts for length twelve are $`(9,-7)`$ and $`(4,9)`$. The pair starting at $`(-6,-9)`$ deletes both bits numbered 6 and 9 in the first difference. For a comparison that also tolerates bounded two-way changes, the [four-site gaps](exchange.md) retain the same number of bits while crossing a tile seam in just the hard example.

## Exposure and changes of argument

I wrote [the full-shell analysis](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/checks.md) and the preceding local-change and address arguments. This is a continuation. Before the new comparisons I recorded a prediction that a few port traces at nine suffice, while missing a short transition leaves equal observations on the two shores of the earlier product. I had seen the assignment's adverse test. The equal-cardinality separation worked. On the paired example the cycle picture could remain indistinguishable at the chosen positions, but corrected constancy could already be checked during the coordinate comparison. It would have been too strong to require the observations alone to distinguish that cycle.

A remaining problem was whether a local collision could always force a cost despite address-dependent preprocessing and two data copies on the diagonal. The first general test used deletion of one arrow controlled by a graph independence condition. This gives sharp cardinality at nine but misses placement constraints. Comparing every minimal difference revealed two further possibilities. The ambiguous patterns might exchange two distinct arrows, or change the mate of one local index. I then tested a second group of independence conditions and a move to the flag block recording all failures. The counting argument uses both directions of crossing and never requires correctness on a fabricated suffix. It applies even with guaranteed alignment of the addresses used for the lower bound.

## Comparisons and attribution

* [Kontogiannis et al., v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23) already associate triangles and signs with endpoints. [Friedl, Ivanyos, Santha and Verhoeven, v1, Theorem 2](https://arxiv.org/pdf/quant-ph/0505185v1#page=6) give an oriented boundary identity. Here the [particular rim](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md) and its offsets matter. A subset of shell bits need not support a boundary sum. The [previous hidden-site proof](https://github.com/amcnamara/research-complexity/blob/1b692fc0d399da093e67762aa7c2e760bf65702c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-trusted-face/hidden.md) is an input to the paired comparison only. The raw converse uses actual opposite patterns inside one graph without invoking that product bound.
* [Fenn and Moscato, JMLR 2017, `2.2.1](https://www.jmlr.org/papers/volume18/17-007/17-007.pdf#page=8) state the minimum feature set problem for opposite target labels. Compare [the test cover formulation, `1](https://arxiv.org/pdf/1212.0117v1#page=1) for all pairs. The table criterion is ordinary feature selection with the type known. A missing feature test alone says nothing about scans allowed to see the address. The extra step is the converse realization for all minimal missed tests.
* [Borodin, Razborov and Smolensky, Computational Complexity 1993, Theorem 1](https://www.cs.toronto.edu/~bor/Papers/lower-bounds-read-k-times-branching.pdf#page=4) decompose syntactic bounded-read programs by small supports. [Jukna, TCS 2008, author abstract](https://web.vu.lt/mif/s.jukna/papers/expanders.html) treats replication along accepting computations for quadratic graph functions. [Razgon, v1, Theorem 4](https://arxiv.org/pdf/1510.02951v1#page=8) uses matching width in a repeated-order model, and [v1, Theorem 5 of the splitting paper](https://arxiv.org/pdf/2201.02173v1#page=12) treats segmented monotone programs for graph formulas. See also the [Cslib Frontier quadratic-form construction](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Computability/BranchingProgram/ReadK.lean#L2252) with powered expanders. Segmentation and expander lower bounds are prior techniques. Here the physical schedule is arbitrary but common, with unrestricted multiplicity at the repeated names. Correctness is used only on exclusive outcomes of two independence tests at genuine addresses. [The graph comparison](segments.md#choosing-the-graph-before-the-order) specifies the established spectral input for one explicit implementation and gives a separate elementary existence proof.

I checked the program and history indices by operation and alias, including semantic searches for contours and time segments. The historical index warned of staleness. I used the offline academic graph with S2AG CS v2 dated 10 November 2026, arXiv 316 with changes through 25 December and the July 2026 Crossref to arXiv data. One broad abstract search exceeded its temporary space allowance. I used narrower title and identifier searches, citation and reference queries and primary texts. The searches included the preprint identifiers and available DOI records for the boundary, signed, test selection and branching comparisons, both Razgon journal identifiers and the expander survey. Several citation records were empty. The 2025 splitting article DOI did not resolve in the snapshot. Locators refer to the indicated versions, Jukna's comparison to the author's abstract. Earlier and later versions, overlaps in the partial-function literature and priority remain open. There is no independent review claim.

## Replay

From the checkout root use the pinned Lean 4.19.0 toolchain. Only `Cross.lean` needs Mathlib, here at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Python uses the standard library and checks the imported source bytes against revision `1b692fc0d399da093e67762aa7c2e760bf65702c`.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partial-shell
for f in views arcs routes switches; do python3 -B "$d/$f.py"; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Packing Flags Cross; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
for f in "$d"/*.md; do node graph/github_math.cjs "$f"; done
node --test graph/test_markdown_math.cjs
```

* [views.py](views.py) checks all eight shells, the witnesses for all 150 minimal differences counted across types and radii, the minimum masks, counts and the correspondence to the sixteen Lean tables. Run with an extra argument `9` to print opposite patterns for each radius-nine difference.
* [arcs.py](arcs.py) checks the two exchanges, constant and moving arcs, outside bits, regular foregrounds and small meshes. It records 800 tests for the stable mask including 288 off diagonal, 1,408 interior raw tests and 53 actual full faces on 29 meshes.
* [routes.py](routes.py) traces actual partial injections using the original tile routine. It checks the 27 tile words, 534 ordered seams and the full signature sets at 1,298 diagonal and four groups of 286 remote patterns with separations four and six in both directions. It computes the gap table by extending each arc until a whole difference disappears.
* [switches.py](switches.py) checks 38 distinct eleven-bit graphs, 900 exclusive words across the 150 differences, 44,064 coordinate displacements and 65,536 ordered pairs of double-pass inputs for the matching argument.
* [Packing.lean](Packing.lean) proves the disjoint lower and mask upper counts. [Flags.lean](Flags.lean) proves flag equality, movement and coordinate buffering. [Cross.lean](Cross.lean) proves the matching comparison, segment replay and record injection. The reported axiom list is `propext`, `Classical.choice` and `Quot.sound` for the packing results, `ordered`, `gate`, `moving` and `bound`. The theorems `buffered` and `equality` use `propext` and `Quot.sound`. Theorem `replay` uses `propext`. The geometric enumeration, global construction, segment selection and asymptotic estimates are outside these formal proofs.

**Remaining decision.** An adverse review can test whether a moving mate introduces a second incident edge or the exclusive crossing ever forces a response to an untruthful list. A distinct next question asks whether the raw minimum fourteen at nine still suffices under *every* bounded two-way change without bounding forward occurrences. The sixteen-bit test gives an upper bound there. The first missing implication toward unrestricted decision is that a separator must inspect any proposed face in this charged model. Every lower-bound construction here permits a constant description-level answer on its family.
