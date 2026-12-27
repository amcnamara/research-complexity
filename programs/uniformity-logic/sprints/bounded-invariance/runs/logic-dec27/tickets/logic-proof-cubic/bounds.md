# Two quantitative tests for direct translation

Use [the same conventions](compiler.md#precise-costs). Require the target itself to obey the stated restrictions and to be globally sound. Count **full** proof length, with the initial branch bit. Neither lower bound requires a uniform proof selector.

## The reverse direction costs exponential in a cube root

At $`n=2^r`$, $`r\ge1`$, use the [two-sweep example and output-cut bound](../logic-proof-heads/outputs.md#a-formula-with-a-cut-in-the-middle) at `5b96ec44e5187fe6bc0bb1149ad25057889f4b44`. A sound producer in $C$ maps $1x$ for $`|x|=n`$ to $`F_n(x,x)`$, returning $`\tau`$ at other custom lengths. In $`F_n(x,y)`$ the negated CNF has three groups. With index $I$ of $r$ bits and a bit $Z$, the first prints $`(I\ne i)\lor[Z=x_i]`$ in increasing index order, the next $`(I\ne i)\lor[Z=1-y_i]`$ in decreasing order. Each index test expands to its mismatch literals. Last come $n$ fresh increasing tautological clauses. The chosen index witnesses satisfiability precisely on a mismatch, so the formula is a tautology exactly on the diagonal. Printing uses at most two crossings at each cut. The last group forces at least $`2^n`$ padding bits in the common branch.

Fix any sound $Q$ target $E$. For $`1\le s\lt 2^n`$ at most

```math
 2^{L(s)^3+c_E L(s)^2}
```

diagonal labels have $E$-proofs of length at most $s$. Indeed, record the successful custom configuration immediately after group one, including elapsed time, length, parser, work, heads and the proof interval between the two heads **including both endpoints**. This costs one bit per gap position plus $`O_E(L(s)^2)`$ bits. Matched records allow joining the first proof through the farther head to the rest of the second proof. Both future heads see exactly the second word. All tests survive, including the terminal gap, syntax and names. Unequal labels would release a false mixed formula. The records are therefore distinct.

Write $`u=n^{1/3}`$. For a sufficiently large constant $K$ depending on $E$, at $`s=\lfloor 2^{u-K}\rfloor`$ we have $`L(s)\le u-K+2`$ and the exponent above is at most $`n-\Omega_E(u^2)`$. Thus **almost every** label needs $`\Omega_E(2^{n^{1/3}})`$ proof bits. This rules out even polynomial length, hence polynomial-time maps into any such target.

### Matching upper bound for all crossing producers

For any fixed source in $C$ and custom length $m$, set

```math
 R=(m+2)(q+1)+1,\qquad M(m)=2^{\lceil m^{1/3}\rceil}+(R+1)m.
```

For $`m\ge1`$, $M$ is strictly increasing, has order $`2^{m^{1/3}}`$ and $`L(M)^3\ge m`$. Reserve length one separately for $m=0$ and hardwire its unique result. For positive lengths check membership and invert on the binary track by bounded search with saturating arithmetic. For example, reject a trial as soon as a summand is too large, comparing the exponent to the input bit length before forming the power. The proof map writes zeros followed by $R+1$ copies of $x$, using time polynomial in the padded length. It fixes the two other branches.

The $Q$ target checks the zero prefix with both heads together. It offsets one head by $m$ and reads adjacent copies synchronously. During the next $R$ rows the trailing head supplies one whole word per row and the other compares pointwise to the following row. Every input, including a failed one, respects the gap even during setup and at halt. Equality propagates along the entire row list. On any disagreement stop moving and fail. If any output was already printed, use a stationary silent timeout so the prescribed host discards it.

Use the first $m+1$ batches of $q+1$ rows to replay the original producer from scratch once per cut. One row suffices for a step, by selecting the bit at the simulated position or using its marker, then finishing the row. Use spare rows without a simulated step after an early stop. Check the indicated cut count including the final move, and all other original limits, syntax and clock. There is no need to store a table of cut counts. The last batch replays to print, or prints $`\tau`$ for a failed original. One spare comparison row remains. Complete all comparisons before successful halt. The original work, counters and simulated tape positions fit $`O(L(M)^2)`$ per tape. Choose the outer clock and name constants to dominate all costs including waiting on rows during successful runs. The only intentional outer timeout is for discarding a failed certificate. Neither that failure nor printing requires another proof move. Thus the bound is tight up to a constant factor in length in the worst case, with no claim that the upper map runs in polynomial time in $m$.

## Logarithmically many crossings can be necessary

The other direction has a different obstruction. A short target proof need not lay out its data in source order. We first locate two separated visits in **whatever** layout it uses.

### A single sound cubic-gap source

Use custom lengths $`m=2^d`$ for all sufficiently large integers $d$. Let $k$ be the largest power of two at most $`d^3`$, and $T$ the least power of two at least $`d^2`$. A proof consists of $`m-Tk`$ zeros followed by $T$ successive $k$-bit labels $`v_0,\ldots,v_{T-1}`$. Take the threshold large enough for the padding, with $`T\ge2`$. At other lengths return $`\tau`$.

For any labels define a negated CNF with binary indices $A,B$ for the blocks, $I$ for a bit, and one bit $Z$. Give these variables consecutive low names. In block $j$, for each $`0\le i\lt k`$ in order print the two clauses

```math
 (A\ne j)\lor(I\ne i)\lor[Z=v_{j,i}],\qquad (B\ne j)\lor(I\ne i)\lor[Z=1-v_{j,i}].
```

Finish with $k$ tautological clauses on fresh increasing variables. Each index ranges over exactly its required domain. The inner clauses can all hold iff two labels differ at some bit. Every equal-label output is distinct, differs from $`\tau`$, and costs at least $`2^k`$ bits via the common branch. The name retreat is $`O(\log d)`$ before the fresh names.

A producer in $Q$ checks padding with both heads. The leader reads and prints block zero while the other waits. For all later blocks print from the leader while comparing to the predecessor at distance $k$ with the other head. Stay on the current symbols during formatting. Start both at the first label bit and end the first block by advancing the leader to the next block. This costs at most $`k\le L(m)^3`$ gap. On a mismatch use the same stationary discard as above. Thus equal labels yield the prescribed output for every one of the $`2^k`$ labels, with logarithmic work and polynomial time. Unequal proofs cannot yield a false formula.

### Counting accessible labels

Fix a sound one-head target $E$ with the same work, names, clock, fallback and branches. Let $`N(m,s,h)`$ count the equal-label outputs with a proof of length at most $s$ whose successful run has at most $h$ crossings at **each** cut. It suffices to assume a per-cut host bound as in $C$, or unrestricted rereads with this count imposed just on the chosen runs. For $`1\le s\lt 2^k`$ and $`2h\lt T`$,

```math
 N(m,s,h)\ \le\ 2^{c_E(h+1)(L(s)^2+L(m))}.\qquad (1)
```

Choose one witnessing proof for each reachable label. All must be successful custom runs. Split the timed output into the $T$ blocks. For each take the step interval from the first through the last bit of that block, including intervening silent steps. Its spatial span is the closed range of proof positions before and after the steps. These step intervals are disjoint.

1. If any span is a single cell, record the starting configuration for that block, its proof symbol, the block number and the step interval. Determinism with fixed length forces all its printed bits. This gives the label.
2. Otherwise there must be two disjoint spatial spans. If every pair intersected, all would contain the greatest left endpoint. Every nontrivial span through this cell uses at least one of the two incident cuts, even for a cell at a marker where only one cut exists. Disjoint step intervals then give $`T\le2h`$. [Blocks.lean](Blocks.lean) checks this interval argument.

For the second case choose one separating proof cut. Record length, cut, which blocks are wholly left and wholly right (one of each), their step intervals, and the chronological list of **all** cut crossings including direction, time and post-step configuration. Include the final time. The configuration includes work and visited extents, positions, length-track state, elapsed time, emitted length, and the streaming syntax and name checks. There is no access to prior output. Also include the state of a deterministic monitor checking membership in the template above with **arbitrary** labels. It counts blocks, indices, punctuation and position inside a literal, remembering the first sign until its mate is checked. This uses $`O(L(m)+L(s))`$ bits. The monitor also checks the tail. It never stores a label or tests equality between blocks. It handles a cut in the middle of a signed literal. All fields, including the choice of case, fit (1) in fixed widths, padding the list if necessary.

Given equal records, use the left portion of the first proof and the right portion of the second proof. At the start and after every crossing the appropriate run resumes with its own symbol and the recorded configuration. A crossing step reads the departure cell. Thus induction over the crossings gives exactly the two sets of side excursions, with common chronology and compatible monitor states. All other cut counts are inherited from their own side, the separating count is unchanged, and all host tests pass including the last move. The distinguished left block is intact from the first run and the right block intact from the second. The monitor guarantees a complete template. If the two labels differ, this is a false released formula, contrary to soundness. This proves (1).

### Scales

For any fixed polynomial bound $`s\le(m+2)^D`$, choose $`h=\lfloor\delta d\rfloor`$ with $`\delta\gt0`$ sufficiently small depending on $E,D$. Then $`2h\lt T`$ and the exponent in (1) is at most $k/2$ for large $d$. Except for a fraction at most $`2^{-k/2}`$, every short proof must spend $`\Omega_{E,D}(\log m)`$ crossings at some cut. This matches the order of the [compiler](compiler.md). Even unrestricted proof selection cannot replace the logarithmic bound by a sublogarithmic one.

For **constant** $h$ the same count gives a lower bound $`2^{\Omega_{E,h}(L(m)^{3/2})}`$ on length for almost all labels, taking $`s=\lfloor 2^{\epsilon d^{3/2}}\rfloor`$ for small enough $`\epsilon\gt0`$. The order in the exponent is attainable for every $Q$ source with one forward scan. Pad to $`m+2^{\lceil\sqrt{L(m)^3}\rceil}`$, an invertible strictly increasing length. Check the zero prefix and simulate both heads from a packed interval of at most $`L(m)^3+1`$ bits. Scan new bits only when the farther position advances, dropping the left endpoint when both heads leave it. The padded squared-logarithmic budget holds the interval. Original violations give $`\tau`$ by stationary discard if necessary. All these simulation bounds concern **exact strings**. They impose no access restriction on the common target in the translation question.
