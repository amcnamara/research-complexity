# One product for a growing number of prescribed laws

**RANDOM · [saving](../../../../../../OBLIGATIONS.md) · candidate.** Yes. For a polynomial number of lists, polynomial loss suffices. The argument keeps one exact output and allows new positive circuits on all raw inputs.

## Decision

For a nonconstant total increasing bit $h$ on $m$ raw inputs write $`M=S_0(h)`$ and $`s=S_1(h)`$ for the minimum exact sizes with zero and at most one NOT. Charge every binary AND and OR and unary NOT including input complements once, with constants, wires, depth, inputs and fan-out free. Write $`d=m+1`$.

Prescribe $t$ lists of positive tests with nonnegative weights. Test $P$ has price $`s+1+S_0(P)`$ per unit weight. Write $`T_i`$ for total price in list $i$. On every minimal winner versus maximal loser each list has weighted winner-minus-loser gap $`g_i\ge1`$. Let $`B_i`$ be its weight on answers zero and one respectively. For $`b\ge1`$ let $R$ be the largest minimum gate count of a positive separator on a product with $`B_i\gt b g_i`$ everywhere for **every list**, zero if no such nonempty product exists. Each separator needs to work only on its own two sides.

The [simultaneous bound (6)](proof.md#statement) is

```math
M\le O(d^{26}t^6)\left((1+b)\sum_{i=1}^t T_i+R\right).
```

This gives a fixed degree at most 32 for $`1\le t\le m`$. The [earlier iteration (15)](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/result.md#a-common-product-for-several-prescribed-solutions) had a factor growing exponentially in $t$. For polynomially bounded $`b,t`$, a superpolynomial ratio $`M/\sum_i T_i`$ along a sequence now forces **one** product with every indicated strict reversal and positive price at least $`\Omega(M/(d^{26}t^6))`$ eventually. The product can depend on the prescribed lists.

## How the proof avoids iterating through the lists

1. Give each pair failing the joint condition one witnessing list. In that list direct the edge toward the point farther from the score midpoint. [Two scales of sampled counts](neighbors.md) provide shared wires. With $`O(d^3)`$ extra gates in that list, any selected center can correct all its outgoing neighbors without harming any point of the opposite label.
2. By the [small hard set argument](proof.md#two-existing-ingredients), to contradict a large minimum it suffices to classify $`O(dk)`$ chosen points at a smaller budget $k$. Remove large outgoing neighborhoods, reserving one correction for each. With cutoff $`O(td^4)`$ the total marginal charge is at most $`k/4`$.
3. [Color the remaining points](proof.md#handling-small-out-degree-with-two-lists) so a point typically has distinct colors on its outgoing neighbors. Fix both endpoint colors. Group each side according to the one outgoing list it sees at the opposite color, or absence. On any product of two such groups, choosing at most two indices suffices to witness every failed pair. Use the earlier constant-length bound here. Majority over colorings restores all residual labels, and the reserved corrections are attached just once.

## What the quantifiers permit

* [Pooling fails](examples.md#every-mixture-can-hide-the-missing-list) even on a total bit. Three lists have no jointly eligible pair, yet every nonnegative nonzero mixture has an eligible product requiring the original base price. An exact atom is fully charged. A [different diagonal example](examples.md#counts-alone-can-require-exponentially-many-product-answers) defeats arbitrary decoders restricted to one prescribed count per list and robust product replies. Its full bit is cheap. Neither control supplies a total counterexample.
* The promise version of (6) bounds only the separator price on the prescribed sets. On the common pivotal extrema of a list of exact one-NOT presentations of $h$, [composing the opened continuations](https://github.com/amcnamara/research-complexity/blob/20f0e560335bf052d880a734fb076fc9311af39a/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pivots.md) pays the sum of their binary sizes once more to recover the whole bit. Thus one can replace the iterated factor in the previous (15) by the polynomial here with the same additive price of extension.
* For any prescribed input-independent laws on the OR of three disjoint copies of $h$ with pointwise success $`2/3+\epsilon_i`$, $`\epsilon_i\gt0`$, at most one NOT per draw, and mean size $`u_i`$, use [the reviewed one-block cofactor](https://github.com/amcnamara/research-complexity/blob/36d2ad575bac3a57af4e7188251b2aec0bfad6ca/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-three/independent.md#one-restriction-before-seeing-the-input) **before** mixing constants. It has gap at least $`2\epsilon_i`$. Its probabilities divided by $`2\epsilon_i`$ give a list with $`T_i\le(s+1+u_i)/(2\epsilon_i)`$. The block restriction may differ by law. All copies represent the same bit on the same $m$ coordinates after relabelling. A maximum cost can replace each mean in this direction.
* With [the additional directed-score input](distribution.md), one pair of distributions chosen before the lists bounds the probability that a sampled pair fails **at least one** strict inequality by $`O(d^6)(1+b)\sum_i T_i/(M+1)`$. Separately, discarding up to one quarter of each side's mass still leaves the hard-product conclusion with three further powers of $d$ in the denominator. The product itself has no prescribed probability.

**Boundary.** A bound on $R$ linear in total test price up to length factors remains missing. A particular winner can be protected cheaply by a minterm if a fresh list can be chosen after the product. The unrestricted comparison of unit and doubled reverse penalties and the single-NOT deletion question remain open.

**Next decision.** Audit the shared strict-drop comparison and the two-stage grouping in (7). A further quantitative question is whether charging the sum of list prices permits a factor polynomial in $m$ alone for arbitrarily many prescribed lists. The degree cutoff and color groups here still depend on their number.

[Verification and attribution](checks.md) distinguish hand arguments, cited inputs, bounded tests and formal coverage.
