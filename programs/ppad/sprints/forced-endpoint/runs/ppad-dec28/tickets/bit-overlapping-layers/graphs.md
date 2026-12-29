# Graphs supplying the forest condition

The [obstruction](obstruction.md) needs a connected bipartite graph on two shores of size $n$, minimum degree two, maximum degree three and at least $`5n/2`$ edges. Every edge set of size at most $`aB_0`$ must have a forest retaining at least a $`1-\epsilon`$ fraction, where $`\epsilon=1/(64ab)`$. Here are two ways to supply it. Both start with one alternating cycle through all $`2n`$ vertices and keep exactly $`\lceil n/2\rceil`$ additional disjoint chords between the shores.

## Polynomial-time generation, independently of the two locality bounds

Put $`g=\lfloor(\log_2 n)/2\rfloor`$. Greedily choose unused left vertices in order. At each, add a chord to the first unused right vertex at current graph distance at least $`g-1`$. For large $n$ this is possible since a radius-$g$ ball has at most $`3\cdot2^g`$ vertices and at least half the opposite shore is still available before each addition. Each new cycle has length at least $g$. This gives girth at least $g$ deterministically, with $`O(n^2)`$ indexed word operations by breadth-first searches. Start at any sufficiently large $n$.

Take $`B_0=\lfloor n^{\epsilon/8}/a\rfloor`$. If the forest condition fails, some connected component with $e$ edges and $v$ vertices has $`e-v+1\gt\epsilon e`$. Delete degree-one vertices repeatedly, preserving the excess and decreasing the edge count. Use $e,v$ for the remaining counts. The component contains a cycle, so $`e\ge g`$. For large $n$ we have $`e-v\gt\epsilon e/2`$. The remaining vertices have degree two or three, with $`2(e-v)\gt\epsilon e`$ of degree three.

