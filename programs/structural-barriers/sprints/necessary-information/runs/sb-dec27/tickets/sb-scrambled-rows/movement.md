# Transfer through an arbitrary order of the row slots

**Yes.** In the [assigned signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) put $`m=2^a`$, $`w=a^2`$ and $`k=\lfloor a/2\rfloor`$. Let $A,B$ have the same full profile. Suppose $A$ admits an exact fixed reader with $`O(m)`$ work movement, with all row slots first, all column slots next and the payload last. **Each of the three permutations is arbitrary.** Then $B$ admits an exact fixed reader with worst-case work movement through halt
```math
 O\big(m a^{5/8}(\log a)^{3/2}\big)=o(ma) . \qquad (1)
```
This is an upper bound on the optimum over all target layouts. The construction can keep the same three parts. It reorders only physical slots of rows having at least one differing data bit. There is no hypothesis on work visits or request locations. The linear gate bounds and the limit of $a$ differing columns can both be dropped.

The point of changing the layout is to give a first hit two different uses. An unchanged hit selects a source computation in its original coordinates. A changed hit selects a **complete** local target description, including answers to queries about common columns. We never need a directory translating an arbitrary permutation of row names.

## Model and target permutation

Each base row $x$ is an $a$-bit address. There are $`c=a+1+w`$ base columns, the digits, constant zero and named data columns, distinct up to complementation. In logical order the fields $`I,J,y,K,L`$ have lengths $`2m,2c,m,2c,2m`$. There must be a single one in each of $I,J$ at signed indices $`(x,\alpha),(z,\beta)`$, with $K,L$ the exact reversals of $J,I$ respectively. Require
```math
 \bigoplus_i y_i = B_z(x)\oplus\alpha\oplus\beta.
```
Reject every other finite input. The physical order has $`4m`$ row slots, $`4c`$ column slots and $m$ payload slots, including both copies of both signs in the first two counts.

Keep all logical observations of the pinned comparison. These include the coherent cut identifications, residual graph with the specified missing pivot label, payload tables, labelled counts, raw recovery bits and named patterns with complements and doubled rows. The proof only uses the named base counts through $k$ with the digits included. Permuting slots for implementation does not change any logical observation.

The machine has deterministic finite control, pausable one-way input with a permanent marker and one local two-way read-write work head with unit moves. Work moves alone are charged. Each fixed control and work alphabet are independent of size. The target control may depend on the fixed source control. The prepared tape, initial state and head position and input permutation may depend on the decision but are common to all words at that size. There is no random input, extra head, clock, free coordinate access or reset.

Call a row changed if the two data words there differ. In the **source** layout color all four slots of each changed row red, and all four slots of every other row blue. Leave every blue, column and payload slot in place. In the red subsequence alone, use increasing base address, and for each changed row put the slots in this order.
```math
 (\alpha=0,I),\quad(\alpha=0,L),\quad(\alpha=1,I),\quad(\alpha=1,L).
```
The matching positions in $L$ are the appropriate reversed indices. This is a fixed permutation irrespective of the input. Consecutive red slots can be separated by an arbitrary number of blue slots.

Here is the property that makes this permutation usable. On **any** finite physical word with its first one in a blue slot, the two decisions in their respective layouts agree. Indeed an acceptance in either layout requires the only other row one to be the mate of that blue slot. It is at the very same physical position in both layouts. Every red bit must then be zero and the selected data coincide. Column validity, signs, parity and length coincide as well. On a faulty word, this two-way implication between acceptances is still valid. In particular we need no per-slot map to feed the remaining row bits to the source on this branch.

## Three costs in the grouping

Set
```math
 R=a^{1/4}(\log_2 a)^3,\qquad G=\lceil\sqrt{aR}\rceil,
 \qquad H=\lceil m/G\rceil,\qquad b=\lceil40\log_2 a\rceil,\qquad q=2^{a-b}.
```
Use sufficiently large $a$ throughout. By the [whole-word lemma](words.md) each aligned block of $q$ addresses has $`O(qR)`$ prepared cells giving both full words on changed rows, with flags on all rows and access costing $`O(a^{24}(q+1))`$ within a selected block. Only one such access is needed. We have $`q\le H`$, $`a^{24}(q+1)=o(m)`$ and $`HR=o(m)`$.

