# A linear reduction that preserves the question at equal order

**Candidate.** Keep the [exact fixed pair](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/result.md) indexed by $v$. Inside their common filler region one can remove at least one fifth of the vertices with a monotone circuit. There is a reverse map using only wires and constants. The two original directional questions at cost $`O(v)`$ are each equivalent to the respective question on the smaller pair, at the same index $v$. The smaller graphs need not be members of the original family at any new index.

## Where the four exterior edges come from

Use the [pinned cycle construction](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/transport.md#fix-one-pair-before-the-budgets) without moving any matching. The number $i$ of isolated fillers satisfies $`5i\ge v/2-32`$, and each takes four consecutive core slots. In their $`4i`$ positions use every whole core cycle of length $`J_0=1000d`$, skipping the enlarged ones. There are $c$ such cycles, with

```math
c\ge v/(6000d)
```

eventually. Indeed there are at least $`4i/(J_0+2)-2`$ whole cycles there, with half up to $`O(J_0)`$ of them unenlarged by the odd-indices-first rule. The resulting leading coefficient $`1/(5(J_0+2))`$ exceeds $`1/(6000d)`$.

After the $d$ link slots the two halves of a base cycle have equal length $`999d/2`$ and are matched in order by chords. This length is divisible by four at $`d=2^{36}`$. Hence the four-slot groups on the two halves are aligned. Use all complete such groups in the first half that leave at least one slot unused at either end, and their mates in the second half. There are at least $`999d/8-2\ge124d`$ pairs of groups on the cycle. The unused margins prevent unintended joins of the boundary vertices.

One cell consists of four consecutive slots on each half, their four joining chords, and the two corresponding isolated requesters. Each requester is adjacent to the four slots on its own side. The cells on one cycle form a strip of two paths with chords between matching positions, and the extra requesters. The whole strip meets the rest in just the two path edges at each end. The four neighbours outside it are distinct. There are no edges between different strips. The public charge at the first core vertex is outside them all.

Replace each strip with one four-valent vertex, keeping the four neighbours. This gives simple connected four-regular graphs $`\bar S,\bar W`$ with the original singleton charge. If the total cell count is $m$, both orders equal

```math
w=v-10m+c,\qquad 5w\le4v .
```

Use $`m\ge124dc`$ and $`v\le6000dc`$. Also $`w=\Omega(v)`$ since the guest remains. Every change in triangle count is identical on the two sides. The strips and their four exterior neighbours lie wholly in unchanged core and filler positions. In particular the gap $`\Delta=n-1`$ persists. The [two-row obstruction](two.md) applies even to the smaller pair.

## A positive map in each direction within a layout

From the original graph, each new vertex lists the four-bit strings that extend through the entire strip with enabled tuples. Leave exterior ports alone, identifying the corresponding edge positions. Any coherent point gives a coherent point after contraction. On any subset of a Bob word, sum the equations at the strip vertices. Every internal contribution cancels, and the resulting equation is satisfied by all listed exterior strings. It has exactly the prescribed zero charge. The old exterior tables therefore witness negativity.

Here is one exact cost using binary gates and no complements. For each column of a cell, fix the two request bits. Use a four-by-four Boolean matrix from the pair of path bits entering the column to the pair leaving it. Each entry is the OR over the two values of the chord bit of the AND of the two vertex ports. A Boolean matrix product costs $`16(4+3)=112`$ gates.

| Operation within one ten-vertex cell | Physical gates |
|---|---:|
| Four columns, four choices of request bits per column, sixteen entries | $`4\cdot4\cdot16\cdot3=768`$ |
| Products on the two halves for all their request choices | $`2\cdot16\cdot112=3584`$ |
| Products joining the halves | $`256\cdot112=28672`$ |
| One conjunction of the two requester ports per request string | 256 |
| Mask each final entry by its requester test | $`16\cdot256`$ |
| Combine request strings at each entry | $`16\cdot255`$ |

Save each intermediate once. The total is 41,456 gates. Compose the consecutive cell matrices in each strip with one product per join. The entire map costs

```math
R=41456m+112(m-c)=41568m-112c\le260P,\qquad P=16v ,
```

using $`10m\le v`$. This is the price of this circuit, with no optimality claim.

In reverse, on the first cell write $`p_j,q_j`$ for upper and lower slots for $`1\le j\le4`$. Put the four-bit relation at the upper requester. From it route one path directly through $`p_1`$ to the upper left exit, another through $`p_2,q_2,q_1`$ to the lower left, a third through $`p_3,q_3,q_4`$ and along the remaining lower path to the right, and the fourth through $`p_4`$ and along the remaining upper path to the right. These four paths have disjoint interiors. Use equality on each and fix all other strip bits to zero. Only constants and the corresponding input port at the center are needed.

Coherent assignments lift. For a Bob cover propagate the exterior table on each path, setting unused tables to zero. At each equality vertex the two copies cancel, and the old equation holds at the requester. Together with unchanged exterior equations this covers the entire output. This is the path and charge mechanism of [the earlier affine transport](https://github.com/amcnamara/research-complexity/blob/8c1c85e43fc00a8fef599ad47e9433627105573d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-family-cost/transport.md#why-a-minor-suffices) in a region avoiding charges. No mask correction is needed.

## What this buys

Let $`M(G,H)`$ be the minimum physical positive gate cost of mapping both full closures from $G$ to $H$ at zero error, ignoring gap answers. For either direction between layouts at this same index,

```math
|M(G,H)-M(\bar G,\bar H)|\le R .
```

Indeed first compress the source, use any smaller map, then expand the target for free. In reverse expand the source for free, use any original map and compress its target. Thus linear size transfers both ways **between these two versions of the question**. No step identifies the two smaller graphs. Their request mismatch remains.

In particular a solver on the smaller version of one layout at its own cap $`(16w)^8`$ gives a solver on the original version of that layout at most $`(4P/5)^8+260P\le P^8`$ eventually with unchanged NOT count. The same absorption works for every fixed exponent above one. This is distinct from asking for an equal-order map between layouts that preserves a saturated solver's exact cap.

## An obstruction to extending a counting argument

The composition of contraction and expansion is also an explicit positive **self-map** of either original graph. On a point each contracted matrix has just the true exterior entry. On any [flipped test](two.md#positive-points-and-negative-tests) centered inside that strip this very entry vanishes, for **every** mask. Summing the test equations over the strip gives an odd discrepancy from that boundary. The statement survives any conditioning on masks. The remaining strip outputs in the self-map are constants.

Hence one selected target row can account for the tests of all $`10b`$ source vertices in a strip of $b$ cells. In the uniform normalized count its sixteen ports each have mass $`1/16`$ and rejection contribution $`10b/16`$. The sum is $`10b`$, far above the unit allowance in the two-row proof. Any extension to arbitrary shared gates needs to account for the area or the interface used, or a different invariant. This gives a concrete failure on the specified family even after excluding isolated triangle tests.

[The strip replay](strips.py) counts the binary gates and checks 768 points with additions or subsets of Bob lists at lengths one, two and five, together with disjointness and endpoints of the return paths. It uses a test charge at a cell for the summed-equation check, which also works when a group has nonzero charge. The constructed maps above leave the designated charge outside. [Strips.lean](Strips.lean) checks the arithmetic given the placement bounds.
