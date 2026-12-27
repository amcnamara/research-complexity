# Full transfer with interleaved selectors and payload

**Yes.** Use the [pinned signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) with $`m=2^a`$, $`w=a^2`$ and $`k=\lfloor a/2\rfloor`$. Let $A,B$ have identical full profiles. Given **any** exact fixed reader for $A$ with worst-case work movement $`O(m)`$ through halt, there is an exact fixed reader for $B$ using
```math
 O\big(m a^{3/4}(\log_2 a)^{4/3}\big)=o(ma) \qquad (1)
```
work moves through halt on **every finite word**. The original input permutation may mix all the slots arbitrarily. The new permutation moves only slots belonging to rows on which the data differ. This is an upper bound on the unrestricted target optimum. No limit on the number of differing columns or hypothesis on gate cost is needed.

The decisive point is the first **row** one. Before it we may have seen both column ones and many payload ones. Keep the column information and the parity of the payload so far. At the row hit there is a replacement for the entire preceding input with at most three ones. Its last unknown parameter before the hit is one bit. The work head can be placed within a short distance of the two possible replay locations at once, by using two tracks of different periods. We keep the real suffix, including any delayed consistency checks, intact on the branch that needs the source.

## Model and inherited information

The logical fields $`I,J,y,K,L`$ have lengths $`2m,2c,m,2c,2m`$, where $`c=a+1+w`$. The total is $`N=5m+4c`$. The selectors $I,J$ must have one hit each at signed indices $`(x,\alpha),(z,\beta)`$. The fields $K,L$ must be the reversals of $J,I$ respectively. There are $`4m`$ physical row slots and $`4c`$ physical column slots including both copies. The base columns are the address digits, zero and the named data, distinct up to complementation. Acceptance for $B$ requires the structural checks and
```math
 \bigoplus_i y_i=B_z(x)\oplus\alpha\oplus\beta .
```
All other finite words must reject. The full comparison keeps the logical cuts with coherent identifications, residual graph except the specified pivot label, payload tables, labelled counts, recovery bits and joint patterns through $k$ with digits, complements and doubled rows. Physical permutations do not alter these observations.

Each reader has fixed deterministic control, a pausable one-way input with permanent end marker, and one local two-way read-write work head. Work moves of one cell are charged. There is no position readout, clock, jump or reset. A fixed number of tracks share this head. The initial work contents, position, state and input permutation are free to prepare for the decision and size, and are common to every input. The target control may depend on the source control. There are no random coins.

Color all four slots of a row **red** if the data words of $A$ and $B$ there differ and **blue** otherwise. Use two ingredients from the parent.

