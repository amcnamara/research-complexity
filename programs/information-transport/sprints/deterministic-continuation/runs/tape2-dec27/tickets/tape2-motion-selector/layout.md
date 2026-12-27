# A linear one-head layout and its remaining gate test

**MOTION · candidate on [update](../../../../../../OBLIGATIONS.md).** The repeated law admits linear verification of the **entire** layout on one blank work tape, even without a supplied length. The outstanding cost is deciding whether the short table before padding lies in a narrow interval of circuit sizes. The exact pair of verdicts on every layout is equivalent to interval membership. There is a difference in resources between the sufficient compact test and the necessary compact test below.

## Input and compact instance

Use the [fixed switch experiment](switch.md#fixed-pair-of-actual-inputs) at every fixed rational $`0\lt\mu\lt1/8`$. The displayed row law remains uniform in $A$ and $u$ with the core choices fixed before any machine. Let $j$ be [SOURCE's integer](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#many-exact-cores-with-a-prescribed-ending), so $`j=\lceil\log_2 t\rceil+r+4`$, $`m=t2^r`$. Write

```math
D_0=2^{j+1},\qquad 32m\le D_0\lt64m,\qquad 0\le p\le j+2 .
```

Here $p$ counts the consecutive fresh conjuncts above the low $`j+1`$ bits, using the [point-edit estimate](https://github.com/amcnamara/research-complexity/blob/411a536e95d630e248df0833f01a49d38fcb0621/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/price.md#more-copies-in-the-very-same-placement). For the soundness test take **any nonconstant** $`D_0`$-bit truth table $G$ and let $`g(z)`$ be $G$ on the low bits ANDed with those $p$ variables, ignoring higher bits. For the displayed inputs only, $G$ is the actual predecessor in SOURCE's walk and $`p=c-C(G)`$. Do not assume this equality when recognizing inputs. Both $p$ and the entire $G$ will be determined by the observed word.

The compact instance is $`(n,A,p,G)`$. Thresholds and all field lengths follow from $n$ using integer arithmetic and the fixed exponent. Define the predicate

```math
\mathcal I(n,p,G)=[c-p-2\le C(G)\le c-p+h].
\qquad (2)
```

Since $`C(g)=C(G)+p`$, [the switch calculation](switch.md#the-exact-test) implies that the two actual labels are YES on the match and NO on the fixed switch **if and only if** (2) holds. For one-sided use, the match only requires the upper bound to accept and the switch only requires the lower bound to reject. A common shortcut need only certify this interval. A tester may abstain. Its positive answers must be sound on every compact instance even when the body, pad count or selector were chosen adversarially. Neither endpoint alone suffices for the pair.

## A deterministic parser from blank

There is one fixed control for each schedule, one local work head on the initially blank integer line, a finite number of tracks on that tape, and a separate pausable forward input with permanent marker. No cut, clock, length, advice, random bits, support test or resets are available. All steps including holds count. On **every** compact instance expanded in either form, the following parsing procedure finishes in $`O(N)`$ steps from blank with the full compact tuple and the choice of form.

### Learn a period from the first one

Let $i$ be the zero-based index of the first one. Before it the input is recoverable by just counting zeros. A binary increment at a fixed origin followed by return travels a total of $`O(i+1)`$ since the sum of the trailing-one counts is at most $i$. A marker with no one is easy. Handle degenerate small indices by exact fallback.

On both forms the first one is in the first block, with $`H=0`$, $`D=0`$ and precisely the selected variables one. Indeed the lexicographically least satisfying $X$ has this form. Let $v$ be the least low address with $`g(v)=1`$. Then

```math
i=\mathrm{int}(X_{\min})\,2^d+v,\qquad L/8\le i\lt L/2 .
```

The first pair of $`X_{\min}`$ is 01 or 10. Thus, for $`r_0=1+\lfloor\log_2 i\rfloor`$ set $`Q=2^{r_0+2}`$. On these inputs $`Q\in\{L,2L\}`$. This computation does not know $L$. Importantly $`Q^2\le4N`$ and $Q$ divides $N$.

### Compare complete chunks while reading

Make a marked work interval of length $Q$ while holding the first one. A counter near the origin and one frontier mark suffice to extend it one cell at a time with at most $`O(Q^2)`$ work including all shuttles. Place the leading zeros and that one and complete the first chunk from the stream. Preserve it on one track. On a second track store each subsequent chunk, comparing with the first one during the same forward pass. Keep an equality flag. Each rewind costs $`O(Q)`$. Increment a count of chunks at the origin, using the same amortized binary method.

It is safe to discard a completed second-track chunk **only** if it equals the first chunk and a new bit follows. On a mismatch followed by a further bit, keep the mismatch, its position in the repetition count and that new held bit. Switch to unrestricted raw recovery. On a partial last chunk also keep its exact length and data. Before any such fallback every earlier discarded chunk is literally the first chunk, so an exact input is always available. Until the actual marker there is no decision about the intended length. If recovery is needed one can reconstruct these copies, append the remaining data and decide exhaustively at the actual length. That cost need not be linear. This exit never occurs on the two displayed forms or any other valid compact expansion. For these, every chunk other than possibly the last equals the first. The last is allowed to be arbitrary so far.

At a complete marker the first and last chunks and their count are a lossless representation of the whole word. The count yields the actual length and thus $n$. Require the parameter inequalities, sufficiently many chunks, and $`Q=L`$ or $`Q=2L`$. Any failure has the exact fallback. Earlier investment through cut I on a structured row was at most

```math
O\big(i+Q^2+(N/Q)Q+N\big)=O(N)
```

steps, including work while holding input bits. No lengthy computation on the marker is counted in this prefix bound.

### Verify the layout including every ignored coordinate

Decode $A$ from the bits of $i$ above the low $d$ bits. Check all pair conditions and the zero high and dummy fields. Take $`v=i\bmod 2^d`$. The first possible one in the padded core satisfies

```math
\lfloor v/D_0\rfloor=2^p-1 .
```

This determines $p$ uniquely, also at zero. Read $G$ as the whole $`D_0`$-bit page starting with the low field $`(2^p-1)D_0`$ in that first active $X$ row. Require nonconstancy. Check the entire first chunk against the ordinary expansion. Check the last chunk against both candidates, changing only its **last** $L$ positions for the switch. This also verifies the earlier half of a double-length chunk. Each earlier identical chunk is now validated by periodicity. The two cases cannot both pass since $G$ has a one and the selected variables differ. A malformed page, malformed field, or any unmatched bit falls back. Thus every successful parse names a genuine occurrence of the claimed form on every input, including tables outside the source.

Here is a conservative one-head bill. Keep the decoded data and counters near the left endpoint, with a distinguished mark on the chunk cell being checked. Copy the short page with at most $`O(QD_0)`$ travel. For each chunk position compute the expected bits at the origin by arithmetic on $`O(n)`$-bit fields and a direct scan of the page, costing $`O((1+D_0)\mathrm{poly}(n))`$ steps there. Carry a constant number of bits out to the marked cell in finite control, check both tracks, advance the mark once and return. No $n$-bit quantity is transported separately over distance $Q$ for each address. The total is

```math
O\big(Q^2+Q(1+D_0)\mathrm{poly}(n)\big)=O(N)
```

since $`D_0=O(N^\mu n)`$. Holds at the endmarker and all returns are included. The number of unit work moves and actual symbol changes are each bounded by this step count. The two large tracks occupy $`O(L)`$ cells on these forms before any further test. Keeping a complete raw input would not defeat the gate test.

## What the cost decision buys

Fix any sequence of mass targets $`\rho_n`$ under the original choice of selector and payload. All time constants must be uniform in $n$ and the row. Use the induced compact distribution with its actual $p,G$ even if the law is expensive to generate. No sampler is part of any reduction.

**Sufficiency on one work tape.** Suppose a fixed deterministic one-tape procedure on the already present compact tuple certifies (2) within $`O(N)`$ steps on mass at least $`\rho_n`$, is sound on every tuple and halts with a certificate or abstention on every tuple. It can use blank scratch and must count its actual head motion. Run it after the parser. Initialize its tape on a separate track from the saved representation, copying the compact tuple contiguously in $`O(N)`$. Give the parsed verdict on a certificate and run the unrestricted exact fallback otherwise. Only that last verdict is output. Each displayed pair in the success set now has at most a fixed multiple of $N$ earlier moves and **each** remaining time is $`O(N)`$. The compact test runs on one branch of a real computation and need never simulate both tables. The same argument works with separate sound upper and lower certifiers on their common fast set.

An ordinary fixed-number-of-tapes sound tester in $`O(\sqrt N)`$ steps on that mass suffices as well, provided it halts everywhere. Encode all simulated tracks and head marks in one interval. One full sweep reads the scanned symbols and another updates them and moves the marks with constant overhead, extending at the ends as needed. Over $t$ simulated steps this costs $`O((t+D_0+n)^2)`$ including initialization. This is a sufficient bound only.

**Necessity from one decider.** Conversely suppose a fixed exact full-domain decider meets the earlier move cap and both post-cut time bounds on joint mass $`\rho_n`$. Before the cut an interval with no head movement or input advance can only change the control and the currently scanned work symbol. With fixed alphabet and states, a repeated pair would loop forever. Thus $`O(N)`$ prefix moves and $`N-L`$ advances imply $`O(N)`$ total prefix steps, counting every hold. Both full runs on every fast row take $`O(N)`$ steps, with a single constant.

There is a uniform deterministic **fixed-number-of-tapes** sound tester of (2) in $`O(N)`$ steps on all compact inputs, certifying at least that mass. Generate the two table streams from the tuple, putting each on a separate tape if desired. Build its one ordinary block and one switched block by the same address calculation as above within $`O(N)`$. Copy the ordinary block repeatedly by forward sweeps and rewinds, counting repetitions at amortized constant cost, and append the indicated final block. Simulate the two actual runs separately with a sufficiently large constant times $N$ as timeout, using a separate binary countdown and one work tape for each simulation. The timer belongs to the testing algorithm. It is never supplied to the original decider. Certify only for two completed runs with the ordered verdicts YES and NO. By (1) this never falsely certifies any compact tuple, even with adversarial $p$ and $G$. It succeeds on every promised fast pair. A certificate can equivalently be checked by a circuit of size $`O(N^2)`$ by unrolling the bounded computation, without any additional advice.

This necessary test can depend on $A$, which is independent and uniform. Removing that parameter by averaging would give a choice depending on the length, with no uniform way provided to find it. Neither direction assumes that being in the source can itself be tested in linear time.

### Remaining distinction

The predicate is an exact **label** equivalence on the entire compact format. The resource implications above have different hypotheses. One cannot give the original work head a second head for free in the sufficient direction. Conversely the simulation that generates the repeated streams has used extra tapes. The input to the compact test has $`\Theta(S\log S)`$ bits and $`N=\Theta_\mu((D_0/\log D_0)^{1/\mu})`$. Thus the necessary test has a fixed polynomial budget on those inputs. Exhaustive enumeration of circuits of size $S$ has no such guarantee. The parser isolates this decision on the original mass without claiming that the polynomial-time certificate exists.
