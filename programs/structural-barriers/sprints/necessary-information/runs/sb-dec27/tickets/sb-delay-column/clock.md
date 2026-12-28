# Recovering a fixed input event from the work trajectory

This is the clock needed for the delayed column. It uses the [exact signed source](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/signals.md), with $`m=2^a`$, $`c=a+1+a^2`$ and $`N=5m+4c`$. In particular we use exact rejection at all other lengths and the following property. A weight-four acceptance has just two pairs of ones, a signed row and a signed column. Given the earlier row slot, at most $`2c`$ such words are possible. For any given signed column the input strictly before the first row one agrees with the column-only word. Positions are zero-based.

The source has fixed deterministic control, one pausable input with permanent marker and one local writable work head. Take an integer bound $`T=C_0 m`$ on work moves through halt on **every** finite word, increasing the fixed constant if needed. The prepared initial tape, state, origin and permutation can depend on size. The simulation below uses one physical work head throughout.

## Statement

Simulate from the initial source configuration, recording the information below. In the word being supplied to the source, designate one of the first four fresh ones as the first row hit. A call begins just after supplying a fresh one at or after this designation, before processing that one. The next desired event is at a specified absolute position $C$, either a named column slot where a one is to be supplied, or $`C=N`$ where the marker is to be supplied. Only polynomially many choices of $C$ are needed. The intervening symbols are to be zeros. The call itself uses **no** real input advances.

* **Soundness of timing.** On any history, the call either fails or actually supplies the event at $C$ and restores the exact source configuration there. All earlier source writes are respected. Failure means rejection by the simulator.
* **Completeness on positives.** On a true weight-four acceptance with the designation correct, if the requested symbol is the next one or the final marker as specified, the call succeeds. The guarantee holds for successive such calls on the same trajectory.
* **Cost.** For a bounded number of calls, including recording from the start, the cost is $`O(m(\log a)^2)`$ moves, including all failed attempts. The initial work contents are fixed before seeing the word. The extra preparation can be deterministic and works simultaneously for all the indicated positives.

This is an event procedure with permission to reject. It need never recognize a correct clock on a trajectory that could no longer accept. Its exactness on **success** will let the transfer use it even on ill-formed inputs. Neither the origin nor a position readout is used as a counter.

The proof has three steps. We locate a small number of replay points that leave only short moves between them. At those points we measure the total number of bits supplied, exactly or with a reported failure. Finally we take the remaining count back to a suitable replay point. Both measuring and returning it require long-distance communication.

## Conventions and preparation scales

Separate a fresh supply from processing the supplied symbol. Count one for a bit on fresh supply only. Count nothing for a pause or the marker. A work move that advances input leaves a pending fresh request at the destination. A held symbol and this pending flag can be included in the finite state at a crossing. Write before moving. A checkpoint on a move is just after arrival, before any fresh supply there. These conventions can be implemented with finite substates.

Reject the simulation if the state and scanned work symbol repeat at two fresh bit requests without an intervening work move. These are states before receiving the requested bit. Apply the guard to bit supplies only. A final request answered by the marker remains legal even if it repeats a state. Repeating the nonempty string between them would preserve acceptance at another length. Thus the test never rejects on an accepting trajectory. It gives a constant bound on the number of fresh bits per stationary stretch, even on artificial continuations. Every finite part of a simulation on indefinite zeros is the corresponding part on some finite continuation. It cannot use more than $T$ work moves. An infinite pause with no further supply would violate halting on a finite continuation. Consequently a trial can always be stopped, including on an incorrect prefix. Implement the repetition guard with finite memory throughout. Crossing records below may use the augmented finite control.

Use the following integer scales for large $a$.
```math
 W=2^{a-\lceil3\log_2 a\rceil},\qquad
 B=a^{10},\qquad
 P=\lfloor W/a^3\rfloor,\qquad M=a^8 .
```
Pad a work interval containing all source sites within distance $T$ of the origin to a whole number $K$ of bands of $W$ cells each. Allow extra end margins. Thus $`K=\Theta(a^3)`$ and $`KW=O(m)`$. Use separate tracks with constant spacing. All global labels for bands, sampled edges, checkpoint numbers through $M$ and named columns have $`O(\log a)`$ bits. Full counts and actual site offsets have $`O(a)`$ bits.

**Candidate cuts.** Independently in each band draw $`a^2`$ edges uniformly from the middle half. We can fix them with these properties.

