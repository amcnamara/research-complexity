# Independent check of private lifts sharing decoded squares

**Confirmed separately on all three questions.** The lower-bound test also gives full dimension at every allowed fixed mass.

| Binary acceptance requirement | Verified lower bound | Verified upper bound |
|---|---|---|
| Full promise, private price $s$ | $`N+1\le p\le s`$ | $`s\le p+6N\lt7p`$ |
| Exactly zero and at most two positive mask masses | $N+1$ | $8N+48d+8k+4$ |
| Same, with nonzero mass fixed at $`1\le M\le 2^w-1`$ integral | $`N+1\ge dw+1`$ | $8N+48d+8k+4$ |

The linked parent is `cc-marginal-quadratic`, obligation [cover](../../../../../../OBLIGATIONS.md). I verified the hashes of all nine files pinned at `c01d4f5769b873f53e15ae2603b3fa43791c0d86`. The verdict covers the stated [square simulation](../cc-marginal-quadratic/fold.md) and [two-mask bounds](../cc-marginal-quadratic/switch.md). The alternative statistics in `common.md` and later revisions are outside this verdict.

**Independence.** I had already checked the initial, scale, dimension, equivalent, coupling, accuracy and selection questions and knew related mixture, masking, rank and carry arguments. Before opening this proof I froze that exposure and the following risks. A false shared vector could change decoded bits across a carry. A real witness might fit a spurious union of masks or a wrong total mass. Unbounded fibers might undermine the projection argument. The independent checks use affine row combinations, interval elimination, and explicit combinations of raw names. [Replays and prior work](sources.md) separate proof coverage from priority.

## Scope and full promise

