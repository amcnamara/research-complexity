# Exact source times at unit distance

CLOCK · [clock](../../../../../../OBLIGATIONS.md) · conditional application to the sparse question

**Claim.** For each fixed binary deterministic one-way two-head automaton, a fixed blank one-sided multitape machine can have, at **time $m$ itself**, one accepting history per word of length $m$ passing acceptance and the unit external test. The forward size map for this particular source is the identity, with the original automaton as verifier. Consequently *any* example with an infinite eligible length set containing no infinite progression automatically has an exact injective clock for a nonperiodic source. No general compilation from blank machines follows. There is no source space hypothesis here.

Count indexed joint transitions including stays. An accepting stop costs zero transitions. We allow a stop at time zero as well as a choice to continue. For just the nonperiodic implication one can remove a finite initial length set on both sides, so no initial stop is necessary.

## A linear-time computation on a binary size

Given a canonical binary length $m$, first make exactly $m$ binary choices, writing the same bits onto two tapes. A descending binary counter suffices. In the decrement from $i$ to $i-1$ touch the initial zero bits, the first one and the same cells on return to the low end. Maintain a high mark and detect zero at the last decrement. The total number of initial zeros over the process is $`\sum_{j\ge1}\lfloor m/2^j\rfloor\le m`$. Supply the markers, rewind the copies, and simulate one head per copy on the fixed word.

Prepare a separate tape with its origin marked and a fence at distance $`L(m)+1`$, using the bit length of $`m+1`$. The head position on this tape is the current absolute gap and a finite sign records head order. Each update takes constant work because a move changes displacement by at most one. Test the fence on arrival before granting a halt. Count clipped moves as stays. Reject whenever the state repeats without an intervening actual move. Between actual moves there are at most a fixed number of such steps to check, and there are at most $`2(m+1)`$ actual moves counted by head. The total time bound is an effective $`K(m+1)`$, including the short binary arithmetic. The $m$ choices include every unread suffix by construction.

## Fitting exactly the desired number of ticks

Use the [literal return timer](../logic-clock-count/literal.md) at `843fa70730832fd2cb083357f68532803c49bb9a` with depth one. Here its positive seed is denoted by $`n\ge2`$. The marker, build and first restore cost $`7n+4`$. The drain and last restore cost $`7n+3`$. In brief, the cost per increment or matching decrement is five plus twice the number of trailing zeros of the larger operand, less two on a power of two. Twice the number of digits plus twice the number of ones changes on increment by seven minus that cost. Each restore costs the final potential plus three. This is the cancellation checked by [Literal.lean](../logic-clock-count/Literal.lean).

At the initial marker transition also choose $`0\le r\lt14`$ and hold it. Add exactly $r$ forced stays after the final restore. Thus

```math
m=14n+7+r .
```

Every $`m\ge35`$ has exactly one representation. Run the linear computation in parallel with the drain and last restore, supplying a separate binary copy of $n$ prepared by setup. Conversion to $m$ is included in the computation. Latch its answer and wait deterministically. The only possible accepting transition enters the stopping state on the last timer tick including the added stays.

To check the speed constant directly, pack each simulated work tape into blocks of $B$ cells. In a batch of $B$ simulated steps only the current block and its two neighbors can be visited. Start and end at the respective current blocks, with the offsets in control. Scan the three blocks into control, choose one indexed valid batch trajectory on that data, write the three blocks back and end at the new block. Use an origin tag for a missing left neighbor and idle steps after halting. These are bounded excursions of at most 20 physical ticks per batch independent of $B$, on the fixed product of tapes. The single choice among batch trajectories keeps every original sequence of choices even if the effects coincide. Unwritten cells represent blocks of blanks. Packing the short initial numeral costs at most $`O_B((1+\log_2(m+2))^2)`$ extra ticks by direct scans and grouping, including binary conversion. Choose $B$ so that $`20K/B\lt1/8`$, then a computable threshold beyond which the packed simulation fits in $`7n+3`$ ticks. The extra tapes and finite tables depend only on the automaton.

Handle the remaining finitely many lengths by separate fixed paths of exactly those lengths, one per eligible word. Suppress the timer for those lengths by counting the seed increments in finite control up to the threshold and comparing the residue. At zero there is at most one passing word. All nonzero choices of a small path or timer can be made on their respective first transitions. Infinite builds never accept. This proves the claim with the actual time, including initialization, terminal motion and all waiting. It is a hand proof. Its use of linear simulation and packing is independent of the polynomial-time, space-restricted guarantees in the [earlier return](../logic-clock-count/return.md).
