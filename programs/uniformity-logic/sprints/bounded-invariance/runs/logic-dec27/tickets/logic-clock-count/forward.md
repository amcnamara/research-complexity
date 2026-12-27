# Counting indexed histories by binary words

CLOCK · [clock](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC · candidate

**Yes, with an indexed instruction table and canonical fields.** Both forward clocks give a polynomial-time bijection in each time slice. The two changes to check are the identity of a repeated instruction, even when several entries have identical effects, and uniqueness of the entire padding. Determinism of a verifier by itself gives neither property.

## Statement

A finite nondeterministic machine $M$ starts on blank tapes with one head per tape at zero. Count joint reads, writes and unit moves or stays, one per transition. Each entry in the joint choice list has its own index. A history at time $t$ consists of a legal sequence of $t$ such choices and a legal accepting stop. The configurations are determined, including all heads, all tape contents and the terminal state. Respect forced halts. Take one stop for each accepting configuration unless the source explicitly distinguishes several stop choices, in which case index these too. There is no extra step for the stop annotation. Initial acceptance at time zero is allowed.

Use $`L(u)=\lceil\log_2(u+2)\rceil`$. Let $`H(t)`$ count the histories with the indicated eligibility test.

| Source | Distance required on every word of length $m$ |
|---|---|
| Unrestricted history space, fixed integer $`d\ge2`$ | $`g^d\le m`$ |
| One-sided tapes, at most $`cL(t)^2`$ distinct cells visited **per tape**, positive integer $c$, including origins and terminal moves | $`g\le L(m)^2`$ |

For each row, an effective compiler produces one deterministic binary one-way two-head automaton $A$ and one strictly increasing integer function $G$. The heads start on the left marker, see only the current symbols, and independently stay or move right one position simultaneously, never past the right marker. They have no equality or position tests, no extra storage and no knowledge of $m$. All runs halt. Count the gap $g$ at every configuration, including markers, rejections and halts. There is no outside cap test. If $`W_A(m)`$ counts **raw words** of length $m$ accepted by $A$, then

```math
W_A(m)=
\begin{cases}
H(t)&m=G(t),\\[0pt]
0&m\notin G(\mathbb N).
\end{cases}
```

The compiler and constants are independent of the queried time and of any inspector. The maps on unary sizes, including writing the answer in unary, and on explicit witnesses in both directions are polynomial-time for each fixed description.

## What can go wrong with a decision implementation

Suppose the first step is a deterministic stay and the next step is one of two identically acting stays into a forced accepting state. There are two histories. With a set of effects there is just one sequence of effects. Worse, suppose one supplies equal tuples twice to [the original row program](../logic-syntax/rows.py) at `8fbddf57e266da9570d301865d710ef3ff69ec3d`. The binary table now has two numbers for the same decoded cell at each of the three positions of row one. Testing tag equality **by tuple value** lets their indices vary independently. This admits eight raw words with all other data fixed. An encoder choosing the first code for a tuple produces only one. The same failure survives exact copying since each copy repeats the first choice of bits. This tests an extension to a list with duplicates. The earlier existence proofs remain valid.

Use a distinct tag for the pair of current state and **index** of each legal instruction or stop. Look up the effect only after preserving the index for equality checks. For every allowed tuple of block fields use one fixed binary code. Check common tags throughout a row, reject invalid codes, specify every unused bit, and allow no other representation of delimiters, marks, blanks or padding. In particular require the actual initial tape, and then the exact writes and unchanged symbols even in cells not read later. Recompute the constant widths and timer parameters with this table. This can enlarge the numerical image if the earlier table merged choices. The formulas below use the new widths.

For both clocks the [joint scan](../logic-syntax/rows.md) checks one head per tape, the complete read tuple, state and legality of the chosen instruction. In the paired rows each new symbol is the old one except at the written cell. A mark is the result of a stay or the arrival from a neighboring cell under that same instruction. One-cell delay suffices for the right neighbor, with the source convention at the origin and the prescribed exterior. At forced halts disallow any continuation. The same arguments work for two-sided tapes in the root case and for one-sided tapes there by specifying the forbidden side canonically. Conditional on a legal indexed history the entire unpadded sequence of data rows is therefore unique, by induction from the blank start.

## Fixed root

Use the [power construction](../logic-clock/clock.md) at `1adb9660b57cfce23be8cfee0a02012f03d060d9`, checked for its earlier forward statement in [the power review](../logic-check-power/review.md) at `fec44c18384d5432d7d492df163ca052612d3b12`. Write $`k=d-2`$, $`b=b_0+k`$ for $`b_0\ge1`$ data bits including the delimiter code, and $`C=(16b)^d`$. Read $C$ zero bits together. At time $i$, list positions from $`-i`$ through $i$ and one delimiter in $`r_i=2(i+1)`$ blocks.

The first copy of a logical row has $k$ one-hot marker tracks starting at column zero. The digit of each track is its marked column, including the delimiter as a possible position. Use the tracks as digits of radix $`r_i`$, least significant first. Within a copy group require identical data bits. Check the unique next marker vector by resetting the lower maximal digits, shifting the next mark right one and retaining all higher ones. The old delimiter mask determines this action before reading the next pair of copies. When all digits are maximal, reset all tracks between laps. The lap counter in finite control requires exactly $C$ laps. Thus each copy has a distinct rank within its group even where its actual bytes recur. For $`k=0`$ one copy is one lap.

Only the end of the last lap allows a new logical row or EOF. The old tag forces which, with EOF required for a stop. New rows reset all digits, and growth is forced by the old delimiter. The initial row uses two leader-only blocks. Growth reads one extra cell, pairs through the old delimiter, then reads the new delimiter. All other comparisons preserve the gap. A complete group has exactly $`Cr_i^k`$ copies, with no choice in their order or interleaving. In particular a stop group cannot terminate on an earlier identical copy.

```math
G(t)=C+Cb\sum_{s=1}^{t+1}(2s)^{d-1}.
```

Before attempting group $i$ the consumed prefix contains the header and all earlier groups. Its length is at least $`Ci^d`$ since $`s^d-(s-1)^d\le d s^{d-1}\le(2s)^{d-1}`$. For $`i\ge1`$ the maximum attempted gap $`2b(i+1)`$ is at most $`16bi`$. For $`i=0`$ the header covers $`(2b)^d`$. The old delimiter alone controls extra moves. Simultaneous bit reads preserve the gap and short blocks reject in place. This proves the all-word bound through every attempted copy or growth. The displayed length is strictly increasing and $`O_{M,d}((t+1)^d)`$.

## Squared logarithm

Use the [square construction](../logic-clock-square/square.md) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`, checked for its earlier forward statement in [the square review](../logic-check-square/review.md) at `08c0f3efc94db0961a5bb56e0cf6101767e47172`. Each block has $`b_0`$ bits for selection, end, kind and payload. Add $p$ digit bits with $`p\ge2`$, $`b=b_0+p\le p^2`$, $`D=2^p`$. Require $D$ synchronous zero header bits. The initial timer consists of a single selected end block with zero digit. Within each level keep the entire layout unchanged. On growth copy each selection without the end flag, insert two unselected blocks after each selected block, and append a selected end block. At level $j$ there are $`j^2`$ blocks, $j$ selected, and exactly one layout.

The timer payload is fixed empty. All unselected digits are zero. Start each level with zero selected digits. Require consecutive values in radix $D$, low digit first, through $D$ full laps counted in control. There are precisely $`D^{j+1}`$ rows, including the first one. The only permitted branch in the format occurs after the final all-maximal row. The kind of the first new block, read in tandem with the first old block, forces growth to the next zero timer or the switch to history at the current width. Enforce that kind and every prescribed flag throughout the new row. Check inserted fields even on growth. No optional separator, wrap, lap or transition back to a timer is present.

Every history block carries $c$ cells per tape. Start with one in the time field. Check consecutive binary counts on the selected blocks with no overflow, even though each physical digit has $p$ bits. Require literal zeros or ones, including the unused high bits set to zero. At stop the count is $`t+1`$ and its last selected digit must be one. This forces $`j=L(t)`$. Thus for a fixed history even the switch level is unique. Unit moves from zero visit a prefix, so the $`cj^2`$ available cells implement exactly the final budget. Forbid a right exit including on the last step. Require EOF immediately after the stop row.

```math
P_i=D+b\sum_{j=1}^i j^2D^{j+1},\qquad
G(t)=P_{L(t)}+bL(t)^2(t+1).
```

Before moving farther apart for level $`i+1`$, the actual length $m$ is at least $`P_i\ge D^{i+1}`$. Only the validated old selections and final append authorize leader-only reads. The gap in every attempted pair, partial insert and rejection is at most $`b(i+1)^2\le L(m)^2`$. The header has gap zero. The length map is strictly increasing, and polynomial since $`2^{L(t)}\le2(t+1)`$. Both schedules halt since every row consumes input, and no missing bit permits an extra move.

## Inverses and checks

To encode, simulate the supplied sequence of indexed choices, fill the canonical rows at the prescribed widths, and write the forced sequence of blocks above. To decode, validate the word, then retain the index at the first cell of each logical row and the final stop. Read just one copy per group in the root clock and skip all timer rows in the square clock. Validation certifies the decoded history. Encoding that history recovers all bits by the uniqueness arguments, including every bit outside the history payload. Decoding an encoding recovers even the indices with identical effects. If indices disagree within a logical row or across its copies, the word fails. Initial acceptance includes the full stop group or the complete first timer and first history row.

A full source configuration is polynomial in $`t+1`$ when limited to the represented cells. On the return scan a time can be recovered by parsing or by inverting the strictly increasing map, rejecting off-image lengths. Both maps dominate $t$, so even trying times through the supplied word length takes polynomial time per description. Evaluating the sums, writing the unary bounds and outputting full witnesses fit these polynomials.

From this directory run `python3 -B forward.py`. The [test](forward.py) uses digest-checked originals from the above pinned tickets, modifying only in-memory test modules.

* The two-step example exercised all eight variants under the full quadratic schedule. Value comparison gave one encoder output and eight recognized words. Indexed comparison gave the same two words for both. With two equal-effect stays and an optional stop, counts were $`1,2,4,8`$ at times zero through three. An actual cubic schedule at time zero used 1,437,696 bits and rejected a deleted lap, a changed marker and an extra suffix.
* With a second stay index and legal left and right moves, the square test checked every sequence of the four indices through three steps against a direct walk. Counts were $`1,3,10,35`$ at lengths $`593,19088,19124,351116`$. All 593 proper prefixes and 593 single-bit flips at time zero failed. So did 14 edits targeting mixed tags, spare fields, timing, growth, the history switch and EOF. These tests exhaust the stated variants only. The proof that all other raw words fail is the format argument above.

The reviews cover the earlier forward decision claims. The indexed counting extension needs fresh review. [Bertoni and Goldwurm, Proposition 8, p. 147](https://www.numdam.org/item/ITA_1993__27_2_135_0.pdf#page=14) already encode accepting computations into a language with matching word counts at strictly increasing lengths, including the one-way deterministic two-head model. Their proof uses a fixed duration per unary input and states no all-input distance bound. Here the input is blank, time itself indexes the histories, and the distance and timer constraints apply down to truncated words. The adjacent history method follows [Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5). No priority claim is made.
