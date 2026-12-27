# When each stored position has its own tags

What if the literal is stored next to arbitrary fixed background data? Keep the [marker cut](motion.md#consecutive-literal-rows-force-repeated-movement). Allow the two symbols encoding a bit to vary at **every position**, so a second track can carry an arbitrary fixed comparison word. Here the ordered strips, orientations and bit encodings are fixed over the profile. Take at most a fixed constant number of copies per row. As in the movement proof, on a particular rejection at most $`\epsilon D`$ actual literals may pin arrival, state, head and the initial contents of the exterior cells used. Choose $`\epsilon`$ sufficiently small.

* A pointwise $`\Omega(DL)`$ conclusion can fail, even for one copy and zero pins.
* Nevertheless, on all but a $`2^{-\Omega(D)}`$ fraction of **all arrangements of the profile**, every NO satisfying these hypotheses for the fixed machine and layout still needs $`\Omega(DL)`$ subsequent moves. The exceptional set can depend on that machine and layout. There is no division by a potentially tiny fraction of NOs. On a high-entropy profile with $`E\ge D+\eta D`$ for fixed $`\eta\gt0`$, the same exponential estimate holds among the NOs by the catalogue bound.

## A special rejection in one sweep

For each profile containing negatives, consider the first genuine NO in that profile in binary order. This definition is independent of which mask arrived. Use the [normalized recovery](recovery.md) and, while still holding the last predicted letter, allow unrestricted finite preprocessing to obtain this comparison mask from the profile and planting alone. Its existence and computability follow from finite full-domain decision. The case of no negative can be flagged separately. All preprocessing is charged and may be extremely large. No advice or additional input access is required.

Clean up, putting one target bit on a second track alongside each actual mask bit. Use one contiguous array in row order, delimited at the ends. Retain the profile and canonical data separately as before. At verified length a single pass comparing the tracks suffices for a sound rejection on the designated target. It costs $O(D)$ steps and moves. On mismatch leave ordinary exact decision available. Preserve the prefix across a length error. Here the control and added data at the cut are fixed throughout the slice. A linear cost in $D$ is necessary by [the literal access argument](motion.md#literal-observations-in-any-order). This example gives no cheap preprocessing or fast recognition guarantee for the particular jointly selected negatives.

## A restriction on every escape

Use the same common shift and block width $w$ as in [the block estimate](blocks.md#a-circuit-estimate-for-block-replacements). Number the copies within each row. Record visits per copy in that order, including empty lists, the within-block pins and their values, and the weight. The layout determines all codes at the given block. Take the small constants $`\rho,\delta`$ in [the visit proof](motion.md#preserve-all-visits-to-one-logical-block) smaller if necessary so that for any block there are at most $`2^{L/8}`$ possible records with at most $`\rho w`$ pins and fewer than $`\delta L`$ boundary crossings. The extra separators cost only a constant here. As in that proof take $`\epsilon=\rho/2^{10}`$.

For a given block of weight $v$ and one such record, let $A$ consist of the logical words of length $w$ of weight $v$ respecting its pins and admitting all its local visits **using that block's own codes**. Call this set sparse if

```math
|A|\lt 2^{-L/4}\binom wv .
```

For each shift, keep the endpoint exceptions, the blocks with too many pins, those with many crossings and those admitting only a sparse set under the actual record. All remaining blocks can simultaneously use a common dictionary of at most $`2^{L/2}`$ words. Indeed draw $`\lceil L^2 2^{L/4}\rceil`$ uniform words at each weight from zero to $w$. Each required set is missed with probability at most $`\exp(-L^2)`$. There are $O(S)$ blocks, so some list hits them all, and the size fits eventually. One need only hit the sets on this run and shift.

Replay using a representative from the intersection for each replaced block. The weight, pins, visits and verdict are unchanged. The circuit estimate forces more than $`S/2^{16}`$ blocks kept. If no shift has at least $`S/2^{18}`$ sparse blocks, removing these, $`3k+2`$ endpoint exceptions and at most $`S/2^{20}`$ excess-pin blocks leaves $`\Omega(S)`$ blocks with many crossings per shift. Summing over the disjoint edge classes gives $`\Omega(DL)`$ moves again.

Thus a faster individual rejection requires some shift with $`\Omega(S)`$ blocks each admitting only a tiny fraction of the equal-weight replacements under their short records. This deterministic alternative holds even for a selected pair.

## Count how often that can happen

Draw a uniform arrangement within this fixed profile. Fix the shift and condition on the weight of **each** logical block, including wraparound. The blocks are now independent uniform words at their own weights. At a given block the union of all sparse sets over all possible short records occupies at most a $`2^{-L/8}`$ fraction, by counting records. This condition is local, even though the actual choice of record could depend on the whole computation and the pins could depend on the word. With $`B'\le M/w`$ blocks the probability of at least $`S/2^{18}`$ such occurrences is at most

```math
2^{B'}\,2^{-LS/2^{21}}=2^{-\Omega(D)}.
```

Average over the weights and union over $w$ shifts. This proves the frequency assertion. It is a hand consequence of the two covering and replay arguments. The count alone cannot be transferred to the [first qualifying pair](budgets.md#first-in-order-negatives-on-the-actual-joint-intervals).
