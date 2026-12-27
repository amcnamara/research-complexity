# Checking the forward construction at squared logarithmic distance

**Confirmed for the assigned statement.** For fixed $`(M,c)`$ with $`c\ge1`$, the [pinned CLOCK verifier](https://github.com/amcnamara/research-complexity/blob/3352be8b3eb7c38c18ca76192e0b9983cd5e2000/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-square/square.md) halts on every word and keeps distance at most $`h(m)^2`$ on every word of length $m$. Its raw accepted lengths are precisely $`G(t)`$ for legal accepting times using at most $`c h(t)^2`$ distinct cells on each tape. The increasing map preserves both exact and inclusive unary queries, including zero. The verdict is on the forward construction in `logic-clock-square` at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000` under `clock`. It does not assess reverse transfers, other equivalences or priority.

**Prior exposure.** I previously reviewed the flagged path statement, the square-root history with a checked cap, the all-word logarithmic gap and the fixed-power forward clock. I knew the row interface, repeated copies, marker tracks and prefix argument. I had seen the square ticket name and neighboring summaries. I did not recall a proof of this exact statement. The history and padding techniques overlap my earlier reviews.

**Independent test.** I froze an attempt to use the full final space allowance early, a last-move escape, false width choices near jumps of $h$, and malformed or shortened timer phases. Before reading the parent I derived a related construction using sparse digits. The central observation is that $`h(t)=\lceil\log_2(t+2)\rceil`$ is the bit length of $`t+1`$. Use that number of digits to select the space for the **whole** history. Charging space against each prefix's elapsed time would give the wrong answer.

For instance take $`c=1`$. Move right 25 times from the origin and then stay. A stop at time 30 has visited 26 cells against a limit of 25. One further stay changes the limit to 36, so the same excursion is legal at time 31. On the other hand, 24 right moves and a stay fit at time 25, whereas a 25th right move straight into acceptance fails. These cases separate terminal budget, prefix budget and failure to count the last position.

## Layout and time checks on the pinned bytes

**Fixed description.** First choose a finite data field of $`b_0`$ bits for flags, kind and payload. A history block carries $c$ adjacent cells of each tape and one joint instruction or legal stop, including state information. The size depends on $`(M,c)`$ alone. Then choose $`p\ge2`$ with $`b=b_0+p\le p^2`$, for example $`p=b_0+1`$, and put $`D=2^p`$. The lap index in $`[0,D-1]`$ belongs to the finite control. It need not be part of the data field. Even a very large header counter, block buffer or table of moves is finite for this description.

**Alignment.** Count genuine word bits crossed by each head, starting after their common move off the left marker. The heads read $D$ zero bits together. A short or wrong header can reject with zero separation. Validate one selected, final timer block with zero digit by moving only the leader. From here the trailer starts each comparison at the beginning of a validated row, the leader immediately after it. The immutable word makes the old data identical on the second read.

At level $j$ the row has $`j^2`$ blocks with $j$ selected, including both ends. This holds for one block. On growth, each old block consumes one new block in tandem, preserving selection and clearing the end flag. Each **old** selection mandates two unselected inserts read by the leader. The old end mandates one final selected append. The new counts are $`(j+1)^2`$ blocks and $`j+1`$ selections. Each new timer digit must be zero. Equal-width comparisons preserve both flags exactly. The trailer has traversed one whole old row at completion in either case, restoring alignment.

At the switch after a final lap, both options begin by reading a pair. Its new kind can therefore choose between the growth rule and the first history check without guessing, backing up or inspecting a position. In particular a one-block old row can be both selected and final. The verifier must process its two inserts and final append on growth, and process just the pair on a switch to history. A forged new flag cannot authorize another insert or cause a scan for a missing end.

**Exact timers.** The selected blocks give $j$ digits in base $D$, low digit first. A single carry skips unselected fields, which stay zero. From a zero row, a full pass through the digit values visits $`D^j`$ rows. The lap index advances exactly on wrap and the last lap ends immediately on its maximal row. The combined rank of a row is its digit value plus its zero-based lap index times $`D^j`$. It begins at zero, increases by one and ends at $`D^{j+1}-1`$. Every rank is realizable by its digit expansion, and only that last rank permits the level to end. Skipping a whole lap can preserve the digit relation at a seam but cannot preserve this exit test. There is exactly one timer phase per level reached. History cannot switch back to timer.

## The same source run determines width, time and acceptance

At the switch to history the final level $j$ supplies $`w=cj^2`$ cells on **each** tape. The first row must give the complete initial configuration, including head marks at zero, and counter one. Continue the counter in base two on the selected blocks only. Reject overflow. The counter represents configurations counted from one, regardless of how many steps the verifier spends on a row.

All cells of a row have one common source state and joint rule or accepting stop. Check the complete read tuple at the actual marked cells and the single occurrence of each tape head. The next state is fixed by that rule. Apply the prescribed write only at each old head and compute each new mark from the old mark at that cell or an adjacent cell, using that same rule. This prevents selecting different transitions at different tape positions. Flattening each $c$-cell payload requires only a bounded buffer. Save the last unresolved cell across a block boundary and flush it at the old end. At the origin enforce the actual prohibition or clamping of a left move. A right exit fails even into a stop. Forced halts admit no continuation. These checks also work with a single cell.

Starting at zero, a legal one-sided head reaching position $z$ has visited all $`z+1`$ positions through it. Thus one mark in range at every time through $t$ is equivalent to visiting at most $w$ cells. In particular revisits cost no new cells and a tape using less space cannot lend unused cells to another. [Visits.lean](Visits.lean) proves this link and the correctness of local mark propagation given a common legal sequence of moves.

After $t$ source transitions the count is $`t+1`$. A stop requires an accepting state, a one at the highest selected digit and immediate EOF. Therefore

```math
2^{j-1}\le t+1\lt 2^j
\quad\Longleftrightarrow\quad j=h(t).
```

A larger level fails the high-bit test and a smaller level cannot count that far. The initial configuration alone can stop exactly at level one if permitted by the source. No intermediate configuration must have its highest bit set. This is essential in the 31-step example.

Reading an accepted word now gives a single legal source history with the required final space limit. Conversely take any qualifying run at time $t$. Supply the forced timer phases through $`h(t)`$, all its configurations including the stop, their joint choices and consecutive counts. Fill unused cells with their initial blank values. Each test succeeds. Two runs of equal time may use different cells without changing the encoding length.

## Every rejection and every length

Let $`P_i`$ count bits through $i$ completed timer phases, including the header. The exact timer count gives

```math
P_i=D+b\sum_{j=1}^{i}j^2D^{j+1}
\quad\text{and}\quad
P_i\ge 2^{p(i+1)} .
```

The header proves the inequality at zero. Otherwise the last phase alone suffices. At any attempt to grow from level $i$ to $`i+1`$, the actual length $m$ is already at least $`P_i`$. The old gap is $`bi^2`$. The leader can cross at most $`b(2i+1)`$ bits alone by the validated old selection count and the single append. At $`i=0`$ this is exactly the first-block allowance. At every partial move,

```math
g\le bi^2+b(2i+1)=b(i+1)^2\le (p(i+1))^2\le h(m)^2.
```

Tandem moves preserve the gap, including a move onto the right marker. Reject in place on an unexpected marker or an invalid field. The test for a bit precedes the move, so clamping cannot turn a failed read into extra separation. Equal-width timer and history scans remain within the same limit. All internal finite tests can be unrolled without stationary cycles. Every nonhalting iteration consumes at least one new bit at the leader. Thus every run halts, including a malformed input with no end flag. No estimate uses bits from a hoped-for continuation.

The history uses exactly $`t+1`$ rows of the final width, followed by no suffix. Its length together with the timers is

```math
G(t)=P_{h(t)}+b h(t)^2(t+1),\qquad G(0)=D+bD^2+b.
```

The first term is nondecreasing and the second strictly increasing. With $`h=h(t)\le t+1`$ and $`2^h\le2(t+1)`$, the timer sum is at most $`b h^3 D(2(t+1))^p`$ after removing the header. Thus $`G(t)=O_{M,c}((t+1)^{p+3})`$. Integer bit length, the indicated powers and sum, and writing the unary output all take polynomial time per fixed description. The verifier itself is unchanged as the bound varies. Exact membership at $`G(n)`$ tests time $n$ by injectivity, and existence through $`G(n)`$ tests existence through $n$ by strict increase. There are no accepted lengths outside the displayed image.

## Independent derivation and verification limits

**Pre-disclosure calculation.** My initial construction used $`ck^2`$ single-cell blocks, $k$ distinguished cells and a separate delimiter at level $k$. Start with $c$ cells, the first distinguished. Copy each cell once, inserting $`2c`$ ordinary cells after each distinguished one. Pair the old delimiter with a fresh distinguished cell and append $`c-1`$ ordinary cells and a delimiter. This gives $`c(k+1)^2`$ cells with $`k+1`$ distinguished. A level runs one enumeration of the $`2^{vk}`$ numbers on $v$ bits per distinguished cell before the next expansion or history. Initial zeros and the final all-ones test fix the count. Take block width $`a=a_0+v`$ with $`v^2\ge4a(c+1)`$, possible since $`a_0`$ is fixed. A synchronous header of $`2^v`$ bits covers the first width. A complete level $`k\ge1`$ covers the next, since

```math
a\big(c(k+1)^2+1\big)\le4a(c+1)k^2\le(vk)^2 .
```

With the same binary count on the distinguished cells in history, the alternative length is the header plus $`a\sum_{k=1}^{h(t)}(ck^2+1)2^{vk}`$ and $`a(ch(t)^2+1)(t+1)`$. This independent calculation checks the available resources. All verdicts and numerical tests of the pinned length above use the source's packed layout, extra laps and own $G$.

**Formal checks.** [Schedule.lean](https://github.com/amcnamara/research-complexity/blob/3352be8b3eb7c38c18ca76192e0b9983cd5e2000/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-square/Schedule.lean) and the referenced [Counter.lean](https://github.com/amcnamara/research-complexity/blob/1adb9660b57cfce23be8cfee0a02012f03d060d9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock/Counter.lean) passed replay from the indicated revisions. The schedule proves layout counts, the height and cutoff inequalities, polynomial bound and distance along prefixes of the prescribed movement list. The counter proves rank progression and exact copy count given the digit relation. In the timer application the radix and lap count are both $D$. These proofs assume the implementation supplies the specified movements and digit checks.

My [Visits.lean](Visits.lean) checks a different part. `SquareVisits.fits` equates the finite cardinality bound with all positions fitting the width, including both endpoints of the time interval. `SquareVisits.forced` proves every permitted mark is at the actual position. `SquareVisits.final_budget` shows the local initial, existence and neighboring-mark tests admit a trace exactly under the stated space bound, given the stop count inequalities and a legal unit-move trajectory. Apply it to each tape of the **same** joint computation. The selection of a legal common rule, read and write semantics, code parsing and the connection of the actual verifier to these formal objects remain hand arguments.

All printed axioms in these replays were subsets of `propext`, `Classical.choice` and `Quot.sound`. I used Lean 4.19.0 with trust zero and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` for the new file.

**Tests.** I replayed [the parent tests](https://github.com/amcnamara/research-complexity/blob/3352be8b3eb7c38c18ca76192e0b9983cd5e2000/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-square/square_tests.py) against [the pinned one-tape control](https://github.com/amcnamara/research-complexity/blob/3352be8b3eb7c38c18ca76192e0b9983cd5e2000/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-square/square.py). My [controls.py](controls.py) loads the verifier from the pinned Git object with an explicit digest check and generates the test inputs separately.

| Challenge | Coverage and result |
|---|---|
| Timer exit at levels one and two | For both growth and entry to history, exhaust all 512 first blocks with the rest of a valid word fixed. Only the prescribed block passed in each case. All eight whole-lap deletions or duplications failed. |
| Final time, overflow and early space | 4,372 pairs of short traces and proposed levels agreed with a direct visited-set calculation. Eight targeted cases including the terminal exit at 25 and the jump at 31 passed. These checks enter the history routine after a supplied timer row. |
| Packed cells on two tapes | 12,336 old-position, action and proposed-position combinations agreed with direct motion for two cells per block and levels one and two. Combining the two right moves from opposite joint rules failed. This is an independent test of the local mark relation with a clamped origin. |

The full binary switch tests include the header and timers. The fragment and mark tests do not exercise that prefix. Finite examples give no universal guarantee by themselves.

Replay the new checks from the repository root with `LEAN_PATH` pointing to the built Mathlib and dependency libraries.

```sh
dir=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-square
python3 -B "$dir/controls.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$dir/Visits.lean")
node graph/github_math.cjs "$dir/review.md"
```

**Comparison.** Holzer, Kutrib and Malcher, [Example 9](https://arxiv.org/pdf/0906.3051#page=5) ([EPTCS 1, 2009](https://doi.org/10.4204/eptcs.1.9)), give an adjacent-configuration check by two one-way heads for a single-tape history. The present claim additionally ties a fixed binary length and per-tape space to the source time while bounding distance on malformed inputs. I consulted the program index under squared logarithmic head distance, the multi-head automata title index, and the earlier checks of both citation directions on the DOI and arXiv identifier. The local S2AG CS snapshot of 2026-11-10 covers citing years from 2020 and returned no outgoing references for this record. The arXiv metadata window ran through 2026-12-25. The comparison leaves priority open.
