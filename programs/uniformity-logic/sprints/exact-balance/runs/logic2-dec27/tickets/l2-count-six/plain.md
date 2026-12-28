# Counting all successful marks for the six-step vote

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate proof

**Claim.** Let $G$ range over all simple undirected graphs on $`[n]`$ of maximum degree three. For [LOCAL's actual sentence](https://github.com/amcnamara/research-complexity/blob/c79bfd3fce883c40b62b45dede05fd3202aa8486/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences) $`\phi_6`$ let $`W(G)`$ consist of all successful choices of the singleton in $G$. There is a deterministic algorithm in polynomial bit time on unary $n$ computing

```math
 P_n(z)=\sum_G z^{|W(G)|}.
```

In particular the plain labelled middle coefficient at positive even order is obtained exactly. Reject order zero and odd orders for the balance decision. The proof here is independent of the earlier rank-four counting candidate and needs no general enumeration theorem.

## A region with at most two edges leaving

At $r$ write $A,B,C$ for the layers of exact distances one, two and three, $`K=\{r\}\cup A\cup B`$, $`p(x)=|N(x)\cap B|`$ for $`x\in C`$, and

```math
 H=\{x\in C:p(x)\lt\deg x\}.
```

A vote succeeds exactly when $H$ is nonempty and there exists $`b\in B`$ adjacent to every member of $H$. Then $`|H|\le 2`$, because $b$ has a neighbour in $A$. For each success use the **unique** vertex set

```math
 D_r= K\cup(C\setminus H)\cup\{x\in H:p(x)=2\}. \qquad (1)
```

This set is connected and has diameter at most six even internally, by the paths to $r$. Every edge leaving it is either from $B$ to an omitted member of $H$, or from an included member of $H$ along its one remaining edge. Each omitted point has one parent and every included spare point has degree three. Hence the cut has size at most $`|H|\le 2`$. An edge between two third-layer vertices is allowed. It can use up an exit, or stay internal. A degree-three point with two parents and one extra edge is kept with **both** parents. Replacing it by separate points could destroy the vote. Including all one-parent points instead would allow four exits.

Use the identity

```math
 P_n(1+t)=\sum_G\sum_{S\subseteq W(G)}t^{|S|}. \qquad (2)
```

Only selected successes need verification. Every other root is unrestricted. For each term let $`U=\bigcup_{r\in S}D_r`$. Call the connected components of the **induced graph** $`G[U]`$ pieces. All remaining vertices are called outside vertices. These rules merge even disjoint regions joined by an edge. No choice of covering vertex $b$, subfamily of regions, order of merges or assignment of a shared vertex is counted.

## Two bounds on a piece

Write $`\delta(X)`$ for the number of edges leaving $X$. If two connected sets of cut at most two touch by an edge while disjoint, the union has cut at most two by subtracting both incidences of that edge. If they intersect and neither contains the other, two distinct edges leave their intersection, one into each difference, by connectivity inside the two sets. Cut submodularity gives

```math
 \delta(X\cup Y)\le \delta(X)+\delta(Y)-\delta(X\cap Y)\le 2.
```

Containment is immediate. Thus **any connected union** of regions has cut at most two. Add them in a connected order in the graph of overlaps and adjacencies. This applies in particular to each piece.

Fix any starting vertex in a piece and use internal distances. Every breadth-first layer has size at most 380. Through depth six use the subcubic ball bound $`1+3(2^6-1)=190`$. For a layer at distance $`i\ge 7`$, take all regions in the piece meeting the ball of radius $`i-7`$. Their union contains that ball by coverage, is connected, and lies within distance $`i-1`$ by the diameter bound. A shortest path to layer $i$ first leaves this union on one of at most two cut edges and then has at most six steps left. Two balls of radius six suffice. This proof also applies with the cut measured just inside the piece. The whole graph need have no bound on width, and a piece need have no bound on order.

## Counting pieces

For a piece give the $`q\le2`$ edges leaving it distinct numbers $`1,\ldots,q`$. On the inner graph record their inner ends, allowing repetition. Record the partition of the numbers according to equality of their outside ends, ordered by least number, and the true degree of each such end. These data outside the inner graph come from a fixed list. Require different inner ends in the same part, check the degrees including the numbered edges, and require an outside degree at least the size of its part and at most three. A part is a **port** of the piece. Its mate will be one outside vertex. Distinct ports must reach distinct outside vertices.

Within a proposed connected piece mark a subset $S$ of inner vertices. Use a formal outside point per port, attached by the indicated edges with its stated degree. Require the following.

1. At each selected root require $K$ entirely inside. Compute $C$, $p$, $H$ and the vote, require success, and require (1) entirely inside.
2. Every inner vertex must belong to some such (1).

These tests are exact in every completion respecting the ports. Any exterior neighbour of $r$ or a first-layer vertex causes rejection. Once $K$ is internal, all third-layer vertices are obtained directly from $B$. Equality and the number of parents of each exterior one are determined by the partition. Its degree suffices for the spare test. No missing outside edges need guessing. Coverage at an inner vertex uses only selected centres at internal distance at most three. Thus a bounded internal radius suffices for the entire verification, with the numbers on the inner ends, the partition and the stated degrees. In particular a double edge of the **contracted** description must keep the common exterior point even when its two inner ends are far apart.

For each fixed boundary specification compute the number on $s$ inner labels by selection count, through $`s=n`$. Here and below one can refine by fixed finite vertex data with fixed-radius checks and their population counts. A direct algorithm is as follows.

* Take label one for the first vertex. Append nonempty layers with at most 380 indexed places each. Specify their decorations, internal edges and edges to the preceding layer. Require a neighbour in that preceding layer for each new vertex. There are no other edges. Thus the layers are uniquely the distance layers in the resulting connected graph. Count each numbered exit exactly once by a finite mask.
* Keep a window of consecutive layers for all tests of bounded internal radius. A radius $R$ test at layer $i$ sees only layers from $`i-R`$ through $`i+R`$. Allow an extra layer for degrees. Check a layer when its window is full, padding the beginning and end with empties. Numbered incidences can use the prescribed partition throughout. All tests above can use $`R=7`$ with one extra layer. Keep size and the required population counters. There are polynomially many states and transitions since the window and alphabet are fixed.
* On appending a layer of size $h$ after $j$ vertices multiply by $`\binom{s-j}{h}`$. This chooses its labels in increasing order for its indexed places. For each fixed prefix the unused set has the same cardinality, and the subsequent rules never inspect label values. This counts labelled graphs exactly once, even for repeated isomorphic layers. There is no breadth-first parent choice.

Run the table per size if needed. The bound applies to every valid inner description, since the verified regions already have internal cut at most two. Conversely every actual piece with its selected set and exit numbering is included.

## Joining pieces to the unrestricted exterior

Contract each piece to a vertex and combine any two edges from it to the same outside vertex. The quotient is simple subcubic. There are no edges between pieces. At an outside vertex number the $k$ incident **quotient** ports arbitrarily and give each a weight in edges of one or two, summing to the original degree, at most three. Edges of multiplicity two must go to a piece. Edges between outside vertices have multiplicity one. Match the piece ports to outside ports with the same multiplicity and the prescribed outside degree. Order the piece ports by the partition rule above. No extra numbering there is needed. All checks are pairwise or unary on fixed types. In particular the total degree of an outside point is checked even if it occurs in several descriptions.

For completeness, count port matchings giving a **simple quotient** on $m$ labelled vertices with assigned finite types. A state counts vertices by original type and subset of unused ports. Fix a particular vertex from a nonempty class and remove it, assigning its remaining ports in order to distinct remaining vertices and one compatible unused port on each. For every ordered list of target classes and port names, multiply by the product over classes of the falling factorials $`(a)_j`$, where $a$ is availability after removing the source and $j$ is the number of uses of that class. Update each target's unused subset. Include the case of no remaining ports. The empty state has value one. The invariant is that **no two remaining vertices have yet been joined**. Thus the distinct-target condition is exactly what simplicity requires. The choice of source is fixed for the recurrence, with no multiplicative factor. The counts suffice by permutation of vertices within each class. The table has fixed dimension and at most three targets per transition.

For each $`1\le m\le n`$ sum over type populations, assigning types to quotient labels by their multinomial. Use the matching count above. An outside vertex contributes $`u/k!`$. A piece of type $a$ with $q$ numbered exits contributes

```math
 F_a(u,t)=\sum_{s=1}^n\sum_{j=0}^s
         \frac{N_a(s,j)}{s!\,q!}u^s t^j,\qquad (3)
```

where $`N_a(s,j)`$ is its inner table on $`[s]`$ with $j$ selected vertices, including choices of the inner ends. For each row take the product, multiply the coefficient of $`u^n`$ by $`n!/m!`$, and add. Use a separate unit term at order zero.

To check the factors, for specified sizes the label allocation to the ordered pieces and singleton outside vertices has $`n!/\prod s!`$ choices. Transport inner labels in increasing order. In the inverse direction the selected set determines all regions and the entire partition into pieces and singletons, by the two checks and the ban on piece-to-piece edges. Given the recovered labelled graph and selected set there are exactly $m!$ quotient namings, $q!$ orders of the **actual cut edges** at each piece and $k!$ orders of the quotient ports at each outside vertex. These recover the inner and outer data uniquely, including when both cut edges have a common end. The exit names travel with the edges even when their inner ends coincide. There is no other multiplicity. This proves (2) before any signed cancellation.

## Resources and scope

All series can be truncated at total size $n$ and have a fixed number of variables. There are polynomially many type populations, transitions and coefficients. Layer histories, ordered assignments, partial port matchings and all labelled subcubic graphs each have at most $`(n+2)^{O(n)}`$ possibilities, by bounded choices per vertex and lists of $`O(n)`$ labels. The inner and matching tables use integers. In products of (3) at size through $n$ the product of size factorials divides $n!$ by the multinomial identity. Port denominators divide $`6^n`$. The extra quotient divisor divides $n!$. These bounds give polynomial bit cost for intermediate sums, products and exact rational conversions. Finally substitute $`t=z-1`$ by binomial expansion, adding at most a factor $`2^n`$ in absolute mass. Equivalently the middle is

```math
 [z^{n/2}]P_n(z)=\sum_{j\ge n/2}(-1)^{j-n/2}
 \binom j{n/2}[t^j]P_n(1+t) \qquad (4)
```

for positive even $n$. This algorithm uses only the size. The proof counts the full class, including graphs with no selected regions, disconnected graphs and arbitrary isolates. It is specific to this vote's cut bound. General rank-five voting and the complete spectrum remain open here.
