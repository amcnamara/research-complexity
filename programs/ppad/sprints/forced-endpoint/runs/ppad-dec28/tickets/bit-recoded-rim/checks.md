# Sixteen true bits on the recoded rim at radius nine

Candidate for [structure and alternative](../../../../../../OBLIGATIONS.md) · exact deterministic membership · independent review and priority open

## Decision

Use [the fixed signed placement](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid), both selectors, the entire actual address and one fixed selection of true label bits on the square-corner rim. Changes are whole-cube bijections fixing zero and preserving the first bit. There are no centre labels or absolute copies. All supplied bits and the selection table are charged. One common physical sequence and its transitions can be chosen for the description and the change, before the candidate is given.

**Sixteen is necessary and sufficient** to guarantee constant width without rereads for every bounded two-way local change, with no limit on forward occurrences. Allowing polynomial width gives the same minimum. Even a layout selected after the graph and recoding are given needs sixteen bits in the worst case.

| Allowed change | Worst-case minimum | Reason |
|---|---:|---|
| Raw names or permutations | 14 | [Earlier diagonal scan and converse](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partial-shell/checks.md#decision-and-proof) |
| Linear involutions with at most two inputs per output | 16 | The same adverse address involution works with every suffix |
| All bounded two-way changes | 16 | One fixed selection suffices |

If either row cap is one, a bijection fixing zero must be a permutation. Its one-input direction can have no constant or duplicated outputs and no complements. The two-input result already holds with bounded occurrences, and a star gives an example with linearly many occurrences.

* [Position criterion](table.md). Number the bits from zero, beginning at the southwest offset and proceeding east, with the tests for one then two at each site. Meet every one of the [26 rows](Cover.lean). There are 1,568 minimum masks. When only complete labels may be supplied the minimum is fourteen sites costing 28 bits, with 4,096 optimal masks. At inverse row cap $b$, every sufficient mask $S$ needs at most $`b(|S|+21)`$ physical probes. The value $`37b`$ suffices for the displayed sixteen-bit choice. This is an upper bound on probes, with no claim of optimality for that separate cost.
* [One adverse graph](realize.md). At locality eleven all 26 comparisons occur in separate modes of one description. For a prescribed bad layout one mode at locality six suffices. The same two-input change acts on the full address and leaves every possible suffix alone. The graph, recoding, labelling circuit and fixed selection data print in $`O(m\log(m+1))`$ bits for fixed locality. A candidate's label values come from the true labelling, even in the negative cases used in the proof.
* [Width and repeats](cuts.md). Missing any row forces $`D+\log_2 w=\Omega(m)`$ for the number $D$ of distinct repeated physical names and width $w$. This is a worst case over changes. Identity still permits the earlier fourteen-bit test. For the band comparisons the direction of a crossing matters. One of the two splices always has all the requested observations, even if the mask contains every bit outside the missed row. No correctness on invented label data is used.

The quantifiers matter. For every successful placement, every allowed change admits a cheap scan. For necessity we fix a single adverse pair of graph and change before the placement. A different change can make a given failed placement easy.

## What changed and what remains

I authored [the preceding analysis](https://github.com/amcnamara/research-complexity/blob/bc0d2b9b7b74a50442873a4890338c38ac7cb78e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partial-shell/exchange.md) and its earlier face and coding tests. The raw optimum and one robust upper mask were known to me. Before comparing the new cases I recorded a prediction of sixteen even for a placement allowed to depend on the change. The competing possibility was that incompatible distant turns, or many copies of a repeated coordinate, would permit an improved diagonal filter.

The first construction put an edge parity into a flag field. Splitting each edge between its two shores gave the two-input result. A single predetermined splice direction then failed the truth requirement. Varying just one shore and comparing the two directions repaired it. At the bottom boundary outside markers alone failed to reject three yes patterns for each horizontal type. An initial scan compared the complete physical word to two exceptional constants. Evaluating the closed first row removed both comparisons and gives the probe bound above.

For the structural obligation this separates exact address membership in raw and locally changed names. For the alternative obligation it gives a price for a particular verifier with partial information. The descriptions in the lower bound have **only blue endpoints**, so the constant answer zero works on this family. A colour separator on promised descriptions has no established obligation to process a proposed face, to follow one order, or to reproduce the verdict on these individual words. A transfer would need such a necessity argument, controlling width and distinct repeated positions after arbitrary sharing and every allowed completion on mixed inputs. There is no unrestricted lower bound here.

A distinct next test is whether allowing a small fixed error on each true candidate still forces sixteen with one fixed sequence. The exact record injection uses a forced verdict on one splice. It supplies no error bound for a distribution over scans.

## Related statements and limits of the search

* [Kontogiannis, Panageas, Pollatos and Yan, v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23) give the all-endpoint triangle correspondence and the two signs. The present thresholds use the specific tiles, offsets and boundary rules in the linked repository construction. They need not be invariant under retriangulation.
* [Fenn and Moscato, JMLR 2017, section 2.2.1](https://www.jmlr.org/papers/volume18/17-007/17-007.pdf#page=8) formulate minimum feature selection by separating opposite targets. That accounts for the finite comparison criterion. To prove necessity in the presence of the full address, each missed row still needs to be made costly to distinguish **inside one description**.
* [Bova and Slivovsky, v1, Definition 2 and Theorems 6–7](https://arxiv.org/pdf/1411.5494v1#page=11) lower-bound ordered binary decision diagram size via subfunctions of graph formulas and give an expander example. [Razgon, v2, section 3 and Theorem 2](https://arxiv.org/pdf/2103.09115v2#page=8) bounds diagram size for monotone two-variable clauses via linear upper induced matching width. [Kashyap, v1, section 2.2](https://arxiv.org/pdf/0705.1384v1#page=4) identifies trellis-width for linear codes with matroid pathwidth. Order cuts and linear consistency constraints are established ideas. Here a separate physical edge slot permits an ordinary matching, even if its endpoints have other edges. The truth restriction on only one crossing direction and the realization of every missed comparison are specific additional steps.
* The explicit graph option uses [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). The elementary existence proof and the scan argument require no external spectral result.

I compared the scoped and historical indices, including semantic searches for shell observations, rereads, ordered cuts and edge matching. The history index warned of staleness. The offline academic search used S2AG CS v2 dated 10 November 2026, arXiv 316 through 25 December and Crossref to arXiv July 2026. I checked titles, references and citing records under the preprint and available published identifiers, including [Bova–Slivovsky](https://doi.org/10.1007/s00224-016-9715-z), [Kashyap](https://doi.org/10.1137/070691152) and [Razgon at IPEC](https://doi.org/10.4230/LIPIcs.IPEC.2021.25). The latter DOI did not resolve in the local subset, and some linked records had no references or very few citations. The theorem locators use the primary versions indicated. Edition equivalence, later corrections and coverage of partial-function lower bounds remain incomplete. No priority conclusion follows.

## Replay and formal coverage

From the repository root use standard Python and the pinned Lean 4.19.0 toolchain, with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Imports of earlier geometry and window code are checked against Git revision `bc0d2b9b7b74a50442873a4890338c38ac7cb78e` and the parent script also checks its own earlier pin.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim
python3 -B "$d/cover.py"
python3 -B "$d/recipes.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Cover Cut; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
for f in "$d"/*.md; do node graph/github_math.cjs "$f"; done
node --test graph/test_markdown_math.cjs
```

* [cover.py](cover.py) computes the full comparison list and the minimum counts, checks the bottom strip including the source, and matches the literal Lean data.
* [recipes.py](recipes.py) checks source validity, absence of red nonloops and essential supports on 32,768 assignments for a single representative edge with pure copies suppressed. For the complete bipartite graph with two vertices per shore it checks 6,656 addresses at each row cap two and three, including the real corner offsets, signs, involution, placement of the physical variables and entire observations. At cap two the four through modes give 1,984 unordered pairs of assignments over all balanced cuts and placements of first edge reads. For 992 pairs only one splice agrees on every bit outside the row.
* [Cover.lean](Cover.lean) checks the disjoint pairs, lower and upper bit counts, separation and inverse support bound. [Cut.lean](Cut.lean) checks replay, the injection bound, the failed edge check and the sign calculation. The axiom reports give `propext` and `Quot.sound` for `separate`, `distinguish`, `same`, `replay` and `total`. They additionally give `Classical.choice` for `lower`, `upper`, `inverse`, `count`, `mismatch` and `opposite`. The geometry, generation of the finite tables, proposal construction, matching existence and use of truth at a crossing remain hand proofs with the finite checks above.
