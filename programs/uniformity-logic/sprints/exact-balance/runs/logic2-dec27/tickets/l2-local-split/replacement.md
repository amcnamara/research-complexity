# Bounded components suffice for ordinary rank four

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [pairs and squares](shorten.md) · [matched stars](stars.md) · candidate hand proof

**Theorem.** There is a computable absolute constant $W$ with the following property. Every finite simple undirected subcubic graph has a simple subcubic replacement on the same vertices, with the same degrees and with each component of order at most $W$. For each choice of a singleton mark $F$ at the same vertex, the two graphs agree on **every** ordinary two-variable sentence of quantifier rank at most four over equality, adjacency and $F$. One replacement works for all marks simultaneously.

Consequently every fixed such sentence has an effectively ultimately periodic exact-half spectrum. This concerns existence at the prescribed size. It does not count the labelled graphs, prescribe connectivity or preserve arbitrary third-layer incidences. It gives no upper bound at unrestricted rank.

## Which returns to keep

Here is the local statistic, with the conventions of [the rank-four comparison](https://github.com/amcnamara/research-complexity/blob/2086085ed6e667a05002b1e92a001d5284cb2837/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/contacts.md). At $r$ take the uncoloured induced ball $K$ of radius two with true degrees. Use the exact layers $A,B,C$ and subsets $U,P$ of $B$ from [the reduction](shorten.md). For the points $`x\in C`$ retain the **set** of rows

```math
 \left(\bigl([S\cap J\ne\varnothing],[J\setminus S\ne\varnothing]\bigr)_{J\in\{U,P\}},
 [|S|\lt \deg x]\right),\qquad S=N(x)\cap B. \qquad (1)
```

Together these data give one record at $r$. With at least 23 live vertices (vertices of positive degree) all scores follow from this record and the isolate count capped at three.

For clarity, start a vertex type at its mark bit and at each step retain the previous type and the **sets** of types of neighbours and of distinct non-neighbours. The support after three steps decides every sentence in the theorem. A quantifier keeps at most one other point, and the three choices are equality, adjacency or distinct nonadjacency. At the outer quantifier one needs only the support. At the first step the mark is separate, the first layer splits by leaf status, unmarked isolates form a class and all live points outside the first ball share a type. Every vertex has an unmarked distinct non-neighbour. At the second step the varying tests within $B$ are covering the active first layer and having a neighbour outside $A$. Only $U,P$ can touch $C$. All live vertices outside $K$ now have one separate type, since they have no neighbour in $A$ and have a neighbour outside the first ball. At the third step the only varying tests there are (1), including the no-contact case with $`S=\varnothing`$ and a neighbour outside $K$. This case is always present since the radius-three ball has at most 22 vertices. There are at least 13 live vertices outside $K$, enough for a distinct non-neighbour there at every step. Inside $K$ the remaining tests use true degrees and actual adjacencies. For every lower type compare its population against the number of matching neighbours plus the indicator of matching self. Unmarked isolates need only the distinction zero, one or at least two after reserving any marked isolate. This explains both the cap and the use of ordinary sets.

Number incident edges arbitrarily at each vertex. A route records the departure and arrival numbers at every step. Our replacement will preserve each such port walk through length six, including the degrees it visits. It will have three properties.

1. Every original return of length at most five still returns.
2. For a specified set of exceptional contacts the selected three-step routes to each contact still have one endpoint.
3. Every new return of length at most six already returned in the original graph.

These imply preservation of the record. The original and new induced two-balls correspond by following the same ports. Compare two paths of length at most two, inserting one edge for an adjacency test and returning by the reverse of the second path. Such tests use at most five steps. Reversal is deterministic using the recorded arrival numbers. The exterior incidences from $B$ therefore correspond, including terminal degrees. Two incidences going to different old endpoints cannot merge, by property 3 on the six-step comparison. At a given old endpoint, two sources in $B$ joined in $K$ by a path of length at most three must stay together by property 1 on that path and the two incidence edges. Thus only splitting into unions of the [short-path blocks](shorten.md) is possible.

Only disconnected contacts from the three specified cases can change their row. In fact for a disconnected contact $`S\subseteq P`$, and a proper split produces only the row $e$ touching just $P$, missing a member of $P$ and having a spare edge. Each new part is strictly smaller than both $`|P|`$ and the old terminal degree. A nonexceptional disconnected contact already has row $e$. Connected contacts cannot split.

This gives a precise sufficient choice if protecting as few occurrences as possible against arbitrary remaining splits.

* If the row $e$ is absent, protect **all** exceptional contacts. Any splitting of one adds that row.
* If it is present, it already has a permanent witness. For each exceptional row without a permanent witness, protect **one** occurrence. Here a permanent witness is a nonexceptional contact, including any contact with a single block. Omitting every witness of such a row would allow its loss under abstract splitting.

The rule applies separately at each root where a disconnected contact occurs. This minimality concerns abstract splits with no cross-root obligations. The construction below can afford to protect even **all** exceptional occurrences. It can drop a six-cycle that only joins two of many boundary points at a degree-three vertex with an edge to spare.

## A projection of all required walks

First apply [the contraction lemma](shorten.md) and then [the star lemma](stars.md). This gives a simple subcubic graph $Y$ and possibly extra edges, at most two extra ends per vertex. Each original vertex has an image, with bounded fibre size, and an edge has a walk of length at most three between the corresponding images. The two orientations have inverse walks.

Apply [WIDTH, Sections 1–2, at the reviewed revision](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md#2-a-projection-cancelling-every-short-closed-walk) to $Y$ **alone**. This is the only short-cycle projection theorem invoked. Its [independent review](https://github.com/amcnamara/research-complexity/blob/b5d381bc729e2b9fc3b5ae061b3640adac6a6442/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls/review.md) concerns the earlier result. The two new lemmas need their own review. WIDTH gives a bounded-degree multigraph with fibres at most $`C_0`$, edge words of length at most $`D_0`$ and empty reduction of every closed walk through length five of $Y$. In its notation one can use

```math
 V_j=3\cdot2^j-2,\qquad C_0=V_{10},\qquad D_0=4^{3V_{11}+1}.
```

Add a separate edge between the corresponding block images for each extra edge, allowing loops and parallel edges, and use it as its image. Call the combined block multigraph $T$. The two lemmas show that every original closed walk through length five and each required comparison of paths of length three has empty reduction in $T$. Indeed the extra edges cancel by construction. The degree is bounded by $`5C_0`$, each original step has a word of length at most $`D=3D_0`$, and one bound for the number of original vertices in each block is

```math
 C_*=(5\cdot4^2\cdot3\cdot4\cdot68\cdot4)
 (2\cdot2\cdot8\cdot24\cdot52)C_0.
```

## Restoring all original vertices at once

The next argument adapts WIDTH's block views. A temporary separating colour allows unrestricted pairing **on the blocks**. Give the original graph a greedy colouring $`\lambda`$ separating distinct vertices at distance at most six, using at most $`V_6=190`$ colours. The colours are discarded after the proof. The sentence has no access to them.

Number the vertices of each block as local slots, and number all incidences of $T$ locally, distinguishing both ends even at a loop. At each block record the slots, original degrees and colours. For every slot and original departure port record the departure ports of its walk in $T$, followed by the terminal slot and original arrival port. Empty block walks are allowed. These instructions use a fixed finite alphabet by the bounds just proved.

Take the rooted tree of all block walks through depth $`6D`$ at every block, with these decorations and both block port numbers on every step. Give every edge an orientation. Classify it by the ordered pair of its end data, each end consisting of its old tree and its local port. A block type consists of its tree and the signed classes at each port, positive at tails and negative at heads. All vocabularies are finite and effectively bounded.

For each class the total positive and negative incidence counts agree. Partition this population of blocks into groups with boundedly many blocks and the same equalities separately. Indeed the nonzero minimal nonnegative integer vectors satisfying the equalities form a finite set by Dickson's lemma. They are computable by enumerating in increasing weight and testing by Presburger decidability whether a nonzero solution dominating none already listed still exists. Every population splits into minimal vectors by subtraction. Assign the actual blocks accordingly. If $a$ bounds the weight of a minimal vector, use at most $a$ blocks per group, taking at least one for the bound.

Pair the ports **arbitrarily** by opposite signs within each class in each group. The block trees are unchanged through depth $`6D`$. The old tree and return port of a new partner agree with those of the former partner. Induct on the remaining depth using this fact at every child, without requiring the same choices at repeated ends of the tree.

Execute the original instructions in the new pairing. From each starting slot the terminal slot, reciprocal port, visited decorations and ordered block port pairs along each step are as in the original execution. The reciprocal instruction reverses the actual walk, by uniqueness of the port at each visited block, and restores the original slot and port. Thus the instructions give an involution of original incidences. This reasoning also holds when the walk is empty. Concatenating for at most six original steps is legitimate because the entire trace uses at most $`6D`$ block steps, including all decorations consulted between them.

For an old required return, the old trace reduces to empty. Consecutive reversed block port pairs in a walk force genuine retracing, also after any previous deletions. Thus the same deletions work in the new trace. The final block returns to the initial one and the final slot agrees as well. This proves properties 1 and 2, using the inverse of the second path for a comparison.

Conversely, if a **new** walk of at most six steps returns, the original walk from the same vertex using the same ports ends with its initial colour. Its endpoints were within distance six in the original graph. They were therefore the same vertex. This proves property 3 without any restriction on new short cycles in the block multigraph. It excludes loops at the restored vertex level. Parallel restored edges would give a two-step return using a departure other than the arrival port on the second step. Its original counterpart is impossible in a simple graph. Thus the restored graph is simple and has the original degrees. Every restored component stays in one group, hence has order at most $`a C_*`$.

Use $`W=\max(22,a C_*)`$. For fewer than 23 live vertices simply keep the original graph, whose nontrivial components each have at most 22 vertices. This finishes the proof for all sizes.

## Exact unary sizes

For any component, define the record using (1) just for the points at distance three, independently of the global population. The record depends only on that component. Thus the realizable **exact histograms** of records on all simple subcubic graphs form the additive monoid generated by the connected examples through order $W$. One inclusion uses the replacement just proved, the other disjoint union. The generators are effectively enumerable. For a trial population with at least 23 live vertices, use the common capped isolate count and the automatic no-contact row, then sum the exact multiplicities of successful records to obtain $b$. This also works for finitely many tests on one shared graph. With fewer live vertices use the actual bounded components and the isolate cap directly. For exact half this last case needs only sizes through 44, since all isolates have a common bit and hence cannot outnumber the live vertices in a balanced graph.

For fixed dimension $m$ and a fixed list of generators, at most $`(n+1)^m`$ vectors through weight $n$ need be visited by additions in increasing weight. Each coordinate takes $`O(\log(n+2))`$ bits and the number of additions per vector is bounded independently of $n$. After the computable fixed setup this gives polynomial bit time in unary size. Alternatively, use nonnegative integer multiplicities for the generators with prescribed total order, the finitely many cap cases and the linear equality $`2b=n`$. Reject zero. Add the bounded small cases separately. Eliminate the existential block by [Haase et al., Corollary 3.2, v1](https://arxiv.org/pdf/2405.01183v1#page=4). Each resulting unary linear comparison stabilizes and every congruence repeats, giving effective ultimate periodicity.
