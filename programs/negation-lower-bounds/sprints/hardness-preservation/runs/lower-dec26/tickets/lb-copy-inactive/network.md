# A programmable positive circuit for every prescribed system

Use [the graphs on boxes](walk.md) and [the capacities (5)](load.md). Here we first charge one **ordinary flag per switch setting bit** as well as all binary positive gates. [Supplying those flags](flags.md) is a separate part of the construction. No control bit can be a function of the site values.

## Selecting a sparse set of wires

For $`a\le 2^{28}k`$ possible inputs and $`2k`$ output positions, take a bipartite graph with 128 neighbors per input, repetitions allowed, in which every subset of at most $k$ inputs has at least as many neighbors as members. To see existence sample independently and uniformly. For $`1\le j\le\min(a,k)`$, failure for a $j$-set requires all its neighbors to be covered by some $j$ outputs. The union bound at this size is at most

```math
\binom aj\binom{2k}j (j/(2k))^{128j}\space
\le\space
\left[e^2\frac{a}{2k}\left(\frac{j}{2k}\right)^{126}\right]^j\space
\ \le\ 2^{-90j}.
```

We overcount even the cases of equality in the neighbor condition. Summing gives less than one. By Hall's theorem any designated set of at most $k$ inputs can be sent to distinct outputs. For each output take the OR over incoming edges of the input AND an enable bit. Keeping just the chosen matching enabled gives the requested wires, in unspecified order, and zeros elsewhere. Use at most $`128a`$ bits and $`256a`$ gates.

## From both original sites to small lists

Treat the first and last endpoints separately. At each initial box include the actual site bits located there and pad by zero to $`2C_0^{\rm box}`$ positions, where $`C_0^{\rm box}`$ means (5) at prefix zero, distinct from the path length constant. In the next step make the positions in every predecessor box available at the destination. This is free fan-out. There are at most $`2^{24}\cdot2C_{i-1}\le 2^{26} C_i`$ inputs there, so the preceding selection with $`k=C_i`$ suffices.

Given a system, take the words of [the load lemma](load.md). Inductively at each box select just the inputs carrying endpoints whose next prefix takes them there. They are in distinct positions and there are at most $`C_i`$ of them. It is immaterial which particular positions they occupy after selection, since all positions are available at the next step. Thus after $s$ steps each endpoint has arrived at its prescribed box unchanged. This holds even if its bit value is zero. The settings refer to positions and are chosen before any data is read.

The total number of candidate inputs over both sets of boxes at all these steps is at most

```math
2\cdot\frac{2N}{V}\cdot2^{24}\sum_{i=1}^s2 C_{i-1}
\le 2^{129} N.
\qquad (7)
```

The selection stages use at most $`2^{136}N`$ bits and $`2^{137}N`$ gates. In particular, routing in arbitrary order here avoids a logarithmic cost at full width.

## Joining the right two bits

A permutation of $q$ positions can be set by $`O(q\log(2q))`$ switches. Pad to a power of two and pair consecutive inputs and consecutive outputs. The demands form a bipartite multigraph of degree two between pairs. Color its even cycles alternately, so each pair sends and receives one of each color. First switches send one color to each half-size network, the two smaller permutations are routed recursively and last switches unpack the output pairs. Both colors of a switch setting are supplied by flags. An output of a switch is the OR of two inputs ANDed with the respective enable flags. This also permits prescribed injections to designated positions by extending them to permutations with auxiliary positions.

For each position $`a=0,\ldots,L-1`$ send each first endpoint along the corresponding edge of the **second** graph of boxes, from the image of path position $a$ to that of position $`a+1`$. Use $`C_*`$ wire positions per directed edge, including stays. This suffices by (5). Each box uses a permutation on its incident wire lists, padded to equal size, to send the designated incoming signals to their individual outgoing positions. At step zero use the list from the first-endpoint selection. At step $L$ permute the first-endpoint arrivals to align them with the selected last endpoints, in their actual positions. Each permutation has size $`O(C_*)`$, with a fixed degree constant. All choices are made jointly for that system. The case of paths ending in the same box presents no ambiguity since the final assignment specifies the two positions for each pair.

Finally take the OR of the two aligned bits and a bypass flag at each last-endpoint position. Raise the bypass exactly at the unused positions. Take the AND of all these answers. Even arbitrary values on unused wires of permutations are harmless because they are never sent to used positions. With the stated program the output is exactly

```math
\bigwedge_{\pi}\left(z_{\mathrm{first}(\pi)}\lor z_{\mathrm{last}(\pi)}\right)
\qquad (8)
```

on the **entire** site cube. No interior site enters an active OR. The final stages together cost

```math
O\!\left(\frac{N}{V}(L+1)C_*\log(2 C_*)\right)
=O\!\left(N\frac{\log J}{J^5}\right)=o(N)
```

in both gates and flags. In total the fixed circuit needs fewer than $`2^{140}N`$ gates and fewer than $`2^{140}N`$ program flags. The constants serve only to compare to the fixed logical alphabet. No algorithmic uniformity or random choices by the circuit are claimed.

## Where the physical matching is tested

Place (8)'s output signal on one particular edge of a fixed perfect matching of the physical three-slot graph. Keep all its other edges high and all remaining slots low. Such a matching exists by [the split construction](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). The output of $`F_h`$ is the signal itself. All accepted inputs use the very same matching. When any one pair stays low, the left endpoint of that edge loses its only possible neighbor, even with every other site high.

This gives the two extreme tests simultaneously with the same slots. It also explains why an argument comparing positive matchings to negative Hall cuts has to allow **one common edge** to meet the cuts for all low pairs. On the chosen controls a cut at the aggregate before that edge costs all groups in satisfying pins. Its actual value is their conjunction, which stays nonconstant on the cube of any nonempty set of unpinned pairs.
