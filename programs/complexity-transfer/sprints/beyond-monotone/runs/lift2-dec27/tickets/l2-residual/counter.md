# What one trace of guard comparisons can retain

**Scope.** I use the [fixed family at the shared cap](../../reports/2026-12-27-170342-rank-budget.md) and the [two-address promise](../../../../CONTROL.md#the-promise-matters). Fix the constants of [the simultaneous construction](../l2-uniform-host/proof.md), its first valid labelled choice at each sufficiently large order $v$ and the charge at the first core vertex before choosing any budgets. The conclusions hold for every such choice. In fact the counter only needs simplicity, connectivity, degree four and odd charge.

There are $`2v`$ edges, $`P=16v`$ ports. Every superset of a coherent address row must be accepted and every subset of an enabled table column rejected. The column rule is in [the product definition](gap.md#the-product). All answers elsewhere are free. Circuits are exact and deterministic. Count each physical binary AND, binary OR and unary NOT once, including input complements. Inputs, constants, depth, wires and fan-out are free. Allow arbitrary sharing and redesign. Logs are binary.

## Precisely which extraction is tested

Take a separator of size $s$ with $k$ physical NOTs in topological order. Let $`b_d(Z)`$ be the word of the first $d$ NOT **outputs**, compared lexicographically. A step fixes one more output in all of its uses. For a prefix $a$ of length $d$ retain the cut producers $`g_i`$ computed with the preceding proposed bits, and start with the cut continuation. Sweep from $d$ down to one, taking OR with $`g_i`$ for $`a_i=1`$, AND otherwise. At the first mismatch of true and proposed bits the comparison forces $`a_i`$. On a tie the original circuit runs. Hence the output is one when $`b_d(Z)\lt a`$, zero when $`b_d(Z)\gt a`$, and correct on promised ties. Size stays at most $s$ including the remaining $`k-d`$ NOTs. This is the [checked comparison](../l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate) stopped at a prefix.

The proof may inspect every wire, try arbitrary overlapping restrictions, save witnesses, backtrack and change the order of candidate subgraphs. The certificate at depth $d$ is **one** prefix and one full independent product of a connected two-address source $H$ with any odd charge. Its row and column maps $`A,B`$ land respectively in the host positive and negative closures and have the fixed input labels of [the gap lemma](gap.md). Directed differences exist since no legal positive lies below a legal negative. Require

```math
 b_d(A(x))\le a\le b_d(B(y))\quad\text{for all }x,y .\qquad (4)
```

This is necessary and sufficient for this comparison to separate the images. Requiring true constants on both images is stronger. A sequential guard descent that keeps the earlier comparisons and checks the next one on the ties also satisfies (4). With monotone substitutions, apply (4) to the final images back on the original wires. No disjointness, support bound, or prescribed order of trying these images enters (4). One can even choose the final prefix and maps from scratch at each depth. The price for finding them is ignored.

At $`d=k`$ use the least monotone cost of this image pair or the cost of its source game against the extracted circuit. A monotone gate gives a rectangle at its directed differences, with an OR covered on Alice's side and an AND on Bob's. With $g$ reachable binary gates there are at most $`g+1`$ input or constant nodes by counting wires in the connected cone. Thus a labelled image separator gives a source rectangle DAG of at most $`2g+1`$ nodes. An argument using a different label on different subrectangles of one full input difference needs a separate decoding bound.

### Even a literal cut can enforce the comparison

There is a normalization for **any** circuit. Let $u$ be an actual NOT output and $g$ its input. Surround the output from last NOT to first with

```math
 (u\land g)\lor ((u\lor g)\land\text{tail}) .
```

This is the identity on live complementary pairs, costing at most four binary gates per NOT. After cutting a prefix everywhere, the first mismatch forces its proposed bit regardless of the later continuation. Thus even the unguarded prefix cut of this normalized circuit has exactly the preceding semantics. This observation concerns a presentation, with additive cost $`4k`$. An extractor allowed to delete the wrappers or analyze internal alternatives need not use a prefix comparison at all.

## One DAG saturates all prefix depths

Every legal positive has weight at least $v$. Every legal negative has weight at most $`P-16`$, by the column loss argument with regular degree four. Both bounds are attained. Every intermediate weight occurs separately on each side by the closures. Write

```math
 L=15v-16,\qquad M=L+1=15(v-1),\qquad Q=2^k\le M .
```

In the common range $`[v,P-16]`$ split the $M$ integers into two consecutive intervals, putting any extra integer on the right. At subsequent levels give the extra integer to the left. Recurse to depth $k$. Attach the exterior tails of weights to the two extreme bins. The depth-$d$ interval index $`J_d(Z)`$ starts at zero and is nondecreasing in weight. All intervals at depth $d$ have at most $`\lceil M/2^d\rceil`$ common-range integers. For every $`d\ge1`$, the one starting at $`v+\lfloor M/2\rfloor`$ has exactly this many, by iterating ceiling division. No partition into $`2^d`$ classes of these weights can have a smaller maximum cardinality.

Realize **simultaneously**

```math
 \mathrm{value}(b_d(Z))=2^d-1-J_d(Z)\qquad(0\le d\le k).\qquad (5)
```

Compute all positive weight thresholds once. Start with a true parent flag. At the next level OR over all parents the AND of the parent flag and the threshold for the start of its right child. Call the result $g$. Use **one** new NOT on this wire. Form the two child flags of each parent by AND with $`\neg g`$ on the left and $g$ on the right. Exactly one parent is live on uncut inputs, proving (5) by induction. The same physical producer works at all restrictions of a given level. Cutting a prefix cannot reset its later consumers to fresh independent tests. One producer per level and fewer than $`4Q`$ binary flag and selection gates suffice in total.

For completeness the shared thresholds cost $`O(P\log^2 P)`$ binary gates. Pad with zeros to a power of two below $`2P`$. Recursively sort both halves in descending order. To merge sorted halves recursively merge their odd positions together and their even positions together, interleave odd first, and compare positions $`(2,3),(4,5),\ldots`$ by OR and AND. The odd list has zero, one or two more ones than the even list, so these comparisons fix the only possible inversion. The base merge sorts two bits. The merge costs linear work per level and the sort one merge per level along the recursion, as in Batcher's odd-even merge.

## Loss per eliminated NOT

For this DAG (4) requires all positive indices to be at least the proposed index and all negative indices to be at most that index. Thus

```math
 W_*(H)\le W\le w_d:=\lceil M/2^d\rceil-1
       =\lfloor L/2^d\rfloor,\qquad w_{d+1}=\lfloor w_d/2\rfloor .\qquad (6)
```

Indeed, if the extreme weights overlap, the interval from the minimum positive to the maximum negative lies wholly in the common range and in one bin. If they do not overlap the upper bound holds trivially. The lower bound is [the decoded product lemma](gap.md). A source with one vertex and no edges is trivial and omitted.

Conversely, fix any connected induced piece of order at most $`v/2`$ as in [the realization](gap.md#sharpness-and-the-role-of-extra-bits). Whenever $`W_*(H)\le w_d`$, its shifted minimum and maximum fit the central bin, so (4) holds on **both closures**. Depth zero needs no placement. Thus (6) gives an exact feasibility test for this counter on such pieces, even against arbitrary competing maps with those labels. A placement chosen once works at every eligible depth. This sharpness concerns the recurrence, with no optimality assertion for the counter among separators.


## The polynomial cap

Let $`K_a(P)`$ be minimum NOT count at size at most $`P^a`$, with value infinity if infeasible. For this test set

```math
 k=\left\lceil\log\left(\frac{L}{18\log P}\right)\right\rceil .
```

For all sufficiently large $v$, $`1\le k`$, $`Q\le M`$, $`Q=\Theta(P/\log P)`$ and $`\lceil\log P\rceil-k=\log\log P+O(1)`$. By (6), $`w_k\le18\log P`$. Every successful single-label source of maximum degree at most four then has, by (2),

```math
 n\le (18\log P+8)/3,\qquad m\le 6\log P+5/3 .
```

Here $`m\le(W+5)/3`$ follows from $`n\le m+1`$ and (2). For **arbitrary** row maps use an OR over the $`2^m`$ rows of conjunctions of their positive image bits. Every column misses some bit of every row. This costs at most $`P2^m=O(P^7)`$ gates per image pair. Even the sum of those sufficient sizes over one chosen pair per final prefix is $`O(P^8/\log P)`$. Adding the shared selector costs $`o(P^8)`$ in total. This sum is an upper bound for a vector of specified separate tasks, with no claim that a circuit can infer which task applies.

For the **source itself** or for row bits determined by their labelled tuple, the sharper chord bound (3) allows replacing 18 by 84. In that case $`b\le 6\log P+2`$ and the separate size is $`O(P+P^6\log P)`$. The tuple hypothesis matters. The first publication of [the gap lemma](gap.md) overstated the image version of (3).

More generally at any fixed $`a\gt1`$ replace 18 by $`3(a-1)/2`$. The same selector and **one** arbitrary extracted task have total size $`O(P\log^2 P+P^{(a+1)/2})=o(P^a)`$. Constants may depend on $a$. For $`0\lt a\le1`$ every separator needs at least $`P-1`$ binary gates by [sensitivity](../l2-uniform-host/proof.md#all-scales-on-that-host), leaving at most one NOT. The checked bound excludes this for all large orders under its premises.

Stopping at depth $d$ leaves $`k-d`$ NOTs. Even the normalized order available to a repeated order-based lower bound obeys

```math
 \frac{n}{2^{k-d}}\le \frac{L}{3\cdot2^k}+\frac{8}{3\cdot2^{k-d}} .
```

This is an upper bound on this parameter, without an upper bound on arbitrary continuation cost at an intermediate stage.

## Where the argument stops

A correct circuit with the indicated producers exists without a size bound. Feed the DNF of all host rows through the majority wrappers, which share every producer. It accepts the entire upward closure and rejects the downward closure by odd charge. On fixing any one NOT against its actual bit, the wrapper forces an error on some promised input, since every final bin contains a weight of both kinds. The unrestricted-size example can be simplified by deleting the machinery. **The producer DAG is cheap. No cheap continuation on the whole promise is proved.**

To isolate the gap, consider circuits with precisely this prefix network supplying all $k$ NOTs and otherwise arbitrary monotone gates. A separator of size $s$ gives, for each final bin including its attached tail, a monotone separator of all promised inputs in that bin of size at most $`s-k`$ by fixing the NOTs. Conversely monotone solutions for all these bins can be gated by the live flags and ORed at additional cost at most $`2Q`$ beyond their combined cost and the selector. Shared computation can be retained. This is the relevant weight-interval question. A small solution on one product inside a comparison says little about all the other inputs in its bin.

Consequently a universal inference from **the producer network, (4) and the minimum cost of one decoded source or image** cannot force the desired lower bound by demanding an individually expensive final task for every cheap network. The same applies to a procedure that varies the maps arbitrarily while keeping these final conditions. Proving that an inexpensive correct continuation itself prevents this network, using the joint constraints across many images, exploiting internal gates, or abandoning full-product labels are different possibilities. The estimates do not bound $`K_a`$ from above, nor do they rule out a better lower bound against unrestricted redesign.
