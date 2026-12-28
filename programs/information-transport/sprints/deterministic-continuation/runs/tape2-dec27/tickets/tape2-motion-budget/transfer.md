# Send the state ahead of the retirement

**MOTION · candidate for [update](../../../../../../OBLIGATIONS.md).** The future direction can be removed at an explicit cost in the exact model. On the planted YES the entire return takes $`O(BZ)`$ steps. On a nearby NO the construction replays **any** given decider, with additive $`O(BZ n)`$ overhead for a linear read. Its remaining marker computation runs with its original move count. In particular a future-or-quadratic theorem would already imply a quadratic lower bound for the NO alone. This is an unconditional simulation obstruction. It does not decide whether that pure lower bound is true.

## Exact scope and costs

Use the [timing ticket](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/direction.md#quantifiers) and [sprint machine](../../../../SPRINT.md#target-and-failure-tests). Thus for fixed rational $`0\lt\mu\lt1/8`$,
```math
N=2^n,\quad B=N/2,\quad F=0^B,\quad
S=\lfloor N^\mu\rfloor,\quad Z=S\lceil\log S\rceil,\quad
Q=2^{\lfloor(\log Z)/2\rfloor-8},\quad
t=\lfloor Q/\sqrt n\rfloor,\quad H=Q\lfloor Q/t\rfloor.
```
Use increasing binary addresses, unit binary AND and OR, unary NOT, free inputs, fan-out and output and either convention for constants. The planted suffix $y$ projects $`Q^2`$ fair seed bits as in [the archive lemma](archive.md). Use a genuine negative $Fz$ at suffix distance at most $33Z$. No side information, length, clock, advice, reset or feedback is provided.

Take any fixed deterministic exact full-domain decider $M$ with one two-way work tape initially blank and one pausable forward input. Normalize early verdicts by draining with stationary unchanged work tape. The cut is after the advance off $F$, before suffix inspection. Write $`P_M(w)`$ for work moves on $Fw$ from there through the advance onto the permanent marker, $`T_M(w)`$ for work moves strictly afterwards through the verdict. Charge the entire actual preparation through the cut separately. No bound on it is used. Holds count. Let $`D`$ denote the sites differing at marker arrival from the **actual** cut tape of the machine under discussion.

Fix any $`A\gt0`$ and a constant power of two $p$ with $`6/p\le A`$. There is a new fixed exact decider $L$ with the following properties for all sufficiently large lengths. Put
```math
k=Q^2=\Theta(Z),\quad m=k/p,\quad l=2^{\lceil\log n\rceil}.
```
Use $K=kl$ for all the allowed negatives. A separate version with $K=k$ suffices for changes supported on at most $`\lceil33Z/Q\rceil`$ chunks, in particular the [actual timing product](archive.md#statement).

* On **every nonzero** suffix $w$ following $F$, $`P_L(w)=6B/p`$ and there are exactly $`B/p`$ marker differences, all in data slots. Each is genuinely edited once after arrival. Every later edit at distance less than $m$ from $D$ is such an edit. For each of these edits, **the left incident edge has zero crossings strictly after the edit through halt**. The editing step contributes to neither surrounding count.
* On every nonzero planting $y$, the **whole** marker phase of $L$ takes $`O(BZ)`$ steps. On every genuine $Fz$ in the indicated neighborhood,
```math
T_L(z)\ \le\ T_M(z)+O_M\!\left(K(B+P_M(z))\right). \qquad (1)
```
Constants also allow the fixed exponent and packing. For the time version, replace the first term on the right by the actual number of marker steps of $M$ up to a constant factor. The same simulation is available on any covered word outside the exact-fit shortcut.
* The genuine negative necessarily has nonzero suffix. The all-zero planted suffix has mass at most $`2^{-H/2}`$ by the [distinct-coordinate count](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/controls.md#quantifiers-and-cost). This is the only planting exclusion for the construction. There is no conditioning on a cheap read.

In particular, the obstruction works for **every** per-seed choice in the indicated neighborhoods, without inspecting the choice or its distribution. For any fixed bound on block length, eventually no block meeting $D$ has even one complete passage strictly after any real edit in it. A future charge on both incident edges already fails on one run.

## The actual preparation and read

Use the [power-boundary preparation](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/controls.md#operating-without-a-length-signal). At each power $U$ of two in the initial zeros, hold that zero and predict a length $2U$. Before advancing it, set up for the next $U$ letters. Cases before the first large prediction can store and count the zeros directly. Compute the schedule by integer powers, comparisons and binary search, including the exact floor in $S$. All displayed divisibilities eventually hold. Earlier trial arrays can be erased because the input so far was entirely zero. The next power is detected by the last slot with no one seen, including the held group and current bit. The count can be recovered by counting the existing slots. No computation depends on the next letter before the cut.

During this preparation also simulate $M$ from blank on the $U$ zeros through their last advance. A total decider after normalization reaches that cut, with no need to inspect the next letter. Store the state and the **entire finite used part** of its work tape on separate tracks to the right of the array, with the head rebased to coordinate zero. Place virtual coordinates $a$ at offset $`\lvert a\rvert`$ from this new origin, on separate positive and negative tracks, sharing zero. Mark the origin. Unused cells beyond the finite image are blank on these tracks. This can be done by ordinary finite sweeps and copying with temporary markers, clearing temporary tracks. Arbitrarily far preparation by $M$ is permitted. No time for locating, rebasing or erasing these images is free. These operations by $L$ are on the prefix bill alone. After the cut no search for a far endpoint of the stored image is needed.

Here is the array at $U=B$. Put $`h=K/k`$, so $`h=l`$ or $h=1$. A large batch has $h$ small batches. In a small batch use four consecutive runs of $m$ sites each.

| Data | Guard | Small scratch | Guard |
|---|---|---|---|
| $m$ unset fields, $p$ bits per field | $m$ fixed cells | $m$ cells | $m$ fixed cells |

After each group of $h$ such batches add $`K/p`$ cells of wide scratch and $`K/p`$ of guard. Begin with a small scratch and guard before the first data site, and end at a sentinel immediately after the last wide guard. A fixed product alphabet provides the constant number of tracks needed in each area. In particular $m$ physical cells can hold any fixed constant times $k$ logical symbols. Fixed packing or finitely many parallel tracks have only constant cost. Tag role, ends, order within the two levels of batches by first and last flags, and cells just preceding the next data site or sentinel. These flags can coexist. Place the virtual origin just beyond the sentinel with ordinary scratch tracks there as well.

Start the suffix at the first data slot. Advance the first $`p-1`$ bits of each group with work head stationary, keeping them in control. Hold the last bit while writing the whole group, then walk right, advancing on landing at the next slot or the sentinel. Zero groups are distinct from unset. Only a new all-zero power overrides this rule. On the inputs with nonzero $w$ the walk therefore costs exactly $`(B/K)(4hm+2K/p)=6B/p`$ moves. The only changed cells are the data slots. All scratch and the extension beyond the sentinel are at distance at least $m$ from $D$.

A marker inside a predicted batch, including inside a packed group, leaves the preceding zero count, filled slots and unrecorded bits recoverable. A marker immediately after a new preparation represents the newly completed all-zero prefix. When a filled array has a further real input letter, hold it while switching to ordinary copying. A one before a large preparation can also use ordinary copying. These cases admit an exact fallback on the recovered full input, including the chosen handling of malformed lengths. Thus a prediction is never a promise.

## Moving the record across unretired data

First walk from the sentinel back to the initial scratch, with no changes. The following rule handles both widths. The live record is on the left of the next data to retire. The destination scratch is on the right of those data.

1. **Before editing any data in this group**, shuttle the record to the destination, in order. Mark progress only in scratch. Each trip carries a fixed amount in control. These trips can cross every data site many times. They end before its retirement.
2. Transfer the data fields in **increasing** order to the destination. Walk left to the first live field of the group, replace it by a retired tag while retaining its bits in control, and carry them right. Mark the next destination slot there. To find the next field, return left to the rightmost retired tag and step right to the next live field, skipping any padding without writing. On the initial trip use the first-field tag. Stop the group by its last-field flag.
3. Update the record entirely inside the destination. All subsequent destinations lie to its right.

The first live field of a group in step 2 is the leftmost one. On a long group its first trip goes to the marked group start. For a short first group after a change of width one can instead mark the departure scratch before the first trip, then step right from that scratch to find the first data. For successive returns across a large group, tags in completed **earlier** groups are never needed. If the latest retirement is at $x$, no later return passes $x$ to the left. It may land on $x$ from $`x+1`$ and reverse there. The next retirement moves this limit strictly to the right. This is the zero-left-crossing invariant. It covers all later combining work. The only other later writes are in scratch or beyond the array.

### One switch of width

Start with small batches, using the archive algorithm with **no** exclusions allowed, so $r=0$ in the conflict rule. Eliminate models until one fits exactly, continuing the same list across batches. On every planting at least one model survives the entire suffix. In this case accept by the gate bound. The walk across each ordinary small batch costs $`O(k^2)`$ steps including transfers and local fast processing. Passing over a wide area adds $`O(kK)`$ steps once per large batch. Together these cost
```math
O\left(B+(B/k)k^2+(B/K)kK\right)=O(Bk).
```
The rare searches in this mode cost $`O(k^7\mathrm{poly}_\mu(n))=o(B)`$. In particular an exact-fit YES has **halted** within this bill.

Suppose the small mode first runs out of candidates. Its source still describes the preceding prefix exactly, and the last failed batch is literal in small scratch. Now change to the appropriate positive $r$ in the archive table, restarting the model list once. Copy that source and the literal batch into the wide scratch at the right of the current large batch before retiring its remaining data. Then transfer those remaining fields by the same increasing rule. There may be none. The assembled literal tail including the failed batch has length at most $K$. The initial wide search therefore has exactly the representation needed in [the rebuilding procedure](archive.md#rebuilding-a-candidate-without-reading-old-batches), possibly with a shorter new tail. Its old prefix ends at a chunk boundary. No previous retirement is crossed.

Thereafter use whole large batches, with journeys between successive wide areas. Each ordinary batch costs $`O(K^2)`$. If needed choose a fixed number of scratch tracks large enough for both kinds of old record, the literal batch and the new record together. The one change costs $`O(K^2)`$ in physical transfers. The slow searches are collectively $o(B)$, so all work through completion of the archive is $`O(BK)`$. The first switch cannot eliminate the true model under the new error allowance, since its disjoint-conflict count now starts at zero. A genuine NO in the prescribed neighborhood therefore reaches the completed wide archive and never takes the exact-fit acceptance.

If even the wide search fails outside its coverage, the current old record and literal batch remain in scratch. Copy them right to fresh space across the unretired fields, then transfer the remaining fields in increasing order. Their first and last boundaries are tagged. Reconstruct the whole input there and run an ordinary exact decision, restricted to the right extension. There is no time bound asserted in this case. Even this case need never cross to the left of a retired field. This fallback is not used in (1).

## Simulation through halt

Copy the final record over the last guard to the folded origin in $`O(K^2)`$ steps using disjoint tracks from the saved image of $M$. The actual input stays at the marker. Restore the saved finite state. Present $M$ with the **exact** suffix letters, regenerated in batches of $K$ as in the archive lemma. Hold the current simulated letter until the virtual advance. The last such advance leads to a virtual permanent marker. There is no oracle call and no relocation of the virtual work image during these steps.

The auxiliary record, the current regenerated batch, pointers and scratch occupy a window of $`O(K)`$ consecutive sites starting at the current folded work head and extending to the right. Work tracks for $M$ stay at their original physical sites. A simulated work move, including one simultaneous with an input advance, acts as follows.

* At the current head use the actual simulated state, scanned work symbol on the chosen track and held input symbol. Write only the corresponding work symbol there. Retain the new state, motion and advance bit in control.
* For a work move shift just the auxiliary tracks one physical place in the appropriate direction. A sweep carrying a symbol or a sweep starting at the far end suffices. Erase the vacated auxiliary symbols and finish at the new left end. The origin flag and a sign in control handle zero, with both virtual neighbors at offset one on different tracks. Each virtual unit move changes the absolute offset by one and no shift crosses the origin to the left.
* On advance, collect the next letter by a pointer walk of cost $`O(K)`$, refreshing the batch when necessary. A stationary step with no advance costs constant time. On each simulated hold the letter stays the same. The virtual work head and state at every resumption are the ones following the last simulated transition.

Induction on the simulated steps gives the exact computation from the real cut of $M$. There are $B$ advances and $`P_M(z)`$ moves. Between these events only the finite state and scanned work symbol can change. A repeated pair with both heads stationary would loop forever. Totality thus bounds all intervening stationary holds by $`O_M(B+P_M(z))`$. Regeneration costs $`O(BK)`$ in total. The cost through virtual arrival is therefore at most $`O_M(K(B+P_M(z)))`$.

After virtual arrival abandon the auxiliary tracks. With the current sign held in control and the origin marked, each subsequent virtual work transition is local. A virtual move uses exactly one physical move, a stay none. Return the actual verdict. This proves (1), with **no multiplication of** $`T_M(z)`$ by the record size. Neither $M$'s subsequent marker cost nor its prefix cost is assumed small. No unrestricted decision remains unpaid on a covered word.

## The exact price of prescribing the future, as a reduction

Let $`J=J(n)`$ with $`BK=o(J)`$. This includes $`J=B^2`$, $`J=B^2/\log B`$ and $`J=B^{1+\rho}`$ for fixed $`\mu\lt\rho\lt1`$ even with arbitrary scattered changes. Take **any** fixed pairing law on the stated marginal and neighborhood. Assume it has the matched-read part of [the timing conclusion](https://github.com/amcnamara/research-complexity/blob/8430f286abcce52d07dc53e799b6b7fc7bf006c8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-timing/direction.md#quantifiers). For each fixed decider, outside original seed mass $`2^{-\Omega(H)}`$, a linear YES read gives equal reads. Keep all the other movement and timing guarantees required of the law. On this very same law the following statements are equivalent. Read caps are fixed positive constants, and all the implications are off original mass $`2^{-\Omega(H)}`$ per fixed machine, for all large $n$.

1. On a linear YES read, there are the requested common disjoint bounded blocks with a marker difference and a real later edit, with the required $`\Omega(H)`$ **future** traffic, or at least one return costs $`\Omega(J)`$ moves through halt.
2. For every exact $M$, with **no cap on either read**,
```math
K P_M(z)+T_M(z)=\Omega(J). \qquad (2)
```
3. For every exact $M$, on a linear **NO** read, the NO itself makes $`\Omega(J)`$ post-marker moves through halt, regardless of the YES read.

**First to second.** Apply the first assertion to $L$ compiled from $M$, for the specified cap. Discard the all-zero planting, at the stated negligible loss. The new read is linear. Even the weakest version with one future crossing of each incident edge at one edit in a bounded block meeting $D$ is impossible. The new YES has finished in $`O(BZ)=o(J)`$ steps. The new NO therefore pays the bill. Apply (1) and absorb $`O(BK)=o(J)`$. This proves (2) for the original $M$, including when its own YES read misses the cap.

**Second to third.** On the given NO read event $`K P_M(z)=O(BK)=o(J)`$. **Third to first.** For the original machine on the cheap YES event use the matched-read property and then the third assertion. The NO supplies the entire bill. The only uses of an exceptional-set union involve a fixed number of events for each conclusion. The first implication does not even require the reads of $M$ to match.

Consequently at these scales existence of a law giving the proposed strengthening is equivalent to existence of a law with the original guarantees and this pure NO bound. The argument is pointwise in the choice of law, even for a noncomputable assignment of negatives. A simulation is not an unconditional fast rejection. In particular a large $`T_M(z)`$ is fully compatible with the construction.
