# Where are the bits kept?

The [first pair](image.md) gives a sharp tradeoff. Let $`1\le b=b_N\le\log_2 N`$. For this same binary decision a machine with $`O(b)`$ bits of **finite control** and a fixed work alphabet can achieve, and in general needs,

```math
\Theta\left(\frac{N\log N}{b}\right)
```

time at length $N$. The lower bound counts work moves and holds on the same positive distribution except for exponentially small mass. A control with $q$ states costs $`\lceil\log_2 q\rceil`$ bits in this comparison. Its transition table can be arbitrary. This is a family of machines when $b$ grows. The uniform ticket model has $b=O(1)$.

## Even a prepared interval leaves a cost

Allow a different exact machine at every length, with at most $`q_N\le 2^{K b}`$ states for fixed $K$, correct on the whole binary cube of that length. Even a common initial string, arbitrarily chosen for the length in a known consecutive interval of $s_N=o(N)$ work cells, is allowed. Other cells are blank. The interval is fixed before choosing the input. The machine need not compute the preparation. The starting work position is still fixed at home.

Use [the exchange and rectangle bound (2)](image.md#a-rectangle-bound-at-any-one-cut). Set aside and snapshot the additional visited tiles meeting the prepared interval. At most $`2+s_N/w`$ more tiles are needed. The other exchanged tiles start blank. At the ordinary cut splice the two donors agree on the whole initial tape. This adds at most $`g(2w+s_N)=o(N)`$ bits for $`w=\lceil\sqrt N\rceil`$. The coefficient of the visit fields can be uniform because each state still uses $O(\log N)$ bits. Correctness outside this length and uniform generation of the tables are never used.

Let $A$ be the visit alphabet bound from that proof, including the constant extra states for a drain. Put $`h=\lfloor\log_A(N)/4\rfloor`$. Take $`D_0=\lfloor\eta N\max(1,h)\rfloor`$.

* When $`h\ge1`$, $`A^h\le N^{1/4}`$. The short fragments and visit descriptions cost $`O(\sqrt N\log^2 N)`$ bits. All exceptional and light snapshots cost $o(N)$ bits. The heavy snapshots cost at most $`g(w+D_0)/h\le g\eta N+o(N)`$.
* When $h=0$, mark every visited tile. There is no need for an exchange. Their snapshots cost at most $`gwV\le g(w+D_0)`$ and the visit descriptions cost $o(N)$.

Choose $`g\eta\lt1/32`$. In both cases the rectangle description costs at most $N/16$ bits eventually. The same diagonal gives the same exponentially small fast fraction. Since $`\log_2 A=O(b)`$ and $`\max(1,\lfloor u\rfloor)\ge u/2`$ for $`u\ge0`$, this proves the claimed lower bound. In particular a family using only linear movement on all these words needs $`N^{\Omega(1)}`$ control states. This last conclusion applies also to a family with more than polynomially many states at some lengths, by applying the bound at the lengths with fewer than $N$ states.

## Matching upper bound with batches

For each positive integer $b$ build a machine with $`2^{O(b)}`$ states and the **same** finite work alphabet for all $b$. Use the real-time versions of the first pair. Simulate the producer on one work track, retaining up to $b$ emitted bits in control. Keep the consumer's interval on one of two other tracks, with home at the producer position at the start of the batch. Mark the consumer's head and endpoints. The other track is blank. The consumer's interval extends rightward from home and has length $`s=O(\log(N+2))`$ throughout.

1. Run up to $b$ input steps. Track the producer's signed displacement $`\delta`$ within this batch. Its magnitude is at most the actual batch length. Pause the raw input and walk back to the previous anchor.
2. Run the consumer on the buffered bits, finding its marked head first. Extend its interval if necessary. This takes $O(s+b)$ steps, including returning to the old anchor.
3. Translate the updated interval by $`\delta`$. Read consecutive chunks of at most $b$ cells, erasing them as they are read. Buffer the chunk with its head and endpoint marks in control. Walk to the corresponding shifted start and write it on the other track, then walk to the next old chunk. The displacement, cursor within the chunk, remaining input and chunk contents take $O(b)$ bits together. Overlaps are harmless because the destination track starts blank. Each chunk costs $O(b)$ steps, hence $`O(b\lceil s/b\rceil)=O(s+b)`$ in all. Find the new home by a scan and switch track roles. This leaves no old contents. At a left wall the destination starts at the valid new producer position.

Supply the marker once after processing all bits, and return one decision. With $`\lceil N/b\rceil`$ nonempty batches this costs $`O(N+(1+N/b)\log(N+2))`$ for the stated range of $b$. All finite-control buffers have a bounded size for each machine. Neither the number of work symbols nor a hardware shift instruction grows. The [chunk replay](price.py) checks both signs, overlaps, short final chunks and clearing.

## A sharp boundary for a small consumer

If a uniform producer has linear time and a uniform deterministic consumer uses a bounded number of work cells, its reachable control and tape contents fit in fixed finite control. Running it at each emission and at the marker pays the sum of the two times up to a constant factor. More generally keeping a consumer interval of $s$ cells with the producer gives $`O((1+T_F)(1+s)+T_D)`$ for the ray convention here. Copy the interval at each displacement and walk to and from its head for each invocation. The number of batches of emitted bits is at most $T_F$. This includes a late stream.

For a fixed deterministic total consumer without supplied length, a **worst-case** span $`s(n)=o(\log n)`$ on all words of length $n$ already implies bounded span. For each attainable span $r$ take a shortest input reaching $r$ distinct work cells, up to the first such visit. At first arrival at each input position before that visit, before inspecting the new symbol, record the state, work head relative to home, whole work tape and the endpoints of the interval visited so far. No two of these records can agree. Otherwise one could remove the intervening input and continue at the later position on a shorter word. Matching endpoints ensure the same span is attained. All cells touched are within distance $r$ of home. There are $`2^{O(r)}`$ such configurations. The shortest input can end immediately after the last bit inspected or consumed, so has length $`n_r\le 2^{O(r)}`$. Unbounded $r$ would imply unbounded $`n_r`$ by totality, contradicting the worst-case assumption.

Even just on the reachable messages of the first producer, any fixed deterministic exact consumer must visit $`\Omega(\log N)`$ cells in the worst case at each sufficiently large length. For each $N$ compile its bounded configurations on reachable runs into control, rejecting on overflow. With span $s$ this takes $`2^{O(1+s)}`$ states. Simulate each pause and each virtual work action in control, leaving the physical producer head stationary. The resulting family would use linear work motion, so the state lower bound forces $`s=\Omega(\log N)`$. This argument does not require the alternative consumer to be fast. The [counter generator](image.md#the-consumer) attains both the span bound and linear standalone time.

## What a freely supplied list would buy

For the first pair the unique accepted word has a description of $O(\log N)$ bits including length. A uniform generator supplies a bit per step with logarithmic work span. No search for the word is needed. Still, a description initially on the ordinary tape, even greatly expanded within $o(N)$ consecutive cells, leaves the movement lower bound. A separate sequential reader positioned on the full expected word can compare in linear time, because it has an independent head. For a fixed length, $O(N)$ control states can also compare against the unique word directly by recording the position and mismatch flag. This uses a length-specific transition table. Its logarithmic number of bits **in control** is of the optimal order here.

For the [two-output pair](two.md), the single advice bit $p(N)$ already permits a linear uniform procedure with that bit supplied. Copy it to finite control and run the producer, comparing the last bit. The obstruction in that proof uses consistency at different lengths. No such advice distinguishes the first pair for free.

## Same cut matrices, different costs

Keep exactly the first producer $F$. Replace its consumer by the regular test for $`0^*`$ and call the resulting decision $E$. For every raw input $z$ of length $N$,

```math
D(F(z))=E(z\mathbin{\oplus}Y_N).
```

Indeed the mask changes only tag bits. The stack and every error test are unchanged. Any error forces rejection in both versions at the same fourth bit of a token. With no error the first comparison requires exactly the tags that become zeros after masking, including any incomplete token. The test $E$ takes linear time and has the same singleton image count at every length. Even the whole target YES catalogue has the same cardinality.

The bijection commutes with **every** assembly that takes each bit from its original position in some donor of that length. Hence it preserves all coordinate partitions, orders of positions, sizes of projections, Hamming distances, possible products inside the language and cut matrices up to row and column renamings. Push forward any source law with the same bijection. Any lower-bound statistic invariant under these flips, sound up to constant factors for both decisions, is at most linear here. This statement concerns the invariant itself. Physical histories on the tape are additional information, and [the exchange](image.md#the-exchange) moves bits to **different** positions. The mask is uniformly streamable by the same real-time counter, so even having that generator in isolation does not make applying it free.

To separate positive image size from the full target size, one may instead enlarge the first consumer's accepting language to include every word with third bit one. The producer's third bit is always zero when present, since no error is tested until bit four. Thus for $`N\ge3`$ the target now has $`1+2^{N-1}`$ members but the decision and the singleton positive image are unchanged.
