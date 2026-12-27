# An early selector and one verified guess from blank

The header convention affects this comparison. Use the [exact two equality tests](joint.md), no length advice, one answer, and count all steps starting with blank work tape, including format checking. Write $`N`$ for actual input length.

| Allowed headers | Selector before the interleaving | Selector at the end with one binary guess |
|---|---|---|
| Every even $`m\ge2`$, evaluating in particular at powers of two | $`O(N+1)`$ | $`O(N+1)`$ on both paths |
| Only $`m=2^d`$ for $`d\ge1`$, rejecting every other header | $`O(1+N\log(2+N))`$ | $`O(1+N\log(2+N))`$ on both paths |

In the second row the extra factor is necessary even on typical common positives. Both rows evade the near-quadratic movement cost of an exact deterministic late decision. The first row also suffices under a promise restricting the tested header sizes to powers of two.

## Traversals

Use the early format $`1^m0\,b\,D`$, or the original format with a binary guess made just after the delimiter. In a rightward sweep mark one cell per pair of header ones. Reject missing delimiters, odd counts and an empty header. Mark both ends of the $`m/2`$ cells, allowing the marks to coincide. In the strict version also count the pairs while marking them. A low-end-first binary counter on a separate track can be incremented and moved bodily one cell to the right per pair in $`O(\log(2+N))`$ steps by local sweeps. Test that it has exactly one nonzero digit. Erase it and return to the first cell with the input held. Keep the early or guessed bit in control.

* For zero, on one sweep store $`x_{2j},x_{2j+1}`$ in the two fields of cell $`j`$, consuming and ignoring each intervening $`z`$ bit.
* For one, fill the first field with $`z_j`$, return, then the second with $`z_{j+m/2}`$, consuming and ignoring the $`x`$ bits. These are the two fields destined for $`y_{2j},y_{2j+1}`$.
* Return and compare the fields to the next two bits per cell in order, retaining a failure flag. Require each prescribed bit. For a guess require one final selector matching the guess. Require the marker immediately afterward. Drain on failure if necessary and accept exactly on success.

Every traversal after marking is linear. The wrong guess always fails and exactly one branch checks the correct test on every well-formed input. In particular, on a common positive the two accepting histories for different selectors can have different states at first exposure of the selector. This is the use of determinism that the joint proof needs. A free transition to a state naming the full prefix would also avoid the movement cost.

## Why the strict format costs more

**Claim.** For either position of the selector and for each fixed value of it, a sound local nondeterministic recognizer of the strict language from blank requires $`\Omega_M(N\log N)`$ unit work moves on **every accepting path** for all but $`2^{-\Omega(m)}`$ of the common seeds, at every sufficiently large admissible length. This includes the early deterministic and one-guess controls. We use soundness across lengths, which the main theorem never needs.

Use the [SYNTH duplication lemma and active tile estimate](../tape-synth-image/two.md#which-tiles-can-advance-the-input) at `e8cbc48e85d8e037f7a3e2b7866b9411e94225e5`. For clarity, after stationary draining record at a work edge each crossing direction, post-state and newly exposed symbol, including the marker. There are $`K=6q`$ choices per crossing for $`q`$ normalized states. Omit cursor counts in this record alone.

If two edges on one side of home have identical lists, let $`a`$ be the near edge, $`b'`$ the far one. The strip between them contributes $`s`$ ordinary input advances, charged to the old cell. For an accepting path $`P`$, start with $`Q=P`$. Splice the inside visits of $`P`$ at $`b'`$ with the outside visits of $`Q`$ at $`a`$, translating the latter to the far boundary. Both sides start blank and preserve their own writes. The alternating visits match in control and newly exposed symbol, with the same terminal side. Concatenate the consumed strings in the new order. A visit that only pauses sees its required symbol by the boundary matches. Once the marker appears it persists. Thus these visits form an accepting path on a word longer than the input of $`Q`$ by $`s`$. The inside of $`a`$ remains that of $`P`$, including its crossing list. Replace $`Q`$ by the result and repeat. The possible accepted lengths $`4\cdot2^d+2`$ contain no infinite arithmetic progression with positive difference, so $`s=0`$. This argument does not require that a deletion of a silent region preserve the order of all other visits.

For $`w=\lceil\sqrt N\rceil`$ tile the tape as in the main proof. A path of cost at most $`T=\lfloor\epsilon N\log N\rfloor`$ has an offset with at most $`V=1+\lfloor T/w\rfloor`$ visits. Call a tile active if it owns an input advance anywhere. On either side of home the inward edges of active tiles have distinct crossing lists. The nearer active tile supplies at least one advance inside the strip between two such edges. For $`h=\lfloor(\log_K N)/4\rfloor`$, the number $`B`$ of active tiles therefore satisfies

```math
B\le 1+V/h+4K^h .
```

Indeed at most $`V/h`$ edges have lists longer than $`h`$. Count the shorter nonempty lists separately on both sides and allow the home tile.

Now restore all cursor and visit fields from [paired replay](joint.md#one-pair-of-records) on this **one path**. Mark the cut just after the interleaving as a visit boundary, with state, work position and exposed symbol. Save the contents at that cut of every active tile. Activity follows from the record. The number of bits is at most

```math
O_M((V+1)\log(2+N))+gw B
\le (4g\log K+o(1))\epsilon N+o(N).
```

If two seeds have the same record, use the first donor on active tiles up to the cut and the second donor everywhere else. The cut snapshots authorize every donor change. Inactive tiles use the second donor throughout and never advance. This handles arbitrary local choices on them. The [same boundary argument](../tape-synth-image/image.md#a-rectangle-bound-at-any-one-cut) at `402e006fdf7cf0a9ff43e3d463764d06d563577d` gives an accepting path with the first interleaving and the second $`y`$. For either fixed selector that forces the two seeds equal. Taking $`\epsilon=1/(128g\log K)`$ gives fewer than $`m/2`$ bits eventually. Padding the encodings to a common length or summing over all shorter lengths gives the claimed exceptional fraction.

This is a direct use of the published sprint arguments. [Pighizzini, 2009 preprint, pp. 4–5](https://arxiv.org/pdf/0905.1271#page=5) presents the classical cut-and-paste at a boundary of an off-line input tape. Here the crossing list belongs to the separate work tape, and the symbols exposed on a pausable input matter.

## Replay

Run `python3 -B controls.py`. For each syntax the finite traversal logic checks 32,767 binary inputs through length 14, 8,320 formatted tails at $`m=2,4`$ and 10,920 shared seed and selector cases through even $`m=12`$, with single-test corruptions, omissions and extra input. The movement, counter implementation, duplication and asymptotics are hand proofs.
