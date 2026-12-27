# One digit increment, then a rotation between triggers

CLOCK · exact reduction of [the physical cycle](../logic-clock-sparse/four.md)

## Model and cycle

Replace each old physical letter $a$ by $`(-a)\bmod4`$. The assigned trigger is digit $g=2$. The other two choices $g=1$ and $g=3$ will test the method. Fix $`n\ge2`$ and write $h=n-1$. For a queue $az$ in digit coordinates, append $`(a+1)\bmod4`$ after popping $a$ if the last nonzero digit of $z$ equals $g$. Otherwise append $a$. This includes copying on $`z=0^h`$. Call this completed permutation $F$. We may include the fixed zero queue for counting.

For each fixed suffix the operation is bijective on its front digit. The predecessor of $`I=0^h g`$ is $`E=g0^h`$. Queues with a sole nonzero digit different from $g$ stay on disjoint rotation cycles. Let $L$ be the length of the cycle through $I$, so the first hitting time is $L-1$, equal to $`J_n`$ when $g=2$. The only move of this cycle that sees an all-zero surviving suffix is the move across $E$.

## Exact first return to a queue ending in the trigger

Identify $wg$ with a word $w$ of $h$ digits in little-endian order. Let $S$ add one modulo $`4^h`$. Split $S(w)$ into a list of gaps at every $g$, retaining empty gaps. Rotate the list left by one and rejoin with the same separator. Call this operation on $S(w)$ the map $R$. Thus $`R(v)=v`$ when $v$ has no trigger and $`R(u g v)=v g u`$ if $u$ is free of the trigger.

**Return formula.** Factor $`S(w)g=u g v`$ at the **first** trigger. The new full queue is $`v u g`$, the new section word is $`R(S(w))=v u`$ and the number of physical moves is $`\tau(w)=|u|+1`$. In particular it is $n$ when $S(w)$ has no trigger.

To see this, an initial string of threes turns to zeros with activation preserved. If there is another old digit in $w$, it increases by one. If the result is the trigger, stop there. Otherwise its nonzero value turns activation off, so the following digits are copied through the first trigger, possibly the terminal one. The old terminal trigger stays present as a witness until popped. At that last position, if reached, a surviving nonzero different from the trigger makes the controller copy it. In the all-threes case the controller of $F$ instead copies by the special all-zero-suffix rule. This case reaches $E$ exactly one move before the return. Only the completed permutation takes that final move.

Thus the section permutation is $`P=R\circ S`$. Both factors are explicit permutations, with inverse gap rotation to the right. The return never requires an independent choice of initial bit at a row boundary. The [prior signed-digit lap](../logic-clock-sparse/lap.md) for $g=2$ adds a term depending on the locations of the twos. The increment here costs a variable number of single moves and is followed by $R$. Dropping $R$ gives an incorrect transitivity argument.

## Identify the relevant cycle without supplying its seed

Let $s(w)$ be the digit sum and $t(w)$ the number of leading threes. With $`e(w)=[w=3^h]`$,

```math
s(Pw)+3t(w)+e(w)=s(w)+1 .
```

Indeed rotation preserves the sum. The increment drops three at each wrapping digit and adds one at a nonwrapping digit if present. Therefore the cycle of $P$ through $`0^h`$ has length $`C\equiv1\pmod3`$. It contains the only overflow. **Every other cycle has length divisible by three.** Equivalently among all physical cycles of $F$, exactly one emits a number of triggers nonzero modulo three. This also covers cycles avoiding the section. Counting trigger emissions and arrivals at trigger-ending queues gives the same number around a closed walk.

On this unique cycle the sum of the costs $`\tau`$ equals $L$. In particular the final cost $n$ includes the artificial edge back to the seed. The correction of one move matters to the acceptance test.

There is a uniform error bound for ignoring the costs asymptotically. Set $`p=L/4^n`$. Then

```math
\left|\frac{C}{4^{n-1}}-p\right|
\le\sqrt{\frac{3p(1-p)}{n}} .
\qquad (1)
```

For a uniform queue from all $`4^n`$ possibilities, the number of triggers has mean $n/4$ and variance $3n/16$. On the specified cycle the sum of those counts is $nC$, since each emitted digit occurs in exactly $n$ consecutive queues counting multiplicities. The covariance with cycle membership is $`nC/4^n-pn/4`$. Apply Cauchy–Schwarz. Distinct queues on one permutation cycle are essential here. In particular the two density sequences have equal upper limits.

## The real word, including crossing the exit

Use the [binary implementation](pair.md) with the chosen trigger, checking pairwise increments and storing the most recent nonzero digit. One header $I$ selects each width. The rest of the word is forced until EOF. Only at a complete digit can the leader encounter an accepting EOF, followed by a check of the entire unread queue for $E$ by the trailer. On the forced run every step before $E$ matches $F$. At $E$ actual activation persists. For $g=1,2$ the extra move leaves a single digit $g+1$ amid zeros, copied forever. For $g=3$ it leaves the all-zero queue still active, so one further move leaves a single one, copied forever. None of these extensions can accept. A malformed input also rejects.

