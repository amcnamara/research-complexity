# Which label partitions fit the printed read budget?

This gives the resource test behind [the permutation example](labels.md). It applies to unary padding on the [four-exception rows](physical.md) and to unary proposals in their own right. In particular one can separate the obstruction to assigning enough physical names from the obstruction to a small tensor on the labelled bits.

## Labels and their free blocks

For unary proposals set $`O=\mathrm{Fix}(GF)`$ and $`I=\mathrm{Fix}(FG)`$, now denoting the two sets by their indicators' names. Assume both sets nonempty. A valid source suffices. Each coordinate equation is a pin, an equality or a complementary equality. Propagate the pins and take connected components of the rest. Within each unpinned component the bits are one freely chosen bit up to prescribed complements. Indeed the signs along any two paths agree by consistency, and flipping a whole component preserves all the equations. This is the free-block description used in [the conjugacy comparison](../bit-conjugacy/comparison.md) at `056a5f8f2de073760d56d0f90ef81303dc610d91`. Here we keep the original labelled coordinates.

Write $`P_i`$ for the free blocks of $O$, $`Q_i`$ for those of $I$. Each family consists of disjoint nonempty sets, but the two unions can differ. The map $F$ sends $O$ bijectively to $I$ with inverse $G$. Both sets thus have the same number $b$ of free blocks. A varying output in $`Q_i`$ must use an input in a free block of $O$. All outputs in $`Q_i`$ must use the same such block, since different block bits can vary independently. Different target blocks must use different source blocks by surjectivity. Number the two sides according to this pairing. The inverse reads the pairs in reverse, since the composition restores every free bit.

## Exact feasibility for paired copies

Prescribe both block lists and their pairing on the same $d$ data coordinates. Let $`r_j`$ be the individual joint name limits, for instance two at every new bit when the original four third reads have already been spent. Necessary for unary proposals, and sufficient to realize these free partitions with ordinary copies and zero pins, is the following test for every pair of index sets $S,T$.

```math
 \sum_{i\in S}|Q_i|+\sum_{i\in T}|P_i|\ \le\ \sum_{j\in(\bigcup_{i\in S}P_i)\cup(\bigcup_{i\in T}Q_i)} r_j .
```

The statement fixes the pairing. It makes no sufficiency assertion for additional prescribed signs or nonzero pins.

There are $`|Q_i|`$ forward outputs requiring a name from $`P_i`$ and $`|P_i|`$ backward outputs requiring a name from $`Q_i`$. This proves necessity, even if other rows name unused arguments. Conversely make $`r_j`$ distinct slots for name $j$. Every subset of demands can be enlarged to include all demands of each type it touches with unchanged eligible slots. The displayed inequalities therefore give the matching condition for every subset. To see sufficiency by induction, if a nonempty proper subset is tight, match it first and discard its slots. The union inequality with that subset gives the condition for the rest. If none is tight, removing one demand and one of its slots preserves all the remaining inequalities. The empty and single demand cases are immediate.

There is one further issue. Independent choices of slots might create several free bits within one prescribed pair. Treat $`P_i`$ in the tail word and $`Q_i`$ in the head word as disjoint vertices even for the same physical coordinate. Draw one arrow from each defining output to the chosen input on the opposite side. Each weak component has exactly one directed cycle, since every vertex has a unique successor and following an arrow preserves the eventual cycle. Each cycle meets both sides. When there are two components, choose one arrow from a tail vertex on each cycle and exchange their targets. The arrows still have legal types, and the number of uses of every input is unchanged. Removing a cycle arrow leaves its component connected, so the exchange joins the two components. Repetition realizes one component per pair. [Exchange.lean](Exchange.lean) checks that the new equality constraints impose precisely the old constraints plus agreement of the selected bits, given the remaining paths around the cycles. It also checks the two name counts.

Set the other outputs to zero. A mutual pair of words is exactly a joint solution of these arrow equalities and pins. Its two projections have precisely the requested free blocks, since every component meets both words and has a single independent bit. There are $`2^b`$ mutual edges, with both zero words paired. The padding has $2d$ rows, $`\sum_i(|P_i|+|Q_i|)`$ names and $2d$ plus that many truth bits, besides arity and wiring. Attached to the four-exception core at two reads per added input it preserves the zero-padding source path, terminal failure and blue promise. No claim about the additional components being single edges is needed for this generalization.

