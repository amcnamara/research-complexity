# What is charged to the encoder

Each AND and OR has fan-in two. Each gate, including NOT or a constant, costs one, and fan-out is free. Write $G$ for the gate count of a circuit computing all positions of the [same map](result.md). A parity observation in the tree model has unit query cost, regardless of its support. It provides no free circuit gate.

## Lower bound from the collision image

Let $`a=\lfloor\log_2 K\rfloor`$ and $`N=bm`$. For all separating maps,
```math
G\ \ge\ N-a-2b .
```
For sufficiently large $w$ and $`a\le w^4`$, including the near-linear square-threshold regime, we have the stronger
```math
G\ \ge\ N-a-1 .
```
These bounds are independent of parity depth. They adapt the [component comparison](https://github.com/amcnamara/research-complexity/blob/8d2c5199d2bb239e643176c0c4353a743c1bcb76/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-length/gates.md) to a small collision image.

Start with a component for each raw input. Process the gates in topological order, joining components whenever a gate has incoming wires with ancestors in two different components. Each gate can make at most one join. Wires with only constant ancestors need no component. In the end every varying output depends only on one component. With $c$ components there have been $`N-c`$ joins.

Every input bit can affect distinctness. To see this, make its word equal to another, and keep all other words distinct and away from the label before and after that bit is flipped. Thus every component supplies a nonconstant tuple of outputs. Fix two complete words equal. At most $2b$ components are touched. If $u$ are untouched, their output tuples can take at least $`2^u`$ different joint values by varying these disjoint inputs independently. All are realized on colliding lists, so $`u\le a`$. This proves $`c\le a+2b`$.

For the improvement, call a word split if its bits occupy several components. No component $A$ can touch $`p=a+2`$ split words. Otherwise choose these words and pair them with $p$ other slots. In each chosen word designate one bit in $A$ and one outside $A$. Give the two slots of each pair the same initial value, using separate centers with disjoint radius-two Hamming balls. Greedy choice suffices since $`p\sum_{j=0}^4\binom bj\lt m^2`$ eventually. Give all unused slots distinct labels outside the balls, possible since $`p\sum_{j=0}^2\binom bj+m\lt m^2`$ eventually.

Independently toggle the $p$ designated bits in $A$. All settings except the all-toggled one contain a collision. These $`2^p-1`$ colliding settings must have different images. If two shared an image, choose a pair on which the toggles differ. In both lists flip the designated **outside** bit in every other chosen word. The images remain equal, since $A$ is unchanged by this edit and every other component is identical across the two lists. Now only the chosen pair can collide, and does in exactly one list. This contradicts separation. Since $`2^p-1\gt K`$, this rules out the component $A$.

There are at most $`c(a+1)`$ split words. The first bound on $c$ and $`a\le w^4`$ give $`m-c(a+1)\gt c`$ for large $w$. Two unsplit words therefore lie wholly in one component. Fixing those two words equal leaves all $`c-1`$ other components untouched. Hence $`c\le a+1`$, proving the stronger bound.

The large-width hypothesis matters. At $`w=2`$ the identity uses no gates, with $`N=16`$ and $`K=2^{16}-16\cdot15\cdot14\cdot13=21856`$. Thus $`a=14\le w^4`$, yet the stronger expression $`N-a-1`$ would require one gate.

## Computing the flags with sharing

In [the construction](support.md) let $`k=\lceil m/g\rceil`$. Each of the $`h=\binom{g+1}{2}`$ flags is a distinct nonaffine function up to complementation. Joint surjectivity gives distinctness and rules out complements. Every flag vanishes on $D$, which occupies strictly more than half of the input cube by the pair union bound $`\binom m2/m^2\lt1/2`$. A nonconstant affine function is balanced. Thus the gates producing these flags or their complements already cost at least $h$. Take the maximum with the component lower bound. The charges may overlap.

Sort each group once with a [Batcher sorting network](https://doi.org/10.1145/1468075.1468121). Pad to a common power of two with an invalid tag. Compare adjacent valid records for internal collisions. For each group pair, merge the sorted records by a bitonic merge, reversing one input list. Use the group of origin as a tie breaker. A label present on both sides then has an adjacent pair from different sides in its run, and such a pair always witnesses intersection. All $`g-1`$ uses of the sorted output of one group may reuse its wires.

A bitonic merge on $`O(k)`$ records uses $`O(k\log(2k))`$ comparators by splitting in half recursively, and sorting uses $`O(k\log^2(2k))`$. Comparing two records and conditionally exchanging them costs $`O(b)`$ paid gates by scanning for the first differing bit and selecting the output bits. The adjacent tests, ORs, output inversions and constants fit the bound
```math
G=O\left(b gk\log^2(2k)+b g^2k\log(2k)+h+1\right).
```
At $`g=\Theta(w\sqrt{\log w})`$ this is $`O(mw^3\sqrt{\log w})`$ gates, hence $`m^{1+o(1)}`$. The table length itself is $`2^n`$, exactly $m$ when $`n=w`$. Only $h$ coordinates vary. The hard table and placement are fixed advice. Each output function still has its own fixed-bit tree even though this implementation shares sorting work.

For a free decoder, no decoding cost enters. For one exact square-threshold decision circuit of size $C$, substitution gives a circuit deciding collisions of size at most $`G+C`$, or distinctness with one further negation. The lower bounds above apply when the map is computed. A circuit redesigned to produce only the decision may avoid that map entirely.
