# Moving a named column without changing the machine

WIDTH · [Realization](../../../../../../OBLIGATIONS.md) · Candidate geometric lemma

We use the [original digit, multiplier, sign and carry rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#no-unmarked-finite-orbit) on a square of side $s$, with horizontal and vertical cuts entering column and row zero. The construction keeps the physical history fixed. It will encode a sum of many independent bits in the **absolute column** of a name while its full local data use only a bounded number of them.

## Space and time

Take $`g\ge 2`$ switches $`z_i\in\{0,1\}`$, an integer period $`P\ge1`$ and

```math
 L=10^7 P^2(g+1)^2,\qquad \eta=P/L,\qquad T=96Pg.
```

Use $`2g+1`$ adjacent blocks of $L$ columns each in a row interval from $`t_*-T`$ to $`t_*+T`$. Keep away from both cuts, with one spare row at each end. Throughout this rectangle require that the sign of column minus row is constant and that the physical configuration fields, including the head bits, are periodic in the horizontal direction with period $P$ within each row. The repeated joint instruction can vary from row to row. The middle block is called central. Pair each of the $g$ blocks to its left with one to its right in the same order.

Use an auxiliary real variable $`u\in[0,s]`$ for horizontal boundaries. For pair $i$ let $`b_i(u)`$ rise linearly from zero to one on its left block, stay one to the beginning of its right block, decrease linearly to zero on the right block and be zero elsewhere. For amplitudes $`a_i(t)\in[0,1]`$ set

```math
 G_t(u)=u+P\sum_i z_i a_i(t)b_i(u),\qquad F_t=G_t^{-1}.
```

At an interior point at most one summand has nonzero derivative, so the slopes of $`G_t`$ lie in $`[1-\eta,1+\eta]`$. It fixes both exterior endpoints. The true integer columns remain where they are. $`F_t`$ will be used **only** in making the geometric letters.

## Slopes with enough room

Choose $`\alpha_t\in(1,6)`$ on the whole square by rotation through $`\log 2`$ modulo $`\log 6`$ in the logarithmic coordinate. Thus $`\alpha_{t+1}`$ is either $`2\alpha_t`$ or $`\alpha_t/3`$. Include one unused successor at the end. We may require throughout the rectangle and the two spare rows

```math
 1+\eta\le\alpha_t\le6(1-\eta),
 \qquad
 \alpha_{t_*}=\tfrac32+\delta,\qquad
 \frac{1}{20(g+1)}\lt\delta\lt\frac{1}{10(g+1)}. \qquad (1)
```

Indeed, each offset excludes at most $`4\eta`$ of logarithmic length from the circle. Even $`(2T+5)4\eta`$ is less than $`1/(50(g+1))`$, while the allowed central interval has logarithmic length greater than that. Remove also the finitely many exact endpoint hits throughout the full time range. All choices can be made effectively, for example by enumerating rationals at the centre and testing the two rational multiplier steps forwards and backwards. This uses freedom of the finite test, which prescribes no initial slope. The slope one used for a particular [existence construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used) is optional.

Start all amplitudes at zero. Give each switch in turn $`96P`$ steps before $`t_*`$ to rise from zero to one, adding $`1/(32P)`$ on the first $`32P`$ doubling steps in its interval. Every three steps have a doubling and a division, since three consecutive doublings or two consecutive divisions are impossible. All amplitudes are one at $`t_*`$. Give each in turn $`96P`$ steps afterwards to return to zero using the same decrement only on divisions. Outside the rectangle all amplitudes are zero. At one row transition at most one amplitude changes.

## The finite letters

Let $`(p_t,q_t)`$ be $`(2,1)`$ or $`(1,3)`$ according to the chosen slope step. At each integer boundary $x$ put

```math
 Q_t(x)=\lfloor\alpha_t F_t(x)\rfloor,\qquad
 C_t(x)=p_t Q_t(x)-q_t Q_{t+1}(x).
```

Use digit $`Q_t(x+1)-Q_t(x)`$ at column $x$ and carries $`C_t(x),C_t(x+1)`$. The digit is between one and six by (1) and the inverse slope bounds. Outside the deformation this is the ordinary floor construction. Horizontal carry joins and vertical difference equations follow by subtraction.

The carry range is important. At a change $`G_t`$ varies by at most $`1/32`$ uniformly, so $`F_t`$ varies by at most $`1/(32(1-\eta))\le1/16`$. On a doubling, $`F_{t+1}(x)\le F_t(x)`$, since the forward map can only move right. Writing $`r=\alpha_t F_t(x)`$ gives

```math
 C_t(x)=-\lfloor 2\{r\}-e\rfloor,
 \qquad e=\alpha_{t+1}(F_t(x)-F_{t+1}(x))\in[0,1/2].
```

This uses fractional part $`\{r\}`$. On a division the inverse can only move right. With $`r=\alpha_{t+1}F_{t+1}(x)`$ we have

```math
 C_t(x)=\lfloor3\{r\}-e\rfloor,
 \qquad e=\alpha_t(F_{t+1}(x)-F_t(x))\in[0,1/2].
```

Both are in $`\{-1,0,1,2\}`$. Use the unchanged flags, signs and actual machine letters. These are valid geometric choices in every graph of the family.

## Naming the cells

Use the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md#changing-the-cell-test). Give each true row a private pool of names. Here a packet is the list of names of the fixed graph slots for one cell, with the root, arms, attached leaves and tail slots distinguished. Only the corner has a shortened tail. Set name one aside for the isolate, the remaining first-half names for tails and the second half for all other slots. A true cell uses the whole packet and the graph joins and leaf attachments prescribed by its letter. No name encodes a column supplied to the local test.

In row $t$ set $`d_i(t)={\bf1}_{a_i(t)=1}`$. If $`z_i d_i(t)=1`$, remove the last $P$ packets of the right block of pair $i$ and append them to its left block in order. Concatenate the resulting lists in block order, leaving the central list itself unchanged. Use these packets at the actual successive columns. In particular the central list has shifted to the right by

```math
 P\sum_i z_i d_i(t).
```

All changes stay in the rectangle. Packet moves preserve physical column residues modulo $P$ since $L$ is a multiple of $P$. The row of each name is fixed. For every central packet of original column $y$, its true column at the distinguished time is exactly $`y+P\sum_i z_i`$.

## Why this sum is hidden on the whole square

The following bounds count dependencies of a fixed **name**, including vertical joins while packets are moving. They do not rely on restricting requests to the middle time.

Take any original block boundary $u$. The corresponding boundary of the packet lists at row $t$ is

```math
 J_t(u)=u+P\sum_i z_i d_i(t)b_i(u).
```

For a packet, its current block and offset from that block's list start can be found by reading at most its pair's switch. This holds also for the transferred packets. A boundary of its cell can now be expressed as $`x=J_t(u)+r`$ for the block start $u$ and local offset $r$. Computing $x$ absolutely could use many switches. Instead subtract $`J_t(u)`$ in all comparisons.

1. At all original block boundaries $v$, the difference $`G_t(v)-J_t(v)`$ uses at most the one fractional amplitude. For $`G_{t+1}(v)-J_t(v)`$ the same bound holds up to the currently changing switch. Each difference has absolute value at most $P$ since the slots for changing amplitudes are disjoint and their endpoints integral. Similarly $`J_{t\pm1}(v)-J_t(v)`$ uses at most one switch for each step and has magnitude at most $P$.
2. For $v$ within a constant number of nearby blocks, $`J_t(v)-J_t(u)`$ is the sum of the intervening list widths with sign. Each width uses at most one switch. Hence $`G_t(v)-x`$ and $`G_{t+1}(v)-x`$ are computable locally. The actual block lengths are at least $`L-P\gt 2P+2`$. It suffices to test the current and adjacent intervals to locate $x$ in each piecewise linear map. At their endpoints use either agreeing formula. Linear interpolation from these differences and the **original** boundary coordinates computes the actual numbers $`F_t(x),F_{t+1}(x)`$. The same works for the second boundary. Thus the entire digit and carry data at this packet use boundedly many switches. Physical symbols use only a residue, the sign is constant there and the cut flags do not change.
3. To return horizontal or vertical neighbour names use instead the differences for $`J_t,J_{t\pm1}`$. They identify the neighbour's block and offset, hence packet, including a possible transferred packet. This also handles neighbours on leaving the deformation and entering the unchanged region. Exterior boundaries are fixed. Farther outside, including cut crossings, use the ordinary assignments. In particular no shift remains at the vertical wrap.

Given a graph slot one can therefore determine its letter and adjacent slots with fewer than 100 switch queries, by testing at most five blocks on each of three rows, the transferring pair and the switches in transition. This allowance includes the optional label swaps below. To reveal a whole induced ball of radius $R$ follow graph neighbours and test the complete neighbour lists of boundary vertices too. A simple subcubic ball contains at most $`3\cdot 2^R-2`$ vertices. Thus

```math
 B=1000(3\cdot2^R+1)
```

bit queries per centre more than suffice. Even adaptive choices count only the new queried switches along a branch. Every graph used is an actual accepted square. The checked roots are the intended roots by coverage and disjointness. Their true times give the same row preorder on every requested tuple. Even revealing the numerical time of every name in addition would cost no bits.

Optionally, expose each switch at a fixed place that can be separately queried. Use disjoint pairs of ordinary cells far outside the rectangle on one row. For each switch swap two losing slot names there according to its value. For instance swap the names at one fixed hub of each cell while keeping a neighbour's name fixed. A query at that neighbour distinguishes the switch by the incident name. Keep these pairs separated by more than the radius and away from the corner. Such a relabelling adds at most a constant to the cost of one local neighbour lookup, preserves every ballot and never moves a name across rows. The applications have space for these pairs.

## One geometric digit also records the parity

Take $P=1$. We may choose a central column $`x_*`$ with distance at least $g+2$ from either end of the original central list and

```math
 \{\alpha_{t_*} x_*\}\in [1/4,3/8].
```

Indeed in increments of two columns this fractional part advances by $`2\delta`$ modulo one. In $`20(g+1)`$ such steps it goes around at least once, with increment less than $`1/8`$. There is room since $L$ is larger than the required interval. For $`h=\sum_i z_i`$, both boundaries of this physical cell use $`F_{t_*}(x)=x-h`$. The fractional part at the left boundary is in $`[1/4-1/10,3/8]`$ for even $h$, and in that interval plus $`1/2`$ for odd $h$. It lies respectively below and above the threshold $`1/2-\delta`$. The digit at this **same physical coordinate** is one for even $h$ and two for odd $h$. This digit is an actual part of the square letter. The indexed machine tag is unchanged.
