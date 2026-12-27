# Two forward heads with cubic gap fit a logarithmic crossing budget

**PROOF · candidate theorem.** Keep the [logarithmic crossing class](../logic-proof-logcross/logcross.md#conventions) $C$ at `8627d01fc3c12ba8393d468b09c9858f52a77487`. In the [two-head model](../logic-proof-heads/compiler.md#scope-and-answers) at `5b96ec44e5187fe6bc0bb1149ad25057889f4b44` replace just the gap cap by $`L(m)^3`$ and call the resulting class $Q$. There is an effective compiler from $Q$ to $C$ with crossing coefficient **one**, even on malformed proofs. It doubles the custom length. For every source $A$, sound or unsound, the compiled producer $B$ has a polynomial-time proof map $J$ satisfying

```math
 B(J(z))=A(z)\quad\text{for every full proof }z.
```

It fixes empty and common proofs. At custom length $2m$, the only outputs are genuine outputs at source length $m$ and possibly $`\tau`$. All odd custom lengths give $`\tau`$. Every surviving certificate identifies a single immutable source word.

## Precise costs

On the empty proof return $`\tau=\neg((X_0)\land(\neg X_0))`$. On $0x$ return $G(x)$ for the [fixed truth-table padded surjection](../logic-proof/sparse.md#source-and-costs) onto TAUT. On $1x$ use the deterministic producer with separate read-only binary length track, $`m=|x|`$. With positive integers $a,h,k$ in the description set

```math
 L(m)=\lceil\log_2(m+2)\rceil,\qquad q=a(m+2)^h,\qquad w=kL(m)^2.
```

Count $q$ steps, allowing a last-step halt, $w$ visited cells **per work tape** including origin and final moves, and at most one appended output bit per step, without readback. Require the fixed flat negated CNF with nonempty list of nonempty clauses, canonical indices $`0\le j\lt q`$, running maximum $H$ with $`H\lt j+w`$ at each occurrence. A fault, timeout, invalid description, malformed result or bound violation discards the entire custom output to $`\tau`$.

Positions run from left marker zero through data cells $`1,\ldots,m`$ to right marker $m+1$. Heads start left. In $Q$ the two named heads read the same proof, each staying or moving one position right with clipping. Steps are simultaneous. Charge absolute position difference at **every** configuration through halt. In $C$ one two-way proof head may cross each cut between adjacent positions at most $`bL(m)`$ times in both directions combined, including marker cuts and final moves. The integer $`b\ge1`$ is part of the description. All producer resources are per fixed description.

## The certificate

Put $`\ell=L(m)`$. Give each head a register for its current symbol, initially the left marker. Compute a step from both **old** registers. Determine both proposed clipped positions before filling either register. On entering a data cell for the first time with a given head, consume a bit and install it as the new symbol. There is no bit for a stay or a marker. Resolve simultaneous data arrivals in fixed head order, even when they enter the same cell. Both symbols are installed before the next source step. A terminal legal step still makes its arrivals.

Simulate the producer and its original host together, with $m$ on the virtual length track. A streaming parser can detect all syntax and name errors using finite control and counters bounded by the polynomial clock, saturating an oversized number. Fix a deterministic convention for faults. For example, reject a step proposing an illegal gap or exceeding a work bound before making its arrivals. On a later detected error retain the last legal positions. On any failure remember the fallback decision, even after a long valid prefix. An invalid description starts in failure.

After the decision, including a successful halt, advance both heads right together, clipped at the marker, until both are there. These dummy moves cannot increase the gap. This completes the entries for *every* data cell on *each* named head, including cells whose symbols the producer never uses. Hence exactly $2m$ bits suffice, independently of all decisions made from those bits.

To write $`J(1x)`$, write the branch bit and run this procedure using $x$ for both heads. Append the source bit on each data arrival. It takes polynomial time for fixed $A$. In the reverse direction, on any binary string of even custom length $N=2m$, the same procedure driven by its bits gives two projections $`x^{(1)},x^{(2)}`$ in increasing cell order. Each has length $m$ even on contradictory data. Replay is deterministic because comparisons between projections have no influence on the virtual machine. If the projections agree on a word $x$, induction over the simultaneous steps and dummy moves now gives exactly the certificate written from $x$. In particular $J$ is injective. Guessing independent answers for coincident reads would lose this implication.

## Comparing the projections

For $`m\ge2`$ use $`r=\lceil\ell/4\rceil`$ dry forward sweeps, checking one residue modulo $r$ per sweep. On each sweep start the entire source simulation afresh. Number the data positions from zero for this check. At each instant let $i,j$ be the counts of data entries already consumed by the two heads. Between source steps they equal the positions clipped to $m$. While splitting a simultaneous move, the difference in counts can be larger by at most one. The pending indices are thus precisely

```math
 [\min(i,j),\max(i,j))\qquad\text{with length at most }\ell^3+1.
```

Keep one queue of **bits** for just the pending indices in this sweep's residue, in increasing order. Its owner is the current leader. The counts give both membership and order without address fields per bit.

- When the advancing head has count at least the other's, the new index is at the end. Append its bit if selected.
- When behind, it takes the first pending index. If selected, compare with and remove the front bit. A mismatch rejects the entire proof. With equal counts the queue is empty, so a change of leader requires no transfer.

The invariant is that all selected doubly seen indices agree and the queue stores exactly the indicated restriction of the longer prefix. This includes a head waiting indefinitely at a marker. The queue needs at most $`\lceil(\ell^3+1)/r\rceil\le4\ell^2+1`$ bits since each interval of $r$ consecutive indices contributes just one. Moving a packed queue by shifting costs polynomial time. [Queue.lean](Queue.lean) checks both update identities, equality from the residue tests and the two budget inequalities.

After the dry sweeps match, the projections agree everywhere. Only now make one more forward replay to emit the genuine output if legal. If the recorded decision is fallback, print $`\tau`$ directly. On a comparison failure or odd length also print $`\tau`$ directly. No prefix ever needs retraction. For $m=0,1$ take the entire certificate in one forward scan into finite control and perform all subsequent operations internally.

## Every cut, even on failure

Reset work within the same prefixes between sweeps. The source simulation uses $`O_A(\ell^2)`$ cells per tape, including its visited extents, the virtual length track, both positions, syntax and clock. Together with the queue this fits a larger fixed squared-logarithmic coefficient at length $N$. The output limits can likewise dominate the original ones and the fixed fallback. A fixed polynomial covers the sweeps, returns, parser, work resets and printing.

Even a complete execution has at most $r+1$ forward sweeps and $r$ returns. Each crosses **each** cut at most once. Boundary positioning, length processing and halting need no further proof moves. Early rejection may stop stationary anywhere. For $`m\ge2`$ we have

```math
 2r+1\le L(2m)
```

since $`L(2m)\ge\max(3,\ell)`$ and $`\ell\ge2`$. The tiny cases cost at most one crossing per cut. These bounds apply to the compiled raw machine, including all verification and all malformed certificates. The only discard it needs to model is the source's prescribed behavior.
