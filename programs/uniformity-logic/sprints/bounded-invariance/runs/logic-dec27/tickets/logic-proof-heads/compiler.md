# Two forward heads and one verified output

**PROOF · candidate result for the [proof obligation](../../../../../../OBLIGATIONS.md).** With two named one-way heads, the squared-logarithmic gap gives the same inspection and common-target criteria as a fixed crossing bound. Every fixed positive reciprocal power in the question gives the same criteria as arbitrary rereading. The second assertion includes an **output-preserving compiler**. A polynomial-time proof map supplies one history. A verifier checks the entire history before emitting its first bit, even for a source that normally emits most of a formula before failing.

## Scope and answers

Use the [pinned definitions](../logic-proof-rereads/rereads.md) at `0586ba6aa2219ad8ef1d533ebe930dd4ecc35860`. A candidate returns the fixed tautology $`\tau=\neg((X_0)\land(\neg X_0))`$ on the empty proof and $G(x)$ on $0x$, for the common padded truth-table surjection onto TAUT. On $1x$ the deterministic producer has the binary length $`m=|x|`$ on a separate read-only track. Define

```math
 L(m)=\lceil\log_2(m+2)\rceil,\qquad q=a(m+2)^h,\qquad w=kL(m)^2,
```

with positive integers $a,h,k$ in the description. Allow $q$ steps including a last-step halt, $w$ visited cells per work tape including the origin and a write-only append output with at most one bit per step. Use the fixed flat negated CNF encoding with nonempty list of nonempty clauses. At every occurrence a canonical binary variable number $j$ must satisfy $`0\le j\lt q`$ and $`H\lt j+w`$ for the running maximum name $H$. An invalid description, timeout, fault, malformed result or budget violation discards **all** custom output and gives $`\tau`$. Only globally sound candidates are competitors.

The two heads start together on the left marker at zero. Positions $`1,\ldots,m`$ carry the same immutable word for both heads. Position $m+1$ is the right marker. Independently stay or move right by one, simultaneously, clipped there. The gap is the absolute distance at **every** configuration including the terminal one. No sensing is needed. Counters updated from instructions and the length track suffice. Use $B$ for gap at most $`L(m)^2`$ and $`D_d`$ for gap at most $`\lfloor m^{1/d}\rfloor`$ with fixed integer $`d\ge2`$. Write $R$ for the pinned single two-way head with arbitrary rereads, $`C_b`$ for at most $b$ crossings per cut in both directions combined, and $U$ for the pinned length-only subclass.

- $S(C)$ means one deterministic procedure decides, on **every** description, whether all custom proofs at lengths $`0\le m\le n`$ give tautologies. Time is polynomial in unary $n$ plus one per fixed description.
- $P(C)$ means one unrestricted total polynomial-time surjection $V$ onto TAUT has, for each **sound** $F$ in $C$, a deterministic polynomial-time map $T_F$ with $`V(T_F(z))=F(z)`$ as strings for **every** full proof $z$. The map must write the proof. No selector or common degree is supplied.
- $`H_2`$ asks for one deterministic polynomial-per-description inspector for existence of a first accepting stop at actual time $`t\le n`$ on blank one-sided nondeterministic multitape machines, with at most $`cL(t)^2`$ visited cells per tape including origins. The positive coefficient $c$ is fixed with the machine. $`H_\infty`$ drops the space test. The bound is unary.

| Proof access | Finite soundness | Common unrestricted target |
|---|---|---|
| One forward scan, fixed crossings $`C_b`$ for $b\ge1$, or two heads in $B$ | $`H_2`$ | $`H_2`$ |
| Two heads in $`D_d`$, each fixed $`d\ge2`$, or $R$ | $`H_\infty`$ | $P(R)$, equivalently p-optimal proofs for the padded language $Z$ below |

All entries mean equivalence of existence assertions. Both two-head rows remain true if the compiler must meet the specified gap on **all inputs**, including malformed ones. This table concerns a common unrestricted target. It does not assert polynomial translation **into** a member of a restricted row.

## Enforcing the cap and simulating a supplied proof