1. The sampled edges are pairwise at distance at least $`m^{1/2}`$, and have that much room toward each end of their own band.
2. For every weight-four acceptance and each band with $v$ work moves across edges in that band, one sampled edge has at most $`8v/W`$ crossings in the **entire** run.

The first property fails with probability $`O(\mathrm{poly}(a)m^{1/2}/W)=o(1)`$. At most half the eligible edges in a band can exceed the second threshold, including the case $`v=0`$ where none exceeds it. Union bound $`K N^4 2^{-a^2}=o(1)`$. Assign interband edges consistently so the sum of these $v$ is at most $T$.

**Local checkpoints.** Divide the work interval into small pieces with between $B$ and $`2B`$ sites each, using every sampled edge as a piece boundary. The separation leaves ample room. Count work moves by the piece of **departure**, in a separate sequence for each piece. In each such sequence mark the moves with one chosen residue modulo $P$, independently uniform in preparation. There is a fixed choice such that on every weight-four acceptance

* every stretch of $W$ consecutive work moves contains a mark,
* the total number of marks is at most $M$.

Indeed any such stretch takes consecutive local ordinals in each piece. With $u$ moves there it misses the local mark with probability $`\max(0,1-u/P)`$, so the probability of missing all is at most $`\exp(-W/P)`$. In a full run each piece contributes a fixed integer plus an independent Bernoulli rounding with mean total over all pieces including the fixed summands at most $`T/P=O(a^6)`$. For the total $X$, $`\mathbb E[2^X]\le\exp(T/P)`$, since $`2^n\le e^n`$ and $`1+p\le e^p`$. Union over at most $`N^4(T+1)`$ windows and runs gives both properties. All choices are made once. There is no per-word sampling.

## What a lightly crossed cut determines

Fix a candidate edge and take one side as the exterior. Consider the full weight-four accepting runs whose **first row one is supplied on the other side** and which cross this edge at most $s$ times. The exterior may contain the other row hit, any column events, or the initial head. The number of different complete exterior histories is bounded by
```math
 \mathrm{poly}(a)\,D^{s+1} \qquad (1)
```
for a fixed $D$ depending only on the source control. The histories here concern the source computation, excluding auxiliary clocks and searches. They determine the exterior moves and supplies in order, and the division into visits. Only values derived from such histories will be stored.

