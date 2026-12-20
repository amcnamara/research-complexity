# Pairwise support obstructions can require arbitrarily wide replacements

MIX · i20-mix-support · Scope of [the simultaneous replacement test](i20-mix-support-panels.md), signed `ee6a6e175`. We measure the number $r$ of columns in that test, allowing any number of rows. The required width is unbounded even for pairwise competitors, with no internal numerical violation.

Fix $`t\ge1`$ and $`d=2t+1`$. A block has a site for each $t$-subset of the $d$ bit positions. A site holds a $t$-bit string. Encode a $d$-bit word by its restrictions to all the sites, ordered by increasing position within each site. Write $S$ for the encodings of even words and $T$ for those of odd words. Use any target with support exactly $S$.

* Every pair of sites sees at most $2t$ bits, so the two lists $`S,T`$ have equal projection counts. A single pairwise law or limit cannot have support exactly $S$, by multiplying the factor values over these lists.
* Two disjoint sites see $2t$ bits. These determine the remaining bit on $S$, so any function on $S$ extends to a pairwise score. There is no internal violation.
* The union $`S\cup T`$ is itself an allowed support. Enforce equality of common bits for each pair of sites. A consistent assignment decodes to a unique word because each bit appears on at least one site. In particular the uniform law on the union is in the pairwise closure.

## Exact minimum width

Every output of a successful test must decode to a word, since disagreement on an overlap would be visible in the pair totals and never occurs on input. In each individual row the decoded input and output lists match all $t$-bit marginals by the one-site condition. They match all smaller marginals by projection. At least one row changes the decoded multiset, since some output lies outside $S$.

Take the signed difference of counts in that row and discard words of weight zero. Its support size is at least $`2^{t+1}`$. For $`t=0`$ the total weight vanishes and at least two words are necessary. For the induction, split on a bit distinguishing two support words. Both parts are nonempty and all their marginals through order $`t-1`$ vanish, by including the split bit in the original marginal. Apply the induction separately to the two parts. Since at most $2r$ words occur, this proves $`r\ge2^t`$. The related minimum volume for trades is classical, see [Ghorbani, Kamali, Khosrovshahi and Krotov](https://arxiv.org/abs/1810.02296).

Equality holds. Group the lists $`S,T`$ into rows by their first $t$ decoded bits. The remaining $`t+1`$ bits run over one parity class on each side, so each row has $`2^t`$ entries. Any site misses at least one of the free bits, giving the same one-site counts within each row. Pair totals agree over the full lists as above.

Thus even $`t=2`$ produces a pairwise example outside both the two-column and the three-column tests. A proof using a fixed maximum number of columns cannot give a general exponential theorem by this criterion. The [divergence theorem](i20-mix-support-leak.md) still applies. An exponential bound for these examples would follow from the [matching-alphabet sunflower estimate](i20-mix-support-panels.md#the-combinatorial-input) with $`r=2^t`$, or could use another operation. The minimum width does not decide the actual mixture rate.

## Verification

[MarginalSize.size](i20-mix-support-size.lean) proves the lower bound on distinct binary words with nonzero signed integer weights, from a nonempty finite support and recursively vanishing totals after fixing up to $t$ bits. Repeated bit choices only give redundant or empty slices. The encoding, decoding and upper construction above are handwritten. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, prebuilt imports and `lean --trust=0 -DwarningAsError=true` reported only `propext`, `Classical.choice` and `Quot.sound`. Run from the pinned Mathlib environment with the absolute file path. No priority or class claim changes.
