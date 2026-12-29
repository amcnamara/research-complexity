# Actual rows with a late first failure

The [upper bound](window.md) still allows arbitrarily large reduced delays. Here is a printed example with four third reads, two forward binary rows and a genuine last vertex. The same examples will support a [width comparison](labels.md).

## The two proposals

Take $`q=4k+2`$ with $`k\ge1`$, and $a=q-4$. There is a first bit for colour, $a$ bits $`A_0,\ldots,A_{a-1}`$, and six bits $`B_0,\ldots,B_5`$. Each proposal writes the colour constant zero. In each group $F$ copies the next higher index, and $G$ the next lower index, with exactly these four exceptions at the ends.

```math
\begin{aligned}
 F_{A_{a-1}} &= B_2\oplus B_0, &
 F_{B_5} &= A_0\lor\neg B_4,\\[0pt]
 G_{A_0} &= B_3\land B_5, &
 G_{B_0} &= A_{a-1}\oplus B_1 .
\end{aligned}
```

Both groups have multiplicity one at each depth. Among varying bits every end has one unary use and one use by a binary table. Interior bits have two unary uses. Exactly $`B_1,B_2,B_3,B_4`$ have one further use each. The colour has no uses. With $M=q+3$ bits this costs $2M+2$ printed names and $2M$ tables with $4M+6$ truth bits, plus $4M$ arity bits and the framing. At $`\lceil\log_2 M\rceil`$ bits per name and logarithmic framing this is $`\Theta(M\log M)`$ bits. These counts still hold with $M$ increased by any number of additional bits used precisely once in each map by unary copies.

## Exact incidences

Let $O$ be the outgoing mutuality test $`G(F(v))=v`$ and $I$ the incoming test $`F(G(v))=v`$. Write $c$ for the colour bit. On all strings,

```math
 O=[c=0][A_0\le B_4],\qquad I=[c=0][B_3\lor B_5].
```

Indeed in $GF$ the two XORs cancel and the other exceptional composition writes $`B_4\land(A_0\lor\neg B_4)`$ at $`A_0`$. In $FG$ the remaining test compares $`(B_3\land B_5)\lor\neg B_3`$ with $`B_5`$. All intervening copies invert. In particular $G$ fixes zero, $F$ on zero turns on just $`B_5`$, and that word has predecessor zero. Every red string is isolated. Loops have both incidences. On blue strings the two tests use disjoint pairs and each succeeds on three of four assignments. There are $`3\cdot2^q`$ tails, the same number of heads and $`9\cdot2^{q-2}`$ strings with both incidences. Thus there are $`6\cdot2^{q-2}-1`$ distinct answer labels after excluding the distinguished source. Every one is blue.

## Length and termination

Extend the forward proposal sequence from zero even past the first failed edge, solely to calculate the test. At word time $s$ write the two groups as

```math
 A_i=U_{s+1-q+i},\qquad B_j=V_{s-5+j}.
```

Start with both histories zero through time zero. The printed forward rules give

```math
 U_t=V_t\oplus V_{t-2},\qquad
 V_t=U_{t-q}\lor\neg V_{t-2}\quad(t\ge1).
```

In fact the $A$ cap at word time $s$ is $`U_{s-4}`$, so its row reads the two required values from the preceding word, also for the first four writes into the zero history. These equations are consistent with the two copy chains by induction. The $B$ cap starts immediately. The backward XOR repeats the first relation, and the backward AND asks for $`U_t=V_{t+q-2}\land V_{t+q}`$. Thus $Y=V$, $p=q-2$, $h=n=2$, $m=q$, and the [reduced memory](../bit-four-excess/xor.md#a-bound-from-the-delay-scale) is $`K=(q+2)/2`$. The forward rule makes the two backward AND arguments cover all positions once their later argument is at a positive time. This realizes the second coincidence of [runs.md](runs.md) on a finite segment.

At word $s$ the outgoing test is $`U_{s+1-q}\le V_{s-1}`$. Use three blocks of $q$ successive signal positions.

1. At times one through $q$, $V$ repeats the bits `1100`, ending in `11`. All $U$ bits there are one.
2. At times $q+1$ through $2q$, $V$ is one throughout and $U$ is zero. The last two ones in the preceding block give the first two zeros of $U$ here.
3. At times $2q+1$ through $3q$, $V$ repeats `0011`, ending in `00`, and $U$ is one throughout.

For $`0\le s\lt q`$ the left side of the outgoing test is zero. For $`q\le s\lt 2q`$ its right side is one. For $`2q\le s\lt 3q`$ its left side is zero again. At $s=3q$ the left side is one and the right side zero. The preceding edge supplies the incoming incidence. The source path has **exactly $3q$ edges**. Its simplicity follows from unique predecessors and the missing incoming incidence at zero.

[Physical.lean](Physical.lean) checks the cap identities and the first failure from the two word equations for all such $q$. [physical.py](physical.py) checks the actual tables and name counts, including $q=202$ where the first failed test is at word 606. The normalized backward AND then fails at $t=405$, beyond the previous short prefix test. Exhaustive small checks include all 512 strings at $q=6$ and 8,192 at $q=10$. They give 95 and 1,535 admissible labels respectively. The all-string proof above covers the other components for every size.
