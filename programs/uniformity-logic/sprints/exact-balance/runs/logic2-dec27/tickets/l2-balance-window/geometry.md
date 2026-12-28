# One silent cell on arbitrary even orders

Use the same [notation and ledger](ledger.md), now with **any** $`N\ge 2c`$, total order $2N$ and $`c-1\le D\le2c-2`$. In particular $K$ need no longer be a scheduled area. More than one success is required. This gives an exact criterion at the input order. Its table of exceptional small pieces is finite and effective for the fixed sentence. Its genuine-square sums still require the actual accepted set $S$.

## Criterion

Take $u$ genuine squares with total area $P$, allowing repeats, with $P=0$ when $u=0$. In addition choose one of the following rows. Use $H$ for the additional area, $g$ for the additional corners and $f$ for missing eligible votes.

| Additional piece | $H$ | $g$ | $f$ |
|---|---|---|---|
| None | $0$ | $0$ | $0$ |
| One rectangle with its only failure at its corner | $w^2$ or $w(w+1)$ | $1$ | $c-1$ |
| One rectangle with its only failure away from its corner | $w^2$, $w(w+1)$ or $w(w+2)$ | $1$ | $c$ |
| One orbit missing a cut family with just one failure | At most $63{,}180$ | $0$ | $c$ |

For a **decision** test, keep just the smallest attainable loss for each pair $`(H,g)`$. Above a fixed effective area bound all three listed rectangle shapes occur with their least displayed cost, using positive integer $w$. For smaller areas test the actual shape and rule as specified below. Require $`m=P+H>0`$ and set

```math
a=u+g,\qquad R=2N-2cm+a .
```

Require $`R\ge1`$. For given pieces the minimum achievable shortfall is

```math
E=N-cm+a+f-[R\ne2]. \qquad (1)
```

The answer is yes exactly if a choice gives $`E\le D`$. This uses a finite range for the genuine sums. By the ledger $`a\le2D+1`$ and $`|N-cm|\le D`$, the latter because $`a+f\ge1`$. Enumerating the possible pieces and summing from $S$ is a characterization. It supplies no fast method of learning $S$.

## Why the checked cells close up

