# Completing and joining induced balls

Let the class consist of nonempty connected planar bipartite simple undirected graphs with every degree three. All drawings, rotations and colors in the argument are auxiliary. No sentence sees them. For quantifier rank $q$ put

```math
 r=q+1,\qquad B=\sum_{i=0}^{r}3^i .
```

Use the **induced** closed ball of radius $r$ at a vertex, with the root distinguished. Call the ball proper when some vertex of the graph lies outside it.

## Local truth

Two isomorphic rooted balls give equal answers to every ordinary two-variable sentence of rank at most $q$ with equality, adjacency and the root singleton, provided each graph has at least five vertices outside its radius-$q$ ball. This is the [single-center comparison](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/locality.md#a-comparison-with-two-reusable-variables) at degree three. Here all degrees are positive.

For clarity, with $i$ moves left, match placed points by the ball isomorphism through radius $i$ and otherwise only require them to be outside that radius. Maintain equality and adjacency of the two points. Start both at the root. When moving from $i+1$ to $i$, one point is retained. Respond to equality with equality, and to a move inside radius $i$ by the isomorphism. A retained point beyond radius $`i+1`$ cannot interfere with this response. For a new outside neighbor of a retained point within radius $`i+1`$, use the isomorphism through radius $`i+2\le r`$. For a retained point farther out, any neighbor of its mate is outside radius $i$. For an outside distinct nonneighbor use one of the five vertices outside radius $q$, avoiding the retained mate and its three neighbors. These moves work in both directions and preserve the singleton. Induction on the formula gives the assertion.

## A face criterion

Consider a rooted connected simple bipartite graph of maximum degree at most three with all distances at most $r$, all degrees three strictly inside layer $r$, and at least one missing incidence. Allow a separate stub for every missing incidence at a vertex. This graph occurs as a proper induced ball of a class member **if and only if** it has a plane embedding with the stubs placed in incident corners so that each face sees a multiple of three stubs. When it occurs it has a completion of order at most $`8B`$ with at least seven vertices outside the ball and an edge with both ends outside it.

**Necessity.** Retain the embedding of a witness on the sphere. Each connected component outside the ball lies in one face of the retained graph. Each cut edge runs in that face up to its attachment. More generally, writing $a,b$ for the two outside color counts in that face and $u,v$ for the numbers of cut edges incident to those respective outside colors, internal edges give

```math
 3a-u=3b-v .
```

All stubs at the ball lie at distance exactly $r$ and have the **same** color by bipartiteness. Thus one of $u,v$ vanishes and the other is divisible by three. This applies separately in every face even when the exterior has many components. Pairing opposite colors is unnecessary for a single ball.

**Sufficiency.** At repeated occurrences on a facial walk, use the prescribed corners and edge ends, with distinct stubs even at one corner. One precise picture is to thicken the embedded connected graph to small vertex disks and thin edge strips on the sphere. The remaining regions are disks with one boundary circle per facial walk. This follows by thickening a spanning tree to a disk and adding each remaining strip across one complementary disk, splitting it into two. Bring the distinct stubs in order to the corresponding circles.

In each complementary disk divide consecutive ends into triples. Put a disjoint small disk by each triple, with three disjoint arcs from that triple in order. Inside it use a cube with one vertex removed. The deleted vertex's three neighbors have degree two, share a color and lie on one face. Connect them in the cyclic order to the three stubs, flipping the patch's colors if needed. Each has one attachment, so even three ends from one old vertex would have distinct neighbors. This uses seven vertices per triple. Equivalently the deleted vertex gives a hole in the sphere drawing through which the three links can pass.

This fills every deficit exactly, creates no loop or parallel edge, and preserves connectivity, planarity and bipartiteness. An exit from the old ball must first reach layer $r$ and take another step. No new vertex can enter the ball and no old distance through $r$ can decrease. There are at most $`3B`$ stubs, so the total size is at most $`B+7B=8B`$. At least one patch is present. Any internal edge of that patch has both ends outside the ball.

## Combining arbitrary numbers of protected balls

A class graph has no bridge. A bridge would give a component with just one missing incidence, contradicting the degree difference equation. Take two disjoint class graphs and delete one chosen edge from each. Pair the two ends on one side bijectively with the two on the other by new edges. Flip colors of one graph as needed. For the drawing, remove a small open disk around the middle of each edge, glue the boundary circles matching the two cut points and suppress the artificial cut points. This gives a sphere, with either prescribed pairing possible. Both original graphs stay connected after deletion, the new edges are simple, and every degree is restored.

Use chosen edges wholly outside all protected balls, starting with the internal patch edges. No incidence of any protected ball changes. The exit-distance argument still applies to their union one ball at a time. A new joining edge itself lies outside every protected ball and can be used for the next join. This operation adds orders exactly. It does not require a graph with multiple protected balls to have them all on its outer face.

## Orders and padding

Every order is even by the degree sum. The cube gives eight. In fact every even order at least twelve is available.

* For an order divisible by four use a prism over the cycle of half that order. The base cycle is even and has length at least four.
* For order $`m\equiv2\pmod4`$, $`m\ge14`$, take a cube and a prism of order $`m-6`$. Remove one vertex of each and join their three former neighbors in cyclic order. The sphere construction now has three cut points on each circle. The two remaining graphs are connected, the endpoints on each side are distinct and monochromatic, and flipping one side gives a bipartition. The order is $`8+(m-6)-2=m`$.

In particular two punctured cubes give fourteen. Using only orders eight and fourteen would also suffice for even remainders at least 36. After dividing by two, choose zero to three copies of seven to match the residue modulo four. The least numbers at least 18 in residues zero, three, two and one are respectively 20, 19, 18 and 21, covering the chosen multiples.

For completeness, orders below six cannot have three neighbors on each side and order six would require the nonplanar complete bipartite graph on two triples. Order ten is impossible too. Its two parts would each have size five. The bipartite complement would be two-regular, hence either a ten-cycle or a four-cycle and a six-cycle. In the first case exactly five pairs on the left have two common neighbors in the original graph and all others have one. Thus there are only five four-cycles. Euler's formula gives seven faces and total boundary length thirty, requiring at least six quadrilateral faces. Each would be a distinct four-cycle since there are no bridges, the graph is simple and all vertices have degree three. In the second case the two left vertices of the complementary four-cycle have three common neighbors in the original graph. The resulting three paths of length two between the same two points leave one missing incidence on each middle vertex. All three are the same color. Each face of this subgraph meets only two of the three middle vertices, so the face degree equation forbids a completion. These small-order checks do not replace evaluation of the sentence on exceptional sizes.
