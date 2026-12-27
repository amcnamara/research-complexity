# A common oracle where a bounded list cannot be shortened

This tests the missing implication in [uniform selection](uniform.md). The oracle is for a **relative language** comparison. The given graph sentence and the unrelativized problem have no oracle.

**Claim.** For every integer $k\ge1$ there is a recursive membership oracle $A$ such that every $`\mathrm{NE}^A`$ language has a deterministic $`\mathrm E^A`$ procedure with $k+1$ advice values per length, yet some $`\mathrm{NE}^A`$ language has no such procedure with $k$ values. For $k=1$ this hard language is tally. The oracle can depend on $k$.

In particular even the entire two-table conclusion for every nondeterministic machine need not imply uniform decision in a proof that relativizes. The gap holds with one oracle shared by all machines. A deterministic selector also gets access to the bits used to prepare the lists.

## A finite lemma for signed queries

Let $Z$ be positions of a finite Boolean array fixed at zero. A row is a disjunction of finitely many consistent terms. A term specifies required ones $P$ and required zeros $N$, with $`|P\cup N|\le t`$. It is live when $`P\cap Z=\varnothing`$. Its free support is $`(P\cup N)\setminus Z`$.

Given $q$ rows and an integer $b\ge0$, one can fix at most $qtb$ additional positions to zero such that each row either has no live term or has the following property. For **any** set $F$ of at most $b$ positions there is a live term whose free support misses $F$.

Indeed whenever a row still has live terms and some such $F$ hits every live free support, fix $F$ to zero. For this row every surviving term loses at least one free position, even if the hit was a negative literal. No other row gains a live term or a free position. The sum of the maximum free widths over live terms of each row, with empty maximum zero, starts at most $qt$ and decreases strictly. This proves the bound and termination. [Signed.lean](Signed.lean) proves this step for arbitrary finite families. Testing only the positive positions would not ensure that a later required one can survive a negative query on an earlier path.

## Addresses and alternatives