If every cell has a success, the earlier [complete-cell argument](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md) applies. Otherwise there is exactly one silent cell by the proof of [the ledger bound](ledger.md#a-silent-cell), which uses only (1) of that note and the budget for this conclusion. Also $`r\le2c-2`$ for the number of uncovered nonisolated vertices.

The [two levels of parsing](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#exact-neighborhood-checks) are important. A checked cell requires a complete **first-level** parse at each neighbor, with the [prescribed shortened tail](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md). Here is why even such a parse must be disjoint from a checked cell unless it coincides with it.

Call a degree-three vertex without a leaf neighbor a hub. The parsed hubs are hubs in the graph. In a checked cell every arm position and every side leaf has exactly one hub within the arm length. The full matched reverse arm prevents any earlier exit. The route through the join from arm depth $i$ has length $`2k_0+1-i>k_0`$ to the opposite hub for arm length $k_0$. A checked tail can reach any hub only through its own root. Thus at every checked position there is **at most one** hub within $k_0$, and if present it belongs to the checked cell. If the same position belongs to a first-level parse as an arm vertex, a side leaf or a hub, that parse has a hub within this radius. If it is on the parsed tail, its unique nearest hub is the parsed root, also the nearest hub in the checked parse. In every case there is a shared hub. The singleton depth codes fix its role and inward connection, hence the same root, letter and full parse. This uses no outward matching assumption on the first-level parse.

A disjoint parsed neighbor would occupy at least $2c-1$ uncovered nonisolated vertices. This is too many. Hence every neighbor is checked. The matched joins give two permutations $P_h,P_v$ on all cells with inverses, and no edge leaves this union. Every eligible position of each passing cell now votes. The only loss is one whole tail. The silent cell must fail its letter rule, since its own structure and all the checked destinations are present. In particular $r=1$ is impossible for the remaining nonisolated graph.

At all but possibly one cell, the two permutation compositions agree. Two bijections of a finite set agreeing off one point also agree there. Similarly a first-column flag invariant along all but one vertical edge is invariant everywhere by following its cycle. The first-row flag is horizontal-invariant by the same argument. Therefore even a skew orbit has commuting moves and propagated flags. Only the letter comparisons at a single source can be missing.

## Both cut families

Use the [inverse coordinates from the cuts](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#extraction-and-realization) in each orbit with both flags. Walk back to the nearest first column, then to the nearest first row. Commutation and the propagated flags give disjoint rectangles with these coordinates, even if across-cut joins are shifted. The actual [machine tests](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/local.md) ignore incoming heads from outside the segment. The sign, digit, tag and history comparisons that cross a cut in their tested direction are omitted. Closing each rectangle separately with modular edges preserves every test result. All rectangles avoiding the failure are genuine squares by the original argument.

Every fully checked line segment has exactly one zero sign. The damaged row can have zero, one or two. Removing one outgoing comparison leaves at most two uncut paths, each with at most one zero. The same holds for the column. Counting the same zeros in the two directions bounds the side difference by two. If the failure is at the corner, count zeros **away** from that corner. The damaged row and column each contribute at most one away from the corner, so the difference is at most one.

### Realizing the large shapes

Use modular successors, first flags on the axes and the usual [digit and carry construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) on each row. That construction works for every rectangle. Take height $w$ and width $w+b$ for $`b\in\{0,1,2\}`$. Here $b$ denotes only the extra columns. Coordinates $i,j$ start at zero.

* For $`b=0,1`$ use the sign of $i-j-b$. For $b=1$ the only bad endpoint test is the first vertical sign at the corner. Put a [projected walk](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/result.md#a-projected-walk-at-every-required-length) of length $w-1$ on the rows with no heads, all symbols blank and a final accepting tag. Only the corner fails, including initialization.
* For $b=2$ start with the sign of $i-j-2$, setting the signs at $(0,0)$ and $(1,0)$ to zero and positive respectively. Row zero now begins zero, positive, zero. Column one begins positive, negative. The only forbidden outgoing comparisons are at $(1,0)$. Every other row, column and endpoint test holds. In particular the last column's bottom sign is zero.

For this second construction, fix a genuine old accepting path of $t$ transitions. For example use the immediate inner acceptance from the [original CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md). Use the [rescaled joint table](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md) with counter width $k$. Start with all real heads. On the first transition the extra tape writes its marker and moves right. **Omit just the arrival of this head at column one** in the next row. The arrival test is made at $(1,0)$, the already damaged source. Copy the marker thereafter with no auxiliary head. Keep all old heads, writes, moves and reads correct. The interior rows of each block have a stay-and-copy variant for every old scan tuple. Ignoring the now headless extra scan allows the short path of $k+5$ ticks per old edge, with arbitrary extra repeats at the carry state. The old heads move on only the $t$ old edges, so fit. No later auxiliary head appears. All $w-1$ transitions and the stop can be supplied when $`w-1\ge t(k+5)`$. This realizes a difference of two with exactly one failed **noncorner**. Using a headless initialization here would lose a second cell.

Consequently it suffices to enumerate the two orientations of the rectangles with smaller side below $`1+t(k+5)`$ using all actual letters and checking the location of the single failed test. The same bound suffices for the first two shapes since the projected old path can use these same $t$ edges. For a fixed area and corner count, a cheaper available shape can replace a dearer one for existence at tolerance.

## Missing cuts give only bounded exceptions

Work in a transitive orbit. Fully good orbits have both families by the original rule. The following bounds apply to the orbit containing the failed cell. A wholly uncut sign cycle has no zeros, or at most one if damaged. A cut direction has at least the number of first flags minus one zeros, by counting the intact line segments. Thus with only one cut family there are at most two first flags in that orbit.

**Only first rows.** Every horizontal cycle has length at most two, since a marked row is marked throughout and the vertical permutation cycles through equal-length horizontal cycles. Exclude the at most two row transitions into marked rows and the transition out of the damaged row. On every remaining step the positive horizontal digit sum doubles or divides by three, by cancellation of the uncut horizontal carries. The sum is at most twelve and cannot repeat along an uninterrupted run. There are at most $`3\cdot12`$ rows, hence at most 72 cells.

**Only first columns.** The at most two horizontal segments starting at the column flags cover the orbit. Vertical translation cycles these segments with equal lengths and fixed relative positions. Remove the column position of the failed cell from every segment for this count. On either remaining interval the vertical cycle of length one or two has digit sums $S_i$ satisfying

```math
p_i S_i-q_i S_{i+1}=e_i,\qquad (p_i,q_i)\in\{(2,1),(1,3)\},\qquad |e_i|\le3 .
```

This uses cancellation of the interior horizontal carries and the two endpoint carries. For one step $`|p_0-q_0|\ge1`$. For two steps the nonzero coefficient $`p_0p_1-q_0q_1`$ multiplies $S_0$ with error at most $`2\cdot3+3\cdot3=15`$. Either way the interval length is at most 15. At most $`2(15+1+15)=62`$ cells occur.

**Neither family.** Cycle through the horizontal rows, with the row containing the failure last. Even on that row the multiplier pair is constant, since all remaining horizontal equalities connect the row. The good rows give exact steps. In the damaged row the good cells form a path with total discrepancy at most three from the endpoint carries, and the missing cell contributes at most 17 in absolute value since digits range from one to six. The last row equation thus has error at most 20.

Let $u,v$ count the doublings and divisions on the good rows only. If the first row sum is $S_0$, the last is $`2^u S_0/3^v`$. Thus $`S_0=3^v d`$ with positive integer $d$. Including the last multiplier gives exponents $U,V$ with $U+V$ the row count and

```math
1\le d\,|2^U-3^V|\le20 .
```

The lower bound uses positive row count. [The finite certificate](checks.py) takes $`M=512\cdot243\cdot17\cdot641`$. It checks periodicity of powers of two starting at exponent nine with period 5184 and powers of three starting at five with period 640 by a single endpoint equality for each, then compares the two full periods modulo $M$ at every signed distance from $-20$ to 20. There are no matches. If $`U\le8`$ then $`V\le5`$, and if $`V\le4`$ then $`U\le6`$. Thus the row count is at most 13, and the width is at most $`S_0\le20\cdot3^5`$. This proves the bound 63,180 without any conjecture. The computation is part of this proof.

Enumerate pairs of commuting permutations on at most this many cells and the finite alphabet to obtain the exceptional orbit list. Require transitivity, a missing flag family and exactly one failed source. These finite bounds are for existence of a computable reduction. They are far beyond a practical enumeration.

## Assembly at the identical order

Realize the selected pieces by the same port construction. Modular closure of each rectangle and disjoint union leave every required check in force except the designated failure. A single isolate votes, whereas two or more isolates are all silent. If $R=1$ use one isolate. If $R=2$ only two isolates work, since a lone nonisolated leftover is impossible. For $`R\ge3`$ use one isolate and a path on $R-1$ vertices, which cannot supply a hub. These choices give (1) and minimize it by the isolate rule. The guard holds since a cell supplies nonadjacent nonisolated vertices. All specified graphs have the original size, simplicity and degree bound.
