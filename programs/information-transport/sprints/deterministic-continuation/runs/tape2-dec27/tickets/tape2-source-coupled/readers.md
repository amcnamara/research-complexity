# Four readers and a common stopped horizon

**Candidate obstruction for [source](../../../../../../OBLIGATIONS.md).** Four ordinary deterministic readers suffice. On all sufficiently large even address lengths, every joint change within the allowed distance that preserves the indicated stopped observations is the identity. There is no restriction on how many tiles can change together. The argument works even without insisting on donors. The [two positive controls](choices.md) keep the joint read or keep the full stopped observation of each reader separately.

## Quantifiers and costs

Keep the [field marginal and circuit convention](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/balance.md#setup). Use binary logs, $`N=2^n`$, $B=N/2$, $`F=0^B`$, fixed rational $`0\lt\mu\lt1/8`$ and

```math
S=\lfloor N^\mu\rfloor,\qquad Z=S\lceil\log_2 S\rceil,\qquad
q=\lfloor(\log_2 Z)/2\rfloor-8,\qquad Q=2^q,\qquad D=Q^2 .
```

Thus $`2^{16}D\le Z\lt2^{18}D`$. The suffix uses consecutive $Q$-bit chunks. With the fixed address polynomial $P$ of each chunk, an argument $x$ selects the fair seed bit at $`(x,P(x))`$ among $D$ independent bits. Each chunk uses $Q$ different coordinates and two different chunks share at most $`d=\lceil4/\mu\rceil`$ coordinates. The [original lookup and catalogue](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) give size at most $`S/4096+o(S)`$ including evaluation and a high-bit gate, and at most $`2^{8Z}`$ YES words in total. Gates are binary AND, OR and unary NOT with free primary inputs, fan-out and output choice. Propagation and direct generation of constant outputs cover free or unit-price constants.

All four readers are fixed before the following constants. Use a separate arbitrary constant $`c_i\gt0`$ and width bound $`w_iD`$ for each, with $`w_i\ge1`$. Start from blank in [the sprint model](../../../../SPRINT.md). On a pair $Fy,Fz$ each reader has a common computation including the transition advancing off $F$, before looking at any suffix letter. All preparation is charged separately. Observe the actual computation from that cut through the transition reaching

```math
P_i=\lfloor c_i B Q\rfloor
```

work-head moves or an earlier halt. There is no machine-visible stop. Count time through one actual verdict, including all pauses and marker work. No supplied length, reset, position access, support signal, oracle or advice is used.

On the specified lengths, on **every** suffix, the readers finish the whole read and the indicated marker reports in $`o(BQ)`$ steps from the cut before entering a general exact fallback. Hence the reports fit under every one of the prescribed move horizons. No restriction on fallback cost is used.

For each reader, take any partition of the work line into intervals of at most $`w_i D`$ cells, used for both runs of that reader. Partitions may differ across readers and depend on both words. Require only these consequences of replay.

1. For every suffix position the tile of the work cell **departed on its input advance** agrees. Equivalently for the application, preserving all read visits, their sides and ordered advance counts suffices for this condition. A stationary work transition is assigned to its scanned cell.
2. On tile boundaries preserve the ordered lists of marker-phase rightward crossing states filtered to two dedicated signal states. The lists are compared boundary by boundary. Only the reader's terminal reporting gaps will be needed.

These are weaker than matching the [full stopped port records and intervals](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/conditional.md#observations), including held letters, terminal flags, landing visits and totals. Positions of the tiles are relative to the common cut head. Ordered equality of input cursors at read crossings would also suffice in place of condition 1. In fact, the number of steps, the work path and all turns in the read can be made independent of the data on a completed target batch.

**Conclusion.** For any planted $y$, and even for arbitrary $y$, there is no $z$ with

```math
0\lt\mathrm{dist}(y,z)\le33Z
```

satisfying both conditions on all four readers. The obstruction is pointwise. Any growing list eventually containing the four fixed descriptions, with a positive fixed coefficient and bounded width multiple for each, has the same obstruction on this subsequence. In particular a common successful replay off a separate $`2^{-\Omega_i(Q)}`$ exception per fixed reader would imply simultaneous success with probability tending to one by a union bound on just four readers. This is impossible even along a single such subsequence. No rates for later entries of the list matter.

## Blocks of checks

Take $m,b,h,L,L'$ and the graph of [the ordered matching lemma](strips.md#statement). The symbol $L$ here is a number of sites. Let $A$ be a fixed power of two at least $`64d`$. Set

```math
g=2^{\lfloor(\log_2 m)/8\rfloor},\quad s=g^2,\quad H=Qs,\quad
U=D/A,\quad K=U/H,\quad p=64\cdot2^b .
```

Eventually $K$ is an integral power of two, $`p\le q\lt K\le Q`$, $`g\to\infty`$ and $`p/q=O(1/\sqrt m)`$. Each input row comprises $H$ consecutive letters. Each group has length

```math
T=K^2 L H=K L U\le Q^{15}.
```

Since $`\mu\lt1/8`$, $`Q^{16}\,\mathrm{poly}(n)=o(B)`$ for every fixed polynomial. The group length is a power of two. Thus for large lengths $B/T$ is an even integer tending to infinity. Group and row beginnings are aligned at chunk boundaries.

Within each group use the following fixed enumeration of its rows, one row per edge. The outer counter is $`t=0,\ldots,K-1`$. Then run through left block numbers $`u=0,\ldots,K-1`$ and inside each block through its $L$ sites in order. The right block for this traversal is $`v=u+t\bmod K`$, with the right site given by the increasing injection of the block pair. This enumerates all edges once. A vertex on either side has at most one incident row in each traversal.

For each parity of the group number starting at zero, use two readers. One reader checks these groups at left vertices, the other at right vertices. At a vertex, pad missing incident rows by zero in the corresponding traversals. Divide each row into $`J_0=\lceil H/q\rceil`$ symbols of $q$ bits, padding on the right with zeros. In any fixed computable basis of the field of size $Q$ use distinct points $`\alpha_t`$ for the traversals. The following values are the checks at this vertex.

```math
C_{e,j}=\sum_{t=0}^{K-1}\alpha_t^e X_{t,j},\qquad
0\le e\lt p,\quad 0\le j\lt J_0 . \qquad (4)
```

Use $`\alpha_t^0=1`$. Equality of (4) on two words implies that either all the incident rows agree or **more than $p$ incident rows change**. Indeed for $`r\le p`$ changed rows the first $r$ equations on each column have an invertible Vandermonde matrix on their distinct points. This is the [verified row implication](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/Rows.lean).

If all checks agree and one group changes, select all of its changed rows as an edge set. It is nonempty and has at most $`33Z\lt W`$ members, since each changed row costs at least a bit. Every used vertex on **both sides** has degree greater than $p$. This contradicts (1), which supplies degree at most $`40\cdot2^b`$. This proves the conclusion once the two observations have been made to reveal the checks.

## Turning checks into observations

Use the [anchored input windows](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/balance.md#turning-a-field-symbol-into-relative-input-counts) with a distinct work zone per vertex. The whole near array at a site is separated from its far deposits by at least $gD$ work cells. After processing any nonterminal checked group, report all its checks while reading the following group. Use a fixed order over sites including unoccupied ones. In each field value take pieces of $`l=\lfloor q/4\rfloor`$ bits, padding the last piece. For each piece $`0\le z_0\lt R_0=2^l`$ allocate a window of $`R_0`$ suffix positions in that following group.

* Consume $`z_0`$ on the near side.
* Walk across the gap on holds, consume one on the far side and walk back on holds.
* Consume the remaining $`R_0-1-z_0`$ on the near side.

Retain all letters in order within these portions, and store the piece. An empty near portion causes no difficulty. The window start and end cursors are fixed. Each site uses

```math
M_0=pJ_0\lceil q/l\rceil=O(pQs/q)
```

windows. Even the larger layout has only $`KL'`$ sites, and $`M_0 R_0=o(U)`$, so the windows occupy $o(T)$ positions. Copy the rest of that group sequentially. A reader of odd groups initially copies group zero.

For any prescribed width coefficient $`w_i`$, eventually $`g\gt w_i+2`$. A change in a piece changes the offset of the unique far advance in its window. The old far position would then be advanced on the near side, in a different tile. Thus condition 1 recovers every piece. There is no assumption that a machine can read its own input coordinate.

The final group has odd index. Its two checking readers take their last advance to the marker with the checks stored and **without** using them to transmit any data yet. After marker arrival walk back across the final group's zones. Then at each site, for each bit of (4) in a fixed order, traverse the gap rightward in one of two dedicated states according to the bit, and return in other states. Use those states only in this reporting phase and only in the gap. An internal tile boundary in each gap exists for every permitted partition. Its filtered list determines all checks of that site. This proves the last group assertion by condition 2. The other two readers need no marker signals. All reported comparisons finish before the relevant fallback begins.

## Realizing the motion

A fixed finite product alphabet gives separate tracks for data, marks, registers and arithmetic. All relative positions below are implemented by moving to local marks. The counted preparation installs the program data for the predicted batch. No instruction can query a coordinate, make a long jump or send a field symbol in its state.

### Traversal order

Lay out the blocks in increasing order on a work strip for this checked group. Reserve $`O((g+1)D)`$ cells per site including its gap. The site arrays are distinct and each begins on a width-$`D`$ grid. During each traversal $t$, visit the left blocks in increasing order for a left reader. For a right reader begin at block $t$, visit through the last block, walk back to zero, then visit through block $`t-1`$ if there is one. A right block can be scanned from beginning to end because the injection is increasing. This property is the reason for the extra right children in the graph.

The layout can encode instructions for all $K$ traversals in each zone. A site includes a list of $K$ activity bits in traversal order. The right list specifies exactly the image sites per block and traversal. The left list is all active. In a forward scan designated for processing, advance a local unary pointer, performing a row operation just on an active site. Inactive operations feed zero to the checks and consume no input. On repositioning scans ignore the lists. To find the starting or ending block of a part of a traversal, a separate list per block on the corresponding sweep stores the turn instructions with an advancing pointer. Equivalently, prescribe full passes over the strip. In one pass process blocks $`t,\ldots,K-1`$ and in a second pass process $`0,\ldots,t-1`$, returning between passes. All skip flags and the last-pass mark are installed in advance. This latter implementation needs only a bounded number of full passes per traversal. Its scan direction and phase fit in control.

### Local storage

Implement (4) in a near array of $`J_0`$ equal consecutive slots. Each has room for $Kq$ raw data bits, a polynomial in $n$ of local register bits and $`O(pR_0)`$ near buffer positions. Since $`Kq\gg pR_0+\mathrm{poly}(n)`$ and $`J_0Kq=O(U)`$, slots of length $4Kq$ with fixed additional tracks suffice eventually, inside $8U$. Place this array, its lists, work space and padding well inside one aligned tile of length $D$. Reserve the far deposits beyond the gap within the same site's allocation. The last whole group needs no near buffers for messages.

When processing a row, sweep once along the slots in order. Take a symbol at its slot, store its bits and update that slot's $p$ accumulators by binary polynomial arithmetic at local registers. Maintain a local traversal index, use the same points at all sites, and zero pad the end without real advances. Moving between registers and the next raw location and back costs $O(Kq)$ per slot in addition to polynomial local work. Thus the time per row inside the near array is $`O(U+J_0\,\mathrm{poly}(n))=O(U)`$. A skip, return, lookup of the next instruction and update of the traversal marks all fit in the allocated scan cost of $`O((g+1)D)`$ per site per pass.

For a message, take its piece locally at the slot, using that slot's reserved near buffer. Before and after the trip walk over all possible offsets with a moving counter, taking the required near advances and marking the places filled. A far advance fills the next marked far position. A return goes to the marked departure slot. This takes $`O((g+1)D+R_0\,\mathrm{poly}(n))=O((g+1)D)`$ steps per piece. A terminal bit trip has the same upper bound.

One can fix all work displacements on the completed batch including the reporting trips. Use fixed-width registers and padded scans, making the arithmetic loops access the same operand and result positions. Use selectors for conditional updates. In a window, scan the full buffer for each portion and advance at just the selected offsets. Head paths, raw frontiers and far frontiers are fixed on a full batch. Clear temporary letters in the control before leaving the near tile and use designated neutral crossing states on data passes. For sequential copies write each letter and discard it from the control on its advance. The only input information needed at any boundary during those passes is the exposed letter. These implementation choices also serve [the controls](choices.md).

### Total steps from the cut

The number of sites per group is between $KL$ and $`KL'=(1+o(1))KL`$. With $T=KLU$ the checked traversals, repositioning, group changes and copying take at most

```math
O_\mu\left((B/T)K\cdot KL'\cdot(g+1)D+B\right)
=O_\mu(BQ(g+1)/s)=o(BQ) .
```

One reader makes the trips on its own input. The nonterminal reports cost that reader at most

```math
O_\mu\left((B/T)KL'M_0(g+1)D\right)
=O_\mu\left(BQ(g+1)ps/q\right)=o(BQ),
```

as $`(g+1)s/\sqrt m=O(m^{-1/8})`$. The **one** terminal group can use bit trips instead of piece windows. Its cost including the walk back is

```math
O_\mu(KL'(g+1)D(1+pJ_0q))
=O_\mu(Q^{16}\,\mathrm{poly}(n))=o(BQ).
```

Thus the bounds cover all holds, moves, storage and empty scans until the comparison is complete. Each suffix has $B$ actual advances. The machines keep $B$ raw letters as well as the prefix. The batch layout uses $`O_\mu((g+1)B)`$ cells including gaps. Changes of work symbols and head displacements through the comparison are each bounded by its time. Sweep lengths already charge the intervening blank regions. None of the comparisons adds movement from different executions.

### Uniformity, preparation and decision

Use the [alternating batches from blank](https://github.com/amcnamara/research-complexity/blob/b415faa927c32b52cf0daea514b0f783e55312d8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-balance/balance.md#preparation-and-full-input-handling). After the first letter use successive batches of sizes $`1,2,4,\ldots`$. Target the batches ending at possible lengths with even exponent. The previous batch is ordinary storage. While holding its final letter before advancing, prepare for the **possibility** of the next batch. The current length in this procedure comes from the batch schedule alone. Keep earlier data and the schedule on separate tracks or strips. On the target lengths this preparation ends before the cut. Do not use the last advance of a targeted batch for any following preparation. If further letters arrive, the next batch is again ordinary. On ending early the real marker is observed.

The graph search here is **expensive**. The setup model charges preparation separately and does not bound it. The earlier polynomial overhead per input bit in preparation is not established here. For an explicit upper bound, at each depth the number of edges is at most $`K^2L\le Q^{14}`$. A shift table has at most $`hK^2L m=O(qQ^{14})`$ bits. Enumerate tables in a common order and check (1) for every edge subset of the allowed size. Even enumerating all final edge subsets and doing polynomially many scans of the table and the subset per test suffices. Use the first table that passes on both layouts, meaning the same deterministic selection in every machine. No table is supplied. A failure, or a failed integral size or space test, uses ordinary storage and exact fallback instead. All tests eventually succeed by the graph proof and the bounds above. The rational power and floors can be evaluated by integer arithmetic. For (4) one can try monic binary polynomials and test irreducibility by enumerating possible factors. This field need not be the field basis of the source.

For example the table search, laying out every instruction by repeated sequential scans, and all previous batches fit a preparation bound of $`2^{O_\mu(qQ^{14})}\mathrm{poly}_\mu(N)`$ steps through the cut. The search work space can use a table, edge counters, a subset mask and temporary marks with repeated scans, polynomial in the table length. Its time is charged even if a smaller length ends during the preceding ordinary batch. Only the working marks and the prepared schedules are used in the short suffix comparison. The argument has no fast total-run guarantee for the constructed readers.

Record the piece for each full window, completion marks, filled slots and the current stage. Every stored bit can be put back in order from the traversal schedule, portions and filled positions. On a premature marker the stage records which portions of the last slot have been taken. Keep any outstanding letter information during padded scans, including whether the last advance has happened. Finish any required operations on the last held letter before its advance or perform the terminal operations after observing the marker, as specified above. All incoming words are retained even if a length prediction fails. After the prescribed reports one may recover the actual input by full scans, apply the fixed malformed-length convention and decide by exhaustive circuit enumeration at the actual threshold through one final verdict. For well-formed target lengths this fallback can be carried out in $`2^{O_\mu(Z)}\mathrm{poly}_\mu(N)`$ steps with the schedule retained. It uses neither of the two signal states. This is only a full-domain extension for the structural example. A failed match of observations gives no evidence of fast decision on either verdict.
