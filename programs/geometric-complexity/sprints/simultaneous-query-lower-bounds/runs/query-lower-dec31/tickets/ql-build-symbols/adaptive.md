# Allowing the grouping to change on every word

The [window control](windows.md) can be strengthened. This tests a natural attempt to improve [joint (2)](joint.md#a-bound-for-any-regrouping) by splitting supports before merging. The direction family and $`u=2^{20a}`$, $`m=2^{11a}`$ are unchanged. Use **four** dimensions for the windows in this version.

Allow any finite set of events $`S_i`$ of positive probability under the chosen law $p$. Each event records a fixed list of slots and their letters. On every word in the support, the events containing it must partition the slots by their lists, with the correct letters. Thus the partition itself may depend arbitrarily on the word. Charge each event the dimension $`d_i`$ of the span of the corresponding response functions restricted to it, or an upper bound. In particular an original cell can be cut into arbitrarily many pieces, each grouped with a different set of other pieces.

For the example below, for **all** nonvanishing multipliers, all laws $p$, all such partitions and all feasible overlap charges, the right side of joint (2) is at least $`mu/2`$. As before, this is a limit on using that estimate. It leaves open changing the span by arbitrary linear operations, decomposing functions in ways that do not record these lists, or exploiting vanishing multipliers.

## The stronger array property

Use a four-dimensional torus with side $`D=u^{1/4}`$. Each address gives the bits in the box of side $`r=\lfloor(\log_2 u)^{1/4}\rfloor`$ starting at its site, in all four coordinates with wraparound. Each nearest-neighbor edge has $`l=r^3(r-1)`$ shared bits, with $`l/\log_2 u\to1`$. There are $`4u`$ undirected edges. Choose independent uniform arrays at all $`2^m`$ words. The two properties of [the first array argument](windows.md#window-data-and-the-subset-count) hold again with probability tending to one. Indeed the bit pattern bound is unchanged. Each box meets at most $`16r^4`$ boxes, so the subset-count proof uses $`\lfloor u/(32r^4)\rfloor`$ disjoint boxes and $`2^{r^4}`$ possible letters. The same estimates apply.

We may in addition ensure the following uniform guarantee. Specify at each edge a list of at most $`u^{3/4}`$ shared patterns. At most $`2^{m/2}`$ words can realize a listed pattern on more than $`u^{4/5}`$ edges. This holds for **every** simultaneous choice of the lists.

Indeed for fixed lists a single random array has hit probability at most $`u^{-1/4+o(1)}`$ at any given edge. An edge's shared box meets at most $`64r^4`$ such boxes by counting the four possible axes and intersecting starting boxes. More than $`u^{4/5}`$ hits would include $`t=\lfloor u^{4/5}/(64r^4)\rfloor`$ with disjoint boxes. A union bound on these independent witnesses gives probability at most

```math
 \binom{4u}{t}(u^{-1/4+o(1)})^t
 \le \big((4eu/t) u^{-1/4+o(1)}\big)^t
 \le\exp(-c u^{4/5})
```

for a fixed positive $c$ and all large $u$. A second union bound chooses $`\lceil2^{m/2}\rceil`$ independent words violating the guarantee, at cost at most $`(2^m\exp(-c u^{4/5}))^{\lceil2^{m/2}\rceil}`$. There are at most $`2^{4u^2}`$ list systems, since the universe of shared patterns per edge has size at most $u$. The resulting product tends to zero. Fix a successful array collection. Again the properties are invariant under permuting words, so [the permutation argument](windows.md#the-assignment-of-tuples-to-words-matters) still supplies full binary frequency span and impossibility of recovery for most permutations, even allowing zero multipliers in that separate impossibility claim.

## Cost for arbitrary refinements

Use the notation $`H,s,B,C`$ of the joint estimate. Write $`T_i`$ for the set of first-family sites recorded by event $i$ and $`t_i=|T_i|`$. As before, $`d_i\ge t_i`$ by evaluating the independent directions at one word. Now $`\sum_i p_i t_i=u`$ by the per-word partition. In particular $`s\ge u`$. Suppose toward a contradiction that $`8B+4uH+64(s/u) C\lt mu/2`$. Thus $`H\lt m/8`$ and $`B\lt mu/16`$.

Any event with $`t_i\ge m/4`$ fixes at least $`\lfloor m/4\rfloor`$ starting bits. By the bit pattern bound it has mass at most $`2^{1-\lfloor m/4\rfloor}`$ on uniform words. Relative entropy from uniform for any law supported on this event is therefore at least $`(\lfloor m/4\rfloor-1)\log 2`$. It follows from the definition of $B$ that

```math
 \sum_{i:t_i\ge m/4} p_i t_i\le
 \frac{mu}{16(1+(\lfloor m/4\rfloor-1)\log 2)}\lt 0.37u
```

for large $u$. In expectation at least $`0.63u`$ sites are thus in small groups.

At each edge list those values of its shared bits of probability greater than $`u^{-3/4}`$ under $p$. These lists obey the size limit. The exceptional words with more than $`u^{4/5}`$ listed edges have uniform probability at most $`2^{-m/2}`$. Their probability under $p$ is at most $`(H+\log 2)/((m/2)\log 2)\lt0.37`$ at large sizes. This is the two-event relative entropy bound, using binary entropy at most $`\log 2`$. The expected number of sites in small groups on nonexceptional words, counting zero elsewhere, is therefore at least $`0.26u`$.

Every nonempty set of $`t\lt m/4`$ torus sites has at least $`t^{3/4}`$ outgoing edges for large $u$. To see this, take a uniform point of that set. The sum of the four entropies obtained by dropping one coordinate at a time is at least three times the original entropy by the chain rule. Each coordinate occurs three times with at most the same conditioning. Hence some deletion leaves at least $`t^{3/4}`$ distinct projections. Among the parallel lines they index at most $`t/D=o(t^{3/4})`$ are full, uniformly since $`m=o(u)`$. Each nonfull line contributes at least two boundary edges.

Sum these bounds over small groups at each word, counting crossing edges at most twice and using $`t^{3/4}\ge t/m^{1/4}`$. After averaging over nonexceptional words and subtracting at most $`u^{4/5}`$ listed edges, the expected number of crossing edges with **unlisted** values is at least

```math
      0.13 u/m^{1/4}-u^{4/5}=\Omega(u^{69/80}).
```

For a fixed edge and unlisted pattern, consider events recording its first endpoint but not the second, and conversely for the other side, restricting both lists of events to this pattern. Within a side the events are disjoint because they record the same slot. Their total mass on either side is at most $`u^{-3/4}`$. Summing the pair inequalities over opposite sides bounds the probability of a crossing at that pattern by $`u^{-3/4}`$ times the sum of the charges on both sides. Each event records its own definite pattern for every incident edge and so enters at most $`8t_i`$ times over all patterns and edges. Thus

```math
 8u^{-3/4}C\ge\Omega(u^{69/80}),\qquad
 C=\Omega(u^{129/80})=\omega(mu).
```

This contradicts the assumed cost. The argument uses a common law and allows all choices of the charged partition after that law is known.
