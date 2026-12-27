# Size and cycle rank do not decide the cost

The following comparison keeps the **same** four-occurrence formula, singleton, number of named implications, component order, number of remaining edges and even planarity. Only the locations of the names change. It concerns what the charged component can look like, without optimizing over lists of any given length.

For every matched WIDTH side $q$ and every integer $`3\le k\le q/25`$, there are two planar spanning residuals on $`n=8q^2`$ vertices with cycle rank $`(k-1)^2`$ and the following costs.

| Residual | Treewidth | Physical clause cost |
|---|---|---|
| Cycles joined in a tree | 2 | $`\Theta(n)`$ |
| Subdivided wall with trees attached | $`\Theta(k)`$ | $`\log(2S)=O(k+\log n)`$ and $`\log(2S)=\Omega(\log n+(k/\log^3(2+k))^{1/4})`$ from published inputs |

Under the fixed-range degree premise the second cost satisfies $`\log(2S)=\Theta(k+\log n)`$. For $`k=\lfloor q/25\rfloor`$ the second cost is already superpolynomial by the published route, while the first is linear. Recall that the matched formula length is $`N=\Theta(q^2)`$. In both examples name precisely one implication port on each omitted raw edge, with either party assigned its zero. The lists are feasible by [the local comparison](local.md). No conditions are imposed on the other ports.

## Tree of cycles

In the [raw WIDTH graph](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph), contracting each eight-cycle gives the base shear multigraph. It is connected because each horizontal or vertical unit step can be realized by two shears. Keep the matching edges of one spanning tree of this base. Keep exactly $`(k-1)^2`$ eight-cycles whole, and break every other one into a path by omitting one cycle edge. The resulting graph is connected and planar. Each unbroken cycle contributes one to the cycle rank. A cycle has a decomposition of width two by keeping one vertex throughout a decomposition along the remaining path. Joining decompositions by an edge bag still has width two. The linear bounds now follow from [the state count](upper.md).

## A wall in the same host

In a rectangular lattice of $2k$ columns and $k$ rows indexed from zero, keep all horizontal edges and the vertical edge from $(i,j)$ to $(i,j+1)$ just when $i+j$ is even and the latter row exists. This is a connected planar graph of maximum degree three. Contract each horizontal pair of columns $2a,2a+1$ within each row. Each pair has exactly one vertical edge across each row boundary. The result is the ordinary square grid of side $k$. The original wall has $`2k^2`$ vertices and $`k(2k-1)+k(k-1)`$ edges, giving the claimed cycle rank.

Use the small one-cell version of [WIDTH's two-shear grid](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/minor.md#a-grid-in-each-cell). Place the lattice starting at $`X=Y=\lceil q/5\rceil`$, so both coordinates stay in $`[q/5,3q/10]`$. A horizontal unit step goes via $(X-2Y,Y)$ by the inverse of the first shear and then the second. A vertical one goes via $(X,Y-2X)$ by the transpose moves. The changed coordinate of an intermediate cell is in $`[3q/5,9q/10]`$ modulo $q$. Hence all intermediate cells are outside the lattice, horizontal and vertical ones are disjoint, and they are distinct by translation along each row or column.

In the actual eight-cycles the two horizontal matching edges use intermediate ports zero and one, and vertical ones use two and three. Join them with the single intervening cycle edge. At an original lattice cell the attachments are a subset of ports four through seven. Keep the subpath from the least to the greatest used port in increasing order. With three attachments the middle one is the branch vertex. With two choose one endpoint, and with one take just that port. This gives a subdivision of the wall inside the original simple cubic graph. Extend to a spanning connected graph by repeatedly adding one edge to a new vertex. These tree attachments preserve planarity and cycle rank. The charge location can be anywhere in the extension.

Two consecutive columns of the wall give bags of size $2k$. Subdivision preserves this width bound by attaching bags of size three to a bag containing the original endpoints, keeping the far endpoint along each subdivided path. Attaching trees uses only edge bags. The lower bound $w\ge k-1$ follows by contraction to the square grid. Indeed contracting an edge preserves the connected-bag property when merging its endpoints' names. In the grid each union of a row and a column induces a connected subtree of bags meeting it. Any two such crosses intersect. Pairwise intersecting subtrees share a node, by taking the deepest among their nearest nodes to a fixed root. Hence one bag hits all crosses, requiring at least $k$ vertices since a smaller set misses both a row and a column. Apply the [grid lower bounds](lower.md) directly at side $k$.

## Consequences for other residuals

For an arbitrary sequence of these promises, $w=O(\log(2N))$ suffices for polynomial size in the formula length. If $`w\ge(\log(2N))^{36+\varepsilon}`$ eventually for a fixed $`\varepsilon\gt0`$, the published bound already implies superpolynomial size. The fixed-range and sixth-power premises together let one replace $36$ by $6$.

For every family of charged components excluding a common fixed graph as a minor, [Demaine and Hajiaghayi, Theorem 2](https://erikdemaine.org/papers/GridMinors_Combinatorica/paper.pdf#page=2) give a square grid minor of side $`\Omega(w)`$, with the constant depending on the excluded graph. This includes planar components. Consequently under just the fixed-range lifting premise in addition to published graph theory,

```math
\log(2S)=\Theta(w+\log(2n)).
```

Polynomial cost in $N$ is then equivalent to $w=O(\log(2N))$. For polynomial cost measured in $n$ instead, replace $N$ by $n$ on both sides of that criterion. The layout uses the actual charge location, without any distribution or choice of its position.
