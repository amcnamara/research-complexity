# Localizing the exclusions

LOCAL · [boundary theorem](boundary.md) · [ordinary projection](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#what-a-fourth-quantifier-can-observe)

In an arbitrary finite simple subcubic graph let $D$ consist of the leaves, all vertices on triangles or five-cycles, and the degree-two vertices on squares. Isolates are allowed and do not enter $D$. A square with four cubic vertices costs nothing by itself.

**Theorem.** There is a computable absolute distance $R$ with the following properties. Join distinct members of $D$ at old graph distance at most $R$. Call the connected components of this auxiliary graph clusters. Fix a bound $K$ on the number of members per cluster.

1. A computably bounded component replacement on the old vertices preserves degrees, the set $D$, all ordinary rank-four singleton votes and the fourth-layer saturation bit everywhere **except possibly on the two ordinary theories** $`H,J`$ of [the boundary theorem](boundary.md#two-ordinary-theories). It preserves the bit even there within distance two of the old $D$. It uses no edges between distinct old components. The bound depends on $K$, independently of the number of clusters.
2. For any fixed Boolean combination as in that theorem, every balanced input satisfying the cluster hypothesis has a balanced **unrestricted** replacement of the same order with computably bounded components. Thus for effective ultimate periodicity on all inputs it would suffice to bound $K$ computably on **one** balanced input of each accepted size.
3. For the class with at most $K$ members of $D$ per original component, all these exact-half spectra are effectively ultimately periodic **in the class**. No spacing assumption is needed here.

The possible exception in item 1 concerns only the extra bit. For item 2 the original votes may change. Item 1 does not assert preservation of the distances defining clusters.

## Which local walks to fix

With fewer than 23 live vertices keep the graph. Otherwise work independently inside the live components and use the global isolate count and live threshold throughout. First contract exactly the [unions of cubic twin stars](boundary.md#a-bounded-quotient-handling-identical-neighbourhoods), even on arbitrary graphs. The same size and exit bounds hold. Each member of a class of identical open neighbourhoods of size two has degree three by the definition here. Each common neighbour has **at most** one remaining incidence, and an edge between two common neighbours only reduces the exit count. Distinct nonsingleton classes still cannot share a neighbour, and each meets at most one other such class in their star unions. Apply the reviewed rank-four projection to the simplified quotient.

After these steps make the entire image walk of every original walk of length at most six from $D$ empty by contracting all blocks along it together. The quantitative justification comes below. Such contractions keep all previous empty reductions. Retain the identity of every uncontracted multigraph edge. Erasing additional internal edges is harmless.

At a mark at distance at most two from $D$, every route of length at most four now has empty block image. Thus restoration keeps the actual endpoint slots of all these routes, including the original incidences and degrees. This determines the ordinary votes and saturation there. At every more distant mark the proof of [the boundary theorem](boundary.md#projecting-the-remaining-observations) applies locally, for the following reasons.

* There is no leaf through the second layer. The first layer is independent, and an edge within the second layer would give a triangle through a first neighbour or a five-cycle through the mark. No square through the mark contains a degree-two point.
* Hence the argument about partial active contacts and covering pairs at this mark is unchanged. If a compared cycle touches a patch it still shortens. The reasoning for saturated three-step comparisons applied at **any** start uses only exhaustion of the last incidences and the reviewed quotient result. In particular a rerouting at a covering contact may start near $D$.
* A mark with a cubic twin still gets every initial step contracted. The other marks with an unprotected success still have one of the two ordinary theories $`H,J`$ by the same touch and miss calculation.

The [restoration through eight](balance.md#the-projection-with-one-extra-test) now works on these enlarged blocks. It introduces no new success and protects every asserted success. It preserves $D$ exactly. Short cycles through length five are preserved in both directions by their port traces. A cyclically nonbacktracking closed walk of length at most five is a simple cycle in a simple graph, since a repeated vertex would split it into two closed parts each of length at least three. Degrees are unchanged. The balancing of ports can be done per original connected component, since every block edge is internal to it before balancing.

## Why the block enlargements stay bounded

Here the metric properties of the **construction** of the projection matter. A bound just on the number of old vertices in a fibre would not imply that those vertices were nearby. Use the [shortening steps](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/shorten.md), [matched-star steps](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/stars.md), and [last bounded contractions](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md#2-a-projection-cancelling-every-short-closed-walk) before any re-pairing. Let $L$ bound the final word length per old edge and let $B$ and $`\Delta`$ bound the fibre size and multigraph degree at that point, including the initial twin step.

For any two old vertices in the same or adjacent final blocks their old distance is at most $`\rho=200^{20}`$. Here is a loose accounting. Start with distance bound one. A stage identifying sets of diameter at most 68 in the preceding graph multiplies this bound by at most 200 if adjacent new vertices have some representatives at distance at most three in the preceding graph. Indeed one can join arbitrary representatives there in at most $`68+3+68`$ steps, using the preceding bound for each step or coincidence.

* There is one initial twin stage. The eight shortening stages use connected sets of size at most 68, including rung contractions.
* For the five matched-star stages, the first fold identifies points at distance at most three and the external twin merge identifies centres at distance two. The next pairs and short circuits lie in connected sets of order at most eight and 24 respectively. The last path folds identify positions within connected segments of order at most 52. The deferred edge connecting two centres across a cut has representatives at distance three **before the cut**, using their spokes and matching edge. For this estimate regard cutting and final folding as one stage and retain the deferred edges.
* In the last short-cycle projection the blocks are components already within intrinsic distance ten of a centre at a preceding peeling round, hence of diameter at most twenty in the graph before peeling. The ordinary interblock edges are surviving edges of that graph. The deferred edges are carried through separately. Treat the deletion rounds and contraction together as one stage. Long substitute words do not add new adjacencies here.

These are fewer than twenty stages. The estimate allows a fibre to be disconnected and uses distances in the preceding graph, even through other fibres.

Take

```math
 R=(12L+1)\rho,\qquad N=(1+6L)\sum_{i=0}^6 3^i .
```

All walks from a given member of $D$ under consideration visit at most $N$ blocks in total. Each visited block is within $`6L`$ multigraph steps of the starting block. If two such sets of blocks intersect, the old starts have distance at most $R$ by the preceding estimate along a path of at most $`12L`$ steps, including the possibility that their blocks coincide. Thus every connected union formed by identifying intersecting sets uses starts from only one cluster. At most $`KN`$ blocks are contracted together. The fibre and degree bounds increase by at most a factor of $`\max(1,KN)`$. Edge words only shorten. These are effective input bounds for the finite balancing step.

For just the per-component count condition one can skip the metric estimate. There are already at most $K$ starts in the entire component.

## Size and scope

If a formula distinguishes any of the four combinations at some isolate stratum, the [explicit pieces](boundary.md#two-ordinary-theories) already give witnesses with $D$ empty at all sufficiently large even orders. Keep smaller witnesses unchanged. In the remaining case item 1 preserves the answer everywhere, yielding item 2. Under the per-component count bound, item 1 cannot increase that bound since components only split and $D$ is preserved, proving item 3 by the same finite component arithmetic. A claim within the more general cluster class would also have to check the spacing in the new graph.

Thus a failure of effective unrestricted replacement for some fixed combination would require long chains of these defects at the stated distance scale on the relevant witnesses. This conclusion alone is not a lower bound. Dense examples can still be easy, as [the leaf torus and its rectangular replacements](torus.md#actual-small-replacements-and-checks) illustrate.
