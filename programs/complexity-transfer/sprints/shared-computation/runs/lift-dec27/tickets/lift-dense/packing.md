# A minor parameter and fractional cycle packing

For a finite simple undirected graph $H$ of **any** maximum degree, define two integers.

* $`b(H)`$ is the maximum of matching size minus binary biadjacency rank over bipartite graphs obtained from subgraphs of $H$ by subdividing any subset of their edges once.
* $`R(H)`$ is the maximum of the same deficit over bipartite multigraph minors of $H$. Parallel edges count separately when present, so their contribution to a matrix entry is their parity. A pair joined by a positive even number of edges is eligible for a matching.

Allow the empty graph in both. The [minor bound](minor.md#from-subdivided-subgraphs-to-minors) for cubic graphs gave $`b(H)\le 2R(H)`$. In fact

```math
b(H)=R(H). \qquad (1)
```

In particular the [simultaneous source bound](alphabet.md) uses a minor-monotone parameter. Below we also identify the **best universal constant** in the open matching-deficit estimate with the supremum of $`R(H)`$ divided by the fractional edge-disjoint cycle packing number of $H$. The latter formulation has no degree or girth restriction.

## A description on the original graph

Use [binary conserved products](networks.md#conserved-products) on a subgraph of $H$, discarding zero products. The incident sum of the tensors $`p_e\otimes q_e`$ must vanish at every vertex. Require additionally that at each vertex all incident first factors are equal or all second factors are equal. Call these types $P$ and $Q$, choosing one when both apply. This condition was automatic for maximum degree three but is explicit here. A family of marks consists of edges on which the first factors are independent and the second factors are independently so. Write $`B(H)`$ for the maximum number of such marks.

First $`b(H)=B(H)`$. For a witness to $`b(H)`$, [matrix to network](networks.md#conserved-products) gives at least that many marks with the two types supplied by the bipartition. Suppressing the added degree-two vertices is legitimate since either both their products were zero, or both coincide by conservation. At most one of the two edges was marked. Keep that mark on the original edge. Conversely, given the two types on a subgraph of $H$, subdivide edges with equal endpoint types once by a vertex of the opposite type. Copy the tensors and keep one half per mark. This is a bipartite graph with at least the number of marks in deficit by [network to matrix](networks.md#conserved-products). Only the derivation of the two types used the degree bound there.

For clarity the two conversions between matrices and networks apply to multigraphs too. For a matrix coming from a matched graph, order by an actual matching even when its entries in the binary matrix vanish. The [diagonal splitting induction](networks.md#conserved-products) needs only that these actual edges remain available on restriction to a principal block. Assign the kernel products on each actual edge separately, giving exactly the required multiplicities in the conservation equations. In the other direction, independence of the marked factors implies the matrix rank is preserved on deleting all marked rows and columns. In the remaining matrix take a matching from a nonsingular minor and add the marked actual edges. This is the interface checked by [Matching.lean](Matching.lean).

## Pulling a minor back

Take the network with at least $`R(H)`$ marks in a witnessing minor. Each minor vertex has a disjoint branch tree realizing its incidence points in $H$. Give every vertex of this tree its minor type. On a tree of type $P$, put the common first factor on all tree edges. The second factor on a tree edge is the sum of the second factors of the external edges attached on one side of that tree edge. The two sides give the same answer by conservation at the minor vertex, since the common factor is nonzero. At a tree vertex the incident tree edges account once for all attachments except the local ones. This proves conservation there including its own attachments. For type $Q$ exchange the factors. Ignore unused trees and zero products. All external marks survive, proving $`R(H)\le B(H)`$.

## Keeping the marks on cyclic components

For the reverse, start from an assignment with $`B(H)`$ marks. Partition the used vertices into connected components of like type, using only edges of the assignment. Within a component the common factor is the same throughout. Thus at most one mark touches each component.

First move every internal mark of a tree component to an edge between components. For a $P$ tree, delete the marked tree edge temporarily and sum conservation on one shore. The old second factor is a sum of second factors on cross edges attached to that shore. Since it was outside the span of the other marked second factors, one summand is outside as well. Move the marking to this summand. The first factor stays the same. This preserves independence of both lists, so the new mark cannot touch any component already touched by a different mark. Use the same argument for $Q$. No product needs to change in this step.

The [previous estimate](minor.md#from-subdivided-subgraphs-to-minors) charged internal marks of cyclic components separately. Instead, set aside each component still carrying an internal mark. On each factor space quotient by the span of the corresponding factors on **all set-aside marks**. Independence of both lists preserves independence on the remaining marks. Every edge touching a set-aside component acquires zero product, since at least its common factor there is killed. Discard these edges and components. The equations on the rest remain valid by linearity.

Contract each remaining like-type component to a vertex, retaining cross edges with their multiplicities. We can use the original trees for contraction even if some of their products became zero. Discard zero cross products. All surviving marks are now cross edges, and the conservation equations hold after contraction since internal terms occur twice. The resulting bipartite multigraph minor has deficit at least the number of remaining marks. Separately, inside each set-aside component, take a cycle and contract to two vertices with two parallel edges. This adds one unit of matching and zero rank per component. The branch sets are disjoint from everything used above. Adding these minors disjointly proves $`R(H)\ge B(H)`$ and (1).

## Deleting a vertex

If $v$ has type $P$, quotient the first space by the span of its common factor. At most one marked dimension on that side is lost. Choose a maximal independent sublist of the projected marked factors, retaining all their corresponding second factors. All products incident to $v$ vanish. The same reasoning works for type $Q$, or one may just omit a vertex outside the assignment. In particular

```math
0\le R(H)-R(H-v)\le 1.
```

Also $`R(H)`$ is invariant under subdivision. One direction follows by taking minors and the other by suppressing the two equal products at the subdivision vertex, as above. Consequently

```math
\mathrm{pack}(H)\le R(H)\le \mathrm{fvs}(H).
```

Here $`\mathrm{pack}(H)`$ counts a maximum family of vertex-disjoint cycles and $`\mathrm{fvs}(H)`$ is the fewest vertices hitting every cycle. The lower bound uses disjoint parallel pairs. The upper bound uses deletion and the fact that a nonzero conserved assignment cannot live on a forest. The lower inequality can be strict. The complete bipartite graph with three vertices per side has packing number one and $`R=2`$ by its all-one matrix and deletion of two vertices on one side.

## The exact fractional comparison

Let $`f(H)`$ be the fractional edge-disjoint cycle packing number. Assign a nonnegative real number to every simple cycle so the sum on any edge is at most one, maximizing the sum on all cycles. Equivalently, by finite linear programming duality minimize $`\sum_e w_e`$ over nonnegative edge lengths with every simple cycle of length at least one. Let $J$ range over finite simple subcubic bipartite graphs containing a cycle, with girth $`g(J)`$, edge count $`m(J)`$ and deficit $`d(J)=\nu(J)-\mathrm{rank}_2 A_J`$ of the **whole** matrix. Then, allowing infinity,

```math
\sup_J\frac{d(J)g(J)}{m(J)}
=\sup_{H\ \mathrm{simple},\ f(H)\gt0}\frac{R(H)}{f(H)} . \qquad (2)
```

Indeed $`R(J)\ge d(J)`$ and $`f(J)\le m(J)/g(J)`$ by uniform lengths. For the other direction fix $H$ and optimal lengths. Keep just the used subgraph of a typed assignment with $`R(H)`$ independent marks. Split each vertex of degree above three into a path, placing one old attachment per path vertex. Give each path the old type and extend the products by the same tree calculation as for pulling a minor back. Give the new internal edges length zero. Any simple cycle in the split graph contracts to a nonempty closed trail of distinct original edges, of total length at least one. Removing zero products preserves the claim and all marks.

For a large positive integer $K$, replace each edge $e$ by a path of length at least $`K w_e`$ in **number of edges**, using the least positive integer of the required parity. The parity is even for equal endpoint types and odd otherwise. This length is at most $`K w_e+2`$. Alternate types along the path and copy both factors, marking one copy of each old mark. Every cycle traverses whole paths and now has length at least $K$. The resulting simple subcubic bipartite graph $J$ has

```math
d(J)\ge R(H),\qquad g(J)\ge K,\qquad
m(J)\le K f(H)+2m_0
```

by the matrix conversion, where $`m_0`$ is the number of used edges just before lengthening. It is independent of $K$. Since $H$ contains a cycle the assignment has a mark, so $J$ contains a cycle by conservation. Taking $K$ to infinity proves (2).

Thus the [unrestricted physical question](proof.md) is exactly whether $`R(H)=O(f(H))`$ for all finite simple graphs. An unbounded ratio in this single comparison would yield affine reductions of size $`o(ng)`$ at each fixed $`M\ge3`$, even with [expanding hosts](expansion.md). This equivalence concerns **fractional** packing. [Friggstad and Salavatipour, Theorem 1.1 and Section 2](https://webdocs.cs.ualberta.ca/~mreza/research/EDC6.pdf#page=2) exhibit an unbounded gap between fractional and integral edge-disjoint cycle packing in undirected graphs. That gap by itself gives no growth of $`R/f`$. No general upper bound on the two suprema in (2) is proved here.

## Verification

[minors.py](minors.py) compares the two sides of (1) by different enumerations. On every subgraph it tests each bipartition of original vertices up to exchange, inserting one vertex exactly on equal-side edges. Independently it takes all edge deletions and contractions with parallel edges preserved, testing the bipartite instances. Unused vertices may stay isolated. Each test counts matchings on actual edges and uses parity for binary rank. It also tests the vertex deletion bound at every vertex.

The two values agree on all 1,099 labeled simple graphs on one through five vertices. At order five, 291 graphs had value zero and 733 had value one. The complete bipartite graph with three vertices per side, a pair of triangles joined by a path of two edges, and the cube all give two. These are finite checks. The quotient argument, tree construction and the limiting argument in (2) are hand proofs.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/minors.py
```