There is exactly one raw accepting word per width, of length $`m=2(n+L-1)`$, and peak $`2n`$ bits. The [fixed cache](../logic-clock-sparse/four.md) of $k$ whole letters uses the first $k$ header zeros in control and requires $`n\ge k+2`$. It preserves these words, reducing the peak to $`2(n-k)`$ including terminal moves. Since $m$ is even, the external cap $`\lceil\log_2(m+2)\rceil`$ holds exactly when

```math
n+L-1\ge4^{n-k-1}.
```

Consequently some fixed cache yields infinitely many eligible lengths exactly when $`\limsup C/4^{n-1}\gt0`$. This gives one fixed machine. For each cache only $`O(\log(M+2))`$ eligible lengths are at most $M$, regardless of coincidences or their order, excluding every infinite positive-step arithmetic progression. A failure for every cache of one trigger says nothing about general machines.

## Exact solution for the remaining single trigger

Digit one has the [parity obstruction and doubling law](pair.md). For digit three the first hitting time and the section length have closed forms

```math
L-1=n2^n-2,\qquad C=3\cdot2^{n-1}-2 .
```

Count an initial injection from a fictitious row of zeros that appends three and produces $I$. Thereafter run the real rule. Split time into rows of $n$ moves including that injection. After row $j$, for $`1\le j\le 2^n-1`$, position zero (the first position) contains three. At position $i$ for $`1\le i\lt n`$ the digit is

```math
x_i(j)=2\left(\left\lfloor j/2^i\right\rfloor\bmod2\right)
+[j\equiv-1\pmod{2^i}] .
```

The outgoing bit is one exactly at $`j=2^n-1`$. For induction put $`x_i(0)=0`$. At row one the injection activates position one. At subsequent rows through $`2^n-1`$ the first digit is copied, again activating position one. At position $i$ the required input bit is one exactly when $`j\bmod 2^i\in\{2^i-1,0\}`$. This holds automatically for position one. In the first residue the low digit bit rises, in the second it falls and the high bit toggles. Thus the required change modulo four is one in both cases and zero elsewhere. The new digit activates the next position exactly when it is three or wraps to zero, equivalent to $`j\bmod 2^{i+1}\in\{2^{i+1}-1,0\}`$. This proves both the row and the outgoing bit formula.

The last row displayed is all threes and the control is active. It turns entirely to zeros in the next $n$ moves, passing the exit just before the last move. No earlier exit could have occurred since crossing one would leave no three ever again. Discount the injection and that last move to get the hitting time. For $C$ count the emitted threes, including the injection in place of the completing edge. Position zero contributes $`2^n-1`$ and each position $`i\ge1`$ contributes $`2^{n-i-1}`$. This proves the formulas. At this trigger the exact spectrum fails the checked unit cap eventually with every fixed cache. It passes eventually at external multiplier two without a cache, as $`m=2(n+n2^n-2)`$.

## Adverse data and checks

For $g=2$ the following are counts on the actual seed cycle. The third column counts trigger arrivals. The fourth counts *all* single moves through closure.

| $n$ | $`4^{n-1}`$ | $C$ | $L$ | Least whole-letter cache passing |
|---:|---:|---:|---:|---:|
| 2 | 4 | 4 | 7 | 0 |
| 3 | 16 | 13 | 30 | 0 |
| 4 | 64 | 22 | 59 | 1 |
| 5 | 256 | 232 | 708 | 0 |
| 8 | 16,384 | 12,478 | 45,013 | 0 |
| 19 | 68,719,476,736 | 712,108,426 | 2,836,372,520 | 3 |

Width nineteen gives respective fractions approximately $0.010363$ and $0.010319$. Counting the entire increment cycle would predict $C=4^{18}$. The actual count is far smaller and fails the unmodified threshold. Even at width seven a different section cycle of length 1,965 exceeds the required cycle of length 1,879. Neither the largest cycle nor their union identifies the word.

[Cut.lean](Cut.lean) checks that splitting the increment at the first trigger gives the actual emitted prefix and unconsumed old tail in a scan with the terminal trigger copied. It also verifies the digit sum identity before rotation. Run Lean 4.19.0 from `lean/` with `~/.elan/bin/lean -t0 -DwarningAsError=true` on its relative path. The declarations printed `propext` and `Quot.sound`. Rotation, permutation, end behavior, row induction, covariance and asymptotic deductions are hand arguments.

[cuts.py](cuts.py) checks every section edge against the completed single-step rule, residue isolation and first exit for all three triggers through width eight starting at two. It separately checks the rows and the move into the sink at trigger three. [cut.c](cut.c) reproduces the table using an integer increment and the first occurrence of digit two in the resulting numeral. It compares the moves with the [earlier direct and reverse counts](../logic-clock-sparse/four.md) at `2597dedbab83460f6cd6ebb380bb8bba0bf2fde6`. Run here with a compiler supporting `__builtin_ctzll`.

```sh
python3 -B cuts.py
binary=$(mktemp)
cc -O3 -std=c11 -Wall -Wextra -Werror cut.c -o "$binary" && "$binary"
rm -f "$binary"
```
