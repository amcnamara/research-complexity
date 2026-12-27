# Absence on one admissible stream

**Claim for any fixed polynomial-time test $D$.** Use the [forward model with an external test](https://github.com/amcnamara/research-complexity/blob/307447e38aa18fbffe76052aee14587989f7acb9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-onesided/guards.md). The test is a predicate on the **whole** binary custom word. Even if the forward reader halts early, a word failing $D$ can never yield an error. The test need not be computable by that reader.

## Quantifiers

Write $`L(m)=\lceil\log_2(m+2)\rceil`$. An error tester $E$ has binary length $m$, one marked immutable word $u$ of length $m$, one forward head with stays, and a nondeterministic transition table. Start at the left marker and clip at the right. The tester gets $`q=a(m+2)^h`$ real steps and $`w=kL(m)^2`$ visited cells on each one-sided work tape for positive integers $a,h,k$ fixed in its description. Count origins and final moves. An accepting halt initially or on the last allowed step counts if legal. A branch violating a bound cannot accept. Define

```math
\begin{aligned}
B_D(E,u)&\iff \neg D(u)\ \lor\ E\text{ has no legal accepting run on }u,\\[0pt]
J_D(E,n)&\iff\forall u,\ |u|\le n\ \Longrightarrow\ B_D(E,u).
\end{aligned}
```

* $`\mathcal A_D`$ asks for **one** nondeterministic recognizer correct for $`B_D`$ on every input. At every clean bound $n$ satisfying $`J_D(E,n)`$, every $u$ of length at most $n$ has a shortest accepting time polynomial in $`n+1`$ per fixed $E$, with the same polynomial for all those words.
* $`\mathcal J_D`$ asks for **one** nondeterministic recognizer of $`J_D(E,n)`$ with polynomial shortest accepting time in unary $n$ on all true inputs per fixed $E$.

These recognizers have unrestricted work space. The forward restriction applies to the **tested** machine. Neither definition requires an algorithm for selecting the polynomial. In the pointwise condition one may equivalently require the polynomial only when $E$ is globally clean. Otherwise there is a first bad length $v$. The clean lengths are precisely those below $v$, with only finitely many words. Correctness supplies a finite maximum, even if $v$ is very late. The case $v=0$ imposes no speed condition. Words at mixed or later lengths still require correct answers. Also $`\mathcal J_D\Rightarrow\mathcal A_D`$ by using the joint answer through $`|u|`$ on one branch and exhaustive single-word testing on another.

Use the [original proof rules](https://github.com/amcnamara/research-complexity/blob/0680d819f24d71937e4f461a48c2f61a5ae88648/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-cubic/compiler.md#precise-costs). Empty proofs give $`\tau=\neg((X_0)\land(\neg X_0))`$. Proofs $0x$ use the common padded truth-table surjection $G$. Only $1u$ is custom. A deterministic forward producer has the above length, time and work charges. It appends at most one bit per step and cannot read back. The host requires a negated flat CNF with a nonempty list of nonempty clauses, canonical indices $`0\le j\lt q`$ and running maximum $H$ satisfying $`H\lt j+w`$ at each occurrence. Failure, including a malformed output, timeout, last move fault or failed $D$, discards everything to $`\tau`$. Write $`F[D]`$ for these systems. Require one deterministic polynomial-time surjection $V$ onto TAUT for

```math
O(K)\quad\colon\quad
\forall P\in K\text{ globally sound}\quad\exists p_P\text{ polynomial}\quad
\forall z\quad\exists y\quad |y|\le p_P(|z|+1)\ \land\ V(y)=P(z).
```

The string equality includes the full proof branches. The target need not be in $K$. Write $`S_N(K)`$ for one nondeterministic recognizer of soundness on all custom words through unary length $n$, with polynomial shortest time per fixed description on every true input, **including unsound descriptions** when the prefix is clean.

For a comparison on the same [padded language](https://github.com/amcnamara/research-complexity/blob/eaf16b5b2cb201a035b41449038415792a0fe5f8/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-length/language.md) throughout, let $Z$ consist of $`1^N0R`$ with $`N\ge1`$, $`|R|\le N`$, $R$ a tautological negated flat CNF, $`j\lt N`$ and $`H\lt j+L(N)^2`$ on its indices. Use the same syntax. Define $`\mathcal U_D`$ to require one deterministic polynomial-time surjection onto $Z$ giving proofs of length polynomial in $`|u|+1`$ per generator for **each** $`f(u)`$, $`D(u)`$ true, of every generator whose values on those words all belong to $Z$. A generator is deterministic with one forward head, length track and polynomial clock as above, now only $`kL(m)`$ visited work cells per tape. Replace faults by a fixed $`z_0\in Z`$. In-budget malformed strings really are outside $Z$. Impose no condition off $D$.

Then

```math
\mathcal A_D\ \Longleftrightarrow\ O(F[D])\ \Longleftrightarrow\ \mathcal U_D,\qquad
\mathcal J_D\ \Longleftrightarrow\ S_N(F[D]).
```

## Checking one bad value

For each producer build one forward error tester. Simulate the prescribed computation with its own bounds. As each output bit arrives, parse it and guess a refutation. Retain assignment bits only for the interval ending at $H$ of width $w$, clipped at zero. Values are chosen once upon exposure. A dropped address can never legally occur again. Keep enough parser state and clause flags to require a true inner CNF, marking overlong subscripts or other faults. Accept only upon a legal completed halt yielding a refutation. Thus a bad prefix followed by timeout cannot be accepted. The tester does not inspect $D$. The external test supplies the same restriction on both sides. There is a **single** word and a **single** refuting assignment. This uses $`O_P(L(m)^2)`$ work per tape and a polynomial clock after enlargement for scanning the window and interpreting the host. The resulting $`B_D(E,u)`$ is equivalent to tautologicity of the filtered custom answer on that very word.

For the generator do the same with the padding field first. The clock bounds the number $N$ and therefore $`L(N)^2=O_f(L(m)^2)`$. Bad syntax here is also an error, but only for completed in-budget outputs. For well-formed outputs guess a refutation exactly as above. This gives $`B_D(E,u)`$ equivalent on admissible words to $`f(u)\in Z`$.

For the joint implication use the first test through $n$. For either length implication use the [bounded frame construction](https://github.com/amcnamara/research-complexity/blob/eaf16b5b2cb201a035b41449038415792a0fe5f8/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-length/bounds.md#a-deterministic-target-checking-a-branch). On a custom frame check the description, word, $D$, and an accepting computation of the one-word recognizer on this tester and word. Then compute the actual filtered output. A single fixed machine does the work with binary guesses. Supply a tag, each of the description and word with unary length delimiter, unary fuel $`1^s0`$ and exactly $s$ choice bits, allowing unused bits. With description $d$ this costs $`2|d|+2|u|+2s+4`$ bits. Bound **all** compilation, simulation, recognition and output work by the fuel. The deterministic target simulates those steps with fixed polynomial overhead. On any failure return the appropriate default. For arbitrary submitted descriptions a false value precludes acceptance. If the source is globally sound, polynomial fuel and choices exist uniformly across its admissible inputs. Copy the fixed proof branches for TAUT and use the empty proof for any fallback. For $Z$ add a complete branch checking shape and an explicitly paid full truth table. This proves both length upper implications with no search algorithm for the choices.

## Reflecting a forward computation on its actual stream

Conversely, from $E$ build one deterministic producer printing $`R_{E,u}`$ with

```math
R_{E,u}\in\mathrm{TAUT}\quad\Longleftrightarrow\quad
 E\text{ has no legal accepting run on }u .
```

This display is before applying $D$. One cannot generally reread $u$ to print a lookup for every possible input address at each real time. Different branches may leave an input cell at different times.

**Slots.** Process the left marker, the $m$ data cells and the right marker, in that order. Allocate $q$ slots per position. The producer holds just that position's symbol during its block. Start a real run with fuel $q$ and initial configuration. Each active slot uses one legal joint transition on the current symbol and decreases the same fuel, requiring positive old fuel. A stay leaves the run active. A move to the next position puts it in a waiting state, carrying the complete updated configuration unchanged to the next block. A clipped right move at the last marker is a stay. An accepting halt, even initially, enters a persistent success state. Rejecting halts have no route to success. Test every transition's work and boundary conditions including one that enters a halt. A final-slot move may start the next block with zero fuel. It cannot make another real step.

At a block boundary allow only success or a completed departure, resuming that departure as active in the next block. At the final boundary require success. Every real accepting run fits, since even a run spending its entire budget in one cell uses at most $q$ transitions there. Conversely erasing the waits and the successful suffix recovers a real run with the original budget. In particular there is **no reset** of real fuel between blocks. [Slots.lean](Slots.lean) proves this correspondence for arbitrary legal stay and move relations with decreasing fuel. In its model a halt is already an accepting state and the block immediately passes the continuation at departure, which contracts the forced waiting slots.

**Printing.** Use a configuration row of $`O_E(L(m)^2)`$ bits at each slot boundary, including the fuel, state, modes, work contents and head marks. Disallow movement beyond the allowed prefixes. Unit moves from zero on one-sided tapes make this equivalent to the visited-cell bound. Use a marked bounded binary length track. A slot has a constant-size choice of joint instructions for fixed $E$. A Boolean circuit of linear size in the row width checks the update. For example, scan each tape's head marks with a saturated count, recover the scanned symbol, impose the selected write or copy at every cell, shift marks or keep them as specified, and use a ripple decrement on the real fuel. The selector is common to all tapes. The external input symbol and block boundary status are constants while printing. Initial and terminal conditions and the mode update at the block end require no further input access.

Use equivalence clauses for each bounded fan-in gate, require the check's output and negate the conjunction of all clauses. Reserve an interval of $`b L(m)^2`$ variable numbers per slot for the row, choice and local gates, with a final row interval. Number in order and use only the current and next intervals per group, including the appropriate endpoint clauses. This gives retreat strictly below $`2b L(m)^2`$, polynomial indices and polynomially many printed bits. All slot indices, wire offsets and loop counters take logarithmic work. The producer enumerates wires from the fixed transition table and indices and never stores a row. Choose effective host constants for the expanded bounds, including $m=0$. The encoding works also for a tester halting on the left marker, since unused positions have fixed success transitions. These details adapt the [stationary reflection](https://github.com/amcnamara/research-complexity/blob/eaf16b5b2cb201a035b41449038415792a0fe5f8/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-length/bounds.md#from-short-proofs-to-absence) to a single pass.

This gives a producer in $`F[D]`$ whose finite soundness through $n$ is exactly $`J_D(E,n)`$. For the generator prepend $`1^N0`$ with $`N=(m+2)^e`$ chosen to dominate length and indices and give $`L(N)^2\ge2b L(m)^2`$ at every $m$. Write the prefix before reading the word. Thus on admissible words membership in $Z$ is exactly the reflected absence test.

For either length hypothesis accept failed $D$ directly. Otherwise guess a target proof of the **exact** reflected output and check it. For a true input such a proof exists by surjectivity, even if the tester has some other bad word. Soundness excludes false inputs. On globally clean descriptions reflection gives a sound competitor, so shortest accepting time is polynomial. The finite initial segment argument applies to every remaining description. This proves the reverse length implications. If total halting of every branch is wanted, run the exhaustive finite decision in parallel and terminate on its answer, preserving the shortest-time guarantee.

## Local replay

[slots.py](slots.py) compares ordinary and slotted runs in 27,216 small cases with 6,738 positives. With one real step, moving off the left marker and then accepting on a data bit is illegal. Resetting the clock at the next position accepts it. An accepting move into cell one under a one-cell work budget similarly detects failure to charge the terminal move. The tests cover stays, clipping, a mixed pair of inputs, an initial halt and an unread suffix. The code checks the schedule, without implementing the clause compiler.
