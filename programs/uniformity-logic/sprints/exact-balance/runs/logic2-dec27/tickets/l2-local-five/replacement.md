# Which returns can a replacement discard?

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [vote theorem](votes.md) · [controls](controls.md) · [two Lean lemmas](Witnesses.lean)

**Result.** Here is a sufficient criterion for bounded replacement. It allows losses at all three lengths six, seven and eight. Within the specified class of changes the tests for preserving the rank-five votes are exact. In particular, **once returns through six are held fixed**, every still splittable fourth-layer contact reaches just one possible third-layer type. Losing a seven-step lateral edge also creates just one possible fourth-layer type. We must still test its effect at the third layer.

Use [the graphs, layers, classes and signatures (1)](votes.md#last-quantification-inside-the-vote) of the vote theorem. Assume $`M\ge47`$. For fewer live vertices keep the whole graph. We seek a replacement on the same vertices with the same degrees. Number each vertex's incident edges by local ports. A walk records departure and arrival ports at each step. Assume the same walks through length eight from every starting vertex with the same degrees and port pairs along them. An old return means a walk ending where it began. Require that

* every old return through length five still returns,
* every new return through length eight was an old return.

Additional protections below each specify that an old closed walk still returns. Requirements from all roots are pooled. The two comparisons concern every starting vertex, so a comparison may start partway along one of the root's paths.

## Two useful rows

Write $e$ for the third-layer row with some neighbour in $P$, a missed member of $P$, no neighbour in $U$ and a spare edge outside $B$. Missing a member of $U$ then just tests whether $U$ is nonempty. Write $`n_\alpha`$ for the population of a row $`\alpha`$ in $C$. For a fourth-layer point $y$ put

```math
 S_y=N(y)\cap C,\qquad k_y=|S_y|,\qquad d_y=\deg y.
```

Call its signature in the last line of (1) **generic for** $`\alpha`$, denoted by $`g_\alpha`$, if it touches just that row in $C$, misses a member of it and has a neighbour outside $C$. Other rows in $C$ are missed automatically. Thus for a nonempty $`S_y`$ contained in one row $`\alpha`$ genericity is precisely

```math
 k_y\lt n_\alpha,\qquad k_y\lt d_y. \qquad (3)
```

A first-layer ancestor of $`x\in C`$ is a point of $A$ on a three-step shortest path to $x$. Suppose two points of $C$ have disjoint sets of first-layer ancestors and both have a spare edge. Both have row $e$. In fact every parent of one misses an active ancestor of the other, so is in $P$. And each misses the other's parents in $P$. This implication uses no assumption about the absence of short cycles. [Five.Layers.commonRow](Witnesses.lean) checks the incidence argument with the forward part of $B$ and the active part of $A$ as domains.

## Admissible changes

The conditions through five preserve the induced $K$ with degrees. To compare two paths, follow one and reverse the other. For adjacency insert a step before reversing. Lengths at most two plus the optional step cost at most five. All the ports going outward from $B$ therefore correspond. Their endpoints form $C$. Two old distinct endpoints cannot merge, by a six-step comparison. Old common endpoints may split. True degrees follow the walks.

For each $`x\in C`$ one may protect the common endpoint of its three-step paths by retaining their pairwise returns. It suffices to compare each with one chosen path. Allow unprotected splits only in the following case, defined on the old data.

1. The point $x$ is cubic of row $e$, with exactly two parents in $B$. Those parents have the same level-three type, attained at least three times in $B$.
2. Its remaining neighbour $y$ lies in $D$ and $`S_y=\{x\}`$.
3. There are at least four members of $e$ in $C$.

These are sufficient restrictions on six-step losses. They are not asserted necessary. One may always start by protecting all six-step returns. In the first [separating example](controls.md#why-the-scores-differ), at site zero the row $e$ has only one member. Losing this single witness of full coverage already changes an ordinary vote.

An edge between points of $C$ is called lateral here. Its endpoints cannot split under these conditions. A lateral edge can disappear. To keep it, protect the walk from the root to one endpoint, across the edge and back from the other endpoint, of length seven. There are no new lateral edges, and only old edges with disjoint first-layer ancestor sets can be lost. Indeed a common first-layer ancestor gives a comparison of length five starting there. The root-to-ancestor step is the same for both paths. Reversal and uniqueness of the ports give the edge between the corresponding endpoints. Consequently every lost lateral edge joins two members of $e$.

For $`y\in D`$ with $`k_y\ge2`$, all the vertices in $`S_y`$ stay unsplit by condition 2. The incidences leading to $y$ can be partitioned into groups with different endpoints. Require a common endpoint whenever $`S_y`$ meets two or more rows of $C$. This can be imposed by eight-step comparisons of four-step paths. Call the other contacts monochromatic, referring only to the derived rows. There are no colours in the language.

**If all returns through six are preserved**, the last restriction on mixed rows is automatic. Two members of $`S_y`$ sharing a first-layer ancestor have a six-step comparison from that ancestor via $y$. If a partition has multiple parts, each source has a source in another part with disjoint first-layer ancestors. Both have spare edges since they touch $y$. The incidence argument proves that every source has row $e$. This is stronger than knowing there are only three incidences.

## Exact test inside this class

For an actual admissible comparison, the following two tests are jointly necessary and sufficient for preserving every vote through rank five at the chosen mark.

**Third layer.** Recompute the **set** of the middle tuples of (1) after deleting the lost lateral edges, treating each lost end as an edge to $`R_3`$. Keep the old points and rows of $C$ for this computation. Require the set to be unchanged.

**Fourth layer.** Start with one copy of each old fourth-layer point's signature, retaining repetitions for now. For every proper partition of a monochromatic contact of row $`\alpha`$ replace its contribution by $`g_\alpha`$. If any third-layer point splits or any lateral edge is lost, also insert $`g_e`$. Compare **supports** of the updated and original lists. Require equality.

Here is the proof.

* A split at $`x\in C`$ gives two copies with one parent each, both still of row $e$. In fact each parent belongs to $P$, and there was already a missed member of $P$. The third-layer support is unchanged at level three. The only population that may grow is $`n_e`$, and only from at least four. In that case a missed member of $e$ is automatic everywhere, even with self excluded at a member of $e$ since it has at least one neighbour in $B$.
* At each point in $B$, each outward incidence still meets the same row. The preceding observation takes care of misses. Thus the first line of (1) is unchanged, with interior data attached. At a split point both copies touch the same level-three parent class and miss a member of it by condition 1. They have no lateral neighbour and both still have a neighbour outside the three-ball. This last assertion also follows directly from the fourth-layer analysis below. Thus both copies have exactly the old middle tuple. Other points in $C$ can change only by losing lateral edges. All such losses lead out of the three-ball. This proves the third-layer test.
* For the last line of (1), project each new fourth-layer point to the old endpoint of any one corresponding four-step walk from the root. It is well defined by the ban on new returns through eight. Each of its incoming edges from $C$ maps to the old edge with the recorded ports. Distinct incoming edges have distinct terminal ports. Its old image lies in $B$, $C$ or $D$.
* Over an old $`y\in D`$ with at least two incident sources in $C$, every source is unsplit. Every old incidence must reach a new fourth-layer point over $y$, since reaching a closer point would force a shorter old route to $y$. Thus the parts are nonempty and partition $`S_y`$. An unsplit contact keeps its old signature, including all misses. A proper part is smaller than both $`d_y`$ and $`n_\alpha`$, so contributes just $`g_\alpha`$. Over a point with one incident source, that source may itself have split. Its two copies cannot end at the same point using the same arrival port. Each resulting point over $y$ has exactly the one incoming edge and the original signature, including when $`d_y=1`$. Duplicate signatures have no effect.
* A point over an old $`b\in B`$ is reached precisely via a parent edge that a split copy no longer uses to reach that parent in $B$. In fact each parent port in the old graph is still paired with one of the copies, and no other copy can use that same reciprocal port there. An endpoint in a different part of the new three-ball is excluded by the ban on new returns. Every such incidence therefore comes from row $e$. The old port from $b$ towards $A$ cannot receive an edge from $C$, so the new terminal has a spare edge. It misses a member of $e$ by condition 3. Every split creates such points.
* A point over an old $`z\in C`$ is reached precisely via a lost lateral edge. Its old image $z$ is unsplit, so a retained lateral edge would end at $z$'s corresponding point in the new third layer. All sources of the lost edges have row $e$. A port towards an old parent of $z$ cannot receive an edge from $C$, and the new terminal misses the corresponding point of $z$ itself, also of row $e$, since there was no old loop. Thus these points too contribute just $`g_e`$.

This exhausts the possibilities. The far and isolate cases are fixed. The [vote theorem](votes.md) now gives both implications. In particular, checking only the surviving fourth-layer contacts would overlook the new points over earlier layers.

## Choosing sufficient protections

For a check before realizing the replacement, handle the following choices at each root.

1. Protect all third-layer points outside conditions 1–3. If $`g_e`$ is absent, also protect **every** remaining third-layer point and every lateral edge. Otherwise splits of eligible points need no further test, and one can try sets of lateral edges to leave unprotected. Require the third-layer test for **every subset** deleted from the unprotected edges. This is a constant finite computation. Keeping all of them is always an option.
2. Keep mixed fourth-layer contacts together. For each monochromatic contact on $`\alpha`$ failing (3), call its occurrence exceptional. The only possibilities are a saturated pair, a saturated triple, a covering pair with an edge to spare or a singleton failing (3). Singletons cannot split. If $`g_\alpha`$ was absent, protect all exceptional occurrences. If present, protect just one witness of each exceptional signature that would otherwise have no guaranteed witness. A contact already held together by shorter comparisons is a guaranteed witness.

A generic row already present is permanent. It either survives as a whole or reappears on each part, and duplication is harmless. A lost exceptional signature can never be restored by any proper split. This proves the prescription. The support step for arbitrary simultaneous splits and extra generic rows is formalized by [Five.Update.support](Witnesses.lean). For fixed six- and seven-step returns the rule for each splittable exceptional signature is also necessary against independent abstract splits of unprotected occurrences, regarding points linked by forced comparisons as indivisible blocks. If the generic row was absent one split adds it, otherwise splitting the last witnesses removes their old signature. Necessity here is for the abstract choices. Comparisons at different roots need not be independent in a graph.

## Simultaneous bounded replacement, conditional criterion

Take the union of the protections above over all marks, including every return through five. Suppose that for every input graph one can choose such protections and map the vertices into a multigraph with uniformly bounded degree and uniformly bounded fibres. Map each original edge to a walk between its images of uniformly bounded length $L$, reversing the walk for the opposite orientation. Require that each protected return maps to a walk reducing to empty by successive retracings.

**Then** one can replace the graph on the same vertices by a simple graph of uniformly bounded component order, preserving degrees and every rank-five vote at every mark simultaneously. Effective projection bounds give an effective component bound. Here is the [restoration argument](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md#restoring-all-original-vertices-at-once) at the required depth, independent of the earlier contraction and matched-star claims.

Give the old vertices temporary colours distinguishing vertices at distance at most eight, by greedy colouring with at most $`3\cdot2^8-2`$ colours. Number the vertices over each image as slots. Number incidences locally in the multigraph, including both ends of a loop. At each image record slots with colours, degrees and instructions for each original port. These give the multigraph departure ports to follow and the terminal slot and original arrival port. Form the rooted walk trees of the multigraph through depth $`8L`$ with all this data, recording both port numbers at each step. They range over a fixed finite alphabet.

Orient each multigraph edge. Its class is the ordered pair of the end data, each consisting of the rooted tree and the port. A vertex type records its tree and the signed edge class at every port, positive at the initial end. In the population of these types the two signs balance for every class separately. The nonzero minimal nonnegative integer solutions of these fixed equalities are finite by Dickson's lemma. They can be listed by increasing weight with a Presburger test for whether any nonzero solution dominates none listed so far. Subtracting minimal solutions partitions the actual vertices into bounded groups, each satisfying every balance equation.

Re-pair opposite signs of each class inside each group. The decorated trees are preserved by induction on remaining depth, since the replacement opposite tree and its arrival port agree with the old ones. Execute the recorded instructions on this new multigraph. An instruction and the instruction at its reciprocal port are inverses. The reverse sequence of port pairs retraces the actual walk, and the final slot agrees even for an empty walk. This yields an involution on original incidences. Every concatenation through eight steps sees the old port pairs and decorations, by the depth bound. Each protected return still returns since adjacent inverse steps in the old image trace are inverse port pairs in the new one, also after previous deletions. The terminal slot agrees. A new return through eight forces the corresponding old endpoint to have the starting colour and be within distance eight, so it too was a return. In particular loops and parallel edges are impossible, by one-step returns and two-step returns without immediate reversal. Every restored component lies over one group. Forget the colours. All assumptions of the tests now hold on the **same** replacement at every mark.

The missing implication is the existence of such a uniformly bounded projection, or another simultaneous realization argument, for all simple subcubic inputs. In particular the earlier rank-four **requirements** alone allow a harmful split in [the six-step control](controls.md). This neither claims that the earlier construction performs that split nor rules out protecting a sufficient set. The criterion concerns votes. It gives no count of labelled realizations and no unconditional decision conclusion at rank five.
