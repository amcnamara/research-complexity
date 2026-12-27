# Allow a list of answers at each input

Keep the [product and weight gap](gap.md#the-product), now allowing each position $i$ a fixed set $`S_i`$ of at most $l$ source vertices, $`l\ge1`$. A directed difference at $i$ must guarantee **at least one defect somewhere in this set**. No procedure for finding it is required. Thus even arbitrarily costly refinement of that input rectangle into differently labelled pieces is allowed if these are all the answers used. This also covers monotone substitutions reading any $l$ source stars per output. For the latter, if a raw row is contained in a raw column on those stars, monotonicity forbids a directed difference.

On every connected source with $`n\gt l`$,

```math
 W\ge 0,\qquad n\le l(W+4).\qquad (7)
```

The order bound needs no degree or expansion hypothesis. For the growing-list consequence at the end we will bound the degree. The next [boundary argument](boundary.md) addresses much larger lists on expanders.

## Demand coverage

Choose a uniform row $X$ and put $`p_i=\Pr[A_i(X)=1]`$. For each $u$ use all slopes and demands equal to the incident parities of $X$ except at $u$, where we flip one bit. This defines a legal column having only $u$ defective for $X$. Here and below choose one table deterministically for each slope and demand vector. A directed difference at $i$ requires $`u\in S_i`$ and has probability at most $`p_i`$. It also has probability at most $`1-p_i`$. Indeed, toggle the row on a fixed path from $u$ to a vertex outside $`S_i`$. The new row satisfies every demand on $`S_i`$ and hence must have a zero at $i$ if the column does. The toggle preserves uniform measure. Counting at least one witness at each $u$ gives

```math
 n\le l\sum_i\min(p_i,1-p_i).\qquad (8)
```

## Independent projections

Pack $t$ edge-disjoint subtrees each with more than $l$ vertices. Root a spanning tree. While at least $l$ edges remain choose a deepest vertex with at least $l$ descendant edges. The branches there, including their first edge, have at most $l$ edges each. Take branches until reaching $l$, remove those edges and their vertices other than the common root, and repeat. Each step uses at most $`2l-1`$ edges, so $`t\ge1`$ and

```math
 n\le(2l-1)t+l .
```

For each block $j$ use slopes exactly on its edges. Choose uniform odd demands on its vertices and zero elsewhere. For a position $i$ let $`q_{ij}`$ be the probability that the random row restricted to these edges extends to **some** row with $`A_i=1`$. Any such partial assignment produces local parities on $`S_i`$ at which the column bit must be one. The block meets $`S_i`$ in a proper subset of its vertices. On this subset the incident parities of uniform block edges and the uniform odd demands have the same law. Indeed the former are uniform even on the full block by the tree equations, and both parities have identical proper marginals. Outside the block all equations are vacuous. Thus the column probability of one is at least $`q_{ij}`$.

The projection events for fixed $i$ are independent since the edge sets are disjoint, even at a shared vertex. Every row with $`A_i=1`$ is in all of them. Therefore $`\prod_j q_{ij}\ge p_i`$. Average over a uniform block, apply the arithmetic-geometric mean and subtract the expected row weight to get

```math
 W\ge \sum_i(p_i^{1/t}-p_i)
 \ge \frac{t-1}{t+1}\sum_i\min(p_i,1-p_i).\qquad (9)
```

For the second inequality interpolate the concave function on the two sides of $`1/2`$ using its values at zero, half and one. The coefficient $`2^{1-1/t}-1`$ suffices and is at least the displayed one since $`(1+1/t)^t\ge2`$. Combine (8) and (9). The additive error in $`n\le lW+2n/(t+1)`$ is at most $`4l`$, proving (7).

## The price of a larger list

The linear dependence on $l$ in an order bound is real. Replace each vertex of a connected graph of degree at most three by a connected group of $l$ vertices using a pendant path. The old edges are the boundary edges of the groups. This is a source graph. Map rows to the old row on the original graph. For each column keep the old edge slopes and sum the demands in each group. They still have odd total. A defect of an old vertex guarantees a defect in its group by cancellation of internal edges. Composing with the [sharp embedding](gap.md#sharpness-and-the-role-of-extra-bits) of any such induced old graph uses only the old weight gap, with one list per old vertex. The order has grown by $l$ while the quotient problem remains just as easy to tabulate. This example makes no claim about expansion or hardness proportional to the enlarged order.

For any integer $`1\le l=o(\log P)`$ take $`k=\lceil\log(Ll/(2\log P))\rceil`$ in [the counter](counter.md#one-dag-saturates-all-prefix-depths). Its saving tends to infinity. Every successful product has $`n\le 2\log P+4l`$, including the trivial case $`n\le l`$. With maximum degree four there are at most $`2^{2n}`$ rows. OR over their image conjunctions of one bits. This costs at most $`P2^{2n}\le P^{5+o(1)}`$ and separates the two images by existence of a directed difference. One per terminal prefix and the selector together still fit below $`P^8`$. For a single product at exponent $`a\gt1`$ replace the constant two in the denominator defining $k$ by $`(a-1)/4`$. Its sufficient size becomes $`P^{1+(a-1)/2+o(1)}`$. These image circuits are nonuniform. They require neither evaluation of the original maps nor an efficient recovery of their lists.
