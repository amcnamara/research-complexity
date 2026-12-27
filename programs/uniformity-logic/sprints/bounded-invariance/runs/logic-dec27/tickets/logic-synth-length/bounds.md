# Short proofs for the two small-access classes

**SYNTH · [proof](../../../../../../OBLIGATIONS.md) · candidate.** Replace computation of a translation by a polynomial bound on proof length in the [pinned common-target problem](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/record.md). With the conventions below, **one nondeterministic absence recognizer with polynomial shortest accepting time per fixed description is necessary and sufficient**. Both directions keep the target proof system deterministic.

## Statements

Use $`L(j)=\lceil\log_2(j+2)\rceil`$. A source machine $M$ has initially blank, one-sided unit-move tapes, a joint nondeterministic transition per step and the specified left boundary convention. Heads start at the origin. Write $`E_{M,c}(t)`$ for existence of a run stopping in acceptance at exactly $t$, visiting at most $`cL(t)^2`$ cells **on each tape on that same run**, including the origin. There are no steps after a halt. The coefficient $c$ is a positive integer in the description. Define

```math
\mathsf{Abs}_2(M,c,1^n)
\ \longleftrightarrow\ \forall t\le n\ \neg E_{M,c}(t).
```

Write $`N_2`$ for the existence of a **single** nondeterministic recognizer of this predicate. For each fixed $`M,c`$ some polynomial in $`n+1`$ bounds the length of a shortest accepting computation on each true instance. On false instances no computation accepts. The recognizer has unrestricted work space. The simultaneous time and space test is on $M$. Write $`N_\infty`$ when that test drops the space bound. All size arguments are unary unless otherwise specified. We may reject ill-formed machine queries at parsing.

