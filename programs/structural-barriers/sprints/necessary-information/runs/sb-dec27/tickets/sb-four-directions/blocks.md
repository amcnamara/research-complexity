# How much overlap does block coverage need?

The [upper bound](proof.md#upper-bound-by-two-types-of-planes) charges $`(7/6+o(1))h`$ occurrences to the lists. This is optimal for the following geometric cost. It does not establish optimality of the resulting report length.

Before demand, sample any finite collection of row blocks from one distribution. Blocks can overlap. Charge $`N=\sum_B |B|`$ and write $`L=\max_B |B|`$ with zero for the empty collection. Say a line is covered if some single block contains at least $`(1-\epsilon)D`$ of its rows. Suppose every line has coverage probability at least $2/3$. For any fixed $`0\le\epsilon\lt1`$ and uniform size bound $`L\le L_*`$,

```math
\frac{10}3(1-\epsilon)
\ \le\ 1+\left(2+\frac{6\sqrt{L_*/h}}{(1-\epsilon)^{3/2}}\right)\frac{\mathbb E N}{h}.
\qquad (1)
```

Thus for $`L_*=o(h)`$ and $`\epsilon=o(1)`$ the expected charge is at least $`(7/6-o(1))h`$. The bound applies also to the maximum charge. For exact containment and blocks in affine planes the square-root term can be dropped entirely.

## Proof

Give each horizontal direction weight one and the vertical direction weight two. At a row, credit a direction if some incident block contains the row and covers its line. Credit it at most once. For each direction, the lines partition all rows. A covered line contributes at least a $`1-\epsilon`$ fraction of its points, so averaging the score over rows and draws gives at least $`(1-\epsilon)(2/3)(1+1+1+2)`$.

For a fixed collection let $n$ count the blocks containing a given row. The score is at most $`1+2n`$ whenever $n=0$ or $`n\ge2`$, since the maximum possible is five. With $n=1$, a score above three requires credit for the vertical and at least two horizontal directions within the unique block. The three resulting directions form a basis. The excess is at most two. In an affine plane even one such triple through a row is impossible under exact containment.

Fix a block $B$ and one of the three choices of basis. For each of its three directions there are at most $`|B|/((1-\epsilon)D)`$ qualifying lines. In basis coordinates the set of rows where all three qualify has each coordinate-pair projection of at most that size. Consequently its size is at most

```math
\left(\frac{|B|}{(1-\epsilon)D}\right)^{3/2}.
```

This is discrete Loomis–Whitney. Indeed the sum of three pair indicators multiplied together, over triples of coordinates, is bounded by the square root of the product of the three support sizes. Apply Cauchy–Schwarz first in the last coordinate and then in the first two, as in [the three-direction comparison](https://github.com/amcnamara/research-complexity/blob/f2f612c3af72fff15f9cf1fd9c37e7fedfd6df87/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-transverse/result.md#why-testing-only-two-horizontal-slopes-cannot-settle-half).

Sum over the three bases and every block. The total excess is at most

```math
6\sum_B\frac{|B|\sqrt{|B|/h}}{(1-\epsilon)^{3/2}}
\le\frac{6N\sqrt{L_*/h}}{(1-\epsilon)^{3/2}}.
```

The sum of the multiplicities $n$ over all rows is $N$. Combining the two score bounds proves (1).

This calculation concerns a cover by small row sets. The lists extracted from an arbitrary protocol in the [communication converse](proof.md#one-record-for-all-four-directions) are sets of letters which can have positive density. No step above turns them into a cover by small row blocks of comparable cost.
