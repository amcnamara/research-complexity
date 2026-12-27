# Two bounded windows suffice for exact finite soundness

**PROOF · candidate reduction to the [actual-time question](../../reports/2026-12-27-064540-hour-01.md).** The proof input and the refuting assignment can each be arbitrarily long. Bound how far back the producer can read and how far back the **names of the variables** can go in its output. A single blank machine then detects a false output at a prescribed time for each length. In particular the reduction preserves the first bad length, even across adjacent lengths with the same space bound.

## Two kinds of description

Write $`L(m)=\lceil\log_2(m+2)\rceil`$, the bit length of $m+1$. In $`H_2(M,c,n)`$ ask whether a nondeterministic initially blank machine has an accepting computation at some **actual** time $`t\le n`$ visiting at most $`cL(t)^2`$ cells per tape. The origin counts, each one-sided tape starts there, and a joint step reads, writes and moves the heads by at most one. Use the given left boundary rule. The finite number of tapes, machine and positive integer $c$ are fixed as the unary bound $n$ varies.

Fix a polynomial-time surjection $G$ onto TAUT, for example the [truth-table padding system](../logic-proof/sparse.md). It accepts a formula as output only after checking the syntax, adequate padding for all rows and truth on each row. Otherwise it returns a fixed tautology $`\tau`$. With one variable choose

```math
 \tau=\neg\big((X_0)\land(\neg X_0)\big),\qquad
 \rho=\neg\big((X_0)\big).
```

Here $`\rho`$ is false under $`X_0=1`$. A candidate $`D_d`$ maps the empty string to $`\tau`$, $0x$ to $G(x)$ and $1x$ to the output of the following checked transducer on $x$. The fixed branch supplies every tautology and requires no search for an error. Its resources are outside the transducer bound. The whole candidate has a deterministic polynomial clock for each fixed description, and is a Cook–Reckhow competitor precisely if it is sound.

**Class W.** The description $d$ specifies a deterministic machine and positive integers $a,h,k$. For $`m=|x|`$, set

```math
 q=q_d(m)=a(m+2)^h,\qquad w=w_d(m)=kL(m)^2.
```

- The transducer gets $m$ in binary on a read-only track and has a single two-way read-only head on the marked bit string $x$. It has at most $w$ visited cells per work tape, including the origin, and $q$ steps. Its output is append-only, at most one bit per step, with no reads.
- For the sequence of **bit positions read**, indexed from zero, and separately for the sequence of **variable numbers printed** in literal order, enforce the same rule. At each event with address $j$ and running maximum $H$ including this event, require $`H\lt j+w`$. Markers are fixed symbols and need no bit event. A forward jump of any size in the names is allowed. The two maxima are independent.
- Require an ordinary negated CNF, with nonempty clauses and a nonempty clause list. Use a fixed binary coding of a flat syntax with explicit delimiters, signs and canonical binary subscripts $`0\le j\lt q`$. For example, give the punctuation and binary digits equal-length distinct blocks, with the outside negation, clause lists and literal lists delimited. Take this as a subsyntax of the formula language for $G$. The parentheses have bounded nesting in this subsyntax.
- A timeout, space or window violation, invalid code or malformed output gives $`\tau`$. A halt on the last step counts. No prefix of a failed output survives. For an invalid description keep the fixed branch and use $`\tau`$ on the custom branch.

These are enforced conditions, including on descriptions that could be adversarial. Parsing uses counters and finite control. The work bound concerns the custom machine. A deterministic host can buffer its whole output before releasing it.

**Class U.** Disallow reads of $x$ itself, give the custom machine only its binary length $m$, replace its work limit by $`kL(m)`$ per tape and require clauses of at most three literals. Keep the squared-log window for printed variable numbers. Enforce the smaller limits with the same fallback. Each such function is also realizable in W by checking the smaller limits during production, increasing the outer constants and clock if needed. In detail, count the original steps, positions and largest name, parse before or during a first run with no external output, and replay the same machine to print on success. On failure print $`\tau`$. A larger outer window and clock preserve all originally legal names and outputs. Both classes enumerate **candidates** effectively. No decision of global soundness is assumed.