The following simulation details apply to arbitrary descriptions. Keep the original time, work tape extents and head positions. Enforce the original syntax and subscript bounds with a streaming parser and maximum-name register even if the simulating machine has a larger clock and larger constants. This uses $`O(L(m)^2)`$ work cells per tape per fixed source. Compute power comparisons by integer arithmetic, testing $`g^d\le m`$ for gap $g$, with $`O_d(L(m))`$ bits. Compute the proposed clipped positions **before** moving, including when the instruction would halt. Refuse a violating move. Thus the checked two-head function can also be implemented with an intrinsic gap on every input.

For a one-pass simulation that may have already streamed a prefix, a refusal needs a precise convention. Enter a stationary silent nonhalting state on an error. The outer clock then returns exactly $`\tau`$ by the pinned discard rule, without moving either head. Choose the outer polynomial and work coefficients effectively to cover all successful simulations, their original names and all checks. Incorrect sources can never obtain extra time by using the new clock. The gap is respected even in the silent state. This device uses the permitted **timeout** semantics. The main history compiler below uses neither an intentional timeout nor a malformed output.

For $B$, one forward physical head suffices. Store the symbols in the interval from the smaller to the larger virtual position inclusive, with static markers. Once a position is strictly behind both heads it cannot be revisited. When the maximum advances, bring the physical head forward and insert the new symbol. Check both current reads from the same buffer, update the two **named** positions and trim the left end. This works through coincident heads, pauses, changes of leader and clipping. There are at most $`L(m)^2+1`$ live symbols, with at most one more while updating. Even serial shifts are polynomial per description. Together with refusal on violations this reproduces the exact function on the original proof. Conversely two synchronous heads simulate one forward head with zero gap.

For either gap an $R$ machine can visit the two saved addresses in turn on the original word, store the two symbols, and then simulate the joint instruction. This costs at most a linear scan per virtual access plus bounded bookkeeping. It can run once without external output, checking everything, and replay to emit only after success. Hence both two-head classes embed in $R$ by the **identity proof map**.

## Squared-logarithmic gap

The one-pass simulation above places $B$ inside $`C_1`$ as functions. The length-only reflection producers in [the squared-space argument](../logic-proof-space/proof.md) at `7be3c90d3bfa98fcb51e232a3c2546e0284ea21c` keep both heads stationary. Together with the pinned fixed-crossing result this gives

```math
 S(B)\ \Longleftrightarrow\ H_2\ \Longleftrightarrow\ P(B).
```

Here are the quantifier checks behind the comparison.

