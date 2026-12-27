# What exact breach can observe at a squared logarithm

**SYNTH · candidate for [syntax and clock](../../../../../../OBLIGATIONS.md).** Use the [two-head conventions](root.md) with the unit cap $`h(m)^2`$, where $`h(m)=\lceil\log_2(m+2)\rceil`$ is the binary length of $m+1$. A band consists of all sizes having the same $h$.

Let $V(i)$ be a nondeterministic test on the binary numeral for $i+1$. Give an effective bound of $`2^{O(j)}`$ time and $`O(j^2)`$ cells on each of a fixed number of tapes, with $j=h(i)$. Count the input and endpoints. One can compile this test to a fixed **always rejecting** two-head automaton $B$ and a strictly increasing unary map $T$, polynomial in $n+1$ for the fixed description. Write $E(m)$ for the existence of a breach at length $m$. Then

```math
\begin{aligned}
E(T(n))&\iff \exists i\le n\ \big(h(i)=h(n)\ \land\ V(i)\big),\\[0pt]
\exists m\le T(n)\ E(m)&\iff \exists i\le n\ V(i).
\end{aligned}
```

Each negation gives exactly the complementary test on the same query. Thus even **exact** breach can test inclusive acceptance by using the inclusive predicate itself for $V$. Arbitrary exact acceptance changes the first right side to a single point only if one can eliminate the earlier positive sizes in that band. The obstruction to an increasing map follows from the record argument below.

## Why bands arise

Let $G(m)$ be the largest separation achieved at length $m$ on any input, including the position just reached by a halting move. An increase to a new positive record must occur before or on the first arrival of a head at the right marker. From then on that head stays at the rightmost position and distance can only decrease. No preceding instruction for the record can have read that marker. Hence the same prefix of instructions works on any extension, irrespective of additional bits. Moreover, if a record uses the newly available position on an input one bit longer, its predecessor gap is at least the record minus one. That predecessor is reproducible at the shorter length, even when the last move of its prefix lands on the new marker. These statements include a first step from the left marker and allow the head order to change.

```math
G(m)\le G(m+1)\le G(m)+1 .
```

It follows that exact breach is a final segment in every band, possibly empty. This applies to every machine, without any promise. It also holds on plateaus of other caps. For example, move one head alone for $37$ steps, clamping at the right marker, and halt. At length $62$ the peak is $37$ and the cap $36$. At length $63$ the cap is $49$ and the breach has disappeared. Inclusive breach stays true.

Consequently an order-preserving polynomial map into exact breach at one fixed description cannot represent even a checked machine accepting exactly the even lengths with synchronous heads. Its first $n+1$ source answers would require order $n$ alternations. Up to a polynomial in $n+1$ the target has only order $`\log(n+2)`$ bands, with at most one upward change inside each and one possible change at each boundary. This argument allows repetitions in a nondecreasing map and leaves arbitrary reorderings open.

## A common width for all numerals of one length