Use the [charged interface from the earlier interval test](https://github.com/amcnamara/research-complexity/blob/940a4ae48b9f2b70e08aaec0d2c4206ed6fa45a9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-intervals/intervals.md#one-charged-interface). A query starts empty. Charge each symbol written and at least one step for submission and reply, clearing the tape. A run of $t$ steps can ask at most $t$ questions of length at most $t$. Charge all other steps normally. The oracle itself is a recursive set with no time bound on its definition.

Reserve strings starting in zero for raw bits. Put $`s=\lceil\log_2(k+1)\rceil`$. At length $`L=2^n`$ for $n\ge s+1$ use $k$ disjoint blocks, the strings starting with zero followed by the $s$-bit code of $`i\in\{1,\ldots,k\}`$. Each has $`2^{L-s-1}`$ positions. Define $k$ distinguished strings $`x_{n,i}`$ of length $n$ by the $s$-bit code of $i$ followed by ones. The target language accepts $`x_{n,i}`$ if block $i$ has a one, and rejects all other strings. Guessing and writing an address costs $`2^{O(n+1)}`$ time, so it belongs to $`\mathrm{NE}^A`$. For $k=1$ the distinguished strings are all ones.

For summaries enumerate all nondeterministic oracle programs paired with positive exponents $`d_e`$ by indices $e\ge1$. At length $m$ use time $`t_e(m)=2^{d_e(m+1)}`$. There are $k+1$ summary addresses per pair $`(e,x)`$, $`|x|=m`$, with column $`j\in\{0,\ldots,k\}`$. Start the address with one, the $s$-bit code of $j$, $`1^e0`$ and $`1^m0x`$, then pad with zeros to length

```math
\lambda(e,m)=2^{a_e(m+1)},\qquad a_e=2d_e+2^e+2s+8 .
```

The headers fit, parse uniquely and separate the two address types. All unspecified bits are zero. Each simulated path asks only strings of length at most $`\sqrt{\lambda(e,m)}\lt\lambda(e,m)`$. The intended promise is that at every summary length **one common column** is correct for every address at that length. The other columns are visible as ordinary bits, even to the machines being summarized. Given that promise, for any fixed $e$ the advice is the correct column at length $`\lambda(e,m)`$. Even generating that address with binary counters and copying the input costs only $`2^{O_e(m+1)}`$. Every $`\mathrm{NE}^A`$ language has a covered pair. This proves the upper bound once we construct the oracle.

## One diagonal stage

Enumerate deterministic oracle programs with a positive clock exponent $d$ and a choice of advice among $k$ values, testing **each program and exponent against all values** at its stage. Use a bit output, replacing missing or invalid outputs by zero. The clock for testing a program at length $n$ is $`2^{d(n+1)}`$. Select $n$ so large that $L$ exceeds all previous commitments and satisfies the space inequality below. Fix $R\ge1$ least with $`2^R\ge2d`$. Then

```math
2^{d(n+1)}\le T=L^{2^R},\quad
Q=T^2,\quad f=k^2 T .
```

There are at most $Q$ summary **pairs** $`(e,x)`$ at lengths through $T$. In fact $`e\le\log_2 T`$ and $`m+1\le\log_2 T`$ suffice as individual bounds, and there are fewer than $T$ such $x$ per index. Fill new raw positions through $T$ by zero except the active blocks at $L$. For new summaries through $L$ put the actual answer in all columns by increasing length. They cannot depend on the active blocks.

We will arrange **the same summary bits** in $k+1$ possible extensions. Alternative zero has all blocks empty. Alternative $i\ge1$ has block $i$ nonempty and all others empty. Only column $i$ needs to report correct answers in alternative $i$, also for $i=0$. A simulated program may read any column. These readings must refer to the common bits, even if a different column would describe the true answer.

Process the remaining addresses by levels $`r=1,\ldots,R`$ in increasing order, with

```math
L^{2^{r-1}}\lt\lambda(e,m)\le L^{2^r}.
```

Every summary query of a path at this level is to an already assigned address. At the current level compute column zero with all active blocks empty. For each $i\ge1$, vary only the raw bits of block $i$. For each pair form its finite row of all possible accepting paths using the **already fixed lower columns** and all possible replies inside that one block. Keep consistent paths only, recording every positive and negative probe there. Adaptivity causes no problem. Each term describes exactly the tests needed to reproduce that path and has width at most $T$. If there is no accepting path the row is empty.

Choose budgets backwards, before assigning the levels, by

```math
b_r=f+1+QT+\sum_{u=r+1}^R(QT b_u+QT),
\qquad
2^{L-s-1}\gt f+1+\sum_{r=1}^R QT b_r .
\qquad (2)
```

The right side of the inequality is polynomial in $L$ for fixed $d,k$, so an effective search for $n$ succeeds. Apply the finite lemma at this level separately to each alternative $i\ge1$, carrying its previous zero set forward, with budget $`b_r`$. It adds at most $`QT b_r`$ zeros per alternative. Assign column $i$ the bit one for rows with live terms at the end of this level and zero for the others. This completes the common summary assignment through $T$. A live term is still only a promise. We next realize all the promises at once.

## Keeping the same deterministic transcript

Run the clocked deterministic program on the $k$ distinguished inputs for each of the $k$ advice values, with the assigned summaries and all active blocks zero. Mark the queried active positions. There are at most $f$ of them in total. In each nonempty alternative separately, keep these positions zero and require one fresh bit of its block to be one, avoiding the zeros set at all levels and the marked positions. Inequality (2) guarantees a position.

Choose a term for every promised one of this alternative, now in **decreasing** order of level. Within a level use any order. For a row at level $r$ avoid on its free support, as measured at the end of that level,

* all marked positions and the fresh one,
* zeros added at strictly later levels,
* all positions of terms already chosen at this or later levels.

The count is at most $`b_r`$ by (2), including $QT$ positions for the current level. The finite lemma supplies a live term. Positions already fixed at that level are zero and a live term can only require zero there. Thus no choices conflict. Set all remaining unspecified active bits to zero. A promised zero had no live term when assigned and cannot recover one after further restrictions. Induction up the levels now verifies every answer of column $i$. Its lower-column probes see exactly the same fixed bits used in forming its terms. This also verifies column zero in the empty alternative by its direct definition.

In every alternative the deterministic transcripts are unchanged. By induction on the steps the queried raw bits stayed zero and all other replies stayed fixed. Yet the correct vector on the $k$ distinguished inputs is either all zeros or one of the $k$ unit vectors. There are at most $k$ deterministic vectors, one per advice value. Permanently choose an omitted alternative and commit all bits through $T$. Its column is correct throughout the new levels. No later stage changes a tested computation or a promised answer, since even writing a longer address exceeds the clock.

All searches, rows, tests for hitting sets and choices can use finite enumeration with fixed tie breaking. The caps tend to infinity, so computing through the first cap covering a specified address decides that bit recursively. Every deterministic program with any allowed exponent loses for all $k$ choices at its stage. This establishes the claim.

## Precisely what fails to transfer

For the relative comparison one may take any universal clocked oracle test with explicit programs and a unary exponent as in the [length reduction](density.md). Charging oracle tapes and simulating a bounded computation with polynomial overhead in its clock still gives a complete $`\mathrm{NE}^A`$ language with linear output lengths. In the **numerical** predicate obtained by putting its bits at the same $S(j)$, the padding and cycling arguments give a uniform polynomial unary batch with an exact table at least once per $k+1$ exponents in aligned blocks. A polynomial unary decider with the same oracle would imply $`\mathrm E^A=\mathrm{NE}^A`$ by generating the unary size, contradicting the stage argument. This direction uses no paired-error decoder. In particular for $k=1$ exact batches of lower density at least half can coexist with failure of relative uniform decision.

The hierarchy claim here is about the number of advice choices. No relative graph compiler, relative lower bound for other accuracy levels, or unrelativized separation is asserted. A proof exploiting additional properties of the ordinary fixed sentence or a nonrelativizing advice elimination remains possible.
