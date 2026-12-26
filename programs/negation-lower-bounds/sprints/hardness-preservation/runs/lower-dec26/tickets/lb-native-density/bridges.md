# Essential flags can form a large matching outside any one witness

[The obstruction](obstruction.md) maximizes over one isolated clique at a time. Replacing its $`\mu_b`$ by the matching number of all possible occurrences, even just those on minterms, gives a **false** bound. This holds at linear density for independent copies of a degree-three bipartite matching test with every bit essential and, under the [same sparse seed premise](stars.md), exponential monotone size.

## A host with mutually exclusive choices

For each sufficiently large $v$ take $`d=2^m`$ the largest power of two at most $`v/64`$. Use $d$ copies. In each copy use the same host, the disjoint union of the pruned hard host on $d$ vertices per side and the following component. Number the $d$ positions from zero.

* Put vertices $`A_a`$ on the left and $`B_a`$ on the right for each position $a$. Join them by the bridge at $a$.
* Between each consecutive pair $`A_j,A_{j+1}`$ add a right vertex $`C_j`$ adjacent to both. Between each consecutive pair $`B_j,B_{j+1}`$ add a left vertex $`D_j`$ adjacent to both. Include no other edges.

Here “bridge” names a pair $`A_a B_a`$ between the paths, without any graph-theoretic cut-edge assumption. This uses the familiar path replacement from [Bampis et al., step T2, pp. 89–90](https://www.numdam.org/item/ITA_2000__34_2_87_0.pdf#page=4). Every perfect matching uses all $`d-1`$ vertices $`C_j`$, hence exactly one bridge. For any $a$ we can leave $`A_a`$ unmatched on its path by pairing $`C_j`$ to $`A_j`$ for $`j\lt a`$ and $`A_{j+1}`$ otherwise. Do the same on the other path and take bridge $a$. Choosing the two extreme positions realizes every path edge across the two choices.

The side size is $`3d-1`$, maximum degree at most three. Every edge belongs to some perfect matching, hence is essential on the full cube. There are $`5d-4`$ new flags per copy. Setting those flags to one recovers the original hard seed, which alone supplies the exponential lower bound in $`d=\Theta(v)`$. The extra component has a linear number of possible matchings and is easy by DNF. Essentiality of its flags does not attribute the hardness to it.

## Routing each bridge to a different pair

Give $d$-valued indices their $m$-bit expansions. Use independent parts, so no pair within any part is allowed. The complete list of core parts is as follows.

1. Three parts with vertices $`S_i`$, $`L_a`$ and $`R_z`$, respectively. Use $`S_i`$ as the block selector. Pair $`L_a R_z`$ reads the flag for bridge $a$ of block $`a\oplus z`$, with bitwise exclusive OR.
2. One part for each bit position. Its four vertices are triples $`(p,q,p\oplus q)`$ for bits $p,q$. A triple meets a vertex in each of the first three parts exactly when the corresponding bit of its index agrees with the corresponding component of the triple. Thus an entire transversal enforces $`z=i\oplus a`$.
3. All host edges except bridges are ordinary. Use one leaf per ordinary edge. Group them by the hard host's left row, or by incident $`C_j`$ or $`D_j`$ for path edges, making $`3d-2`$ independent parts. Two leaves must be disjoint as host edges. A leaf meets $`L_a`$ exactly when disjoint from bridge $a$. Its pair with $`S_i`$ reads its own ordinary flag for block $i$.

Set every remaining cross-part pair to one. There are $`T=3d+1+m`$ parts and at most $`10d-4+4m`$ core vertices. Add $`\lceil v/2\rceil-T`$ clique fillers joined to the core, then isolates up to $v$. Both counts are nonnegative since $`m\le d`$ and $`v\ge64d`$. With $e$ edges in the pruned host there are exactly $`d(e+5d-4)`$ free wires among $`\binom v2`$ pairs. Every label occurs once, since the map $`(i,a)\mapsto(a,i\oplus a)`$ is a bijection on addresses.

Every threshold clique saturates the parts. Its $`3d-2`$ ordinary leaves and one bridge are pairwise disjoint host edges, hence a perfect matching. They all read flags for block $i$ by the bit checks. Conversely every perfect matching in block $i$ specifies one bridge $a$, one edge per ordinary part and the choices $`S_i,L_a,R_{i\oplus a}`$ with consistent bit triples. All filler vertices complete the clique. The equality therefore holds on arbitrary simultaneous inputs to all copies.

For each fixed $i$, the $d$ physical pairs $`L_a R_{i\oplus a}`$ form a matching and each occurs in an isolated clique on some minterm. Their union over $i$ is the whole complete bipartite graph between the two parts. Yet any single clique uses one such pair and a star of ordinary flags, with matching number at most two. This separates the two counts by a linear factor even among essential occurrences. This host is an augmentation, so it does not assert that the originally selected host has such a set of exclusive choices.

## When potential flags do count

Suppose instead that for each block the essential labels can be covered by at most $p$ accepting minterms. Choose one isolated witness per covering minterm. Each must read all the labels of its minterm by exactness. If each essential label has only one occurrence, a matching of potential essential edges splits among those witnesses by assigning each edge to one witnessing clique. Its size is at most $`p\mu_b`$. Consequently bounded $p$ restores the $`o(v^2)`$ total for potential essential matchings in (3). For example, a regular bipartite host of positive bounded degree has such a cover. Equal degrees give Hall's inequalities by counting incident edges, then remove a perfect matching and iterate to degree zero. Bounded maximum degree alone does not suffice, as the paths require at least $d$ minterms to cover their bridges.

With repetitions, a minterm forces some occurrence of each label but might miss a designated one. The same proof counts a matching of labels if their sets of possible endpoints are pairwise disjoint across labels. More generally, in the fixed sets from [the obstruction proof](obstruction.md), at most $`p r_b`$ essential labels can lack any incident occurrence. This leaves redundant reads uncharged.

**Falsification test.** Drop agreement of one bit position with the selector. Fix a matching and enable only its ordinary flags in one block and its bridge in the block differing at that bit. Both blocks lose. The faulty transversal chooses the first selector and the second block's bridge, satisfying all remaining checks. [bridges.py](bridges.py) compares the direct perfect matching supports with all transversal supports on cyclic degree-two test hosts for $`d=2,4,8`$. It checks exact one-use wiring and the vertex and coordinate counts at both parities. All 8, 32 and 128 supports respectively agreed. Dropping any single selector bit added exactly 8, 32 and 128 false supports respectively. All supports have the same size, so comparisons of supports decide equality of these monotone functions on their whole cubes. Run `python3 -B bridges.py`. The general construction is a hand proof.