For each integer $`r\ge3`$ use $k=3r$, $`d=\binom{k}{2}`$, the [registered fields](../../../../MODEL.md#the-registered-test) of width $w=dJ$ and $N=2dw$. In fact the bounds work for any integer $`w\ge1`$. Every raw name has two unsigned fields per edge with signed difference $Y$. A mask is an $r$-set $A$ with clique vector $`v_A`$. The full test requires every name of every $`Y=\sum_A q_Av_A`$ with real $`q_A\ge0`$, including zero. It forbids a negative coordinate and, at nonnegative positive total, a negative value of

```math
1-\sum_{i\in S} h_i+\sum_{i\lt j,\ i,j\in S}z_{ij},
\qquad z=Y\,\frac{\binom r2}{\sum_eY_e},\qquad h_i=\frac{\sum_{j\ne i}z_{ij}}{r-1}.
```

The required and forbidden sets are disjoint. On a mask with $`t=|S\cap A|`$ the loss is $`(t-1)(t-2)/2\ge0`$, and normalization makes a nonzero mixture a convex combination. A lift of the convex hull of the finitely many required corners exists and cannot include any other cube corner. Thus the unrestricted minimum $p$ is finite.

All systems are fixed and simultaneous, with arbitrary real coefficients, free equations and affine projection into the cube. Only $Y$ and one common vector $`a\in\mathbb R^d`$ cross block boundaries. Each block may additionally read the raw fields on at most one fixed edge. The required interpretation $`a_e=Y_e^2`$ is existential on required names. Exclusion is universal over real witnesses. No random choices or approximation are used.

The [affine certificate](tangents.md) rules out dishonest vectors even on free binary names that pass. At each nonnegative edge the absolute error of any recovered bit is at most $`a_e-Y_e^2`$ and the raw rows give $`a_e\le Y_e^2`$. An honest witness exists for every nonnegative encoding. Putting one copy of the unrestricted lift in the central block therefore suffices, including for tiny strict violations, ties and all encodings of zero. Its decision on a free name can change. The [lower check](dimension.md) uses mandatory raw names and a slice of the lift. It requires only a bounded projection. Together these give the first row of the table.

## Exact acceptance with two masks

Replace just the unrestricted copy by the following test in that same central block. Keep the full $6N$ readout cost. Let $`H=2^w-1`$. Take the OR of each recovered field to get the support adjacency. Mark a label active if its row is nonempty and put the active bits on the diagonal. List all active nonadjacent pairs before any single active label. Use the first successful candidate, or no candidate if none succeeds. For each occupied position return the corresponding closed neighborhood. Use the empty set in an unoccupied position. Call these sets $A,B$ with occupancy bits $`f_A,f_B`$.

**Completeness.** Merge equal masks. For two distinct masks of the same size there is an exclusive label in each. Every active nonadjacent pair has one label exclusive to each, since active labels sharing a mask are adjacent. Their two neighborhoods are exactly the masks. This includes one-label differences, disjoint masks, and equal weights. For one mask a single label recovers it, and for zero the list has no success. Each positive component has weight at most $H$ by reading any one edge in it. For two distinct masks each weight equals an integer reading on an edge from its exclusive label. Splitting a pure mass into equal-mask fractions changes nothing. For variable mass, disjoint masks can have total $2H$.

**Soundness.** Require $`|A|=rf_A,\ |B|=rf_B`$, real weights $`0\le u\le Hf_A,\ 0\le v\le Hf_B`$, and on every edge

```math
Y_e=u\mathbf1[e\subseteq A]+v\mathbf1[e\subseteq B].
```

All indicators are forced by the preceding bits. These equations themselves supply a genuine representation after omitting zero weights. A graph with the correct support but inconsistent edge values fails. For the fixed variant also impose the free equation $`u+v=Mf_A`$. The selector always has $`f_B\le f_A`$, and $`f_A=0`$ exactly on zero. Thus this additional equation preserves every zero encoding and enforces exactly the desired positive mass.

## Physical count

A two-input AND forces the real output into $`[\max(0,x+y-1),\min(x,y)]`$, a singleton for bits. Four inequalities suffice. OR uses complementation, and copying and NOT require equations only. Take the candidate list in a fixed order, using the conjunction of two active bits and the complemented edge bit for each pair. Consecutive prefix OR differences starting at zero are forced bits with at most one success. Sum them by endpoint and position to select rows, assigning singletons only to the first position. Each selected neighborhood entry is a sum of at most one nonzero product.

| Operation | Maximum two-input gates |
|---|---|
| Edge support | $d(w-1)$ |
| Active labels | $`k(k-2)=2d-k`$ |
| Pair candidates | $2d$ |
| Prefix OR | $d+k$ |
| Two selected rows | $`2k^2=4d+2k`$ |
| Within-set edge indicators | $2d$ |
| Total | $dw+10d+2k$ |

For a weight $u$ and forced bit $b$, enforce $`0\le t\le Hb`$ and $`u-H(1-b)\le t\le u`$. Both bit cases force $t=ub$. Charge two products per edge and four weight bounds in all. Both exact variants therefore use at most

```math
6N+4(dw+10d+2k)+8d+4=8N+48d+8k+4 .
```

No uncharged disjunction or shared selectors are needed. New coefficients in these systems have $`O(w+\log k)`$ bits. The supplied unrestricted lift in the first claim retains its own coefficients. The bounds concern inequality counts and imply no uniform construction of that supplied lift.

## Independent adversarial comparison

[masks.py](masks.py) fixes $`r=3,k=9,w=2`$ and leaves three labels isolated. It runs the continuous gate intervals on all 32,768 graphs on the other six labels. Cardinality or an uncovered positive edge rules out whole groups independent of the positive readings. For the 502 remaining supports the script checks all 145,450 arrays individually. Each edge constrains one of $`0,u,v,u+v`$. Intersecting the intervals for the two weights and their sum is exact over the reals. The comparison list comes directly from all allowed mask pairs, including fractional splits of identical masks. For distinct masks the exclusive-edge argument justifies listing integer weights.

Together the groups cover $`4^{15}`$ decoded arrays. Variable mass accepts 1,231. The fixed totals one, two and three accept 21, 211 and 401 respectively, each including zero. Every decision agreed. The [separate field check](tangents.md) treats raw duplicates. Neither finite test stands in for the all-size argument.

**Limit and next decision.** Three disjoint positive masks are required in the full problem and have three support components. Two cliques cannot cover them. The private square simulation still has to pay the unknown $p$ to handle arbitrary mixtures. A distinct follow-up would ask for $O(N)$ exact recognition of three masks without exclusive labels. For even $r$ start with three disjoint groups of $r/2$ labels and take the pairwise unions as masks. The support is complete on the active labels, so a new test would have to use values beyond the adjacency bits. These checks do not establish polynomial cost for the full promise or settle the program obligation.
