# A delayed column needs no additional real input signal

**Candidate universal transfer.** Use the [pinned signed model](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/signals.md) with
```math
 m=2^a,\qquad w=a^2,\qquad c=a+1+w,\qquad
 k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor,\qquad N=5m+4c .
```
Let $A,B$ have the same full logical profile, including the named patterns through $k$. Suppose $A$ admits a fixed exact reader with $`O(m)`$ worst movement. Then $B$ has a fixed reader with **one** target layout per size, four equiprobable initial preparations, and
```math
 O(m(\log a)^4)
```
worst movement over all finite inputs and all preparations through halt. It accepts every positive on every preparation. A negative is accepted on at most one. No bound on the separation of any two source slots or the number of unresolved incidences in [the previous test](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/combined.md) is needed. The linear paid gate hypotheses can be retained.

The first new ingredient is the [event procedure](clock.md). By measuring a sparse positive trajectory at replay points, it can supply a known later event exactly or fail. This also works for the end marker. The second is the distinction between a column inside the row pair and one outside it. A column supplied at an absolute position inside the pair absorbs timing errors in the earlier gap. In that case the **late row slot** will be common to two acceptances.

## Model

Each base row $x$ has $a$ digits. The base columns are those digits, zero and $w$ data bits, distinct up to complementation. Require one signed row and one signed column selected, both with exact mirror copies. With hits $`(x,\alpha),(z,\beta)`$ require the parity of the $m$ payload bits to equal $`B_z(x)\oplus\alpha\oplus\beta`$ for target acceptance. Reject every other word, including every length different from $N$. The [full comparisons](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) are on the logical word. Each physical layout permutes all $N$ slots. The input goes one way, can pause and has a permanent marker. The one work head moves locally on a writable tape at unit cost. There is no position test, clock, reset or jump. Each initial tape, state and head origin is common to all inputs of the decision and size. The target draws its preparation independently of the word, with fixed deterministic control thereafter.

## Placement before the draw

Use zero-based positions. A row is blue if the data words agree and red otherwise. On blue, write $`p\lt r`$ for the absolute source positions of a **signed** row. Let $b$ be the number of signed blue rows. In order use

1. the payload and one copy of the signed columns,
2. one copy of the signed rows, red first in address and sign order, then blue by increasing $p$,
3. the second signed column list in the same order as the first,
4. the second signed row list, red in the same order as before, then blue in an order specified below.

