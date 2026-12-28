# Isolating a deadline with a short CLOCK description

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · [Machine syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) · candidate for review

**Lemma.** For a valid table $e$ of bit length $k$ and any $`a\ge0`$ there are two valid tables $`e_-,e_+`$, computable in polynomial time in $`k+a+1`$, with bit lengths

```math
 k_\pm\le C(k+\sqrt{a+2}) \qquad (1)
```

for an absolute $C$. There is one fixed integer $b$ such that, for **every** $`r\ge0`$, setting $`\ell_\pm=2k_\pm+2r+a+b+2`$ gives

```math
 T_{e_-}(\ell_-)-T_{e_+}(\ell_+)=A_e(r,a). \qquad (2)
```

Here $`A_e(r,a)`$ counts binary words of length $r$ having some legal accepting path from time zero through joint transition $`H=2^a`$, inclusive. A word contributes at most once. In the CLOCK frame the mixed count is $`T_e(\ell)=\sum_{2k+2j+c+2=\ell}A_e(j,c)`$ over nonnegative integers $j,c$. No bits are added to the external data word. In particular the new tables depend on $e,a$ alone.

The [previous isolation](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/isolate.md) used a delay proportional to the data length with a coefficient depending on the ratio of deadline to length. Its polynomial listing bound in the **numeric** coefficient is inadequate when the coefficient grows as a power of the length. Here the delay depends on a scale written onto a separate tape. One fixed slowdown works at every ratio.

## Setting the two start times

Write $`L=1+\lfloor\log_2(a+1)\rfloor`$. Use a fixed number of auxiliary tapes. All original tapes and heads stay unchanged during preparation. On tape one the initially scanned letter can be blank or either bit. Keep it in place. All other original tapes read blank.

1. Write the $L$ binary digits of $a$, with leading zeros as needed, on a work tape. Use a separate stationary instruction cell, initially blank. The first row issues the first digit, leaving the next instruction symbol on that cell. Each subsequent row reads its own instruction symbol, writes the next symbol and emits the specified digit on the advancing work tape. On the last row clear the instruction cell and enter the fixed arithmetic control. The digits can be written low first with a marked origin. This chain uses $`O(L)`$ rows and a **constant** number of states. Its symbol cost is accounted for below.
2. Starting with one mark, double a unary string once per decrement of the binary number until it reaches zero. A zero test, decrement and return take $`O(L+1)`$ steps. For doubling, read one tape left to right, issuing two marks on the other per mark and erasing the old string. Reset both heads at their marked origins, then exchange roles. The cost for length $u$ is $`O(u+1)`$. At the end a tape has exactly $H$ marks and is positioned at the first mark. The total cost is $`O((a+1)(L+1)+\sum_{i\lt a}(2^i+1))=O(H)`$, including $a=0$. All work symbols scanned after the digit chain belong to a constant alphabet.
3. With $`D=2^b`$ scan these $H$ marks at $`D/2`$ ticks per mark in the first version and $`3D/2`$ in the second, using stays followed by a right move. The first blank ends preparation on the tick reading it.

Let $`c_0 H`$ bound the cost outside the per-mark scan, including the last blank and all phase changes. Such an integer $`c_0`$ is obtained from the fixed scans and the digit cost above **before** choosing $D$. Take $`D\ge\max(4,4c_0)`$ once. Counting residues in parallel below and the fixed hold states do not add ticks. With $`B=DH`$ the actual preparation times $`P_-,P_+`$ obey

```math
 B/2\le P_-\le 3B/4,\qquad 3B/2\le P_+\le 7B/4. \qquad (3)
```

These bounds are independent of the input, even for the empty word.

## Preserving time exactly

Apply the [previous delay arithmetic](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/Delay.lean) with the **actual** preparation time $P$ of that version. On every preparation tick update the residue modulo $`D-1`$ in finite control. Mark the origin of a fresh tape on the first tick. Move that head right on each wrap, staying otherwise. Its distance $n$ and final residue $m$ satisfy $`P=(D-1)n+m`$, $`0\le m\lt D-1`$.

If the source initially accepts, the last preparation tick enters the accepting halt. Otherwise, while the extra head is off its origin, take one original row and move that head one cell left per tick, preserving $m$. At the origin the next original row costs $`D-m`$ ticks and each later one costs $D$. In each case wait stationary and perform the original joint transition **on the last tick**. An accepting row enters the halt then. A blocked row cannot supply acceptance. Thus for every input the new accepting times are precisely the images of the old ones by

