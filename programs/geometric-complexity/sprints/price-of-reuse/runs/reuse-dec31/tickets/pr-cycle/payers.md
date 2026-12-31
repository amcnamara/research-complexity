# One physical payer on every disjoint cell of a substep

**CYCLE · scalable adverse case for [test (3)](../../../../SPRINT.md) on one full register tree.** After adding $`O(n^2/\log n)`$ inequalities to any pair, the supplied product lifts admit one simultaneous choice with the following properties.

* Exactly one positive inequality pays the full unit at **every** prescribed disjoint probe for each stage $h$ and payload $j$. The same inequality works at that substep across all prefixes, masks and leaves.
* Every legal sibling switch on these witnesses can send its full demand to **one** negative inequality, indexed just by stage and hit bit. A single split therefore uses at most $td$ negative recipients across the entire tree. At each stage every one of the $m$ sources can pay exponentially much to each of the same $d$ recipients on disjoint intervals.
* On these terminal columns even optimal nonnegative diagonal weights in (3) certify at most $`(1+\delta)td`$ for any prescribed $`\delta\gt0`$ built into the addition. This order is sharp on a single path of prefixes with all crosses present.

This is an existence result for representatives, multipliers and routing on the supplied lifts. The ceiling on [all selections after a different addition](switches.md#3-a-simultaneous-upper-certificate-after-the-common-stress) uses a weaker conclusion about physical payments.

## 1. A shift of one register bit

Start as in [the switch realization](switches.md#1-setting-and-prices) at `2bda9285f62a6d53c44ee59fa98c12120d0f54e3` with arbitrary nonempty real $Q$, $`R=Q+C_n`$ and lifts of sizes $a,b$ for all objectives. Use a fixed ordinary layout and the prescribed payload steps. Let $`l_h`$ denote the physical bit of weight one in register $h$, with coordinate unit $`E_{l_h}`$. Add to both bodies the Minkowski sum of the following intervals, once per indicated index. A parameter along a direction denotes the coefficient multiplying it.

| Parameter | Direction | Range and indices |
|---|---|---|
| $`s_{hj}`$ | $`D_{hj}=E_{l_h}+E_{l_h,y_j}`$ | $`[0,1]`$, every stage and payload |
| $`v_{hi}`$ | $`-E_{l_h,i}`$ | $`[0,L]`$, every stage and data bit |
| $`r_{hk}`$ | $`-E_{l_h,k}`$ | $`[0,1]`$, every stage and every bit $k$ of a strictly earlier register |

The total cost in both product lifts is

```math
                  a+b+4\left(tm+td+r\binom t2\right).                  \qquad (12)
```

Use the same bodies for all real prices. The difference is unchanged. The overhead is $`O(a+b)`$ by dimension, including for unbounded fibers with affine projections and free equations. This can exceed a fixed finite cap. No cheap original pair is supplied.

At mask $X$ in stage $h$ the payload reading $`F_j`$ from the brief evaluates to $`\mathbf1_{\{j=k\}}`$ on $`D_{hk}`$ and to $`\mathbf1_{\{i\in X\}}`$ on $`-E_{l_h,i}`$. The closing square gives one and $`2\mathbf1_{\{i\in X\}}`$ respectively. Other stages vanish there, and different-register pairs have coefficient zero throughout. These facts follow by expanding $`z(z+1)/2-zy_j`$ and $`z^2`$ for $`z=X\cdot x-u_h`$. Every interval thus has nonnegative cost at every elementary and cumulative price. Use product duals with these coefficients on the lower bounds. Multiples sufficient for the initial pair and target still implement the whole tree for any $L$.

On a leaf with masks $`Y_g`$ choose an old terminal point $q$ and set

```math
     s_{gj}=0,\qquad v_{gi}=L\mathbf1_{\{i\notin Y_g\}},\qquad
     r_{gk}=1.                                                        \qquad (13)
```

Every such added parameter minimizes throughout that history. Take $`L\ge1`$ larger than every width of $`Q+C_n`$ in the data and low-bit pair coordinates. Distinct leaves then give disjoint translated target sets. Indeed some $`v_{gi}`$ differs by $L$ and no other added parameter affects its coordinate.

Consider any of the leaf's disjoint probes at $`(h,j)`$. Its word $w$ has data $B$ disjoint from $`Y_h`$, the correct earlier counts, current register one, later registers zero and payload $`e_j`$. Write $U$ for the active bits of earlier registers. Clear just $`l_h`$ to form $`w^-`$. Then

```math
 p(w)-p(w^-)=D_{hj}+\sum_{i\in B}E_{l_h,i}+\sum_{k\in U}E_{l_h,k}.     \qquad (14)
```

In the positive lift take an old preimage over $`q+p(w^-)`$. From (13) raise $`s_{hj}`$ to one, decrease $`v_{hi}`$ by one for $`i\in B`$ and decrease $`r_{hk}`$ by one for $`k\in U`$. These moves are feasible and give the correct output by (14). Fix them across all prices. The tested words at a given leaf distinguish $h$ by the last nonzero register, $j$ by the payload and $B$ by the data. No other representation is needed for the same output. Fill in other words with any consistent preimages.

The old word $`w^-`$ wins all earlier readings and the current one, since the current mask misses $B$ and the register now equals its count. The own cumulative coefficient of $`D_{hj}`$ is one. Hence the physical lower bound on $`s_{hj}`$ pays one, leaving no payment for any other positive position. This proves retention with the actual new width. For a switch to this cell, the start uses the same substep, since no other substep pays on this position. If its mask hits $B$ just at $i$, the negative lower bound on $`v_{hi}`$ at the end pays $`Lc_e`$, where $`c_e\ge1`$ is the sum of the coefficients of the starting stage's payload readings. Route the unit to this position. All choices use a single set of physical slacks. A different split can use the old terms if they have enough slack.

## 2. The whole table on these same witnesses

At start $e$ of stage $`h_e`$ denote the masks through the start by $`X_{eg}`$. Write $`C_{eg},G_{eg}`$ for the summed payload and closure coefficients at stage $g$ in the start price. In particular $`C_{e,h_e}=c_e`$ and $`G_{e,h_e}=0`$. For terminal column $f$ with masks $`Y_{fg}`$, the exact negative loss is

```math
 A_{ef}=S_{ef}+L\sum_{g\le h_e}(C_{eg}+2G_{eg})
                        |X_{eg}\setminus Y_{fg}| .                    \qquad (15)
```

Here $S$ is the entire old loss table on those same component columns. Indeed (13) kills the $s$ terms and all $r$ coefficients vanish. Expanding the set difference as indicators gives $td$ nonnegative rank-one products indexed by $`(g,i)`$, each dominated on all crosses. With $W$ the largest width of the original negative body in any single payload reading, $`S_{ee}\le W c_e`$ by the shared prefix. Every switch has a hit bit, so the new sum at that diagonal is at least $`Lc_e`$. Taking $`L\ge W/\delta`$ proves the claimed upper bound by the [cover inequality](cycles.md#1-feasible-shares-and-separation). It applies even to pooling all the branches and does not count any lift inequality twice.

**Nearly tight on one path.** Use the path of full masks and fix old lexicographic prices first. At each stage and first payload compare $`\{i\}`$ to $`[d]\setminus\{i\}`$ for every $i$, using full masks after each end. Probe the empty data at the start and $`\{i\}`$ at the end. These are legal by section 1. The new sum on every diagonal is $L$. On distinct comparisons within a stage it is zero, and for an earlier row at a later column it is zero too. Indeed every earlier mask of that column is full. For the $`N=td`$ indices all old entries and the coefficients of $L$ in (15) are now fixed independently of $L$. For any $`0\lt\delta\le1`$ take $L$ large enough that every distinct pair satisfies $`K_{ef}\le(\delta/N)^2`$. This follows from one bounded cross, one $`O(L)`$ cross and two diagonals at least $L$, on a finite table. Any product has at most one share above $`\delta/N`$ by its two-cycles. Thus uniform weights give

```math
                N/(1+\delta)\le P(A)\le(1+\delta)N.
```

There is no use of a common optimizer across siblings. The uniform upper bound on this pair with settings (13) permits arbitrary admissible changes of the cumulative scales. The lower witness uses the prices fixed before choosing $L$.

## 3. Unsuppressed payments with shared recipients

At each substep the own multiplier is one at every mask, so choose a single tie order with the preceding singleton comparisons consecutive. For each data bit $i$, also choose $`H=\lfloor 2^{d-3}/d\rfloor`$ edges of the Boolean cube deleting that bit. Make all endpoints distinct, avoiding the $`2d`$ reserved singleton and complement masks. Indeed there are $`2^{d-1}`$ edges in that direction forming a matching. Previously used vertices exclude at most $`2d+2dH`$ of them, leaving at least $H$ for large $d$. Place each pair consecutively with deletion last. Keep this order at every node. The intervals are disjoint per list. At each start probe the empty data set, at each end the deleted singleton, always with the stipulated registers.

This gives $tm$ distinct positive sources on one path. For **each** source all $d$ recipients at its stage receive at least $H$ units under the single split in section 1. Every one of the $m$ sources at the stage uses the same recipients. For polynomial width, [CHECK's historical verdict](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` gives families with its stronger quantifier over splits. Our routing works on any of those families on the stated choices too, but we make no assertion that the particular cube matching forces all splits on a nontrivial old body. [DESIGN's scaled padding](../pr-design/pairs.md) at `b6ba8464f6fe6d1266a40069f21c8302a1d55814` seeks many available recipients by changing bodies and choices. No upper bound on availability follows from one routing.

**Limits.** For a point base all old losses are zero and the positive lift can be expensive. Here the matching switches have only their deleted bit available as a negative payer, since earlier masks agree. On an arbitrary base this construction retains old payments. Also, choosing $`v_{gi}=0`$ at all ties makes every added negative loss vanish. The prescribed positive shift can then fail. For example, maximize the coordinate indexed by $`(l_h,i)`$ on its added interval. The maximum is zero. Starting from parameter zero, the required unit move in (14) would make that coordinate one. No claim about every selection of actual positive representatives or arbitrary replacement is needed for this example. Even with abundant positive witnesses and a sharp diagonal score, the unrestricted decision stays open.

**Adding a box that distinguishes the masks.** For this same layout one may further include the $td$ intervals $`M[0,E_b+E_{bi}]`$, with $b$ the weight-two bit at the appropriate stage and $i$ a data bit. Charge $4td$ more on the two sides together. At any single hit the segment coefficient is negative at the start and positive at the end by (11) in [the switch calculation](switches.md). In the product negative lift the end is forced to parameter zero and the upper bound pays $`Mc_e`$ at the start. Thus even with arbitrary positive presentations, representatives and end optimizers, a routing using at most $td$ recipients still exists for $`M\ge1`$ on this layout, using product duals on the negative side. The earlier actual unit payers are still available in the positive product presentation by preserving the added box coordinates on translations. The nearly tight example for (15) used the one-sided cost there and does not carry over to this altered table.

**Verification.** These are hand arguments. [Exact replay](payers.py) uses the [register price routines](switches.py) and [cycle utilities](cycles.py). It checks 2,592 cases on three varying bits with all steps, 672 further cases through three stages with multibit counts, all 2,304 crosses in a triangular example and 8,192 disjoint extra edges. Run `python3 -B programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-cycle/payers.py`. [The formal cover step](Cycles.lean) is separate from the geometric realization. The earlier [common losing point](../../../../../simultaneous-failure/runs/failure-dec31/reports/2026-12-31-111534-switches.md) at `69afb667e6b4fefc6bf4c290a161ba72ef4e99d9` uses different masks and permits replacement of the supplied lifts. Here clearing one count bit gives physical payments across the entire ordinary register tree on a particular product presentation. No independent verdict or priority claim.
