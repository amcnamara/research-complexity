# Exact times at a logarithm times its bit length

CLOCK · [clock obligation](../../../../../../OBLIGATIONS.md) · candidate, 27 December 2026 UTC

**Yes.** Count each source transition once. Check the number of available time digits and the physical tape width separately. A short run can have the correct time digits on a row that gives it too many cells. Repeated halving determines exactly when to insert the extra cells, and a separate timer ensures that every attempted growth is already affordable.

## Model and conclusion

Write $`B(x)=\lceil\log_2(x+1)\rceil`$, with $B(0)=0$, and $`L(t)=B(t+1)`$. For a positive fixed integer $a$ let

```math
f(j)=B^{\circ a}(j),\qquad W(j)=j f(j),\qquad s(t)=W(L(t)).
```

The assignment is $a=1$. The same proof gives every fixed number of iterations. For positive $j$, $`1\le f(j)\le j`$. Also $f(1)=1$, $f(2)=2$, and one increment of $j$ increases $f$ by at most one.

A fixed nondeterministic machine $M$ has finitely many one-sided, initially blank tapes. Start each head at zero. A transition jointly reads and writes and moves each head by at most one. Use the source's prescribed left boundary and legal stopping convention. For a positive integer $c$, let $S$ be the set of times $`t\ge0`$ of accepting runs visiting at most $`c s(t)`$ cells **per tape**, including the origin and the last move.

The compiler produces one deterministic one-way two-head automaton $A$ on bits and one increasing map $G$ per description $`(M,c,a)`$. Both heads start on the left marker. Simultaneous moves allow either head to pause or advance one bit. No motion passes the right marker. Only the state and scanned symbols are observed. The automaton halts on every word and has

```math
\begin{aligned}
\{\,|w|: A\text{ accepts }w\,\}&=\{G(t):t\in S\},\\[0pt]
\max_{\text{configurations on }w}|x_1-x_2|&\le s(|w|)\qquad\text{for every word }w.
\end{aligned}
```

Here $`x_1,x_2`$ count positions including markers and halting. The map is strictly increasing, polynomially bounded and computable on unary input in polynomial time per description. There is no outside test of the distance. The reverse inspection map is given separately.

## Layout, code and timer

A **level** $`j\ge1`$ has rows of $`W(j)`$ blocks. Exactly $j$ blocks have type $U$, of which the last bears an end flag and terminates the row. The first block also has type $U$. Another $`j-1`$ blocks have type $V$. All others are plain. At level one the only block is a flagged $U$. The inequalities on $f$ leave enough room for $`2j-1`$ distinguished blocks. The verifier never stores $j$.

Choose a fixed width $`b_0\ge1`$ encoding the type, end flag, row kind and finite payload. History payloads can store $c$ consecutive cells per tape, including symbols and source head marks, with a repeated source state and joint instruction or accepting stop. Planning payloads have two bits. Add a digit field of $p$ bits with $`p\ge b_0`$. Set $`b=b_0+p\le2p`$ and $`D=2^p`$. Require valid codes, one kind per row and canonical unused fields. The only variable-length information is carried by the input itself.

Cross the left marker and $`D^3`$ zero **bits** together. For the first row the leader alone crosses one flagged $U$ timer block with zero digit. Require the specified bits and exact first row. At the start of every subsequent comparison the trailer points to the first bit of a validated row and the leader immediately beyond that row. In an equal-width comparison read aligned blocks by $b$ simultaneous single-bit advances and require identical type and end flags. The old end flag terminates the comparison. Both heads are then positioned for the next pair. At a choice of successor kind, read the first pair together before selecting the rule. Every rule begins with that pair. Reject a missing bit or a failed check in place.

Each level begins with a zero timer row. Use all $U$ and $V$ digits, low first in base $D$, and require zeros at plain blocks. Check addition of one in lockstep with a carry bit. A wrap advances to the next of a fixed $`D^3`$ lap states. Remember whether the newly validated digits are all maximal. Force another timer row until the all-maximal row of the last lap, then forbid another such increment. The rank is the represented number plus the zero-based lap index times $`D^{2j-1}`$. Hence each level forces exactly

```math
N_j=D^3 D^{2j-1}=D^{2j+2}
```

timer rows, counting its first. This is [the verified carry relation](../logic-clock/Counter.lean), `InterleavedCounter.exact_copies` at `1adb9660b57cfce23be8cfee0a02012f03d060d9`. All laps are part of the fixed transition table. The varying digits are read from the two rows. There is no work tape, position test or auxiliary counter.

The next row starts a history at this level or a mandatory sequence of equal-width planning rows followed by growth. The distinction matters because only the former can halt successfully.

## How the verifier determines the new width

The plan must recover $`y=f(j+1)`$ and the bit $`e=f(j+1)-f(j)`$. It will leave the first $`y-1`$ of the $U$ blocks marked and keep $e$ in the finite control. It does this without measuring an absolute position.

**One pass.** The input number $x$ lies between $2$ and $`j+1`$. Give the first $`x-1`$ of the $U$ blocks an active token and imagine one additional token just before them. Initially $`x=j+1`$, so every $U$ qualifies. On a later pass use the marks from the preceding pass.

