# Same lengths and numbers of labels at very different widths

**Resource comparison.** In the [printed family](physical.md), the path has length $3q$ and exactly four inputs have three joint uses. Each added coordinate below is read **once in each map**. For the same $q$, the same number of bits and the same individual read counts, the labelled endpoint indicator can have constant tree tensor width or require $`2^{\Omega(M)}`$ width. The two mutual graphs are isomorphic preserving the first bit and the distinguished source. The isomorphism need not preserve coordinate labels. All admissible answers are blue.

Here and throughout, width refers to the exact [single-tree model and incidence conventions](../bit-width/width.md) at `765b3e12a8ce6266c588da40b6cbd50809ba5f18`. It measures a representation retaining which words are endpoints. A separator has no requirement to make this representation. The earlier proof uses up to $`2+\deg(i)`$ names of a centre. We use its rank and bag arguments. The change here is to realize the two partitions by permutations with no extra occurrences and to control the entire graph when adjoining them to two nontrivial forward rows.

## Two permutations

Take a connected simple undirected graph $H$ on $n\ge2$ vertices with $e$ edges. Add one bit per cell in the set

```math
 C=\{(i,i):1\le i\le n\}\ \cup\ \{(i,j):\{i,j\}\in E(H)\},
 \qquad d=|C|=n+2e .
```

Both orientations of every edge occur. Let $T$ transpose the cells and $R$ move each row cyclically by one place in increasing column order. With functions composed right to left, adjoin $T$ to $F$ and $RT$ to $G$, independently of all the old bits. Print $RT$ directly as one permutation. In particular there are no intermediate wires. The two compositions on the added bits are $R$ for the outgoing test and $TRT$ for the incoming test.

A padding word passes the outgoing test exactly when constant on each row. Its transpose is constant on each column and passes the incoming test. The row and column values must agree at the diagonal for a word passing both tests. The edge cells then force equality along $H$, leaving just the two constant words. [Transpose.lean](Transpose.lean) proves the two supports and their intersection, the pairing and the individual read counts given a transpose, a cyclic order reaching each row diagonal and connectivity.

The new bit count is $M=q+3+d$. Each padding bit has exactly two printed uses. The entire print still has $2M+2$ names and $4M+6$ truth bits, by [the core count](physical.md). The two constant padding words give two copies of the old mutual graph, including loops and isolated vertices. Zero padding preserves the distinguished path and its final failure. For every nonconstant list of row values and every old mutual edge, the corresponding tail with those row values is paired to the head with the same list of column values. These are isolated single edges because neither padding word passes both tests. All remaining vertices are isolated. For fixed $n,d$ the description gives an isomorphism between any two choices of $H$. Match row and column lists by their values, match the unused padding words arbitrarily, and keep all old bits unchanged.

There are $`3\cdot 2^{q+n}`$ tails and as many heads. Exactly $`2\cdot 9\cdot2^{q-2}`$ words have both incidences. The number of admissible labels, excluding the distinguished source, is therefore

```math
 6\cdot 2^{q+n}-9\cdot 2^q-1 .
```

## Labelled support and incidence

Use any field. Take a tensor with nonzero entries exactly on the admissible words, or on all endpoints including the distinguished source. Give each bit one leaf of a tree of maximum degree three. Internal indices are summed and the largest bond dimension is $W$. Let $k$ be the treewidth of $H$. Then

```math
 \log_2 W\ge (k+1)/3 .
```

In the core, pin only $`A_{a-1}`$ to one and every other bit to zero. Since $a\ge2$, this is a source other than the distinguished one. The remaining support consists exactly of the row-constant words. Pin instead $`A_0=B_3=1`$ with all other bits zero. This is a sink, selecting the column-constant words. The same tree must work after either pinning. Source deletion has no effect on either slice.

An edge cut splitting $b$ row groups gives a diagonal submatrix of size $`2^b`$ by setting the unsplit groups to zero and using a single freely chosen bit per split group on each side. Its diagonal entries are all nonzero. The rank across that cut is at most $W$ by summing over the bond index. The same reasoning with the other pin applies to columns. For index $i$ use the union of the minimal subtrees spanning row $i$ and column $i$. They meet at the diagonal leaf. These unions define a tree decomposition of $H$ by placing the index in every bag of its union. The two ends of an edge meet at a shared cell leaf. A tree edge belongs to at most $`2\log_2 W`$ unions. Each union through an internal node uses at least two incident edges there. Hence an internal bag has size at most $`3\log_2 W`$. A leaf bag has size at most two, and $W\ge2$ since some row is split. This gives the bound, including for arbitrary nonzero weights on the support.

For joint incidence $J$, make one factor for every coordinate equality of each composition on one word. Join only its essential variables after simplification. The core has two disjoint pair tests and two unary colour tests, plus constants. The padding has the row and column cycles of equality tests. Each separate incidence graph has treewidth at most two. In $J$, row $i$ and column $i$ together with their corresponding factors are connected and meet at their diagonal. In any decomposition replace each bag by all the indices of these connected sets it meets. The result decomposes $H$ by the same intersection argument, and each original vertex contributes at most two indices. Conversely, from bags for $H$ take all row and column cells of each listed index. The occurrences of a cell are connected since its two indices meet in some bag. Attach each equality factor with its two arguments at a bag for the corresponding row or column. With maximum degree $`\Delta`$ this gives

```math
 (k+1)/2\ \le\ \mathrm{tw}(J)+1\ \le\ \max\{3,(2\Delta+1)(k+1)\}.
```

At bounded degree the [bag construction](../bit-width/width.md#a-priced-representation) gives width $`2^{O(k+1)}`$ for the actual indicator with or without source deletion. It transmits intersection assignments and sums a constant number of products for $O$, $I$, $OI$ and the zero pin. With linearly many bags the dense entry count is $`O(M)2^{O(k+1)}`$. This upper bound concerns the indicator. No such upper bound is needed for arbitrary reweightings.

## Matching the costs

Use the [bounded degree existence argument](../bit-width/width.md#how-large-can-the-gap-be) with a path and twenty permutations. For every sufficiently large $n$ one obtains a connected $H$ with maximum degree at most 42 and $`k+1\ge n/4`$. Thus $`n-1\le e\le21n`$. A second graph on the same $n$ vertices starts with the path and adds edges of distance at most 42 until it has the very same $e$. There are $42n-903$ available pairs at those distances for $n\ge43$. Bags of 43 consecutive indices suffice, and its degree is at most 84.

With $`q=\Theta(n)`$ in the allowed progression, both prints have $`M=\Theta(n)`$. Their read vectors and numbers of truth bits agree. Even the numbers of genuine labels of each colour, all component lengths and the abstract adjacency agree. The wide case forces $`W\ge 2^{n/12}`$. The second has $`W=O(1)`$ for the indicator. In terms of explicit bit length $B$ the lower bound is $`2^{\Omega(B/\log B)}`$. There is no randomness in a fixed print, no approximation and no restriction of the tensor to positive weights.

The permutation part also works on a three-bit core $`(c,t,u)`$ with $`F=(0,1,u)`$ and $`G=(0,0,u)`$. Pin $u=1$, $c=0$ and choose phase $t=0$ or $t=1$ to obtain the two supports. The full graph is then a matching plus isolated vertices. It has $`2^{n+1}`$ mutual edges and $`2^{n+2}-1`$ admissible labels, all blue. With $M=d+3$ bits all rows have arity at most one, every input has at most two uses jointly, and the print costs $2M-4$ names and $4M-4$ truth bits. This locates the width obstruction even at length one. It requires keeping both families of labelled words on one layout. The promise output on both constructions is constant.
