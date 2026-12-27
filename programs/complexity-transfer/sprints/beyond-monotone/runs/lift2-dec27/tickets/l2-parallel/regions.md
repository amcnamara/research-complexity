# Many triples incident to the same connected regions

**SUPPORT · graph lemma for the parallel NOT test · hand proof.** The aim is to vary which positions hold an instance while keeping the parity tests on the rest of the graph fixed. The same connected sets can then serve many instances. Only the positions for the individual tests have to be disjoint.

## Statement

Fix $`\Delta\ge3`$ and $`0\lt\alpha\le\Delta`$. Let $G$ be any sufficiently large simple undirected graph on $v$ vertices with maximum degree $`\Delta`$ and at least $`\alpha |S|`$ edges leaving every set with $`|S|\le v/2`$. For every integer $`3\le R\le v^{1/10}`$ there are $R$ pairwise disjoint connected vertex sets, called regions, with the following simultaneous property.

For **every unordered triple** of distinct regions there are at least $`c v/R^3`$ distinct centers joined to the three indicated sets. Each center is outside the regions, with three nonempty paths disjoint except at that center, entering those regions at their last vertices. The centers and all internal path vertices are disjoint across the entire collection. The ends inside a region may repeat. Each path has bounded length. The positive constant $c$, the length bound and the order threshold depend only on $`\alpha,\Delta`$.

Contracting the regions and shortening the three arms per center thus gives a bipartite minor with a linear number of degree-three vertices. This differs from requiring disjoint models of a linear number of prescribed edges between separate groups of branch sets. In particular the proof makes no large-minor assumption.

## Deleting vertices and keeping an expanding graph

