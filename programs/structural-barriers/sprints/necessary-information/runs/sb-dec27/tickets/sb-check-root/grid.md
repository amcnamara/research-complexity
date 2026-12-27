# A missed column on a fractional grid

This is the frozen adverse test for the [chain claim](../../../../../../OBLIGATIONS.md) at the [reviewed revision](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md). It separates guessing one common answer at the observer from issuing a report that the reader can use with its column.

## A nonintegral optimum with many overlapping questions

Take $`r\ge1`$ rows, $`c\ge2`$ columns, five tags and $`L\ge3`$ clones. The supplier knows a word $`u\in[c]^r`$, a tag $j$ and three bits $s$. A question $`z=(i,a,k,t)`$ specifies a row, column, tag and clone. The supplier condition is $`a=u_i`$ and $`k\ne j`$. The observer specifies a row $h$, a slot $l$ of $s$, a bit table $V$ on the columns and a mask on column, tag and clone triples. It requires $`i=h`$ and mask membership. The answer is

```math
s_l\oplus V[a].
```

The exact sender knows $`u_h`$ and sends this bit. The randomized supplier uses the public tape to omit one of its three bits with probabilities $`1/2,1/4,1/4`$ and sends the other two in order. A public independent fair bit fills the omission, so even the worst slot costs error only $1/4$. The first decoder knows $a$.

For each cell $`(i,a)`$ and each tag subset $S$ of size two or three use the rectangle requiring $`u_i=a`$ and $`j\in S`$ on the left, that same cell and $`k\notin S`$ on the right, with all clones. Weight it $`p/3`$ for size two and $`(1-p)/3`$ for size three, with $`0\le p\le1`$. Each unequal ordered tag pair has three extensions of each size. Thus the weight on each legal pair is one and the total is $`10rc/3`$.

Conversely, choose the word, supplier tag and row uniformly and independently, then a uniform different tag. Fix signs and clone. A nonempty rectangle touching $d$ different rows on the right fixes the word on all $d$ and separates its sets of left and right tags. Their sizes have product at most six. Its probability is at most

```math
c^{-d}\frac{d}{r}\frac{6}{20}\le\frac{3}{10rc}.
```

Here $`d\le 2^{d-1}\le c^{d-1}`$. Integrating the cover inequality gives $`w=10rc/3`$ exactly. Clone count and the input distribution used for a protocol test do not enter this calculation.

## What the small sample loses

Use $`r=c=16`$, $`p=1/32`$, supplier tag zero and two words differing only in one target row, with respective columns zero and one there, in zero-based notation. Fix the same three bits and an observer separating the two columns by its table. Use reader tag one. Give two observers masks on clones $`\{0,L-1\}`$ and $`\{1,\ldots,L-1\}`$ respectively, unrestricted otherwise. Their common clone can carry arbitrarily small positive probability. A rule wrong just on this clone can have arbitrarily small average error and unit error there.

Consider a rule in which the supplier reveals its original first labels and just the membership bits of $`m=\lceil\sqrt w\rceil=30`$ independent rectangles drawn proportionally to weight. Even all three supplier bits can be revealed for this test. The observer must commit to the answer **itself**. For one draw, the total unnormalized mass distinguishing the left inputs is

```math
2\left(4p/3+6(1-p)/3\right)=95/24.
```

Only the two target cells with left tag zero can distinguish them. Couple all tapes on the two inputs. If their membership bits coincide throughout, the observer commits to the same bit and errs on at least one. Consequently the worse fixed input has error at least

```math
\frac12\left(1-\frac{95}{24w}\right)^{30}\gt0.43.
```

This falsifies the restricted rule. The two reader questions have **different columns**. In a chain the observer can send a table. For $`r\gt c`$ use the two original bits and send the $c$ predictions indexed by column. For $`r\le c`$ append the whole word in $`r\lceil\log_2 c\rceil`$ bits to the first message and send one prediction. Both are fixed layouts, with error at most $1/4$ on every legal input, and both lengths are $`O(\sqrt w\log(w+2))`$. The reviewed proof samples $`\lceil8w\rceil`$ tiles publicly and compresses their use. It need not make a small public sample hit every relevant column.

## Replay

Run `python3 -B grid.py` in this directory. [The exact checks](grid.py) enumerate nonempty common right sides over all left subsets on four grids, test both layouts on 14,400 choices of word, signs, row, slot and table over six grids, and evaluate every public tape. They sum twelve weighted covers and check the strict collision inequality by rational arithmetic. The clone example uses two symbolic support points per observer, up to $`2^{80}+1`$ clones. These tests exercise the competing explanation. They do not constitute a lower bound against arbitrary chains.