1. By the [whole-word lemma](https://github.com/amcnamara/research-complexity/blob/915639417fa403f7c9d2c56db2144386e1a1b349/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-scrambled-rows/words.md), in any aligned block of $`q=2^{a-b}`$ addresses with $`b=\lceil40\log_2 a\rceil`$ fixed high digits, $`O(qR)`$ cells give the change flags and **all** data bits on every changed row, for $`R=\lceil a^{1/4}(\log_2 a)^3\rceil`$. Given a local row and a column, the single-head lookup costs $`O(a^{24}(q+1))`$ moves. The signed comparison supplies the required joint base counts. This is the substantive prior mathematical premise.
2. Use the [red permutation](https://github.com/amcnamara/research-complexity/blob/915639417fa403f7c9d2c56db2144386e1a1b349/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-scrambled-rows/movement.md#model-and-target-permutation). In the red subsequence place the changed addresses in increasing order. Within each use sign zero then one, with each $I$ slot immediately followed in this subsequence by its $L$ mate. Keep every blue, column and payload slot fixed. The physical spacing between successive red slots can be arbitrary.

On any physical word containing a one at a blue slot, acceptance in either layout forces its identical mate and **all red slots zero**. The selected row is unchanged and the remaining tests coincide. Thus the verdicts agree in both directions, including on invalid words. This observation requires no ordering of the other slots.

## What a prefix determines

Number slots from zero. Scan in physical order to the first row one at position $j$, leaving that bit held on the real input. Reject if the marker or the end of the $N$ slots comes first. The scan uses prepared slot labels, with the following rules.

* Accumulate the parity of all payload slots so far in one bit $e$.
* Let $u$ initially be empty. For each signed column call the first of its two slots earlier. While $u$ is empty, a column one must be at an earlier slot. Save its signed column as $u$. From then on every column bit must agree with the exact pair specified by $u$. Reject any violation.

Only $`O(\log a)`$ bits of information are needed. Until the first column one, all column values observed are zero. Once $u$ is set, those prior zeros are consistent with the chosen pair because its earlier slot has just arrived. The only change of the column information is from empty to one of $`2c`$ possibilities. The **locations** of the slots are supplied by the prepared scan, never read from the input head.

For each such $u$, including empty, and each $`e\in\{0,1\}`$, define a physical word of length $N$ $`W(u,e)`$ with all row slots zero, just the selected column pair set to one if $u$ is present, and all payload zero except the **first physical payload slot** set to $e$. These words are preparation data and need not be accepted.

On reaching $j$, replace precisely the prefix of length $j$ by the corresponding prefix of $`W(u,e)`$. All row and column bits in that prefix agree. If it contained payload, its first payload slot is included, so the replacement has the same parity. Otherwise $`e=0`$. The concatenation with the actual suffix starting at $j$ has the same length. At correct length its structural tests and total parity are unchanged. At any other length both words must reject. On a blue hit it therefore suffices to obtain the **source** verdict on this concatenation. The replacement is an internal simulation, unrelated to the distinguished logical pivot used for the profiles.

## Grouping the real scan

Let $`T=O(m)`$ bound source work moves. On each word $`W(u,e)`$ record the source path just before each fresh slot request, including at the start. A pause on a previously supplied symbol is not a fresh request. Let $`M_j(u,e)`$ be the cumulative work moves at request $j$. If the machine halts without requesting all slots, remember the first absent request and extend the move counts constantly at the final move count. All counts are nondecreasing and at most $T$.

Set
```math
 G=\left\lceil\left(\frac{a}{R\log_2 a}\right)^{1/3}\right\rceil,\qquad
 H=\lceil m/G\rceil .
```
Here $`G\to\infty`$, $`R q=o(H)`$ and $`a^{24}(q+1)=o(m)`$. Let $`X_j`$ be the target base address at the last red slot up to and including $j$, zero if none. This is nondecreasing. Define coarse groups by equality of
```math
 \left\lfloor\frac{j+R X_j}{H}\right\rfloor .
```
Ignore empty groups throughout. There are $`O(RG)`$ coarse groups. A group contains at most $H$ physical slots, and the red addresses in it have span at most $`H/R`$ measured by last minus first. The complete digit blocks intersecting this address interval, including holes, take
```math
 O\big((H/R+2q)R\big)=O(H)
```
cells. A group with no red slots needs none.

For a fixed $u$ refine the coarse groups by the additional bin number
```math
 \left\lfloor\frac{j+M_j(u,0)+M_j(u,1)}{H}\right\rfloor . \qquad (2)
```
This common refinement still has $`O(RG)`$ groups for that $u$, since the new number changes at most $`(N+2T)/H`$ times. In any refined group starting at $p$, for each parity $e$ and every $j$ in it,
```math
 (j-p)+\big(M_j(u,e)-M_p(u,e)\big)\lt H . \qquad (3)
```
A very long work detour may skip many bins. It is never charged as short replay within one bin.

The real scan follows the refinement for the current $u$. At the one possible change of $u$, start following the new refinement at the **next** physical slot. If this is inside an existing group, use the suffix beginning there as a group with its own $p$. All possible change positions are earlier column slots, only polynomially many in $a$. This rule also handles a switch immediately before the first row hit. The next scan position is never consumed twice. Every actual scan up to a hit visits only $`O(RG)`$ refined groups, even though preparation covers all signed columns. Parity changes do not cause any switch.


## Preparing two possible work locations

The remainder of the proof accounts for physical placement and movement. A **bank** is the tape interval for one coarse group. A **slab** is one of its consecutive pieces, each holding $H$ simulated work cells at fixed spacing, with other tracks. We take enough fixed tracks or fixed spacing to accommodate $`O(H)`$ cells of auxiliary information per slab. Work coordinate zero is the source's own starting position.

Cover the source work interval $`[-T,T]`$ by $D$ consecutive blocks of $H$ cells with padding at the ends, where $`D=O(G)`$. Use $`D(D+1)`$ slabs per bank. Number them from zero. In slab $i$ place the following on separate work tracks.

* On track zero put block $`i\bmod D`$ of the **initial** source tape.
* On track one put block $`i\bmod(D+1)`$ of the same initial tape, with index $D$ denoting one extra padding block.

The repetitions begin at slab zero and are complete. Each occurrence of a genuine block belongs to a whole source copy on its own track. The neighboring physical sites represent the next or previous simulated cells, including at interior block boundaries. Mark the original head in each period. The source can never need a cell beyond its copy on a continuation with at most $T$ work moves from the start.

Now fix a possible refined group with start $p$ and column information $u$. For each possible parity $e$ find the block $`b_e`$ of the work head at request $p$ in the corresponding preparation run. Use any block if the request is absent. Even when the two locations are far apart in the simulated coordinates, **one slab suffices for both**. Select
```math
 i=b_0+D r,\qquad 0\le r\le D,\qquad
 r\equiv b_0-b_1\pmod{D+1}.
```
Indeed $`D\equiv-1\pmod{D+1}`$, and $`0\le i\lt D(D+1)`$. Print this choice in the routing information. The selected slab holds the block of each possible checkpoint on its corresponding track. Both are still in their initial condition. The head will reconstruct only one checkpoint, only after the real hit.

Each slab of the bank also has its own complete copy of the following auxiliary data.

1. An ordered strip of one tag per physical input slot of the coarse group. It distinguishes payload, column, blue and red, and earlier and later copies. A red slot carries its target sign. The few column slots carry their signed names. Include boundary marks and routing information as detailed below.
2. The complete red block descriptions for this coarse group, in increasing order. The header records the number of red slots preceding the coarse group, the first installed block name and the number of changed rows before that block, when applicable.
3. Polynomial-size directories and scripts, working marks and space for local counters. The number of possible $`(u,e,p)`$ triples is polynomial in $a$. All selected slabs, periods and banks have polynomially many choices. A script contains a constant number of work coordinates, ordinals and slot indices of $`O(a)`$ bits each. It also gives the first absent request if any. These fields need no encoding at each input slot. Any fixed polynomial overhead per slab fits within $H$ for sufficiently large $a$.

The data occupy $`O(H)`$ per slab as claimed. The initial source tracks are not used for scratch during the search.

## Reaching a group without carrying the hit address

A table indexed by the current group identifier and column information gives the next group identifier, bank and selected slab. At a first column one use the signed column name to obtain the group beginning immediately after that slot. Include a terminal instruction for the end of the $N$ slots. There are polynomially many identifiers. The initial choice and all these transitions can be printed in preparation.

Within each strip, place short directories **only at the polynomially many possible boundaries** and at column slots. At a boundary print which groups start or end there. A switch inside a former group gets its own start mark. Directories may be inserted between consecutive strip tags while keeping the strip on its own tracks. They consume polynomial extra space in the entire slab. Thus the scan can walk to a specified start, process the actual slots and stop at a specified end by matching short identifiers. In particular it never decrements an $a$-bit countdown per slot to find the start of every group.

Use delimiter marks on banks and slabs. A traversal to the next group can first find the start of this bank, move to the designated bank (the same or next one), then select the slab, all by linear sweeps and small identifiers. The real input is paused between groups. A register of $`O(\log a)`$ bits travels with the head on scratch tracks. Shift the window one site by a sweep and return. At each header one can look up an identifier or a transition by direct comparisons of polynomial cost, and the number of headers and group visits is polynomial. All counters have printed widths. Work to reach and scan any one group is bounded by
```math
 O\big(D(D+1)H\log a+\mathrm{poly}(a)\big).
```
On a marker or on the last slot without a row hit, reject as above. Otherwise mark the current slab and the hit on its strip. All subsequent uses of **long** registers are local, except that a counter may follow a short replay whose movement is bounded by (3).

## Blue hit and the prefix script

A later blue hit cannot be the first row one of a valid word. Reject it. On an earlier blue hit use the now known $u,e$ and current group start $p$. A sweep back to the group start counting real slot tags gives $`v=j-p`$ in a mobile register. Compute $`j=p+v`$ locally. If request $j$ is absent on $`W(u,e)`$, reject. The source halted on the known prefix without using that slot. Its verdict must have been rejection because $`W(u,e)`$ has no row ones. It would give the same verdict on the normalized real word. This handles early halts even for a false length or a prefix already excluding every possible completion.

For a present request $j$, request $p$ exists too. Leave a copy of $v$ and the short replay instructions in the selected slab. Use the period on track $e$ containing this slab. The following procedure starts at its original source origin and reproduces the configuration **at** $p$ without a mobile slot index.

In preparation record an event for each one of $`W(u,e)`$ strictly before $p$, and a stop event at $p$. At most four events are needed. Each event gives

* its work cell at that fresh request,
* the one-based ordinal of this request among fresh requests at **that cell**, starting at the beginning of the run,
* the action, supply one or stop before supplying anything.

Set up one auxiliary track per event with a local countdown at the recorded cell. To reach a cell, walk to the intended work block of this period carrying only a polynomial-range script identifier, event number and block or slab numbers. Each slab has a directory from which its **local** offset and the ordinal can be obtained afresh. Carry the full offset only within that slab. Place the low bit of the counter at the event cell. Leave room on scratch tracks on either side or at bank ends for $`O(a)`$ bits of margin. Setup uses $`O(DH\log a+aH+\mathrm{poly}(a))`$ moves for the constant number of events. In particular the unknown $v$ need never travel to the origin.

Run the original control on the selected track. Before each fresh supply, tick each live event counter at the simulated head's current site. When one expires, execute its action and disable it. Supply zero if none expires. The stop test has priority over any supply. Several events may share a site but have distinct ordinals there. Tick them all at that request. A source pause on an old symbol triggers no tick. These rules follow $`W(u,e)`$ to request $p$ by induction. All earlier event ordinals agree at every step of this induction. At the stop, the work head is in the very slab containing $v$. This is also valid for $`p=0`$.

For a countdown starting at a positive integer $d$, mark its highest one. Flip trailing zeros and clear the first one, restoring the low-end position. When the high mark is consumed, lower it by one or flag expiry at the low end. The total outward steps through expiry are $`\sum_{i\ge1}\lfloor d/2^i\rfloor\le d`$, with equal return cost. Thus even if all requests occur at one cell, all event counters together cost $`O(N)`$ moves after setup. During counter operations the simulated site, state and held symbol can be preserved with marks and finite control. The script runs the **actual prepared source**, including all writes and pauses. It is not a free installation of a checkpoint.

Mark the stopped site and fetch $v$ within the same slab. With the real bit still held, simulate $v$ fresh slots of $`W(u,e)`$ and the intervening work up to the fresh request for $j$. Use a mobile $`O(a)`$-bit register for the index and at most three prescribed one positions. Each supply or unit of simulated head motion costs $`O(a)`$ moves, and source stationary steps on an already supplied bit need no register movement. The period is contiguous, so crossing a slab seam costs only a constant number of physical steps before charging register shifts. By (3) the cost is $`O(aH)`$, also when this short replay leaves the original slab. With $`v=0`$ no replay is needed.

Now the prefix is fully synchronized. Run on the real input beginning with the held row one, using the actual marker if reached. There is no lookahead, further labeling or register transport in this continuation. The whole simulated source run is on one finite physical word, of the actual input length. It costs at most $T$ source moves and halts even for arbitrarily long faulty inputs. By the prefix and blue implications this gives precisely the target verdict.


## Red hit and direct validation

Reject a later red copy. On an earlier one, save its sign. Count red tags in the **whole coarse strip** strictly before the marked hit, and add the header count of preceding red slots. Let $r$ be this total. The zero-based changed-row rank is $`\lfloor r/4\rfloor`$. Subtract the number of changed rows before the first installed block. Count down this difference over the changed flags, obtaining the selected record and its local digit address. Keep them marked. The calculation uses all four slots of each changed address, even if a group split a pair. It costs $`O(aH+\mathrm{poly}(a))`$ moves because the entire directory is in this slab. Return to the marked hit.

Consume the held one. Continue on the rest of this coarse strip and then **one** strip of each later bank. Require the next red slot to contain the mate one, and every other remaining row slot to be zero, including every blue slot. The next red slot is exactly the required mate regardless of intervening columns, payload or group boundaries. Continue the column and payload checks already in progress. Require a mate for the row hit and a selected signed column. Because the column scan covers all physical slots and requires its exact pair, this also enforces the second column one. Check that the actual marker occurs immediately after slot $`N-1`$, rejecting any earlier marker or extra bit.

Walk back to the marked slab with the signed column, row sign and total parity. These take only $`O(\log a)`$ bits. Read the digit or zero directly, or use the whole-word lookup for a data column. Test the target parity equation. Across all banks the remaining validation and return cost $`O(RG D(D+1)H\log a+\mathrm{poly}(a))`$, plus one local lookup. The branch uses no source simulation. With no red rows it is never taken, and with no blue rows it suffices on its own.

## Accounting

There are $`O(RG)`$ visits to refined groups before the first row one and at most that many further bank traversals on the red branch. A bank costs $`O(G^2 H)`$ sites. All repetitions and the motion needed to choose them are included. Long local moves and the short replay are charged only at the hit, with a constant number of event installations. Therefore the total is
```math
 \begin{aligned}
 O\big(RG^3 H\log a+aH+T+N+a^{24}(q+1)+\mathrm{poly}(a)\big)
 &=O\big(m(RG^2\log a+a/G)\big)\\[0pt]
 &=O\big(m a^{2/3}(R\log a)^{1/3}\big).
 \end{aligned}
```
Here $`H=O(m/G)`$, the unrounded value defining $G$ tends to infinity, and $`q\le m/a^{40}`$. Substitution gives (1), since $`a^{-1/4}(\log a)^{4/3}\to0`$. Finitely many small sizes can be handled by direct finite tables with a larger fixed control.

Every bank and script is common to all inputs. Polynomially many choices are indexed by short labels during travel. No unbounded counter is in finite control. No hypothesis is made on where the source first requests a slot, how often it visits a work cell, where it checks a copy or whether it defers its decision until after seeing the marker. The only preparation runs used for the blue branch are genuine finite runs of the source on specified words. The proof does not bound the time for constructing a preparation.
