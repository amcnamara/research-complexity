# Polynomial packing can defeat every deterministic delay menu

Write $`I_y=[y-s(y),y+s(y)]`$ for a closed integer window. Use the [charged blank-machine model](conditional.md#model). Call the all-oracle implication for all polynomial-time unary radii satisfying the packing hypothesis **U**.

**Unconditional obstruction.** There is a polynomial-time unary $s$ with at least $`m^{1/3}`$ disjoint point windows already in each sufficiently large dyadic block $`[m,2m)`$. A strictly separating polynomially bounded numerical time map exists and is computable in polynomial time on unary inputs. Yet **no fixed finite menu of deterministic post-simulation clocks** can achieve the separation. This includes adaptively trying polynomially many candidate horizons for the clocks and observing capped running times, in the precise interface below. For nondecreasing clocks even certain growing menus fail at almost every cut in a block.

This gives a resource obstruction to the [numerical construction](https://github.com/amcnamara/research-complexity/blob/917c07679082c4263cfe77982e199af5b9dc20a6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-slack/packing.md#exact-numerical-meaning). It does not settle U. In particular a first acceptance can be the least time over many nondeterministic branches. The [conditional counterexample](conditional.md) covers such sources and unrestricted inspectors at a single recursive oracle under a complexity assumption.

## What a clock reveals

An unknown finite time $t$ is supplied to each clock. A clock assigns a new time $`F_i(t)\ge t`$, possibly infinity. It may depend on $t$ in an arbitrary way. For a deterministic blank delay, think of observing a simulated first acceptance at $t$ and continuing from a counter for $t$ until the new acceptance. The cost of the continuation is included in $`F_i(t)`$. A map must be fixed independently of the bound at which inspection will be requested.

Here is a larger class covered by the construction. Fix any integer $`a\ge1`$ in advance. Enumerate all ordinary deterministic programs on $`(1^t,1^Y)`$. A program qualifies for a map if whenever $`1\le t\lt2Y`$ and $Y$ is a sufficiently large power of two it reports $`F_i(t)`$ in binary when below $2Y$, and an overflow symbol otherwise, within $`Y^{a+1}`$ of its own steps. It is enough to have time $`O(Y^a)`$. Every ordinary deterministic timer on a unary elapsed-time counter has such a program, by running through the cap and counting on another tape. A copy costing linear time and binary conversion costing quadratic time are covered, for example, with $a=2$. This also covers any other timing rule with this deterministic truncation bound. The simulation of these programs by the radius algorithm will be charged separately.

The outside observer knows the menu and the radius, gets $n$ and tries to decide $`t\le n`$. Its only information about $t$ comes from calls $`(i,y)`$ asking whether $`F_i(t)\le y`$. The response must eventually be exact. Outside $I_y$, including infinity, it must be timely. Allow observing the timing or cutting off an invocation. Require correctness for **every** response behavior consistent with this contract. Grant all polynomially many adaptive calls with $`y\le m^c`$ and observation time per call at most $`m^c`$ for any fixed $c$ when $`m\le n\lt2m`$. One can even have this entire array of observations. This models reductions relying solely on the promise for a menu of time changes. There is no inspection of internal work tapes, source-dependent advice revealing $t$, or independent probing of an underlying oracle in this interface.

## Selecting the point windows

For $`k\ge32`$, set
```math
Y=2^k,\qquad W=2^{\lfloor k/2\rfloor},\qquad
B=Y/W,\qquad L_k=2^{\lfloor k/8\rfloor}.
```
Partition $`[Y,2Y)`$ into $B$ bins of $W$ integers each. For every $`0\le r\le k`$, run each of the first $`L_k`$ programs on each integer $`2^r\le t\lt2^{r+1}`$ with the above cap at $Y$. For a bin $J$, let $`h_r(J)`$ count all these program and time pairs at row $r$ reporting a number in $J$. Ignore invalid outputs, overflow and unfinished computations. The sum over bins is at most $`L_k 2^r`$ for each $r$.

Take the first bin other than the two extreme bins satisfying simultaneously

```math
B h_r(J) \le 4(k+1)L_k 2^r\qquad (0\le r\le k).
```

At most $`B/(4(k+1))`$ bins can fail at a given row. Even after dropping both end bins a choice remains. Set $s(y)=0$ on the chosen bin $`J_k`$ and $s(y)=y$ everywhere else, also below the start. A unary input computes its own block's choice alone. It simulates fewer than $`2Y L_k`$ runs of $`Y^{a+1}`$ steps each. Standard direct simulation with explicit finite transitions has polynomial overhead in the cap and code length. Even keeping the whole visited tape rectangles and scanning them on each step suffices. Counters, output parsing and the bin scan cost polynomial time. Thus for fixed $a$ the radius is ordinary unary polynomial time. The short windows are isolated in a vanishing fraction of each block. Their number is $`W\ge Y^{1/3}`$.

For a numerical witness, enumerate the selected points increasingly as $`p_0,p_1,\ldots`$. Set $`F(t)=p_{2t}`$ and $`Q(n)=p_{2n+1}`$. The packing bound makes the points polynomially bounded in their indices plus two, so direct enumeration takes polynomial time on unary input. Then
```math
F(n)\lt Q(n)-s(Q(n))=Q(n)+s(Q(n))\lt F(n+1).
```
The enumeration time is measured on a separate input. Polynomiality alone gives no guarantee that it fits within the selected point.

## The small exceptional set is simultaneous

Let $`m=2^r`$ be large. Take a menu represented among the first $`L_r`$ programs, requiring correct truncation for the inputs in this block at every scale $`k\ge r`$. Any fixed finite menu of qualifying programs meets this proviso eventually. If a clock lands in a selected bin then the scale is at least $r$, since $`F_i(t)\ge t`$. All programs in the menu were included at that scale. The number of $`t\in[m,2m)`$ for which **some** clock lands in **any** selected bin is at most

```math
\sum_{k\ge r} h_r(J_k)
\le 4m\sum_{k\ge r}(k+1)2^{-3k/8}
=O(m^{5/8}\log m)=o(m).
```

Call the remaining times good. No bound on the latest time of a clock is needed. This estimate includes nonmonotone clocks.

## Why extra calls fail

Give the following common response convention. Charge the same short overhead, for instance $y+1$, on every call. At a selected point return the exact bit with no extra delay. Elsewhere, for $`y\gt0`$, put $`P_y=2^{\lceil\log_2 y\rceil}`$.

* For $`F_i(t)\gt P_y`$ answer no with no extra delay.
* For $`F_i(t)\le P_y`$ take $2^y$ extra steps and then return the exact bit.

At zero use the exact bit immediately after overhead. The first case is correct since $`P_y\ge y`$. The second case lies in $`[0,2y]`$, the allowed window. An infinite time always receives a prompt no. The rule is a permissible response behavior for the interface. Its use of the hidden time is a specification of the replies, with no claim of an implementation by a uniform inspector.

For good $t$, even the full array through the cap has very little variation per clock.

1. At $`y\lt m`$ every bit is no and for unselected positive $y$ the delay condition is false since $`P_y\le m`$, except possibly at equality with $m$. Equality too is determined by comparison with $m$.
2. At unselected $`y\ge m`$ the extra delay exceeds the cap for large $m$. Every observable outcome is determined by the comparison to $`P_y`$.
3. At selected points the clock misses the whole bin, so one comparison to its last point supplies all the bits for that bin.

Hence all responses for one clock are determined by the rank of its time among $`O_c(\log m)`$ ordered thresholds, using weak comparisons and including a final overflow class. Use all relevant powers of two and the last point of each relevant bin, even if the cap cuts the bin short. This rank also determines whether a completed reply incurred extra delay at a small horizon. The equivalence includes any repeated queries, interruptions and adaptive choice of horizon.

For a fixed menu of size $p$, there are at most $`(1+O_c(\log m))^p`$ joint ranks. The same count is $`m^{o(1)}`$ for $`p=o(\log m/\log\log m)`$. Some $`m^{1-o(1)}`$ good times share a rank vector. Take two distinct ones $`t_0\lt t_1`$ and the same input $`n=t_0`$. Every capped transcript agrees by induction on interactions, but the required answers differ. Thus general promise-only recovery fails, even without monotonicity.

If all maps are nondecreasing, each component of the rank vector changes only $`O_c(\log m)`$ times across **all** $t$ in the block. The rank is defined also at exceptional times. Delete adjacent pairs touching an exceptional time and those at which some rank changes. At most

```math
O(m^{5/8}\log m)+O_c(L_r\log m)=o(m)
```

pairs are lost. At every remaining cut $`n,n+1`$, no query to any menu member can distinguish these two times by this contract. In particular no strictly exterior separating window is available. This includes any increasing realized menu as in the numerical criterion, even with bound-dependent choices among its members. The obstruction holds for any proposed polynomial cap, since $c$ was arbitrary.

## Boundary of the conclusion

One can run a deterministic counter-dependent continuation inside a nondeterministic blank simulation on each accepting branch. For increasing time maps the first acceptance then transforms exactly as stated. The failure for those delays concerns all such maps, including those that compute a schedule on the fly and those that never explicitly compute one. It also covers, for fixed $a$, clocks with enough branching to matter but with a deterministic truncation algorithm within the given bound.

An unrestricted source may use nondeterminism to certify a schedule, or change its dependence on the original computation altogether. An inspector can also draw information directly from the common oracle. No lower bound for such inspectors follows from the rank argument alone. The distinction between unary polynomial enumeration and computation within the target time is essential here.