Here is the needed special case of the [irregular Moore bound, Alon, Hoory and Linial, Theorem 1 and proof](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf#page=2). Choose a uniform directed edge and then take $`t=\lfloor(g-1)/2\rfloor-1`$ further steps, uniformly among continuations without immediate reversal. Each directed edge stays uniform because each possible next directed edge has as many incoming choices as the reciprocal of their transition probability. Let $Z$ count the binary choices at degree-three vertices. Then $`\mathbb E Z=3\cdot 2(e-v)t/(2e)\gt\epsilon t`$. Conditional on the starting edge each walk has probability $`2^{-Z}`$. The number of walks from that edge therefore equals the conditional mean of $`2^Z`$. Their ends are distinct, since two different such paths with the same end would give a cycle of length less than $g$. Thus

```math
e\ge v\ge \mathbb E[2^Z]\ge 2^{\mathbb E Z}\gt 2^{\epsilon t}\ge n^{\epsilon/8}
```

for all sufficiently large $n$, contradicting $`e\le aB_0`$. The exponent for the ordered width is consequently at least a constant times $`n^{1/(512ab)}`$.

## Linear exponent by existence

The following elementary small-set argument uses the counting principle of [Krivelevich, v2, Definition 2 and Proposition 1](https://arxiv.org/pdf/1704.00465v2#page=2) with an alternating cycle and a random matching in place of independent edges. Fix $`\delta=\epsilon/2`$. Before pruning, add a uniform perfect matching between the shores, counting parallel edges separately. With probability tending to one every vertex set of size $`u\le\lambda n`$ spans at most $`(1+\delta)u`$ edges, for a constant $`0\lt\lambda\lt1`$ depending on $`\delta`$.

Indeed a nonempty such set occupies $p$ runs on the cycle and spans $`u-p`$ cycle edges. There are at most $`\binom{2n}{p}\binom{u-1}{p-1}`$ possibilities, by choosing start positions and the ordered lengths in cyclic order from the least start. A violation needs at least $`h=\lceil p+\delta u\rceil`$ internal matching edges. For each choice of $h$ left vertices in the set, sampling without replacement gives probability at most $`(u/n)^h`$ that all partners lie in the set. Summing in $p$ bounds the failure probability for size $u$ by

```math
\sum_{p=1}^u (2en/p)^p\,4^u (u/n)^{p+\delta u}\le \big(48(u/n)^\delta\big)^u .
```

Here $e$ is Euler's number, $`(2eu/p)^p\le(2e)^u`$ and $`u\le2^u`$. Choose $`48\lambda^\delta\le1/2`$. The sum tends to zero by the summable geometric bound and convergence for each fixed $u$.

Also take $`g=\lfloor\sqrt{\log_2 n}\rfloor`$. The expected number of cycles shorter than $g$, including parallel pairs, is $`o(n)`$. To see this, describe a simple cycle of length $l$ using $j$ matching edges by a start, then a string of clockwise, anticlockwise and matching steps, with the last step matching. Every short cycle has a matching edge. At most $`2n\cdot3^l n^{j-1}`$ descriptions are needed for a given $j$, since the last matching destination is forced. The probability of $j$ specified distinct compatible matching pairs is at most $`(2/n)^j`$ for $`j\le g`$. Summing gives at most $`\sum_{l=2}^{g}2l6^l=o(n)`$. Here the parallel pair consists of a cycle edge and its matching duplicate.

Consequently we can choose a matching meeting the small-set bound with fewer than $`n/3`$ short cycles. Remove a matching edge from each short cycle and trim to $`\lceil n/2\rceil`$ chords. This keeps connectivity, the degree conditions, and the small-set bound, and gives girth at least $g$. Put $`B_0=\lfloor\lambda n/(2a)\rfloor`$. A set of at most $`aB_0`$ edges touches at most $`\lambda n`$ vertices. In each cyclic component the vertex count $v$ and edge count $f$ satisfy

```math
v-1\ge f/(1+\delta)-1\ge (1-\delta-1/g)f\ge (1-\epsilon)f .
```

A tree component loses nothing. Taking spanning trees proves the required condition. This yields width $`2^{\Omega_{a,b}(m)}`$ for every order after every admissible change of names. For each fixed $a,b$ these graphs exist at every sufficiently large $n$. One sequence works for every fixed pair as well. For each positive integer $j$ impose the above small-set bounds simultaneously for $`ab\le j`$ before pruning. The finite union of the failure probabilities tends to zero. Choose increasing length thresholds so that the first $j$ bounds can be met from the $j$th threshold onward, and use the largest eligible $j$ at each length. Each fixed pair keeps its own constant $`\lambda`$. This last selection has no claimed polynomial-time construction.

## What is printed

Choose the first eligible anchors in the edge list of the [unary construction](obstruction.md). For $`m=1+2n+\lceil n/2\rceil`$ put $`w=\lceil\log_2(m+1)\rceil`$. A fixed-slot unary pair costs $`2m(w+2)`$ bits plus a dimension header of $`O(\log m)`$ bits. Use name zero for an ignored wire and repeated table entries. Thus $`N=\Theta(m\log m)`$. The respective exponents above are at least of orders $`(N/\log N)^{1/(512ab)}`$ and $`N/\log N`$.

Given named truth tables for $H$ and its inverse, charge $`m((a+b)w+2^a+2^b)`$ bits besides headers, and $`O(mw)`$ bits for an order. A row of $`HSH^{-1}`$ or $`HPH^{-1}`$ looks up at most $a$ original unary rows and hence at most $a$ inverse rows. It uses at most $`ab`$ input names. Group duplicate names, enumerate assignments to that union, and print the substituted truth table. The pair costs at most $`2m(abw+2^{ab})`$ bits plus headers for fixed caps. This is polynomial-time printing, including by sequential scans. As in [the earlier conjugation argument](https://github.com/amcnamara/research-complexity/blob/056a5f8f2de073760d56d0f90ef81303dc610d91/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy/conjugacy.md), applying the same bijection to both maps transports all endpoint equalities and the distinguished vertex. No test of validity of a supplied inverse is needed for the universal lower bound. Even giving both tables and the order for free cannot evade it.
