# Logarithmically many proof crossings

**PROOF · candidate theorem for the [proof obligation](../../../../../../OBLIGATIONS.md).** Let $C$ be the class below. For ordinary machines the implications are

```math
 H_3\ \Longleftrightarrow\ S(C)\ \Longrightarrow\ P(C)\ \Longrightarrow\ H_2.
```

The first equivalence counts **every** crossing, including returns. It holds for the lower reduction even with crossing multiplier one and two possible custom outputs. Neither converse involving $P(C)$ is established for ordinary machines. With shared charged oracle access, the exact finite test has a cubic work cap and a **squared** query cap. The [three oracle constructions](oracles.md) separate all three one-way implications in reverse. See the [verification record](record.md) for scope and review tests.

## Conventions

Use the [repeated scan definitions](../logic-proof-rereads/rereads.md) at `0586ba6aa2219ad8ef1d533ebe930dd4ecc35860`. On the empty proof output $`\tau`$, on $0x$ output $G(x)$ for the fixed padded truth-table polynomial-time surjection onto TAUT. On $1x$ the deterministic producer has binary length $`m=|x|`$ on a separate read-only track, and one head on the read-only marked string $x$. For positive integers $a,h,k,b$ fixed in the description $d$ put

```math
 L(m)=\lceil\log_2(m+2)\rceil,\quad q=a(m+2)^h,\quad w=kL(m)^2.
```

Keep the original $q$ steps, $w$ visited cells per work tape, and write-only append output of at most one bit per step. Require a negated flat CNF with nonempty list of nonempty clauses in the [fixed encoding](../logic-proof-space/windows.md), canonical variable numbers $`0\le j\lt q`$ with running maximum $H$ satisfying $`H\lt j+w`$ at each occurrence in printed order. At each cut between adjacent proof positions, including cuts at the markers, allow at most $`bL(m)`$ crossings **in total**. A partial traversal spends its crossings too. This replaces the fixed crossing limit. The host discards the whole custom output on any violation, timeout, invalid description or malformed result and returns

```math
 \tau=\neg\big((X_0)\land(\neg X_0)\big).
```

A last-step halt counts. Host filtering is polynomial per description, for example by maintaining cut counts outside the producer.

- $S(C)$ asks for a single deterministic procedure deciding whether **all** custom outputs at lengths $`0\le m\le n`$ are tautologies, including on unsound descriptions. Time is polynomial in unary $n$ plus one per fixed $d$.
- $P(C)$ asks for a single total polynomial-time surjection $V$ onto TAUT. For every globally sound $`D_d`$ in $C$ some deterministic polynomial-time $`T_d`$ must satisfy $`V(T_d(z))=D_d(z)`$ as strings on every full proof $z$. No translator selector is given.
- $`H_j`$ asks for one deterministic inspector for blank nondeterministic machines $M$ and positive integer $c$, polynomial in unary $n$ plus one per fixed description. Does some branch first accept at an actual time $`t\le n`$ visiting at most $`cL(t)^j`$ cells on **each** one-sided tape, including its origin? Use the given left endpoint rule and unit head moves. No common degree is assumed in either inspection question.

For relativization use exactly the [common oracle convention](../logic-proof-rereads/barrier.md). Every participant has the same oracle $A$, one charged bit at a time on the query tape, a reply step clearing and returning to origin, and cumulative visited prefixes. A literal may use $`A(b_1,\ldots,b_r)`$ with constant bits or variables, $`r\le w`$ on the custom branch, counting **each** variable argument for the retreat check. Use the corresponding truth-table branch and $`\mathrm{TAUT}^A`$. Write $`H_{3,2}^A`$ for cubic work and squared query tape with separate positive coefficients $`c,c'`$ at actual acceptance. The shared-oracle conclusions are

```math
 H_3^A\ \Longrightarrow\ H_{3,2}^A\ \Longleftrightarrow\ S^A(C)\ \Longrightarrow\ P^A(C)\ \Longrightarrow\ H_2^A.
```