**Small obstruction.** Take $`P_1=Q_2=\{1\}`$, $`P_2=Q_1=\{2,3\}`$ and three limits of two. Each individual demand type fits. Yet $`S=\{1\},T=\{2\}`$ requires four uses of coordinate one. Pairing equal sets instead is feasible by cycles of copies. In [the transpose example](labels.md) corresponding row and column sizes agree. Giving every cell one use in each direction witnesses all inequalities at once.

## Exact width up to constants in the logarithm

Build a bipartite graph $D$ with one vertex per free block on each side. Join blocks that share a physical coordinate, irrespective of the pairing above. Let $`k=\max(0,\mathrm{tw}(D))`$. Consider two settings on the original bit labels.

1. For the unary padding on the four-exception core, assume both zero words are paired. Let $W$ be the minimum single-tree width of the indicator of the actual endpoint labels, with or without source deletion.
2. For unary proposals alone, assume a valid source. Take $W$ for the same indicator on the unary words.

In either setting

```math
 1+\log_2 W=\Theta(k+1).
```

The lower bound holds even if all nonzero weights on that support are changed arbitrarily over a field. The upper bound is for the indicator. As in [the width argument](../bit-width/width.md) at `765b3e12a8ce6266c588da40b6cbd50809ba5f18`, the tree has maximum degree three and one leaf per physical bit.

**Recovering the two partitions.** In the first setting use the two core pins of [labels.md](labels.md). For every tree cut splitting $h$ free blocks of one chosen side, its slice has rank at least $`2^h`$. Fix all unsplit blocks. On each side of the cut choose the root bits of the split blocks independently, respecting all offsets. The resulting square matrix is diagonal with nonzero diagonal.

For the second setting the two supports can intersect and there may be no phase bit. Still $`O\setminus I`$ contains zero, and $`I\setminus O`$ is nonempty by equal size. Pick a word in the desired difference. It violates at least one coordinate equation of the opposite test. Pin just the coordinates of that equation to their values in the word, at most two physical bits. The whole slice now fails the opposite test. The retained test loses at most two free blocks, and its remaining choices are independent. On deleting the source at most one diagonal entry is lost. Thus on either side of any cut splitting $h$ blocks of that partition,

```math
 W\ge 2^{\max(0,h-2)}-1,\qquad h\le 2+\log_2(W+1).
```

This also covers a slice that becomes empty on deleting zero. Every free block spans a minimal subtree. At a leaf there are at most two such subtrees, including singleton blocks. Each internal occurrence uses at least two incident tree edges. Counting both partitions, the bags of subtrees meeting each node have size at most $`3(2+\log_2(W+1))`$. A shared coordinate witnesses the required intersection at its leaf. This proves the lower bound.

**Common upper layout.** Take a tree decomposition of $D$ with bag size at most $k+1$. Attach each bit at one bag containing its incident free blocks. Two blocks on the same bit are adjacent, and a bit fixed on both sides can go anywhere. Repeat bags and subdivide high branching to accommodate all bit leaves at degree at most three. Empty branches and degree-two vertices can be contracted. Transmit on each internal bond the free bits in the bag intersection, using only the blocks of the chosen partition for a single test. Check pins and signed offsets at the attachments. Every satisfying word contributes once, because every block is seen at a physical bit and connectedness enforces agreement. This represents $O$ and $I$ on the same layout. For their product use both block families with the same physical bits at the leaves. At most $k+1$ block bits are sent per internal bond. The core tests, when present, depend only on colour and four designated bits and cost a constant factor. Sum the two tests and subtract twice their product, then subtract a single product of pins for source deletion if required. On any field this gives the indicator with width $`O(2^{k+1})`$. With $s$ supplied bags and $M$ total bits it costs $`O((s+M)2^{3(k+1)})`$ dense entries up to an absolute factor, plus the layout. A single empty bag suffices for an empty graph.

The criterion concerns exact labelled width. For example the individual capacities may all be two while $k$ is linear, or while $k$ is bounded. The source path length is unchanged in both applications to zero-preserving padding. No choice of a label or calculation of the promise colour is required by these representation statements.
