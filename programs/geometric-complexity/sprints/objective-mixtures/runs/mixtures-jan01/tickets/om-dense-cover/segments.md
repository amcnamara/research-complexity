# Conditional vertices under a two-triple restriction

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author result. Use [the direct edge model](order.md#1-prices-and-contacts). We allow new vertices in the closed optimizer cells, the remaining case in [the cubic dichotomy](cells.md) at `b7b337514f2f8791a749fa90eebc3f0a92d84481`. For a price $W$ let $`s(W)`$ be the minimum number of distinct physical triples in any law representing it. Thus $`s(W)\le2`$ means a pure price or a point on a segment between two of them. Every such segment is an edge of the price hull. The graph formed by the two triangles has no other triangle, and zeroing every other edge frequency exposes the segment.

**Result.** Suppose all global cell vertices have $`s\le2`$. After a generic tight law on disjoint labels fixes a winning face, every nonpure cell vertex in a fresh block is already a global cell vertex, with the **same height and a common winner**. Only pure caps can change the lower convex envelope. If both counts are small, every sufficiently large fresh block needs such a nonpure vertex for each of these anchors. An unrestricted version counts how many extra atoms are needed when releasing even one earlier block changes the optimum. The count is sharp. There is a counterexample to dropping the condition that the anchor fixes its own readings.

## 1. Projection from an exposed face

Use disjoint blocks of physical labels. Take families of anchor triples $`A_1,\ldots,A_d`$ on the first $d$ blocks and a family $B$ on the fresh block. Within each block use all triangles of some fixed graph on its labels. For example use the complete graph or a complete tripartite graph. Write $`P_B`$ for the hull of the pure prices on $B$. The combined price hull is a face of the full one, by setting edge frequencies outside the union of the graphs to zero. Every law on this face uses the indicated triples only. Its mass in each block is determined by the sum of that block's edge frequencies divided by three.

Let $R$ be the edge body and $a$ an anchor price on the first $d$ blocks. Require that all points of the exposed face $F$ at $a$ have the same reading on **every** anchor triple. Denote these fixed lists by $`u_i`$. For example, a generic positive law on the anchor list has this property, by avoiding all vertex comparisons not identically zero there. The constraints fixing these readings inside $R$ cut out exactly $F$.

Use $`h_R,h_F`$ for the two supports on $`P_B`$. For a vertex $`q\in F`$ consider its closed cell in the full price domain on $R$, and intersect with the combined price face. Denote the result by $K$. Define $L$ to be the cell of the same point on $F$ over $`P_B`$. For any $`y\in K`$ of positive fresh mass, let $`\pi y`$ be the normalized fresh price. Then

```math
              L=\mathrm{conv}\{\pi y:y\in\mathrm{vert}(K),\space
                           y\text{ has positive fresh mass}\}.         \qquad (1)
```

In fact such a projection belongs to $L$ because every competitor in $F$ agrees on all anchor readings. Conversely, for any $`b\in L`$, the point $q$ wins on $R$ at $`(1-\epsilon)a+\epsilon b`$ for sufficiently small positive $`\epsilon`$. Vertices outside $F$ have positive deficits at $a$ and there are finitely many. Express this mixture using vertices of $K$. Its projection is a convex combination of the projections in (1), weighting the terms by their fresh masses and renormalizing. This proves (1). Every vertex of $K$ is an actual vertex of a global closed cell, since the restriction took a face. A vertex of $F$ is itself a vertex of $R$. If working with the projected image of $F$ on fresh readings, choose any vertex preimage of the projected winning vertex.

## 2. How many blocks a single global vertex must use

For each $i$ put

```math
 F_{-i}=\{w\in R:w\text{ has the prescribed readings }u_j
                                    \text{ for every }j\ne i\}.
```

These sets are defined by the same readings throughout. Deleting an anchor from a mixture and reoptimizing could change the other readings and would be a different test.

For a vertex $`b\in L`$ let $`I(b)=\{i:h_{F_{-i}}(b)\gt h_F(b)\}`$. By (1) there exists a single global cell vertex $y$ with $`\pi y=b`$. Every such preimage in $K$ satisfies

```math
                s(y)\ge s(b)+|I(b)| .                                 \qquad (2)
```

For if $y$ omits block $i$, all points of $`F_{-i}`$ agree with $q$ on every anchor term of $y$. Since the fresh part is a positive multiple of $b$, no such point can do better on $b$. Thus each block in $`I(b)`$ must be present. Every law needs at least one atom in each such block in addition to the fresh atoms. Even if $`I(b)`$ is empty, strict inequality $`h_R(b)\gt h_F(b)`$ forces at least one anchor block to be present.

Consequently if $`s(y)\le2`$ at all global cell vertices and $b$ is nonpure, then $`y=b`$. The original height is retained. **Every** point of $F$ maximizing on $b$ also wins on $R$ there. This is an equality of actual contacts, with no charge to a representative of a dual certificate.

Equivalently at the level of support, $`h_F`$ is the largest convex function on $`P_B`$ below $`h_R`$ that at each pure price is capped by its value under $`h_F`$. Indeed it meets these bounds, and any candidate is bounded above by $`h_F`$ at every cell vertex of $F$ by the result for nonpure vertices. Convexity on each cell proves the assertion. In particular fixing arbitrarily many disjoint blocks can never reduce the height at a **nonpure vertex of the resulting cells** under this segment hypothesis.

## 3. A simultaneous test required at small cost

Suppose the anchor has a fixed coloring under which its law is tight. This includes any law on disjoint tripartite blocks by giving two of the three parts different constants. Take all triples on $n$ fresh labels. The projected body of $F$ there has lift cost at most $`\mathrm{xc}(R)`$ because the face uses one free equation. Its contact count is at most $`H(R)`$. Indeed, lift each finite collection of usable laws at a common winner by mixing in the same anchor with coefficient $`1-\epsilon`$. Use the anchor coloring and the chosen fresh labeling together. One sufficiently small positive $`\epsilon`$ preserves the common optimum by the same finite deficit argument as in (1).

If

```math
                   \max\{\mathrm{xc}(R),H(R)\}\lt c n^3
```

for a sufficiently small absolute $c$ and large enough $n$, the [pure-cell theorem](cells.md) therefore forces at least one nonpure vertex of the conditioned cells. Under the global segment hypothesis there must be a segment between **two fresh triples** with an interior price that is a global cell vertex and maximizes at a point of $F$. The condition applies to every anchor with the stated properties and every choice of the fresh labels.

For example at counting order choose $`n=C(N^2\log N)^{1/3}`$ rounded up for a large enough fixed $C$ depending on the cost constants. With $M$ available fresh labels and $`M\ge n`$, each $n$-subset needs such a witness. A single witness uses at least four physical labels, so its chance of occurring in a uniformly chosen $n$-subset is at most $`(n/M)^4`$. Thus at least $`(M/n)^4`$ distinct nonpure global vertices of this kind are required for that same $F$. Their winning points in $F$ may differ.

## 4. Sharpness and an adverse tie

Use distinct physical triples with pairwise disjoint labels as named coordinates. Realize a list of readings on these prices by placing each reading on just one edge of its triple and zero elsewhere. Every physical triple contains at most one marked edge. Thus all statements below use a single edge body on actual prices. No lower bound on its joint width is asserted.

**Equality in (2).** Use $d$ singleton anchor blocks and a fresh segment with endpoints $`b_1,b_2`$. Take the convex hull of the following $`d+2`$ points.

* The zero list.
* A list zero on all anchors and taking $`1,-1`$ at $`b_1,b_2`$.
* For each anchor $i$, a list taking minus one there, zero on all other anchors and one at both fresh endpoints.

At a positive mixture of the anchors only the first two points win. Their fresh cells meet at the midpoint $b$ with height zero. Releasing just anchor $i$ allows the corresponding last point to attain one. In the combined simplex all points tie at the unique price of fresh mass $`1/(d+1)`$ split equally and the same total mass $`1/(d+1)`$ at each individual anchor. This is a global cell vertex and its unique law needs $`d+2`$ atoms.

Every global cell vertex has a representation on at most $`d+2`$ atoms here. In the simplex of probabilities its cell is cut out by at most $`d+1`$ comparisons. At an extreme distribution with more than $`d+2`$ positive masses there would be a nontrivial two-sided variation preserving all comparisons and total mass. Any vertex of the projected cell lifts to an extreme distribution by taking a vertex of its preimage face. Thus the bound is sharp even among global cells.

**The fixed readings condition matters.** Take two anchor triples and two fresh triples as above. On the four marked edges let a pair of arrays $`(x,y)`$ have respective values

```math
                  (1,-1),\quad (-1,-1),\quad(1,1),\quad(-1,1).
```

Use the body $`\mathrm{conv}\{x,-x,2y\}`$. At the equal anchor mixture both $x$ and $`-x`$ win, with different readings on the individual anchors. On their face the midpoint of the fresh segment is a cell vertex of height zero. On the whole body the height there is two.

Every global cell vertex nevertheless has $`s\le2`$. Otherwise the probability simplex argument just given would require three positive atoms at an extreme distribution, with both comparisons tight and independent on their simplex. All three forms tie only at $`(0,0)`$ in the two readings. But the pure images are the four corners above and the origin. No nondegenerate triangle on them has the origin strictly inside, since any three corners include an opposite pair. This proves the claim and shows why comparing at the average alone is insufficient.

These examples test (1) and (2). The open step is to exclude or realize the simultaneous contacts in section 3 at low cost, or to handle larger supports of new cell vertices. Their mere number gives no such cost bound.
