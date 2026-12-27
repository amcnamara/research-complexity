# Three fixed tests for a forward producer

Use the [ordinary producer rules](../logic-proof-cubic/compiler.md#precise-costs) at `0680d819f24d71937e4f461a48c2f61a5ae88648`. With $`L(m)=\lceil\log_2(m+2)\rceil`$ keep the binary length track, $`a(m+2)^h`$ steps, $`kL(m)^2`$ visited cells per work tape and the same squared name retreat, append-only output and flat negated CNF syntax. Count the origins, markers, last-step halt and final moves. Discard every partial result on violation, timeout or malformed output to $`\tau=\neg((X_0)\land(\neg X_0))`$. The empty proof gives $`\tau`$. The common branch $0x$ uses the fixed padded truth-table system. Only $1x$ with custom word $x$ is at issue.

Let $F$ be the single forward proof head with stays. For a fixed polynomial-time predicate $D$ on custom words, write $F[D]$ for an explicit **comparison class**. It returns the forward producer's filtered answer if $D$ holds and returns $`\tau`$ otherwise. This extra test is external. Including it in the original host without paying for it would change the problem.

As before $S$ requires one deterministic inspector through a unary length bound including zero, polynomial per fixed description, on all candidates. $P$ requires one unrestricted total polynomial-time surjection onto TAUT and a polynomial-time exact proof writer for every sound candidate, with no selector of writers. Put $Q$ for two forward heads with gap $`L(m)^3`$, $C$ for $`bL(m)`$ crossings per cut and $R$ for arbitrary rereads by one head.

**Claim.** Each row of the following table admits polynomial-time exact proof maps **in both directions**, with effective transformations of descriptions preserving global soundness. The finite inspections are equivalent too.

| Fixed test on a forward producer | Equivalent class | Ordinary finite test |
|---|---|---|
| $`D_{\mathrm{short}}`$, adjacent rows with $`\max(1,\lfloor L(t)^3/8\rfloor)`$ bits per row | $Q$ | $`H_3`$ |
| $`D_{\mathrm{walk}}`$, one logarithmically crossing walk reading immutable symbols | $C$ | $`H_3`$ |
| $`D_{\mathrm{square}}`$, adjacent rows with $t$ bits per row | $R$ | $`H_\infty`$ |

The bitwise equalities in the first and last rows are just a **matching** of positions, with wiring determined by length. The middle row checks an input-dependent schedule. The open implication $`P(Q)\Rightarrow P(C)`$ is equivalently the implication from the first to the second test **for the same forward machine model**. Equality of the two finite tests is insufficient to infer that implication. The [ordinary finite tests](../logic-proof-cubic/translation.md#finite-tests) and [rereading result](../logic-proof-rereads/rereads.md#arbitrary-rereads-recover-full-finite-soundness) use a single deterministic inspector for blank first acceptance through unary time, bounding cells per tape at actual time $u$ by $`cL(u)^3`$ for $`H_3`$ and imposing no space test for $`H_\infty`$.

## Two tests using disjoint pairs of bits

For $`t\ge1`$ put $`w=w(t)`$ equal to the indicated row width. Require length $`N=2tw`$ and read $t$ successive blocks of $w$ bit pairs each. Pair $j$ in block $i$ has old and new bits $`U_{i,j},V_{i,j}`$, starting at zero. Require just

```math
 V_{i,j}=U_{i+1,j}\qquad(0\le i\lt t-1,\quad 0\le j\lt w).
```

These lengths increase strictly. Invert by trying parameters with arithmetic saturated beyond the supplied length. The test itself needs only positional comparisons, implementable in polynomial time and logarithmic work on a two-way input.

**Forward producer with the test to the indicated class.** In the short case run the forward producer with the trailer. Start the leader $2w$ positions ahead at corresponding old bits of the next block. While scanning a pair remember the leader's old bit for the comparison with the trailer's new bit. Advance together and clip at the end. The gap satisfies $`2w\le L(N)^3`$ including setup, end and the case $t=1$. At the initial marker the trailer can simulate any initial stays, preparing the offset on its first advance. Complete the scan and check the whole guard even if the simulated producer stopped earlier. In the square case an $R$ reader can simply check the guard first and return. Simulate the original host at its original length and constants. If a late failure follows external output, wait silently and stationary until timeout to discard it. Choose the outer clock so successful runs never time out. This realizes the function on identical proofs. In particular, the short case obeys the gap intrinsically.

**Back to a guarded forward producer.** Given a $Q$ candidate, simulate the raw machine and its host at the original custom length $m$. Supply data bits nondeterministically on first advance of the farther head into fresh data, maintaining an interval from the lesser head through the greater. A stay or a second head seeing an old bit uses the retained bit. Compute both moves from the old registers, enforce the gap through the terminal move and retain overlapping positions. Discard cells to the left of both heads. Fill unused input positions arbitrarily to obtain a single word. This gives a polynomial-time emitter with $`O(L(m)^3)`$ visited cells per tape. Every successful path prints a genuine legal original output. If validation fails, the path fails even if it printed a prefix.

For $R$ use the same construction with polynomial work by choosing the whole original word on an internal tape and simulating the original machine. More generally this square case can run the deterministic polynomial-time computation of **any** filtered function with polynomial bit length, polynomial indices and $`O(L(m)^2)`$ name retreat, after choosing its input. This includes failures that actually compute the final fallback.

Use $`t=(m+2)^D`$ with a fixed sufficiently large exponent in either case. Encode the emitter's history by adjacent pairs of rows as above. Take the exponent large enough for its time bound and for a fixed-width code of each configuration including state, tape symbols and head marks. In the short case $`L(t)\ge D\log_2(m+2)`$, so even the constant factor fits. In the square case choose the simulated time bound first and then leave enough space in $t$ bits for all its visited prefixes. Pad by stationary successful steps without changing any track. Require canonical spare bits. Include the choice and output annotation of a step in the old row, letting the next choice be checked at its own step. Use a fixed final annotation.

The forward producer checks each pair in one pass. Check initial state and tapes, including the parameter. For each tape collect old and new head positions, scanned symbol, proposed write and all boundary conditions. Compare all unscanned cells directly. Verify one common transition for every tape, including any output bit printed after that check. Verify successful termination, syntax, costs, padding and the last move. The row constants and counters fit logarithmic work in $N$. The simulated host may itself be part of the recorded computation. Require the original name and output limits and choose larger outer constants covering the printing and the comparison loops. A late failure uses stationary discard. Adjacent occurrences of one row agree by the fixed test. Thus every nonfallback output comes from an original word of length $m$.

On supplied $x$ write the actual history, choosing its bits whenever needed. If the original assigned the fallback one may send the empty proof. Otherwise this writes a successful proof of precisely $`2tw(t)`$ custom bits in polynomial time, including every repeated bit. There is no witness search.

## A fixed test for arbitrary patterns of logarithmically many crossings

For $`t\ge1`$ take length $`N=4t`$. Require a header $`1^g0^{t-g}`$ of length $t$, with $`1\le g\le L(N)`$. The other $3t$ bits are $t$ records containing a single bit and a two-bit code for left, stay or right, with the fourth code invalid. Start at cell zero. At step $i$, $`1\le i\le t`$, read the recorded bit at the current position and move as recorded. Require positions in $`[0,t]`$, equal bits on all visits to a cell and at most $g$ crossings of each cut in total, including the very last move. This is $`D_{\mathrm{walk}}`$. All three tests reject untyped lengths. The walk test is polynomial-time even by repeated rescanning to check each cell and cut separately.

### From crossings to the test

For a given $C$ description use $`t=(m+2)^D`$ large enough for the original clock, both markers, and $`g=bL(m)\le \min(t,L(4t))`$. Check this type and header in the forward producer. Use one record per original step. Recompute the deterministic instruction from the old configuration and supplied bit. For the two original marker positions require a fixed dummy bit and use the true marker in the simulation. Require the **actual** proof displacement, including any boundary clipping and the terminal step. Allow no moves outside those original positions. After halt require only stays through the end with the same cell value. If halted initially these are all stays. Apply every other original host condition at $m$. A violation discards to $`\tau`$.

The test supplies exactly the missing common input bit on each visit and charges the original cut limit. Any unused data cells may be filled by zeros. Thus a legal custom output comes from a single word of length $m$. Conversely a supplied successful run gives the transcript and the writer can fill all remaining stays. The bits can be produced without any refuting assignment. Failed original proofs can be mapped to the empty proof as before.

### From the walk test to crossings

Now let the forward machine be arbitrary. It may choose to stop before reading even the header. The following simulation checks the **whole** transcript regardless. At a new strictly increasing polynomial length $M(t)$ put a header encoding $g$ in the old unary form and a terminal cell in fixed binary, then a block for every cell from zero through $t$. Every block has a single data bit and two padded chronological lists for its incident cuts. Reserve $L(4t)$ slots in each list, each with a presence bit, direction and $L(4t)$ bits for time. Use $L(4t)$ bits for the terminal cell too. Thus one possible length is

```math
 M(t)=t+L(4t)+(t+1)\big(1+2L(4t)(2+L(4t))\big).
```

First make one complete forward validation and return. Require canonical padding, at most $g$ real slots, strictly increasing times in $`[1,t]`$, empty exterior lists and agreement of duplicates across each cut. Using just adjacent lists merge the incident events of each cell by post-move time, forbidding ties. Relative to that cell a direction labels an arrival or a departure. Add an initial arrival at time zero at cell zero and a terminal departure at time $t+1$ at the specified last cell. Require alternating arrival and departure pairs, allowing an empty list.

Each crossing then departs one cell and arrives at the adjacent cell at the same time. Each visit has a unique successor except at the terminal and a unique earlier predecessor except at the start. Following predecessors strictly reduces the time, so there is no detached component. This is the [pinned chronological argument](../logic-proof-rereads/rereads.md#a-local-test-with-one-consistent-proof) at `0586ba6aa2219ad8ef1d533ebe930dd4ecc35860`. Between the arrival at $a$ and departure at $b$, generate the records for steps $`a+1,\ldots,\min(b,t)`$ with this cell's common bit. All are stays except the departing step at $`b\le t`$. An arrival at $t$ thus needs no extra record. The resulting unique transcript passes the fixed test.

Replay that transcript to the forward machine by visiting blocks in walk order, keeping the two current lists in work and retaining the current simulated input bit through every pause. Read the next neighboring block on each nonstationary move. Reconstruct the old binary length and markers. Charge the original work, printing, time, name and final-step bounds. Validate the original filtered output as before. The block contents cost $`O(L(4t)^2)`$ cells including times, and there are polynomially many physical steps. All source names still fit at length $M(t)$.

Each block is visited at most $2g+1$ times in replay, since each real entry uses one of two incident edges. For example, start each visit at its left end, scan to its right end and, on a move left, return to the left end and go through the preceding block to its left end. An internal cut of a block pays at most three traversals per visit including positioning. Interblock cuts pay just the recorded crossings during replay. The header and preliminary traversal and return cost a constant. A coefficient such as 16 at $`L(M(t))\ge L(4t)`$ for all large $t$ suffices. Cover any small lengths by a fixed larger coefficient. A malformed certificate never enters replay. The bound holds even on rejection and stationary discard. Given a tested original proof, compute these lists and bits by tracing it and use zero for unobserved bits. Untested or failed inputs yielding the fallback can go to the empty proof.

## Quantifiers

All maps copy the empty and common branches. A custom proof mapped to the empty proof need not acquire a fictitious new custom length. Bad outputs are distinct from $`\tau`$ and can arise only on legal custom proofs. For every indicated length map, a bad original custom proof has a bad image of the specified length and every bad image has an original at the inverse length. Other lengths are harmless. In the identity simulations the same lengths apply. Thus through-bound inspection transfers by the displayed effective lengths, including the case of an empty custom word and lengths rejected by a guard. The mere existence of a polynomial translator without this length accounting would not suffice for that conclusion.

The soundness and writer statements, on the other hand, give the equalities of $P$ by composition on the **supplied** proof. They do not require a guard-membership oracle or a selector of translators. All intermediate evidence is written within a polynomial per fixed description.