1. In the first round start with odd parity for the virtual token. In each later round start even and use just the active bits of the preceding row. Scan the aligned pair, toggling parity at active tokens only and requiring exactly every second token to survive in the new active track. No other location can acquire a token. One flag records whether any survivor occurred.
2. On a separate tally track start with no marks on the first round. In every later round copy the old marks and mark exactly the first as yet unmarked $U$. The first such position is detected in the same scan. If none is available, reject.
3. Stop this pass immediately after an empty output of tokens. Otherwise repeat, recording whether the input count of this round was odd. Ignore the parity of the terminal round. For all passes together, start a bit at one and clear it permanently upon **any nonterminal odd count**.

The successive input counts are $`x,\lfloor x/2\rfloor,\ldots,1`$. Exactly $`B(x)`$ equal-width rows are read. The final tally is $`B(x)-1\le j`$ and provides the next pass's real tokens. Its first round consumes that old track while writing a fresh, empty tally. In one pass every nonterminal count is even precisely when $x$ is a power of two. The ignored last count is always odd. Thus the local bit equals $`B(x)-B(x-1)`$.

Perform $a$ passes, a fixed finite sequence. If the two arguments from $`j+1`$ and $j$ have already coalesced, all later outputs agree. While they differ by one, a further pass preserves that difference exactly when the local bit is one. The combined bit therefore equals $e$. The total number of planning rows is

```math
R_j=\sum_{i=1}^a B^{\circ i}(j+1).
```

**Growth.** Compare each old block with a new zero timer block of the same type, erasing the old end flag. After each $U$, read one extra plain block with the leader alone if $e=1$. Also read one extra plain block for each tally mark except the first, which is skipped by a single bit in the control. Finally append a $V$ and an end-flagged $U$ with the leader alone. Check every extra code as well. Neither the new end bit nor a proposed new mark can authorize an insert. The old row determines their exact number. Since $`2\le y\le j+1`$, the counts are

```math
\begin{aligned}
\#U&=j+1,\qquad \#V=j,\\[0pt]
W(j)+je+(y-2)+2&=j(f(j)+e)+y=(j+1)y=W(j+1).
\end{aligned}
```

The trailer has crossed exactly the old row. The leader has crossed exactly the new one. This first zero row already counts toward the new timer. All positioning and shape invariants are restored. At $a=1$ the widths begin $`1,4,6,12,15,18,21,32`$. The jump from six to twelve needs both the usual three new blocks and one further block per old $U$.

## History and exact eligibility

To start a history, check the initial row against the last timer row's shape. Use every block for its $c$ cells per tape. Require the full initial contents, any prescribed boundary marks and exactly one source head at the origin on each tape. Treat the selected $U$ digits as individual bits, low first. Start them at one as a **number**, with only the first bit set. In every following row check addition of one, rejecting carry out. All non-time digits and spare bits must be zero.