1. To find an error, a blank machine guesses each newly exposed symbol once, as in the physical buffer above. Fill the unseen suffix arbitrarily. Maintain a **separate** buffer of assignment bits for $`0\le j\le H`$ with $`H\lt j+w`$, preserving overlap on increases. A forgotten name cannot legally recur. Parse the actual output as written. Require successful completion and a true inner CNF. Thus the guessed word and one falsifying assignment coexist. This test takes squared-logarithmic visited space and an effective polynomial time bound per description. The [increasing clock](../logic-proof-space/windows.md#exact-synchronization-with-a-unary-query) guesses length $m$ by increments, then pads the test to an actual accepting time $`F(m)\ge m`$ strictly increasing in $m$, including zero. Complement inspection through $`F(n)`$. The coefficient for $`L(F(m))^2`$ absorbs the work and timers.
2. A finite guard gives a common target by simulating the **whole** guarded computation on a description and proof with unary fuel, releasing the exact output only on completion and otherwise $`\tau`$. Test through the submitted custom length even on unsound descriptions. Each sound competitor's translator measures the actual computation, writes the frame and its fuel, and needs no degree. A constant custom tautology with the complete branch ensures surjectivity.
3. For necessity the pinned stationary producer at length $t$ prints the negation of the exact-time computation CNF. Each pair of adjacent rows uses $`O_{M,c}(L(t)^2)`$ slots with one joint transition, all writes and all boundary moves checked at the cap for time $t$. It is false exactly for an eligible time. Finite inspection therefore decides $`H_2`$. Under the translation hypothesis race a search for the least eligible time against a dovetailing search for programs translating the canonical proofs $`10^t`$ at every $`t\le n`$. Certify a time absent only by comparing the complete target output with the printed formula. If an eligible time exists the first search terminates in a fixed constant per description and one compares that time with $n$. Otherwise the stationary producer is sound and one translator supplies a polynomial stopping stage for all these lengths. This uses actual translation time.

The procedure for a supplied proof in the preceding section is deterministic. The guesses of the first item belong only to the finite error test.

## An exact proof map at every fixed power

Fix any $R$ candidate $A$, sound or unsound, and $`d\ge2`$. We construct one $`D_d`$ candidate $E$, a strictly increasing polynomially bounded length $M$ and a polynomial-time code $J$ such that

```math
 \begin{aligned}
 |J(x)|&=M(|x|),& E(1J(x))&=A(1x),\\[0pt]
 y\notin\mathrm{im}(J)&\ \Longrightarrow\ E(1y)=\tau.&&
 \end{aligned}
```

The map on empty and common-branch proofs is the identity. The equality includes a malformed custom proof for $A$, a rejected output, an invalid machine description and a timeout after a partial print. The last implication is stronger than preserving soundness alone. Every proper truncation of a code is outside the image.

### Form the history of the filtered function

Use a deterministic ordinary machine $K$ computing $`x\mapsto A(1x)`$, **including host checks**. First buffer the source output internally and check the original clock, visited extents, syntax and name bounds. Then write the resulting string, including a literal copy of $`\tau`$ on failure, on a distinguished initially blank tape in order, one bit per cell. Use a separate blank symbol. Do not later change this prefix. This machine has no truth predicate. The simulation can be implemented with an effective polynomial clock since the source clock is given and all filtering is deterministic polynomial work. This is a machine **being encoded**, with ordinary polynomial storage allowed.

For $`n=|x|`$, choose a strictly increasing $`T=T(n)=a_0(n+2)^{h_0}\ge n+2`$ bounding that entire computation. Pad a finished state by identity transitions to exactly $T$ steps. These identity steps belong to the history of the total function, with no change to any source time test. Use one-sided unit-move tapes, starting all heads at zero. The initial input tape has the left marker, $n$ data bits, the right marker and blanks. All other initialization is specified. Positions zero through $T$ suffice including the last moves.

A row contains one fixed-width state block followed by $T+1$ equal-width cell blocks. Each cell gives the symbols and head flags for every tape. Use canonical binary blocks of width $b$ depending on $K$. Set

```math
 W=b(T+2),\qquad M(n)=W^d,\qquad P=M(n)-(T+1)W.
```

Here $`W\ge T+2`$ and $`d\ge2`$, so $`P\ge W\ge n+1`$. Define $J(x)$ as $`1^n0^{P-n}`$ followed by the $T+1$ actual rows in order, beginning with the initial row. In particular the first zero is at position $n+1$. The coding algorithm runs $K$, writes the prefix and serializes the configurations, costing polynomial time in $n+1$ per fixed description and $d$, **including** the $`W^d`$ output bits. No advice or accepting branch is needed.

### Verify before releasing any bit

On arbitrary length $m$ first use only the binary length track to solve $`m=M(n)`$. For instance try $`0\le n\le m`$ with products saturated at $m+1$. Reject if there is no match. Strict increase gives uniqueness. Integers for the actual layout fit $`O(L(m))`$ bits. On failure before or during verification, print exactly $`\tau`$ with stationary heads and halt.

1. Advance both heads together over the left marker and the prescribed $P$ bits. Check all prefix bits, including the first zero. Now the trailer waits. The leader checks and consumes exactly one row. Validate the specified initialization with arbitrary bits in precisely the $n$ data cells. They define **one** $x$, already part of the immutable input.
2. With the trailer on the first bit of row $i$ and the leader on the first bit of row $i+1$, compare exactly $W$ bit pairs, moving simultaneously and pausing as needed. Require legal blocks, one head per tape per row, and a genuine successor. In detail record both states, old scanned symbols and old and new head positions. At a cell with an old head record the new symbol there. Check equality of old and new symbols on every other cell of that tape as it passes. At row end apply the single joint deterministic transition to the collected old data, check all recorded writes, next positions and next state, and enforce boundary rules. Include unchanged halted rows. No whole row is stored. The pair of heads is now ready for the next pair. In particular any shared row used again by the trailer is exactly the one seen by the leader.
3. After the $T$ comparisons require the leader at the right marker and the final state finished. The trailer is at the start of row $T$. Every block of that row **has already been checked**. Leave the leader fixed and advance the trailer over this last row, printing the nonblank prefix of its distinguished output track, one bit per output step. There is no pending suffix condition.

The initial row and deterministic updates force exactly the canonical history of the chosen $x$. Conversely that history passes all tests. On a last-cell corruption the comparison can fail after reading the last pair but before release. Even a long printed prefix of the simulated source exists only on its encoded tapes. On a proper truncation, either the length has no layout or its decoded index is smaller, say $n'\lt n$. Its required zero at $n'+1$ encounters a one. Thus a short input never borrows length from a missing suffix.

The prefix check has zero gap. During initial validation the gap increases from zero to $W$. During paired comparison, after $j$ bits of pair $i$, the consumed data counts are

```math
 P+iW+j,\qquad P+(i+1)W+j,\qquad 0\le j\le W.
```

Their difference is exactly $W$ and the larger is at most $m$. Offset $m$ means the head is on the right marker. The final drain only decreases the gap. Pauses, failures and halting moves stay within $`W^d=m`$ in the sense $`g^d\le m`$. When no layout exists both heads stay together, even at $m=0$. These are intrinsic guarantees on **every input**.

All loop counts, tape positions and block indices use $`O_{A,d}(L(m))`$ visited work cells per tape by reusing prefixes. There are only $T+1$ rows, the input has $m$ bits, and bounded scans, arithmetic and emission have effective polynomial time. Increase the new clock to cover the entire procedure and all source name bounds. Since $`m=M(n)\ge n`$, every allowed retreat for the returned output fits with an effective coefficient, and $`\tau`$ needs only name zero. Thus the outer host has no occasion to repair this compiler's output on any string.

### Consequences

A source bad at length $n$ yields a bad custom proof at $M(n)$, and every bad target proof has this form. Hence $`S(D_d)`$ gives $S(R)$ by one unary query through $M(n)$, including $n=0$. The identity simulation in the other direction gives the converse. By the [pinned unrestricted-history reduction](../logic-proof-rereads/rereads.md#arbitrary-rereads-recover-full-finite-soundness), $`S(R)\iff H_\infty`$. One may alternatively use the [reviewed power clock](../logic-check-power/review.md) for just this lower bound. On its accepting words print $`\rho=\neg((X_0))`$, and otherwise $`\tau`$. The verifier moves within the intrinsic cap and a counter through the number of configurations suffices, since a deterministic repeat cannot first accept later. The reviewed strictly increasing length map transfers the unary cutoff including time zero. This alternative alone yields only two outputs.

If $A$ is globally sound, so is $E$. A common target translating $E$ can first be given $`1J(x)`$ instead of $1x$ by composition of the two polynomial-time proof maps. This preserves $A$ on **all** proof strings. Conversely the identity simulation in $R$ preserves soundness and all strings. Hence

```math
 H_\infty\ \Longrightarrow\ P(D_d)\ \Longleftrightarrow\ P(R)\ \Longrightarrow\ H_2.
```

In the [pinned ordinary characterization](../logic-proof-rereads/rereads.md#a-single-padded-language-suffices), $Z$ consists of $`1^N0F`$ for $`N\ge1`$ and well-formed tautological negated flat CNFs $F$ with bit length at most $N$, names below $N$ and retreat strictly less than $`L(N)^2`$. The same $P(R)$ is equivalent to p-optimality for $Z$ and to p-optimality for every nonempty language whose complement has a simultaneous nondeterministic polynomial-time, squared-logarithmic-work verifier on a two-way read-only input. No conclusion about either missing ordinary converse follows from the two-output construction. Its sound members all agree on every proof, so the identity already translates all of them.

## Verification boundary

[Rows.lean](Rows.lean) checks that a deterministic chain checked one pair at a time releases exactly the final output on the canonical tail and the fallback on every other tail of that length. It also checks the length, header, final position and gap calculations. Pinned Lean 4.19.0 reports no axioms for `rampOrDrain`, `propext` for `release` and `monotonePower`, and `propext` and `Quot.sound` for `headerFits`, `lastPosition` and `pairPosition`. The syntax, scan implementation, machine compilation, complexity estimates and reductions above are hand arguments.

The [classical adjacent-configuration verification](https://arxiv.org/pdf/0906.3051#page=5) and the [reviewed two-head comparison](../logic-check-heads/review.md) motivate the row check. Here the known length permits a fixed width and left padding. A verified output tape in the final row supplies the exact translation step beyond checking existence of a history.
