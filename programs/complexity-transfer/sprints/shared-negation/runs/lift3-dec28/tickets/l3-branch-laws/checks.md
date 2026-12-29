# Evidence and scope of the checks

This is a candidate proof for reuse. No independent review was undertaken. The three lower inputs and the reviewed construction are premises as specified in [the finding](result.md). There is no change of graph, complexity objective or physical accounting.

## Reproduction

Use the repository root and its pinned Lean 4.19.0 environment with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-branch-laws
for file in faces restore carrier; do python3 -B "$d/$file.py" || exit 1; done
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  for file in Faces Restore Carrier; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Faces.lean](Faces.lean) checks the hazard arithmetic, the geometric sum with an initial segment and inheritance of hits at equal veto totals. [faces.py](faces.py) checks 26,352 viable transitions (4,200 forbidden), 8,330 comparable pairs at equal counts and 250 contracted prism cuts.
* [Restore.lean](Restore.lean) checks the bridge damage inequality, the per-level interval bound, the injection into levels and stride residues, and the two-order summation. [restore.py](restore.py) checks the appearance of a terminal on 949 good restorations and its absence for 949 forced controls on subdivided prisms. It checks 10,010 counts at varying strides.
* [Carrier.lean](Carrier.lean) verifies the product-of-projections implication of a coordinate face by three-point affine combination, the empty-table gap estimate and the positive advantage inequality for wrapped removals. [carrier.py](carrier.py) checks 76 passing face tests through arity three and 35 exact rational weight adjustments. Among all 4,096 masks of a five-layer system of sizes $`1,2,2,2,1`$, odd selections were feasible on 1,359 masks. Forward-only propagation missed 80. Undirected propagation with deletion of old layers agreed on all 4,096 masks. For a minimal example use start to $a$, $a$ to $u$, $b$ to $u$, $b$ to $v$, and $v$ to finish. The undirected path uses the third edge backwards.

All printed theorem dependencies are among `propext`, `Classical.choice` and `Quot.sound`. The proofs of existence and expansion, support in the actual disagreement, prices of circuits, probabilistic conditioning, minimax, the uniform asymptotic estimates and the use of earlier results remain mathematical arguments. Finite tests concern the local operations. They do not enumerate the host or certify circuit lower bounds.

## Source and priority comparison

The [preceding score proof](../l3-routed-vetoes/regions.md#scope-of-the-reduction) varies cell permissions linearly but has a common row. [Earlier bridge control](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-ambiguity/four.md#where-to-carry-the-common-bit) keeps a large bridgeless component by avoiding neighborhoods of odd-degree vertices, for a different switching experiment. [The single-piece review](../l3-review-support/review.md) uses the same direct map and logarithmic drift for a hidden replacement. [Full-price removal](../l3-local-orders/removal.md) motivates keeping positive advantage small through a price that covers the actual gates. [The original receiver](../../reports/2026-12-29-014629-two-laws.md) and [the projected clipping calculation](../l3-review-projections/review.md) give the price conversion. This proof combines those resources with separated restrictions, reverse restoration, and affirmative labels on actual accepting comparison cells.

The following external results provide relevant comparisons.

* [Griggs and Li, proof on page 12](https://arxiv.org/pdf/1208.4241#page=12) group full Boolean chains by first contact with a family to control their average intersections. Here the chains are partial assignments with separated path choices and independent forced bits. A viable hit gives a conditional geometric bound. The reverse estimate also needs constant-count inheritance and an explicit bound on how many paths can be disabled by forced crossings.
* [Böttcher, Pruessmann, Taraz and Würfl, Theorem 8](https://arxiv.org/pdf/0910.3014#page=4) relate expansion obstructions, treewidth, separators and bandwidth in bounded degree. [Dvořák and Norin, Theorem 1](https://arxiv.org/pdf/1408.3869#page=2) bound treewidth using balanced separations in all subgraphs. We require a cut respecting the deleted parts on a particular physical word and charge only remaining free path crossings. The direct weighted-centroid argument gives it even after degrees grow by contraction.
* [Tsin, Theorem 3.6](https://arxiv.org/pdf/2309.13827#page=20) constructs auxiliary graphs for three-edge-connected components. The use of auxiliary edges across small cuts is standard. Here cubic degree and expansion give one linear subgraph represented by bounded disjoint paths. The proof also shows that separated deletions leave it bridgeless, and charges later damage to crossing projections. These are the properties used in the law.

I searched published program and historical records for forced projections, terminal incidences, bridgeless components, scores, filters and reverse random chains, including semantic retrieval. The local history and DOI vectors warned of staleness. I checked title and citation neighborhoods with the offline academic index and consulted primary statements. The index reports S2AG CS v2 of 10 November 2026, CS citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December 2026 and partial selected updates. I checked both reference and citation directions for `1208.4241`, `0910.3014`, `1408.3869` and their journal identifiers `10.1016/j.jcta.2015.03.010`, `10.1016/j.ejc.2009.10.010` and `10.1016/j.jctb.2018.12.007`. The last journal lookup did not resolve locally. I also checked `2309.13827`, its arXiv DOI, and the related certifying paper `2002.04727` with `10.1016/j.tcs.2023.113760`. The latter journal DOI concerns the related algorithm. I did not establish a separate journal match for the auxiliary-subgraphs preprint. Citation coverage is incomplete and priority remains open.
