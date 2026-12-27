# How rare is a host that admits a large source?

Keep the [full model](subspace.md). Let $H$ be uniform on labeled simple cubic graphs on $`v=2N/3`$ vertices, with $v$ even and sufficiently large. One may impose any combination of the following two conditions.

* Girth at least $g$ or exactly $g$, where $`3\le g`$ and $`144\cdot2^g+2\le v`$.
* Edge expansion at least $`10^{-5}`$.

Write $Z$ for the largest $`n\log_2 M`$ represented on $H$ by any allowed reduction, with any $`M\ge3`$, any expanding cubic source with $n$ edges and expansion at least $`\rho\gt0`$, any public charges and any fixed vertex decoder. Take $Z$ to be zero if the set is empty. The [triple bound](alphabet.md#a-count-of-active-triples) makes this maximum finite.

**Candidate upper tail.** There exist positive constants depending only on $`\rho`$ such that

```math
T\ge C_\rho N/\log_2 N
\quad\Longrightarrow\quad
\Pr[Z\ge T]\le 2^{-c_\rho T\log_2 N}. \qquad (1)
```

Thus the exception probability at the [typical size threshold](hosts.md) improves to $`2^{-\Omega(N)}`$, uniformly including small girths. No union bound over sources, alphabets or maps is needed.

**Matching lower tail at fixed alphabet.** Fix $`M\ge3`$. There are constants $`a_\rho,b_M\gt0`$ such that for **any specified** expanding source as above whose edge count satisfies

```math
a_\rho N/\log_2 N\ \le n\le\ b_M N/g, \qquad (2)
```

the probability it admits a reduction to $H$ is

```math
2^{-\Theta_{\rho,M}(n\log_2 N)}. \qquad (3)
```

Use $`g=3`$ in (2) if no girth is prescribed. The same order holds for the probability of a literal reduction. The lower estimate even works for any prescribed odd charges on both graphs. Equation (3) concerns the probability of existence of the separate maps, irrespective of any complexity bound proved for the source. It asserts nothing when (2) is empty.

## Short cycles without a disjointness loss

In the unconditioned pairing model, give each vertex three distinguishable stubs, with a fixed order. Let $`t_L`$ be the fewest edges hitting every cycle shorter than $L$, including loops and pairs of parallel edges. For $`1\le t\le N`$ we have

```math
\Pr[t_L\ge t]\le
3^{2N}2^{Lt}\frac{(2(N-t)-1)!!}{(2N-1)!!}
\le 2^{6N-(\log_2 N-L)t}. \qquad (4)
```

Use the convention $`(-1)!!=1`$. On the event in question delete $t$ edges one at a time, always choosing an edge of a current short cycle. This remains possible since fewer deletions cannot hit all the original short cycles. For each deletion distinguish one of its two stubs as the start and the other as the end. In the graph **just after this deletion** the rest of its cycle gives a path of length $`j\le L-2`$ from the start vertex to the end vertex.

Record the following data.

1. Each stub is a start, an end or retained. Record the pairing of the retained stubs.
2. At each start record a binary word of length $`j+1`$. Starting there, the first $j$ bits choose the next outgoing stub of the path. At the initial vertex there are two choices besides the starting stub itself. At later vertices exclude the incoming stub. The last bit chooses the end stub among the two alternatives at the last vertex. For a loop this bit alone suffices.

There are fewer than $`2^L`$ possible words per start. **No deletion order is recorded.** At any time try reading a word by following known pairs. Stop that read if a required pair has yet to be recovered. A word whose path can be read in full recovers its original pair, since traversing any known part uses exactly the original pairing. At least one unread word is readable. Take the last deleted edge among the still missing pairs. Its path uses only retained or later deleted edges, all now known. Thus reading any available word and restoring its pair always succeeds on a valid record. This proves injectivity. Dividing the number of descriptions by all pairings gives the first inequality. The reciprocal double-factorial ratio is at least $`N!/(N-t)!\ge(N/\mathrm e)^t`$ by the geometric mean of the largest $t$ factors, proving the second.

This argument allows the short cycles to overlap arbitrarily. A union bound for many disjoint short cycles as in [the first estimate](hosts.md#two-exceptional-events) could lose a factor of their length in the exponent.

## Combining the exceptions

Take $`L=\lfloor(\log_2 N)/2\rfloor`$. The [full row bound](alphabet.md) and [the equality of the two graph parameters](packing.md) give

```math
Z\le A_\rho(N/L+R(H)+t_L)
```

for all simple outcomes. By (4) and [the uniform bound for all bipartite minors](minor.md), in the pairing model

```math
\Pr[\max(R(H),t_L)\ge t]\le
2^{9N-t(\log_2 N)/2}.
```

Here $R$ on an arbitrary pairing still permits all multigraph minors. Every allowed conditioning event, including simplicity, has probability at least $`2^{-6N}`$ in the pairing model by the [small-girth](hosts.md#ordinary-graphs-and-smaller-prescribed-girth) and [large-girth](hosts.md#larger-prescribed-girth) counts. The resulting law is uniform on the claimed graphs since simple outcomes have equal pairing multiplicity. For $`T\ge C_\rho N/\log_2 N`$ the threshold $`Z\ge T`$ requires $`\max(R(H),t_L)\ge T/(4A_\rho)`$, with sufficiently large $`C_\rho`$. Taking ceilings and increasing this constant to absorb $`15N`$ in the exponent proves (1). Thresholds above $N$ for either graph parameter are impossible.

## Counting completions of one prescribed router

Choose $`a_\rho`$ large enough to apply (1) to $`T=n\log_2 M`$ in (2). This proves the upper bound in (3). For the lower bound take the [cubic tuple router at bc2b95e71](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#a-cubic-router-for-any-source) on $`s=O_M(n)`$ vertices. Make $`b_M`$ sufficiently small in (2) so that replacing each router edge by a path of length $g$ uses at most $`v/2`$ vertices in total. Also take $`b_M\le a_\rho/2`$ so $`g\le(\log_2 N)/2`$ in this range. Lengthen one of those paths to use **exactly** $v$ vertices overall. Insert the permanent chord between two internal vertices at distance $`g-1`$ along the long path, both at least four steps from either end. This is possible for large $N$ by the spare vertices.

Exactly as in [the port construction](expansion.md#preparing-the-graph), the resulting base $B$ is connected, of girth $g$, and has $`Q=v-s-2`$ degree-two vertices, called ports. In particular $Q$ is even. All degree-three vertices have distinct private adjacent ports, $`Q\ge v/2`$ and $`Q\ge144\cdot2^g`$ for sufficiently large $N$ since $`2^g\le\sqrt N`$. Give a uniform perfect matching to the $Q$ ports. We count matchings giving simplicity, girth at least $g$ and expansion at least $`10^{-5}`$.

Any new cycle of length $`2\le j\lt g`$ has a matching edge. Root and orient it with such an edge last. For each starting vertex there are at most $`3\cdot2^{j-1}`$ nonbacktracking walks specified by ordinal choices of stubs in the completed graph. Expose a partner only when needed. For a simple cycle with last step the matching edge, the port at the starting vertex and the port needed for that step are both unexposed before it. The probability of closing at that step is at most $`1/(Q-2j+1)`$. This also counts parallel pairs and the matching cannot contain loops. Hence the expected number of short cycles is $`O(2^g)`$, since $`v/Q\le2`$.

With probability at least one half there are at most $`D=O(2^g)`$ such cycles. Remove one by switching a matching edge on it with a matching edge on no short cycle and outside the two balls of radius $`g-1`$ about the first edge's endpoints. Such a partner exists since $`gD+O(2^g)=o(N)`$. As in [the short cycle repairs](hosts.md#ordinary-graphs-and-smaller-prescribed-girth), a crossed reconnection makes no new short cycle. A cycle using both inserted edges would need either a crossed short path or a short alternative to the clean deleted edge. The base is unchanged. At most $D$ switches suffice, with at most $`(D+1)v^{4D}`$ possible inverse histories. Thus at least a $`2^{-o(N)}`$ fraction of port matchings give simplicity and girth exactly $g$. Conditional on this, at least half give the required expansion by [the boundary estimate](expansion.md#excluding-small-boundaries). This use of the estimate only needs the base hypotheses checked above.

Give the base vertices all $`v!`$ possible labelings. A fixed labeled final graph admits at most $`v3^{v-1}`$ such descriptions. Choose the image of a root, and then each image along a fixed spanning tree of $B$ in at most three ways. The embedding of the base determines the entire additional matching. Thus at least

```math
\frac{v!\,(Q-1)!!}{v3^{v-1}}\,2^{-o(N)}
```

different labeled graphs qualify. Every one supports the reduction by repeating selectors and slots along paths, using zeros on the chord and matching, and adjusting odd charges by fixed flips along paths. This preserves every defective vertex of the original image and introduces none at the new vertices.

The total number of labeled simple cubic graphs, even before conditioning, is at most $`(3v-1)!!\le(3v)^{3v/2}`$. Use $`v!\ge(v/\mathrm e)^v`$ and $`(Q-1)!!\ge(Q/2)!\ge(Q/(2\mathrm e))^{Q/2}`$. Hence the log probability in base two is at least

```math
(v+Q/2-3v/2)\log_2 v-O(N)
=-\frac{s+2}{2}\log_2 v-O(N).
```

Since $`s=O_M(n)`$ and $`N=O_\rho(n\log N)`$, this proves the lower bound in (3). One can also read the count with $`s=O(nM^3)`$ for growing $M$ whenever the base fits. It does not match (1) uniformly for such alphabets.

## Recovery and finite check

[Recovery.lean](Recovery.lean) checks that two pairings with the same record must be identical. Use the stubs for $S$, and order the two alternatives at a stub by a fixed binary choice `turn`. Split each stored word into its traversal bits and last bit. The proof of `path` compares the two walks assuming agreement only at the stubs read by the first walk. For `unique` give retained stubs rank zero and both stubs of the edge deleted at step $i$ rank $`t+1-i`$. Every lookup for its word is at a smaller rank, since the alternate path was present just after that deletion. **Only the first pairing needs to furnish this order.** The involution property recovers the partners at the end stubs. In `count` one can take $F$ to consist of the pairings admitting $t$ deletions and $C$ to be all records, with arbitrary padding on unused fields determined by the record. The conclusion bounds the first cardinality by the second without storing ranks. The construction from short cycles and the explicit number of descriptions in (4) remain hand steps.

The three printed theorems use only `propext`, `Classical.choice` and `Quot.sound` or a subset, using the [formal replay](formal.md#replay) with `Recovery` in the file list.

[paths.py](paths.py) enumerates all 10,395 pairings of twelve labeled stubs. For $`L=3,4,5`$ it deletes successive pivots using a shortest alternate path and checks recovery after every deletion, trying unread starts in both increasing and decreasing order. It makes 167,832 reconstruction checks. There are 24,138 reads blocked by a missing edge before another read succeeds. This tests the dependency issue. Counting, asymptotic conditioning, expansion and the router construction remain hand arguments.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/paths.py
```
