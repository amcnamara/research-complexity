# A short channel can still cost nearly the product of the lengths

**Scale control.** Even a stream much shorter than the source can obstruct composition. Let $M=M(N)$ be a nonnegative integer computable from binary $N$ in polynomial time in $`\log(N+2)`$ on one work tape. Assume

```math
\log N=o(M),\qquad M\log N=o(N).
```

There is a fixed deterministic producer taking $O(N+1)$ time, emitting exactly $M$ bits on **every** input of length $N$, and a fixed deterministic consumer taking $O(M+1)$ time with one final bit. Both have the [single-work-tape convention](compose.md). All emission occurs after the producer reaches its end marker. For every sufficiently large $N$ there is a common prefix followed by a distribution on YES continuations such that each exact deterministic one-work-tape decider for the composition needs

```math
\Omega\!\left(\frac{NM}{\log^2 N}\right) \qquad (1)
```

work-head moves **after the prefix**, except on a $`2^{-\Omega(M)}`$ fraction. The distribution is independent of the decider, and the constants and eventual starting length may depend on it. For sound nondeterministic recognition the same tail holds for existence of a fast accepting path when counting **total** moves. The [general simulation](transfer.md#when-can-the-two-times-be-added) costs $O(NM)$ for these lengths.

In particular take $`M=\lfloor N^p\rfloor`$ for any fixed rational $0\lt p\lt1$, even below $1/2$. Integer powering and binary search on logarithmically many bits compute this length. At powers of two one may use $`M=2^{\lfloor p\lfloor\log_2 N\rfloor\rfloor}`$ for positive $N$. Even $`M=2^{\lfloor\sqrt{\lfloor\log_2 N\rfloor}\rfloor}`$ gives a cost exceeding $N$ times every fixed power of the logarithm. Set $M(0)=0$ for these examples. We make no claim of a fixed exponent gap for the last example.

## The producer including its length check

Read a unary header $`1^{H-1}0`$ of length $H\ge1$. Let $`b(x)=\lceil\log_2(x+2)\rceil`$. After that delimiter allow at most $`Z=\lfloor H/b(H)\rfloor`$ bits. There is no given input length. A missing delimiter, excess length or any failed test below produces $0^M$, which the consumer rejects.

Use ten-bit tokens. A leading zero wraps a nine-bit data token or separator of [the three-row test](compose.md#two-independent-tests). A leading one wraps nine arbitrary filler bits. Require exactly three nonempty rows with terminal separators and no further input, with row two the reversal of row one by **whole ten-bit tokens**, and row three identical to row one. The comparison includes every filler bit. Require at least one data token in each row. Discard the filler tokens, remove the leading tags from the remaining tokens, and retain the three separators. Call this projected prefix $y$. Require $`|y|+1\le M`$. Emit

```math
y\,1\,0^{M-|y|-1}.
```

The consumer is precisely $D$ of the original construction. It checks page $i$ on projected row $i$.

### Why this is linear on a single tape

1. Count the header by binary increments from a stationary base. Scan through trailing ones, change the next bit and return to the low end. The number of carry steps over $r$ increments from zero is at most $`\sum_{j\ge1}\lfloor r/2^j\rfloor\le r`$. Thus this part, including the return walks, costs $O(H)$, or $O(N+1)$ if no delimiter occurs. Compute $Z$ in time polynomial in $b(H)$.
2. For up to $Z$ bits execute the three alternating comparison sweeps, now with ten-bit cells in the logical layout. Keep the projected tokens on separate tracks, one per sweep, in their emission order within that sweep. The producer may buffer a complete token in finite control. Stop the comparison on failure. Maintain $H$, the cap, actual processed length and projected length in a block of $O(b(H))$ cells beside the current simulated head. Use separate tracks for counters and tokens. Each step can scan the counters for increments and comparisons and shift their delimited block by one cell, paying $O(b(H))$ work, including returns. For a shift one can copy from the far end first in the direction opposite the displacement. The counters can extend to the right of the simulated head even at a left wall. The total is $`O((Z+1)b(H))=O(H+1)`$.
3. If input remains after the cap or an early failure, the output will be all zeros. Count the remaining input by a new stationary binary counter with the same amortized bound. On the marker add the counts to obtain actual $N$ and compute $M$. This costs polynomial time in $b(N)$ including all preparation. Empty input has a fixed answer. No large data-dependent loop is run ahead of the header that pays for it.
4. On success the row layout still has both sentinels. Replay the saved projected tokens by three sweeps in their original directions, skipping filler cells and emitting the separators in place. Pay for returning to the first cell before replay. The padding count can remain where replay ends, or be moved there by one further sweep with the counter block, at cost $O((Z+1)b(H))$. Append the flag and counted padding. On failure emit only the counted zeros. Even $`O((M+1)b(N))`$ time for these writes is $O(N+1)$ by assumption.

This construction uses actual input length on all malformed continuations. The write-only channel is never consulted. The bookkeeping allowance in step 2 is one reason for the logarithms in (1).

## A spread-out hard row

Use the expanding base graph of [the composition proof](compose.md#an-ordered-graph-inside-the-first-row) with $m$ vertices and $d$ pages. Write $\widehat G$ for its three-page graph with $t=dm$ vertices. Choose

```math
\begin{aligned}
m&=\left\lfloor\frac{M-28}{27d}\right\rfloor,
& k&=\left\lfloor\frac{N}{200t\,b(N)}\right\rfloor,\\[0pt]
L&=30(tk+1),
& H&=N-L .
\end{aligned}
```

For large $N$ we have $`m=\Theta(M)`$, $k\to\infty$ and $`mk=\Theta(N/b(N))`$. Also $`L\le3N/(20b(N))+30`$, so eventually $H\ge N/2$ and $`L\le\lfloor H/b(H)\rfloor`$.

Make the first row from the graph's $t$ command tokens, with independent fair edge bits as before. Follow **each** command token by $k-1$ filler tokens with independent fair payloads, independent also of the edges. This group of $k$ tokens will be called a block. Make the reversed and forward copies of the entire expanded row, inserting terminal separators. The total suffix length is $L$. The projected length including the flag is $`27t+28\le M`$. Prepend the same header of length $H$ to all these suffixes. All resulting words are accepted. The producer discards the filler from its output, while the source still requires every filler bit to agree with its later copies.

## One record, with a snapshot only in the concentrated case

Start just after consuming the header. The entry configuration is arbitrary but common for a deterministic decider. For the nondeterministic version start instead on the blank tape at the very beginning. Normalize early answers by a stationary drain. Select one fast accepting path per word that has one. A path with at most $wc$ moves admits a shift of tiles of width $w$ with at most $c$ crossings. Use the [visit record](compose.md#the-record-and-its-soundness) with **no periodic marks**. At crossings save direction, state, input cursor and current symbol. If $q$ counts states, the number of records is at most

```math
V=w(c+1)\bigl(6q(N+1)\bigr)^c . \qquad (2)
```

All input positions advanced in one tile now have the same label, even across returns. The ordered labels and hence every statistic below are fixed by the record. There are at most $c$ changes along the input. For each of the $m$ original vertices take the first bit of its nine-bit command in layer one of the first row as representative. The wrapper tag is excluded. The two cases depend on the **same** shift and path.

**Dispersed representatives.** Suppose no tile sees more than $m/2$ representatives. That was the only label-capacity condition needed in [the route inequality](compose.md#a-cost-on-one-computation). The number $R$ of changes inside nine-bit commands of row one is at most $c$. Thus at least $`\alpha m/(2d)-3c`$ edges of $\widehat G$ have differently labelled endpoint payloads. The record permits independent tile splices. Syntax, block sizes and tags are fixed in all splices. Acceptance requires the exact expanded copies and then the three page checks on the projection. Each differently labelled edge therefore fixes one independent edge bit. The total fast mass in this case is at most

```math
V\,2^{3c-\alpha m/(2d)}. \qquad (3)
```

**Concentrated representatives.** Otherwise one tile contains strictly more than $m/2$ representatives. It is unique and identifiable from the record. At most $c$ first-row blocks can have nonconstant labels, because each such block contains its own adjacent change. Consequently, for $c\le m/4$, at least

```math
f=9(k-1)\left(\lfloor m/2\rfloor-c\right)
```

independent first-row filler bits are advanced in that tile. We must account for their use **even when all copies also occur in the same tile**.

Add a cut just after the input advance over the first row's separator, before any step on the next symbol. Record its place among the crossings, whether simultaneous, the state, work-head offset within its current tile, current input symbol and the updated contents of the one concentrated tile. The cursor at this event is fixed and the current tile is determined by the crossings and their order, even when a crossing coincides with the cut. With $g\ge2$ work symbols, at most $`6(c+1)qw g^w`$ refinements suffice per original record.

Take two donors sharing this refined record. Label visits by the tile handling their steps, cutting a label in two only for the concentrated tile. Use the first donor on visits of the concentrated tile **up to the cut** and the second donor everywhere else. A visit straddling the cut is divided there. All other tiles keep the second donor throughout. The event state, work location and newly scanned input symbol let the incoming visit proceed, including when the input pauses. If the concentrated tile is inactive at the cut, its saved contents still license changing its donor before its next visit. After the cut the whole tape agrees with the second donor at that boundary. This is exactly the visit induction with one tile changing ownership once.

The splice must be accepted. Its second and third rows are those of the second donor. Any disagreement on a selected first-row filler bit would fail the producer's equality check and give the rejected all-zero output. Hence those $f$ independent bits are fixed within each refinement. The total fast mass in this case is at most

```math
V\,6(c+1)qw\,g^w\,2^{-f}. \qquad (4)
```

## Balancing the charges

Take $`w=\lfloor\lambda mk\rfloor`$ and $`c=\lfloor\eta m/b(N)\rfloor`$ for fixed small positive constants. Since $`b(N)=o(m)`$, $c$ grows, $c=o(m)$ and

```math
\log_2 V\le O(\log N)+c\bigl(b(N)+\log_2(6q)\bigr) \le (\eta+o(1))m .
```

Choose $`\eta\lt\alpha/(4d)`$. Then (3) is exponentially small in $m$. In (4), $`f/(mk)\to9/2`$, while the only other term of order $mk$ in its logarithm is $`w\log_2 g`$. Taking $`\lambda\log_2 g\lt1`$ makes (4) exponentially small in $mk$. Finally

```math
wc=\Theta\!\left(mk\,\frac{m}{b(N)}\right)
=\Theta\!\left(\frac{NM}{\log^2 N}\right).
```

The dichotomy charges motion after a common prefix, or from the beginning in the sound nondeterministic version. It requires neither a response before the marker nor a particular representation. On this distribution the log of the YES image is $`\Theta(M)`$ from the independent edges. The repeated filler enforces the large physical width even though the receiver never sees it. The example therefore separates the cost of **running** a consumer from the cost of **writing** a short stream. This is a restriction on general composition rules, independent of the small-catalogue exclusion on the specific threshold source.
