# Separating the possible gains at a drop

**Candidate · circuit.** Index the $k$ physical NOT inputs in a fixed topological order, starting at zero. Let $E$ be the set of forbidden forward pairs. A legal list consists of distinct binary words in lexicographic order. For every pair $`x\lt y`$ in it and every $j$ with $`x_j=1`$ and $`y_j=0`$, at least one $`i\lt j`$ has $`x_i=0`$, $`y_i=1`$ and $`(i,j)\notin E`$. Call such a $0$ to $1$ change a gain. In particular a gain must precede every drop. The order requires the first change to be a gain.

Write $N$ for the largest list size, $`\lambda=k-\log_2 N`$, and $`e_I`$ for the number of pairs of $E$ wholly inside a consecutive position interval $I$. For **every** order with at most two forbidden predecessors and at most two forbidden successors at each position,

```math
 F=\max_{\mathcal I\text{ disjoint}}\sum_{I\in\mathcal I}\log_2(1+e_I),
 \qquad F/30\le\lambda\le96F.                                      \qquad (1)
```

The empty graph has zero loss. There is no error term for small $F$. A position may be both a source and a receiver. The construction is independent of any host, hard product or circuit premises.

## Why separate edge tests fail

On three positions forbid both arcs to the last. The two rows $001,110$ pass the ordinary list test with either single forbidden arc, yet the drop is illegal for their union. In a single long interval take $r$ sources followed by $r$ receivers, each omitting the cyclically consecutive pair of sources indexed by its own index and the next, for $`r\ge3`$. The same example extends with zeros. Every interval with an internal arc crosses the central cut, hence $`F=\log_2(1+2r)`$. Three colors on the cycle suffice for the construction below, two for even $r$.

Even the **tuple of the two original matching colors** can fail on one long interval. Use six sources followed by six receivers. Match source $i$ to $6+i$ in one layer and to $`6+\pi(i)`$ in the other, where $`\pi=(1,0,5,4,3,2)`$ in list notation. The original matching construction puts the last four starts in the same group in each layer. The supports $`\{3,4,8\}`$ and $`\{2,5\}`$ have equal parity and rank sum $2+3=1+4$ in both. Yet the only gains before the drop at $8$ are precisely its two forbidden predecessors. The earlier drops at $3,4$ are allowed in both layers.

There is also a failure with nested intervals. Use the [zero-based collision test](../l3-prescribed-loss/packing.md#collision-test) at `25a2a9f5b6e61e4f24f98fce80187b95a4efbbb6`. Start with the twelve arcs $(i,20+i)$ for $`0\le i\lt12`$ around $(12,13),(14,17),(15,18),(16,19)$. **Add** $(15,30)$. The outer and inner groups with budget intervals $[4,8)$ and $[4,5)$ have starts $10,11$ and $14,15$. Take supports

```math
                        X=\{11,14,30\},\qquad Y=\{10,15\}.
```

On the original matching the two group counts are unchanged and the changes of rank sums are $-1$ and $+1$ with the same multiplier. The original matching color is equal. At $30$ the only gains are $10$ and $15$. The new pair by itself also permits this comparison under the ordinary list test. The union forbids it. In fact even testing the **strong** matching exclusion on each edge layer separately, allowing the other layer's positions as gains, is insufficient for the three-position example. The first failed inference is that some allowed gain for each edge layer gives a common allowed gain.

## Four simultaneous checks

Use the following stronger feature of the [matching construction](../l3-prescribed-loss/packing.md#one-sum-and-one-parity-per-group), proved in [`legalShade`](../l3-prescribed-loss/Capacity.lean) and [the integer budget construction](../l3-prescribed-loss/Pack.lean) at `b22fa6a6993fef673f17360684cd4ac3f332fa49`. For a matching $M$, it colors the whole cube with at most $`2^{24F(M)}`$ values. In a common color, two words agreeing before $i$ cannot have $i$ as their **only** gain strictly before its mate $d(i)$. No drop at $d(i)$ is needed. Indeed the parities force a later loss in the first gain's group and the shared sum strictly decreases below its budget boundary. This proof uses no bit of the mate. A large list satisfying only the usual drop condition would not give this implication.

For each source $i$ let $d(i)$ be its **earliest** forbidden receiver. Color the sources in reverse order. Avoid the colors of

1. every later source sharing a forbidden receiver with $i$,
2. $d(i)$ itself if it is a source.

The first set has at most two members, one per outgoing omission. The second costs at most one more color. Thus four colors suffice. For a color class $A$ the pairs $(i,d(i))$ for $`i\in A`$ are a matching $`M_A`$. Endpoints are distinct by rule 1, and none is in $A$ by rule 2. Also every receiver, including a receiver different from $d(i)$, omits at most one member of $A$.

For each word $x$ keep only the bits in $A$, setting the rest to zero, and apply the matching coloring for $`M_A`$. Use the **tuple** of these values on the same word. Its range has size at most

```math
                \prod_A 2^{24F(M_A)}\le 2^{96F},                   \qquad (2)
```

since every internal count for each matching is at most the original internal count. This counts all possible labels before taking any fiber. Alternatively, refine any current list by the most populous label at the next step. Each refinement retains the required fraction even after all previous restrictions.

Suppose a drop at $j$ violates legality within a final fiber. Let $i$ be the first change. It is a gain, so $`i\lt j`$ and $`(i,j)\in E`$. In $i$'s class $A$ all other gains strictly before $j$ disappear after masking, since every such gain is forbidden at $j$. The masked words agree before $i$, still gain at $i$, and have no other gain before $`d(i)\le j`$. This contradicts the stronger property. In particular when $`d(i)\lt j`$ it is immaterial whether $d(i)$ changed at all. The largest fiber proves the upper bound on loss. All coordinates outside the sources stay free.

## The necessary cost

For each interval of an optimal packing take a greedy maximal matching among its internal arcs. The undirected degree is at most four. Each selected edge removes at most seven edges including itself, so its matching size $`r_I`$ satisfies $`e_I\le7r_I`$. For integers $`r_I\ge0`$,

```math
                     1+e_I\le 1+7r_I\le(1+r_I)^3 .
```

Unite these matchings over the disjoint intervals into a single matching $M$. Removing prohibitions preserves every legal list. Thus the [matching theorem](../l3-prescribed-loss/integer.md) gives $`\lambda\ge F(M)/10\ge F/30`$. This also holds for any list that separately avoids the sole-gain comparisons of the selected matching, a weaker requirement than joint legality. This distinction matters on a restricted chain. The two bounds establish (1).