Use the [chronological restart](https://github.com/amcnamara/research-complexity/blob/95af0fed1a50fe70913d044ac285edcce8b87fe6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-concentrated/transfer.md#placing-the-copies) with a third term. A fresh request means the configuration just before first using the next input symbol, also at the start. Pauses on a held symbol do not advance this count. Let $T$ be a bound of order $m$ on all source movements through halt. For each signed **blue** row take the earlier of its two physical slots. If any exist, let $`J_*`$ be the last of these earlier slots, numbering physical positions from zero. There is an accepting source word with its first one there, by selecting that row, a valid signed column and matching payload. Consequently the zero history up to the request for $`J_*`$ exists. Let $`M_j`$ be the cumulative work moves before request $j$ on that history. Extend the numbers constantly beyond $`J_*`$ without simulating any further. With no blue rows put all $`M_j=0`$. In this case no source copy is needed.

For every physical row slot $j$ let $`X_j`$ be the **target** base address of the last red slot at or before $j$, and zero if there has been none. It is nondecreasing, even if many unchanged addresses are skipped. Divide the slots into consecutive groups by equal values of
```math
 \left\lfloor\frac{j+M_j+X_j}{H}\right\rfloor .
```
Omit empty bins. Since all three terms are nondecreasing and their sum is bounded by $`5m+T`$, there are $`O(G)`$ groups. From the first slot $p$ of a group to any slot $j$ therein,
```math
 (j-p)+(M_j-M_p)+(X_j-X_p)\lt H . \qquad (2)
```
The three terms bound respectively the request strip, the replay work and the **span in sorted address space**, including holes. The third is needed because a short list of changed rows can be very sparse in the whole cube. The scrambled source addresses of red slots have no role in (2).


## Contents of a group

Prepare disjoint group intervals in input order, each of length $`O(m)`$. All tracks share the one work head. Each interval has an origin, end marks and the following information.

* A strip starting at the origin has one cell per physical slot in the group. Print its color, whether a blue slot is earlier, and the sign and copy type at a red slot. The header includes the number $e$ of red slots strictly before the group. Tag the end of the last strip.
* If the group has an earlier blue slot, store the full source configuration just before request $p$ on zeros, translated with its work head at this origin. Copy a radius $T$ of work symbols on a separate track, with the finite state at the origin. Any continuation on a finite input with this prefix has enough room. The history to $p$ exists since $`p\le J_*`$. No unread input is stored.
* If the group contains red slots, install the complete blocks from the one containing its first red address to the one containing its last. Store the number $f$ of changed base addresses **strictly before the start of the first installed block** and its block name. The address width bound in (2) uses at most $`2+H/q`$ blocks, costing $`O((H+q)R)=O(HR)`$ cells. This includes unchanged flags even between widely separated red addresses.
* Store local scratch and a polynomial-size directory giving the column permutation, parameters, lengths and bit widths. End tags and prepared tracks specify each sweep. Position the strip, directory and installed blocks within $`O(HR)`$ of the origin, overlapping the source on separate tracks. None requires a full address transported over the radius of a source copy.

## One pass through the input

Walk the strips in order consuming a bit at each slot and keeping the input paused between strips. Reject a marker before the first one or the absence of a one throughout these strips. At the first one leave that bit unsupplied, mark its site and its group and take the branch indicated there.

**Blue.** Reject a later copy. For an earlier copy let $`u=j-p`$, obtained by a return sweep counting preceding cells in the present strip. Start the source at the stored configuration and supply $u$ virtual zeros with the real input paused. Include all source work until the next fresh request, handling pauses on the last virtual zero. If $`u=0`$ do nothing. The configuration is now the true one just before $j$ by determinism. Run the source through halt on the actual stream starting with the held one. The suffix is supplied unchanged, including the actual marker if reached. This is exactly the source run on the physical word, so the blue implication proves correctness. Length validation and halting on every finite input are inherited even on malformed row pairs.

During replay carry the binary counter along with the work head in an auxiliary window. It takes $`O(a)`$ unit moves to decrement or to shift the window one site by a sweep and return. Use a zero flag after each decrement and hold the supplied bit through pauses. Stationary source steps on that bit need no counter motion. The strip count and replay together cost $`O(aH)`$ by (2). The continuation needs no mobile counter, since the reader simply passes on the live input. This branch adds at most another $T$ moves.

**Red.** Reject a later copy. Save the sign. Count the red slots strictly before the mark in this strip, obtaining $v$. The zero-based changed-row rank and the index among the changed flags in the installed blocks are respectively
```math
 r=\lfloor(e+v)/4\rfloor,\qquad r-f .
```
The first equality counts all four slots per changed address, even when the run is split across groups. The second accounts for partially used blocks. By ordered placement the address is present. Use a mobile countdown over changed flags, keeping the local row number and marking the selected record. This and the return to the hit cost $`O(aHR+\mathrm{poly}(a))`$ moves with a constant number of binary registers of length $`O(a)`$. All pointers are physical marks. In particular, recording an address separately at every physical slot is unnecessary.

Consume the held one. In the remaining strips require a one at the **next red slot**, zeros at intervening blue slots, then zeros on every remaining row slot. Reject an absent mate, premature marker or any incorrect bit. This checks both copies and uniqueness because the red projection pairs each signed row consecutively, including across group ends. It also checks every slot of the blue subsequence. No backing up of the input head is needed.

Pause the input at the start of the column part and walk back through the prepared intervals to the marked group. Read exactly $`4c`$ real column bits there. Using the local directory check the signed one-hot field and its mirror in their physical permutation, obtaining $`(z,\beta)`$. Read the selected digit, constant or target data bit from the marked record and its block using (1) of [the local lemma](words.md). Check exactly $m$ payload bits, their parity with the entry and both signs, and the next symbol being the permanent marker. A countdown with marked highest one suffices. Starting at the low bit, flip trailing zeros, clear the first one and return, lowering the high mark to its predecessor if consumed and declaring zero if there is none. Over $m$ decrements the total number of outward moves is $`\sum_{i\ge1}\lfloor m/2^i\rfloor\le m`$, and returns cost the same. This branch rejects wrong lengths without a promise. Reject at any fault.

## Costs and scope

In either branch the traversals across copies cost $`O(mG)`$ moves. They carry only finitely many bits. The full address is used in a single group. The total through halt on every finite input is
```math
 \begin{aligned}
 O\big(mG+aH+aHR+T+a^{24}(q+1)+\mathrm{poly}(a)\big)
 &= O\big(m(G+aR/G)\big)\\[0pt]
 &= O\big(m\sqrt{aR}\big).
 \end{aligned}
```
This gives (1) as $`R/a\to0`$. Finitely many small sizes can be handled directly with a larger fixed constant. A large jump in address, or a long work detour during a pause, can omit bin numbers and requires no extra copies. All cases, including no red rows or no blue rows, use the same fixed routines with prepared tags.

The construction applies to **every** supplied linear reader in the stated three parts. It bounds the target optimum by exhibiting one permutation. It makes no assertion about retaining an arbitrary original red order, or about a source whose row slots interleave with its column or payload slots.
