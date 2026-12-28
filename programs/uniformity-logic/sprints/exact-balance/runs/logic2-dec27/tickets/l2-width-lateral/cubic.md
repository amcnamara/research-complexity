# An exact-half transfer for triangle-free cubic inputs

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Theorem.** For any fixed Boolean combination of all ordinary two-name singleton votes through rank four and the bit for an edge within the third layer, suppose there is a balanced graph of order $n$ whose live vertices all have degree three and which has no triangles. There is a **simple subcubic** balanced graph of the same order with computably bounded component sizes. We allow isolates in the input and squares in the live graph. The output need not preserve these input restrictions. In particular this covers the full cubic pentagon-heptagon test in [the map obstruction](tiles.md), without assuming a surface or periodicity.

The argument uses [the one-sided criterion](balance.md). It does not prove the simultaneous degree and vote assertion on this class. Small graphs in the sign test are allowed to be arbitrary live subcubic graphs.

## Eight local patterns with a majority

Use the layers $A,B,C$ and two-ball $K$ of [the first proof](proof.md). Suppose $`\phi_7`$ holds. Call the following conditions regular for this calculation.

* At least two vertices are in $A$, they are independent and each sees some but not all of $B$.
* Each member of $B$ misses some member of $A$, has a neighbour outside $A$ and misses another member of $B$.
* No member of $C$ sees all of $B$.

These conditions are only local. In particular the degree of the mark need not be three. Give each member of $B$ one of the letters in this table.

| Letter | Neighbour in $B$ | Neighbour in $C$ |
| --- | --- | --- |
| B | yes | no |
| C | no | yes |
| M | yes | yes |

Use the set of letters present and append a plus sign for saturation (some member of $C$ has all its neighbours in $B$), a minus sign otherwise. This label determines the ordinary votes at the frozen isolate cap, with the large live context of [the transfer](balance.md).

Indeed the first two steps of type refinement are uniform on $A$, on $B$ and on the live exterior separately, since all members of $A$ are active and $`P=B`$. At the third step the types on $B$ are distinguished just by the two tests in the table. All miss some other member of $B$ and see and miss $A$. Every first-layer vertex sees and misses $B$ and misses another member of $A$. The root has fixed type. The live exterior has the types with no contact, partial contact and spare, and optionally partial contact and no spare. The lateral edge guarantees the second type and the live threshold the first. The isolate tests are fixed. Only support after three steps enters the ordinary sentence votes.

The [finite witnesses](patterns.py) give the following strict majorities with the true bit. They are evaluated with the external padding from the transfer. For a ring add the listed chords to the zero-based cycle of the indicated order. For the two generalized Petersen graphs use two indexed layers of size $p$ with steps one and $k$ respectively and a matching at equal indices.