For the [competitor model](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/compiler.md#scope-and-answers) let $D$ be a description, also denoting its total proof function. The empty proof gives $`\tau=\neg((X_0)\land(\neg X_0))`$. The branch $0x$ gives the common [truth-table padded surjection](https://github.com/amcnamara/research-complexity/blob/79a3d2e5a899923a6b2e4859ec1953f2d94ee06e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof/sparse.md#source-and-costs) $`G(x)`$ onto TAUT, with all rows charged for the **distinct** atoms. On $1x$ write $`m=|x|`$. The deterministic producer has $m$ in binary on a separate read-only track, a write-only output of at most one bit per step, and positive description integers $`a,h,k`$. Enforce

```math
q=a(m+2)^h\ \text{steps},\qquad w=kL(m)^2\ \text{visited cells per work tape}.
```

A final-step halt counts. The custom output is an ordinary negated flat CNF with nonempty clause list and nonempty clauses. In literal order every canonical binary subscript $j$ has $`0\le j\lt q`$ and satisfies $`H\lt j+w`$ for the running maximum $H$ including this occurrence. Repeated names denote the same variable. An invalid custom code, malformed result, timeout, fault or budget violation discards **every** bit and gives $`\tau`$. In particular a printed prefix cannot be used to refute a failed run. The empty and complete branches stay fixed. Only globally sound descriptions are competitors for length simulation.

| Class | Access to the one immutable marked word $x$ |
|---|---|
| $`C_b`$ | One two-way head, at most $b$ crossings of each cut in total, both directions and marker cuts included. |
| $B$ | Two named heads starting at the left marker, each staying or moving right by one, simultaneously, clipped at the right marker. Absolute gap at most $`L(m)^2`$ in every configuration including the last. |
| $R$ | One two-way head, arbitrary rereads. |
| $`D_d`$ | Same two forward heads with gap at most $`\lfloor m^{1/d}\rfloor`$ for a fixed integer $`d\ge2`$. |

The host enforces these conditions. Write $C$ for the union of the first row with any fixed positive integer $b$ supplied per description. A fixed sweep count including the return moves gives a fixed crossing bound.

For a class $K$ define the following existence assertions.

* $`S_N(K)`$ asks for **one** nondeterministic recognizer, with the same shortest-time convention per description, of the statement that all $`D(1x)`$ for $`|x|\le n`$ are tautologies. It must work on **every** description, sound or unsound.
* $`O(K)`$ asks for **one** unrestricted deterministic polynomial-time surjection $V$ onto TAUT with

```math
\forall D\in K\text{ globally sound}\quad
\exists p_D\text{ polynomial}\quad
\forall z\in\{0,1\}^*\quad
\exists y\quad |y|\le p_D(|z|+1)\ \land\ V(y)=D(z).
```

Equality is of the exact output strings. The target need not belong to $K$. There is no algorithmic requirement on selecting $y$ or on finding $`p_D`$. All numerical bounds can be enlarged to nondecreasing polynomials with positive integer coefficients.

**Claim.** For $K$ equal to $C$, $B$, their union or any fixed $`C_b`$ with $`b\ge1`$,

```math
N_2\ \Longleftrightarrow\ S_N(K)\ \Longleftrightarrow\ O(K).
```

The lower direction already needs only the family with stationary proof heads below. The comparison applies also to a fixed positive number of complete sweeps by adding dummy traversals to that family if required.

## From absence to short proofs

### A single error search

Use the actual-time compilation from the [two windows and timer](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/windows.md), [fixed crossing](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/rereads.md#a-local-test-with-one-consistent-proof) and [small gap](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/compiler.md#squared-logarithmic-gap) arguments. The needed invariant is a **single** proof and a **single** refuting assignment on one successful branch. Here is the resource check.

1. At a chosen $m$, parse the producer output as it is generated. A refutation requires a legal completed output and a true inner CNF. Keep the assignment bits at the live addresses $`0\le j\le H`$ with $`H\lt j+w`$. Guess values only for newly exposed positions, retaining overlaps. A dropped address can never legally recur. Thus the guesses extend to one assignment. The current partial token, maxima, Boolean flags and counters use $`O_D(L(m))`$ additional cells.
2. In $B$ guess each newly visited proof position once, storing the interval between the two heads inclusively. The smaller position never decreases. There are at most $`L(m)^2+1`$ live symbols on legal configurations. Use fixed markers, check clipped simultaneous moves including the halting move, and fill any unseen suffix arbitrarily. Head identities survive changes of leader.
3. In $C$ guess at each cut at most $b$ records, with direction, time after crossing and the full resulting configuration including parsing, assignment window, length-track state and producer tapes. Share each cut list between neighbouring cells. Check cells in order using one symbol for **all** visits to that cell. Merge incident cut lists by strictly increasing time, adding the initial arrival at time zero and one virtual departure just after the guessed halt. Pair arrivals with departures, checking the intervening stationary steps and the final crossing, or the final in-place check at halt. An arrival on the halting move needs zero further steps. Require the genuine initial configuration, empty exterior lists, a legal terminal refutation and no earlier halt. Each internal record has one predecessor and one successor in the combined visits. Strict time increase excludes disjoint tours, hence the records join into one computation. Conversely a real refutation supplies these lists. Two lists take $`O_D((b+1)L(m)^2)`$ cells. In particular no independent assignment is guessed afresh at a turn.
4. The clocks and bounded loops over positions, records, steps and windows give an effective majorant $`A(m+2)^h`$ after increasing constants. All space uses reusable prefixes. A blank machine guesses $m$ by incrementing duplicate binary counters from one to $`m+1`$, then stops choosing. The total prefix time $`P(m)`$ is strictly increasing and at least $m$. On dedicated tapes in parallel with the test, count to overflow using $e$ bits in each of $`L(m)`$ digits. Choose $e$ with $`2^{eL(m)}\gt A(m+2)^h`$ for all $m$. A full sweep and return costs $`2L(m)+1`$ with the [pinned convention](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/windows.md#exact-synchronization-with-a-unary-query). Freeze a finished answer until the final tick. The only possible acceptance time for this choice is

```math
F_D(m)=P(m)+(2L(m)+1)2^{eL(m)}.
```

This is strictly increasing even over a plateau of $L$. Since $`2^{L(m)}\lt 2(m+2)`$, it and the time to write $`1^{F_D(n)}`$ at argument $n$ are polynomial per description. Replay the prefix with exactly $n$ increments and simulate the timer to write the bound. All visits fit an effective $`c_D L(m)^2\le c_D L(F_D(m))^2`$ per tape. The test accepts only at that actual time. Thus absence for this one compiled machine through $`F_D(n)`$ is **exactly** the desired positive finite-soundness answer. This proves $`N_2\Rightarrow S_N(K)`$ without complementing nondeterministic acceptance.

### A deterministic target checking a branch

Fix the recognizer in $`S_N(K)`$. Make one fixed nondeterministic machine $A$ on $`(D,z)`$ which handles the fixed branches directly. On $1x$ it requests finite soundness through $`|x|`$ and only on an accepting branch computes the entire filtered $`D(1x)`$ and completes with that value. Invalid descriptions may return $`\tau`$. Implement all nondeterministic choices by binary choices with constant overhead in the fixed machine.

Use a deterministic target with its own fixed complete branch. On its other branch take a framed description, a full proof $z$, fuel $`1^s`$ and **exactly $s$ choice bits**, allowing unused suffix bits. For example use tag one, then unary length, zero and data for each of $`D,z`$, then $`1^s0`$ and the $s$ bits. This costs

```math
2|D|+2|z|+2s+4
```

bits. Simulate at most $s$ steps of the fixed $A$ following those choices. The cap covers all interpretation of $D$, clock computation, generation of unary queries, recognition, filtered evaluation and output writing. Release a completed value only. Every other case, including bad framing, gives $`\tau`$. Parsing, capped simulation and final copying have one polynomial bound in the actual frame length. No variable exponent is executed outside the cap.

Any completed custom answer passed a true finite guard for the submitted length, even for an unsound description. The target is sound on every frame and onto by its fixed branch. Given sound $D$, the guard holds for every $x$. A shortest accepting guard computation followed by evaluation takes polynomially many steps per $D$. Its choices and the unary fuel therefore **exist** within polynomial length. Empty and common proofs may be copied directly. This proves $`S_N(K)\Rightarrow O(K)`$. It gives no efficient way to find the choices.

## From short proofs to absence

Use the [stationary reflection producer](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/proof.md#reflection-with-only-the-length-as-input) for each fixed $`M,c`$. On every $1x$ at length $`t=|x|`$ it prints the same string $`R_t`$ with

```math
R_t\in\mathrm{TAUT}\ \Longleftrightarrow\ \neg E_{M,c}(t).
```

For precision, negate the CNF for $`t+1`$ configuration rows of width $`r=b_M c L(t)^2`$. Include state, head and symbol fields with exactly one value and a single joint transition selector for each step. Check the blank start, accepting final row, reads, writes, head moves, left boundary, and all unchanged cells. Disallow moves beyond the first $`cL(t)^2`$ cells. Unit moves from zero make this exactly the visited-cell test. A halt has no continuation. Check both endpoints on the sole row at zero. Split long positive choices with fresh row-local slots. Pairwise uniqueness adds clauses without adding slots. Recording a run satisfies the CNF and its splitting choices. A satisfying assignment reconstructs one run using the same selector across tapes.

Number row slots consecutively. Block $i$ involves only slots from rows $`i,i+1`$, so every retreat is strictly below $2r$. The producer can use the binary length, $`O_{M,c}(L(t))`$ work cells per tape and polynomial time including the $`O_{M,c}((t+1)L(t)^5)`$ printed bits. Choose coefficients covering all work, names, steps and $2r$, also at zero. Leave the proof heads at the origin. No hidden order, advice or input bits enter this family.

Given the single $V$ in $`O(K)`$, on $`(M,c,1^n)`$ guess one finite $`y_t`$ for **each** $`0\le t\le n`$ and check $`V(y_t)=R_t`$ by full bit comparison. Accept only when all checks pass. For example guess bits and an end signal per word. One fixed algorithm computes the formulas and checks the proofs. A branch guessing forever does not accept. On a negative instance some $`R_t`$ is false and no proof of it exists. On a positive instance all are tautologies and surjectivity gives proofs. For the time guarantee there are two cases.

* If no eligible stop ever occurs, the stationary producer is globally sound. On the canonical full proofs $`10^t`$ the same polynomial $`p_D`$ applies, so the sum of witness lengths is at most $`(n+1)p_D(n+2)`$. All guesses, generation, comparisons and runs of the fixed polynomial-time $V$ take polynomial time per $`M,c`$ on a suitable branch.
* If the first eligible stop is at $v$, the stationary producer is unsound. The only positive bounds are $`n\lt v`$. Take the maximum of the minimum proof lengths for $`R_0,\ldots,R_{v-1}`$, with zero for the empty family. It is a finite description constant by surjectivity. At most $`n+1`$ such proofs and all checks still cost polynomial time per description. No program calculating $v$ or the maximum is needed.

This proves $`O(K)\Rightarrow N_2`$. The through-bound **absence** polarity makes the exceptional positive set finite. A test for absence at exactly the last time could have infinitely many positive bounds after a first failure. A deterministic search over all words up to the short-proof bound would also fail to justify a polynomial running time.
