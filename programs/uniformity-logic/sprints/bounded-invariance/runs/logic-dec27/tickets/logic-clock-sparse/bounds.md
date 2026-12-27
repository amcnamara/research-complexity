# Replaying a window and forcing a stopping length

CLOCK · [clock register](../../../../../../OBLIGATIONS.md) · working proof for the two strict inequalities

Fix the [binary model](../logic-clock-count/forward.md) from `843fa70730832fd2cb083357f68532803c49bb9a`. Two named heads start on the left marker at zero, read the same tape simultaneously, and each can stay or move right by one, clipped at the right marker at $m+1$. The control has $Q$ states including halts and sees only the two symbols. A repeated absolute configuration cannot lead to a new accepting halt. Charge the distance also on entry, at markers and through the terminal move. Write

```math
L(m)=\lceil\log_2(m+2)\rceil=1+\lfloor\log_2(m+1)\rfloor .
```

An external test selects words accepting with actual peak $`d\le\alpha L(m)`$. A promise bounds the peak on **every** word, regardless of its outcome. A progression here contains every $`a+np`$ for integers $`n\ge0`$ and some fixed positive integer $p$.

## Any positive multiplier, any raw accepting word

If neither head visits the right marker through acceptance, all extensions replay the halt and eventually pass the external test. Otherwise take the first arrival of the farther head at each position $`r+1`$, for $`d\le r\le m`$. If $`d\gt m`$ the list is empty. No earlier read used this new position. Record control, leader name with a fixed tie rule, and the **entire** string from the rear position through $r$. Its length $`g\le d`$ is the gap. These are bits because $`r+1-g\ge1`$. The right marker can be the fresh position, outside the record.

These data and a fresh bit determine the evolution to the next first arrival if there is one. The old bits cover both heads throughout the segment until they move past the bit. A head can overtake, and a tie can be broken either way. The same data suffice for the entire final continuation with a right marker, including clipped moves. With $d$ fixed, stops, loops without another arrival and excessive peaks can be treated as undefined steps between bit records.

Suppose the same record occurs at $`r\lt s`$. Write the word as $xuy$ cut after bits $r$ and $s$. Starting after $x$, supply $u$ again each time this record is reached. Each copy recreates it with the same intervening gaps. In particular, when $`|u|\lt g`$, the surviving $`g-|u|`$ bits must come from the old interval. Equality of the two full suffixes of length $g$ ensures exactly that. The first symbol after $u$ was never read on the way to the second record. Supply $y$ and the right marker as before. Thus for each $`n\ge0`$ one consistent word

```math
xu^{n+1}y,\qquad |xu^{n+1}y|=m+n(s-r)
```

accepts with the same peak. This argument even permits the second arrival to be on the marker. It uses no extra copy of a marker. Enough repetitions pass the test for every fixed $`\alpha\gt0`$. Thus absence of an eligible progression excludes such repeats on **all raw accepting runs**, even at lengths where the test fails. Rejected runs are unconstrained.

## Below one

There are at most $`2Q\sum_{g=0}^{d}2^g\lt 4Q2^d`$ records. With no eligible progression every raw accepted length satisfies

```math
m\le d+4Q2^d,\qquad
m+1\le(4Q+1)2^d,\qquad L(m)\le d+L(4Q).
```

The middle inequality uses $`d+1\le2^d`$. If $`\alpha=a/b`$ for positive integers $`a\lt b`$, eligibility implies

```math
(b-a)L(m)\le bL(4Q).
```

In particular all eligible lengths have $`L(m)\le bL(4Q)`$. An infinite eligible spectrum therefore contains an infinite progression. A compiler preserving exactly all accepting lengths of arbitrary sparse clocks under strictly increasing integer maps is impossible here. For example exponentially separated times give only logarithmically many image points through a bound since the map is at least the identity. The estimate at $`a=b`$ supplies no cutoff.

## Above one, with a promise

