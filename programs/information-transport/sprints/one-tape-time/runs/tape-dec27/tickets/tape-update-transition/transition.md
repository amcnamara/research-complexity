# How much can one free lookup read?

**UPDATE · candidate hand proof.** On a sparse family the cost of moving the work head grows as the span of a free lookup shrinks. Keeping one tape and limiting the reads of a lookup to a walk of bounded span suffices to exceed the [disjoint-list ceiling](../tape-update/ceiling.md). For the same family there is a matching implementation over a range of spans. If a single lookup can inspect a whole stored input, one final scan decides any language at that length.

## Resource and common past

Use a pausable one-way input with permanent end marker, a two-way work tape with at most $`2^g`$ symbols for **fixed** $g$, one work head, and a fixed finite number of ordinary states. A step observes the current state and both scanned symbols, changes the state, writes the scanned work cell and moves the work head by at most one. It may advance the input by one bit. Charge $T$ unit **work-head moves** through the sole final answer. All pauses and late work are allowed. Neither time nor head coordinates are supplied as observations.

Grant a finite menu of additional commands. Each has a direction and a length $`1\le a\le b`$, fixed for the input length. Starting at the current work cell, read the $a$ consecutive cells in order by unit steps with the input paused. At the far end apply an arbitrary length-dependent function, free of charge. Its only arguments are the command, starting ordinary state, paused input symbol and the $a$ observed symbols in order. It produces $a$ replacement symbols and an ordinary state. Write the symbols in reverse traversal order on the return walk and end at the start with all private scratch erased. There is no input advance or termination during a command. Both walks count. The menu size and ordinary control size stay bounded even if the tables grow.

In particular the name of an interval at an ordinary input cut can be taken to be the ordered contents of its cells, ordinary state and relative head location. New symbols are determined by the reads just specified and ordinary steps. Any coding of this view used by the computation must be implemented by those operations. No extra field persists between commands. Overlapping views agree at every physical cell not written in between, even when the coordinate relative to the head changes. A free change of a remote copy at a new cut would violate this constraint. A machine can omit the commands altogether.

Fix a prefix. Just after advancing past it, **before any test of the next bit**, give one arbitrary prepared configuration for free, including head position, copies, advice on the length and the entire initial tape. This configuration serves **every** suffix of the given length, including illegal continuations. A deterministic machine has the same property at each subsequent common past. The prefix may be encoded in any way and the lower bound is uniform over all such encodings. The decision must be exact on the entire suffix space.

## The family and price

Use binary logarithms. For integers $`\ell\to\infty`$ put

```math
B=3\ell,\qquad q=2^B,\qquad k=2^\ell,\qquad
K=kB,\qquad N=qB .
```

In a fixed order of the $q$ elements of $`\mathbb F_q`$, write the values of a polynomial of degree below $k$, each in $B$ bits in a fixed basis. Accept exactly these $N$-bit words. Fix **any** first $`k/2`$ symbols as the free prefix. Put $`n=N-K/2`$ and choose a uniformly random legal continuation.

**Claim.** For every such machine, for all sufficiently large $`\ell`$, with probability at least $`1-N^{-10}`$,

```math
T\ \ge\ c_g\,\frac{NK}{B+b}\qquad(1\le b\le K).
\qquad (1)
```

Here the positive constant can also depend on the fixed control and menu bounds. The law is fixed before the machine. The exceptional words can depend on the machine and configuration. The proof even excludes short accepting paths of a sound local nondeterministic continuation from this **same** starting configuration. Soundness means all its acceptances are legal. No common running-time limit is imposed on other paths.

For $`2B\le b\le K`$ a deterministic implementation with a constant number of tracks takes $`O(NK/b)`$ moves and elementary steps on **all** suffixes, counting the two traversals of every command and unit cost per table application. This matches (1) in order. For $`b=o(K)`$ movement alone is superlinear. Below $`2B`$ no matching implementation is claimed.