| Label | Count | Order | Example |
| --- | ---: | ---: | --- |
| C− | 7 | 7 | Cycle |
| C+ | 12 | 15 | [Subdivided incidence graph](balance.md#why-two-examples-suffice-at-girth-at-least-six-without-leaves) |
| CM− | 10 | 10 | $`(p,k)=(5,1)`$ |
| CM+ | 8 | 12 | $`(1,5),(2,8),(3,9),(4,10),(7,11)`$ |
| BCM− | 14 | 14 | $`(0,3),(1,5),(2,7),(4,12),(6,10),(8,11),(9,13)`$ |
| BCM+ | 8 | 12 | $`(1,9),(2,5),(3,11),(4,8),(6,10)`$ |
| BM− | 9 | 12 | $`(0,4),(1,6),(2,8),(3,10),(5,9),(7,11)`$ |
| M− | 20 | 20 | $`(p,k)=(10,2)`$ |

Only these eight individual counts rely on a finite check. To reproduce them at each root, form the three layers by repeatedly taking the neighbourhood of the preceding layer and removing all earlier and current vertices. Test the within-layer edge, the regular conditions, the two table columns for each second-layer point and containment of any third-layer neighbourhood in the second layer. Full ordinary refinement is unnecessary in this calculation. Include the components of the examples in the bounded list of the transfer. In the one-sided case none of these labels can then be dangerous.

## Contracting small pieces with few exits

Call a vertex set a piece if its induced graph is connected, has at least two vertices, has no bridge and sends at most three edges outside the set. For any family of pieces of size at most $m$, their overlapping unions have size at most $`3m`$ and at most three exits each. To prove this, discard contained sets and start a union with one remaining set. Add an intersecting set only when it enlarges the union. The new set cannot contain the union because it would contain the starting set. Both induced graphs are bridgeless, so each uses at least two edges between the intersection and its own difference. These four distinct edges count as exits of one of the two sets but no longer exit the union. The union remains connected and bridgeless since the two graphs meet and an additional internal edge already has a path joining its endpoints. Hence successive exit bounds are three, two and one. With at most one exit a further enlargement is impossible. At termination the union covers the whole overlap component, as claimed.

Contract **all** pieces of at most eleven vertices by these disjoint unions. Simplify loops and parallel edges, obtaining a simple subcubic graph $H$. Fibres have size at most 33. An original edge maps to one step or an empty walk with the usual reversal convention.

We will apply the [rank-four projection](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md#a-projection-of-all-required-walks) to $H$. It suffices for all original returns through five. The following facts show that it also suffices for the original exceptional comparisons.

* If at a live root $r$ some second-layer vertex touches all of $A$, then it and $r$ together with $A$ form a piece on five vertices, containing a complete bipartite graph with parts of sizes two and three. Every three-step path from $r$ shortens.
* Otherwise $A$ has three independent members with six child edges to $B$, and each member of $B$ has one or two parents and belongs to $P$. Thus $`|B|\ge3`$ and the only possible exceptional contacts are saturated triples. Indeed cubic saturation requires three neighbours and a covering pair would require $`|P|=2`$.
* For a disconnected saturated triple take the three paths via its respective parents as in [the record test](proof.md). Their union has minimum degree two, since the first steps cannot all coincide. If a contracted piece meets it, some edge of the union contracts by subcubic degree and minimum internal degree two on both sides. All comparisons then follow through length five by comparing with the shortened arm.
* Otherwise these paths keep all their vertices distinct except for the old equalities. A shortcut between endpoints of length at most two again settles all comparisons. If they still have distance three, the terminal contact is saturated with the same three parents in layer two. A disconnected contact there is protected by the rank-four projection on $H$. For a connected contact use its chain of links of length at most three inside the new two-ball. Each link compares the two incidences at the common terminal by a return of length at most five. Any route within the two-ball agrees after reduction with going via the root along chosen shortest paths, by the comparison of length at most five for each edge. Thus this case too gives the required common endpoint after reduction.

## Exhausting the remaining true roots

Apply the preceding observations at a true root in the original triangle-free cubic live graph. If a second-layer vertex touches all of $A$, every lateral witness shortens by at least two steps in $H$ and is protected. Otherwise we have the regular conditions. Indeed the six child edges give at least three members of $B$, so each first-layer point hits and misses $B$. If $`|B|=3`$ each member has two parents, hence misses another member of $B$ by degree. For larger $B$ this is automatic. A point of $C$ touching all of $B$ would require $`|B|=3`$ and use every outgoing port there, impossible with a lateral edge.

An edge of $C$ requires some letter C or M. Outside the eight labels above there are only three cases to consider, counting the two saturation choices for BC together.

**M+ or BM+.** Every member of $B$ has a neighbour in $B$. Each such edge makes a pentagon through the root since its endpoints cannot share a parent by the triangle ban. Every parent edge is included in such a pentagon, by using that parent and any parent of the other endpoint. Hence $K$ is bridgeless. Attach a saturated vertex from $C$ by all three edges. This preserves bridgelessness. At most six edges had led out of $K$, at most one per member of $B$, and three of them are now internal. This is a piece of at most eleven vertices. Every lateral witness loses at least its first and last steps.

**BC with either sign.** Take a connected component $Q$ of the vertices with letter B inside the second layer. All its vertices have one or two neighbours there, with no edges to the vertices with letter C. Hence $Q$ is a path on $`k\ge2`$ vertices or a cycle on $`k\ge4`$. The lateral edge has two distinct parents in the second layer, of letter C, since a common parent would make a triangle. This leaves at most four of the six child edges for $Q$. A path would use $`k+2`$ child edges, so it could only consist of two adjacent vertices each with two parents. Their parent sets intersect, a triangle. Therefore $Q$ is a four-cycle, each of its vertices having one parent.

Use $Q$, its parents and the root as a piece. At least two parents occur by the triangle ban. Each parent edge lies on a cycle through $Q$ and the root using a second parent, as does each root edge in the piece. If there are $p$ parents, the number of exits is at most $`(3-p)+(2p-4)=p-1\le2`$. The size is at most eight. When all three parents occur, both initial steps of the witness paths contract. With two parents, all four child ports at those parents are already used on $Q$. Both lateral paths must go via the remaining first-layer point. Their seven-walk then already cancels by returns through five.

Thus the projection through $H$ protects every true bit outside the majority list, including all dangerous bits in the one-sided case. The [exact-half transfer](balance.md) finishes the proof with a bounded-order component witness in both sign cases. This is a statement about a single common witness of the prescribed order. The theorem alone gives neither a general spectrum algorithm nor a way of deciding whether a triangle-free cubic input exists.
