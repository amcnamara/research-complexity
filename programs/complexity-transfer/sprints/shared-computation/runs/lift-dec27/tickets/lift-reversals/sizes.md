# Exact costs of the easy pairs, with shared nodes

Use [the six private labels](threshold.md) and [the pair classification](pairs.md). For any pair in the three rows of that table the respective optima are **5, 13 and 43**, including all terminals. These statements use no external lifting theorem.

## Keeping every clause legal

Here is one common restriction for the lower bounds. Any putative smaller graph uses at most 42 sink labels, or at most 52 for the separate tree comparison below. Choose a raw vertex not named by any copied original sink, avoiding also the charged vertex. There are at least 72 vertices. Satisfy every other star by a spanning tree rooted at the chosen vertex. Keep all four products of each edge equal and all other private blocks and the padding at one. In the selected enforcer use the following additional choices.

* For the first row fix $t=a=1,b=c=0$ on both sides, leaving $d$ free.
* For the second fix $t=1,a=b=0$ on both sides, leaving $c,d$ free.
* For the mixed row fix $t=0$ on both sides, leaving $a,b,c,d$ free. In selecting the raw assignment first give the charged star its correct parity by giving the singleton edge two ones. Put one private one for the other party on an edge of its assigned double, with product zero. Give the last edge product zero. This realizes both original misses and both link misses. Complete the other stars except the chosen vertex on the connected complement of this star, using the same spanning-tree argument with the boundary values fixed.

These are entire products of the free private bits. They obey the promised reversals even for the split suffixes in [the table](pairs.md). Changing a single $c$ cannot falsify a group. The link clause is satisfied at equal products, and all other added clauses outside the chosen enforcer pass. The one possible original defect has no named sink. Pulling back by these restrictions leaves only the specified local relation available at any nonempty terminal, with no increase in physical size. This is why the lower argument is valid when any occurrence is a legal output.

For counting, if a label must have $j$ zero products, pairs with exactly one private zero in each of those positions have $`2^j`$ orientations. No rectangle with this label can contain two different orientations. One cross pair would supply both ones at a required zero. To use this argument each orientation must be realized on an input where that answer is **forced** among the remaining labels. With $\ell$ reachable sinks, elementary edge counting gives at least $\ell-1$ internal nodes.

## The first two rows