For either class set $`B_d(m)`$ to mean there exists an $x$ of length $m$ with $`D_d(1x)\notin\mathrm{TAUT}`$. Thus

```math
 S_d(n)\quad\Longleftrightarrow\quad
 \forall m\le n\ \neg B_d(m)
```

is soundness through custom lengths $n$, or equivalently through full proof lengths $n+1$. Full proof length zero is automatically safe.

## What a blank machine must remember

First suppose $m$ has been chosen. Simulate the checked producer and recognize $`B_d(m)`$ nondeterministically.

1. Track the input head and markers arithmetically. For input positions maintain a window of at most $w$ bits ending at the largest position ever read. When that endpoint advances, preserve the overlap and guess new bits. For a reread, use the bit already there. A forbidden read cannot witness an error because the checked output would be $`\tau`$.
2. Feed the output bits directly to the syntax checker. Reject on an overlong subscript before storing more than $`O(\log(q+1))`$ bits. Check the exact range as well. A second window, indexed by variable number, guesses assignment bits by the same rule. A jump by at least $w$ forgets the entire old window. It needs at most $w$ fresh choices. There is no table of $w$ binary names.
3. Compute the current disjunction and the conjunction of completed clauses using Boolean flags. Require a legal halt, a complete output passing all checks and a **true** inner CNF. Its outer negation is then falsified. Malformed suffixes, clock expiration and space faults reject even if every clause so far is true.

At endpoint $H$ the live addresses are $`0\le j\le H`$ with $`H\lt j+w`$. Any position that leaves this interval is forever forbidden since $H$ never decreases. Preserving overlap therefore implies one assignment of bits to **all** addresses read in the trace. Fill unused positions arbitrarily. Conversely any fixed assignment induces legal choices along any window-respecting address trace. Apply this twice, once for each address space. Even for adaptive reads the reconstructed $x$ causes the deterministic producer to follow the exact recorded steps, by induction on its transitions. The other assignment refutes that very output. This proves both directions for the nondeterministic test.

Only a constant number per $d$ of buffers of $w$ bits, the simulated work prefixes and binary counters for $m,q,w$, positions, steps and parsing are needed. All heads reuse prefixes at the origin, including when moving or copying a window. The output, the proof and the refuting assignment are never stored in full as a requirement of this simulation. It uses at most $`C_d L(m)^2`$ visited cells per tape with an effective constant, including scratch space. Reading a polynomial-size printed formula back from a fictitious free input would invalidate this accounting.

There is a computable clock majorant $`A_d(m+2)^{b_d}`$ for this test, including setup from binary $m+1$. For example, use bounded scans to implement all operations. Each counter fits in a fixed multiple per description of $L(m)$ bits. Compute the power with $h$ schoolbook multiplications, then simulate at most $q$ steps, each with a bounded number of counter operations, scans or copies of prefixes of length at most $`C_d L(m)^2`$, including shifting a window and filling new entries. Even rebuilding a window by scanning for each bit costs only a fixed power of that length. Bounds on lengths, loop counts and finite-control costs are obtained from the code of this construction by adding bounds for consecutive blocks and multiplying for nested loops, using $`L(m)\le m+1`$. They apply also to unsuccessful branches. These are clocks for our compiled test. No clock for an inspector is being inferred.

## Exact synchronization with a unary query

For each fixed $d$ build one blank machine $`N_d`$ independent of $n$.

**Prefix.** Start two synchronized tapes with low bit first and the number one. Guess $m$ by stopping after $m$ increments. Maintain a marked origin and a delimiter just past the most significant bit. Increment by a carry scan, extend as needed, and return to the origin before the next choice. Each count has a unique duration. The cost $P(m)$ including initialization and the stop transition is strictly increasing and at least $m$. Continue forever on a branch that never stops. At a stop each tape has $L(m)$ digits representing $m+1$.

**Clock.** Leave one copy with the test. On the other tape each digit has a separate initially zero field of $e$ bits, a fixed finite alphabet for this machine. Choose a positive $e$ effectively so that

```math
 2^{eL(m)}\ge (m+2)^e\gt A_d(m+2)^{b_d}
 \quad\text{for all }m\ge0.
```