Use [CLOCK's growing layout and payment phases](../logic-clock-square/square.md) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`. Only the phase after choosing the width changes. We give the constants because both the upper edge of the band and the initial size are sensitive to rounding.

1. At level $j$ a row has $`j^2`$ fixed-width blocks with $j$ selected, including the first and last. At level one a single selected block has an end flag. Copy the old selection flags, dropping the end flag, insert two unselected blocks after every old selected block, and append a selected end block. This forces the next width and selection count. An immutable validated old row drives the comparison. Even for invalid new data there are at most $2j+1$ extra leader blocks in this growth. The heads move in lockstep on paired bits.
2. Use first the fixed computation described below, independent of the growth parameter. Let $`b_0`$ cover its grouped cell codes, marks, tags and all constant fields. Take a sufficiently large power of two $`p\ge16`$ and put

```math
b=p^2=2^\beta,\qquad D=2^p,\qquad L=4p,\qquad R=40 .
```

Choose $`b\ge b_0+p+L`$ and enforce canonical unused bits. This accommodates a growth digit and a separate $L$-bit digit. The constant-state lap counts, block buffers and motion quotas do not need encoding on the tape. Choose $p$ also large enough for the time bound below. No program has to compute with its own code width.

3. Cross $D$ header zeroes together. Check the first one-block timer row with the leader. Require $`D^{u+1}`$ timer rows per visited level $u$, using a base $D$ digit on each selected block and $D$ laps in control. Begin at zero, compare successor digits with a carry, enforce reset on wrap, and leave on the last maximal row. Continue to the next level by growth, or at the same width begin the computation. The old end flag and the compared flags control every operation. At this switch the leader has crossed exactly

```math
P_j=D+b\sum_{u=1}^j u^2 D^{u+1}
```

bits. As in CLOCK, $`P_0=D`$ and $`P_{u-1}\ge2^{pu}`$ bits precede any attempt at level $u$. The gap up to and throughout this width is at most $`bu^2=(pu)^2`$. This covers partial rows, arrival at the right marker, failed comparisons, a forged switch or an infinite failed attempt. The header has zero gap. No separation so far can breach on **any** word.

## What is certified before release

All new rows at level $j$ have the same layout and preserve the selected positions. From a validated row the trailer starts at its first bit and the leader immediately past its last. A paired scan of an entire successor restores this invariant. Unexpected EOF or any failed local condition halts rejecting without further moves.

Choose $N=i+1$ by reading one bit on each selected block of the first computation row, least significant first and highest bit one. Thus $`2^{j-1}\le N\lt 2^j`$. Maintain those bits unchanged in a track through the computation. Require exactly $`2^{Lj}`$ computation rows via a separate base $`2^L`$ counter on the selected blocks. Start at zero, end on the first all-maximal row, and check each increment in the paired scan. The counter controls the **number of rows**, independent of run duration.

Here is the fixed computation for which the payload is chosen.

* Supply an initial tape with one slot per block indicating its selection, numeral bit if selected and last-block flag. Its initial content is checked block by block against the layout and numeral track. The other tapes start blank. Extract the digits into a contiguous input, reversing order if necessary, and run $V(i)$. Count $j$ and $`j^2`$ by the selected and total slots. Compute $`r=\mathrm{bitlength}(j^2)`$.
* On designated output tracks form unary marks with totals $r$, $rj$ and $`r^2`$, respectively. Allow two, two and four slots per block. Indeed $`j^2\lt 2^{2j}`$, so $`r\le 2j`$. One implementation counts in binary, multiplies by repeated addition and scans each output tape, filling its first prescribed number of slots. The block order is available from the initial tape. Only polynomial overhead in $j$ is needed for these extra computations. Enter a designated success state only with these tracks complete and an accepting run of $V$. Permit that state to idle with its tracks unchanged.
* Use a fixed number of cells per block per tape for the space bound, with the first cell in each block reserved on the input and output tapes for its corresponding slot tuple. Strides across those tuples are constants. Equivalently these tapes can use one cell per block and the work tapes a larger fixed number. Fixed alphabets suffice. All preparation, simulation and output fit within $`2^{Lj}-1`$ transitions after choosing $p$ from the effective bound, including $j=1$. The computation itself never uses $p$.

Check these rows by the [adjacent configuration check](../logic-clock-square/square.md#deterministic-read-schedule). Each row has a single joint state and instruction, one head mark per tape, the correct read symbols at those marks and no illegal boundary move. Simultaneously comparing old and new blocks checks the writes, state and incoming moves with one cell of delay. Flush the pending check on the known final block. Require the initial configuration, the counter and selection fields, and success at the final row. The last row can use a stop tag. All earlier success rows must idle. These local checks permit every successful run of the bounded computation and imply such a run, including correct totals on all three output tracks.

Next require exactly $RN$ **tail rows**. Keep the flags and output marks by exact paired copying. On the selected positions start with the certified numeral, then count down through one, using $R$ copies per value. The first copy matches the old numeral, subsequent copies of a value are identical, and a decrement uses one borrow bit. A first-digit and higher-zero test detects one. A finite counter counts copies and only the final copy of one can release. There is no zero row. In particular $N=1$ still takes $R$ rows. Release without testing physical EOF, since the new question concerns prefixes. All earlier checks must be finished including that of the final bit.

The leader has now crossed exactly

```math
F_j(N)=P_j+bj^2(2^{Lj}+RN).
```

A prefix reaching release exists exactly when $V(i)$ holds. The final validated row is still entirely between the heads, available to the trailer. The leader may be at the right marker.

## Limiting the peak with the trailer

Set

```math
H_j=Lj+\beta+r,\qquad J_j=H_j^2+1,\qquad T(i)=F_j(i+1)+J_j.
```

Consume exactly the last row with the trailer. For each block read its $b$ bits in lockstep with the leader, then advance the leader alone so its **total** number of advances for this block is

```math
L^2+2L\beta\,s+2\beta\,a+2L\,e+z .
```

Here $s$ is the selection bit and $a,e,z$ count the three kinds of marks in that block. These data can be buffered in finite control. The base $`L^2`$ exceeds $b$. After the end flag add $`\beta^2+1`$ leader-only moves and halt. The sum is

```math
L^2 j^2+2L\beta j+2\beta r+2Lrj+r^2+\beta^2+1=J_j .
```

The initial gap $`bj^2`$ exactly offsets the trailer's advances. Thus the maximum possible gap is $`J_j`$, achieved with that many suffix bits and unchanged by any extra suffix. An early end during the motion halts in place, with no larger gap. No input after release can change the quotas, since the trailer only consults validated data. All halts reject.

## Paying for the peak before the next query

The choice of $H_j$ is exact. Put $`X=bj^2 2^{Lj}`$. Since $`2^{r-1}\le j^2\lt 2^r`$ and $`b=2^\beta`$, one has $`2^{H_j-1}\le X`$ and $`X+2^{Lj}\le2^{H_j}`$. Also $`\beta\le p`$ and $`r\le2j`$ imply $`H_j\le6pj`$ and $`J_j\le37 b j^2`$. The entire offset fits even when the leading coefficient is one below the next power of two. Indeed

```math
\begin{aligned}
P_j+bj^2 RN+J_j+1
&\le 80 b j^3 2^{p(j+1)}\\[0pt]
&\le 2^{7+(3p+3)j}\lt 2^{Lj}.
\end{aligned}
```

Use $`P_j\le2b j^3 2^{p(j+1)}`$, $`N\lt2^j`$, $`b\le2^p`$, $`j\le 2^j`$ and $`p\ge16`$. Consequently $`h(F_j(N))=h(T(i))=H_j`$, with the $+1$ in the binary length accounted for. The gap at $T(i)$ exceeds the cap by exactly one.

Within a band the next prefix requires $`R b j^2\gt J_j`$ additional bits. Between bands $H_j$ increases strictly. Thus **every** later prefix requires more than $T(i)$ bits. At $T(n)$, any release with smaller band has peak at most $`H_{h(n)}^2`$. A release in the same band from $`i\le n`$ can always finish its motion and breach by extending to that length. This proves the first formula. Through $T(n)$ every earlier accepted index has its own breaching length $T(i)$, and any actual breach there or earlier must be from a release with index at most $n$. This proves the second formula, including $n=0$.

Finally $`j=h(i)`$ implies $`2^j\le2(i+1)`$, so all terms of $T$ and its unary output cost polynomial time per description. All finite tables, the computation and $p$ are fixed independently of the query. The only computational bounds required at compilation are for the source test being represented.
