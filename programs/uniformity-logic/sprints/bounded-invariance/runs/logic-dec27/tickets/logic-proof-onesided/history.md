# One selectable tautology does not ensure a sound competitor

Use the [same ordinary conventions](guards.md). Let $`f(x)=A(1x)`$ be the polynomial-time **filtered** output of a fixed source $A$ in $C$. In fact the following works for all $R$ sources or any fixed polynomial-time function into the same narrow negated CNFs with polynomially bounded indices. Denote membership in TAUT by $T$.

There is an effective, one-forward-head producer $`B_A`$, a polynomial length $N(m)$ and a polynomial-time writer $`J_A`$. For every word $x$ of length $m$ there are representations $z$ of length $N(m)$ containing $x$ in designated positions in its original order. The writer produces one such $z$. The following is a **strict** version of the requested asymmetry, including malformed histories at typed lengths.

```math
 T(B_A(1z))\qquad\Longleftrightarrow\qquad z=J_A(x)\ \land\ T(f(x)). \qquad (1)
```

The projection to $x$ is fixed independently of any guesses. In particular a refutation of the original implies refutability on **every** representation. If the original is a tautology, exactly one representation in this layout succeeds semantically. All histories have polynomial length and are available even when the original computation discarded a prefix. The gap can be zero throughout the auxiliary production.

## Proof of (1)

Compute $f$ with a deterministic ordinary machine $K$ that finishes with the filtered answer in a dedicated tape prefix followed by blanks. Include the entire original host. It may use polynomial space, including a table of crossing counts for a $C$ input and a copy of the original unfiltered output. No such table is kept by the forward producer.