For example $`e=b_d+\lceil\log_2(A_d+1)\rceil`$ suffices. In parallel with the test, count to overflow in those fields, treating them as digits of base $`2^e`$. One sweep increments the counter, propagating the carry and continuing to the delimiter even after the carry is gone, then returns to the origin. Use the same schedule through the last return. Each sweep takes an affine nondecreasing positive number $D(l)$ of steps in the number $l$ of digits. For instance, scan $l$ digits to the right, move left at the delimiter, return over $l-1$ more left moves, then spend one stationary step at the origin to reset the control or halt. This gives $`D(l)=2l+1`$. Mark the origin on its own track. The clock and test use disjoint tapes with a product control, so each simultaneous step costs one actual transition. A completed test stays still with its yes or no bit. Enter the accepting state only on the final clock step and only for yes.

The only possible acceptance time after choosing $m$ is therefore

```math
 F_d(m)=P(m)+D(L(m))\,2^{eL(m)}.
```

This is strictly increasing even where $L$ is constant. It is polynomial per description since $`2^{L(m)}\lt 2(m+2)`$, and the prefix costs $`O((m+1)(L(m)+1))`$. A deterministic procedure can print $`1^{F_d(n)}`$ by replaying the prefix with exactly $n$ increments and counting the sweeps, independently of any test outcome. This also fixes any machine-dependent initialization costs. All visited cells on the branch lie in prefixes of length at most $`c_dL(m)^2`$ on each tape for an effective positive integer $`c_d`$ chosen to cover the test, origin, carries, delimiters and clock. At actual acceptance $`F_d(m)\ge m`$. Thus the same bound with $`L(F_d(m))`$ in place of $L(m)$ holds. The clock adds time without marching down a fresh tape of that length.

Every error at $m$ gives a qualifying acceptance at $`F_d(m)`$. Every accepting branch is of this form. Consequently

```math
 H_2(N_d,c_d,F_d(n))\quad\Longleftrightarrow\quad
 \exists m\le n\ B_d(m)\quad\Longleftrightarrow\quad\neg S_d(n).
 \qquad (1)
```

No later bad length pollutes the query. This is stronger than allowing an overshoot and repairing a positive answer by finding the first error separately.

## Tests against inappropriate access

**Rereads.** Consider a program which remembers the first bit, reads to the far end and returns to the first bit. It would print $`\rho`$ on a mismatch and $`\tau`$ otherwise. On a genuine input there is no mismatch. Guessing a fresh bit on every access invents an error. The same bug arises for assignments if the two occurrences in $`\tau`$ can be evaluated at different values. In W all legal overlaps agree. Once the proof head retreats too far the checked transducer falls back even if the unchecked program would continue. A low work-space charge alone does not justify guessing the whole input afresh on each read. Relatedly, [Messner and Torán, Lemma 2.3 in the author text](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/opt-proof.pdf#page=5) check a supplied full history in logarithmic space. That argument permits ordinary read access to the proof.

**Late error.** For any fixed $N$ a length-only machine can emit $`\rho`$ just at $m=N$ and $`\tau`$ otherwise. Choose its constants to cover the comparison with $N$ and the two outputs. Then (1) first returns yes at $n=N$, including for $N=0$. Accepting the description based on smaller sizes would make an unrestricted copying branch unsafe.

## Verification scope

[Windows.lean](Windows.lean) proves `local_iff`. A trace of address and bit pairs admits successive buffers of exactly $w$ bits with the local retention and lookup rules iff the addresses satisfy the window bound and the reported bits come from one word. The newest event is first in the Lean list. Unused slots near zero are unconstrained. The proof extends a global word past the old maximum and never changes earlier bits. Its use twice in the adaptive simulation, the machine construction, all clock and space accounting and (1) are hand arguments. For comparison [the two-head lemma](../logic-syntax/Window.lean) follows the interval between two forward heads. Here the read position can go backwards and variable numbers may jump.

From the repository root run

```sh
cd lean
"$HOME/.elan/bin/lean" -t0 -DwarningAsError=true -j1 ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/Windows.lean
```

Lean 4.19.0 reports `propext` and `Quot.sound` for `local_iff`.