Choose a positive integer $`a^{10}\le L\le a^{20}`$ that divides no nonzero difference of source column positions. The [nondivisor argument](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/close.md#later-signals-and-fixed-events) applies to the product of $`O(c^2)`$ differences of at most $N$. Mark literal exceptions whenever $p$ or $r$ has the residue of **any** column slot modulo $L$. There are $`O(c(N/L+1))=O(m/a^6)`$ such rows since their slots are distinct.

For a signed blue row let $j$ and $t$ be its first and second indices in the respective blue lists. Use the [shift packing](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/signals.md#one-permutation) on all $b$ rows, keeping exceptions in both lists. Except for $`O(m/a^6)`$ further rows,
```math
 t=\lfloor r/L\rfloor+h
```
for a shift $h$ with a short directory index. In detail take all literal if $`b\le\lceil N/L\rceil`$. Otherwise within each residue class the quotients are distinct modulo $b$. With $v$ remaining quotients there are at least $v$ free slots. Some cyclic shift hits at least $`v^2/b`$ free slots. Repeat until at most $`b/a^{26}`$ remain in this class, requiring at most $`1+a^{52}`$ shifts per class. A shift and wrap bit specify $h$. Pair the leftover entries arbitrarily and mark them literal. There are at most $`Lb/a^{26}\le b/a^6`$ of these. Also mark the final $`\lceil N/L\rceil`$ first indices and the first and last that many second indices.

## Reaching a regular blue hit

Read the exact payload and first column list, requiring one hit. Keep its signed index $u$, its base column and its **normalized sign**, the actual sign plus the payload parity modulo two. Reject absence of a first-list row hit. Up to the first such hit monitor the exact field boundaries and reject premature markers.

On red or a literal exception use the [direct check](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/signals.md#what-the-first-scan-supplies). Red records use the [aligned description of the whole changed words](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md#recovering-complete-words). Store the row word and both ranks for an exception. Exact remaining zero counts, parity and marker suffice.

A regular blue hit supplies $p,j$, the shift index, $`r\bmod L`$, and the rank of $r$ among all column positions in source order, meaning the number of them preceding it. Use the prepared bitmap of all earlier signed blue positions with these short records at set bits. The last rank determines how the **normalized** column positions $`c_1\lt c_2`$ are placed relative to $r$. The corresponding comparisons with $p$ use the exact first position. All three remaining **real** gaps in a structurally correct word have length at least $`\lceil N/L\rceil`$. Their lengths and separators are
```math
 \begin{array}{c|c|c}
 &g&\text{separator}\\[0pt]
 1&b-1-j+u&1\\[0pt]
 2&2c-1-u+2m-b+t&1\\[0pt]
 3&b-1-t&\# .
 \end{array}
```
The earlier column index $u$ is the actual signed index here even if the normalized sign differs.

## One run with index $i$

Choose $`i\in\{1,2,3,4\}`$ uniformly at initialization. The intended virtual source has ones precisely at $`p,r,c_1,c_2`$ and length $N$, with zero virtual payload. A regular blue target of correct structure is positive exactly when this source word is positive.

First script all column ones before $p$ using the [column-only prefix script](https://github.com/amcnamara/research-complexity/blob/0b529cd51652c473ec1f9ab40eecd84b99dda749/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interleaving/transfer.md#blue-hit-and-the-prefix-script). Store for each earlier column event the source work cell on fresh request and its ordinal there along the column-only dummy run. Install local counters at those cells and supply zeros by default, ones when their counters expire. Stop just after supplying the last earlier one. An absent required request forces rejection. If there are no earlier ones begin at the initial request. Record the simulated path from the start as required by [the clock](clock.md#directories-and-live-records).

The three real signals supply the following virtual events. Every virtual gap length is computed from the **intended** positions.

| Signal | Rate | Virtual event | Previous intended position |
| --- | --- | --- | --- |
| First remaining real one | $`iL`$ | First row one at $p$ | Last preceding column, or $`-1`$ |
| Second remaining real one | $L$ | Second row one at $r$ | Last column strictly between $p,r$ if present, else $p$ |
| Real marker | $L$ | First column strictly after $r$ if present, else the virtual marker | $r$ |

Supply **every** column strictly between the row hits by a clock call after the first timed one, before timing the second. If the real marker supplies a column, use the clock for any further column and then for the virtual marker. Each call begins immediately after a supplied one. The simulation can pause the real input even at its permanent marker. Continue the source through halt. Reject on any failure.

To time a gap use its real zero count $g$, intended virtual zero count $V$ and rate $d$. Spend $`g-\lfloor V/d\rfloor`$ real zeros by countdown at the first hit site, then feed $`V\bmod d`$ virtual zeros and $d$ more per remaining real zero until the prescribed separator. Reject any wrong separator or failed delay. Feed the virtual event there, respecting fresh requests. The delay is nonnegative by the margins. For gaps two and three the only unknown long value is $r$. It has the same coefficient in $V$ as $t$ has in $g$. Both rates are $L$, so $`dg-V`$ is known exactly since $`Lt-r=Lh-(r\bmod L)`$. This gives both the remainder and the delay as in [the original calculation](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/signals.md#spending-a-real-gap). All long gap arithmetic stays at the first hit. The rate, remainder, event names and routing labels take only $`O(\log a)`$ mobile bits.

On an intended positive the source is an actual accepting weight-four trajectory. Induction over these events and [completeness of the clock](clock.md#statement) gives acceptance at every rate.

## Why two acceptances force a target positive

Consider the same real word at two distinct indices. Both acceptances in a regular blue branch have the same first hit and $u$, with exactly two further real ones followed by the marker. Let $`d,e,f`$ be the integer discrepancies of the three real zero counts from the intended ones, allowing arbitrary length. A successful timing step changes its virtual gap by its rate times the discrepancy. A successful clock step fixes its event at the requested absolute position even on this history.

The virtual word at either acceptance has weight four and exact length $N$. Its row events retain the residues of $p,r$ modulo $L$, by induction over fixed and timed events. Neither can occupy any source column slot. Each column event retains the residue of its own intended column slot, so exact acceptance and column residue separation force it to be exactly there. In particular the event timed by the real marker, whether a column or the end, has zero displacement.

At index $i$ the earlier and later virtual row events and the displacement of the third timed event are therefore
```math
 \begin{aligned}
 p_i&=p+iLd,\\[0pt]
 r_i&=r+Le+\delta iLd,\\[0pt]
 0&=(r_i-r)+Lf ,
 \end{aligned}
```
where $`\delta=1`$ if no selected column is strictly between the two rows and $`\delta=0`$ otherwise. In fact the last equation makes the later row position **common to both acceptances in either case**. That physical slot has a unique mate. Both earlier positions must be that mate, so $`d=0`$. The true earlier slot now forces $`r_i=r`$, giving $`e=f=0`$. Every real gap has the intended length and all real selectors are correct. The simulated acceptance at the normalized sign implies the target parity check. This proves pointwise error at most one quarter, even on arbitrarily long wrong lengths.

## Movement and scope

Use the [earlier direct storage and movement bounds](https://github.com/amcnamara/research-complexity/blob/ccdb5df8f5ca645fbac0707a81541b4c6223580f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-quarter-start/signals.md#work-accounting). In aligned blocks of $`q=2^{a-\lceil40\log_2 a\rceil}`$ addresses there are $`O(q(\log a)^3)`$ cells and one local red lookup costs $`O(a^{24}(q+1))`$ moves. Counts and offsets in the first-position bitmap are local to blocks of $q$ positions. Long literals and exceptions together cost $`O(m)`$ cells, at most $`O(qa^2)`$ per block. Even $`O(qa^4+\mathrm{poly}(a))`$ local setup work is $`o(m)`$. Locate the scripted source sites by short block names and local offsets from replicated directories. Tick the constantly many script counters during simulation at their sites. Decrement with the low bit fixed, marking the highest one. The total number of trailing zeros over countdown from $z$ is $`\sum_{j\ge1}\lfloor z/2^j\rfloor\le z`$, covering returns as well. Thus all these stationary delays and ticks cost $`O(m+\mathrm{poly}(a))`$ in total beyond setup.

The source span and all clock tracks occupy $`O(m)`$ cells together. All replay passes stay on that portion, at cost $`O(m(\log a)^2)`$ moves in total. Entering a real gap, ending a batch for a real zero, or feeding a new virtual bit need not end a local recording chunk. The simulated work head can drive the real input and keep the clipped chunk registers live throughout. Flush a partial chunk at the bounded number of parks, call boundaries and trials. The stationary guard from the clock limits fresh bit supplies to $`O(m)`$ on a committed simulation or one trial. A batch for a real zero always requires a fresh supply unless a failure ends the run. No overlong real word can force unbounded work. Retrieving the timing parameters and returning to the suspended head takes a bounded number of trips over the whole $`O(m(\log a)^3)`$ area with short registers. Their cost and the direct scans fit $`O(m(\log a)^4)`$.

All rate choices, script counters, sampled cuts, piece phases, directories and block descriptions are in preparation. The choices in the existence proofs can be fixed for all four starts. The only random choice needed by the target is the initial rate index. Control after preparation is fixed, including for the finitely many sizes handled separately. The same argument with any fixed number $`s\ge2`$ of distinct positive rate indices gives error at most $`1/s`$. No two simulations are run concurrently on the input.
