# CHECK of the published unary CLOCK layout

**Verdict.** Confirmed for [the pinned proof](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) at `bab9e693be0929557b1865c31e2ba1d4125ccc46` under the stated [compiler premise](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/statement.md). The timer conclusion itself needs no graph assumption.

| Implication | Verdict | Essential dependency |
| --- | --- | --- |
| Valid framed acceptance to an exact blank accepting time | Confirmed | A successful inner branch finishes strictly before the terminal signal. The outer halt consumes that signal. |
| Blank acceptance to a valid framed acceptance at that index | Confirmed | Every accepting run makes one positive finite guess. Validation precedes initial acceptance. The time map is injective. |
| Accepted word to a balanced size | Confirmed under the compiler | Compile the one fixed blank machine. The square is applied to its time plus one. |
| Balanced size to an accepted word, including exclusion of all other sizes | Confirmed under the compiler | Equality of the entire spectrum and positive scale. Soundness only on designated yes inputs would be insufficient. |
| Arbitrary binary language in $`\mathrm{NE}`$ to the fixed binary spectrum | Confirmed under the compiler | Deterministic polynomial time and linear output in input length plus one, with source-specific constants. |
| Fixed binary spectrum in $`\mathrm{NE}`$ | Confirmed independently of hardness | One unchanged graph, polynomial work in the numerical size, canonical binary input. |

I checked `l2-clock` for this layout only. The prior [historical check](../l2-review/review.md) used a different deadline field. The [prefix check](../l2-check-prefix/review.md) assumed this image. Neither was used as evidence for this verdict. I reused the same CHECK session, with substantial exposure to both arguments, the compiler background, earlier graph checks, the program, sprint and literature. That exposure and the adverse test were frozen at 00:23:23 UTC on 28 December 2026. I then pinned the supervisor's designation and read all six objects using `git show`. The full disclosure accompanies the result.

## What the exact grammar buys

Use $`u(i)=1^i0`$ and $`P(z)=u(|z|)z`$. In $`y=P(e)P(w)1^a`$ each unary length stops at the first zero and forces exactly that many following bits. No alternative split can hide a zero in the deadline by treating more bits as data. The [independent Lean proof](Relay.lean) checks the uniqueness and the trailing-zero obstruction. A missing delimiter, short field, or non-one in the remaining suffix rejects. The empty $y$ is invalid. The empty $w$ has a real length field and can occur in a valid input.

The [specified validator](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) checks the four counts, their lower bounds, exactly the declared rows, all zero-based indices, no source at the accepting state and no remainder in $e$. Only then can state zero count as an accepting halt. For $`q=1`$ even one row would invalidate the table. At $`a=0`$ the budget is one transition. The initial and final states at step counts zero and one are both eligible.

At each later step the chosen row must agree with the current state and **all** old reads. Check every prospective left exit before committing any write. Each tape has its own head, so a copied configuration contains exactly the simultaneous changes, including when two heads have the same numerical position on different tapes. Repeated rows can repeat a branch without adding a new outcome. A failed choice or a nonaccepting dead end cannot create an accepting state. Conversely each legal transition can be selected. Induction through the inclusive bound $`H=2^a`$ gives the stated existential test, with no transition $`H+1`$. [The finite controls](checks.md) include malformed initially accepting tables, leading zeros, duplicate rows, an illegal second head and the last permitted transition.

## Cost and order of construction

