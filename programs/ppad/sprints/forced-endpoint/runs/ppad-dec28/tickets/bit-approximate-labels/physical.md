# A common input charging both lists

Use the [source convention](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. Write $S,P$ for the old proposals, $F,G$ for the target proposals, and $m,M$ for the two vertex widths. A read means a genuine occurrence of a vertex coordinate as an argument to a row. Count ignored and repeated real arguments, in the list in which they occur. The two target lists together may name each coordinate at most three times on each input. All maps have at most two arguments per row.

The ordered binary print reserves both arguments, the constant-size header and all truth entries of each row in each direction. Each target print bit is fixed to a constant, an old print bit or its complement, independently of the instance. Repetitions of old literals are unrestricted. The $m$ readable positions are fixed. Every nonzero target endpoint must agree there with the unique old sink within Hamming distance $r$, with exact colour. Zero is a source in both graphs. Additional endpoints of either type are permitted.

**Direct lower bound.** For the usual entry-zero convention and distinct readable coordinates, some blue two-edge input requires simultaneously at least

```math
          (m-7-r)_+\ \text{forward reads},\qquad
          \left\lceil (m-7-r)_+/3\right\rceil\ \text{backward reads}.       \qquad (4)
```

Here the positive part is the maximum with zero. These counts apply even to the numbers of rows making a genuine read. No bound on $M$, no bound on path lengths and no tensor assumptions are needed.

## A two-edge family

Use the construction of [the earlier sink test](../bit-variable-projection/sink.md) at `4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b` with unequal numbers of data and query rows. Take $`n=2^k`$, $`n\ge4`$, $`2n\le m`$. Place the $n$ current data bits $x$ at physical positions $n$ through $2n-1$, zero-based. Use the other positions for the first colour bit, two flags $a,b$, and $q=m-n-3$ query outputs. Both proposals set colour to zero. Suppressing colour, in this logical order use

```math
         S=(1,a,X,(x_{A_i})_{i=1}^{q}),\qquad
         P=(b,0,bX,0).
```

Here $X$ is a fixed table for each print. Each $`A_i`$ specifies the low $k$ address bits in the aligned data block, with a fixed higher prefix. Thus all $qk$ low bits and all $n$ table bits can be independent, using copies in the old print. For example, the row $`bX_j`$ has entries $`0,X_j`$. Old arguments are unary or absent and the other reserved entries can be fixed. Address collisions are allowed.

The composition $P(S(v))$ is zero when $a=0$ and $u=(1,0,X,0)$ when $a=1$. Hence the only tails of mutual edges are zero and $u$, and the second head is

```math
                    v_*=(1,1,X,(X_{A_i})_{i=1}^q).
```

Also $P(0)=0$. This gives the path $`0\to u\to v_*`$ and isolates. The answer colour is blue throughout the cube.

## Forcing disagreements with the first successor

For (4) take $k=2$, $n=4$, $`m\ge8`$, and set $X$ to the parity table. At zero every target row reads its own entry zero regardless of its names or arity. On the $q$ designated query positions the word $F(0)$ is therefore a list of constants and signed literals of the $2q$ address bits. Each row can refer to a bit of **any** query. Write $`f_i`$ for the corresponding function.

Prescribe arbitrarily whether $`X_{A_i}`$ should agree with or differ from $`f_i`$, simultaneously for every $i$. In any nonempty set of outstanding rows, their functions together observe at most one bit per row on average. Those rows own twice as many independent address bits. Remove a row owning a bit observed by none of those functions and reserve that bit for it. Continue, then set all unreserved bits to zero. In reverse removal order, set each reserved bit to achieve its prescribed parity comparison. Its own function is unchanged, and no previously settled row can change. This works also with cyclic references, complements and repeated functions.

Ask for disagreement everywhere. Thus the old sink differs from the readable part of $F(0)$ in at least $q=m-7$ positions. By balance there is a nonzero target sink $y$. Its distance $D$ from $F(0)$ on the full target word is at least $q-r$ by distinctness of the positions. Let $w=G(y)$, so $F(w)=y$. Each of the $D$ changed forward rows must name a nonzero position of $w$. Each such position can account for at most three rows, even when one row names it twice. Since $G(0)=0$, each one in $w$ also requires a backward row reading an argument. This proves (4). The two inequalities comparing $D$ with the counts can both be tight. On four bits use $`F(x)=(1,x_1,x_1,x_1)`$ and $`G(y)=(y_2,0,0,0)`$ with one-based subscripts. The two steps from zero reach a sink at distance three from $F(0)$ using three forward reads and one backward read. A separate zero colour bit can be added.

Two variations distinguish the assumptions.

* If a fixed decoder of the local truth and header fields makes the zero output depend on at most $g$ query bits, take $`k=\max(2,g+1)`$ and replace $7$ by $`2^k+3`$. The unobserved-bit argument still works. This requires the stated bound at zero.
* If several labels can read the same target coordinate, group the query labels by that coordinate. In each group prescribe disagreement with $F(0)$ on the ceiling of half and agreement on the rest. With $o$ odd groups and $h$ of those changed at the sink, there must be at least $(q-o)/2+o-h$ errors. As $`h\le o`$, at least $q-2r$ distinct positions change. For distinct labels $o=q$ gives back $q-r$. This grouping is unnecessary in the simultaneous tensor bound.

Run `python3 -B physical.py`. The [controls](physical.py) check all 22,364 combinations of literal lists and prescribed flips through three queries, 1,024 small table and address choices for the two-edge family, and the distance-three example. [Prune.lean](Prune.lean) checks the final counting inequalities given the charges. The assignment induction and the read argument are by hand.
