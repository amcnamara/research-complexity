# A linear clock for checking agreement between donor blocks

**SOURCE · one-tape-time · tape-dec27 · source.** This is a statement about the original distribution of YES inputs and probability of accepting fixed words. There is one answer. The machine may reject YES inputs outside the donor image.

## The actual source

Use [Khanukov v1.0.1, source and circuit theorem](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Distribution.lean#L15-L42), with the [original address order and row map](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/WordSource.lean#L21-L67). Restrict to the infinite subsequence where $n$ itself is a power of two. Keep **every** integer threshold in the window

```math
N=2^n,\qquad n\ge8,\qquad 2^{21}n^3\le S,\qquad 64nS\le N .
```

Let $Y$ be the truth tables with circuits of at most $S$ binary AND or OR and unary NOT gates, with free inputs, constants, fanout and choice of output. The input is the table alone in increasing binary order, low address bit first in the indexing convention. Set

```math
r=\lfloor S/(64n^2)\rfloor,\quad g=\lfloor\log_2 r\rfloor,\quad K=gr,
\qquad P=2^{\lfloor\log_2 n\rfloor}=n,\qquad M=N/n .
```

Fix the source's power basis of $`F=\mathbb F_{2^n}`$ before the machine. In the input, row $i$ occupies positions $`i\cdot n,\ldots,i\cdot n+n-1`$, for $`0\le i\lt M`$. Its field address $`a_i`$ has coordinates given by the binary digits of $i$ from low to high. Its received value $`y_i`$ is the field element whose coordinates are the row bits in order. All lanes are present. A donor has $`y_i=p(a_i)`$ everywhere, with $p$ specified by $K$ uniform independent field coefficients in degrees zero through $`K-1`$. The machine can depend on the length, threshold and basis. It is fixed before the coefficients and the fresh coins. Nothing in the proof changes the distribution.

## A finite probability law

Let $R$ be the least power of two at least $K$. We have $`K\le R\lt 2K\le S/(32n)`$ since $`g\le n`$. Thus $R$ divides the power of two $M$. Partition the input into $`B=M/R`$ consecutive blocks of $R$ rows each. The address set of each block is a translate of the **same** binary subspace $V$ spanned by the first $`\log_2 R`$ basis elements. This uses the aligned order of the original rows.

Each block $i$ of any input determines a unique polynomial $`p_i\in F[X]`$ of degree below $R$ by interpolation on its addresses. Let $`b(y)`$ count the boundaries where $`p_i\ne p_{i+1}`$. Put $`E=\mathbb F_{2^{2n}}`$ with a fixed embedding of $F$. Draw a separate uniform $`\beta_i\in E`$ per boundary, independently. The final answer requires agreement of the two polynomials there at their common $`\beta_i`$. All donors pass surely. For each fixed input the exact probability is

```math
p_y=\prod_{i=0}^{B-2}
\frac{|\{z\in E:p_i(z)=p_{i+1}(z)\}|}{N^2}
\ \le\ \left(\frac{R-1}{N^2}\right)^{b(y)}
\ \le\ N^{-b(y)} .
\qquad (1)
```

A nonzero difference has at most $`R-1`$ roots. Overlapping blocks cause no independence problem. Each predicate for the fixed word is a function of one fresh point. Two independent schedules on that same word accept jointly with probability $`p_y^2`$.

## Two registers per current evaluation

At a point $z$ maintain a pair $`(d,t)`$ of extension elements. Start at $`(1,0)`$. On a new address and value $`(a,v)`$ use the old pair for the simultaneous assignment

```math
(d,t)\ \longleftarrow
\big((z-a)d,\ (z-a)t+vd\big).
\qquad (2)
```

After visiting the set $U$ of nodes in the block, $`d=\prod_{a\in U}(z-a)`$ and

```math
t=\sum_{a\in U}y(a)\prod_{u\in U\setminus\{a\}}(z-u).
```

In a complete block the Lagrange denominator for every node is $`D=\prod_{v\in V\setminus\{0\}}v\ne0`$, since the differences from that node run through the same subspace. Hence the final value is $`Dp_i(z)`$. Equality of these values is exactly the desired test. No inverse is required, even for $`z=a`$.

## Tape and control costs

Use the [local model](https://github.com/khanukov/mcsp-adaptive-splicing/blob/0e8c140844593eb0e6e868521a9842d5d59e494f/Machine.lean#L22-L57). The one-way input may pause and the initially zero semi-infinite work tape is binary. Both heads start at zero. The following bounds count bit steps. The finite transition table is allowed to depend on the length, as in the source bound. Its state count matters.

1. Reserve a constant number of consecutive binary registers of width at most $`2n`$ starting at work cell zero. Store the row counter, values, two points, two pairs from (2), the preceding block's outgoing result, a sticky comparison flag and scratch. A fixed sweep over these cells costs $`O(n)`$ steps. The control counts offsets and program positions in $`\mathrm{poly}(n)`$ states. At no point does it need an uncharged copy of the row index. Row increment, the detection of block boundaries by low counter bits, and detection of the first and last block use complete sweeps independent of data.
2. Choose binary coordinates of $E$ extending the given basis of $F$. Each field addition is a bounded number of sweeps. For multiplication, split both $`2n`$-bit operands into sixteen chunks of $`n/8`$ bits. For each of the 256 pairs, scan the two chunks into the control, retaining at most $`n/4`$ bits. The product of the two zero-extended chunks in their prescribed positions is a fixed function of those bits. For each output position the transition table either toggles or keeps the current scratch bit according to that function. Scan all $`2n`$ output positions. Bilinearity gives the entire product by XOR accumulation. The head walks, scans, returns and clearing take $`O(n)`$ steps per pair. Offset, operation, carry and chunk values together use at most $`\mathrm{poly}(n)2^{n/4}\le N`$ states for all sufficiently large $n$. The constant number of chunks does not grow with the threshold. This is a nonuniform time bound.
3. At the start of a block with a right neighbor draw the new point by $`2n`$ independent local fair choices, writing successive work bits with input paused. Each point is used in its two incident blocks. In a block with a left neighbor retain the incoming point and the preceding outgoing result. As each row is read, copy the $n$ bits in one scan, advancing the input once per bit. Pause for the updates at at most two points. Initialize new pairs at the start of each block. At the end compare the incoming evaluation with the retained result by a full scan and update the flag. Retain just the outgoing point and outgoing result, counter and flag between blocks. Clear scratch, normalize control and return the head to zero. Keep the same time and motion even after failure.
4. Accept only on the final marker and a clear failure flag. All comparisons are internal. There is no earlier final state. Length $N$ is the only length under test. A premature marker or extra data can be rejected. On that length all preparation, $`2n(B-1)`$ random choices, input steps, pauses, work, clearing and final marker inspection take at most $`c_0 N`$ steps for an absolute constant $`c_0`$. There is no clock oracle. The first and last blocks can use fixed special routines. All words and all schedules at the length have the same transition counts per row.

## What has been checked

[Rolling.lean](Rolling.lean) proves the empty state, the register invariant under insertion, the common denominator, the scaled interpolation identity, recovery of a degree-bounded polynomial and equivalence of the comparison. [Edges.lean](Edges.lean) checks the root estimate and the product count for independent points, with an arbitrary finite edge index. `RepeatDonor.tapeBound` combines these for equal-sized cosets in the evaluation field. The theorem allows arbitrary pairs of blocks, so using the same block on successive edges is permitted. The equality of the clocked tape computation to the register process, field embedding and cost accounting are by hand.

Use Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. In a scratch directory with these two files and the scratch directory and built package libraries on `LEAN_PATH` run

```sh
for module in Rolling Edges
do
  lean -j2 -t0 -DwarningAsError=true -o "$module.olean" "$module.lean" || exit 1
done
```

The eight axiom queries give only `propext`, `Classical.choice` and `Quot.sound`. This is the probability law for a fixed word. Turning the number of unequal neighbors into a guarantee for **every NO** also requires a circuit bound on tables with few changes.
