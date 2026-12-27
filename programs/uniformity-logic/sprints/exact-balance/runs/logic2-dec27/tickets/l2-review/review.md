# One fixed sentence at a prescribed size

**Confirmed under the stated compiler premise.** The [pinned argument](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#L5-L37) gives one sentence $`\theta_*`$ whose binary spectrum is $`\mathrm{NE}`$-complete under deterministic polynomial-time many-one reductions of linear output length. Its unary spectrum belongs to $`\mathrm P`$ exactly when $`\mathrm E=\mathrm{NE}`$, equivalently when a single deterministic inspector runs in polynomial time per fixed sentence without exponent advice. The equality itself remains open.

CHECK for `logic2-dec27/l2-clock`, obligation [balance](../../../../../../OBLIGATIONS.md). The freeze at 17:57:35 UTC on 27 December 2026 preceded all program and proof reading. I knew the general padding and simulation techniques and had no prior exposure to this claim or its evidence. I read the specified historical revision with `git show` and matched the SHA-256 in the [review record](../../results/l2-review.json). The verdict covers the prescribed-size argument only. It excludes inclusive queries, later work by the current parent and a fresh review of the compiler.

For $`n\gt 0`$, write $`B_\theta(n)`$ for existence of a single simple undirected graph on $n$ vertices of maximum degree at most three on which exactly half the singleton interpretations of $F$ satisfy $`\theta(E,F)`$. The labels are invisible. The sentence uses only equality, adjacency, $F$ and two reusable names. At zero reject. The inspector gets the formula and unary size, with no graph. Binary questions use canonical numerals. I use deterministic and nondeterministic time $`2^{O(m+1)}`$ on $m$ input bits for $`\mathrm E`$ and $`\mathrm{NE}`$ respectively.

## The first adverse case

Could a fast branch for a different word accept at the deadline reserved for a no instance? With two timer tapes, the deadline for one mark is 14. Two marks cost seven setup steps, so accepting immediately after seven further steps would give the same 14. **The stop rule matters.** With the pinned rule this second branch can accept only at 23. These are synthetic branch timings to test the rule, independent of how long the universal simulation takes.

Here is my check for all branch lengths. The assumed compiler takes a finite nondeterministic machine on finitely many one-sided blank tapes. Heads start at zero. A joint read, instruction choice, write, state change and moves by at most one cost one transition. A left exit at zero is illegal. A permitted accepting stop costs nothing further. For a fixed resulting integer $`c\ge 1`$ and a fixed sentence, the positive balanced sizes must be **exactly** $`2c(t+1)^2`$ for legal accepting transition counts $t$, including $t=0$ if allowed. This equivalence excludes extra balanced sizes as well as missing ones.

Given a fixed nondeterministic unary test with an effective polynomial clock, take $`D\ge 1`$ so every test branch on $`j\ge 1`$ finishes strictly before $`(j+2)^D`$ ticks. I justify this choice for the universal test below. First write a left delimiter, a positive guessed number $j$ of marks and a right delimiter simultaneously on the data tape and all $D$ timer tapes. Force the first mark, then choose between a mark and the right delimiter as part of the write transition. Move right on each write except the last, which moves left. Traverse the $j$ marks back to zero and stay one step there. This uses $`1+j+1+j+1=2j+3`$ transitions. Guessing indefinitely cannot accept.

Set $`q=j+2`$. Each timer points toward the opposite delimiter. Record its remaining distance $`r_i`$, initially $q-1$. A signal moves the head one cell if that distance is positive. At distance zero a signal reverses the direction in place and propagates to the next head in the **same** transition. The first timer receives a signal every tick. The finite table reads all symbols and directions together, so it can determine every move before any write. This requires no arithmetic on $j$ in the control.

```math
R=\sum_{i=0}^{D-1}r_i q^i,\qquad R_{\mathrm{initial}}=q^D-1.
```

If the first positive digit is at position $i$, lowering it subtracts $`q^i`$ and resetting earlier digits adds $`q^i-1`$. Higher digits stay fixed. Thus every tick with $`R\gt 0`$ subtracts exactly one and produces no final signal. At zero the next tick propagates through every head. This proves a first final signal at tick $`q^D`$ by descent.

Run the test on the data and separate work tapes, storing its result until that signal. The timer tapes are disjoint from the test tapes. An early success cannot stop the blank machine. A failed or stuck test cannot set the success flag. On the final signal enter a terminal state with acceptance exactly for stored success. The stop has no outgoing transitions. Neither the initial state nor any setup state accepts, so this machine contributes no time zero. Successful tests give the following exact times and sizes

```math
T(j)=2j+3+(j+2)^D,\qquad N(j)=2c(T(j)+1)^2.
```

Both functions increase strictly. Consequently, even though the blank machine can guess **any** positive integer, the compiler premise gives $`B_{\theta_*}(N(j))`$ precisely when the test on $j$ has a successful branch. Neither an earlier branch for the same guess nor a different guess creates a false positive.

## One test for every source language

**Universal predicate and hardness confirmed.** Use the self-delimiting field $`P(w)=1^{|w|}0w`$. A triple is the concatenation $`y=P(e)P(x)P(1^a)`$, with $e$ an explicit nondeterministic machine table, $x$ any binary input and $`a\ge 0`$. Reject a missing delimiter, short payload, surplus suffix, invalid table or nonunary last payload. Table syntax can list the states, alphabet and tapes explicitly, with a row for each allowed joint instruction. Take one-sided machines with input starting at zero, a separate blank symbol, explicit accepting stops and a polynomial-time syntax check. These conventions can also implement ordinary fixed multitape machines by tracking the two sides of each tape separately, with polynomial overhead absorbed in the time constant in the exponent.

Write $`h=|y|`$ and let $U$ require a legal acceptance within $`2^a`$ transitions. Check for a permitted stop before the first move and after each move including the last. In particular an empty budget field allows one step. An empty $x$ is valid, whereas an empty $y$ is malformed. A nondeterministic interpreter needs only one guessed sequence of instructions. With $`S=h+2^a+2`$, at most $h$ tapes need prefixes of length at most $S$ each, and a cell including its symbol name and head flag takes $`O(S)`$ bits. This yields a representation of $`O(S^3)`$ bits. Checking a selected row, comparing the head symbols, copying the next configuration and updating an $`a+1`$ bit counter by scans of these lists take a fixed polynomial in $S$ per step. For example, mark the chosen row, collect the scanned symbol on each tape and verify the row against this list. A new prefix can be copied by scanning the old prefix and this row for each new cell, since head arrivals use only adjacent positions and the current position. Invalid moves never contribute. The number of simulated steps is at most $S$. This is an effective polynomial bound in $S$ on all branches. Since $`a\le h`$, it puts $U$ in $`\mathrm{NE}`$.

For any language in $`\mathrm{NE}`$, fix a witnessing machine $e$ and an integer $`K\ge 1`$ bounding its time on length $m$ by $`2^{K(m+1)}`$. Use $`a=K(m+1)`$. Writing the triple is deterministic and takes polynomial time. Its length is

```math
h=2(|e|+m+a)+3=O_{e,K}(m+1)
```

including when $m=0$. The choice of $e$ and $K$ affects the input to $U$ alone.

**One effective clock confirmed.** On unary $j$ form the binary numeral $1y$ by repeated increments and delete only the leading sentinel. This bijection has inverse $`j(y)=\mathrm{value}_2(1y)`$ with

```math
2^h\le j(y)\lt 2^{h+1}.
```

For example the empty word, `0` and `00` give 1, 2 and 4. A valid triple has $`2^a\le j`$. Conversion costs at most a quadratic in $j+2$, malformed inputs are rejected in polynomial time, and the interpreter bound gives an effective bound $`C(j+2)^r`$ for the entire test including initialization. Take positive integers $C,r$ and choose $`D=r+\lceil\log_2(C+1)\rceil`$. This gives strict slack even at $j=1$. The test bound is fixed **before** the timer tapes are added. Their simultaneous moves introduce no per-tick overhead in the joint model.

Apply the assumed compiler once to this blank machine. Fix its outputs $`\theta_*`$ and $c$ before seeing any source language. For every word $y$, even an invalid triple, the exact-image check gives

```math
y\in U\quad\Longleftrightarrow\quad B_{\theta_*}(N(j(y))).
```

**Linear length confirmed.** Let $`c\lt 2^p`$. Since $`j+2\le 2^{h+2}`$ and $`T(j)+1=2(j+2)+(j+2)^D\le 3(j+2)^D`$, we have

```math
2^h\le j\lt N(j)\le 18c\,2^{2D(h+2)}\lt 2^{p+5+2D(h+2)}.
```

All intermediate integers in fixed-degree binary arithmetic have linear bit length, so ordinary multiplication and addition suffice in polynomial bit time. Emit the positive numeral with no leading zeros. Composition with the triple map preserves a linear output bound in $m+1$. Neither the unary integer $j$ nor a unary graph size has to be written by the many-one reduction.

## Membership and both directions of inspection

**Binary membership confirmed, even for the joint language.** Use $`P(w)P(\mathrm{bin}(n))`$ for an explicit sentence encoding $w$ and a canonical positive size. Reject zero, empty or zero-prefixed size fields and malformed input. Check the ordinary first-order syntax above and require a closed sentence. Guess one adjacency table on $`[n]`$, check symmetry, zero diagonal and degree at most three, and keep that table unchanged for every mark.

For each vertex $v$ set $`F=\{v\}`$ and tabulate every subformula on all $`n^2`$ pairs of variable values. Quantifying a name scans at most $n$ entries per pair by replacing that coordinate, also when the name is rebound. The closed sentence gives one bit per vertex. Count the true bits as $b$ and require $2b=n$. There are $`O(|w|n^4)`$ table lookups across all marks, and sequential tapes can implement each by polynomially many steps in $`|w|+n+2`$. With canonical binary input this is single exponential in combined bit length. Specializing the formula to any fixed value gives the binary membership bound for that sentence. Together with hardness this proves completeness.

**Class equality implies one uniform inspector.** If $`\mathrm E=\mathrm{NE}`$, use the deterministic exponential-time machine for this one joint binary language. Convert unary input to the canonical numeral, rejecting size zero. Including parsing, setup and conversion, the cost is $`2^{O(|w|+1)}(n+2)^{O(1)}`$. This is polynomial in unary size for every fixed formula. No exponent is part of the input.

**A uniform inspector implies a polynomial unary algorithm for the fixed sentence.** Hardwire $`\theta_*`$ and pay all its fixed costs. Even the existence of unrelated polynomial algorithms for every sentence implies this particular one.

**The fixed unary algorithm implies class equality.** For each source language compose the two reductions. The resulting size satisfies $`N\le 2^{A(m+1)}`$ for some fixed $A$. Writing $`1^N`$ and using any polynomial-time algorithm for this one unary language costs $`2^{O(m+1)}`$ in total, including the bit computation and output. Its polynomial degree need only exist. The simulation runs the algorithm to completion and never computes its degree. This gives $`\mathrm{NE}\subseteq\mathrm E`$ and deterministic branches give the reverse inclusion. A merely polynomial bound on the **bit length** beyond linear would not give this time estimate.

## Dependencies, prior work and limits

The [earlier review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) covered the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero) and used a separate machine for each language. It explicitly excluded the complete sentence. I used the stated compiler equality as a premise and compared the [parallel timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) against the descent proof above.