**Comparison.** Evaluation on any $k$ distinct points is a bijection since a nonzero polynomial of degree below $k$ has fewer than $k$ roots and the domain and range both have size $`q^k`$. Thus the full log catalogue size is $K$, the conditional one is $`K/2`$, and $`K^2/N=B/k\to0`$. The [earlier score](../tape-update/ceiling.md#if-the-list-covers-only-possible-next-blocks) allows disjoint intervals, independent past-to-name maps, miss prices bounded by name widths, and list capacities covering the maximum number of distinct next words per live past. Some predictor simultaneously costs at most $`N+K^2`$ on every full word, or $`n+(K/2)^2`$ after the cut. That score cannot certify the superlinear cost in (1). Neither a runtime upper bound nor a simulation follows from the predictor. The additional evidence here is a sequence of reads and local updates on one tape.

## One record with many input bits

Two facts hold after the free prefix.

1. Any set of at most $`k/2`$ remaining symbols has a uniform joint law. Complete their positions and the prefix to $k$ positions and use the bijection above.
2. Two distinct legal suffixes differ in at least $`q-k+1`$ bit positions, since they differ on that many evaluation points and agree on the prefix.

Let $`h=K/16`$ and $`w=\lfloor h/(64g)\rfloor`$, both integral and positive for sufficiently large parameters. In particular $`h\lt q-k+1`$. Drain any early acceptance through the remaining input with the work head stationary before halting on the marker. This preserves the answer and $T$.

Expand each command into local steps. Its private state fits in $`p=Db`$ bits for a fixed integer $D$. Store the observed string, then the replacement string, the direction, command, phase and a counter. An arbitrary transition on this finite state at the turn implements the free function. The state is short (ordinary) at the initial cut, immediately after each input advance and at halt. An arbitrarily long stall does not supply storage. The same proof allows local nondeterministic transitions subject to these state bounds.

Consider an accepting path with $`T\le N^2`$. Partition the work tape into tiles of $w$ cells, using the starting head as origin. Among the $w$ shifts choose one with a number $`X\le T/w`$ of crossings between tiles. Each unit move crosses a boundary for exactly one shift. Assign each transition to the tile of the **old** work cell, including a step that exits.

In each tile separately take the local sequence of assigned transitions. Split it after every $h$ input advances there, leaving a last shorter part if any transitions remain. Call each nonempty part a window. In a window a visit is a maximal contiguous stretch in global time. Keep all zero-advance visits. The number $F$ of splits with a subsequent part is at most $`n/h`$. There are at most $`1+X+F`$ visits in total, since every break is a crossing or a split. If an advance completes a part and crosses a boundary simultaneously, the advancing step belongs to the old tile and old part.

Use one binary record per window.

* Give the shift, tile location relative to the initial head, number of visits and flags for an earlier or later part on the tile.
* In order give the two endpoints of each visit, just before its first step and just after its last. Include head position, state **including private scratch**, number of consumed suffix bits and current input symbol or marker. Include start and halt flags. Save no times.
* If there is an earlier part on that tile, include the whole tile immediately before this window's first visit. If there is a later one, include the whole tile just after the last visit. These snapshots cost at most $`2gwF`$ bits in total. Between consecutive local parts no other transition can write that tile.

Write $v$ for this record's number of visits, $L$ for its length, $J$ for the union of the half-open cursor intervals of the visits and $`j=|J|\le h`$. The record fixes $J$. Across all windows these sets partition the $n$ suffix positions.

**One donor suffices.** Fix two accepting paths with the same record. In the first path replace exactly those visits by the corresponding visits of the second, allowing their durations to change. Replace just the bits in $J$ by those of the second input. Entry and exit states, head locations and cursors match. The first donated visit finds the required tile either in the common preparation or in the initial snapshot. At subsequent donated visits the tile is still as the donor left it. In the gaps the first path never scans this tile. Conversely the donated steps leave all outside cells untouched. The final snapshot restores agreement if the first path will ever use the tile again. A crossing writes only on the side it leaves.

For input consistency, a segment advancing from cursor $u$ to $z$ can test positions in $`[u,z)`$ and can also test $z$ while paused. An outside segment ending at the entry to a donated visit has the same symbol there by the entry record. A donated visit ending inside the outside input has the correct symbol by its exit record. The same applies to a zero-advance visit, repeated stalls, adjacent joins and the marker. Thus each local step is legal on the mixed input. Even a command split between tiles resumes with exactly its saved contents and phase. There is no clock test. The mixed path accepts.

The mixed word differs from the first in at most $h$ bits. Soundness and distance force equality. **All realizations of this record have just one projection onto** $J$. No bound on the time of the mixed path, simultaneous donor product or conditional independence of different windows is required.

## Paying for records

For all sufficiently large $B$ take a fixed $`32B`$-bit header and $`32B`$ bits per pair of endpoints, excluding long state payloads. These widths suffice by padding. For instance, use $`5B`$ bits for a signed head or tile coordinate within $`N^2+w`$ of the origin, $`3B`$ for a cursor or shift, and $`5B`$ for the number of visits (at most $`1+N^2+n`$). The finite flags, symbol, ordinary state and indicator of private state at an endpoint fit together in $B$ bits eventually. The flags tell when to add $p$ bits and when to add a snapshot. This is an unambiguous encoding for fixed machine and length.

Every long endpoint is incident to a **genuine crossing**. An internal visit break without crossing follows an input advance, when the private state has already been erased. Global start and halt are short too. A crossing can account for at most two long endpoints, even if the local part also changes. Hence

```math
\begin{aligned}
L &\ge 32B,\qquad L\ge Bv,\\[0pt]
\sum L &\le 64B(1+X+F)+2pX+2gwF .
\end{aligned}
\qquad (2)
```

If $`X\le n/(8(64B+2p))`$, the crossing terms cost at most $`n/8`$, the snapshots at most $`n/32`$ and $`64B(1+F)=o(n)`$. Thus $`\sum L\lt n/2`$. Some record has $`2L\lt j`$.

A record this short meets at most $`j/B+2v`$ field symbols on $J$, by allowing both partial ends on every visit. By (2) this is at most $`3h/B=3k/16\lt k/2`$. For **each fixed** such record the unique pattern therefore has probability $`2^{-j}`$ under the original conditional-on-prefix law. The event of occurrence is contained in this cylinder. No conditioning on the record, speed or shift is used. All possible choices on all paths are covered by the strings themselves. The probability that any such record occurs is at most

```math
\sum_{L\ge32B}2^L2^{-2L}=2^{1-32B}\le N^{-10}.
\qquad (3)
```

Except on this set, every accepting path costs more than $`wn/(8(64B+2p))`$ moves. Indeed a cheaper path satisfies the crossing hypothesis at its chosen shift and has $`T\le N^2`$. Since $`w\ge h/(128g)`$ eventually and $`n\ge N/2`$, this proves (1).

**What the charge measures.** The charge pays for motion carrying state or reaching data. No term counts gates of the lookup, the number of cell values that flip, elapsed time inside a stationary computation, or a compulsory answer at a cut. Making an enormous table available at every turn does not remove (1). Allowing $K$ bits of persistent control across every input advance would invalidate (2) and permit a trie in the control. In contrast, charging a full $p$ bits at *every* local split would lose the linear lower bound near $`b=K`$.

## A matching walk

For $`2B\le b\le K`$ let $r$ be $B$ times the largest power of two at most $`b/(2B)`$. Then $`b/4\lt r\le b/2`$ and $r$ divides both $`K/2`$ and $`N-K`$. Use a contiguous array of $`K/r`$ frames of $r$ cells each. Constant tracks hold a seed bit, boundary markers, frame index, batch index, partial sum and flags. Each index fits on a track since there are at most $q$ frames or batches and $`r\ge B`$.

Prepare the first $`K/2`$ seed bits verbatim on the prefix, with empty space for the rest, delimiters and frame indices. The head starts at the first vacant cell. Read the next $`K/2`$ bits into the array. This determines the unique candidate polynomial. From now on the entire seed remains unchanged.

Process the remaining input in batches of $r$ bits. For each batch the $`r/B`$ predicted symbols are the sum, over frames, of the interpolation contributions of their seed values. In detail, let $`a_0,\ldots,a_{q-1}`$ be the points, $`y_i`$ the seed symbols and $`I`$ the seed indices in the current frame. At any requested future point $x$ the contribution is

```math
\sum_{i\in I} y_i
  \prod_{\substack{0\le u\lt k\\u\ne i}}
  \frac{x-a_u}{a_i-a_u} .
```

The full sum has degree below $k$ and the correct $k$ seed values. Each frame's contribution is a function of its own seed, its index and the batch index. No reads of other seed frames are implicit in this formula.

Start with a zero accumulator in the first frame. A length $`2r`$ command reads the current and next frames, adds the current contribution to the $r$-bit accumulator, and writes the new accumulator and batch index into the next frame, preserving its seed. Walk there by ordinary steps using the markers. At the last frame a length $r$ command performs the final addition. Compare the predicted bits in order with the next $r$ input bits by ordinary steps. Keep a sticky mismatch flag. Increment the batch index by a frame lookup, copy it back to the first frame by pair commands and walks in reverse order and reset the accumulator. Stop on the marker with a single answer. Indices can count batches starting with zero, including at the final increment since there are fewer than $q$ predicted batches. A constant menu suffices. The commands restore all markers and static tracks.

This costs $`O(K)`$ for initialization and $`O(K)`$ per batch including return and comparison. All variable working data between commands are in cells reached by the head. Total movement and step cost are $`O(K+(N-K)K/r)=O(NK/b)`$. An implementation need only check inputs of the stipulated length. The free functions may be very expensive to compute on an ordinary tape.

## Controls and limit of the conclusion

* **Incompatible futures.** After any allowed prefix all $`2^{K/2}`$ assignments to the remaining seed are possible, with different unique tails. Taking the seed of one and the tail of another is illegal since the tail alone contains at least $k$ points. All must start at the same head and tape. If instead preparation goes through the entire seed, the correct tail can be laid out for a single forward comparison in linear time.
* **Guessed circuit.** If preparation can guess a whole legal generator (or its circuit with a validated description), check prefix agreement and lay out its table, an accepting branch can just compare. Every legal word has such a branch and no illegal word passes. The layout then depends on a guess of the future. After the common cut a local guess with no free layout still faces the replay bound. For circuit minimization, checking a guessed circuit of the allowed size certifies a small circuit and may accept words outside this evaluation family. Distance of the entire accepting set is lost. There is no lower bound here against that verifier.
* **Append and defer.** With an unrestricted length command, prepare the raw prefix, append the rest once, then sweep all $N$ cells at the marker. A single answer bit from an arbitrary membership function suffices. The data can stay unchanged. This machine respects unit travel, all overlap conditions and one pre-read configuration per past. With bounded span, (1) includes every later scan and also applies if every bit was first copied. It forces no superlinear cost before the marker.
* **A much shorter universal lookup.** For any fixed catalogue of at most $`2^K`$ words of length $N$, with $`\lceil\log(N+1)\rceil\le K\le N`$, span $K$ already suffices for linear cost. At each depth number the live prefixes and one dead state using $`K+1`$ bits. A frame of $K$ cells with constant tracks holds that name, depth and the next $K$ raw bits. Start with the prepared prefix name. Fill the raw track by a forward pass and return to the left edge. A free frame command reads all tracks, takes the corresponding trie steps and overwrites the name and depth. A partial last block can be padded since the depth and length specify its size. A final lookup tests for a live final name. This works for dead prefixes and any cut, costs $`O(N+K)`$ after the cut and uses no access outside the walked frame. For the evaluation catalogue $`K\le N`$. Thus the width scale needed for linear travel on this example also suffices for all catalogues of the same size.
* **Reuse.** Repeating the seed in alternating orientations permits a forward and backward comparison on one stored copy, even at constant span. Its full log catalogue size is also $K$ when the number of blocks is $`N/K=q/k`$. A long interval of cuts with many possible states by itself imposes no such cost. See [the alternating control](../tape-reuse/alternation.md).

**Decision for the update obligation.** This establishes a cost beyond the earlier predictor on a specified sparse language. The scale still depends on log catalogue size. The proof uses soundness and distance even for local guesses. It does not charge a change uniquely forced by deterministic choice of one transition against the small-circuit verifier. A transfer would first need a replacement for uniqueness of the donated projection on the actual accepting set, or an argument about the deterministic implementation of lookup that survives the construction at span $K$. No threshold-uniform or class conclusion follows.

## Antecedents and verification scope

* [Thistlethwaite, version 1, ``2–5](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L68-L248) uses shifted tiles, cuts, local records and projections. The [research note, firewalls 2 and 3](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L40-L47) already gives the guess objection and recognition of an evaluation family by interpolation.
* [Khanukov, version 1.0.1, ``2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L52-L127) changes tile labels by local consumption, carries the paused symbol and splices many donors. The [aligned-row calculation](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/paper.tex#L157-L187) and [SOURCE](../tape-source/source.md) at `b4d74839b5684064ad282f93b98444c57bce51de` anticipate the cheap-record row bound. Wider state fields in such arguments already suggest a loss with state size.
* [REUSE](../tape-reuse/motion.md) at `597c14ed1efc2016ca3a85d33b982768adb7ea3b` allows unequal durations and a common prefix. Its [separation](../tape-reuse/separation.md) at `a0a78e5dec2e25be18dbdce87ee37973d6456c65` already separates isomorphic cut matrices. [WINDOW](../tape-window/calibration.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` gives sparse random catalogues attaining a related scale in steps with small control. The [predictor](../tape-update/ceiling.md) is at `25cbae02b58fe0088d1e682ef7270f6d8f913078`.

The candidate contribution is the two-sided price of **bounded visited lookup** under arbitrary common preparation, explicit short state at internal cuts, and a sharp span scale for linear travel. The local splicing, row counting, interpolation and sparse-catalogue phenomenon have the antecedents above. This is a derivation with no external lower bound assumed and no independent review yet.

I searched the program, historical and library indexes for work-tape motion, arbitrary computation on blocks and interpolation, and the offline academic graph for one-tape machines and the queue and one-tape lower-bound citations (including DOIs `10.1137/0221042` and `10.1145/800057.808706`). Coverage included S2AG CS v2 dated 10 November 2026, Crossref to arXiv July 2026 and arXiv updates through 25 December 2026. Some historical semantic coverage was stale. The [literature record](../../../../../../LITERATURE.md) and [comparison](../tape-window/comparison.md) supply further primary leads. Web searches for state tradeoffs and crossing sequences and checks of both December sources leave forward and related-model coverage incomplete, especially for the recent deposits. Priority remains open.
