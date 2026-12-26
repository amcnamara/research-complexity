# Two adjacent degrees starting at one

The [simultaneous obstruction (7)](footprint.md) holds also for $`r=1`$, with two changes. We allow disconnected graphs and the upper degree bound is eight. The lower has degrees one and two, each on a linear number of vertices. The hypotheses of [the question](height.md) allow both changes. Connected lower graphs in this case are paths and cycles. They have at most two degree-one vertices, so $`g\le2`$ and (2) already gives a polynomial bound.

## Two odd components

Take a simple connected cubic graph $T$ of even order $h$ from [the supply of bases](footprint.md#a-supply-of-bases). Removing at most $`\epsilon h`$ vertices leaves one component of size above half. Replace each vertex by a triangle, except at one location where it is replaced by a four-clique. At each location assign distinct vertices to the three incident edges. Each old edge contributes a single link between the assigned vertices. The resulting graph $D$ has

```math
m=3h+1 \quad\text{vertices and}\quad e=3(h-1)+6+3h/2 \quad\text{edges}.
```

Its order is odd. In the upper graph take two disjoint copies of $D$, doubling each vertex to an independent pair and replacing each edge by all four edges between its pairs. In the lower graph take $m$ disjoint four-cycles. Call these graphs the two central parts. Both have order $`4m`$. The upper components have $`2m`$ vertices each, incompatible with a partition into four-cycles.

We will need the following property of an odd component **before** doubling. A choice of some of the links decides which vertices are already paired across locations. At a location the others can be paired internally if their number is even, and can all but one be paired internally otherwise. Call the latter location defective. Taking all links leaves just the four-clique defective. Toggling link choices along a simple path from there moves the defect to the other end. All locations on the path may be repaired internally, and all matching edges outside the path stay unchanged. The same holds starting with the defect anywhere. This is a variant of the [clique construction reviewed by Austrin and Risse, Appendix A, Figure 4](https://arxiv.org/pdf/2201.10835#page=42). We need the freedom to preserve previously assigned edges while moving the unmatched vertex.

In the lower central part regard each four-cycle as two **units**, its two pairs of opposite vertices. At the level of units the whole requirement is a collection of $m$ disjoint pairs to be mapped to matched edges in the two copies of $D$. A pin in either unit of a pair reserves both images according to some witness. Require a matching of all but one vertex in each copy as above, including all the reserved edges there. Mark the base locations touched by the reserved endpoints. Require the defect to be in the component of size above half after removing the marked locations. Only existence is required.

Restrictions keep this property. Indeed fewer reserved pairs can only enlarge the large component. For extensions with at most $k$ existing pins assume

```math
2k+4\le\epsilon h . \qquad (9)
```

For any unused target vertex $v$ outside the reserves one can reserve an edge at $v$. Temporarily exclude its location and the at most three neighbouring locations as well as the marked ones. The new large component is contained in the old one. Move the defect there along a path in the old large component. No earlier reserve is affected. Now $v$ is matched, and its partner is also in one of the temporarily excluded locations. Reserving the new edge therefore keeps the defect in the large component after the new marks. This includes the case where the location of $v$ was already marked.

To offer a **single bijection**, first use the chosen witness on the reserved lower pairs. Assign all remaining lower units to all remaining target vertices by any bijection. Any single new choice outside the reserves can be extended by the preceding argument, assigning its unpinned partner to the newly reserved neighbour. Unchosen images need not be respected in the new witness. Use a fixed index order on each independent pair of twins. Lifting the offered bijection index by index works for individual vertex pins, including the second pin in a unit already touched. The resulting family preserves every forward edge. At no stage do we require a perfect matching on either odd component.

## Many independent placements of the gains

Choose an integer $`a_0\ge\max(1,26/C)`$ and set $`M=2^{a_0 h}`$. Add $M$ disjoint four-vertex blocks to each side. A block consists of two disjoint edges with an optional joining edge making a four-vertex path. Activate $`M/2`$ joins below and $`M/2+h`$ above. Each side is one orbit under arbitrary relabelling since block permutations transport any set of the prescribed size to any other. The parameters are

```math
n=4m+4M,\quad d=8e-4m+h=25h+20,\quad g=2h . \qquad (10)
```

Here $g$ counts the difference in the numbers of vertices of degree at least two. All central vertices are high on both sides. The two lower degrees both occur linearly often. We have $`0\lt d\le C\log_2 N`$ for large $h$. A containment would place the four-cycles entirely inside the upper central part, thereby partitioning each of the two components into four-cycles. This is impossible. So even with the added blocks there is no containment.

On blocks, retain restrictions of any permutation of blocks, preserving the four internal positions and sending each joined lower block to a joined upper block. Require the central and block parts to correspond separately. Use the preceding strategy in the centre and a witnessing permutation on the blocks to offer each bijection. Choose $`k=\lfloor\alpha\log_2 n\rfloor`$ with $`\alpha\gt0`$ small enough that (9) holds and $`k\le h/3`$ for all large $h$. Every state in this collection has $`p\le k`$ promotions and $`l\le4k`$ gains, the latter by maximum upper degree eight. Hence $`g-p`$ and $`d-l`$ are still of order $`\log n`$.

At most $k$ blocks are touched. Each touched block consumes at most one of the $h$ allowed changes from unjoined to joined. There remain linearly many unused unjoined source blocks and unused joined target blocks. **Any one** from the first set can be assigned to **any one** from the second set. To see this, keep a witness on touched blocks, use one remaining change, match remaining joined sources to joined targets, and fill all leftover positions with unjoined sources. With two pins free this yields linearly many possible positions in each direction. With one pin free it yields linearly many possible promotions on the upper side. The same strict binomial bounds as in (7) follow.

## Checking price at every state

The central strategy was only proved through order $h$ pins. To obtain a price lower bound proportional to $N$ use the [support argument (8)](footprint.md#why-many-input-wires-are-needed) with the following change to its preliminary assignments.

Start with a witness for all touched lower four-cycles, including their unpinned vertices, and complete those cycles first. Put the added vertices in free physical positions. This occupies at most $`4k`$ central positions and orders every edge among them. No edge from the rest of the lower centre meets a completed cycle. Fix a witnessing permutation on **all** the blocks. Place vertices from these blocks at every remaining high $W$-degree label, keeping earlier pins. Include all still free lower neighbours of the vertices assigned to high $W$-degree labels. This can be done using only the block permutation since each already touched central cycle is complete.

For example take $`D=2`$ as the lower degree bound in (8) and $`\delta=1/4`$. The number of high $W$-degree labels is then at most $`n/96`$. The blocks occupy $`n-O(\log n)`$ positions, so the prescribed placements fit. Fewer than half the positions have been frozen. Every edge among them is ordered and no free lower vertex is adjacent to a vertex at a high $W$-degree label. The same exchange proof now applies to the remaining vertices, with no requirement to keep a block permutation after this point. It follows that every state has anchored price greater than $`\lfloor\beta N\rfloor`$ for a common $`\beta\gt0`$. The graph letter $D$ in the central construction is unrelated to the degree bound in (8).

## Why a polynomial separator still exists

Mark vertices belonging to some four-cycle using a positive OR of edge products. This marks exactly the central part on both sides. Even in the upper graph each edge of the undoubled graph gives a four-cycle on its doubled endpoints. Recover both signs of these marks from their common weight $`4m`$. Using the signed marks, route the induced positive edge variables in increasing label order.

On the $`4m`$ routed vertices compute a bit for each subset saying that it can be partitioned into four-cycles. The empty subset passes. In a nonempty subset take its least vertex and OR over four-cycles containing it within the subset, requiring their four edges and the bit for the remainder. Compute in increasing cardinality and reuse each bit. This costs $`O(2^{4m}(4m)^4)`$ gates, polynomial in $n$ by (10). The full-set bit separates. Thus imposing arbitrary polynomial price cutoffs could eliminate the example, although the simultaneous test at (7) does not.

[Pairs.lean](Pairs.lean) checks the divisibility obstruction, surplus, parity change on a link toggle and preservation of reserved choices outside a changed set. All four declarations passed at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. [pairs.py](pairs.py) checks 256 single-defect assignments on the cube, 1,792 moves, 9,472 unaffected locations, 1,225 block count patterns including 829 with a remaining gain, and 99 order calculations. The graph construction, strategic choices, price and circuit claims are by hand.
