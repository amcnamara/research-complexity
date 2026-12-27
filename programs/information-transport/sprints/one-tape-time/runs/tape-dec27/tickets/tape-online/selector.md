# Selecting any raw answer after the data

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Deterministic counterexample

Even if a single late request can select **every** online answer, an online time bound need not transfer. In this example the first pass writes a log. One requested answer costs a journey on that log, including moving the information needed to interpret it. The same state supports every request.

## Matched inputs and outputs

Use the [same tape model and order](deadlines.md). Encode

```math
F\#x\#1^d0^e,\qquad
m=|F|\ge 2,\quad n=|x|\ge 1,\quad 0\le d\lt n,\quad e\ge 0 .
```

Here $F$ is exactly the binary pattern with taps at positive powers of two less than $m$, given oldest to newest. The pattern and data are separate binary fields. On malformed inputs reject. Otherwise the decision is $`y_{n-1-d}`$. The two unary runs specify a reverse offset, with optional zero padding. No length, address or parameter is provided elsewhere. For every selection there is a query of the **same** length $n$, by taking $`e=n-d`$. In particular, even advance knowledge of that total length would not disclose the index. For the last answer alone, one can also stop after the second separator.

The online contract additionally requires every $`y_i`$ before advancing off $`x_i`$ on these words, with the query suffix still unseen. The order of the required online answers is fixed. Even knowing the final request in advance would not remove those output obligations. For fixed dyadic $`m\le n`$ and any such fixed valid suffix, independent fair data give average time $`\Omega(n\log m)`$ by [the overlap proof](deadlines.md#a-bound-for-adaptive-delays). In that proof the decoder knows the suffix, and the interval calculation uses only the outputs at the data. The bound even allows preprocessing independent of those data.

The single-decision contract has one uniform machine taking, for $`r=\lceil\log_2 m\rceil`$,

```math
O\!\left(m(1+\log_2 m)+n(1+\log_2(r+1))+d+e+1\right).
\qquad (6)
```

For example, let $m$ tend to infinity through powers of two, $`n=m^2`$ and $`d+e=n`$. The encoded length is $`\Theta(n)`$. The online bound is $`\Omega(n\log n)`$ while **every** late selection on this family takes $`O(n\log\log n)`$. This is a parameterized comparison. With comparable pattern and data lengths, (6) alone gives no gap. The [parity comparison](decision.md) works at equal lengths and has no extra selector field.

## One head, no resets

Every operation below uses fixed finite tracks of a single work alphabet. Counting the tracks as a larger alphabet changes time by a constant factor. All passes and shifts are paid.

1. **Pattern.** Copy $F$ between sentinels. Pause on the delimiter. Verify that lag zero is zero. Initially mark the cells at positive lags. Pass from low lag to high lag, retaining every even-numbered active cell and dropping the odd-numbered ones, counting active cells from one. Require a one on the first dropped cell of the pass and a zero on every other dropped cell. Return to the low end and increment a binary pass count in the space to the right. Before pass $j$, numbered from zero, the active lags are exactly the positive multiples of $`2^j`$ below $m$. Thus each positive lag is tested once and the first dropped lags are precisely the powers of two. Stop when nothing remains. This takes $r$ passes and $`O(m(1+r))`$ time. Keep $r$ in a delimited field of width $`O(1+\log_2(r+1))`$ just before the start of the data log, with a permanent sentinel on its left.
2. **Data.** Append one cell per bit on fresh cells. Immediately after each advance the work head is on the next blank cell and the control is independent of past bit values. This costs $`O(n)`$. The pass count stays behind. No previous data cell is probed while consuming the data.
3. **Request.** Move onto the last bit on the separator, then left once per unary one. Reject underflow. The first zero or the end selects the current cell. Mark it, check the remaining padding, and walk left to the pass count. Up to here the cost after the data is $`O(n+d+e+1)`$.
4. **Transport.** Exchange the delimited count with the data bit immediately on its right, including the bit's selection flag. Save the bit in control, shift the count one cell right starting at its right end, and deposit the saved bit at the old left end. Return along the count to the next bit. Repeat through the selected cell. The prefix is now contiguous in order to the left of the count, just after the permanent sentinel. This takes $`O(n(1+\log_2(r+1)))`$ time. The suffix beyond the selection can be overwritten.
5. **One evaluation.** Expand the pass count to an initially zero lag counter of $r$ bits by repeated decrement and appending a zero, using the space to the right, in $`O((r+1)^2)`$ time. Keep the lag field immediately adjacent to the unconsumed prefix. Starting at lag zero, pop the rightmost bit, add it modulo two if the lag counter has exactly one set bit, increment, and shift the field left one cell over the popped bit. Each iteration needs only a constant number of field traversals. Stop at the left sentinel or on overflow. Exactly the powers below $`2^r`$ are tested when present. These are precisely the powers below $m$ since $`2^{r-1}\lt m\le 2^r`$. There are at most $`2^r\lt 2m`$ iterations. Emit the bit and halt.

The last stage costs $`O(m(1+r))`$. Syntax failures can consume the remaining symbols in a rejecting state. Header verification is bounded by its actual length. Reject a missing field delimiter, an empty data field, a wrong tap, invalid padding or an out-of-range selection. A malformed input of length $N$ costs at most $`O(N\log(N+2)+1)`$. On the stated valid family, (6) charges the full run starting blank and the final response. Neither the pattern nor the data is looked up for free.

## Which continuation forces which event

For fixed $m,n$ there are $`2^{n-1}`$ different decision rows on the common queries of length $n$. Indeed $`y_0=0`$ and $`y_i=x_{i-1}`$ plus a function of earlier bits, so every remaining output vector occurs. The legal query tests any coordinate. For instance, after a stream starting with one and then all zeroes, offsets $`n-1`$ and $`n-2`$ produce zero and one respectively when $`n\ge2`$. Before the suffix these are the **same** run.

More strongly, after each prefix ending at $i$, the continuation consisting of $`n-1-i`$ zero data bits, the second separator and a query of length $n$ with $`d=n-1-i`$ recovers $`y_i`$. There is a legal test at every cut without changing total length. In the logging implementation the [determination radius](radius.md) is zero for $`i=0`$ and otherwise exactly

```math
\rho_i=1+2^{\lfloor\log_2\min(i,m-1)\rfloor}.
```

The outermost tap is at this distance from the next blank. Flipping its single data bit leaves every smaller view unchanged and changes the answer. The indicated radius contains all taps. For dyadic $m$ and $`i\ge m/2`$ this is $`1+m/2`$, consistent with the linear scan and (4). A hypothetical test may force a far probe on its own continuation. The machine pays for just the continuation that arrives.

The first unforced step is using a new input symbol as if it also closed the preceding query. An end marker or selected suffix would force a separate branch of the computation. Restoring the pre-test configuration for another branch and paying for its reads would require a reduction with a total budget. Neither the existence of these suffixes nor the number of distinct rows supplies that reduction.
