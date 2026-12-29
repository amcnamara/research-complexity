# What survives arbitrary signed preprocessing on the true branch

Take the **same single live fiber** in [the smaller-order comparison](transfer.md#freeze-exactly-what-was-purchased) with the [improved order](mixing.md#charge-the-larger-pattern). Include every setting of the column permissions in the common weight subinterval used by (17). Both signs are prescribed there. A full separator or a signed continuation correct even just there may have an arbitrary network of NOT producers. The following price uses their **actual** words. It requires no information about a minimizing sequence.

## An interval on which a fixed substitution works

Let $m$ count NOTs in topological order, and $s$ count binary gates in that computation. Include all signed data producers that have to be run. Separately computed positive auxiliaries with the flags fixed may still be charged as in (16). At a tested input $x$, let $`b(x)`$ be the actual word of NOT **inputs**, in lexicographic order with the first bit most significant. Cut every NOT and write $`H(x,z)`$ for the final positive-gate replay with bit $`z_i`$ replacing that NOT output at **all** its uses. The actual answer is $`H(x,\overline{b(x)})`$. An interval of attained words is good if there is **one** constant vector $z$ such that this replay answers correctly on every tested input in the interval. It need not reproduce any intermediate wire.

Let $D$ be the minimum number of consecutive good intervals partitioning the ordered list of attained words on the whole fiber. There is always such a partition, since any singleton word works with its actual complemented word. This minimum can be used nonuniformly. The interval endpoints and the fixed substitutions are constants of the design. No advice about the actual input is supplied.

At $`h=\lceil\log_2 D\rceil`$, let $`s_1`$ count binary gates both downstream of a NOT and upstream of a NOT. One can make the decision on the fiber with $h$ NOTs and binary cost at most

```math
 s+h s_1+O\big((m+1)(D+h)\big) .                                 \qquad (21)
```

**Comparison.** Test $`b(x)\ge y`$ for a target word $y$ with its complemented bits available. Make a pass using $`\bar y`$ in place of all NOT outputs, and let $`v_i`$ be the resulting producers. Fold from the end, starting with one. At step $i$, for tail $t$, use

```math
 (v_i\land t)\lor((v_i\lor t)\land\bar y_i).
```

For $`v_i=y_i`$ this passes the tail. At the first unequal bit, in forward order, the producer is still true to the original circuit and forces the correct answer. This also proves correctness on equality. The calculation is the [earlier comparison fold](../l3-merge/merge.md#inner-comparison) with one target. In particular it does not assume the producer itself has a short positive description under some supplied transcript.

Pad the list of intervals to a complete binary tree. At a node compare with the least word of the right half, using constant false for an empty right half. At each depth the current node flags supply the target's complemented bits by OR over the relevant nodes. There is just **one pass** at the depth. Mask out a missing right half. The outcome and its single negation give the next flags by positive gates. At the leaf recover the chosen substitution by OR of flags for its one entries. Then run the final positive replay. An interval cut falling in a gap of unattained words is harmless.

All binary ancestors of NOTs with no upstream NOT have the same ordinary value in every pass and can be computed once. Downstream gates feeding no NOT are needed only for the final replay. The other gates cost $h$ additional copies of $`s_1`$. The folds use $`4mh`$ gates, and supplying targets, flags, masks and final replacements costs $`O((m+1)D)`$ since the tree has fewer than $`4D`$ nodes. This proves (21) including shared raw gates. It also covers $`D=1`$ by using just the final replay.

## How one sign can suffice

With at most $B$ distinct words **on negatives only**, use those singleton words and the intervening intervals. Intervals containing only positives work with all ones by monotonicity of the replay. Thus $`D\le 2B+1`$. The reverse sign uses all zeros. The analogous statement about a single negative chain would not bound the number on the fiber.

Here is a more flexible sufficient condition. For an interval $I$ let $`z^+(I)`$ be the coordinatewise OR of the actual NOT outputs on all tested words in it. Suppose $B$ intervals, possibly overlapping, certify the negatives in the following sense. Each negative $x$ has some $I$ containing $`b(x)`$ with $`H(x,z^+(I))=0`$. Other negatives in that interval need not have this certificate. Split at all starts and just after all ends. On any resulting nonempty cell $J$ take $`z^+(J)`$. This dominates the actual output bits for every positive there. At any negative certified by $I$ we have $`J\subseteq I`$ and the replay is bounded above by the certifying replay. Hence again $`D\le2B+1`$. The dual uses coordinatewise AND for positive certificates. A prefix with all unspecified NOT outputs set to one is an admissible negative certificate when that replay rejects. This follows by the same domination, since a prefix is an interval.

Conversely take any minimum partition. The union of each consecutive pair is bad, since otherwise those two could be merged. Pair disjointly from the beginning. This gives $`\lfloor D/2\rfloor`$ disjoint intervals, each containing **both signs** and admitting no single constant replacement. On each such interval its OR replay must turn some negative positive, and its AND replay some positive negative. Each erroneous combination needs at most $m$ contributing words besides the tested word, by choosing one contributor per coordinate. This is stronger than counting distinct histories that could all be replaced in common.

## Price and scope

Apply the one-copy padding of (17) after (21). At receiving length $`p=\Theta(P/\ell^2)`$ the resulting full separator uses

```math
 \begin{aligned}
 k_{\rm new}&\le\ell_p-\log_2 u+\lceil\log_2 D\rceil+O_C(1),\\[0pt]
 S_{\rm new}&\le s+h s_1+O_C\left(P^7+p^2+(m+1)(D+h)\right).
 \end{aligned}                                                   \qquad (22)
```

Reproducing all fixed-flag positive auxiliaries, where needed, is included. The compressed search runs **after** selecting the dummy inputs. The old word on these inputs need not increase across dummy changes, so the two NOT costs have been added. If $`D=o(u)`$ this gives an unbounded saving of $`\log_2(u/D)-O_C(1)`$ even when all earlier NOT inputs were redesigned. At $`u=\Theta(\ell)`$, $`D=O(\sqrt\ell)`$ suffices for halfway and $`D=O(1)`$ for the upper endpoint. At $`u=\Theta(\sqrt\ell)`$, $`D=O(1)`$ suffices for halfway.

For the literal smaller cap it suffices that $`s+h s_1+(m+1)(D+h)=o(P^8/\ell^{16})`$. In particular this holds at any fixed supplying degree strictly below eight for $`D=O(u)`$. At a bare $`P^8`$ the implication holds at every fixed receiving degree strictly above eight. It holds on all orders or on a supplying subsequence with the same distinctions as (17). Thus excluding any unbounded gain even on a subsequence at a qualifying receiving degree would require $`D=\Omega(u)`$, hence linearly many disjoint bad intervals, **on these fibers** for every qualifying implementation. This is a conditional necessity. The existence of one such implementation with $`D=o(u)`$ is open.

[SPREAD's grid](../l3-spread/grid.md#monotone-queries-from-one-pass) at `f7c8aa470d11cd1dd699d990f23a11284ce563eb` also compares a re-encoding on actual words using a positive pass. Here the changing resource is the number of intervals admitting a common fixed substitution on one true live fiber. A circuit minimized first is allowed in (21), with its actual $`s_1`$. The transformed circuit must still pay for all the comparisons. No universal short-prefix gain at fresh minima or inference of a constant palette from gross gate size is used.