```math
 t\longmapsto\max(P+t,Dt). \qquad (4)
```

Indeed the charge through $`t\le n`$ is $`P+t`$, and for $`t\ge n+1`$ it is $`P+n+D-m+D(t-n-1)=Dt`$. Waiting before every step for a full $D$ ticks including the row, without crediting preparation, would lose the inclusive endpoint.

In (2) the same lengths $j$ occur in both bins and the budget at each is $`M_j=2^{2r+a+b-2j}`$. This alignment uses the two **actual** description lengths separately.

* If $`j\lt r`$, then $`M_j\ge4B`$. Both preparation times are at most $`M_j/2`$. When $`Dt\le M_j`$ also $`t\le M_j/4`$, so both versions fit. Otherwise neither fits. Both count **exactly** the source successes through $`H4^{r-j}`$.
* At $j=r$ the second version starts too late. The first fits exactly the times $`t\le H`$ by (3), including $t=H$.
* At a larger active $j$, $`M_j\le B/4`$ is below both start times.

Take existence over times for each word, then sum. [Gate.lean](Gate.lean) proves this identity for arbitrary word and time relations given (4) and the indicated inequalities.

## Charging every unary field

CLOCK lists all tape triples in every row, including stationary tapes. Numbering the digit chain by states could also move the required final state upward, charging a new cost for every row entering it. The following layout addresses both issues.

**Tape columns.** Keep the input tape. For each originally blank work tape concatenate its ordered triples of unary read, write and move fields through all source rows. Keep one tape per distinct such string. Equal columns start with identical contents and head positions. Inductively they have the same read, writes, movements and legality of a left move from zero at every step of any chosen row sequence. Projection and duplication therefore preserve exactly the legal row sequences and their times. This includes zero rows. The input is never identified with a blank work tape.

If $u$ tapes remain including the input, the $`u-1`$ distinct work strings have total length at most $k$. Those of length at least $`L/4`$ pay for $L$ new fields apiece at cost at most four times their lengths. There are fewer than $`2^{\lfloor L/4\rfloor+1}`$ shorter strings. Thus

```math
 uL\le4k+(2^{\lfloor L/4\rfloor+1}+1)L
      =O(k+\sqrt{a+2}). \qquad (5)
```

The last estimate follows from $`2^L\le2(a+1)`$ and boundedness of $`L2^{-L/4}`$. [Columns.lean](Columns.lean) uses the integer code with a leading one for each distinct binary string.

**Symbols.** Keep blank and both input letters in place, remove unused other symbols and renumber the rest in order. If $v$ other symbols remain, the cost of just one occurrence per symbol gives $`v^2\le2k`$. Insert a constant number of low-valued auxiliary symbols after the input letters, shifting ordinary source symbols by at most a constant. Put the instruction symbols **after** these. Only the digit chain uses the high symbols. Its rows have constant state indices, $u$ constant-size original triples and a constant number of extra triples, costing $`O(u+v+L+1)`$ bits per row. The total $`O(uL+vL+L^2)`$ fits (1) by (5), $`2vL\le2k+L^2`$ and $`L^2=O(\sqrt{a+2})`$.

**States and rows.** Use initial state zero, fixed low preparation states, a constant block of copies per nonfinal source state in source order, then the sole accepting halt. The fixed block accommodates the residue, the wait count and the requisite phases because $D$ is absolute. An occurrence of source state index $i$, including the old last state as a target, costs $`O(i+1)`$ in this layout. The case of a sole initially accepting state needs no simulation rows.

In a waiting phase retain the **source state**, with no row index. List the stationary version of each possible outgoing row guarded by its actual read tuple. The stationary version writes its read symbols. The final tick chooses a matching original row, including the original boundary checks. Earlier guesses cannot change the tuple or the source state. Every legal path lifts by using the corresponding guards, and projecting a successful path retains only legal original rows. All auxiliary tapes except the credit head are held on a fixed finite set of possible low symbols after preparation. Duplicate rows over these possibilities and the constant control modes. Each original row thus pays only a constant multiple of its original unary cost, including the cost of the extra triples. Preparation away from the chain has a constant number of rows at $`O(u+1)`$ bits each. There are no wildcards.

All four unary header counts are bounded by $`O(k+L+1)`$. The finite control, new symbols and rows can be listed by comparing columns and expanding the indicated fixed templates in polynomial time in $`k+a+1`$. The $H$ marks are made by the described table at run time, never in its description or in its listing. This proves (1).
