# Exponential average degree after merging, at minimum size

For $`r\ge1`$, let $`d=2r+1`$. Take the binary polytope

```math
 J_r=\mathrm{conv}\big(\{(a,0,0):a\in\{0,1\}^r\}
               \cup\{(0,c,1):c\in\{0,1\}^r\}\big).
```

It is the join of two cubes. The displayed zero word, left unit vectors, right zero word at height one, and right units at that height give full affine dimension. Its support at $`(p,q,t)`$ is

```math
 \max\left(\sum_i\max(0,p_i),\ t+\sum_i\max(0,q_i)\right).       \qquad (6)
```

The two full-dimensional labels of any cross pair are adjacent in price space. Choose strict signs in the two blocks to specify their two words and adjust $t$ to tie the blocks. Every cross direction $`(a,-c,-1)`$ is different even up to scale. On each side adjacency is exactly that of the cube since the whole side is a face. Thus the graph is the join of the two cube graphs.

| Quantity | Before merging in (6) | After merging |
|---|---|---|
| Full cells | $`2^{2r+1}`$ | $`2^{r+1}`$ |
| Degree of every full cell | $`2r+1`$ | $`2^r+r`$ |
| Witnesses of a fixed cross edge | one | one |
| Witnesses of a fixed same-side edge | $`2^r`$ | one |

Indeed one sign per price within each block and one sign for the final comparison can be set freely by adjusting $t$. Their full-cell graph is a cube, as proved more generally below. In a fixed winning block the other $r$ signs are hidden. The first two rows of the table hold for **every** size-minimum signed graph for this scalar. At $`r=5`$ the refined degree is $11$ and the merged degree is $37$, already greater than $`2d=22`$. The ratio to $d$ grows exponentially.

## Why redesign at the same size cannot avoid this

Use the signed affine and binary maximum model of [the facet argument](adjacency.md#what-a-facet-costs). In a topological order eliminate affine nodes and write each maximum as one hinge plus an affine combination of earlier signals. Write its comparison as

```math
 u_i=a_i\cdot w+c_i+\sum_{j\lt i}b_{ij}\max(0,u_j).
```

Every output gradient is the direct linear term plus a combination of the raw rows $`a_i`$, by substitution. For the support of any full-dimensional polytope, all vertices occur as gradients and their differences span the space. Hence $`G\ge d`$. For bounded error on all real prices, the graph with biases dropped has the same rows and computes the exact support. Equation (6) attains $`G=d`$, so the optimum in either regime is $d$. This argument uses no restriction on real weights, late raw prices or fan-out.

When $`G=d`$ the rows form an invertible matrix $A$. The map from prices to the $d$ comparisons is a piecewise-affine homeomorphism. Given arbitrary $u$, recover $w$ by applying $`A^{-1}`$ to the vector with entries $`u_i-c_i-\sum_{j\lt i} b_{ij}\max(0,u_j)`$. On each closed orthant this inverse is affine with invertible linear part by triangularity. Consequently the refined face lattice is that of the orthants, with one facet for each one-bit flip. This holds with biases too. For an approximate graph the **merging** conclusion refers to its homogeneous limit.

## How many different jumps must one comparison carry?

Select an arbitrary refined witness for each cross edge. Charge the first changed comparison as in [the gate bound](adjacency.md#what-a-facet-costs). For any prefix of the graph whose raw rows span dimension $`j\ge1`$, all cross directions charged in that prefix lie in that span. The last coordinate of every normalized cross vector is $-1$. Intersecting the span with this affine layer leaves dimension at most $`j-1`$ or the empty set. Some $`j-1`$ coordinates suffice to distinguish all those points, by taking independent coordinate functionals on the translation space and padding if necessary. Each coordinate has at most two possible values. Thus at most $`2^{j-1}`$ cross edges can be assigned to that prefix. At rank zero there are none.

In particular the first $`d-1`$ gates of **any** exact graph can receive at most $`2^{d-2}=4^r/2`$ cross edges. Among the last $`G-d+1`$ there must be a single physical maximum receiving at least

```math
 \frac{4^r}{2(G-d+1)}
```

pairwise nonparallel jumps. This applies to any topological order and choice of witnesses. Every minimum graph assigns at least half the cross edges to its last gate. Formula (6) assigns all $`4^r=2^{d-1}`$ to it, attaining the bound per gate in terms of distinct ancestors. In particular one cannot recover a polynomial multiplicity bound by insisting that every maximum be useful, or by taking an optimal graph.

The half guarantee is sharp as well. Put $`A'=\sum_{i=2}^r\max(0,p_i)`$, $`B=t+\sum_i\max(0,q_i)`$. Compute

```math
 T=\max(A',B),\qquad \max(T,A'+p_1).
```

This is (6), still with $d$ maxima. At a cross tie where the left first bit is zero, strict prices within the two blocks force $`p_1\lt0`$. The penultimate comparison changes and the final comparison is strict. For first bit one, $`p_1\gt0`$ and the penultimate comparison is strict while the final comparison changes. Neither can be zero inside a block at such an exact edge tie because that would introduce a third winner. Each gate thus receives exactly half the distinct cross directions. These are refinements of the **same** fan.

Both graphs have linear wires, integer coefficients of magnitude one and maximum depths at most two and three respectively. Sparse indexed lengths are $`O(r\log(2r))`$. Even an ordinary description is cheap. With final coordinate $z$, use $`0\le z\le1`$, $`0\le x_i\le1-z`$, $`0\le y_i\le z`$, for $`4r+2`$ inequalities. Divide by the two layer weights to recover a convex combination, omitting a zero-weight layer. Thus $`Q=\{0\}`$ suffices. After projecting away the height and identifying the two block outputs by $`(x,y,z)\mapsto x+y`$, the image is just a cube. At a pulled price $`(p,p,0)`$ the two blocks tie identically. Recomputing in the new space gives degree $r$ and $r$ maxima suffice.

## Replay and scope

Run `python3 -B join.py` here. The [check](join.py) inverts the comparison coordinates, replays both formulas and enumerates the one-bit facet flips at orders one through seven. At order seven each graph has 32,768 full cells and the merged degree is 135. The two final gates receive 16,384 and 8,192 different cross directions respectively. The argument for all orders is a human proof.

The cube join and its graph are elementary. The comparison concerns the optimum number of physical binary maxima under signed reuse, the refined and merged counts in a single model, and the sharp forced load of the last gate. A negative conclusion about charging by edge directions alone does not rule out charging other compatibility constraints at a tie. In particular this example has few faces compared with the [incidence test](incidence.md) on the correlation family.
