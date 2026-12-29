# Paying for a large cell with many external wires

**PRIOR · compare · candidate.** The [fixed kernel test](kernel.md) can coexist with changing directions throughout a linear number of sites, even when they are all correlated. Only the internal cut size of a cell enters the exponential in the new guard. All of its remaining incidences may connect arbitrarily. This gives one positive decision for the [adverse network](cuts.md) together with an unknown choice of matchings and cycle configurations, even after adding connections between them.

[A stronger price](count.md) follows from counting homogeneous solutions in both directions. It allows logarithmic cut size at the same fixed degree. This first calculation keeps the submask argument and its separate tests.

## Which information is fixed

Use [the same interval, ports and prices](states.md#model-and-local-tables). Keep some ordinary bounded cells with their fixed lower directions. On all other sites take disjoint large cells. Choose which edges inside each such cell to impose there. Edges left out are external, **even between two sites of the same cell**. Keep both external incidences distinct until testing their agreement. Give each large cell a binary tree of its sockets with at most $t$ internal edges crossing out of each subtree within the cell. This need not bound the external degree of any subtree. We make no assumption on how the local lists vary. Use all permitted binary tuples.

For a large cell impose its chosen internal equalities on the product of socket hulls and project onto the external incidences. Require nonemptiness. Prescribe lower direction zero there, hence no constraint from this cell in the fixed sample space $K$. Let $d$ be its projected dimension. Charge $d$ in place of the possibly smaller restriction rank $`e_i`$ of the kernel test. This suffices for the same proof. One external edge variable gives one slope at **both** incidences, including for the omitted internal links. Their two contributions cancel on agreement.

For $`s\ge0`$ take the threshold of [that test](kernel.md) with these charges and the same fixed list existence argument. For a fixed sampled slope the possible parity contributions of a large cell are computed directly by tree tables. At each subtree keep all assignments to its internal cut and both parity flags, paying the dot product for every external incidence at its own leaf. OR over agreeing assignments of the two children, adding the parities on the indices. This costs $`P2^{O(t+1)}`$ per sample over all cells, including the final two-state sum. It computes exact contributions from the actual hulls on the input. The remaining problem is to test the dimension charge positively.

## How many external choices survive an internal join?

At a subtree keep the relation between its internal cut bits and all its external bits after imposing the internal edges already joined. On any **nonempty** such affine relation record only

* its affine projection $A$ to the cut,
* the subspace $Z$ of cut directions attainable with zero change on all external incidences,
* the dimension $f$ of the external fiber at a fixed attainable cut value.

The last dimension is independent of that value by translation. At the root it is $d$. In a merge the shared bits $J$ are those edges between the two children. Intersect the two cut requirements on $J$ and project to the new cut, obtaining the new $A$. Discard empty joins. Do the same for the two spaces $Z$ to get the new $Z$, since the two sets of external incidences are disjoint. Use $h$ for the dimension of changes on $J$ common to both child cut directions with all other cut bits fixed. Use $z$ for the analogous dimension using the two subspaces $Z$. Then

```math
 f=f_1+f_2+h-z .                                             \qquad (1)
```

Fix a feasible parent cut. Before forgetting $J$, projecting the joined directions onto $J$ has image dimension $h$ and kernel dimension $`f_1+f_2`$. Forgetting $J$ has kernel dimension $z$ on these directions. Both projections are taken on the relation containing only $J$ and the two external blocks, so their kernels count no hidden internal multiplicities. This proves (1). [Fiber.lean](Fiber.lean) checks the dimension subtraction and the addition of scores.

## A positive threshold with this state

For **all submasks** $`y\le x`$ in the subtree maintain presence of each pair $`(A,Z)`$ together with every attained exact integer $`q=|y|-f`$. This set of attainable records increases with the input. Leaves use a constant table of submasks, each enabled by an AND of its ones. Count the raw bits assigned to these leaves once only. The joined score is

```math
 q=q_1+q_2-h+z .
```

Use AND for each pair of child records and OR for each destination. A parent record has a witnessing submask by disjointness, and every feasible submask is represented by restriction. All corrections are computed once on the indices of the table. Scores are nonnegative since each local hull requires at least its dimension in enabled bits. At the root, the maximum score is exactly the raw count of the cell minus its true projected dimension, provided the relation is nonempty. Indeed extending a feasible submask by one bit increases the projected dimension by at most one, by intersection with internal equalities followed by projection. A root with no records fails. Thresholds on the maximum now require only OR gates. Combine these with the bounded cells and all remaining raw bits by unary addition.

There are at most $`2^{2t^2+t}`$ pairs at a cut, using two padded bases and an offset. Each pair has at most one plus the raw subtree size in possible scores. The sum of products of these score range bounds over merges is $`O(P^2)`$, since a pair of distinct leaves is split first at only one merge and leaf sizes are bounded and positive. This argument also allows an unbalanced binary tree. With $`O(P2^s)`$ samples the whole cost, including all tests of fixed lower directions in ordinary cells, is

```math
 O\left(P^2 2^{4t^2+2t}+P^2 2^{s+2t}\right).
```

No rank, submask, external basis or value of $J$ is provided on input. For $`s=w-1`$, $`w\le\ell`$ and $`t\le\sqrt\ell`$ the cost is $`P^{6+o(1)}`$, hence $`O(P^7)`$. With bounded $t$ the cost is $`O(P^3)`$. All tests use zero NOTs. The two width parameters can grow together. For any fixed multiples of these widths the displayed bound gives a fixed exponent.

## Linear correlated deficiencies alongside the obstruction

Take the [routed network with shifts](cuts.md#actual-residual-tests-and-shifts) at the bottom of the interval. Only $`o(P)`$ owners meet it. In the skeleton remaining after deleting those owners take a connected tree on a sufficiently small positive fraction of all owners. Such a component exists because the original skeleton has constant expansion and bounded degree. If every remaining component had size at most half the original order, summing the boundary lower bounds would require linearly many edges to the deleted vertices. Truncate a spanning tree by leaf deletions to obtain the desired size.

Use one large cell on these owners. Its internal edges are the chosen tree links and every cycle of these owners. Other links stay external. A constant $t$ suffices. Root the tree of owners and attach child subtrees successively to the parent cycle after combining its own bounded number of sockets. Each cut involves at most one link per child plus the parent link and a bounded cycle. All remaining sockets are ordinary singleton cells. Reserve enough unused ones for padding.

Allow **any** short-path row on these owners with used links confined to them, including external links omitted by the cell. Force its tuples at their sites. Pick any subset of internal edges. At each site optionally allow the other tuple obtained by flipping the chosen incident bits simultaneously. In particular one can choose all cycle edges of any selection of owners and any tree links among them. These choices are hidden. The boundary to every omitted link stays fixed to its value in the row. Thus the projected dimension of the whole cell is zero even when its internal lists and all their locations change. Flipping all incidences of a connected component of chosen edges realizes each added tuple globally when all endpoints offer their flips. Only the original row is required to have short runs.

For the largest example offer the flip at every endpoint and choose **every** internal edge. One common bit now controls the choice at all these sockets. Every acyclic order has a sink on every owner cycle. The incoming projection at that site misses half the patterns on the two cycle edges, although both values occur separately and every local tuple has full support. There are $`\Theta(P)`$ such sites on the same connected set. A forced matching on unknown links and independent cycles of either orientation are also allowed in the family. The tree is fixed only to specify which correlations inside this large cell are free.

The margins permit all these masks at the lower endpoint. Use zero on unused sockets and fill first from nonbinary permissions. If some binary padding is required near the upper margin, fix its set in advance, leaving a linear reserve of nonbinary positions to adjust for the differing list sizes. Indeed the variable costs of the routed and tree sockets and the total number of their ports are below any prescribed small fraction of the margin for a sufficiently small tree fraction. There are linearly many unused nonbinary positions. An interval of that many consecutive attainable padding sizes can be translated by any integer number of unused extra binary positions. This covers the required range of padding by a single translate since its length is smaller than that interval and its endpoints lie within the overall capacity. The ordinary cells therefore have one fixed set of lower directions over all tests. Both residual signs persist by the same missed-site repairs on the routed wires, keeping the other row unchanged.

At every such bottom word the total dimension charge in the threshold is zero. From there **all additions in the band** preserve the guard, including permissions enabling interactions across the previous separation. The sample test decides affine feasibility anew. This accepts every required short-path extension, even a repair from an initially incompatible shift, and rejects all physical negatives in the band. Separate tests demanding independently feasible pieces could lose a repair that uses a newly enabled external bit.

The lower examples remain intact at the bottom. All extra direction equations use only nonrouted coordinates. The [pure response count](rank.md) is unchanged even with free grouping across the two parts. For [local inference](local.md) on the collapsed dual problem take zero on the additional slopes and use the same impossible query on the routed coordinates. Restriction to these fixed zeros turns any bounded-scope derivation into one at no larger width. The obstruction comes from the routed part. The linear set of correlated deficiencies is present simultaneously, and by itself is inexpensive. The construction still lacks a general way to choose the fixed space $K$ or the bounded internal cuts for arbitrary masks.

[The finite replay](fibers.py) tests the cut summaries, the dimension correction, score monotonicity and changes to the external choices. See [the evidence log](checks.md).
