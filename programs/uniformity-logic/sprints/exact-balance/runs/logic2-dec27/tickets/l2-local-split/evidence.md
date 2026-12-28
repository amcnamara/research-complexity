# Matched stars at rank four · scope and checks

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [candidate theorem](replacement.md) · [pairs and squares](shorten.md) · [three paths](stars.md)

## Result and remaining gap

The candidate preserves the ordinary two-name score at **each** mark on one simple subcubic graph of the same order. The replacement may change connectivity. It gives a finite generating list for the record histograms of [equation (1)](replacement.md#which-returns-to-keep), hence polynomial unary existence and effective ultimate periodicity for fixed uncoloured rank-four sentences. It does not preserve the number of labelled realizations. The bound is computable and very large. It supplies no practical enumeration for the complete instance.

**Review gap.** Independent review is needed for the contraction sequence, the reduction of intersecting path triples to matched stars, the cuts and the simultaneous reconstruction. The decisive issue is whether every required return survives and no old distinct endpoints can merge even when block pairings change. The proof uses the [reviewed length-five projection](https://github.com/amcnamara/research-complexity/blob/b5d381bc729e2b9fc3b5ae061b3640adac6a6442/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls/review.md). That verdict does not extend to these new steps. Neither the computations nor the two Lean declarations certify the whole theorem.

**Limit of the transfer.** The first unprotected comparisons include two paths arriving at a degree-three contact that misses part of its boundary class and has an edge to spare. Splitting can then change the number of distinct third-layer vertices while leaving the ordinary row unchanged. The [separate WIDTH candidate](https://github.com/amcnamara/research-complexity/blob/dd2e4eb06cf0e56132dd7eea55a6a0e74fe5cfae/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-six/proof.md) uses a prescribed colour alphabet and a test of that population. Temporary colours here only prevent new coincidences. There is no implication for such counts, counting quantifiers, higher ranks or the general size problem.

## Prediction and adverse cases

The initial prediction was that shortening around degree-two points would protect their exceptional pairs, while overlapping requirements might still force large components. The [first reduction](shorten.md) takes the shortening route and also handles a covered pair with a spare edge. The latter needs the local triangle or common-neighbour analysis. A saturated triple with a shared parent uses the square step. The remaining triple consists of three disjoint paths. For these the later prediction was that one maximal fold would leave chains of matched stars. [The intersection rule](stars.md#a-disjoint-first-family) and the external twin identification explain why a chain cannot branch. Cutting deletes a matching for the intermediate graph only. Its three routes use one deferred edge on restoration.

Two controls distinguish large supports from forced large witnesses.

* The [earlier hexagon example](https://github.com/amcnamara/research-complexity/blob/e4b1879bbde007689a3bbc96130587cb27b5ab5f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/hexagons.md) has an individual nonzero wide signed term. Its sites with degree-two tips already admitted a small unsigned replacement.
* In the [cubic network of COUNT](https://github.com/amcnamara/research-complexity/blob/a3bd8d313c8a953a3f58ee2c341ea68b5084db86/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/sparse.md#a-cubic-family-surviving-the-path-exception), each site has a pair of poles joined by three disjoint three-step paths. Each pole's saturated row needs its unique opposite pole. The network of these requirements can have arbitrarily large grid minors. Yet the degree-labelled two-balls are cubic trees and only the poles have the extra row. This follows from COUNT's classification of repeated opposite pairs, since in girth six saturation at a cubic vertex requires three routes. The other row is present everywhere, since a single opposite pole can meet just three of six forward sources. Regrouping sites into small cubic graphs of the same total order preserves these records after matching roots by type.

## Replay

From the repository root, with Python assertions enabled, run

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split
python3 -B "$d/checks.py" 10
python3 -B "$d/families.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/Stars.lean"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Projection](projection.py) implements the low-degree passes, square components, first fold, external merges, matching segments, deferred edges and the short-walk elimination. Each surviving edge has a signed identifier. A stack cancels opposite consecutive traversals. The first draft of the ladder search stopped on a partial ladder in the wrong orientation. The replay requires the chosen ladder to span its component and continues trying orientations otherwise.

[Checks](checks.py) compares the reduced words of all required paths, including each choice of parent, and tests all short cycles. The restoration control re-pairs three copies by permutations along the projected edges. It checks induced two-balls, true degrees and the complete set of contact rows at every resulting root. Here are the Python 3.14 replay totals.

| Inputs | Graph presentations | Original roots | Restored roots |
|---|---:|---:|---:|
| Connected discovery enumeration through order ten | 148,553 | 1,444,932 | 160,461 |
| Targeted families | 1,185 | 39,763 | 119,289 |
| Varied graphs with fixed seed | 2,000 | 58,971 | 176,913 |

The discovery enumeration admits repetitions. Every connected simple subcubic graph has a labelling in order of first discovery, since at each row the previously seen neighbours can be chosen and any new ones numbered consecutively. Restoration in this enumeration runs through order eight. At orders nine and ten it checks the projection only. All suites agreed. The targeted families exercised 594 circuit cuts and 45 path cuts. The varied graphs included 324 saturated pairs, 143 covering pairs with a spare edge and 2,202 saturated triples requiring protection, counted by root and contact.

[Direct replacements](families.py) compare record populations on connected matched-star circuits and cubic site networks against explicit smaller-component realizations. In the largest example 6,480 vertices with 2,592 saturated positions were replaced at unchanged order by components of size at most 30. The circuits included one with 401 stars. These controls do not enumerate the general Presburger atoms.

[Stars.lean](Stars.lean) checks `MatchedStars.intersection` and `MatchedStars.twins` under explicit incidence hypotheses. Lean 4.19.0 reports propositional extensionality, classical choice and quotient soundness for the former and no axioms for the latter. Translating graph data to these premises and all subsequent steps of the replacement remain hand arguments.

## Prior comparison

The [earlier LOCAL test](https://github.com/amcnamara/research-complexity/blob/2086085ed6e667a05002b1e92a001d5284cb2837/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/splits.md) required robustness to every allowed split. The present candidate retains the essential contacts before applying [WIDTH, Sections 1–2](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md). The [counting result on induced two-balls](https://github.com/amcnamara/research-complexity/blob/e7af61d56f389c888ed85fada41bb2dbdcdeb6ad/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/count.md) asks for multiplicities of labelled graphs. Its statistic alone misses the third-layer tests.

* [Bordenave and Coste, Theorem 3, p. 4](https://arxiv.org/pdf/1712.03520v1#page=4) ([journal](https://doi.org/10.1016/j.jctb.2019.02.001)) concern prescribed universal-cover trees. Identifications of different short routes require the additional projection here.
* [Diestel, Jacobs, Knappe and Kurkofka, Lemma 4.2, v8](https://arxiv.org/pdf/2207.04855v8#page=16) relate covered balls to separation of lifts. In this proof walks are restored from block instructions and the old vertex colours rule out new short closures.
* Potočnik and Vidali study [girth-regular graphs, v2](https://arxiv.org/pdf/1802.01881v2) ([journal](https://doi.org/10.26493/1855-3974.1684.b0d)) and classify [cubic vertex-transitive graphs of girth six, Theorem 1, v4](https://arxiv.org/pdf/2005.01635v4#page=2) ([journal](https://doi.org/10.1016/j.disc.2021.112734)). Neither regularity of local cycle counts nor transitivity is assumed here.
* [Haase et al., Corollary 3.2, v1](https://arxiv.org/pdf/2405.01183v1#page=4) ([publication](https://doi.org/10.4230/LIPIcs.ICALP.2024.142)) supply the final arithmetic elimination.

The original comparison on 27 December 2026 UTC used the program and history indexes, semantic paper search, the offline academic graph and public primary versions. Queries included short-cycle coverage, cubic girth six, prescribed neighbourhoods, graph covers and local isomorphism. The snapshot covered S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 with changes through 25 December and July 2026 Crossref links. Both citation directions were checked under the indicated preprints and available publication identifiers. The history index was stale and coverage incomplete, including missing local references and sparse coverage for the covering paper. Not all editions were collated. Independent verification and priority are open.