## From a crossing limit to inspection

Adapt the [cut test](../logic-proof-rereads/rereads.md#a-local-test-with-one-consistent-proof) as follows. A blank nondeterministic machine chooses $m$ and seeks a proof and a refutation of its legal output. Combine each producer step with an incremental parser. Carry the full work prefixes and heads, control, proof and length positions, budget counters and time, pending syntax including partial tokens, current clause and accumulated conjunction flags, maximum name and assignment buffer. Keep the live bits at $`0\le j\le H`$ with $`H\lt j+w`$. Preserve overlap and guess fresh bits on increases. Forgotten names cannot legally recur. Thus a consistent walk through these buffers gives one assignment, by the [window lemma](../logic-proof-space/Windows.lean). In the relative case keep partial producer and literal words separately, checking each completed call by an actual query. One such joint configuration uses $`O_d(L(m)^2)`$ bits.

1. Guess the terminal cell and halt time $`u\le q`$. For each cut guess a list in strictly increasing time, of length at most $`bL(m)`$. A record gives direction, time in $`[1,u]`$ **after** the move and the entire joint configuration then, including the arrival position. Share it exactly between the departure and arrival cells. Add an actual initial arrival at time zero and one virtual terminal departure at $u+1$ outside these lists.
2. Process cells in spatial order, with just the two incident lists. Exterior lists are empty. Choose one proof bit per data cell for **all** visits, using the specified markers elsewhere. Merge incident tokens and special events by time, forbid ties, and require alternating arrival-departure pairs or an empty sequence.
3. From each arrival simulate with that symbol through its paired departure, checking the full post-move record. Only the last step of an ordinary visit leaves the cell. On a terminal visit take only stationary proof steps through $u$, possibly none, and check the legal halt, complete syntax and true inner CNF. Allow no earlier halt and no fault. The virtual step charges no real time.

Every noninitial token has one predecessor and every nonterminal token one successor. Following predecessors strictly decreases time, so no detached tours are possible. All visits concatenate on a single proof with a single assignment, including visits running against the checking direction. See the [chronology lemma](../logic-proof-rereads/Crossings.lean). Conversely any surviving error provides the local records. In particular, resetting the buffer when the proof head turns would allow incompatible witnesses for $`(X_0)`$ and $`(\neg X_0)`$ on different passes. A run returning only halfway after reaching the right marker pays twice at the returned cuts, even if the second traversal stops on arrival.

Reuse the same prefixes for each new cell. The two lists cost

```math
 O_d((1+bL(m))L(m)^2)=O_d(L(m)^3)
```

work cells, including saved words. Only one word of length $`O_d(L(m)^2)`$ ever needs to be copied to the physical query tape at a time. There are $m+2$ cells, at most $`2bL(m)+2`$ incident events per cell and at most $q$ simulated steps per visit. Bounded scans of the records, elementary binary operations and copying words give a computable polynomial majorant per description even on bad guesses.

Use the [increasing clock](../logic-proof-space/windows.md#exact-synchronization-with-a-unary-query). The prefix stopping at $m$ increments on two copies starting at one takes strictly increasing time $`P_0(m)\ge m`$. It leaves $L(m)$ digits. On a spare track initialized to zero count to overflow in base $`2^e`$ in these digits using full sweeps, including the final return. Choose $e$ effectively so the number of ticks dominates the test majorant. Run the test beside the clock, freezing its answer until the final tick. For instance allow a fixed pair of steps per tick, one test step including any reply and one clock step, with idle steps as needed. Acceptance occurs only at

```math
 F_d(m)=P_0(m)+2(2L(m)+1)2^{eL(m)}.
```

This is polynomial per description, strictly increasing even on plateaus of $L$, and reproducible in unary without a witness. All visited prefixes fit effective coefficients at $`L(F_d(m))\ge L(m)`$, including origins and delimiters. Complement one inspection through $`F_d(n)`$. The relative test uses $`H_{3,2}^A`$. It also fits $`H_3^A`$ directly with the larger coefficient, proving the first relative arrow once the reverse reduction below is included.

## From inspection to a proof with few crossings

Fix $M,c$. A custom proof consists of a sequence of fixed-length codes of genuine **joint transitions**, including their scanned symbols and any nondeterministic choices. Use $r\ge1$ bits per code, including when there are no transitions. On length $m$ reject nonmultiples of $r$ to $`\tau`$. Set $`t=m/r`$, $`l=L(t)`$, $`s=cl^3`$. Accept the stream only for an eligible computation at **exactly** time $t$. Print $`\rho=\neg((X_0))`$ on success and $`\tau`$ otherwise.

Split the first $s$ positions of **every** tape into consecutive pieces of size $`2cl^2`$, truncating the last. For each piece make one forward scan, walking back between scans. In each scan start afresh with blank contents for that piece, initial state and all heads at zero.

- Check the whole state sequence and all moves from the codes. Check origin conditions, left boundary, every head position in $`[0,s)`$ including after the last move, first acceptance at $t$, and no continuation at a halt. Compute all head locations even outside the stored piece.
- When a head is in the piece, check the claimed read there and apply the specified write. Retain the piece while the head is away. Else defer that read to its own scan. Handle each tape this way on the **same** joint choice.
- With $`H_{3,2}^A`$, keep the full query process on **every** pass, enforce its own prefix cap $`c'l^2`$, and check each claimed answer by a genuine query. A clear does not refund earlier visits. Encoding a branch of a query instruction in the code includes its claimed bit. Start every scan with the query tape empty.

The code stream alone determines the head trajectories for a surviving candidate. Thus the read at each step is checked in a scan that also executed every earlier write to that cell. Induction on steps gives the full computation on every tape. The converse follows by encoding a genuine branch. Two independently chosen histories, each locally right on its own piece, need not work. For instance a common choice writing either a pair of zeros or a pair of ones cannot later support reads of zero and one from those two cells in the absence of intervening writes. The common code prevents splicing. For $t=0$ use the initial acceptance test and origins alone. The cap is computed once from $t$, even on the first step.

The length track removes the need for a preliminary pass. There are $`p=\lceil l/2\rceil`$ forward scans and $p-1$ returns. Stop at the last scan without rewinding. Traversals can start at the left marker or the first symbol as prescribed, avoiding any initial reversal. Every cut pays at most

```math
 2p-1\le l\le L(m).
```

All scans together use $`O_{M,c}(L(m)^2)`$ visited work cells per tape by resetting and reusing the same storage, with dependence on $c'$ as well in the relative case. Counts and positions take $`O_{M,c}(L(m))`$ bits. Even searching each piece serially per update costs only polynomial time. Choose the producer constants effectively to cover the loops, queries, two constant outputs and name zero. For the resulting description $d$,

```math
 \exists\, t\le n\text{ eligible}\quad\Longleftrightarrow\quad \exists\, |x|\le rn\quad D_d(1x)=\rho.
```

This proves both missing finite-test directions, since the negative answer to finite soundness through $rn$ is exactly this right side. In particular the ordinary cubic expense suffices in both directions, with the same order of quantifiers.

## Translation and the first missing step

**Sufficiency.** Given $S(C)$, apply the [timed guard](../logic-proof-space/proof.md#from-inspection-to-one-total-system). On $d,z$ a fixed computation handles malformed descriptions by fallback, uses the fixed branches as prescribed, and on $`z=1x`$ tests soundness through $`|x|`$ before releasing the actual filtered output. On failure return $`\tau`$. Let $V$ take a self-delimited frame $`(d,z,1^u)`$ and cap this **entire** computation at $u$ steps, releasing only a completed answer, else $`\tau`$. This enforces a uniform polynomial even on expensive descriptions. For fixed sound $d$, run the computation, measure its actual step count externally and print that frame. Measuring and printing are polynomial per description and the result is exact on all strings. A custom branch always returning $`\tau`$ supplies a sound competitor whose common branch makes $V$ onto. This works with the same oracle for all roles.

**Necessity at squared space.** Use the [length-only reflection](../logic-proof-space/proof.md#reflection-with-only-the-length-as-input). At length $t$ print $`R_t=\neg C_t`$ with $`C_t`$ encoding an eligible run at exactly $t$ in $`cL(t)^2`$ cells per tape. Keep the proof head stationary. Give each row a disjoint consecutive interval of $`O_{M,c}(L(t)^2)`$ names. Choose exactly one state, head position per tape, symbol per cell and joint move where required. Enforce all initial and final conditions, scanned symbols, writes, copies away from heads, boundary conditions and next positions, forbidding moves from halts. At time zero impose both endpoint tests on the same row. Print in row order with one block using only its row and the next. The retreat is less than twice the row width. The loops and output have polynomial cost.

For $`H_2^A`$ include the query word in the row using one bit per potential cell and a one-hot length. Initialize and reset empty, keep inactive bits zero, copy or append as prescribed and forbid a length or head move exceeding the visited-cell limit. For each length, guard the answer by the length and joint selector, implying the correct signed oracle literal on exactly the active prefix, in order. The empty word may also be checked directly by the producer. There are polynomially many printed argument occurrences and no new slot per occurrence. Every assignment satisfying the clauses now has the right oracle transcript. The same two-row bound and a sufficiently large $k$ cover both retreats and arities.

In either case $`R_t`$ is a tautology exactly in the absence of that run. At stage $u$ give $u$ steps to an exhaustive search by increasing time for the **least** eligible time, independent of $n$. If found, compare it to $n$. Also run the first $u$ programs for $u$ steps each on every $`10^t`$, $`0\le t\le n`$. Answer no if every $t$ has some completed output $y$ with $`V(y)=R_t`$, comparing the full string. Target soundness justifies this even on globally unsound competitors. Each stage costs a polynomial in $n+u+1$ per fixed description. If any eligible time exists, the first search gives a finite constant bound on stages. Otherwise this producer is globally sound and one translator works simultaneously at all these lengths, giving a polynomial stage bound without a selector. This proves necessity.

**Where the cubic converse fails as an argument.** In the slice construction $x$ supplies a run. The negative test in the last paragraph would have to cover every such $x$, potentially exponentially many, or produce a single formula whose refuting **assignment** supplies the unknown run. Calling a translator on one chosen proof does neither. Indeed for the subclass with just the two custom outputs $`\tau,\rho`$, every sound member always gives $`\tau`$ there, so a fixed such system and identity translation work unconditionally. This subclass still gives the full finite lower bound.

The literal two-row replacement also fails its budget. Even printing initial units in increasing order for $`cL(t)^3`$ distinct cell slots and then constraining the first slot again makes a retreat of at least $`cL(t)^3-1`$. Polynomial proof padding increases $L$ by at most a constant factor asymptotically. This example excludes this layout only. Neither observation excludes a new ordinary translation or reflection method.

## Checks and comparison

[Slices.lean](Slices.lean) proves that for a common list of writes and claimed reads, checking the projected lists on a partition is equivalent to checking the full list. Assign positions outside the cap arbitrarily to a piece since the move check excludes them. It proves the piece index and crossing inequalities too. With `import Std` and the repository Lean toolchain, `#print axioms` gives `propext` and `Quot.sound` for `sharedReads` and also `Classical.choice` for `paidReturns` and `withinPasses`. Machine encoding, the move and cap checks, oracle simulation, timing and reductions are hand arguments.

The guarded target and the use of common tautology proofs have the precedent of [Chen, Flum and Müller, pp. 5–6](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5). The specific cut simulation builds on the [pinned scan proof and its crossing-sequence sources](../logic-proof-rereads/rereads.md). The additional implication here uses one immutable transition stream, verifies its reads in pieces, and spends actual return crossings. No priority or unrestricted p-optimality claim is made.
