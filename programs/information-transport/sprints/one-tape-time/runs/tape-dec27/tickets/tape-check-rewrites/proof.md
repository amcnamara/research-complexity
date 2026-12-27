# A fixed-machine proof of the rewrite bound

For each machine in the [assigned statement](https://github.com/amcnamara/research-complexity/blob/c7825181d94bad0b3149360a8c7a291029c1aaa1/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-rewrites/rewrites.md), some $`c_M\gt0`$ gives $`W\ge c_M N/n^2`$ on **every finite accepting path** on $X$ for all sufficiently large $n$. I use the source's spatial subdivision, with a different selection of time intervals and a separate proof for arbitrarily long scans of blank cells.

## Why the one word suffices

Take $`N=2^n`$, $`b=2^{\lceil\log_2 n\rceil}`$, $`r=n-\log_2 b`$. The first $r$ bits of an address specify the row, and the remaining bits choose a position in a row of width $b$. Take the $r$ row bits followed by $`b-r`$ zeros as the leaves of a binary selector tree. With shared selector negations and free constants it costs at most $`3(b-1)+\log_2 b`$ gates. Each selection uses two binary ANDs and a binary OR. This is at most $`n^2`$ eventually. Thus the padded address word $X$ is a YES table.

At length $N$ there are at most $`2^H`$ YES tables for some $`H=O(n^2\log n)`$. For each of at most $`n^2`$ gates in topological order, specify its type and at most two predecessors out of at most $`n+n^2+2`$ choices. Include a gate count and an output choice. Soundness bounds the number of **different words** admitting acceptance by this same catalogue.

Let $`L=3b`$. Any contiguous $L$ bits of $X$ determine their starting index, even across an unaligned cut. Group them by offset modulo $b$ from their start. Each triple gives one column at three consecutive row numbers. Precisely the least significant row bit changes on both increments. Every other index bit changes at intervals of at least two increments. The padding columns are constant. So the offset of the least significant bit gives the starting phase. Read a complete row at the first aligned row start in the factor and subtract its offset to recover the factor start. We only use large $n$.

## Fix a single path

Use one accepting history, with no bound on its duration or number of guesses. If the answer came early, append a finite-control drain to the permanent marker that leaves the verdict, work contents and work position unchanged. This can be done using the held letter alone. Let $Q$ count the resulting states. The input never moves backwards and only its current symbol is visible. Each step can write the old work cell and move at most one. The blank tape, fixed finite control and lack of any clock, position observation, persistent choice source or reset will be used below.

Cut just after each group of $L$ input advances, starting at initialization. Ignore the final incomplete group. The resulting $`\lfloor N/L\rfloor`$ units have disjoint transition sets. Include both cut positions in a unit's work footprint. At most $W$ units contain a symbol change, since each such transition occurs in at most one unit. All others are clean. A restoration counts even if the net work contents are unchanged.

## Blank walks via one-bit representatives

Consider a clean unit scanning only blank cells. Divide it into $L$ walks, one per input bit, each ending on its first advance. For one such walk fix the bit and the initial and final states. Ignore all locations except displacement on an otherwise blank line. In this paragraph the walk uses only blank-preserving transitions.

Let $`P=Q!`$. If a displacement $d$ has $`|d|\gt Q`$, consider the first visits to levels $`0,1,\ldots,Q`$ measured from the start in the direction of $d$. All occur strictly before the advance, since its landing is farther away. Two such first visits have the same state. The actual intervening path is a nonadvancing loop in the control with signed displacement of magnitude $`p\in[1,Q]`$. A translated copy can follow it while the same bit is held. Inserting $`P/p`$ copies adds $P$ in that direction. This uses only a contiguous portion of one walk.

Use the following finite collection for each fixed bit and pair of states.

* For each attainable $`|d|\le Q`$ keep one walk of displacement $d$. Its base is $d$ and it has no extra direction.
* For larger displacements separate by sign and residue modulo $P$. In each nonempty class keep one walk of **least magnitude**, with one loop as above. Its base $`b_i`$ is its displacement. It permits adding any nonnegative multiple of $P$ in the recorded direction, including zero.

Every original displacement in the class is the base plus such an extra. All these choices are made on the abstract blank line and there are finitely many because the machine is fixed. Choose an integer $C$ at least one and at least the maximum length of all representatives over all bits and state pairs. In particular $`|b_i|\le C`$. With signed extra $e$, there is a walk of displacement $`b_i+e`$ whose relative positions stay in

```math
[\min(0,e)-C,\ \max(0,e)+C].
```

Indeed the original prefix stays fixed, the suffix is translated by $e$, and each repeated loop is a translate of the original loop by an amount between zero and $e$ in the chosen direction. The constant can be large. There is no bound on the length of the original computation in this argument.

### Matching a receiver

Record the entry and exit states of a unit, its sum $`B=\sum_{i=1}^L b_i`$, and two flags indicating which extra directions are available anywhere in it. There are at most $`4Q^2(2CL+1)`$ records. Consider a donor and receiver sharing this record and let $d$ be the receiver's actual displacement. The extra $`E=d-B`$ is a multiple of $P$. If nonzero, some receiver bit had an extra of its sign. The donor has that direction available. Put the whole extra on **one** such donor bit. Use the bare representatives on all other bits. If $`E=0`$, use only the bare representatives.

The donor's state sequence at bit cuts is preserved. Each relative work position is between $`\min(0,E)-CL`$ and $`\max(0,E)+CL`$ by summing the preceding bases and the local allowance. Since $`|E-d|=|B|\le CL`$, the replacement stays between

```math
\min(0,d)-2CL\quad\text{and}\quad\max(0,d)+2CL .
```

This is the key in case large positive and negative motion cancels. [Transfer.lean](Transfer.lean) checks the transfer given the one-bit conditions.

Put $`K=2CL`$. Mark all work cells at distance at most $K$ from any cell **ever** changed on the path. For units lying wholly in an unmarked component, the interval between their endpoints enlarged by $K$ on each end contains only permanently blank cells. It may include marked cells that were never changed. A donor of the same record works at the receiver's exact two cuts, even from another component. A different first bit is harmless here. The preceding transition, if any, ends on an advance and could not inspect this bit.

Reserve one donor per realized record among these units. At each other unit independently choose the original or reserved word. Work contents and both endpoint states and positions are preserved. The words in the two options differ by the unique-factor property, and lengths agree. All resulting strings are accepted, so the number of units in unmarked components is at most

```math
4Q^2(2CL+1)+H .
```

## Visits to the remaining intervals

Make each marked site its own leaf and each nonempty unmarked component a leaf. The number of leaves is

```math
J\le 2(2K+1)W+1 .
```

In particular one unmarked leaf suffices if $`W=0`$. Build a binary tree by halving counts of consecutive leaves, down to single leaves. Write $`D=\lceil\log_2 J\rceil`$ for its height. Each node is an interval, possibly infinite. Place every remaining clean unit at the smallest node containing its entire footprint. At an internal node such a unit must touch the last site of the left child, since a move cannot skip a site. Use that site as pivot. At a singleton leaf use its only site.

### Selecting disjoint arcs

For a node $I$ with a pivot, split its configuration timeline at every transition that changes a cell in $I$. This gives $`1+w_I`$ epochs for $`w_I`$ such transitions. A change lies between epochs. Changes outside $I$ can occur arbitrarily often. In each epoch take maximal visits consisting of consecutive configurations whose heads lie in $I$. Each assigned unit belongs to one visit, because both cuts and all its intermediate configurations lie in $I$ and its transitions make no change.

In a visit with $s$ assigned units, order them in time and mark a pivot hit in every **even** unit. Select the arc from the visit start to the first hit, then between successive hits. When $s$ is odd select the last arc from the final hit to the visit end, using the entire visit if $`s=1`$. For $`s=0`$ select nothing. When $s$ is even discard the remainder after the last hit. Each of the $`\lceil s/2\rceil`$ selected arcs contains one whole odd unit. Arc endpoints can coincide in time but their transition sets are disjoint. Thus every selected arc consumes at least $L$ bits.

Classify by node, epoch, and the two endpoint triples consisting of work position, state and held input symbol (zero, one or marker). A visit endpoint must be a finite endpoint of $I$ or the position at the start or end of the epoch. Together with the pivot there are at most five possible positions per epoch. Hence at most $`(15Q)^2`$ classes occur per node and epoch.

### Why exchanges really give distinct acceptances

Fix a depth. All selected arcs at that depth have disjoint transition sets, since distinct nodes there have disjoint spatial intervals. Pair the arcs arbitrarily within each class. For each pair, exchange its two histories or leave them alone. Give the machine the new sequence of consumed bits, leaving all gaps in place. Each exchange preserves total input length, even for unequal durations and unequal numbers of bits.

An arc makes no change and uses only cells in its own unchanged interval. It sees the required tape contents at the new slot and restores the required endpoint state and head position. It may use its donor's choices. All outside steps keep their tape effects. For the input, work backwards from the permanent marker. A piece's trailing pauses read its exit symbol. Each advance prepends its consumed bit to what remains unread, and each pause leaves that remainder alone. Thus at the start of the piece its held letter agrees with its prescribed entry. For a piece consuming nothing the exit and entry letters coincide. The recorded triples make these joins valid, including through arbitrarily many intervening pauses. No absolute input index or time has to match.

Two different subsets of exchanges yield different words. At the first differing slot all previous lengths agree, and its donor options start at distinct input indices on the original path. Their first $L$ bits therefore differ. The argument requires no decoding of slot boundaries from the final string.

If there are $G$ classes and $T$ selected arcs at this depth then at most one arc per class is unpaired. There are at least $`(T-G)/2`$ binary choices. Soundness gives $`T\le G+2H`$ and at most $`2G+4H`$ assigned units. These exchanges are made separately at each depth, with no assumption that choices from different depths can be combined.

## Accounting for every change

Each of the $`2J-1`$ nodes contributes an initial epoch. At a given depth each change contributes at most one extra epoch. This counts a new change at an old location as often as it occurs. Adding dirty units, the blank bound and the separate estimates at every depth gives

```math
\begin{aligned}
\lfloor N/L\rfloor
&\le W+4Q^2(2CL+1)+H\\[0pt]
&\quad+2(15Q)^2\big(2J-1+(D+1)W\big)+4(D+1)H .
\end{aligned}
```

It suffices to consider $`W\le N`$. The machine is fixed, so $`L,K=O_M(n)`$, $`J=O_M(1+nW)`$ and $`D+1=O_M(n)`$. The left side is $`\Omega(N/n)`$. The right side is $`O_M(nW+n+nH)`$, where $`n+nH=o(N/n)`$. Thus $`W=\Omega_M(N/n^2)`$. All constants are uniform over the accepting path. Only the one chosen path and finite alterations of it were used.
