# Bounded acceptance with an uncharged write-only query tape

**Yes.** There is one recursive membership oracle $A$ for which the squared-logarithmic test on ordinary tapes admits a single polynomial-per-description inspector and unrestricted acceptance does not. This holds even with nondeterministic query writing. The same oracle gives the separation when both source models must write deterministically.

[Removing the unequal pairs](mask.md) gives a second, sparse oracle. At that oracle restricted inspection is polynomial per description with deterministic writing and fails with nondeterministic writing. One call and linear time translate membership in either direction between the two oracles.

The earlier [charged-storage construction](../logic-oracle-space/separation.md) at `4e7190926f5841639eacff992f2045ea54719a8f` cannot simply drop its query-tape charge. Its witness guesses an arbitrary column word while writing it, using only finite control. For **every** oracle that witness would now pass the cell test. Instead, the decisive word below has two related halves. A short summary may involve arbitrarily many long words. What matters is whether it can isolate one particular matching pair.

## Model and bounds

Use initially blank nondeterministic machines with finitely many one-sided ordinary tapes, heads initially at zero and moving by at most one. In one transition the machine can update its ordinary tapes and append at most one bit to an unreadable tape. A separate query step receives the membership bit and clears the tape. There is no length feedback, nesting or other way of observing a pending word. All steps count. The following two conventions apply to the **source** machines.

* In mode $F$ the choices during writing can be nondeterministic.
* In mode $D$ a marked writing phase is deterministic through issue of the query. Choices may precede it and may resume after the reply. This is the Ruzzo–Simon–Tompa convention for generating the word. Entering the phase does not supply an uncharged prefix.

States specify ordinary transitions or a query instruction. A query has at most two successor possibilities when its reply is unknown. In mode $D$ write $`b(M)\ge1`$ for the least positive integer such that each local transition has at most $`2^{b(M)}`$ alternatives for fixed state and scanned symbols. This measures branching of the transition table. It is unrelated to an inspector's polynomial degree.

The inspector receives the description $`(M,c)`$, with the mode in the machine code and $`c\ge1`$ an integer, and a unary bound $n$. Let $`\ell(t)=\lceil\log_2(t+2)\rceil`$. The restricted bit $`S^A(M,c,n)`$ asks if a run first accepts at some $`t\le n`$ and visits at most $`c\ell(t)^2`$ cells on **each ordinary tape** through that time, including cell zero. The unrestricted bit $`U^A(M,c,n)`$ drops just this test. Every inspector is deterministic, uses the same $A$, and pays for its query writes. No exponent, extra length restriction or time clock is supplied.

There is a one-query inspector for $`S^A`$ taking polynomial time in $n+2$ on every fixed description. For $`U^A`$ the following sharper bounds hold, in this transition model. Put

```math
d(M)=
\begin{cases}
2 & \text{in mode } F,\\[0pt]
2+1/b(M) & \text{in mode } D.
\end{cases}
```

* One query suffices in time $`O_{M,c}(2^{\sqrt{n/d(M)}})`$.
* Every correct unrestricted inspector for mode $F$ takes $`\Omega(2^{\sqrt{n/2}})`$ time on one fixed description for **all sufficiently large** $n$. For each fixed $`b\ge1`$, the same conclusion holds for mode $D$ with $`d=2+1/b`$ in place of 2, on a fixed machine of branching parameter $b$. Even correctness just on that branching class suffices.

These are uniform inspection statements. On a single description in isolation one can hardwire the first accepting bound, if any. The numerical constants in $d$ use the specified bit and transition charges. [Verification and scope](verification.md) gives the formal and finite checks.

## The old oracle fails in mode $F$

Keep the earlier oracle itself, calling it $`A_0`$. Suppose $J$ decides the new restricted problem in mode $F$ relative to $`A_0`$. Form a deterministic program in the old enumeration that passes the input to $J$ with the mode tag and the same bound. Let $i$ be its index. Only its behavior on the old witness $`M_i`$ with $c=1$ matters. That machine writes $`0\,1^i0`$, guesses an arbitrary nonempty payload during writing and accepts exactly on a yes reply. It need never leave the first cell of any ordinary tape. Its unrestricted answer is therefore exactly its new restricted answer at **every** bound, including on the negative inputs used in the old diagonal.

