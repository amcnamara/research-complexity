# A sufficient area bound for entire smaller seeds

With the same fixed host and all its original slots, there is an absolute $`c\gt0`$ such that, for $b$ sufficiently large,

```math
t b\log_2 b\le c h\qquad\Longrightarrow\qquad
F_h\big|_{\rm pins}=\bigwedge_{i=1}^t F_b(x_i)
\ \text{for some one-to-one placement of the free slots}.
\qquad (14)
```

Here $t$ is a positive integer and each $`x_i`$ runs independently over all $`3b`$ bits. We may also include the two optional unused positions per smaller seed. Equality means a restriction of functions with every free slot accounted for. The entire construction can be fixed before the inputs or a circuit are chosen.

The proof uses two different arguments depending on the scale. In the range where [the lower bound](lower.md) matches (14) the small-grid argument alone suffices.

## Small grids

Use an intermediate torus $`G_s`$ with $`s=\lfloor R/K\rfloor`$ as in [the transfer lemma](transfer.md). First assume $`r=\lfloor\sqrt{b/C}\rfloor\le s^{1/10}`$. Each smaller graph has $C$ paired labels at each point of $`G_r`$ and $`b-Cr^2`$ isolated padding pairs. Distribute the latter over the points, giving at most $`4C`$ paired labels per point since $`b\lt C(r+1)^2`$. A valid edge either stays at its point or follows a word of seventeen unit moves because the smaller graph itself is the prescribed split blueprint. This also covers reversed words, and internal edges of the split stay at a point.

Use one [selected square](towers.md) per copy and put its paired labels at their point representatives from (13). Replace each letter of each edge word by its supplied walk. The number of original logical edges requesting any one directed move in a given copy is bounded by $`12C\cdot17\cdot 8^{17}`$. For a fixed word and position, its prefix is a permutation of the logical points, and each source point has at most $`12C`$ outgoing edges. Stays cost only bounded traffic at the chosen points. Hence the bound on visits in (11) gives an absolute bound $`J_0`$ on labels and interior visits per intermediate point, including duplicate uses of the same route. The number of available copies is at least a fixed multiple of $`s^2/(b\log b)`$ since $`b=\Theta(r^2)`$.

## Larger grids and the precise use of minor universality

For $`r\gt s^{1/10}`$ we have $`\log s=O(\log b)`$. The simple undirected graph underlying $`G_s`$ has absolute vertex expansion through half its order. Indeed the [spectral estimate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L363-L375) bounds the outgoing stochastic mass of any set of size at most $`s^2/2`$ below by its size divided by 48. Each outside vertex receives mass at most one. Removing loops or duplicate edges does not change the outside neighborhood.

Use [Krivelevich, Corollary 8.3](https://arxiv.org/pdf/1812.11562v2#page=19), which gives every graph with number of vertices plus edges at most $`c' s^2/\log s`$ as a minor, for a constant $`c'\gt0`$ determined by that expansion. Apply it to the undirected graph on all $`tb`$ paired labels, dropping loops and merging parallel adjacencies. There are at most $`3tb`$ edges. Thus $`tb\le c''s^2/\log b`$ suffices for small enough $`c''`$. At a branch set choose a single representative and connect it inside the set to the endpoint of each incident model edge by a simple path. Use the paths in the desired directions, including opposite uses of one adjacency, and a stay for a loop. Each branch set handles at most six directed incidences by the two shore degrees. The representatives and visits per point are bounded by an absolute $`J_1`$. The disjointness of branch sets is essential here.

This minor theorem alone would pay $`\log s`$ per vertex, of order $`\log h`$. When $`\log b=o(\log h)`$ it does not give (14). Its sharpness for **all** small graphs does not prove an obstruction for these particular graphs either.

## Resolving the constants

The two traffic bounds above do not depend on $K$. Choose $`J\ge\max(J_0,J_1)`$ first and the constant $K$ of the transfer lemma second. Then $`s^2=\Theta(h)`$ for all sufficiently large $h$ with constants now fixed. Taking $c$ sufficiently small supplies the intermediate placements in either case and the transfer lemma gives all the required pins. This uses the original graph even when $R$ is prime.

Combining (7) and (14), when $`(\log b)^2=O(\log h)`$ and $`b\to\infty`$ the maximum number of independent copies under arbitrary slot pins is

```math
\Theta\big(h/(b\log b)\big).
\qquad (15)
```

The implicit upper constant can depend on the bound in the scale hypothesis. This matches the space charged by the construction up to constants, including at logarithmic smaller sides.