[Chen and Flum, ECCC TR08-083, §5.1, Theorem 20 and Lemmas 21 and 23](https://eccc.weizmann.ac.il/report/2008/083/download/#page=13) already connect exact blank acceptance to $`\mathrm E=\mathrm{NE}`$ even for separate polynomial-time algorithms for each machine. [Chen, Müller and Yokoyama, arXiv v1, Theorem 3.7 and proof of Theorem 1.2](https://arxiv.org/pdf/2211.06121v1#page=10) recall the fixed-parameter criterion and encode words by exact times. The [proof of Proposition 7.7](https://arxiv.org/pdf/2211.06121v1#page=23) uses ordinary first-order spectra. The corresponding journal locators are [Theorem 3.9 and Proposition 7.8](https://doi.org/10.1017/jsl.2024.44). These comparisons do not supply the restricted graph compiler. The step checked here composes known coding ideas with that premise and fixes the universal predicate once.

I searched the shared program and historical indexes for exact blank halting, parallel timers and complete spectra, the semantic paper index for unary spectra, and academic titles for parameterized halting. I sampled references and citations under `arxiv:2211.06121`, `doi:10.1017/jsl.2024.44` and `doi:10.1007/978-3-642-15025-8_14`. The historical index warned of stale data. The snapshots included S2AG CS v2 of 10 November 2026 with citing works from 2020, arXiv release 316 updated through 25 December and July 2026 Crossref links. Citation lists differed across editions. Priority remains open.

The [decision obligation](../../../../../../OBLIGATIONS.md) remains open. This check gives neither a deterministic polynomial unary decider nor a lower bound on arbitrary deciders. A clock permitting branch-dependent stopping times or a compiler permitting spurious sizes would require fresh review.

## Verification and replay

[Countdown.lean](Countdown.lean) checks descent to the first final signal, injectivity of the sentinel code, the explicit upper bit bound and recovery of the test answer from the size. In `pullback`, `test` assumes a successful branch stored in time exactly for members, and `compiler` assumes the exact image of the modeled accepting times. The tape implementation, interpreter, graph construction, complexity classes and running times are outside these formal statements. Lean 4.19.0 with `Std` reported only `propext`, `Classical.choice` and `Quot.sound` for each printed theorem.

[audit.py](audit.py) checks 65,535 bit strings through length 15 against independently enumerated field layouts, with 1,044 valid triple frames and 258 valid pair frames. It treats nonempty descriptions as opaque. It also simulates 48 timers by actual positions and directions for one through twelve marks and one through four heads, checks 279,788 synthetic decision cases including the final tick and one later, detects the early-stop collision, and tests 624 size bounds up to 4,096 payload bits. These finite controls do not run a universal interpreter or construct graphs.

From the repository root, with assertions enabled, run

```sh
set -e
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review
pin=96da699cad6b69a26b11155aaf0a87ba2b5b401c
sourcefile=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md
git show "$pin:$sourcefile" | shasum -a 256
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$here/Countdown.lean")
python3 -B "$here/audit.py"
node graph/github_math.cjs "$here/review.md"
node --test graph/test_markdown_math.cjs
```
