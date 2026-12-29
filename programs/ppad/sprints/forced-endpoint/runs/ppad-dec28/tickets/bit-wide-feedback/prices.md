# Message budgets and physical crossing counts

## Both communication bounds

Write $a=N/2$. With the [three-message convention](game.md#statement), let $b$ be a nonnegative integer **upper bound** on the middle field. The optimum on the full unique split is

```math
 D_{\rm tot}^{*}(b)
   =\Theta\!\left(\max\{N/2^b,\ m\sqrt{\log m}\}\right). \qquad (3)
```

The [product lower bound](game.md) gives the second term for every $b$. For the other term, the successor holder could send its first field and a table of its last field for every possible reply, padding or giving defaults where needed. The predecessor holder could then decide locally. At most $`2^{b+1}`$ possible replies and $`D_{\rm tot}+1`$ bits per padded string suffice. Even one message requires $`\Omega(N)`$ by (2) applied to the protocol sending only the last field. Hence $`D_{\rm tot}=\Omega(N/2^b)`$ whenever that term dominates. The argument is valid on the [new family](prints.md) itself.

For the matching upper bound recall the [earlier batch construction](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/batch.md). For any integer $`K\ge1`$ up to $a$ choose the address width and the count width

```math
         w=\lfloor a/(K+1)\rfloor+1,\qquad
         d=\lceil\log(K+1)\rceil .
```

A prefix of the true successor orbit determines a class in the catalogue of at most $`2^a`$ successor prints. Starting at zero, mark the first later index at which the class shrinks by a factor of at least $`2^w`$ from the last mark, and repeat through the public horizon plus one. There are at most $`\lfloor a/w\rfloor\le K`$ marks. The first message gives their count and padded triples of index, preceding vertex and vertex. The second gives the number on the genuine path.

The [exact test](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/batch.md#observations) checks the incoming mutual edge and first hitting time of zero under the predecessor. On the unique promise the passing triples are a prefix, and the predecessor holder recovers the actual common past by going backwards from the last passing mark. Between consecutive marks, allowing sentinels at zero and beyond the tested horizon, the actual extension up to just before the next mark retains more than a $`2^{-w}`$ fraction of the class. Its lexicographic interval therefore contains a point of the grid of denominator $`2^w`$. Sending this grid address suffices to restore that extension. The next mark if present supplies the next vertex. The first failed edge reveals the bit.

For a path horizon $T$ with $`1\le T\le2^m-1`$, put $`u=\lceil\log(T+3)\rceil\le m+1`$ for sufficiently large $m$. The first two messages together use at most $`K(u+2m)+2d`$, the second alone uses $d$, and the last uses $w$. Take $`j=\min\{b,\lfloor(\log\log m)/2\rfloor\}`$ and $`K=2^j-1`$. If $K=0$ send the whole successor print as the last field. Otherwise the total is $`O(m2^j+N/2^j)`$, proving (3). These upper bounds allow every input within the promise and any completion elsewhere.

Thus demanding a **wide** middle field, even one required to have exactly $`b=\omega(m)`$ bits, cannot reduce the total. For a prescribed exact length $b$ one can pad shorter feedback. The optimum is then $`\Theta(\max\{b,N/2^b,m\sqrt{\log m}\})`$. For example $`\lceil m\log\log m\rceil`$ bits of feedback retain the square-root order.

The product statement gives a second tradeoff. For an upper budget $R$ on the **sum** of the first two lengths, the optimal worst third length satisfies

```math
          C^*(R)=\Theta\!\left(\frac{mN}{m+R}\right)
                 \qquad(0\le R\le c_0N)
```

for a sufficiently small absolute $`c_0\gt0`$. Use $`K=\lfloor R/(6m)\rfloor`$ or the whole last field above. This fits since $`u+2m\le3m+1`$ and $`d\le K`$. The lower bound for this range of $A$ follows from [the optimization](game.md#optimizing-the-interval). No positive last length is necessary once $R$ covers the whole successor print.

## Pricing a physical implementation

A finite acyclic circuit has private input pins fixed by the split. Place each physical gate on either side, with fan-in at most two, arbitrary Boolean tables and unrestricted fan-out. A pin or gate driving any opposite consumer costs **one** crossing producer regardless of reuse. All gates, including local computation, count toward size. No gate receives free access to a private pin on the other side.

A three-block order means there is a fixed topological evaluation in which the distinct transmitted producers occur in successor, predecessor, successor blocks, with the predecessor holder deciding. Sending each value once gives the protocol used in (1) and (3). These are therefore lower bounds on the corresponding crossing budgets under arbitrary redesign, with the middle cap counting distinct predecessor producers. Conversely fixed fields compile by adding at most one identity gate per transmitted bit and feeding all opposite uses from it. A forced physical padding width can use distinct local constant producers with opposite consumers at linear extra size. If the successor holds the output, its last block can instead convey the answer bit, and the first two blocks already require $`\Omega(N)`$ by (1). For the reverse starter with the last receiver deciding, the [earlier direction bound](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/lower.md) gives $`\Theta(N)`$ on the full unique domain.

For (3) the [charged batch implementation](https://github.com/amcnamara/research-complexity/blob/e68349905b134fb104bb5d678ee9ff302ab2471e/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-messages/batch.md#physical-work) uses $`O((T+1)N^6)`$ total gates, before optional excess padding. It filters each row's $`O(m^2)`$ possible records against successive transitions, multiplies the remaining counts and uses these same products for ranking and decoding. The $`O(m^3)`$ flags, $`O(N)`$-bit arithmetic, counters, multiplexers, local traversal and tests fit $`O(N^5)`$ gates per vertex per pass with $`O(N)`$ passes. Thus polynomial horizons suffice for polynomial size, including the short examples supporting (1). At full horizon take $`T=2^m-1`$ unconditionally. Each local field bit with its incoming messages is computable in polynomial space using those registers, so $`\mathsf{PSPACE}\subseteq\mathsf{P/poly}`$ suffices for polynomial total size on the full promise. Polynomially many copies, one per indexed field bit and the decoder, suffice.

For the literal optimized fields, even the recovered left position has a conditional converse via the [earlier position argument](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/cover.md#why-the-earlier-rule-is-included). Given the true prefix through that position, the extension through the sink has mass greater than $`2^{-w}`$ and hence lies among at most $`2^w`$ choices for the given sink time, with $w=o(N)$. This meets that argument's hypothesis. A redesigned separator for the bit need supply no position at all. The communication claims use no such computational premise.

## Removing the order restriction

Use binary interaction with public speaking order determined by the transcript, charging every bit. In particular there is no unbounded sequence of free length signals. A private output can be made common with one bit. A fixed topological circuit order always simulates this way.

On the new family **itself**, fix $D$ publicly with balanced columns and $J=p$. Any target column of $p$ bits is the XOR of two distinct positions by pairing zero with the target, using two zero positions for a zero target. Choose $F$ to recover the previous marker and $G$ to realize an arbitrary target array $Y$. This choice is independent of $X$. The restriction is precisely the equality-prefix parity problem with all later letters different. The [earlier deterministic restriction bound](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/prefix.md) gives $`\Omega(n\log p)`$ interactive bits. Its condition $`2^{\lfloor n/4\rfloor}\ge2(2n)^p`$ holds since $`p=O(\log n)`$ and $p$ is a power of two.

Conversely on this family, even with $D$ private, bisect the ordered tests. The successor sends $`D_{j-1},D_j,X_j`$ at a tested row and the predecessor returns the comparison bit including the cap. The tests form a prefix on all promised pairs. This costs $`O(n\log p)`$ with polynomial size by reading public mask names, selecting rows and evaluating the specified XOR pairs. Even central inspection is cheap. Decode all $`O(m)`$ private names by comparison to each of $`O(m)`$ possibilities, form every test in parallel by multiplexers and select the boundary bit, well within $`O(N^4)`$ gates. A lower bound on three-message crossings gives no comparable lower bound on central work.

On the full unique split the [interactive upper bound](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/simulation.md) uses binary search over at most $`O(\log m)`$ marked triples with address width $m$. This gives $`O(m\log\log m)`$ crossing producers at the same horizon-dependent size and with the same sufficient premise for polynomial size. With the preceding lower bound this is tight for unconstrained size and arbitrary order. Placing an ordinary polynomial separator at one side alone gives at most $N/2$ crossings. Deriving polynomial size **and** sublinear crossings under general redesign from that assumption remains open.

All lower bounds here transfer to any separator required to answer on every monochrome instance of [the larger promise](https://github.com/amcnamara/research-complexity/blob/ec1c2bdbbb16942a3734bf1dc8e7d7c615b67214/programs/ppad/CONTROL.md), since that domain includes every unique pair. The test used for the upper bound on arbitrary prints relies on uniqueness. It does not certify a path position on arbitrary multiple components. On the new family alone, even multiple nonzero endpoints of one colour can occur. With $p=4$ and balanced markers, select $F$ to recover the previous marker and $G$ for zero targets as above. With $J=4$ and just the first two data rows nonzero, the comparisons $0,0,1,1$ give endpoint times $2,4,6$. On this family bisection still locates a change between opposite sentinel flags by retaining opposite flags at the two ends of each interval. Any change suffices on a monochrome pair. Mixed cases remain free.