Fix any rational $`\alpha\gt1`$. Choose $`r\ge3`$ with $`s=r+1\le\alpha r`$ and put $`D=2^r`$. Specialize the one-sided timer in the [log review, section 3](../logic-check-log/review.md) at `e8e6903d1d2bc786d2eb31193c692715eb3b83b3`. Keep just one end flag and one digit per block. A digit has $r$ bits. Width $i$ consists of $i$ such blocks in increasing order of significance. The end flag is one only on the last block. Within each digit read low bit first.

* Read $D$ zeros synchronously after leaving the left marker together. The leader alone reads the first singleton row with end flag one and digit zero.
* At width $i$ check exactly $D$ laps of the rows $`0,1,\ldots,D^i-1`$. In paired reads preserve every flag, use carry one at the start and increment modulo $`D^i`$. The old end flag ends the scan. Track whether all **new** digits are maximal and count completed laps in finite control. After a maximal row with laps remaining the next row must be zero.
* At the final maximal row accept on immediate leader EOF. Otherwise require zero digits and zero flags paired through the old end block. Append one end block with digit zero by the leader alone. This is the first row of width $`i+1`$.
* Reject in place on missing or wrong bits. The test for EOF or continuation can use a stationary transition. The scan never looks ahead for a proposed new end flag.

Induction on rows puts the trailer at the start of the validated row and the leader just beyond it. Thus there is one infinite bit stream whose prefixes through the final lap of each width are precisely all accepted words. The full length set is

```math
F_h=D+s\sum_{i=1}^h iD^{i+1},\qquad h\ge1 .
```

A proper extension must complete one or more further whole widths correctly. Every other extension rejects, and there are no disqualified words. Even a malformed attempt at width $i$ has already consumed $`D^i`$ bits from the header or previous width. The gap never exceeds $si$ there, including a move landing on EOF. Hence $`si\le\alpha ri\le\alpha L(m)`$ on the **actual** word. The header has zero gap. Consecutive differences in the length set tend to infinity, excluding every infinite progression.

### An actual source clock

The identity is an exact injective map for one nonperiodic blank source. Use a one-sided tape with low digit at the origin, low and high marks (possibly together), and one cell per digit. Initialize the zero singleton in $D$ steps. At width $i$ perform $D$ laps of $`D^i`$ increments, counting overflows in control. On overflow the digits are again zero. On the last overflow prepare one extra digit for the next width. At the end of this return to the origin allow an accepting stop or continuation. A stop has no transition cost, as in the [history convention](../logic-clock-count/forward.md).

Each increment costs exactly $si$ transitions. Process each digit on the outward scan in $`s-1`$ steps, writing its sum and moving right on the last of them unless at the high mark. At the high digit use stays, except on growth when two of those steps move right and back, transferring the high mark and initializing the next digit to zero. The growth decision is available on reading the old high digit, including its incoming carry. Start the return on that **old** high cell. Take one left step per cell above the origin and one stay at the origin. This costs $i$ more steps even at width one. The lap and growth flags determine whether that last stay enters the state allowing a stop. This verifies the same $`F_h`$ in actual source time, with one history at each such time. It does not compile general blank computations.

## Verification

[Prefix.lean](Prefix.lean) proves the suffix identity for overlapping copies, repeated partial-function replay, length arithmetic and the explicit relaxed cutoff, conditional on the record count. The reduction to records and the timer are hand proofs. Lean 4.19.0 at trust zero printed only subsets of `propext`, `Classical.choice` and `Quot.sound`.

[timer.py](timer.py) compares a two-symbol-read control against an independent generator and formula. It tests 2,377 words including all prefixes and single-bit changes of the indicated examples and all extensions of one through five bits. For this test $`r=1,2,3`$ is allowed since the restriction to three or more is only for the source schedule. The peak tables are $`(10,2),(42,4),(138,6),(394,8)`$ for the first choice, $`(52,3),(436,6)`$ for the second and $`(264,4)`$ for the third. A separate test on 11,562 machine-word pairs found 197 accepting repeats, including 22 with period below gap and seven at the last first arrival. It replays one, three and nine extra copies and checks the exact peak. These finite tests do not prove either general statement.

```sh
dir=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-sparse
python3 -B "$dir/timer.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$dir/Prefix.lean")
node graph/github_math.cjs "$dir/bounds.md"
```
