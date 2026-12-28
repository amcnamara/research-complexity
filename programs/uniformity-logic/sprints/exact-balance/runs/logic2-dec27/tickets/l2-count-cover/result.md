# Counting a common neighbour in layer four

COUNT · [realization](../../../../../../OBLIGATIONS.md) · 28 December 2026 UTC · candidate pending independent review

**Claim.** On input $`1^n`$, count all simple undirected graphs on $`[n]`$ of maximum degree three by the number of successful singleton marks, in deterministic polynomial bit time. For [LOCAL's covering vote](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences) $`\phi_{8c}`$ the mark wins if some vertex at distance four sees every vertex at distance three. The construction allows disconnected graphs, isolates, multiple witnesses and arbitrary width. It also gives the joint distribution of the two bits $`\phi_6,\phi_{8c}`$ **at each vertex of the same graph**, counted by the populations of their four truth patterns.

| Claim | Evidence | Key dependency |
|---|---|---|
| Full labelled distribution of the covering vote | [Plain proof](plain.md), [coefficient check](counts.md) | Direct inner count and simple quotient recurrence |
| Joint distribution with the six-step vote | [Selections and inversion](joint.md#selecting-two-kinds-of-success), [finite assembly](mixed.py) | The earlier [two-exit region](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/plain.md) fits the same overlap proof |
| Refinement by ordinary rank-four records | [Projection and signed weights](joint.md#adding-the-rank-four-record), [boundary checks](boundaries.py) | Requires the [signed link count](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/count.md) and its premises |

For the exact-half question reject zero and odd orders. The empty graph has polynomial one. For positive even orders test positivity of the middle coefficient. Both direct counts include graphs with no successful marks. The claims concern multiplicities. Existence of a small representative for each histogram would leave the coefficients undetermined.

## What the third exit changes

I expected three sources and a single cover to defeat the bound of two. The [prism construction](plain.md#why-two-exits-do-not-suffice-for-this-construction) forces unbounded enlargement already with **two** sources if one insists on a region containing the witness with at most two outgoing edges. For one source use just the closed three-ball. For two or three sources include **all** covers. The cut bounds attained by the controls are

| Sources | One cover | Two covers |
|---:|---:|---:|
| 1 | 1 | 2 |
| 2 | 3 | 2 |
| 3 | 3 | 0 |

When there are three exits, their inner ends are distinct and remain connected after any single internal edge deletion. Two overlapping regions with neither contained in the other therefore have at most two exits in union. The algorithm merges only by intersection. A component with incomparable maximal regions is covered by their overlapping pair unions, which bound the sizes of its internal distance layers. A component with a single maximum has bounded diameter. Adjacent disjoint components can still be joined by as many as three edges.

For each selection of winning marks, the pieces, the remaining singletons and the actual edges between them are recoverable. The only free names in the plain assembly are the quotient labels and the separate exit orders on each part. The count divides out exactly those choices. At six vertices the true middle is 720. [Giving unit weight to each witness](counts.md#a-wrong-middle-at-six-vertices) makes it 1,440. That error survives summing over the entire class.

## A triple bundle with both tests selected

Take the marked path $`r,a,b`$, attach two sources $`c,d`$ to $b$ and attach $x$ to both sources. Use two such six-vertex graphs. Join the triples $`(c,d,x)`$ by any bijection. Select both tests at both roots and no other tests. Each root still has exactly one cover, and its two selected regions are the path and the whole six-vertex side. The marked graph therefore recovers the two sides as an unordered pair. There are $`6!/2=360`$ labelled choices within a side and six compatible bijections. The restricted labelled count from (5), after cancelling the exit orders, is

```math
 \frac{12!}{2!}\left(\frac{360}{6!}\right)^2 3! = 359251200 .
```

Independently, one may swap the sources within either side and interchange sides. This group of order eight acts on the six bijections. Pairing $x$ to the other $x$ gives an orbit of size two. Pairing it to a source gives one of size four. The marked graph stabilizers have orders four and two, since all isomorphisms preserve the recovered sides up to interchange. Thus the answer is also $`12!/4+12!/2`$. [The check](boundaries.py) verifies both orbit sizes by marked canonical forms, the selected pieces in all six graphs and the matching count. This is a restricted contribution at order twelve.

## Checks and limits

* [Plain](cover.py) and [mixed](mixed.py) compare every coefficient through order eight with evaluations on labelled graph classes. The mixed check uses 1,389 aggregate terms and 14,212 matching states. Among 5,651,384 graphs at order eight, 660,240 balance the new vote and 246,960 balance both. Among the latter the success sets intersect in three vertices for 60,480 graphs and four for 186,480. At order six the 360 balancing both have intersection three.
* [Boundary checks](boundaries.py) use the same class representatives without label weights. They check all 310,610 choices of selected successes through order eight, grouping equal piece partitions within a representative for the projection. The resulting 2,010 partitions have 12,376 outer and 2,915 deep roots. There are 2,727 proper overlap pairs across the representatives, including 1,271 mixed pairs and five mixed pairs involving a three-exit region. Across partitions there are 83 adjacencies of distinct pieces and 55 double bundles. Three-exit sets are tested by deleting each internal edge.
* Another 31 partitions include the six cases above, both prism replacements with cycle lengths 3, 5 and 17, a triple bundle and strips of matched stars attached to three-exit pieces. There are 210 three-exit pieces across these tests. Every choice of paths for the candidate comparisons (8) is checked against direct endpoint equality for one contraction order. The targeted cases use 192 true and 21,204 false link queries. The short and link tests themselves use vertex identities. These checks cannot certify the signed count.
* These are author checks with shared generators and imports pinned by digest. The finite assemblies enumerate connected inner classes in place of the large layer table. [Lean](Overlap.lean) checks the edge inequalities and overlap bound under the [specified premises](counts.md#formal-scope). The paths giving the terminal property, the full enumeration, polynomial bit bound and projections are hand proofs. No practical bound on the constants is claimed.

Replay from the checkout root at this revision.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-cover
for f in cover mixed boundaries; do
    python3 -B "$d/$f.py" || exit 1
done
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 --stdin) < "$d/Overlap.lean"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Prior scope

The cut argument is related to the classical restriction on crossings of odd **minimum** cuts. See [Fleiner and Frank, Proposition 1](https://andrasfrank.web.elte.hu/cikkek/FrankR3.pdf#page=2) and [Remark 2](https://andrasfrank.web.elte.hu/cikkek/FrankR3.pdf#page=4), and [Atalig et al., v2, Theorem 4.1(a)](https://arxiv.org/pdf/2601.10881v2#page=9) crediting [Dinic, Karzanov and Lomonosov](https://www.alexander-karzanov.net/ScannedOld/76_cactus_transl.pdf). In a three-edge-connected graph two cuts of size three cannot cross. Here even a connected host can have bridges. Each region of cut three has its **own** three terminals. We only require internal connectivity of those terminals after deleting one edge. Proper overlaps are allowed and give a bound on the union cut. The proof also covers mixed pairs with one smaller cut.

The following distinctions use the [prior comparison](https://github.com/amcnamara/research-complexity/blob/1a840ae281f16669a93fc90a1e8ea507fc4decb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count/scope.md#count) and [six-step analysis](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/result.md#where-prior-results-apply).

* [Collet et al., v1, Proposition 2](https://arxiv.org/pdf/1807.05772v1#page=9) ([journal record](https://doi.org/10.1016/j.ejc.2020.103113)) already give the selection and shift principle for overlapping marked subgraphs. In (1) each success requires exact layer and absence tests. The new counting task is to evaluate the sum over selections with the correct induced edges and all compatible completions.
* [Füredi and Kim, v1, equation (5)](https://arxiv.org/pdf/1204.4580v1#page=4) ([journal record](https://doi.org/10.1016/j.disc.2012.09.021)) count by distance layers with nonempty predecessor sets. Here the cut argument gives a fixed layer bound within each piece. An alternative inner count follows from [Zou et al., v1, Theorem 2.2](https://arxiv.org/pdf/2612.00871v1#page=6), on labelled graphs of bounded treewidth with fixed monadic second-order tests and nonnegative rational weights. Bags of consecutive layer pairs have width at most $`4V(16)-1`$. All selections, exits, slots and edge marks are finite colours, with definable local rules and connectivity. Use positive integer weights through $`n+1`$ and interpolate in fixed dimension as in the prior comparison. The quotient can have arbitrary width even with no selections.
* After the reduction, fixed two-variable counting logic as in [Kuželka, v3, Theorem 4](https://arxiv.org/pdf/2007.05619v3#page=17) ([journal record](https://doi.org/10.1613/jair.1.12320)) can also price the simple quotient. Use a relation for each compatible pair of named ports and bijection, with reverse relations determined, one mate per port, distinct endpoints and at most one relation choice per ordered vertex pair. The preceding recovery of the parts, the remote equalities and the factorials are separate steps.

I compared the program and history indexes, semantic matches, offline academic records, references, citations, web results and primary texts on 28 December 2026 UTC. Searches covered crossing cuts, three-edge cuts, local connectivity, overlapping marks, fixed-width layers, labelled enumeration and the cited counting results. The available snapshots include S2AG CS v2 of 10 November with citing years since 2020, arXiv batch 316 through 25 December and July Crossref links. Stale index entries and vectors, missing reference and DOI links and incomplete comparisons of editions limit the search. **Priority remains open.**

## Decision for review

Review (2)–(5) and the two-bit inversion first. In particular test whether a second cover can be missed across an interface, whether an adjacency gets merged twice and whether a repeated endpoint changes the number of exit orders. Review the record projection separately, including the use of distinct terminals on and off a surviving hexagon. The [independent review of induced two-balls](https://github.com/amcnamara/research-complexity/blob/da44cb0dc116c8fac734ec4d0cdef8a692f3b3a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-peel/review.md) covers the earlier five-step consequence. The signed transfer and these new multiplicities require their own review. The result gives no full eight-step histogram, general rank-five counting theorem or decision for the full sprint language.
