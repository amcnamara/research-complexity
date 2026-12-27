# Branches with opposite size bounds

Fix an integer $`g\ge3`$. A cap is a finite connected simple graph of girth at least $g$ with a specified root of degree two, all other degrees three. Its height is the largest distance from that root. Join the root by one edge to a vertex called a site, making the root cubic. The site has two additional neighbors on a path. Count the site and its cap together.

## A largest cap at a fixed height

A cap of height at most $h$ has at most $`2^{h+1}-1`$ vertices, since after the root every vertex has a predecessor and at most two forward neighbors. This upper bound is attained for every $`h\ge g+2`$.

Start from the complete binary tree of height $h$ and supply two more edges at each leaf, using only pairs of leaves. Keep the graph simple with maximum degree three and no cycle shorter than $g$. Pick a leaf $x$ still missing an edge. If some other deficient leaf is at distance at least $`g-1`$ from $x$, join them. The distance condition prevents a short cycle.

Otherwise let $y$ be another deficient leaf, taking $`y=x`$ when the latter lacks both edges. Such a second deficit exists by parity. A ball of radius $`g-1`$ in degree at most three has size at most $`3\cdot 2^{g-1}-2`$. There are $`2^h`$ leaves, more than the sum of two such bounds. Choose a leaf $u$ at distance at least $g$ from both $x$ and $y$. It is already full by the failed first option. Choose a leaf edge $uv$. The point $v$ is at distance at least $`g-1`$ from both deficient endpoints. Delete $uv$, insert $xu$ and $yv$. Degrees are as required even when $`x=y`$.

* A cycle using just one new edge has at least $`g-1`$ other edges by the old distances.
* A cycle using both new edges either uses a remaining old path from $u$ to $v$, of length at least $`g-1`$ by the old girth, or pairs $u$ to $y$ and $v$ to $x$ by old paths, each of length at least $`g-1`$. The first case includes $`x=y`$.

Each step removes two deficits and keeps every tree edge. A leaf edge can first be used only after reaching a leaf, so it cannot shorten any root distance below its original value. This proves the claim. The edge change uses the high-girth switching idea. Compare [Alon, Ganguly and Srivastava, Lemma 2.1](https://arxiv.org/pdf/1908.03694#page=5), which pairs leaves of two trees. Here one root keeps a missing edge and all extra edges stay on the last level.

## A smallest short cap

Take $`h=g+3`$. Call height exactly $h$ long and height below $h$ short. Let $`V=2^{h+1}`$ and let $P$ be one plus the minimum order of a short cap. Both counts include the site. Thus a long site with its cap costs **at most** $V$, a short one costs **at least** $P$, and both extremes occur. For the second, apply the construction at $`h-1`$ to see that the class is nonempty. Enumerate all graphs up to $`2^h-1`$ vertices with one designated root, checking degrees, distances and cycles. This finite computation depends only on $g$ and is fully charged. Smaller $h$ work with the same proof whenever there is a short cap and a long one of order $`2^{h+1}-1`$.

The formula below will only check heights, attachment and closure. It does not test whether a cap is minimal or has as many vertices as its branching bound. The graph promise and the total vote count will enforce the needed extrema.

## Calibrating the votes

In [the encoding](arms.md) a cell has two hubs and six arms, each with $k$ sites. For an alphabet of size $`q\ge1`$ take the least $`m\ge3`$ such that $`Vm\ge q+h+g+9`$. Put

```math
 a=Pm,\qquad b=Vm-1,\qquad k=a+b,\qquad r=3P-1.
```

Each arm has $a$ long sites and $b$ short sites. On one fixed arm withhold $r$ of its long **site vertices**, retaining the votes of the attached caps. Since $`r\le a`$ this is possible. The hubs and all short sites with their caps are ineligible. The other positions on long sites are eligible. Write

```math
 U=6aV,\qquad D=6bP,\qquad C=2+U+D.
```

At the two extremes all eligible positions voting give exactly half, since

```math
 U-D=6P=2+2r,\qquad 2(U-r)=C .
```

For arbitrary inputs the [geometric argument](arms.md#disjointness) gives disjoint checked cells. Suppose there are $c$ such cells, with total sizes $`X,Y`$ of their long and short sites including caps. Every true start is among the eligible vertices of a checked cell. If the total number of vertices is $n$ and $z$ starts are true, then

```math
 z+cr\le X\le cU,\qquad Y\ge cD,\qquad X+Y+2c\le n.
```

Consequently $`2z\le n`$. Indeed

```math
 n-2z=(n-X-Y-2c)+(Y-cD)+(cU-X)+2(X-cr-z).
```

All four summands are nonnegative. At equality the cells cover the graph, every short and long size is extremal in the indicated direction, and all eligible positions vote. In particular $`n=cC`$, even though cap sizes need not be fixed on a damaged input. This argument applies across all components of the same graph.

[Budget.lean](Budget.lean) checks the room on the arms, the arithmetic calibration and the equality implication from the four bounds. [caps.py](caps.py) constructs and tests the degree completions and some small minima.
