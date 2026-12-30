# Few vertices obstruct simultaneous large support at the dimension minimum

Consider any full-dimensional polytope with $N$ vertices in dimension $d$. Suppose an exact scalar graph uses just $d$ physical binary maxima. Use the [normalized notation](control.md), free signed affine maps and the minimum number of raw labels spanning a vector. Take $`s\ge4`$ independent gap slopes on an open cell. Let $D$ be the minimum raw support over **all nonzero combinations** of these slopes.

**Vertex bound.** With $`q=\lfloor s/4\rfloor`$ one has

```math
 D\le (2\lceil\log_2 q\rceil+2)\left\lceil\frac{2N-1}{q}\right\rceil
   =O\left(\frac Ns\log(2s)\right).                                    \qquad (6)
```

No binary or common-tie hypothesis is needed here. If each parallel direction contains at most $M$ distinct polytope edges, then also $`N-1\le d M`$. In particular with $`s=\Omega(d)`$ the requested $`D=\Omega(\sqrt d/\log d)`$ requires $`N=\Omega(d^{3/2}/\log^2 d)`$ and $`M=\Omega(\sqrt d/\log^2 d)`$. Linear minimum support would require $`N=\Omega(d^2/\log d)`$. The split graph has at least $`2^m`$ vertices from the independent set alone.

## A spanning tree with raw directions

By full dimension the $d$ raw rows form a basis. All prescribed values of all preactivations occur together. Given a vector of values, subtract from each entry its bias and the combination of earlier positive parts and solve for the raw linear coordinates. This is a continuous inverse to the price-to-gap map. Every strict sign mask consequently occurs on an open set. All other prices lie in closures of such sets.

Use [the independent-tail recurrence (3)](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md) with the entire graph as the tail, now permitting arbitrarily many parallel edges. On mask $`\sigma`$ the scalar gradient is

```math
 \ell+\sum_i \delta_i a_i,\qquad
 \lambda_i=c_i+\sum_{h\gt i} b_{hi}\delta_h,\qquad
 \delta_i=\sigma_i\lambda_i .
```

This follows by collecting contributions backwards through the affine substitutions. It identifies attainable tuples $`\delta`$ bijectively with vertices. Each gradient is a vertex because the mask is open, each vertex wins uniquely on some open set which meets a strict mask, and the raw basis separates tuples.

For two masks differing only at label $i$, write $`g_i`$ for the gap slope given the common earlier bits. Changing bit $i$ from zero to one changes the scalar gradient by $`\lambda_i g_i`$. Indeed substituting the fixed later bits leaves coefficient $`\lambda_i`$ on the positive part at $i$. If this difference is nonzero, the two gradients are endpoints of a polytope edge. Prescribe gap zero at $i$ and strict values of the given signs elsewhere. Locally at that price only these two masks occur, and both gradients maximize there by continuity. Every vertex maximizing there would win uniquely arbitrarily close by adding a sufficiently small multiple of a price exposing it alone. It would have to be one of these two. Thus the exposed face is the claimed segment. The test excludes switches whose effects disappear downstream.

Start with the all-zero tuple as the root. Work backwards through labels. For each distinct attainable later tuple keep its representative with all unprocessed bits zero. Extending by $`\delta_i=0`$ keeps that vertex. Whenever $`\lambda_i\ne0`$, extending instead by $`\delta_i=\lambda_i`$ with earlier bits zero attaches a new vertex by the single-bit edge just proved. Its difference from the retained vertex is $`\lambda_i a_i`$ since every earlier bit is off. Distinct later tuples and the nonzero new coordinate prevent collisions. Induction gives a spanning tree on exactly the target vertices. Its $`N-1`$ edges use just the $d$ raw directions, proving the multiplicity bound. With no parallel edges this forces a simplex, consistent with the independent-tail argument.

For each selected label $i$ choose a later tuple with $`\lambda_i\ne0`$. There is one, since otherwise all gradients have the same $i$th coordinate in the raw basis relative to $`\ell`$, violating full dimension. Prescribe the earlier bits of the **given cell**, and use the chosen later bits. Toggling $i$ now gives an actual edge parallel to the given $`g_i`$. These edges need not coexist on that cell. They represent its very slopes, scaled separately by nonzero factors. There are $s$ distinct edges by independence.

## A short relation through the tree

Traverse every tree edge twice in a depth-first walk. Partition the $`2N-1`$ visit times into at most $q$ intervals of length at most $`L=\lceil(2N-1)/q\rceil`$. Group vertices by the interval of first visit. Any two vertices in one group have tree distance at most $L$, using the intervening part of the walk.

Form a multigraph on the groups by adding the $s$ selected edges between their endpoint groups. A loop gives a cycle of length one, and parallel edges give a cycle of length two. Otherwise the graph is simple. Since $`s\ge4q`$, repeatedly deleting vertices of degree at most two cannot empty it. In the remaining graph of minimum degree at least three a breadth-first search to depth $`h=\lceil\log_2 q\rceil+1`$ must find a collision. Without a cycle of length at most $`2h`$ the paths that never immediately retrace an edge to depth $h$ would have distinct endpoints except for identical paths, giving at least $`1+3(2^h-1)\gt q`$ vertices. This is the elementary tree argument underlying the [Moore bound](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf#page=2).

Orient such a cycle. Between successive selected edges, connect the endpoint of one to the start of the next by the raw tree path within distance $L$. The paths can visit other groups. The sum of oriented displacements of the resulting closed walk is zero. Its selected-edge part is a **nonzero** combination of the given slopes since the cycle uses distinct selected edges with nonzero factors and these slopes are independent. The other part uses at most $`2h L`$ raw labels counted even with repetitions. This proves (6).

## Boundary of the argument

The essential restriction is $`G=d`$. Already $`\max(0,x,y)=[y]_++[[x]_+-[y]_+]_+`$ on the binary triangle can use three shared physical maxima, with the positive part of $y$ computed once. Its last raw row is zero. When both early bits are off the last gap must vanish. Thus the free choice of all prescribed gap values fails even one comparison above the dimension. This example breaks a proof step, without deciding the vertex bound at higher cost. Nor does having many vertices imply large support. For the $d$-cube the $d$ independent positive parts are minimum and each gap uses just its own raw unit.