Use the [pruning argument](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md#pruning-audit-and-a-strict-extension) with expansion parameter $b$ on a graph of order $n$. For a prescribed deletion $X$ of size at most $`bn/(16\Delta)`$, iteratively remove sets of at most half the remaining order with remaining edge boundary below $b/2$ times their size. Let $Y$ be the additional vertices removed and $H$ the induced remainder. Then

```math
|Y|\le 2\Delta |X|/b,\qquad
e(Y,H)\le b|Y|/2,\qquad e(X,H)\ge b|X|.
```

Indeed the boundary of any prefix of $Y$ counts at most all edges to $X$ plus the remaining boundaries at removal, totaling at most $`\Delta |X|+(b/2)|Y_{\mathrm{prefix}}|`$. While that size is at most $n/2$, expansion bounds it by $`2\Delta |X|/b\le n/8`$. A first crossing of $n/2$ ends at size at most $9n/16$, forcing boundary at least $7bn/16$ against at most $11bn/32$. Summing boundaries at deletion gives the second inequality. Apply expansion to $`X\cup Y`$, of size at most $3n/16$, and subtract the second inequality for the third. The remainder has expansion at least $b/2$.

In any such remainder, balls from a set containing a fixed positive fraction of its vertices reach over two thirds of the graph in bounded radius. Up to half the order they grow by a factor at least $`1+b/(2\Delta)`$. Above half, the complement shrinks by a factor at most $`1-b/(2\Delta)`$. Starting at a single vertex gives diameter $`O(\log n)`$ by intersecting two such balls.

## Disjoint choices of triples

Put $`L=\lceil v^{1/3}\rceil`$. In a spanning tree take $`N=\lfloor\epsilon v/L\rfloor`$ disjoint connected pieces of sizes between $L$ and $`\Delta L`$, called tiles. Take $`\epsilon=\alpha/(32\Delta^2)`$. Repeatedly cut off a deepest rooted subtree with at least $L$ vertices. Its child subtrees are smaller and the remaining tree stays connected. The total to be used is at most $`\epsilon\Delta v`$, so the procedure lasts the required number of steps.

Take $X$ the union of the tiles and apply the preceding deletion with $`b=\alpha`$. In $H$ mark every vertex adjacent to $X$, choosing just one edge from each mark to a tile. There are $`\Omega(v)`$ marks by $`e(X,H)\ge\alpha |X|`$ and the degree bound. Each tile accounts for at most $`\Delta^2L`$ marks. Disregard tiles with fewer than $`\alpha L/(2\Delta)`$ marks and their marks. At least $`\alpha NL/(2\Delta)`$ marks remain. Split the retained tiles into three classes with linearly many marks each, by accumulating a third of the total twice with overshoot $`O(L)`$.

Find $`\Omega(v)`$ pairwise vertex-disjoint trees of bounded size in $H$, each containing three designated marks, one of each class. To see this, delete the vertices of trees found so far from the **original** $H$ and apply the deletion lemma there with $`b=\alpha/2`$. As long as the number deleted is below a sufficiently small constant times $v$, the additional loss is only a constant multiple of that number. Each class still has a positive fraction of marks. The three bounded-radius neighborhoods each cover more than two thirds of this remainder. Take short paths to a common vertex, a spanning tree of their union and the three marks used. This consumes only boundedly many new vertices. The temporary pruning is recomputed each time.

Attach each designated mark to its tile by the chosen edge. The three tiles are distinct. The minimal subtree connecting these three external endpoints has a unique branch vertex in $H$. This is the center. Keep the three arms to the endpoints. A tile appears in $`O(L)`$ trees since marks do not repeat.

## Assigning labels and joining the pieces

Give each retained tile an independent uniform label in $`\{1,\ldots,R\}`$. For a fixed unordered triple of distinct labels, let $Z$ count trees realizing it. If there are $M$ trees then $`\mu=\mathbb E Z=6M/R^3`$. A tree indicator is independent of all individual indicators on disjoint tile sets. At most $`O(L)`$ others share a tile, and each covariance is at most the expectation of the first indicator. Therefore

```math
\mathrm{Var}(Z)=O(L\mu),\qquad
\Pr[\text{some triple has count below }\mu/2]
=O(R^6 L/v)=o(1).
```

Here we used Chebyshev and a union bound. Fix a successful labeling. We can afford to lose $`o(v/R^3)`$ trees **in total**, even if all lost trees hit just one triple.

Start with each retained tile a separate component. Join only components with the same label. At each step let $D$ consist of the vertices of $H$ on the joining paths already taken. Prune the original $H$ after deleting $D$, again with $`b=\alpha/2`$. If two tiles with the same label, in different components, both have a mark in this remainder, join them by a short path inside it between two such marks and the two chosen attachment edges. Merge their components. At all steps

```math
|D|=O(N\log v)=O(v\log v/L)=o(v/R^3).
```

Indeed there are at most $N$ mergers, and each path adds $`O(\log v)`$ vertices by the diameter bound, keeping the next deletion within its allowed size. Previously built paths and all tiles are avoided internally. Extra edges of $G$ do not count as selected links.

At termination, all tiles of a given label that still have a mark in the final remainder lie in one component. A tile without such a mark lost at least $`\alpha L/(2\Delta)`$ distinct marks to $D$ and the final pruning. Thus there are $`O(|D|/L)`$ such tiles. Discard all trees meeting $D$ inside $H$ and all trees using a tile without a surviving mark. Disjointness inside $H$ and the per-tile incidence bound cost $`O(|D|)`$ trees altogether. The temporary pruned vertices outside $D$ belong to no joining path and may still serve on arms.

A positive constant times $`v/R^3`$ trees survive for each triple. Consequently every label has a component containing surviving tiles. Take that whole component as its region, including joining paths. The regions are disjoint and connected, and surviving trees meet them only at their designated endpoints. This proves the statement.

## Comparison

[Chuzhoy and Nimavat, Large Minors in Expanders, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) guarantees arbitrary guests up to order $`v/\log v`$ in vertices plus edges. That result would give fewer centers by a logarithmic factor if applied directly to this incidence graph. Here the incidence pattern is special, and only the three-arm parts are independent. No priority claim for the graph lemma or exponent $1/10$.
