# The same cells across every interior cut

**REUSE, opening result.** The [opening claim](../../../../../../BASELINE.md) holds. This gives a transition-level version of the argument at `3c32e551bd1595a00fc53e8e98e5f788be85a09d` in `programs/information-transport/BASELINE.md`. The general observation below will let us vary the language while holding the cut matrices fixed. The separate review assignment concerns only the original claim.

## Matrices

Take $`m\ge 1`$, $`k\ge 3`$, header $`1^m0`$, length $`N=m+1+km`$ and binary data. Write the data as $`x\,u(x)\,v(x)`$ where $`x`$ has length $`m`$, $`u(x)`$ has length $`(k-2)m`$ and $`v`$ permutes the binary strings of length $`m`$. No assumption on computing these maps is needed here. The alternating family uses the reversal of $`x`$ at even block numbers and $`x`$ at odd ones, counting from one.

A cut after $`j`$ data bits, with the header fixed, has all $`j`$-bit data prefixes as rows. Its columns are the possible strings of length $`km-j`$. A one means the concatenation with that header belongs to the language. The first zero determines $`m`$ and $`N`$ then determines $`k`$. Thus taking the union over parameters creates no extra ones.

* For $`m\le j\le (k-1)m`$, a live row contains the whole first block. This fixes the seed and the entire word. A live column contains the whole last block and also fixes the seed. Pairing both lists by seed gives an identity of order $`2^m`$ with all remaining entries zero. This includes cuts through the middle of a block. There are exactly $`2^m`$ distinct nonempty residuals, all singletons.
* For $`0\le j\lt m`$, each row has $`2^{m-j}`$ ones and the row supports are disjoint because the last block is intact. For $`(k-1)m\lt j\le km`$, every column has $`2^{m-(km-j)}`$ ones and the column supports are disjoint by the first block. In both cases the nonempty residual count is $`2^{\min(j,km-j)}`$.

Consequently **even the matrices themselves agree up to independent row and column permutations at each cut** for all choices of $`u,v`$ above. No compatibility of these permutations between cuts follows. From a fixed extendible prefix at cut $`i`$, the number of distinct nonempty residuals reachable at cut $`j\ge i`$ is also independent of the choice when $`i\ge m`$ or $`j\le (k-1)m`$. It is one in the first case and $`2^{\min(j,m)-\min(i,m)}`$ in the second. When an interval starts within the first block and ends within the last, the number may depend on $`v`$.

## A total machine for alternation

The [transition function](scan.py) sees only finite control, the current input bit or end marker, and the current symbol on one initially blank two-way work tape. No length is supplied. Each step writes one symbol, moves the work head at most one cell and pauses or advances the input. The last step gives one answer on the end marker. A failure consumes the remaining input in a rejecting state.

1. Write the left sentinel and move right, with input stationary. Each initial one leaves one blank and advances both heads. Require at least one such one and the following zero. On that zero put the right sentinel just beyond the blanks, advance input and move left. Rewind across the blanks with input stationary, then step right off the left sentinel.
2. Start toward the right with zero completed blocks. A data step fills one slot during the first sweep or checks that slot thereafter, advances input and moves one work cell in the current direction. A mismatch enters the rejecting state.
3. Handle either sentinel **before** testing for end of input. Increment the completed count saturated at three, reverse direction, move one cell inward with input paused and mark the new block fresh. Every data step clears freshness. Away from a sentinel accept at end precisely when fresh with saturated count three.

After the first complete block, the cells between sentinels are exactly $`x`$, unchanged through all later sweeps. Induction on complete sweeps gives the required order even for $`m=1`$, where every data step reaches a sentinel. Thus a missing header or delimiter, an empty header, an incomplete last block, fewer than three blocks or a wrong bit cannot pass. An extension by another full matching block must pass.

For actual length $`n`$, a failed header costs $`n+2`$ steps. With a valid header and $`b`$ completed sweeps before failure or end, the count is

```math
n+2+(m+1)+b\le 2n+2.
```

This charges the initial sentinel, every advance, the $`m+1`$ stationary rewind steps, all turnarounds and the answer. Indeed $`b\le n-m-1`$. In contrast, summing the base-two log counts on the interior interval gives $`m((k-2)m+1)`$. For $`k=3`$ alone the ratio to steps grows linearly in $`m`$. All-ones rectangles meet the identity in at most one place, so passing to accepting covers does not remove this overcount.

## Replay

From this ticket directory run `python3 -B scan.py`. The check generated the legal set by concatenation and tested all 131,071 inputs of length at most 16 with exact step accounting. For $`1\le m\le5`$ and $`3\le k\le6`$ it checked the counts at 290 data cuts and executed 69,176 interior splices. The [original replay](../../../../../../control.py) also passed on 32,767 short inputs and 170 interior cuts. These are finite checks. The argument above covers every parameter and malformed word.