The [five-node proof](threshold.md#a-sharp-pair) uses two zero orientations for $S$ and one sink for $R$.

When $a=b=0$, query the product $c$. At one report $Q$. In each zero branch query $d$ to return $R$ at one, $S$ at zero. A product query uses two internal nodes. Read the first bit, then the other if needed. This gives $2+1+2\cdot5=13$ nodes. On the restriction above, the output is unique. The necessary sink counts are one for $Q$, two for $R$ and four for $S$ by the two zero positions $c,d$ of the latter. Seven sinks prove optimality.

## The mixed row

Here $t=0$ everywhere. The following are the exact local reasons for a failure.

| Label | Products required | Necessary sinks |
|---|---|---:|
| $P$ | $a=0,b=1$ | 2 |
| $Q$ | $a=b=0,c=1$ | 4 |
| $R$ | $b=c=0,d=1$ | 4 |
| $S$ | $b=c=d=0$ | 8 |
| $T$ | $a=d=1$ | 1 |
| $U$ | $a=1,d=0$ | 2 |

For $P,Q$ each listed pattern already forces its answer. For $R,S$ additionally set $a=0$. For $T,U$ additionally set $b=1$. These choices realize every needed orientation with a unique answer. Thus at least 21 sinks are needed.

**Construction.** Query $b$. If one, query $a$ and report $P$ on its two zero branches. For each of the two zero branches of $b$ query $c$. At one query $a$ and report $Q$ on its zero branches. When $b=c=0$ query $d$ and return $R$ at one, $S$ at zero. In **all three** places where the $a$ query gives one, go to the same $d$ query returning $T$ at one, $U$ at zero. Its rectangle retains just the promise and $a=1$, which fixes both private $a$ bits. The other restrictions may be forgotten. Each product query creates two binary internal nodes and each direct zero answer uses two distinct leaves. Counting the shared exit once gives

```math
2+4+2(2+4+2\cdot5)+5=43.
```

## Why 42 nodes do not suffice

Suppose there are at most 42 nodes. There must be exactly 21 sinks with the displayed multiplicities. For a reachable binary DAG with $i$ internal nodes, the sum over nonroot nodes of indegree minus one is $`i-\ell+1`$ (or smaller if unary nodes are retained). It is at most one here. Thus there is at most one node $M$ with two incoming edges, and every other node has a unique path from the root except descendants of $M$. On unfolding, each node appears once or twice. Only the subtree rooted at $M$ can be repeated.

An unfolded binary cover tree on a rectangle can be shrunk to a disjoint rectangular partition without adding leaves. Restrict children to the current rectangle. If one suffices, take it. Otherwise a child missing a row forces the other to contain every column, and likewise with rows and columns exchanged. Both proper children must span the same side. Partition the other side between them, then continue down the tree. This also applies to the subtree of $M$ on its own full rectangle, regardless of the histories above it.

Restrict to $d_A=d_B=1$. For $a_A=a_B=1$ let each player's private $(b,c)$ range in order over $10,01,11$. The matrix of cells where $T$ is forced is

```math
\begin{pmatrix}
1&0&1\\[0pt]
0&1&1\\[0pt]
1&1&1
\end{pmatrix}.
```

On either off-diagonal zero cell in the first two rows, $R$ is also valid. Write $R_1,R_2$ for the physical $R$ sinks of these two opposite private orientations. Each is unique for its orientation by the tight sink count. With the same $(b,c)$ strings and either or both private $a$ bits zero, the corresponding $R_j$ is forced. Therefore if its unrolled leaf occurs once, the rectangle of that leaf in the partition must contain the corresponding off-diagonal cell too, by crossing $(a_A,a_B)=(1,0),(0,1)$.

Similarly a single occurrence of the $T$ leaf in the partition must contain both off-diagonal cells by crossing the two forced diagonal cells. The following argument rules out every location for a merge.

1. If $T$ has a single path, both $R_1,R_2$ must be repeated to avoid the forced overlap. This already rules out no merge. In the remaining case the rectangle of $M$ contains all the inputs forcing those two orientations, since their sinks are below $M$ with no other entrance. Crossing the two orientations with $`(a_A,a_B)=(1,0)`$ on the first and $(0,1)$ on the second gives a forced $T$ inside $M$. This requires the unique $T$ sink below $M$, contrary to its single path.
2. Suppose $T$ is below $M$. Neither $R_j$ can also be there. Otherwise the rectangle at $M$ contains every input forcing $T$ and every input forcing that $R_j$. Its own subtree has no further merge. Partitioning **that subtree** would force its single $T$ and $R_j$ leaves to intersect in the corresponding off-diagonal cell, impossible.
3. Thus both $R_j$ have single paths. In a partition of the full unfolded tree they take the two off-diagonal cells. The seven ones would have to be partitioned into at most two rectangles from the two appearances of $T$. The displayed matrix has determinant $-1$, while a sum of two rectangle indicators has rank at most two.

This argument uses unique orientations only at the tight 21-sink count. It allows overlap and enlargement everywhere in the actual DAG. The disjointness argument is applied only after unfolding a tree or restricting to a subtree without merges.

## Exact cost without reuse

The mixed pair needs **53 nodes in a tree**. Making three fresh copies of the five-node shared exit gives this upper bound. To see the matching lower bound, shrink the tree to a partition as above. The 21 forced orientations still need separate leaves. Count additional leaves independently for each private $d$ pair $11,10,01$.

On each slice repeat the matrix argument. For $11$ use $T$ and the two opposite $R$ orientations, and for $10,01$ use $U$ and the two opposite $S$ orientations with this fixed $d$ pair. Call the former label $X$ and the latter two orientations $Y_1,Y_2$. Count leaves meeting the respective forced inputs, and also any $X$ leaves on the matrix. No two of these three slices can charge the same leaf. One slice requires different labels, and a rectangle for $U$ or $S$ cannot mix the two orientations of the zero product $d$.

* If each $Y_j$ has one leaf, both off-diagonal cells must go to those leaves. At least three $X$ leaves are needed by the seven-cell argument.
* If just one $Y_j$ has one leaf, its off-diagonal cell excludes a single $X$ rectangle covering both diagonals. At least two $X$ leaves are needed in addition to at least three for the two $Y_j$.
* If both $Y_j$ have multiple leaves, these already cost four, and an $X$ leaf is still necessary.

Thus each slice needs at least five leaves for three of the required orientations. The other twelve orientations are separate by crossing. In total we need $21+3\cdot2=27$ leaves and at least 26 internal nodes. Sharing saves exactly ten nodes in this example. The first two optima already have tree realizations.
