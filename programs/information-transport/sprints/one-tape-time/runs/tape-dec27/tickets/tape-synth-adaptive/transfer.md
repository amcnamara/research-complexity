# When can a chosen interval be used?

SYNTH · [Common NO law and price](halves.md) · [Lean checks](Adaptive.lean) · [Finite tests](check.py)

## Three ways to choose

Use $`M=2^m`$, $s=m^2$, $`L=s\log s`$ and the cube and notation of [equations (1)–(4)](halves.md). Write $`\epsilon=2^{-U/2+O(sJ)}`$ with one fixed sufficiently large error constant.

1. **One draw including the split.** For any one law on labelled safe products, its hit probability has mean at most $`\epsilon`$ on the same NO source. Randomness may be public and arbitrary, with no independence between label and product. This is the assigned price.
2. **Word known when selecting a law.** For a menu of $F$ laws fixed in advance, let $`p_i(x)`$ be their hit probabilities. The mean of $`\max_i p_i(x)`$ under the same source is at most $`F\epsilon`$, by summing. For any $`v\ge0`$, except on a fraction at most $`2^{-v}`$ of these NO words, *all* the charges are at least

```math
U/2-O(sJ)-\log F-v . \qquad (5)
```

   For one previously fixed law per half interval the loss is at most $m$ bits. Equivalently, uniform mixing over a fixed menu preserves its best probability on each word up to the factor $F$. This does not require that different donors choose the same label when using the **static** price. One law per full visit record can be a much larger menu.
3. **Word known when designing the law.** A point mass on a singleton safe rectangle succeeds with certainty. It cannot be used as a common draw for many donors merely because each donor has such a choice.

### Failure of an inference from separate prices

For a control unrelated to circuits, take four $q$-bit quarters $`A,B,C,D`$. Call a word good if $`A=B`$ or $`B=C`$. For the leading split any all-good rectangle contains at most one of the $`2^q`$ words $`(\bar i,i,i,0)`$, since a join of distinct indices loses both equalities. The bar flips every bit. For the central split use $`(i,i,\bar i,0)`$. Thus each separate price is at least $q$.

Yet $`A=B`$ is local on the leading split and $`B=C`$ local on the central split. A fair draw between those two rectangles costs one bit. The price is exactly one for these two allowed splits. The good words $`(1,0,0,0)`$ and $`(0,0,1,0)`$ cannot both lie in any one safe rectangle on either split, since a join gives $`(1,0,1,0)`$. The digits denote distinct quarter strings. The example demonstrates why counting intervals or taking the maximum of the separate lower bounds cannot replace a common distribution. See also the [actual circuit failure of relabelling](halves.md#why-the-fixed-test-needs-repair).

## Price in the receiving tape record

The [one-buffer model and equations (4)–(5)](../tape-online-sparse/replay.md#charging-the-actual-words) at `6549f53351c246de754a2a2cc4263d57e279dc9e` use a pausable one-way input of pairs, a permanent marker, one initially blank two-way work tape, local private choices and one delayed verdict. An invisible append-only word returns a stateless bit and is erased on submission. Here $M$ is a submitted truth-table length, distinct from the input length in pairs $n$. Grant the receiving pasting argument. Its use of soundness permits ambiguity.

* A name denotes one pending submission across visits. The lengths written by successive visits determine the positions of the two donors. Repeated visits of each donor are united. On the [ring](../tape-online-ring/links.md#one-charge-per-distinct-submission) at `768fc7e4b81bc92cd2b5f4507e4d6cb6cc6617cd` the live links for the same slot and submission play this role. Each erasure and rebuild starts fresh. The positions can interleave. Apply (1) to a name here only when the actual partition is of the stated kind.
* If the lengths and owners are recorded, the extra **description** cost of the split is zero. Otherwise an interval start in $`\{0,\ldots,M/2\}`$ takes $`\lceil\log(M/2+1)\rceil\le m`$ bits, plus at most one orientation bit. For just the two designated splits use one selection bit. This describes the positions given the length. It does not replace the rest of the crossing data. A record refined by $F$ possible labels adds at most $`\log F`$ to the log count, or one can use a common draw matching the recorded label with probability $`1/F`$ and condition on a match. Use the loss once. The existing record needs neither extra payment.
* On a fixed record the rectangle must be safe **on the actual partition**. The two genuine NO words in the quarter example show why an unconditioned mixture across partitions can retain a pair with the wrong joined answer. Different paths may use different visits. Counting only matching labels leaves products on which mixing owners preserves the reply. With one law fixed per name for that record, independent draws across names give the sum of actual negative log probabilities. A single name is charged once. The same argument cannot sum copies of that charge over all possible boundaries, or infer independence of the submitted words.
* These draws count paths. The machine has no extra sampler, means to inspect the pending word, or instruction for moving the split. Appending an $M$-bit word already takes $M$ append operations. Crossings, elapsed transitions and any rotations stay charged as in the receiving model. There is no extra work displacement just from this bound on the weight of a cover.

The worst-word obstruction rules out a logarithmic guarantee from choosing a moving half alone. It does not guarantee that a particular record retains the source of (4). A record can already narrow the donors to one rectangle. [ONLINE's separate packing](../tape-online-ring/receipt.md#imported-bound-and-literal-placement) at `cb5528ff652497973cbef38ee0b4f3077b6163a5` puts payloads at matching offsets in two halves. Those offsets are also paired at distance $M/2$. The geometric check applies to a single such word, even with that contiguous placement. Its threshold, multiple submissions, parity cylinder and simultaneous path analysis are separate. None are assumed here.

The same static calculation would apply to private accepting choices and to a trie with free transitions. It charges no update against early guesses, stationary reuse or a late decision. It gives no additional lower bound against nondeterministic guess and verification. Even on one deterministic history, charging physical time would require an argument forcing a costly restriction and actual movement on that history.
