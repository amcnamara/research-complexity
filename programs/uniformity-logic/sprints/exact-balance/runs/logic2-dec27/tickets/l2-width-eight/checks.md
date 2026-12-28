# Evidence for the uncoloured four-ball result

[Proof](proof.md) · [matching test](matching.md) · [ordinary votes](votes.md) · [realization](../../../../../../OBLIGATIONS.md)

**Status.** Candidate hand proof, [first checkpoint](https://github.com/amcnamara/research-complexity/blob/1895635828079cac4c5540f33f6c696560a3b561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-eight/proof.md). Every accepted graph is recovered from its own local incidences, including the exclusion of components with no top row. The rank-five replacement application separately uses LOCAL's candidate projection criterion. Independent verification and priority are open.

## Replay

Use Python 3 with assertions enabled and the repository's Lean toolchain with cached packages.

```sh
p=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-eight
python3 -B "$p/check.py"
node graph/github_math.cjs "$p"/*.md
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$p/Rows.lean"
)
node --test graph/test_markdown_math.cjs
```

[Rows.lean](Rows.lean) was checked with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero.

* `Octagons.fills` proves that an injective child map respecting the two distinct links at every port in a connected row fills the whole horizontal component under the two-neighbour cap. No axioms reported.
* `Octagons.doubles` identifies that component's size for a domain consisting of two ports per site. It uses `propext`, `Classical.choice` and `Quot.sound`.
* `Octagons.jump` checks the exponential lower bound on the gap for the stated order recurrence, using `propext` and `Quot.sound`.

The decoding from balls, establishment of these hypotheses, the top-row argument, translation to the recurrence, the matching comparison and the projection for votes are hand proofs.

## Tests of the hand arguments

[check.py](check.py) builds whole graphs, then passes to the decoder just a root, degrees and an adjacency list cut at the last layer. The local incidence reader asserts that any adjacency list used as complete has the declared length. The role and incidence tests do not use the construction indices. Auxiliary indices are used in the test harness for input perturbations and for checking which contacts cross a proposed cut.

| Last row index | Order | Fourth-layer contacts with two sources, summed over roots | Among them across the proposed cuts |
| ---: | ---: | ---: | ---: |
| 0 | 39 | 0 | 0 |
| 1 | 87 | 48 | 0 |
| 2 | 195 | 144 | 96 |
| 3 | 363 | 336 | 96 |
| 4 | 747 | 720 | 96 |
| 5 | 1611 | 1488 | 864 |
| 6 | 2955 | 3024 | 864 |

All seven tests returned three top centres with no failures. Top lengths two, four and five passed the local conditions with their own distinct top counts, and a repeated component doubled the count. All 720 bijections from the first six ports to the six child centres at order 87 were tried. Exactly the twelve rotations and reflections passed. The [two switches](votes.md#two-switches-at-the-same-order) compare the complete level-four support at corresponding marks, adapting [LOCAL's test](https://github.com/amcnamara/research-complexity/blob/c79bfd3fce883c40b62b45dede05fd3202aa8486/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.py). The matching test checked the equality of full histograms at order 1364 using explicit relative-coordinate representatives. This avoids relying on a hash as an isomorphism test. The finite tests do not establish the converse for arbitrary input graphs.

## Primary comparisons and boundary

* [Chen et al., ringed trees](https://arxiv.org/pdf/1201.1717v3#page=6) use a binary tree with a cycle at each level. [Balliu, Censor-Hillel, Maus, Olivetti and Suomela, Definition 6.3 and Lemma 6.6](https://arxiv.org/pdf/2105.05574v2#page=37) give a local characterization of perfect binary trees with horizontal paths by half-edge labels. See also [Balliu et al., Section 4.1, Lemmas 4.2–4.3](https://arxiv.org/pdf/2407.05445v1#page=17). The latter labelled constraints include synchronizing termination across a level. These are close precedents for the row mechanism. Here the rows are cycles. Roles, descent direction and the two orders of incidence are recovered in a simple subcubic graph using the actual radius-four information. The proof allows all inputs with no externally assigned half-edge data.
* [Dawar and Kopczyński, Section 3](https://arxiv.org/pdf/1609.01789v4#page=5) use successor and doubling, excluding extra cycles by descent. [Adler, Köhler and Peng, Lemma 3.10, Section 5.2 and Claim 7.15](https://arxiv.org/pdf/2304.03810v1#page=49) and [the run's comparison of their profile theorem](https://github.com/amcnamara/research-complexity/blob/7179e723b145148c70d5fda5e9bc6f739180043e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-balls/counts.md#a-missing-face-at-a-larger-radius) already put diverging gaps within reach of uncoloured subcubic profiles at a larger radius. The new bound uses one equation on four-ball counts after removing all edges between fourth-layer points.
* [Erasing the colours](https://github.com/amcnamara/research-complexity/blob/7030f2e6e3b5bf5a38f6c882c8b50625183f56e6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-plain/proof.md) of the [six-step construction](https://github.com/amcnamara/research-complexity/blob/71c3605f6e8b1753a6363c843534e7822053c764/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-six/proof.md) leaves a uniform type. Adding a visible crossing along two sparse axes on subdivided edges still permits padding. The successful construction has linear density of sites away from the old uniform geometry. It forces a growing number of sites per row instead of synchronizing two named directions.
* [LOCAL's eight-step comparisons](https://github.com/amcnamara/research-complexity/blob/c79bfd3fce883c40b62b45dede05fd3202aa8486/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md) use coverage and saturation. [LOCAL's projection criterion](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/replacement.md) allows appropriate contacts with spare edges to split. The construction supplies that projection only on its own accepted graphs. No general vote criterion, completeness claim or deterministic time lower bound is asserted.

Search used the scoped program and cumulative index, semantic papers, primary preprints and the academic graph in both citation directions. Queries included binary trees with horizontal cycles, ringed trees, local certification, bounded-degree spectra and profiles. Preprint and DOI queries covered the cited papers, including DOI `10.1080/15427951.2013.828336`, `10.4230/LIPIcs.DISC.2021.8`, `10.4230/LIPIcs.ICALP.2025.16`, `10.23638/LMCS-13(4:6)2017` and `10.1137/23M1556253`. Proceedings identifiers did not always resolve, and the numbered lemmas for the labelled structures refer to the linked full versions. No equivalence across editions was assumed. The cumulative local search reported staleness. The academic snapshot reported S2AG CS v2 of 10 November 2026 (CS-to-CS, citing years from 2020 and abstracts from 2018), arXiv 316 through 25 December 2026, Crossref-to-arXiv July 2026 and selected updates. Older sources, missing links and recent revisions can be absent.