This uses [the first-row splice](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/local.md#why-each-list-is-short) with one boundary. Here are the details needed for (1).

Record the signed column, the initial and final sides, the crossing directions and finite crossing states including held symbols or pending requests. At each crossing also record the number of fresh ones so far and whether the marker has arrived. Record which numbered one is the first row hit and its visit. There are at most $`\mathrm{poly}(a)(s+1)D_0^{s+1}`$ keys. Per key consider the vector of five total numbers of fresh exterior zeros before, between and after the four ones.

Fix one witnessing interior history. Splice in any of the exterior histories with the same key. At every return the finite states and the input convention match, each side retaining its own writes. Concatenating the fresh symbols gives an accepted word of weight four and hence length $N$. The exterior visits before the designated interior visit are identical in all witnesses. Until that first row hit each follows the deterministic path on the same column-only word, and the key fixes which visits precede the designated one. The fixed interior therefore keeps the designated **physical slot**. There are at most $`2c`$ possible completions. Two different exterior count vectors give different words with this fixed interior, by addition of zero counts. Hence there are at most $`2c`$ vectors per key.

The vector and the numbered ones assigned to the exterior fix the exterior subsequence of fresh bits. The permanent marker, if needed, follows the bits. With the crossing states and initial exterior tape this fixes each exterior visit deterministically, including where it stops at the boundary. The counts at all crossings, together with initial count zero and final count four, specify how many fresh ones belong to each visit. This proves (1), increasing $D$ to absorb the visit index. The same reasoning also covers a zero-crossing edge. With the initial head on the designated side the exterior history is then empty.

We will use two projections of (1).

1. For any further cut in the exterior, count just the bits beyond that further cut up to a checkpoint. The checkpoint can be immediately after a fresh one or after one of the first $M$ marked moves. If it lies on the interior side, only a prefix of complete exterior visits is used. If in an exterior visit, the fresh one or the marked move is determined by its ordinal among the exterior's own events. A marked crossing is owned by the side of departure. Every piece clock is entirely on one side, so the exterior marks are determined by the history alone. The possibilities per history are at most $`O(s+M+1)`$, regardless of how much time was spent inside.
2. Consider a checkpoint of these same types followed by a stretch wholly in the exterior until a fresh one or the first marker. The number of fresh bits strictly still needed before that next supply is determined by the history and the choices of endpoints. There are again at most polynomially many choices for $`s=O(a)`$. We use this only when the checkpoint, including the departure of a marked move if relevant, is separated from the cut and the rest of the stretch never reaches it.

The first projection also covers a crossing checkpoint for which the mark belongs to the interior. At the instant of arrival all preceding exterior visits are complete.

## Directories and live records

Take $`S=\lfloor\eta a\rfloor`$ for a sufficiently small fixed positive $\eta$. All tables described below, including polynomially many copies and indices, fit in $`m^{1/8}`$ cells per sampled edge for large $a$. Indeed their lengths are at most $`\mathrm{poly}(a)D_1^{S+1}`$ for a fixed $`D_1`$. Use simple padded fields of polynomial width, with a sequential search costing length times $`\mathrm{poly}(a)`$. Fix $\eta$ once for all tables. Put copies at **each** candidate, on spare tracks. Additional band headers can go near band endpoints. Space for a full word of advice per candidate is never assumed.

For each $`0\le s\le S`$, make a common list of the integers in both projections over all candidate cuts with at most $s$ crossings and either orientation, including all candidate further cuts. Include zero. The list is taken over all the indicated positive witnesses, so the bound still follows from (1). An integer in the list has a code consisting of the list number and rank, with $`O(\log a+s)`$ bits. Also allow an $`O(a)`$-bit literal code. At a directory we can always encode an exact integer with the shortest available code and decode it unambiguously elsewhere. All lists are common. Their use never decides that a history was genuine.

A second table concerns the interval between any two candidates in successive bands, also allowing the outside end pieces. Consider a simulated prefix on that interval with the initial head outside, ending outside, no fresh ones or marker supplied inside, and at most $`2S`$ boundary crossings. All fresh supplies inside are zero. The ordered crossings, including their states, directions and boundary names, determine the number of bits supplied there. Given the separate chronological traces on the two edges and the side of the initial head, merge them by following visits. From outside, the side fixes the edge of entry. Inside, the simulated deterministic computation on zeros fixes its exit including the edge, and has retained all earlier writes. This determines the merge and the count by induction. A held one is retained as long as required. Store these counts for realizable keys. A count over the range allowed by the stationary guard can be stored with $`O(a)`$ bits. For clarity, it suffices to include keys from **all** simulated prefixes within the source bound and guard, including rejecting prefixes. Alternatively supply a failure flag on keys not realized in the enumeration. Any returned count for a genuine run with these local conditions is exact. The number of candidate pairs is polynomial and each key uses $`O(S+1)`$ bits besides the pair indices.

Record during simulation on scratch tracks

* the first $S$ crossings and a saturation flag at each candidate,
* sites of fresh ones and the initial, current and designated row sites,
* the exact number of fresh bits per small piece, and the phase of its move counter.

Crossing records and updates through saturation cost at most $`\mathrm{poly}(a)`$ moves in total. Later crossings see a flag in constant time. Testing a marked edge requires only local tags. The phase and piece counts are longer registers. The following implementation avoids taking a long counter with the head.

Break a simulation into chunks of $B$ source moves, with partial chunks at the bounded number of interruptions and endpoints. From the starting site of a chunk only a constant number of pieces are reachable. Visit their headers, leaving the source site marked. From each local phase take only the distance to the next marked move there if at most $B$, and a sentinel otherwise. At most one mark per piece can fall in this chunk since $`P\gt B`$. Carry these clipped distances and the per-piece **increments** of moves and fresh bits, each with $`O(\log a)`$ bits. The piece number relative to the chunk start is maintained at the boundary tags. At the end return the increments to their stationary locations and update there. This works also when a chunk stops on a marked move. The guard bounds bit increments by $`O(B+1)`$. A complete chunk costs $`O(B\log a)`$ moves including the visits and binary arithmetic on stationary $`O(a)`$-bit fields. Additions, comparisons and subtraction modulo $P$ by repeated short sweeps take at most $`O(a^3)`$ each. Partial chunks have the same upper bound. The running ordinal of marks is clipped above $M$ and needs $`O(\log a)`$ bits. The resulting charge for a full trial is $`O(m\log a)`$. Counters of a simulated prefix include the initial simulation and all committed parts of earlier calls. Exploratory moves of the simulator itself never increment them.

## Measuring the prefix

Freeze the simulated computation at the start of a call or at a marked move in a trial. We seek the number $n$ of fresh bits supplied from the beginning. There is no marker in the measured prefix. We prove exactness or failure on **every** such trial. For a prefix of an intended acceptance at one of the specified checkpoints, we prove success.

In each band choose the candidate with fewest crossings so far, using counts capped at $S$. Write $`k_i`$ for this minimum in band $i$. A scan with short labels and a return within each band suffice. Include the maximum as a saturation value, so that a selected trace with $`k_i\lt S`$ is fully available. Let $`b_i`$ be the corresponding minimum for the **whole** accepting path when one is under consideration. The two minimizing edges can differ. On such a prefix
```math
 \sum_i k_i\le \sum_i b_i\le 8T/W=O(K), \qquad (2)
```
where the $`b_i`$ can be taken uncapped. The selected boundaries divide the interval into pieces of length at most $`2W`$, called blocks below to distinguish them from the small recording pieces.

### Counts inside blocks

Use the raw piece counts on both end blocks and on blocks containing the initial head, current head or any fresh one, or adjacent to a saturated selected boundary. These conditions can be marked by preliminary passes with short registers. On such a block sum the stationary counts with a mobile $`O(a)`$-bit register across it. The cost per block is $`O(Wa)`$ including returns. In detail read a count at its header, add by short sweeps, and move the register along scratch. Even $`O(a^3)`$ local moves per header fit since a small piece has at least $B$ sites.

For any other block use the second table. Carry the crossing record at one end to the other end, and look up the exact local count there. Its transfer cost is at most
```math
 O\big(W(\log a+k_i+k_{i+1})\big)
```
for a block between bands $i$ and $`i+1`$. The initial side is known. Store the answer at the endpoint where the inward summation below needs it. The summed cost of all local table lookups is $`O(\mathrm{poly}(a)m^{1/8})=o(m)`$, as there are only polynomially many selected boundaries. In particular no long decoded value must be transported across a cheap block to do a lookup.

On a positive prefix there are constantly many end or special blocks. Each other raw block charges its factor $a$ to a neighboring $`k_i=S=\Theta(a)`$, with at most two charges per boundary. Thus (2) suffices for $`O(m\log a)`$ work over all blocks. Even without a positive promise, a block sum returned by either method is exact.

### Inward summation

Take the block containing the designated first row hit as the central block. From each end of the tape sum inward, keeping the cumulative integer at the current selected boundary. To advance across the next block encode the integer there, carry the code across that block, decode it in the directory at the far end and add the block count. The direction of summation determines the endpoint for storing each block count. In the central block, combine the two incoming sums and its own raw count directly with long registers. Missing outside sums are zero.

The charge for a cumulative integer at a left boundary in band $i$ is small for the following reason. Unless the first row site is in band $i$ or the next one, **all** candidates in band $`i+1`$ are between that site and the selected boundary. Choose a candidate there attaining the whole-run minimum $`b_{i+1}`$ for the proof. Its left exterior contains the entire region being summed, bounded by a further candidate cut. If $`b_{i+1}\le S`$, projection 1 puts precisely this cumulative integer in the corresponding common list. It can be carried with
```math
 O(\log a+b_{i+1})
```
bits. If $`b_{i+1}\gt S`$ the literal fits the same bound. The right-side estimate uses band $`i-1`$. The constantly many nearby cases cost $`O(a)`$ bits each. By (2) all code lengths sum to $`O(K\log a)`$. The movement charge is $`O(m\log a)`$. The proof chooses a different cut for compression than the algorithm may have chosen for measuring. The simulator just encodes the **actual** computed integer with the common lists, without predicting future crossings.

Use explicit allowances on all trials. Bound the sum of the capped minima, the sum of the register widths for block scans including the raw charges, and the total code lengths by sufficiently large fixed multiples of $`K(1+\lceil\log_2 a\rceil)`$. Check each charge **before** its associated long trip. These allowances need only $`O(\log a)`$ mobile bits. Reject the measurement on excess or on an unavailable local table entry. The time for all short scans and local dictionary work was already bounded independently of the allowances. This enforces the movement bound on arbitrary histories. On a positive prefix the displayed estimates guarantee a successful measurement. The full $`O(a)`$-bit result is at an endpoint of the central block near the first row site.

## Finding and reaching the requested supply

At the start of a call save the entire committed state and auxiliary records on parallel tracks by an out-and-back sweep. Mark the suspended head. Real input stays paused. To explore a prefix, restore the saved tracks by another sweep and run from that point, supplying only zeros. Do not guess a marker. Count checkpoints after the snapshot by a short ordinal. Stop at the requested marked move. Halt or the repetition guard before the requested point means that point was unavailable. No changes from an exploration are committed.

Call a tested point early when measurement succeeds and returns $`n\le C`$. Require this for point zero, the starting snapshot itself. Test indices from 1 through $M$ by binary search with a fictitious late point at $`M+1`$. Retain an early lower endpoint and a late upper endpoint, treating any failure as late. Stop when consecutive. Restore and replay to the lower endpoint and measure again. All decisions and trial order can be kept in short labels. The allowance is per trial. On an arbitrary history the only fact required for soundness is that the selected prefix has exactly its reported count $`n\le C`$. Every tested early prefix is part of the same deterministic zero continuation.

On the intended positive, the sequence up to the requested fresh supply is precisely the source path. Before that supply every existing checkpoint is early. Any later checkpoint in the zero experiment has already supplied a bit at position $C$, so it either fails or measures more than $C$. There are at most $M$ marks in the entire genuine computation. The search therefore finds the last checkpoint before the supply, or the snapshot if there is none after it. From there to the supply at most $W$ work moves remain by the spacing of marks. This also covers a request immediately after arrival on a marked crossing.

### Returning the count to the replay site

The remaining number $`C-n`$ is known at the central block. The directory there obtains $C$ from its short name. It would be incorrect to charge just a short local replay while moving this integer at full width across the whole tape.

Let $d$ be the distance **in band indices** between the first row site and the selected replay site. The indices and the directions are obtainable with short labels and marks. For $`d\le 8`$ use a literal, with cost $`O(Wa)`$. Otherwise take the intervening bands excluding the two closest to each site. There are at least $`d-5`$. By (2) one candidate in those bands has at most $`O(K/d)`$ crossings in the full genuine computation. Its exterior opposite the first row contains the selected checkpoint including its marking move, and all remaining work to the requested supply since this takes at most $W$ moves. The snapshot case is after a fresh one. The desired supply is a one or the marker. Projection 2 therefore gives a code for $`C-n`$ of length
```math
 O(\log a+K/d).
```
As before a literal suffices if the witness crossing count exceeds $S$. Encode by the shortest available choice. Carry it directly to a candidate directory in the destination band, then carry the decoded count at full width only within that band. Short searches can mark both locations before carrying any long register. The long trip has length at most $`(d+4)W`$ and its product with the code width is $`O(m\log a)`$. Check the product of $`d+4`$ and the chosen width against a fixed multiple of $`K(1+\lceil\log_2 a\rceil)`$ before travelling. As everywhere else excess can fail the call. No assertion about a future trace is needed to decode the actual integer.

From that checkpoint feed $`C-n`$ zeros, then the desired symbol on the next fresh request. Use a long mobile counter with a cap of $W$ additional source moves through the request, failing if the cap is exceeded or no such request is reached. There are only $`O(W+1)`$ additional bit supplies by the stationary guard. Even a full-width sweep per move and supply costs $`O(Wa)=O(m)`$. The replayed tape and the corresponding recording tracks become the committed tracks. The new snapshot for a later call can again be taken just after a fresh one. If the supplied symbol is the marker, continue with the permanent marker.

Each trial uses $`O(m\log a)`$ moves. There are $`O(\log M)=O(\log a)`$ trials. For these charges a mobile field of length $l$ stays next to a marked work location on spare tracks. Sweep to shift it one site, retaining a bit in control, and return in $`O(l+1)`$ moves. Compare, increment or subtract a unit by sweeps. A constant number of fields can use parallel tracks. Stationary counters are left behind when the head makes a trip solely to access a local record. Copying the tracks and returning to previously marked sites are charged, and all records occupy constant tracks on the padded tape. The large allowances use integer parameters in headers, independent of the real input. A fixed control covers all sufficiently large sizes and can treat the finitely many smaller sizes directly. This proves the stated clock guarantee.
