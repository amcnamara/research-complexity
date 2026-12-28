# What ordinary rank five retains on the doubling graphs

[Construction](proof.md) · [finite tests](check.py) · candidate application of LOCAL

**Claim for this family.** Every graph satisfying the [four-ball equation](proof.md#4-all-components-and-all-orders) has a replacement on the same vertices, with the same degrees and with components of computably bounded size, preserving **every ordinary two-name rank-at-most-five sentence at each matched singleton**. One replacement works for all the sentences and marks. The full histograms cannot have such a bound by (1) of that proof. So the radius-four obstruction does not carry over to these votes.

We use [LOCAL's sufficient projection criterion](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/replacement.md) with all comparisons through seven protected. The application below depends on that candidate argument. We make no assertion about finding the projection on arbitrary graphs.

## The only cycles needing inspection

Keep the order-39 graph as it is. Every other case has at least 87 live vertices. Use the rows proved in the construction, including on an arbitrary accepted input. Within a row the core edges form a circle with cyclic pattern centre, port, spacer, port. Consecutive centres are four edges apart, consecutive ports two. Between successive rows are disjoint descent edges, each joining one port of the upper row to its child centre below. Pendants and forks cannot occur on a simple cycle.

Every simple cycle of length at most eight is one of (2). Indeed a horizontal circle alone has length at least twelve. At the greatest row index on the cycle there must be a horizontal arc between two distinct child centres incident with descent edges of the cycle. This takes at least four steps. The two ascent edges to their two parents take two more, and the distinct upper ports cannot be adjacent. Equality is necessary. The complementary two-step arc is between these upper ports, through either their shared owner or shared spacer. This proves the assertion.

Within one pair of rows two such octagons share at most one edge, the descent at a common port. The horizontal upper links between consecutive ports partition the upper circle, and their child links partition the lower one by the cycle bijection. For adjacent pairs of rows the common edges lie in a single upper link of length two. In particular no two octagons share a four-edge path. The girth bound also implies the three-ball is a tree. If two length-four routes from a root to a common fourth-layer point arrive at different neighbours in layer three, they give an octagon. A shared initial step would give a shorter cycle. A third route would give two octagons sharing a four-edge path. Thus each such contact has exactly two sources.

## Which comparisons can be omitted

Cut between rows of phase one and phase two, with the latter below. This describes a choice of protections, with **no deletion of input vertices**. Every vertex on an octagon straddling a cut is cubic, since neither spacer can be bare. Fix any root on any such octagon. Use $A,B,C,D$ for its exact layers one through four, separately from the role names of the construction. Let $`y\in D`$ be the opposite vertex.

Both sources in $C$ at $y$ are of LOCAL's row $e$. Here is a direct count showing also that at least one more member of that row is missed. In the three-ball every vertex of $B$ has just one parent. At least two members of $A$ are active (nonleaves). Hence every member of $B$ having a forward neighbour misses an active member and is in LOCAL's class $P$, and there are at least two such members. Thus any point of $C$ with a neighbour in $D$ touches and misses $P$, has no contact with the empty covering class and has a spare edge. All such points have the same row $e$.

At least three points of $C$ have that spare edge. Indeed in the core (remove all attached trees) minimum degree is two. Any nonbacktracking core path from the root of length three continues to a fourth-layer vertex by the girth bound. Three such paths have distinct endpoints. To see there are three, consider the root on the cut octagon.

* Every centre there has an incoming port, and each upper port has a child, giving core degree three at those roots.
* An upper spacer has upper ports of core degree three as neighbours.
* A lower port has its owner of core degree three as a neighbour, even when the port is terminal.
* A lower spacer reaches a centre of core degree three in two horizontal steps through a lower port.

Thus either the root branches three ways or one of its two first directions branches again by step three. The two sources of $y$ therefore touch just one row, miss another member of that row and use only two out of three incidences at $y$. In the notation of [LOCAL, condition (3)](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/replacement.md#two-useful-rows),

```math
 k_y=2\lt n_e,\qquad k_y=2\lt d_y=3 .
```

Each proper split still gives that same generic signature. Repetition of it does not affect support. Since we keep all returns through seven, there are no changes to earlier layers or lateral edges. This argument applies at **every** root of a cut octagon, so no required comparison from another root forces us to keep it. Protect all remaining octagons.

## A bounded projection

Separate the rows into bands at the indicated cuts. The first band consists of rows zero and one. All later bands start in phase two and have at most three rows. Give each row a cyclic order by traversing it, propagating the order of its ports to the child centres. This is possible by the whole-row bijection. At each row assign to one centre its two outgoing ports, its following spacer, and all attachments at these vertices or the centre. Such a group has at most 15 vertices. A spacer assigned this way is used just once.

Map the whole first band to a point. In each other band make one image point per centre of its first row. Map the entire group at each centre to its ancestor in that first row, taking ancestors only inside the band. These fibres have at most $15(1+2+4)$ vertices. The first point has at most $15(3+6)$.

Give the image points of each later band a single circle in their cyclic order. It has at least twelve vertices. Within a band every edge is internal to a fibre or goes between consecutive fibres, because descendants occupy consecutive intervals in each row. Use the empty walk or the corresponding circle edge, **sharing** that image edge among all instructions that cross the same boundary. For each descent between bands use a separate multigraph edge between its images. Reverse walks on reverse steps. The image degree is bounded by $`2+3\cdot135`$, and instructions have length at most one.

Every protected octagon maps to a walk reducing to empty, since within one band the image is a point or a circle longer than eight. Any closed walk through length seven consists of backtracking after free reduction by the girth bound. The same holds for nonsimple closed walks of length eight by splitting at repeated vertices. This supplies the uniform projection for LOCAL's [restoration argument](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/replacement.md). Its port views have depth eight here. Bounded groups preserve all required comparisons and temporary distance-eight colours exclude new returns. Applying the criterion proves the claim.

The replacement is compatible with any identical disjoint padding. When the singleton is in the chain, use the mark-preserving rank-five equivalence there and identity on the padding. When it is outside, use the unmarked equivalence of the chain graphs, obtained by restricting to sentences ignoring the predicate. In each case the two-name game can be played separately in the two parts, since across parts there is neither equality nor an edge. The raw orders in (1) are all odd. This result concerns the information in votes, regardless of whether any added graph brings a particular score to half.

## Two switches at the same order

The [four controls of LOCAL](https://github.com/amcnamara/research-complexity/blob/c79bfd3fce883c40b62b45dede05fd3202aa8486/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences) can all be evaluated on the retained ball. The six-step test needs third-layer spare edges, the seven-step test needs lateral edges in the third layer, and the eight-step tests need coverage of the third layer or saturation of a fourth-layer point. True degrees decide saturation. None needs fourth-layer lateral edges.

For a finite check use the order-87 graph with upper ports numbered from zero cyclically, starting with two siblings. Interchange the child attachments at a pair of ports. Both switches below preserve induced three-balls with true degrees, at every matched root, and break (2) at exactly four roots. The order and three successful top centres stay fixed.

| Ports | Roots changing LOCAL's four votes, in order | Roots changing support at levels one through four |
| --- | --- | --- |
| 0 and 1 | 0, 0, 0, 2 | 0, 0, 0, 2 |
| 1 and 2 | 0, 0, 0, 0 | 0, 0, 0, 0 |

The second comparison shows that all ordinary rank-five votes taken together can miss failure of this equation **on a supplied graph**. The first comparison explains why cutting indiscriminately at phase zero would be unjustified. [The replay](check.py) computes [LOCAL's unary supports](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/votes.md#logical-invariant) directly with shared dictionaries across each pair of matched roots. These computations do not decide realizability at an order by other graphs.
