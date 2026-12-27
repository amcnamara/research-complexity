# Three permutations from one marked vertex

This adapts the [two-permutation construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) to include a parent link and **different** numbers of votes and vertices according to the cell label. Only adjacency, equality and a unary predicate $F$ marking the actual start are available. The whole test is a fixed ordinary two-variable first-order sentence. An individual start inspects a finite neighborhood. The argument about all starts uses one graph throughout.

## Geometry and sizes

Enumerate the $`q\ge1`$ possible labels of the [local rule](hierarchy.md) by $`0,\ldots,q-1`$. A label determines a column letter $A$ or $B$ and an activity bit in addition to the other fields. Use

```math
 k=q+16,\qquad g=5+14(k+1),\qquad K=\left\lceil\frac{g+k+1}{99}\right\rceil .
```

Label $a$ has size $`n_a`$ and allowance $`b_a`$ from the [weight table](defects.md#data-allowed-in-a-damaged-graph), multiplied by $K$ and doubled when active. Each cell has $g$ points off its tail, and its tail has $`n_a-g\ge b_a+k+1`$ points since $`n_a-b_a\ge99K`$.

Use five distinct hubs. Each coded arm is a path of $k$ new vertices from a hub, plus one new side leaf at the coded position along the path, counting from one. The last vertex on the path is its tip. The uncoded tail at $R$ is a simple path ending freely.

| Hub | Three branches |
|---|---|
| $R$ | tail, $2$ toward $`X_0`$, $`15+a`$ toward $U$ |
| $`X_0`$ | $3$ toward $R$, $`4,5`$ for outgoing and incoming $H$ |
| $U$ | $6$ toward $R$, $7$ toward $`Y_0`$, $8$ toward $Z$ |
| $`Y_0`$ | $9$ toward $U$, $`10,11`$ for outgoing and incoming $V$ |
| $Z$ | $12$ toward $U$, $`13,14`$ for outgoing and incoming $J$ |

The hub symbols are separate from the mark bits in the labels. Join internal tips by edges for the pairs $`(2,3),(15+a,6),(7,9),(8,12)`$. For each permutation, join its outgoing tip to its incoming tip at the image cell. Paired arms give a walk of $`2k+1`$ edges between hubs, even if the endpoints coincide. The two tips are still different vertices. Hence the graph is simple, undirected and has degree at most three, including with fixed points, inverse pairs and coincident permutation images. Assign vertex labels arbitrarily. The first $`b_a`$ vertices of each tail, measured from $R$, are the only intended true starts.

## What can be checked with two names

A named point is an abbreviation for a previously built unary formula $U$ checked to hold at exactly one point. This check uses existence and $`\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. From unary formulas one can form Boolean combinations and neighbors by $`\exists x\,(U(x)\land E(x,y))`$, test set equality or inclusion and assert that every neighbor of a named point belongs to a stated list and conversely. Each unary occurrence may bind the other name internally. All designations ultimately expand from $F$, using only $`x,y`$. In particular no simultaneous free variables for a list of hubs are required.

From a named point form distance layers by growing balls by one edge at a time and taking differences. Mark layer-$i$ vertices having no neighbor in layer $`i+1`$. For each $i$ propagate this set backwards through successive layers by taking neighbors and intersecting the preceding layer down to layer one. This tests at each first neighbor whether there is an increasing-distance path through it to a terminal at depth $i$. It counts no paths.

**Recover the hub.** At $F$ choose the unique neighbor allowing terminals at two distinct depths through $`\max_a b_a+k`$. In the intended graph a tail start at distance $`i\le b_a`$ sees the two different side leaves at depths $`i+3`$ and $`i+16+a`$ through the direction of $R$. Both paths are shortest. The other direction can reach just the one free end by increasing distances. From this neighbor take successive unique neighbors excluding the previous point. In a finite disjunction over labels and $`1\le i\le b_a`$ require the $i$-th step to be the cell hub $R$ with this label and $F$ at the stated tail position, using all checks below. No reliability of the terminal heuristic on malformed graphs is assumed.

**Read the branches.** From a named hub, classify each first neighbor by the set of attainable terminal depths through $`k-1`$. Arm code $s$ requires just the single depth $`s+1`$, while the tail requires none. Check one neighbor in each specified class and no other neighbor. Every code lies between $2$ and $`k-2`$. The paths continue in this range and in the intended graph the only terminals in range are their indicated leaves. Even two arms joining back to the same hub first meet the join at depth $k$.

**Walk.** With current and predecessor points named, take the unique neighbor other than the predecessor after excluding side leaves. A neighbor is a leaf if all its neighbors lie in the current singleton. This gives the internal arm steps and the walk over a join to its opposite hub. On the unmarked tail keep the final leaf, using plain unique forward steps.

## The three tests at a recovered cell

1. **Weak cell.** Try the label and the specified branch classes. From $R$ reach $`X_0,U`$ by the two internal connections, then $`Y_0,Z`$ from $U$. Read every hub. Name all fourteen arms, side leaves and the tail. Check all $`n_a`$ names pairwise distinct. Check the listed neighborhoods exactly at every vertex, including internal tip matches in both directions. The six external tips each have precisely one neighbor other than their predecessor, named as a singleton. No other untested edges are allowed at any position.
2. **Checked cell.** Require the weak cell and verify each of the six external joins. Cross the join and follow the opposite arm to its hub. Recover its $R$ by the internal path in the table, using code $3$, or $9$ then $6$, or $12$ then $6$, as appropriate. Require a weak cell there with the reached hub in the right role and its reverse tip and neighbor exactly the two ends of the join in reverse order.
3. **Good cell.** Require the checked test at the current cell and all cells used for the finite rule, including all walk prefixes, using the corresponding external joins. Require the [local test](hierarchy.md#addresses-and-edges) at the current cell, comparing the recovered labels and singleton endpoints. There is no recursive demand for the good test at any other cell.

The sentence requires successful start recovery and the good test at that hub. The cell tests once supplied a hub depend only on the graph and that hub. In particular an arbitrary completion of $J$ in a correct model suffices. The formulas do not receive the set of successful starts.

## Disjointness and the count

For counting, consider all occurrences passing the checked test with a supplied hub, even those reached from no start. In the ambient graph recognize a hub geometrically as a degree-three point without a leaf neighbor. This is an external argument about the graph. Within any weak cell exactly the five hubs have this property, since every other branching point has a side leaf.

Every point of a checked cell has a unique nearest hub belonging to the cell. A tail exits only through $R$. On an arm, from position $i$ the distances along the connection to its ends are $i$ and $`2k+1-i`$, and the latter is larger. An attached leaf adds one to both. Until an end, the prescribed chain has only leaf exits. This holds past the external tip by the opposite weak check. Even before knowing that the named cells are disjoint, a shortest route out in either direction has to follow the chain up to a hub, as there is just one nonleaf continuation excluding the predecessor. Repeating an interior vertex cannot give a shorter route.

Two checked cells sharing a point thus share a hub. Its terminal-depth classes determine its role and branches uniquely by the table. From that hub the inward path uniquely fixes $R$, which then fixes the label and every position. Thus the cells coincide. This proves the disjointness used in the count, covering different tail lengths as well.

Between checked cells each direction has at most one destination, and reverse tips and hubs match. Consequently $`H,V,J`$ restrict to partial injections on this set. The walks required at a good cell are defined there. All true starts belong to the designated positions of good cells, so even in malformed graphs $`4b\le n`$ and the [margin bound](defects.md) applies. Conversely in an intended realization of the local rule every designated start is accepted, by the recovery and neighborhood checks. There are no further votes, because the checked cells already partition that graph.

[Pointed graph tests](ports.py) check this reading on shuffled vertex labels and altered graphs.