Fix $`t=(m+2)^D`$ large enough for the computation, its full configurations in $t$ bits with all fixed overheads, and silent padding. Use $`N(m)=2t^2`$ and the [square layout](guards.md#two-tests-using-disjoint-pairs-of-bits) with adjacent configurations interleaved in each block. The initial row contains $x$ at specified old-bit positions. These may be read as a spatial presentation of the supplied proof with guesses inserted between data positions. Equivalently, use a fixed silent first step copying the initial row so that its two copies can be generated as each bit arrives. The remaining guesses may all follow the end of the supplied word. Thus at a split between two portions of $x$ only the producer state and the output interface need be shared. A path-writer can use the whole original word. Prefix and suffix choices on a guessed path need no extra communication.

Let $`J_A(x)`$ be the actual deterministic history, including the padding. Impose canonical encodings with deterministic choices and all unused bits fixed. For an arbitrary $z$ of this length the following tests together characterize that history.

1. **Local validity.** The initial row is right for the extracted $x$. Each pair is a step of $K$ or prescribed silent padding, preserving unscanned cells. All blocks are well formed, the endpoint is finished, and the final tape has the required format and bounds. A deterministic forward monitor checks these conditions as in [the paired comparison](guards.md#two-tests-using-disjoint-pairs-of-bits). It uses counters, state, positions, scanned symbols and writes, with no need for a row-sized store.
2. **Shared copies.** The new row of one pair is the old row of its successor. This is exactly $`D_{\mathrm{square}}`$. Its failure has a one-pass witness using $`O(\log(N+2))`$ bits. Guess a block before the last and a position within it, store the new bit, and require the next old bit there to disagree. Check the ranges. With no adjacent pair this branch cannot accept.

If both tests pass, induction from the initial row forces every configuration, including the final answer. The checks charge every actual move of $K$, which itself implements the original charges. To see the importance of the distinction, one can add a single bit of configuration initialized to zero and copied unchanged. Flipping both copies of that bit in one noninitial pair preserves all the local tests and breaks shared copies even on the constant-$`\tau`$ source.

Make a one-pass nondeterministic verification on $z$ accepting the disjunction of these three events.

- The local validity test fails.
- The shared-copy test fails.
- The final formula has a falsifying assignment.

For the last event parse the last new output track. For its inner CNF maintain the partial disjunction and accumulated conjunction, maximum variable index and values in the current window. Copy overlapping values, guess entering values and drop only names that can no longer occur. A jump beyond the window may initialize the whole new window. A successful walk through these values on a legal formula is one assignment to all its names, by [the window argument](../logic-proof-space/windows.md#two-kinds-of-description). Check completion and require all clauses true. This branch need be correct only on legal histories since either of the other branches already accepts an illegal history. Saturate counters and bound every loop even on malformed strings. The work is $`O_A(L(N)^2)`$ cells and time polynomial in $N$.

### Turning the bad-history test into a printed formula

Use a fixed polynomial number of internal steps per incoming bit, padding idle steps and keeping terminal flags. Explicit sweeps over work tracks and counters have fixed polynomial bounds, including initial setup and final flush. While holding the current input bit, write clauses for these updates, then advance monotonically. There is no need to guess the future input symbol in a configuration.

For clarity, encode work symbols, positions and finite control by one-hot variables in a row, of width $`O_A(L(N)^2)`$. Include a joint transition selector and a fixed phase schedule. Require exactly one in each field. Impose the initialization by units. For each row forbid a selected instruction inconsistent with the current state, the held input bit or any scanned symbol. Under the joint selector enforce the writes at the selected heads, unchanged symbols elsewhere, legal next positions and next state. Forbid out-of-bounds moves. Keep halts by identity steps and require acceptance at the padded end. All implications expand to ordinary clauses. An empty alternative can be encoded by contradictory units. Number fresh consecutive blocks of variables, with clauses for a step using only that row and its successor. This is the [bounded tableau construction](../logic-proof-rereads/rereads.md#from-r-to-all-eligible-languages) with the actual proof bit already available during the corresponding block.

The resulting CNF is satisfiable exactly for a bad history or a refutation of a genuine output. Negate it to get $`B_A(1z)`$. Polynomially nested index loops need only counters in the stated work bound. The retreat is less than twice the row width. All printed indices and formatting time fit a larger fixed polynomial. Choose the outer constants to avoid a host rejection of **any** emitted formula. Untyped lengths may print the fixed false $`\rho=\neg((X_0))`$ directly. The common branch and empty proof remain unchanged. This proves (1) without calling any predicate for truth. A polynomial-time writer need only run $K$ once on $x$ and serialize its rows. The construction ignores any auxiliary spatial lists beyond the supplied symbols, so it works as well on their verified presentations.

## What an unrestricted verifier can and cannot supply

For a class $D$ of original producers define a **restricted translation requirement**. There must be one total polynomial-time system $V$ onto TAUT. For every **sound** $A$ in $D$ there must be a polynomial-time writer which on each $x$ produces a $V$-proof of $`B_A(1J_A(x))`$. No obligation is imposed on the other inputs of $`B_A`$. This is a promise on the outputs to be translated, and $V$ itself must remain sound on **all** proofs.

**Claim.** For $D=C,Q,R$ respectively, this restricted requirement is equivalent to $P(D)$. The same equivalence holds with just existential proofs of polynomially bounded length substituted on **both** sides.

- From restricted translation, build one unrestricted system with the empty and common branches. On a custom frame containing $`A,x,y`$ and unary fuel compute $f(x)$, the canonical history and its exact auxiliary string. Release $f(x)$ only on exact equality of that string with $V(y)$. Timeout, invalid descriptions, malformed frames and mismatch give $`\tau`$. The entire computation is capped, so there is one polynomial bound on arbitrary frames. Soundness holds even on **unsound descriptions** by (1) and the soundness of $V$. In fact any checked successful representation linked to this $x$ would suffice by the forward implication about refutations. The canonical choice avoids searching for one. For each sound $A$ the promised writer supplies $y$. The translator measures the frame computation on these actual inputs and writes adequate fuel in polynomial time, copying the other branches.
- Conversely, given $P(D)$ use a new unrestricted system with the same frame convention, testing $`V(y)=f(x)`$ and releasing exactly $`B_A(1J_A(x))`$. On a match (1) ensures the released string is a tautology. The translator for $A$ supplies $y$ on $1x$. Both constructions use the complete branch for surjectivity and no procedure selecting translators.
- For length alone choose the existing short proof $y$ existentially and use the polynomial running time per fixed description to bound the frame and unary fuel. This gives no polynomial-time method for finding $y$.

In either direction the frame program must build the prescribed code for that description or verify every condition of the claimed representation. Trusting a supplied unrelated auxiliary string, or letting a failed local check count as a successful representation because its host returned $`\tau`$, could certify an arbitrary false source output via a proof of $`\tau`$. Always validate the link and include the branch tag. No translator for a globally unsound source is used.

**First missing implication.** $P(Q)$ promises translation only from **globally sound** competitors. The forward producer in (1) is in $Q$ by using coincident heads, yet it is unsound even when $f$ is constantly $`\tau`$. The extra bit example demonstrates this at genuine typed lengths. A common target on the promised history set for $C$ is precisely what is still missing. Giving the final verifier the whole input solves the release check, but supplies no short proof $y$ of the selected tautology and no program computing it.

There is a usable stronger hypothesis. Suppose every refutable original forces refutation on all successful joins, and for each sound source at least one **globally sound** $Q$ producer realizes the requisite auxiliary outputs on polynomial-time selectable representations. Require a uniform polynomial-per-description test that the supplied representation is linked to this source and enforces the refutation implication even on unsound descriptions, or use a fixed effective transformation with this property. Then compose its translator with the checked release above. For existentially short representations one gets only the length conclusion unless writing is supplied. The [exact spatial barrier](../logic-proof-cubic/split.md) imposes the stronger requirement of exactness on every represented pair, including all true outputs of unsound producers. Neither global soundness preservation alone nor the unrestricted release test requires that.

## Finite tests and promise guards

For a fixed $A$, finite soundness through $n$ is equivalent to

```math
 \forall m\le n\ \forall x\in\{0,1\}^m\ \exists z\text{ representing }x\quad T(B_A(1z)).
```

The existential choice here can even be replaced by the deterministic $`J_A(x)`$. Finite soundness of the auxiliary **producer** would quantify over every $z$. These assertions disagree already on the extra bit example. No use of the identical $`H_3`$ inspections for $C,Q$ bridges this change.

For any fixed test $D$ of [the guard comparison](guards.md), translating forward producers that are sound only on inputs passing $D$, with translation required only there and on fixed branches, is exactly $P(F[D])$. To see this, send the failed inputs to the empty proof by checking $D$ during translation. Conversely restrict the guaranteed translator to passing inputs. The same applies to length. Thus permitting an arbitrary external input restriction in place of the missing promise would already include $`P(R)`$ by the fixed square matching alone. The [reread characterization](../logic-proof-rereads/rereads.md#an-ordinary-characterization-of-actual-translation) identifies the ordinary $P(R)$ with p-optimality for its specific padded language. Neither the one-sided guarantee nor a successful release check proves that stronger assertion.