Write $`b=|y|`$. Every unary count is bounded by $b$ even before row validation, so hostile declarations cannot force unbounded loops. At most $`O((b+2)^2)`$ proposed fields, with even quadratic scans per check, give polynomial rejection cost. For valid inputs put $`N=b+H+2`$. The universal routine has a fixed number of physical tapes. The following bounds validate the [pinned simulation estimate](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#uniform-simulation-cost).

* There are at most $b$ simulated tapes. The input occupies at most $b$ slots and no head can pass position $H$. With $N$ slots per tape, a padded field of width $`b+1`$ and a head mark, a buffer occupies $`O(N^3)`$ cells. Doubling a tally $a$ times, building both buffers and marking origins fit $`O(N^6)`$ even charging a full scan per written cell.
* The selected row has at most $b$ bits. State and symbol comparisons, testing a marked slot and its neighbor, copying the updates to a fresh buffer, resets and the tally decrement fit $`O(N^2)`$ passes over $`O(N^3)`$ cells per step. The old buffer remains readable until all checks finish. There are at most $H$ steps. This covers one nondeterministic branch at a time, including failed selections, without counting an entire history search as one operation.
* For positive $j$ strip the first one of its canonical numeral to obtain $y$. Then $`2^b\le j\lt2^{b+1}`$ and $`H\le 2^b\le j`$ on valid inputs. Unary counting and conversion, including possible reversal, fit $`O((j+2)^2)`$. With $`N\le2(j+2)`$ the resulting unary test has an effective branch bound $`C(j+2)^p`$. A fixed scan routine has explicitly bounded per-cell costs and explicit loop bounds, so a conservative integer $C$ can be obtained from the routines, including answer storage and all small inputs. The pinned bound allows $`p=6`$.

Take $`d=p+C`$ for positive integers $p,C$. Since $`C\lt2^C\le(j+2)^C`$, the stored answer precedes test tick $`(j+2)^d`$ on every branch. This uses the costs of the unary test alone. The number of timer tapes is chosen **after** that cost bound. Expanding a fixed finite joint transition table changes its description length while each joint instruction still costs one transition. There is no dependence of the unary routine on $d$ or on the subsequent compiler output.

## The first accepting halt

I audited the [setup and simultaneous carry](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger) from the scanned cells. Starting from blanks, writing the left delimiters and moving right costs one. Writing a compulsory first mark and then enough marks to reach a positive guess $j$ costs $j$. The alternative to another mark is itself the right-delimiter write and left move, one tick. The heads now stand on mark $j$. Exactly $j$ moves across marks reach the left delimiters. One stay transition starts the test. Thus the delimiters written by the machine are at positions zero and $`j+1`$, all data and timer heads are at zero, and setup has used $`2j+3`$ steps. The blank work tapes are available at zero. There is no built-in origin test. An infinite guess never accepts.

For $`B=j+2`$, a timer directed right at position $x$ has digit $x$. Directed left it has digit $`j+1-x`$. A signal increments a digit below $`B-1`$. At the destination delimiter the head stays, reverses, resets its digit to zero and relays on that same transition. A head at zero directed left can only reverse or remain idle. The scanned tuple and directions determine the entire initial run of relays before any tape is changed. All these comparisons range over a finite alphabet and a fixed number of heads. A product with each enabled test choice realizes the simultaneous update. After completion the test component can hold its stored bit.

[Relay.lean](Relay.lean) proves from position and direction that the value of the timer digits is exactly $k$ after $`0\le k\lt B^d`$ test ticks. The next tick emits the final signal exactly when $`k+1=B^d`$. A bit first written during that signal would be too late if the old state is sampled. The strict reserve proved above avoids this race. The joint instruction receiving the signal enters the forced halt, with no separate transition to stop. An inner acceptance changes only the stored bit.

Consequently a successful branch for $y$ produces the exact time below, and any accepting branch must have stored such a success for its unique guess.

```math
T(j)=2j+3+(j+2)^d,\qquad
A_M=\{T(j):j\ge1,\ \mathrm{bin}(j)=1y,\ U(y)=1\}.
```

The smallest guess corresponds to the invalid empty test word. Around a binary length change the predecessor has an all-ones suffix, while the power of two has an all-zeros suffix. Neither loses a bit on removing just the sentinel. The map $T$ is strictly increasing, so no other guess supplies the time of an invalid word. The initial blank state cannot accept. The optional-stop convention in the parent causes no ambiguity because this machine has only the final forced accepting halt.

## Square image and binary completeness

**Transfer in both directions.** Invoke the assumed effective compiler once on this fixed blank machine $M$, obtaining $`c=c_M\gt0`$ and $`\theta=\theta_M`$. Its hypotheses require a single simple undirected graph of maximum degree three for all singleton choices at a given size. The sentence uses equality, adjacency, the singleton predicate and two reusable variables. The compiler gives exactly

```math
\{n\ge1:B_\theta(n)\}
=\{2c(2j+4+(j+2)^d)^2:j\ge1,\ \mathrm{bin}(j)=1y,\ U(y)=1\}.
```

The shift by one is in the compiler's square. It does not require another blank transition. A witness forces an actual time by equality of the spectrum. Positivity of $c$ and injectivity of the square on positive arguments force the unique time and then the unique index. An invalid word or a size off this image cannot succeed. A legal time zero in the premise would give size $`2c`$, which this machine never supplies. Size zero is rejected separately. Effectivity requires no small bound on the one-time compilation.

**Hardness.** Fix an arbitrary binary language in $`\mathrm{NE}`$ and its machine with a time bound on every branch. A fixed source with two-sided tapes can use two tracks per tape, a marked origin and side bits in the control. A crossing switches sides at the origin. Initializing origin marks preserves the input. Several accepting stops can be routed to one accepting state with no outgoing row. These fixed costs are included before choosing the bound. The normalized description $e$ is constant for that language. Choose an integer $`K\ge1`$ with all its branch times at most $`2^{K(m+1)}`$ on length $m$, including zero. This is a separate choice per source language. No general bound extractor is needed.

For source word $w$ use $`y=P(e)P(w)1^{K(m+1)}`$ and the positive index with numeral $`1y`$. The inclusive test now agrees with the source language in both directions. An empty source word uses its own length field and an initially blank first tape. All its deadline bits still appear. Write $`\ell(z)`$ for the bit length of a positive integer and $`S(j)=2c(T(j)+1)^2`$. The explicit accounting is

```math
\begin{aligned}
b &= 2|e|+2m+2+K(m+1),\\[0pt]
T(j)+1 &= 2(j+2)+(j+2)^d\le3(j+2)^d\lt2^{(b+2)d+2},\\[0pt]
\ell(S(j)) &\le\ell(2c)+2\big((b+2)d+2\big).
\end{aligned}
```

Here $`j+2\le2^{b+2}`$ even for $`b=0`$. The deterministic many-one map writes the canonical binary numeral using fixed-degree arithmetic on $`O(m+1)`$ bits. Counting the unary headers, writing the suffix and doing ordinary sequential multiplication all fit polynomial time. There is no unary expansion of the numerical size in this reduction. The output bound is linear in $`m+1`$, with the same $`c,d,\theta`$ for every source.

**Membership.** Reject a zero, empty or noncanonical size numeral. For a positive size $n$ the graph has a polynomial-size adjacency table in $n$. A nondeterministic branch can supply that table once and verify symmetry, zero diagonal and degree at most three. The same table is used for every singleton. A fixed subformula has at most $`n^2`$ assignments to the two variable names and a quantifier ranges over at most $n$ replacements, including shadowing. All $n$ choices together take $`O_\theta((n+1)^4)`$ table operations. Even sequential access, graph checks and doubling the number of successful marks to compare with $n$ cost polynomial time in $`n+1`$. On a binary input of length $m$ this is $`2^{O(m+1)}`$ on every branch. This proves membership independently of the compiler. Combined with the conditional hardness result it proves the requested completeness.

## Comparison and limits

The [historical argument](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#prescribed-sizes) gave a general exact-time construction. The present review checks the explicit unary row grammar and the **unframed** final ones, including the physical relays and validation before any initial success.

[Chen and Flum, 2010, Theorem 2 and Lemma 5, pp. 268–269, equation (16)](https://shelah.logic.at/files/95653/953.pdf#page=277) already encode membership through exact acceptance on empty input for a machine per language. The band inequalities here avoid identifying a numeral with the next power of two. [Chen, Müller and Yokoyama, Section 3.2, equation (2), and Proposition 7.8](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/parameterized-halting-problem-delta-0-truth-and-the-mrdp-theorem/B945A5DF3DBA483FD9B34FF600A593F6) likewise discuss exact padded times and a transfer to ordinary first-order spectra. The exact-time argument also appears in [arXiv v1, pp. 10–11](https://arxiv.org/pdf/2211.06121v1#page=10). The specialized transfer to balanced singleton counts on one subcubic graph is a premise here. Neither comparison discharges it.

I searched the program and historical records, semantic index and public texts for blank acceptance, exact timers, parameterized halting and spectra. I sampled both citation directions for the chapter DOI, the journal DOI and `arXiv:2211.06121`. The local sources include S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv release 316 with metadata through 2026-12-25, July 2026 Crossref links and a 2026-12-27 OpenAlex update for the chapter. The historical graph and some vectors were stale. Reference coverage was incomplete and I did not reconcile all proceedings versions. Priority remains open.

[Verification and replay](checks.md) distinguish the eleven independent Lean declarations, the seven parent declarations, the finite tests and the hand arguments. This verdict leaves the compiler as an assumption. It gives no verdict on other encodings, the uniform inspector, any prefix estimate, deterministic unary decision or a class equality. Retain this exact layout for the balance obligation whenever the assumed compiler applies. A change of row format, deadline, joint step semantics or compiler image would require rechecking the affected implication.