By the [one-sided consequence of the earlier construction](../logic-oracle-space/sharpness.md#one-machine-forces-growing-polynomial-degrees), column $i$ is empty and the program cannot give a timely negative for any sufficiently large bound $n$. It must answer no, so its time is at least $`2^{\lceil\sqrt{n-1}\rceil}`$. The wrapper uses at most linear overhead in $n$ and the running time of $J$ on this fixed machine. Thus even the new **restricted** problem at $`A_0`$ needs $`\Omega(2^{\sqrt n})`$ time on a fixed description for each correct inspector. This is a failure of that oracle. The following construction chooses a different one.

## Raw words and coded answers

Words beginning in zero have the form

```math
w(i,x,y)=0\,1^i0\,x\,\mathrm{rev}(y),
\qquad |x|=|y|\ge1,
```

or are malformed. Here $`\mathrm{rev}`$ reverses the bit string. The prefix determines the column $i$ and the remaining length determines the split. **Every unequal pair answers yes.** A matching pair answers no except at designated marks. Marks are allowed only for

```math
k\ge16,\qquad |x|=|y|=p=k^2,\qquad 0\le i\lt k,
```

with at most one marked payload $x=y$ per such stage and column. All malformed words and the empty word answer no. The raw part has a dense, easy background. Only its exceptions will be chosen by diagonalization.

Given any such mark table, complete the oracle with canonical addresses beginning in one. Use a header $h$ containing this leading bit, the problem tag and self-delimiting encodings of $M,c,n$. For instance encode each bit string $z$ by $`1^{|z|}0z`$ and numbers in canonical binary. Require explicit finite alphabets, states and transition lists, including a syntactic check of mode $D$. Pad with zeros to length

```math
L=\max\{n+2,\ 2^{|h|},\ 2^e\}.
```

Store the indicated acceptance bit relative to this very completion. A source run of at most $n$ steps can query only words of length at most $`n\lt L`$. This defines all answers by length induction, including on machines that themselves write summary addresses.

For a machine $M$ choose an effective positive integer $`a=a(M)`$ such that the state, ordinary contents and heads within the first $s$ cells per tape can be encoded in $as$ bits for all $`s\ge1`$. Use a fixed state field and a fixed symbol field plus a head flag per cell, padding unused cells by blanks. No pending output is in this configuration. Set

```math
\begin{aligned}
e_S &= \left\lceil\sqrt{(3a+4)c}\right\rceil\,\ell(n),\\[0pt]
e_U &= \min\{j\in\mathbb N:d(M)j^2\ge n\}.
\end{aligned}
```

For fixed $M,c$, the header contribution $`2^{|h|}`$ is $`O_{M,c}((n+2)^2)`$. Thus the restricted address is polynomial in $n+2$ and the unrestricted one has the asserted cost. An inspector computes the header and exponent by integer arithmetic and prints the padding. A binary counter traversed with the head returning to the low end after each carry costs linear time in the number of printed bits plus initialization, by summing the carry lengths. The unary input and polynomial work on its binary length fit the stated bounds. This proves both upper bounds once the marks are chosen.

## Which marks can short summaries detect?

Fix $`k\ge16`$, $p=k^2$ and $`i\lt k`$. Inspect **all** canonical addresses shorter than $`2^k`$. Since $`2^{|h|}\le L`$, there are fewer than $`2^k`$ such headers in total. We exclude a set of payloads for each header, without using any oracle bits.

### Restricted headers in either mode

Fix a possible final accepting time $`t\le n`$. Keep ordinary heads within the first $`s=c\ell(t)^2`$ cells on their respective tapes throughout the run. This exactly tests visited cells because the tapes are one-sided and a head cannot skip cells. A prefix is never tested with its own smaller time, and a run ending early cannot use the allowance at $n$.

Consider a complete question, starting just after the preceding reply or at initialization, ending just before its own reply. There is no intervening reply. Record the following data for a word in the specified column and width.

1. Record $t$ and the times at the start, just after the prefix and the first $p$ payload bits have been written, and at the end of this question.
2. Record the three ordinary configurations at these times, including the control and any writing-phase flag.

For a fixed record let $X$ be the possible $x$ from paths generating $`0\,1^i0\,x`$ in its first piece. Let $Y$ be the possible $y$ from paths generating the reversal of $y$ in its second piece. Require the stated times and configurations, the ordinary cell bound and the absence of internal replies or halts. The cut is immediately after writing the last bit of $x$. Idle steps after that bit belong to the second piece.

The attainable pairs are **exactly** $`X\times Y`$. The second piece cannot inspect the pending output, and the two paths meet at the same configuration and time. Splicing preserves the cell ceiling and all transition restrictions, including determinism when required. These sets can be obtained by finite enumeration, independently of the rest of the run.

If $`X\cap Y`$ is a singleton, exclude its unique member. Otherwise exclude nothing. To see why this suffices, suppose $x$ is a permitted mark and $`(x,x)`$ occurs in this rectangle. Some $`z\ne x`$ also lies in the intersection.

* If a formerly negative query $`(x,x)`$ becomes positive, the pair $`(z,z)`$ still supplies a negative reply because only one mark is allowed here.
* If a formerly positive query $`(x,x)`$ becomes negative, $`(x,z)`$ supplies a positive reply using the unequal background.

Both substitutions preserve the complete record. They preserve the ordinary configuration just after the reply too, since that step consumes the word and sees only its membership bit. The exception is exact for this record. If the intersection contains just $x$, marking $x$ removes its only possible negative reply. Forgetting the middle configuration would also be unsafe. For instance a relation consisting only of the two pairs $`(0,0)`$ and $`(1,1)`$ can gain its first positive reply on one mark, since the crossed pairs are absent.

The record takes at most $`3ac\ell(n)^2+4\ell(n)\le e_S^2`$ bits, using fixed widths at this header. As $`e_S\le k-1`$, at most $`2^{(k-1)^2}`$ payloads are excluded by this header, even with arbitrary nondeterminism during the write.

### Unrestricted headers

In mode $F$ a short address has $`n\le 2(k-1)^2`$, too small to write the two halves. Nothing is excluded.

In mode $D$, put $`b=b(M)`$. Exclude every $x$ for which any possible history within $n$ steps could issue the matching word, allowing arbitrary answers even to earlier queries. If the deterministic writing phase starts after $r$ steps, then

```math
r+2k^2\le n\le(2+1/b)(k-1)^2,
\qquad br\le (k-1)^2.
```

There are at most $`2^{br}`$ histories of length $r$, counting prior replies among the alternatives. Each such entry into a writing phase determines at most one finished word. Summing the geometric series over all eligible $r$ gives fewer than $`2^{(k-1)^2+1}`$ exclusions. Even if the first bit may be chosen on the transition entering the phase, count that transition in $r$. Both full halves remain to be written because there is a prefix. This last counting argument would fail in mode $F$, where a single entry permits many continuations. It is used only to sharpen the control's unrestricted time bound.

### Total exclusions and nested calls

Let $`E_{k,i}`$ be the union of the exclusions. It is a computable finite set and

```math
|E_{k,i}|\le 2^{k+(k-1)^2+1}
=2^{k^2-k+2}\le 2^{k^2-2}.
```

Call a table legal if it satisfies the shape and uniqueness conditions and never marks an excluded payload.

**Stability lemma.** If two legal tables agree before stage $k$, their completed oracles agree on every summary of length less than $`2^k`$. Raw replies need not agree.

Prove this by induction on the queried summary length. Transfer an accepting run with its original times from one table to the other. Shorter summary replies are identical by induction. An affected raw question must be a matching pair at some stage $`j\ge k`$. This header was considered when computing exclusions at $j$, since its length is less than $`2^k\le2^j`$. For an unrestricted header the affected question is impossible. For a restricted header replace that entire question by the same-record alternative giving the original reply. Its replacement is evaluated only in the destination table. No additional reply occurs within it. The next segment therefore starts at the same time with the same ordinary configuration and cleared query tape. The final segment without a reply can be copied unchanged. The same argument in reverse proves equivalence.

This induction handles adaptive chains of summaries. It asserts existence of a run with the same answers at the same times. Individual source computations can change.

## One table for all inspectors

Enumerate pairs of a deterministic oracle program, possibly partial, and a target class $F$ or $`D_b`$ for a positive integer $b$. Use index $i$ for the pair. Build one blank machine $`M_i`$ of this class that asks only a matching pair in column $i$ and accepts exactly on yes. It can ask any such pair of width $`p=k^2`$ within a computable time $`T_i(k)`$ independent of its payload, where

```math
T_i(k)=d(M_i)k^2+O_i(k).
```

Here are fixed implementations. The size $k$ is chosen by a run and is never a parameter of the description.

* In mode $F$, emit the prefix and then guess the first half bit by bit while pushing those bits onto an ordinary tape. On each bit choose whether to finish this half. Read back the stack in reverse, appending one bit per transition, and query. A bottom tag and a turn at the top cost at most constant extra time. The cost is $`2p+O_i(1)`$.
* In mode $`D_b`$, first guess a stack of groups of up to $b$ bits. One ordinary symbol can store a group and its width. A full group takes one transition with exactly $`2^b`$ alternatives. To avoid an extra stop choice on a full group, guess a positive block size in groups on a separate unary tape and choose the last group's width in finite control. Scan this tape back and forth, producing one group per marked cell, using a separate binary stop-or-continue choice at each block boundary. Mark both ends and allow a one-cell block. Every choice has at most $`2^b`$ alternatives. On stopping, enter the deterministic phase. Emit the prefix, traverse the stack backward emitting bits in reverse order, then forward emitting the original bits, and query. The machine can hold the current symbol in finite control and move to the next cell on emitting its last bit. Thus both scans together take $`2p+O_i(1)`$ transitions, with no per-group gap.
* To obtain width $k^2$ in the latter machine, choose $`q=\lceil k/b\rceil`$ groups per block, last width $`k-b(q-1)`$, and $k$ blocks. The preparation costs $`kq+O_i(q+k)=k^2/b+O_i(k)`$. Reverse the desired first half when choosing the stack. Every payload is possible. The control timings depend only on these lengths. In both machines one can compute $`T_i(k)`$ by timing the described choices with zero data and a yes reply. The machines never accept from an unequal pair, regardless of other choices of lengths.

At each stage $`k\ge16`$ perform the following finite steps.

1. Use the completion of the earlier table with no marks from $k$ onward. For every $`i\lt k`$ and every integer $`T_i(k)\le n\le 4k^2`$, try program $i$ on $`(M_i,1,n)`$ with unary $n$ for at most $`2^k-1`$ steps. The interval may initially be empty. Use the same provisional oracle throughout the stage.
2. Retain **all direct matching-pair probes** made in these trials and in earlier stages, including queries to future stages, questions by other programs and questions before timeouts.
3. In column $i$ at this stage put a mark iff at least one of its trials returned no. Choose the lexicographically first payload outside $`E_{k,i}`$ and the retained probes. Make no other changes.

Through stage $k$ the number of retained probes, even counting repetitions, is at most

```math
k^2(4k^2+1)2^k\le 2^{4k}\le2^{k^2-2}.
```

Indeed $`k\le2^k`$ and $`4k^2+1\le2^k`$ for $`k\ge16`$, the latter by induction. Together with the exclusions this leaves at least half of the $`2^{k^2}`$ payloads in each column. The columns are disjoint.

The resulting oracle is recursive. To decide a potential mark, replay the finite stages up to its own, using finite path enumeration for the exclusions. At each stage a provisional table is already given everywhere, with its tail empty. Its summaries are computed by decreasing word length. This does not require a future decision. In the final oracle first decide raw questions by the stage procedure and use the same length induction for summaries.

## Why a fixed machine suffices

Each trial at stage $k$ has the same transcript in the final oracle through its stopping point. It cannot pay for a word of length $`2^k`$. Its summaries are therefore fixed by the stability lemma. All its direct probes are protected by the retained set or are permanently fixed anyway. Induction on the deterministic steps gives the claim.

If program $i$ is correct for its target class, no mark can ever occur in column $i$. Otherwise one preserved negative at a bound $`n\ge T_i(k)`$ would face a matching accepting run by that bound. Consequently $`M_i`$ never accepts, and the correct answer is always no. At every tested bound a negative within budget would force a mark. So the time is at least $`2^k`$ there.

Fix this same $i$ and write $`d=d(M_i)`$. For all sufficiently large $n$ take $`k=\lfloor\sqrt{n/d}\rfloor-h_i`$ where the fixed integer $`h_i`$ is large enough that $`T_i(k)\le d(k+h_i)^2`$ eventually. Then $`i\lt k`$, $`T_i(k)\le n`$ and $`n\le4k^2`$ eventually because $`d\le3`$. Thus the bound is $`\Omega_i(2^{\sqrt{n/d}})`$ on one description at every sufficiently large size. No search for a program's time degree occurs.

## Scope and comparisons

The construction uses the single pending unreadable word and the charge for each emitted bit. The rectangle argument applies between consecutive replies even if the machine makes adaptive choices elsewhere. Reading the first half back from the query tape or receiving an intermediate oracle answer about it would require another argument. The separation concerns this relativized inspection problem. It establishes no unrelativized or two-head result.

The closest precursor is [Ladner and Lynch (1976), sections 1–2 and Theorem 2.2](https://doi.org/10.1007/BF01683260). Their [proof on page 26](https://www.academia.edu/25899413/Relativization_of_questions_about_log_space_computability) counts edges uniquely supported by a query. Here cutting a timed edge a second time supplies the unequal-pair alternative as well, protecting both replies simultaneously across all short coded questions. Their all-path halting condition does not hold by assumption here. Finite bounds replace it.

The control uses the query convention of [Ruzzo, Simon and Tompa (1984)](https://doi.org/10.1016/0022-0000%2884%2990066-7), [section 4, definition after Example 1, pp. 224–225](https://www.academia.edu/80787546/Space_bounded_hierarchies_and_probabilistic_computations). Their Lemma 7 permits replacing the oracle by a reducible one for a short-query normal form. Here the same set answers every question. See also the [comparison of three conventions](https://redirect.cs.umbc.edu/~chang/papers/log/l-book.pdf#page=4) by Hartmanis, Chang, Kadin and Mitchell and [Baker, Gill and Solovay, Theorems 1, 3 and 5](https://doi.org/10.1137/0204037) for coding by length, an unseen word and future reservations. These are methodological precedents. No external theorem is required for the new construction. Priority and independent review remain open.
