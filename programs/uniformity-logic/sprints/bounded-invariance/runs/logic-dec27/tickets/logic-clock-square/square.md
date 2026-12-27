# Exact times at squared logarithmic head distance

CLOCK · candidate for [clock](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC

**Decision.** Yes. Pay for the next width before separating the heads any further. Use that width to check both the tapes and the **actual number of source transitions**. A short accepting run cannot buy more space with a longer verification. See [the comparison](transfer.md) for the exact return map and limits of the guarded suffix and fixed-machine arguments. This strengthens the forward implication of the [hour-one comparison](../../reports/2026-12-27-064540-hour-01.md) at `648da7a830461dda5867ae4c235a6b312f04f5de`.

## Statement

Put $`h(u)=\lceil\log_2(u+2)\rceil`$, the bit length of $`u+1`$ for $`u\ge 0`$. For a fixed positive integer $c$ and a nondeterministic machine $M$ let $`S(M,c)`$ be the set of times $t$ of accepting runs on blank input visiting at most $`c h(t)^2`$ distinct cells **on each tape**. The tapes are one-sided, with all heads initially at their origins. Each simultaneous read, write and unit move or stay costs one transition. Include the initial positions and all terminal moves. Respect the prescribed left boundary and legal halting conventions. A tape visiting position $z$ has visited every position from zero to $z$.

There is an effective compilation of $`(M,c)`$ to one binary deterministic one-way two-head finite automaton $A$ and a strictly increasing, polynomially bounded integer map $G$, computable on unary input in polynomial time per fixed description, such that

```math
\begin{aligned}
\{\,|w|:A\text{ accepts }w\,\}&=\{G(t):t\in S(M,c)\},\\[0pt]
\max_{\text{configurations on }w}|x_1-x_2|&\le h(|w|)^2\qquad\text{for every word }w .
\end{aligned}
```

Here $`x_1,x_2`$ are positions including the two endmarkers. Both heads start on the left marker. Each reads and either stays or moves one step right simultaneously with the other, never passing the right marker. Both can pause for finite-control tests. All runs halt. This is the [SYNTAX model](../logic-syntax/rows.md). The automaton has no auxiliary store, head comparison, length oracle or external cap test. The claim concerns all lengths, including lengths outside the image of $G$.

## Fixed code and layout

Use blocks of $`b=b_0+p`$ bits. The first $`b_0`$ bits specify two flags, the row kind and a finite payload. The digit field has $p$ bits. Choose an integer $`p\ge2`$ with $`p^2\ge b_0+p`$ after fixing $`b_0\ge1`$. For instance $`p=b_0+1`$ works. Write $`D=2^p`$.

* A flag selects blocks that hold digits. The other flag marks the last block of a row. There is no separate delimiter. Unselected digits are zero. Require valid codes, canonical unused fields and a common kind throughout a row.
* A timer block has a canonical empty payload. A history block carries the symbols and head marks for $c$ consecutive cells on **each** tape, plus a common source state and one joint instruction or legal accepting stop. A history digit is binary even though its field has $p$ bits. The payload alphabet, including every legal joint instruction, is finite before $p$ is chosen.

The first layout has just one selected block bearing the end flag. To grow, copy each old block's selection flag once, dropping the end flag. After each selected block insert two unselected blocks. Append one selected block with the new end flag. Thus at level $j$ there are $`j^2`$ blocks of which $j$ are selected, including the first and last blocks. The next counts are $`j^2+2j+1`$ and $`j+1`$. Level indices and counts are mathematical descriptions of the word. The control never stores them.

## Deterministic read schedule

First move together off the left marker and cross $D$ zero **bits** together. Reject a short or wrong header. Then hold the trailer at the start of the first row and use the leader to check exactly one selected end block of timer kind with digit zero.

**Pair invariant.** The trailer now points at the start of a validated old row and the leader is immediately past it. For an equal-width successor, read one old and one new block together at a time, matching both flags exactly. For growth, read each old block with its copy, pausing the trailer during the two inserts determined by each old selection and during the final append. Check every new flag, kind and field, including zero timer digits on growth. In either case it is the **old** end flag that controls the scan. A missing or forged new end flag fails at its prescribed comparison. There is no search into an unknown suffix. At completion the trailer points to the start of the new row and the leader is just beyond it.

Read a pair of blocks by $b$ simultaneous single-bit moves buffering the fixed codes. Each insert takes $b$ leader-only moves. At a phase boundary read the first pair together before choosing the rule by its new kind. Both possible rules start with that pair, even at width one. All checks can reject in place. An unexpected right marker, including inside a code, stops immediately. The word is immutable, so the trailer rereads precisely the row that the leader validated.

**Timer.** At level $j$ start with a zero row and the first of $D$ fixed control states for laps. Read selected digits least significant first in base $D$. Each equal-width timer pair checks addition of one with a single carry. While checking the new row, remember whether all its selected digits are maximal. A wrap increments the lap state and requires all digits to restart at zero. After an all-maximal row on the last lap, leave this level immediately. On earlier rows only the timer successor is allowed. There are no carry or wrap guesses.

Indeed the rank is the value of the $j$ digits plus the lap index times $`D^j`$, with first index zero. The first rank is zero, each step adds exactly one and all steps through the last rank are realizable. Thus there are exactly $`D^{j+1}`$ rows. This instantiates [the earlier carry lemma](../logic-clock/Counter.lean), `InterleavedCounter.exact_copies` with radix and number of laps both $D$ and $j$ digits. Only the representation of a digit changes. Each of the finitely many lap states has prescribed successor transitions. The varying digits reside entirely on the read-only word.

After the last lap a timer kind requires the growth rule and starts the next level. A history kind instead requires the current layout unchanged and starts the computation. A missing successor fails. No transition from a history back to a timer is allowed.

**History.** Suppose the switch occurs at level $j$. There is room for exactly $`cj^2`$ cells on each tape. Require the first history row to be the full initial configuration, blank except for any prescribed origin symbols, with just the initial head on cell zero on each tape. Check this while matching the flags to the final timer row. Its binary digits at the selected blocks must encode one, first selected digit low. For each subsequent history row add one with ordinary binary carry at selected blocks, rejecting overflow. Maintain the same layout through the end. The simultaneous history check uses the adjacent-configuration method of [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5) and the joint instructions of [SYNTAX](../logic-syntax/rows.md) at `8fbddf57e266da9570d301865d710ef3ff69ec3d`. Enforce the following source rules.

1. Check one common annotation across each row and exactly one mark per tape. For a continuing row check the selected instruction at the marked cells against the full read tuple and origin tests. Track the required next state. Enforce the source's left-edge convention, including any prohibition or clamping, and omit illegal outgoing instructions at forced halts.
2. On paired rows flatten the $c$ cells per block in order in finite control. Each new symbol is the old symbol except for the prescribed write at the old head. Each new mark is determined by a staying old mark or an incoming old mark from an adjacent cell under that same joint instruction. Check the old cell and its two neighbors with a one-cell delay. Use the known first cell and the checked end flag for the boundary cases. Flush the pending check at the last cell, reject a right exit even on the last transition, and check the new state. This works across block boundaries and on a single cell. Only fixed-size buffers are needed.
3. A stop row must be accepting. Require its last selected digit to equal one and the leader to see the right marker immediately. Halt with no further movement. This also handles a stop on the initial row. If both heads must finish at the right marker, the trailer alone can drain to it after these checks.

Each completed continuation pair certifies exactly one source transition. Hence at a stop after $t$ transitions the digits encode $`t+1`$. No part of header processing, timer verification, pair comparison or terminal testing is counted in $t$. The top-bit test and lack of overflow give

```math
2^{j-1}\le t+1\lt 2^j
\quad\Longleftrightarrow\quad j=h(t).
```

Consequently every successful history stays within the required visited-cell bound. Conversely a qualifying run at time $t$ fits at precisely this level. Supply the timer rows through that level, all $`t+1`$ configurations with unused tape cells blank, their actual instructions and successive binary counts. Every check passes. Extra timer levels would force a zero top bit, and fewer levels would force overflow. Distinct runs may encode different words of the same length.

## Every prefix pays for its distance

Let $`P_i`$ count bits through the first $i$ complete timer phases including the header, and let $`\ell`$ be the actual word length. Then

```math
P_0=D,\qquad P_i=D+b\sum_{j=1}^{i}j^2 D^{j+1},\qquad
P_i\ge 2^{p(i+1)}\quad(i\ge0).
```

The last inequality uses the header at zero and the last phase alone otherwise. During the header the gap is zero. An attempt at level $`i+1`$ requires $`\ell\ge P_i`$ **before** any leader-only movement of this attempt. For $`i=0`$ the first block allows at most $b$ such moves. For $`i\ge1`$ the old separation is $`bi^2`$. At most $`2i+1`$ new blocks are scanned by the leader alone, since only the old validated flags can cause insertion. Even partial simultaneous reads preserve the separation and partial inserts add at most their prescribed width. Thus throughout the attempt, the ensuing timer and any history at this level,

```math
|x_1-x_2|\le b(i+1)^2\le (p(i+1))^2\le h(\ell)^2 .
```

This also covers a malformed first pair at the phase switch, a premature stop, a failed endmarker test, and the step **onto** the right marker. Missing input cannot force an extra one-sided move. Rejection or acceptance in place preserves the bound. On a valid word the maximum is exactly $`b h(t)^2`$, reached at entry to the final width. The estimate never borrows against an unread suffix or a larger inspection horizon.

## Exact length and both inclusive answers

The number of complete timer rows is forced at each level. The remaining rows all have the final width, through the accepting row and with no tail. Hence

```math
G(t)=P_{h(t)}+b h(t)^2(t+1),\qquad G(0)=D+bD^2+b.
```

This proves the stated equality of sets. The first term is nondecreasing and the second strictly increasing. Since $`h(t)\le t+1`$ and $`2^{h(t)}\le2(t+1)`$,

```math
G(t)\le D+b(t+1)^3\big(D(2(t+1))^p+1\big).
```

Compute $h$ by bit length, sum the displayed powers using integer arithmetic and write the unary result. The work is polynomial in $`t+1`$ for the fixed description. The degree and the cost of the finite table may depend on $`(M,c)`$. Compilation is effective and independent of the queried bound. Substituting a polynomial-per-description inspector calls just **one fixed description** for this source and never needs its polynomial or any effective exponent.

For each $n$ an eligible acceptance at exactly $n$ is equivalent to acceptance of some word of length $`G(n)`$. An eligible acceptance through $n$ is equivalent to a word through $`G(n)`$. Complement the latter answer once for absence through $n$, including $n=0$. Neither polarity searches for a first witness. In the [enabled path encoding](../../../../../../TWO-HEADS.md) the corresponding exact or inclusive vertex bound is $`2(1+G(n))`$. Every comparison string and either flag can be realized by a labelling. The disabled flag supplies the zero output.

## Adverse cases and replay

For the [hour-one control](../../reports/2026-12-27-064540-hour-01.md), take $c=1$ and force 63 successive right moves, then acceptance. The source visits 64 cells. The seven selected digits allow just 49 cells, causing rejection on the move from position 48 to 49. Eight selected digits allow 64 cells but the last count is $64$, whose eighth bit is zero. Every larger width fails the same test. No input accepts, even with unlimited filler. In contrast, a machine permitting stay and right steps can at time 63 visit either one cell or 49 by moving right 48 times and then staying. Both runs have the very same $`G(63)`$ on that machine. At time zero there is one configuration and one selected bit. A second row at this width would overflow.

From this directory run `python3 -B square_tests.py` with assertions enabled. [The binary control](square.py) specializes to the one-state, one-tape blank machine permitting stop, stay, right and legal left, with $c=1$, $`b_0=6`$, $p=3$, $b=9$ and $D=8$. The driver alone sees offsets. Its gap assertion at the end of each chunk uses the prefix **before** the chunk, which suffices by monotonicity within a chunk. The separate encoder uses selected offsets $`r(2j-r)`$ for $`0\le r\lt j`$, since each expansion shifts that block by $`2r`$.

* [Tests](square_tests.py) passed 11 full successful words through level four, 26 small trace and height combinations, all 593 proper prefixes and 593 one-bit flips of the time-zero word, 55 complete-prefix growth cuts and additional lap, instruction, digit and suffix corruptions.
* Isolated pair tests started after a supplied last timer row. They passed 248 growth cuts through level 32, binary time boundaries through level nine and the two distinct width failures at 25 and 63 steps. For this concrete machine $`G(63)=8142309512`$ bits. Only the history and preceding row were materialized there. The forced 63-step machine above is a separate hand argument. Another 1,785 arithmetic endpoints tested seven payload sizes through level 128.
* From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` on each file via its repository path prefixed by `../`. [Schedule.lean](Schedule.lean) verifies the layout counts, binary height test, ceiling, paid prefix inequality, bitwise growth alignment and distance at any stopping prefix, polynomial estimate and strict cutoff. [Counter.lean](../logic-clock/Counter.lean) at `1adb9660b57cfce23be8cfee0a02012f03d060d9` verifies the digit rank and exact number of rows. Under Lean 4.19.0 the printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The full finite-control construction, connection from the verifier to the formal movement schedule and tape semantics remain hand proofs. These checks are internal. A fresh review should try to force an unearned insert or a spurious source step at a phase boundary.
