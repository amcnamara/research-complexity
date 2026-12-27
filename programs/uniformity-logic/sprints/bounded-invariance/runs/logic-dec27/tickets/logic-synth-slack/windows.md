# Distinguishing nearby positions in a finite computation grid

Fix a blank machine with a finite number of one-sided tapes. Use a finite alphabet and local tests as follows. For every integer $`L\ge2`$, **if there is no accepting computation of side below $L$**, an array of side $`S+L`$ satisfying the tests has distinct $S$ by $S$ subarrays at all offsets in $`\{0,\ldots,L-1\}^2`$. Here a computation of side $w$ has $`w-1`$ steps and $`S=4KL`$ for one fixed, effectively obtainable integer $K$. Every accepting computation of side $w$ still gives an array on the $w$ by $w$ torus. These assertions concern only finite patches. No assumption about the extendibility of a patch is allowed.

## A finite consequence of self-simulation

Use [Durand, Romashchenko and Shen, Section 2.1, definition of simulation and Theorem 2](https://arxiv.org/pdf/0910.2415#page=5). A nonempty finite set $T$ of Wang tiles has a self-simulation $U$ with zoom $`a\ge2`$. It injects tiles into internally matching $a$ by $a$ blocks. Two tiles match in a direction exactly when their blocks match there. Every tiling of the plane by $T$ decomposes on a unique grid into such blocks. Arbitrarily large matching squares exist by iterating $U$ on any tile.

A phase records the residues of the center modulo $a$ relative to a grid of blocks. Say it fits a square if every whole block of that grid contained in the square belongs to the range of $U$. Radius $r$ means side $`2r+1`$. Two finite tests suffice.

1. For some $`r\ge a`$, every internally matching square of radius $r$ has **at most one** fitting phase. Otherwise two fixed distinct phases fit arbitrarily large centered squares, by finiteness. Take a diagonal subsequence stabilizing each fixed window. Every complete block in either phase in the limit lies in a stabilized window. This gives two decompositions of a plane tiling.
2. For some $`R\ge r+1`$, every internally matching square of radius $R$ has a fitting phase **on its central square of radius** $`r+1`$. Otherwise pass to a plane limit with no phase on that fixed smaller square. This contradicts existence of the decomposition. No fit is required near the outer boundary.

Hence each point at margin $R$ from the edges has a phase determined by its radius $r$ window. Adjacent such points specify the very same grid in absolute coordinates. Indeed a phase fitting the larger central square around one restricts to the radius $r$ windows of both. Thus on the entire inner rectangle there is a single grid, and every full block there is a $`U`$-image by looking from one of its points. The inverse images of these blocks form an internally matching rectangle.

These data can be found by dovetailing over finite tile tables, zooms, injections and both radii. Check internal matches, both directions of matching equivalence, nonemptiness, and the two finite tests exhaustively. The theorem and compactness prove termination. Any passing data suffice by the argument just given and iteration of the injection. This charges even an extremely large search as a single fixed effective setup cost.

### Short periods

Set $`K=2R+2a+4`$. A matching square of side $h$ cannot have a nonzero period vector $z$ of maximum norm $t$ if

```math
 h+K\ge 2Kt .
```

Period here means equality whenever both a position and its translate lie inside. To prove the claim take a counterexample with smallest positive $t$. We have $`h\ge Kt`$, so two positions differing by $z$ fit inside the rectangle inside the margin of width $R$. Their radius $r$ windows agree. Their phases coincide in a common grid, so $a$ divides both components of $z$.

Remove the margin and keep all whole blocks of this grid. Decoding and taking a square of the smaller decoded side $`h'`$ gives

```math
 a h'\ge h-2R-2(a-1)\ge h-K,\qquad
 a(h'+K)\ge h+(a-1)K\ge 2Kt .
```

The decoded square has period $`z/a`$ because corresponding blocks are identical and $U$ is injective. This contradicts minimality at $`t/a`$. In particular, a matching square of side at least $`2KL`$ has no nonzero period of maximum norm below $L$. The finite tests above are important here. An assertion only about periods of complete plane tilings would leave a gap.

## Finite arrays with cuts

Use the marks, signs and indexed instructions in [the receiver's square test](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md). Replace the row multiplier fields by one tile of $T$, requiring a match on each uncut edge. For the finite array argument use the following exact local conditions.

* Marks $X$ for first columns are constant vertically. Marks $Y$ for first rows are constant horizontally. Cut a right step into an $X$ and an upward step into a $Y$. The source of a cut is last in that direction.
* The three signs in increasing horizontal order have allowed uncut transitions $`(-,-),(-,0),(0,+),(+,+)`$. Forbid positive at a first column and negative at a last column. Vertically use the same tests with signs reversed. Thus a complete segment between consecutive marks, including the first mark but excluding the next, has one zero. Any uncut segment has at most one zero.
* Each complete rectangle between cuts obeys the computation checks. On each row one transition index, or the accepting halt on the last row only, is propagated across uncut edges. It includes the source state. The first row is blank with initial state and each head exactly on the first column. Before the last row, check head reads, forbid outward moves, and demand the next state, writes or unchanged symbols and exactly the head arrivals from adjacent cells or stays in the next row. Ignore arrivals across cuts. These tests use only the cell, left, right and next time neighbor. Horizontal and vertical boundary tests use the marks at the cell and its successors. Induction from the first row gives a genuine computation. The signs make each such rectangle square by counting its zeros in both directions.

All internal constraints used below are checked inside the array. Missing edges outside it impose no conditions. A genuine computation of side $w$ fits the torus with first row and column at zero, sign of column minus row, and a matching square cut from an iterate of $U$. The machine moves at most one position per step, so no right overflow occurs.

## Why two offsets cannot agree

Assume there is no accepting side below $L$. Work inside an array of side $`S+L`$ passing the tests. No two distinct $X$ columns can have distance below $L$. Otherwise choose consecutive ones at gap $`d\lt L`$. Between them each row has a zero in the same $d$ columns. A run of rows with no intervening $Y$ cut has length at most $d$, since within each column there can be at most one such zero. More than $2d$ rows therefore force two $Y$ marks and hence a complete rectangle of width $d$. It must be an accepting square, a contradiction. The same argument works with the axes interchanged, using the reversed signs.

If two of the indicated subarrays agree, let $z$ be the difference of their offsets. Suppose its horizontal component is nonzero. There can be no $X$ anywhere in the first subarray, since the matching point in the second would give a second $X$ column at distance below $L$. There is at most one $Y$ row in the first subarray. Indeed two consecutive ones there would leave fewer than $S$ rows in their segment. Each of the $S$ columns there would need a zero while each row could supply at most one. If only the vertical component is nonzero, exchange these two arguments.

Consequently we can retain a square of side at least $`S/2=2KL`$ inside the first subarray with no cuts inside it, deleting the possible single marked line and taking the longer remaining interval. Its tile field has period $z$ wherever both points lie in this square by equality of the translated subarrays. This contradicts the short-period bound. This argument also excludes a displacement diagonal to the two axes. Ruling out short cycles in the individual coordinates alone would miss that case.
