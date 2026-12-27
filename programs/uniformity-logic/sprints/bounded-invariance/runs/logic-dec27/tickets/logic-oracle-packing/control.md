# Same number of point windows, a realizable transfer

For every sufficiently large $k$ let $`Y=2^k`$ and $`W=2^{\lfloor k/2\rfloor}`$. Use $`s(y)=0`$ on one interior bin $`[a_k,a_k+W)`$ of the regular partition of $`[Y,2Y)`$ and $s(y)=y$ elsewhere. These are the same widths, positions allowed and numbers of point windows as in [the obstruction](obstruction.md). The bin may jump sharply between blocks.

**Sufficient condition.** Suppose on the levels $`k=4r+32`$ for all large integers $r$ there is a fixed ordinary nondeterministic verifier on $`(1^k,a)`$, with $a$ a binary candidate for the bin start. No false candidate can be accepted. The right one has an accepting path of length at most $`K2^k`$ for a fixed constant $K$. For the exterior inspector, the bin must be findable in deterministic polynomial time in unary $Y$ by the caller. Every unary polynomial-time radius of this form has that property, by scanning the block. Then the implication holds at every oracle. In fact a single call suffices.

Thus ordinary nondeterministic **linear** time on unary inputs to recognize the selected points is sufficient here. From the candidate, check alignment and range, generate the corresponding unary string and test membership. Only a bin start can pass among the aligned candidates. A simple deterministic example takes $`a_k=Y+W`$ or $`a_k=2Y-2W`$ according as $`\lfloor k/4\rfloor`$ is even or odd. There is no assumption that the selected bin stays near one end.

## Fitting a verification into a preset wait

Use the [corrected recurrence](correction.md) at fixed degree four. Initialize its counters and an auxiliary unary tape, then simulate the original branch in two steps per transition including query writes and separate replies. On acceptance at $t$ start the degree-four routine. The elapsed time at its exit is exactly
```math
F_4(t)=7+2t+R_4(t+6).
```
Take $`r=\lfloor\log_2(t+1)\rfloor`$ and $`k=4r+32`$. The routine lasts at least $`3(t+6)^4\ge3Y/2^{32}`$ steps. The entire elapsed time satisfies $`F_4(t)\le 6(t+6)^4\le6\cdot6^4\cdot 2^{4r}\lt Y/2`$.

In parallel with the routine, on disjoint tapes, convert the unary count to binary, obtain $r,k$, guess $a$ and run the verifier. Retain $t,r,k,a$ separately. Success idles for the rest of the routine. All other paths fail if still unverified at the exit. Each step uses the product of the timer and work transitions, with stationary moves on idle tapes. There are no new oracle operations here.

For $`o(Y)`$ verification this fits immediately, since conversion and preparation cost $`O((t+2)^2)`$. For the stated $`O(Y)`$ bound, the following constant speedup on the **ordinary verifier alone** makes the same proof work.

* Group each verifier tape into blocks of $L$ symbols, with a fixed number of parallel physical tracks encoding a block and a flag for the first block. Keep the offset of each simulated head in the finite control. Prepare the $`O(k)`$ input symbols in this representation in $`O_L((k+1)^2)`$ steps.
* In each group read the current block and its neighbors on each tape into the finite control. In $L$ transitions starting in that block, the verifier can access only these three blocks. A single nondeterministic control choice selects a legal trace of $L$ steps or one halting earlier. Its possible effects and destinations form an explicit finite list. Update these same blocks and leave each head on its new block. For the first block omit the unavailable left neighbor and respect the one-sided boundary.
* Reading by a sweep out and back, selecting the trace, and writing by another sweep out and back with a final move take at most 20 transitions, independently of $L$. Perform all tape sweeps in parallel. Blank blocks use blank tracks. This uses the explicit finite transition-list model with no bound on the number of choices beyond finiteness. The potentially large table is fixed. No query can be compressed this way in the charged oracle simulation, which is kept separate.

Choose the fixed integer $L$ so $`20K/L\lt2^{-32}`$. The successful verification costs at most $`20\lceil KY/L\rceil`$ steps after preparation. For all sufficiently large $t$ a successful path fits inside the timer. Nothing requires the verifier to compute its own elapsed time.

## Subtract the elapsed time once

Let $`i=t+1-2^r`$, $`D=W/2^{r+1}=2^{r+15}`$. Use
```math
H(t)=a_k+iD,\qquad Q(t)=H(t)+D/2 .
```
The block uses $`2^r`$ consecutive slots. Every displayed query is in its bin. Within a block the target difference is $D$. At the transition to the next used block the difference is larger still. Thus $`Q(t)-H(t)=D/2`$ and $`H(t+1)-Q(t)\ge D/2`$. Both margins are at least a positive constant times $t+1$.

After the timer exits compute $`H(t)-F_4(t)`$ in binary. This is positive, and all operands have $`O(\log(t+2))`$ bits. The fixed-degree operations and moving the result to a fresh counter take $`\mathrm{polylog}(t+2)`$ steps. Use the [charged binary wait](realization.md#paying-for-an-actual-wait) on that difference, with error $`O(\log(t+2))`$. No other work tape needs rewinding after the timer exits. Each successful extension now finishes at $H(t)$ up to a polylogarithmic error, even if finding the bin took far longer than the spacing $D$.

For the finitely many small $t$ before these estimates apply, a saturated counter in finite control can redirect simulated acceptances directly to acceptance. For large enough $n$ all such finite times fall below $Q(n)$. For later $t$, the error fits strictly inside the margins at $t$ and $t-1$. By monotonicity of the queries every original acceptance at $`t\le n`$ has an extension before $Q(n)$, and all extensions of times $`t\gt n`$ finish after $Q(n)$. Empty sources remain empty.

The caller computes $Q(n)$ from the bin in the block with $`Y=O((n+1)^4)`$ and uses a single call with zero radius at that point. Direct search handles the fixed prefix of small $n$. The source is independent of $n$, so the [same exponent accounting](realization.md#one-exterior-call) applies. In particular the cost of producing the product table is a computable function of the description.

## Consequences for the two examples

* For the [deterministic obstruction](obstruction.md) with truncation exponent $a=2$, there can be no **deterministic finder** outputting the binary start on input $1^k$ in time $`O(2^k)`$ for all sufficiently large aligned levels. Otherwise use its output directly without guessing in the parallel routine. To simulate a block-compressed output tape, return to its origin by at most one block per simulated group and read out its $`O(k)`$ output symbols, increasing the fixed speedup factor as needed. The resulting deterministic wait gives a single separating time map with deterministic quadratic truncation, contradicting the obstruction. This argument concerns finding a bin, since testing one proposed point deterministically need not locate it cheaply.
* In the [conditional construction](conditional.md), the caller can find the bin even **before** putting its radius in unary polynomial time. At the constructed oracle use the dummy accepting row on all horizons strictly between $Y$ and $2Y$. Only the selected bin returns yes. This costs polynomial time in $Y$, including address writes. Consequently the higher-complexity bin choice there unconditionally has **no** ordinary verifier of the stated type for all sufficiently large aligned levels. Such a verifier would give an everywhere clock at that very oracle. This consequence uses the sparse diagonal and the parallel timer, independently of any ordinary class equality.