Validate the source by the [adjacent-row method](https://arxiv.org/pdf/0906.3051v1#page=5) and [SYNTAX joint instruction checks](../logic-syntax/rows.md) at `8fbddf57e266da9570d301865d710ef3ff69ec3d`. Require exactly one head per tape and the same annotation across the row. A continuing annotation must be one legal joint transition for the state and entire tuple of marked symbols. Enforce any left-origin restrictions or clamping. Check the next state and the written or unchanged symbols. Each new mark is determined by the old cell and its two neighbors under that instruction. Flatten the fixed $c$ cells of each block in finite control. Delay by one cell for the right neighbor, retain the preceding cell across block boundaries and flush the last check at the end flag. Reject an attempted right exit even on the final move. Exclude outgoing actions at forced halts. A stop must be legal and accepting. Require its last $U$ bit to be one and the leader to be at the physical right marker immediately. Halt without moving. This includes a stop on the initial configuration.

Each successful continuation pair certifies one source step. After $t$ steps exactly $`t+1`$ history rows have occurred. The high bit and absence of overflow give

```math
2^{j-1}\le t+1\lt 2^j\quad\Longleftrightarrow\quad j=L(t).
```

The represented positions on each tape are exactly zero through $`cW(j)-1`$. Unit motion from the origin makes staying in this interval equivalent to the visited-cell test. Thus the test uses actual source time, even if verification takes far longer. Conversely any eligible run fits the forced width, and its rows, true instructions, time bits and the preceding timer and planning rows give a successful word. An extra growth would give a zero high bit. Fewer levels would overflow. A suffix cannot repair either defect. Every run on a finite word terminates because each additional row consumes bits and all within-block checks use bounded control.

## Distance before any attempted insert

Consider any word of actual length $m$. During the header the gap is zero. At entry to level one, $`m\ge D^3`$. Before any growth into level $`j\ge2`$, the entire timer at level $`j-1`$ has occurred. Its rows alone contain at least $`D^{2j}`$ bits. In both cases

```math
m\ge 2^{2pj},\qquad L(m)\ge 2pj\ge bj .
```

At level one at most one block is read alone. Thereafter the largest possible gap during growth is the prior row width in bits plus the prescribed inserts. A prefix of that list of actions adds no more. Simultaneous bit moves preserve the gap, and an incomplete leader-only block can only add its existing bits. In-place tests contribute zero. The validated old row controls every read, so an absent or late end flag never prolongs the scan. Consequently during this attempt and throughout equal-width comparisons at level $j$,

```math
|x_1-x_2|\le b W(j)=bj f(j)\le L(m) f(L(m))=s(m).
```

The argument charges arrivals on the right marker and rejecting or accepting terminal configurations. A plan that fails before growth still uses only the old width. No estimate borrows against unread suffix bits. On success the peak equals $`bW(L(t))`$.

**Why doubling the digit count matters.** With only $j$ timer digits and a fixed number of laps, the prefix through the first row at level $j$ would have bit length as a number $`pj+O(\log j)`$ for the same $p$ and $b$. At $a=1$ this allows $`(pj+O(\log j))(B(j)+O_p(1))`$ gap, eventually less than $`bjB(j)`$ because $`b=p+b_0`$. A concrete truncation in [the tests](controls.py) gives 1,792 required against 1,144 allowed at level 64. This diagnoses that timer choice only.

## One map on all source times

Put $`h=L(t)`$. For any run that is encoded successfully, its length is exactly

```math
G(t)=D^3+b\sum_{j=1}^{h}W(j)D^{2j+2}
+b\sum_{j=1}^{h-1}W(j)R_j
+bW(h)(t+1).
```

This counts the zero rows once and includes no planner after the last level. In particular $`G(0)=D^3+bD^4+b`$. The timer and planning sums are nondecreasing, and the last term strictly increases. Since $`W(j)\le j^2`$, $`R_j\le a(j+1)`$ and $`2^h\le2(t+1)`$, a direct bound is

```math
G(t)\le D^3+b h^3 D^2(2(t+1))^{2p}+ba h^3(h+1)+bh^2(t+1).
```

The bound is polynomial in $`t+1`$ for each description. Bit lengths, finite sums and powers can be computed with integer arithmetic and the output written in unary within that cost. No run needs to be found. The accepted lengths are **exactly** $G(S)$, independently of which eligible run of the given duration is used.

Compared with [the square schedule](../logic-clock-square/square.md) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`, the changes are the halving rows and the second set of timer digits. Both let the verifier charge the full physical width at the smaller cap. The external suffix in [SYNTH](../logic-synth/cutoff.md) at `69d3d02bf619baa3edf6d16fbd88c5539470ea12` calibrates a minimum for its checked root cap. Arbitrary extension would destroy equality of length sets here.

## Reproduction and limits

Run `python3 -B controls.py` from this directory. [The concrete verifier](verifier.py) specializes to one blank tape with $c=1$, one state allowing stay, right or stop, and four-bit codes with $`p=b_0=2`$. It reuses codes across modes. Timer and plan blocks have a two-bit shape and two payload bits. For the first branch, planning must start with code 11 or 15 in decimal, while the initial history starts with 7, 8, 13 or 14. History collapses plain and $V$ locations together once their distinction is unneeded. It stores the time flag and bit, end flag, and presence of a continuing or stopping head. Here the next head position itself certifies the choice of stay or right. The general compiler uses explicit joint instructions. Only the driver and encoder use lengths and positions. Fixed lap and iteration loops in the control can be unrolled.

The independent encoder makes the active set in round $i$ from divisibility by $`2^i`$ of the ranks including the virtual token. Results were as follows.

* Ten whole successful inputs included the jump to level four at time seven, with 51,971,632 actual bits and peak 48. The zero-step word passed at 1,092 bits. Every proper prefix and every single-bit flip of that word failed. All bit cuts during each of the first three entries were checked. Duplicating the last plan code at level one is detected at the next copy, since the duplicated code also encodes an end block with zero timer digit.
* At time six, $`L(6)=3`$ and $`W(3)=6`$. Runs visiting one and six cells both passed at 1,639,696 bits. Seven visits failed. A forged rise on the transition from level two to three offers **eight** cells with just three time digits. The isolated history then accepts the six right moves. The full verifier rejects the copy even with a valid timer on that false layout and an arbitrary surplus. Trying a true level four instead fails the high bit. This separates the two checks.
* Starting with a supplied last timer row, 256 plan and growth fragments through level 65 tested iteration depths 1, 2, 3 and 6. They included 1,792 cuts and 2,096 corrupted planning bits. The 1,020 endpoints through level 128 tested the length and distance formulas arithmetically. Large omitted timers were never counted as whole word executions.

From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` on the repository path of [Width.lean](Width.lean) prefixed by `../`. In Lean 4.19.0, `halving` proves the parity scan on a Boolean track. `pass_counts`, `chain_exists` and `insertion` verify counts, the change bit across iterates and the prescribed physical increment. `earned` and `lag_slow` give the cap conditional on the preceding timer and local movement bounds. Printed dependencies are subsets of `propext`, `Classical.choice` and `Quot.sound`. These formal results leave the stream implementation, tape semantics and full induction over input words to the hand proof. No independent verification or priority is claimed.
