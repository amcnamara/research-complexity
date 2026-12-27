# Reverse the blocks and preserve the order inside each block

ONLINE · Candidate upper bound · [Batch lemmas](Batch.lean) · [Finite audit](sweeps.py)

## Target and devices

Let $`H=\lceil\sqrt n\rceil`$. The argument works also with any smaller positive depth cap $H$ computable from the length in polynomially many bit operations in $`\log(n+2)`$. From a binary header, $n$ ordered input pairs and a permanent marker, give the single bit

```math
F(x,z)=\bigoplus_{e\ge0}\ \bigoplus_{0\le i\lt n-2^e} x_i z_{i+2^e}.
\qquad (1)
```

Keep [the local and input conventions](../tape-online-ring/links.md#machine-and-costs) of `7fde29964d8c7adadf17590e1f3d3e6dab48b5ed`. The input can pause and only move forward. The single initially blank work tape has a unit-speed head and fixed alphabet. A step may include, besides the ordinary local update, at most one stack action. It can push a fresh empty frame, append a bit on top, or query and pop the top frame. The stateless Boolean reply may affect that step's local update. The stack starts empty and has no signals for depth, emptiness, lengths or contents. Every branch must respect the cap, avoid underflow and halt. Only positives can accept and each positive must have an acceptance. The construction below is deterministic.

## Keep the earlier family

Use exactly [the ring reply table](../tape-online-ring/batches.md#a-uniform-family) at the same revision with $`\nu=1/2`$. Use lengths $`m=2^j`$ for $`j\ge4`$, width $`b=2^{\lfloor j/2\rfloor-2}`$ and words

```math
1^j\,0\,t\,u\,v\,0^{m-j-3-2b},
\qquad |t|=2,\qquad |u|=|v|=b.
\qquad (2)
```

Tag `00` tests equality, `01` tests inequality, `10` returns binary inner product and `11` rejects. Reject all other lengths and formats. The format fits since $`j+3+2b\le2^j`$ for $`j\ge4`$. At most $`2^{2b}+(2^b-1)2^{b-1}\le2^{\sqrt m}`$ words give YES. This meets the required bound with one fixed family independent of $n$ and $H$. Use only tag `10`.

For $`n\ge2`$ take

```math
h=\lceil\log_2 n\rceil,\qquad N=2^h,\qquad
j=\min\{d\ge4:2^d H\ge N\}.
```

Here $`m=\Theta(n/H)`$, $`16b^2\le m\le32b^2`$ and $b$ divides $N$. In fact $`2^j\le\max(16,N)`$. Use the delimited ordinary binary header to determine $n$. Verify the pair count and marker, copying the pairs to cells zero through $`n-1`$ on the work tape. Pad both tracks by zeros through cell $`2N-1`$. Leave the input at the marker and return the work head to zero. For $`n=1`$ return zero after checking the input. All calls come after copying. No preprocessing is free.

## A batch with one common turn

For each lag $`l=2^e`$, $`0\le e\lt h`$, group the $`N/b`$ consecutive source blocks in order into batches of at most $H$. Finish a lag before starting the next. Write $a$ for the start of one batch and $r$ for its number of blocks. Thus $`1\le r\le H`$ and $`a+rb\le N`$. The batch starts with empty stack and head at zero. The desired frames have payloads

```math
u_i=x_{[a+ib,a+(i+1)b)},\qquad
v_i=z_{[a+ib+l,a+(i+1)b+l)},\qquad 0\le i\lt r .
```

All translated endpoints fit in the extended layout. These are operations of one head, including when the two intervals overlap.

1. **Fill.** Go to $a$. For each $i$ in increasing order, push, append the header and tag, then append $`u_i`$ by a forward traversal of its $b$ cells. End just beyond that block. There are no extra returns between pushes.
2. **Common time cut.** The head is at $`a+rb`$. The $r$ unfinished words are indexed from bottom to top by $`0,\ldots,r-1`$. Move by the signed displacement $`l-b`$ to the start of the **last** translated block. This may move left.
3. **Finish.** Take $i$ in decreasing order. Read the $b$ cells of $`v_i`$ **forward**, appending those bits on top. Stop one cell beyond the block. Append all padding there, submit and pop, and XOR the reply into a running bit. Unless this was the first block in source order, move left by $`2b`$ to reach the start of the preceding translated block.
4. **Return.** The stack is empty. Move back to zero from $`a+l+b`$. Start the next batch or, after all batches, return the running bit.

The frame for $i$ is exactly the top one when the second interval is read, since all larger indices have already popped. Every true lag term appears once and every excess term vanishes by padding. The running bit starts at zero and therefore finishes at (1). No test of a pending word or stack status is used. The schedule of actions depends only on the header, even following either reply. The last short batch uses its actual $r$. A stack trace for each batch consists of $r$ pushes with appends followed by $r$ completions and pops. This proves safety on every path. If malformed streams are included, check the header and stated length before touching the stack and reject a missing pair or extra symbol.

**Adverse order.** Keeping the ring's ascending second pass would pair $`u_{r-1-i}`$ with $`v_i`$. For two one-bit blocks and both payload lists `10` this changes a partial parity from one to zero. Even on the full problem $`n=4`$, $`x=1000`$, $`z=0100`$, depth two, the incorrect order gives zero instead of one. Reversing individual bits would also be wrong in general. The backward moves between translated blocks avoid both errors.

## Prices on the physical tape

In layout units the exact distance from zero back to zero is

```math
\begin{aligned}
a+rb+|l-b|+rb+2b(r-1)+(a+l+b)
&=2a+4rb+2(l-b)_+\\[0pt]
&\le 5N .
\end{aligned}
\qquad (3)
```

Here $`2l\le N`$. There are exactly $`r(m+2)`$ stack actions, including the separate empty pushes and submissions. The order reversal needs just $`r-1`$ short backward resets. No full sweep is charged per reset.

Use [the moving scratch construction](../tape-online-price/sweeps.md#exact-schedule-on-one-physical-head) at `3fc7cee8ebf2699d30c5900f57aa85710a4cfa03`. Mark a current data cell. A fixed set of extra tracks on the same tape carries a delimited binary counter area of size polynomial in $`h+1`$ beside that cell. Shift it by a cell per layout move, copying from high to low on right shifts and low to high on left shifts. Each shift, update or operation takes polynomially many unit steps in $`h+1`$, including the return to the mark. The head can pause on input while making the copy, and the input is stationary throughout the batches. Counters for lag, source span, frame number, local offset and padding fit. Find the cap by integer comparison with $n$ after squaring, and the width by doubling and comparison. A cell's payload bit can stay in finite control for its append. Every move, local scratch operation and pad bit costs time. In particular no head is left behind at a frame boundary.

There are $`h\lceil N/(bH)\rceil`$ batches and $`q=hN/b`$ calls. Total worst-case time, allowing separate steps for stack actions and layout moves, is

```math
O\!\left(\left[N+hN\left\lceil\frac{N}{bH}\right\rceil
            +q(m+2)\right]\mathrm{poly}(h+1)\right)
=O\!\left(n\sqrt{n/H}\,\mathrm{polylog}(n)\right).
\qquad (4)
```

At the assigned depth this is $`O(n^{5/4}\,\mathrm{polylog}(n))`$, hence $`O(n^{3/2-\epsilon})`$ for every fixed $`0\lt\epsilon\lt1/4`$. In particular one may take $`\epsilon=1/8`$.

## Verification boundary

[Batch.lean](Batch.lean) uses abstract source and translated blocks, any commutative additive monoid of replies and any untouched lower stack. The lemmas `height` and `matched` check the height after any prefix of pushes and the exact sum and remaining stack after all pops, with underflow represented by failure. Take the reply operation to be (2) on payloads and the sum modulo two. The lemma `price` proves (3) given the span and endpoint bounds. The one-head implementation, the representation by the two block lists, the catalogue count and the asymptotic estimate are hand arguments. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the only axioms reported are `propext`, `Classical.choice` and `Quot.sound`. From the repository root with the adjacent library built, run

```sh
F="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-stack/Batch.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```

Run `python3 -B sweeps.py` in this ticket directory. [The audit](sweeps.py) checks 746 layouts and 245,041 batches, including 136,471 nested batches, 2,380 short final batches and 48,906 with lag below the block width. It checks 3,731,650 genuine terms, 1,257,572 frames, 2,212,804,148 layout moves and 1,937,217,288 stack actions. The large tests represent the padding and distances by their exact counts. For all pairs of bit strings at $`2\le n\le6`$ it also runs literal formatted words with $`j=4`$ and with $`j=6`$ to force two-bit blocks. All 10,912 runs agree with direct evaluation. Feeding the pops in increasing block order fails 4,076 times.
