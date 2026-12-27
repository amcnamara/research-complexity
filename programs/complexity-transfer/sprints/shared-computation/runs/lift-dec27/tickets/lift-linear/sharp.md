# How much hardness can fit on a few active edges?

[Marked cuts](walks.md) · [External degree inputs and transfer to the formula](obstruction.md)

The cost loss in the small restriction test has a matching example on the **internal** graph problem. This concerns the largest lower bound obtainable by keeping a public set of edge tables active. It does not give a small graph on an unrestricted formula.

Let $G$ be a simple connected bounded-degree expander on $n$ vertices, with any fixed odd-total binary charge. Give each edge $q$ addresses. Allow any defective vertex as output. For a public set $U$ of edges, keep Alice unrestricted. Bob has arbitrary tables on $U$ and tables constant across addresses off $U$. The latter bits can depend arbitrarily on the column. Write $`B_q(G,K)`$ for the maximum over $`|U|\le K`$ of the minimum total number of physical vertices in an exact binary rectangle DAG on this product. The DAG may depend on $U$. Use $`1\le K\le n`$.

For every fixed $`q\ge q_0`$ of [the degree comparison](obstruction.md#large-fixed-alphabet-on-a-small-part), every such graph has

```math
 \log B_q(G,K)=\Omega\left(\log n+\frac{K}{\log(2n/K)}\right). \qquad (8)
```

There is an infinite family of simple expanders of maximum degree three on which, simultaneously for all $K$,

```math
 \log B_q(G,K)=O\left(\log n+\frac{K}{\log(2n/K)}\right). \qquad (9)
```

The upper bound holds for every fixed $q$. Constants in the lower bound can depend on the fixed degree and expansion bounds. Even when both sides of the proposed comparison are restricted by projections, the lower bound passes to every Alice set projecting onto all patterns on the active edges. The matching upper bound concerns the restricted **columns** specified above.

## Lower bound

Even on constant tables, every vertex can be the unique defect. The discrepancy between the fixed charge and any singleton has even total. Pair its support and take paths modulo two. Each singleton therefore needs a different sink, so $`B_q(G,K)\ge n`$.

For $`t=\lfloor a K/\log(2n/K)\rfloor`$ with a sufficiently small fixed $`a\gt0`$, the connected part of [the walk construction](walks.md#two-consequences) uses at most $K$ edges by bounded degree. Here and below take this step when $`K/\log(2n/K)`$ is large. Indeed $`t\log(2n/t)=O(a(1+\log(1/a))K)`$ after rounding in this range. Use its edges as $U$ and the [fixed charge correction](obstruction.md#applying-this-to-the-actual-formula-and-every-terminal) on all other edges, with the corresponding flips on $U$. Every answer decodes. The path enlargement argument gives log size at least $`\Omega(t)-O(1+\log\log(2n/t))`$. The first bound $`\log n`$ absorbs this subtraction, proving (8).

## One family with little excess on every small set

Take $m$ a large multiple of six. Add a uniformly random perfect matching to a fixed cycle on $m$ vertices. Count parallel edges separately for now. By relabelling, the [middle cut count in CHECK](https://github.com/amcnamara/research-complexity/blob/aae35afa28b41d85a1b1a5bfc94f0d519e9c0819/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-host/check.md#independent-size-check) applies. With probability tending to one all cuts with both sides of size at least $m/3$ have at least $m/4096$ edges. Their failure estimate is at most $`2^{1+m/2+2m/100}/3^{m/3}`$, which tends to zero.

Fix $`1\le z\le m/8`$. A set of $z$ vertices making $b$ runs on the cycle has $z-b$ internal cycle edges. There are at most $`\binom mb 2^z`$ such sets. Choose the starts and the positive run lengths in cyclic order, using the labelled starting positions to break ties. To have at least $z+r$ internal edges requires at least $l=b+r$ matching edges inside.

For any fixed such set the probability of the latter event is zero when $`2l\gt z`$. Otherwise a union bound over choices and pairings of endpoints gives

```math
 \binom z{2l}\frac{(2l-1)(2l-3)\cdots 1}
  {(m-1)(m-3)\cdots(m-2l+1)}
 \le 2^z(2z/m)^l .
```

Summing over runs bounds the probability that any set of this size has at least $z+r$ edges by

```math
 4^z(1+2z/m)^m(2z/m)^r
 \le \exp\big((\ln 4+2)z-r\ln(m/(2z))\big).
```

Take $`r=\lceil14z/\ln(2m/z)\rceil`$. Since $`\ln(m/(2z))\ge\tfrac12\ln(2m/z)`$, the probability is less than $`\exp(-3z)`$. Its sum over all positive $z$ is less than $1/10$. Fix a realization with both properties. Remove duplicates and use [peeling](walks.md#two-consequences) to obtain a simple expander on $`n\gt 2m/3`$ vertices with maximum degree three. Removing edges and vertices preserves all the small-set upper bounds with the original $m$.

In particular every connected subgraph on $z$ vertices has cycle rank, meaning edges minus vertices plus one, at most $`O(1+z/\log(2n/z))`$. For $`z\le m/8`$ this follows from the count and $`m\ge n`$. For larger $z$ use the degree bound. This is one simultaneous choice for every budget.

## A rectangle graph priced by cycle rank

Keep only the active edges, including isolated vertices in the resulting graph. Incorporate the decoded inactive bits into their endpoint charges. These new charges are local to Bob and their total stays odd. Split by Bob's first component with odd charge. At most $n-1$ binary internal nodes suffice. Each chosen component with $z$ vertices has cycle rank $`j=O(1+K/\log(2n/K))`$ since $`z\le\min(n,K+1)`$ and the preceding bound is increasing in $z$ up to constants.

In this component choose a fixed rooted spanning tree. Split Alice by the addresses on the $j$ non-tree edges. This costs at most $`q^j-1`$ binary internal nodes. Within each branch incorporate their selected bits into the charge as well. The residual charges $`c_v`$ are now column functions, and the component still has odd total.

For a tree vertex $v$ let $`S_v`$ denote its subtree. A state at $v$ fixes the parent edge address on Alice's side and requires on Bob's side that the chosen parent edge bit differ from $`\bigoplus_{u\in S_v} c_u`$. The root uses a virtual zero. At a state split Alice by the child edge addresses. Now Bob knows every incident bit and the subtree charges. If $v$ is defective, its label is valid on this whole outcome. Otherwise some child edge must differ from its own subtree sum. Indeed equality for all children together with the equation at $v$ would force equality at the parent edge. Split by the first such child and route to its state with the specified address. These are binary trees of row or column decisions with a bounded number of outcomes at each state. We can forget all earlier tree addresses except the incoming one. The destination rectangle still contains the entering pairs.

There are at most $1+q(z-1)$ states per non-tree branch, each with bounded split and terminal costs for fixed degree and alphabet. Even allocating $`O(q^j z)`$ vertices separately to every component costs $`O(n q^{\max j})`$ in total since components are disjoint. This proves (9), counting sinks, splits and merges. The argument permits arbitrary values for all cells on $U$, including tables that happen to be constant. Letting Bob vary the public set itself for free would change this accounting.

## Comparison with local treewidth

For a vertex budget $`2\le k\le n`$, the maximum treewidth of a subgraph on at most $k$ vertices is at least $`\Omega(1+k/\log(2n/k))`$ on every bounded-degree expander, and at most this order on the examples above.

For the lower bound use the same marks and their subgraph with vertex budget $k$. In any tree decomposition assign each mark to a bag containing it. Take a weighted centroid of the bag tree by following a side with more than half the marks until none remains. Deleting the centroid bag leaves components with at most half the marks each, by connectedness of the bags for each vertex and coverage of each edge. Either the bag contains at least $t/8$ marks or we can group remaining components to reach between $t/8$ and $5t/8$ marks. In the second case all crossing edges touch the bag, so bounded degree and the marked cut property force bag size $`\Omega(t)`$. An edge handles the bounded range. For the upper bound delete one endpoint per non-tree edge in each connected component and restore them in all bags of a forest decomposition of that component. This costs at most its cycle rank plus one in width.

[Mehta and Reichman, version 2, sections 3.1–3.3 and Theorem 9](https://arxiv.org/pdf/2204.07827v2#page=14) study local treewidth via excess edges and expander embeddings. For fixed regular degree their stated random graph range has $`k\le n^{1-\epsilon}`$ for fixed $`\epsilon\gt0`$, where $`\log(2n/k)`$ and $`\log n`$ are comparable. See also [the conference text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol245-approx-random2022/LIPIcs.APPROX-RANDOM.2022.7/LIPIcs.APPROX-RANDOM.2022.7.pdf#page=12). The comparison here uses arbitrary prescribed marks for the lower bound, treats budgets up to linear on a simultaneous family for the upper bound, and accounts for all physical vertices in the restricted lift. No claim of priority is needed for the graph estimates.

In particular this public restriction test has a sharp threshold for excluding polynomial size uniformly over bounded-degree expanders at fixed large alphabet. If $`K/(\log n)^2`$ tends to infinity, (8) excludes polynomial size on every host. When $`K=O((\log n)^2)`$, (9) gives a family where every such restriction has a polynomial graph, since $`\log(2n/K)=\Omega(\log n)`$ in this range. A special host or a restriction leaving more positions active may admit a stronger lower bound.
