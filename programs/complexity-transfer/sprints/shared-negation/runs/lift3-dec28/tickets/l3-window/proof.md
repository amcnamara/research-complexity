# Seventeen saved NOT gates on every sufficiently large ordered split host

**WINDOW · circuit · candidate.** At the same literal $`P^8`$ cap as the [brief](../../../../SPRINT.md), a width-eight circuit costs $`O(P^7)`$ and saves **seventeen** from $`\lceil\log_2 P\rceil`$. Width seven costs $`O(P^6)`$ and also saves seventeen using the sharper reviewed cut. These are all-orders bounds. Width eight saves **eighteen** on the subsequence below. The construction still has a variable exponent for growing widths.

The main step is to certify the score of each part using the answer on its complement. On a false word **each** part loses one unit from its maximum possible contribution. More parts than surplus units force rejection. The same smaller test serves every parent. Projecting affine equations down to its own variables makes the price of a small test independent of the original order.

## Model and consequence

Use the [fixed Lift2 convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) before the circuit, including the labelled graph, constants, split trees, request order, matching, and charge at the first core vertex alone. There are $`P=16v`$ tuple ports. Require acceptance above each coherent assignment of binary edge addresses and rejection below each column of satisfying tuples of common binary two-entry edge tables. All other answers are free. Error is zero. Count every physical binary AND, OR and unary NOT gate once, including any input complements, with free inputs, wires, fan-out, depth and constants. The circuits are nonuniform.

Use the [reviewed 64-cycle grouping](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) on that graph. Group sizes are bounded by a fixed constant and the total number $D$ of crossing incidences satisfies $`D+1\le v/1200`$ eventually. Each group lists all boundary strings admitting some assignment of its internal edges using enabled tuples. Constant-size ORs of ANDs per group give these lists. Reject any empty list. Otherwise replace each list by its binary affine hull and test if the hulls admit an assignment equal across every crossing edge.

A positive has its coherent witness. Each table is affine in the address. Sum the covering equations inside a group. Internal edge terms cancel and every listed boundary string satisfies the remaining affine equation. Its hull does too. A common assignment would cancel every crossing contribution in the sum over groups, impossible with odd charge. This proves correctness on both closures with no hypothesis on answers in the gap. No lower-bound input is used.

Let $R$ sum the affine dimensions, so $`0\le R\le D`$. For width $`g+1`$, the construction below uses at most

```math
\left\lceil\log_2\left\lceil\frac{D+1}{g+1}\right\rceil\right\rceil
```

NOT gates. For each fixed $`g\ge5`$ the total gate count is $`O_g(P^g)`$. Thus for **every fixed** $`a\gt g`$ and nonnegative integer $s$ with $`2^s\le19200(g+1)`$,

```math
K_a(P)\le\lceil\log_2 P\rceil-s
```

on every sufficiently large order. Indeed the number of intervals is at most the integer $`2^{\lceil\log_2 P\rceil-s}`$. At $`g=6`$ this works for $`s=17`$ because $`134400\ge131072`$. At $`g=7`$ the same saving even follows from the [other reviewed grouping](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) with $`10000D\le9v`$ eventually. For both widths the size divided by $`P^8`$ tends to zero. For the 64-cycle choice, if $`2^{j-1}\lt v\le(75/128)2^j`$, width eight needs at most $`\lceil v/9600\rceil\le2^{j-14}`$ intervals, saving eighteen since $`\lceil\log_2 P\rceil=j+4`$. This last calculation is only for the stated orders. In particular an $`O(P^8)`$ estimate at $`g=8`$ does not establish the literal cap.

## A monotone test on one window

There are $N$ groups of dimensions at most a fixed $d$. Let $`S_i`$ be the nonempty affine hull at group $i$, $`r_i=\dim S_i`$, and $`r(U)=\sum_{i\in U}r_i`$. Denote by $`D_U`$ the number of coordinates in $U$. The fixed global affine equations may be arbitrary. Write $F$ for feasibility with every local hull imposed. For a single variable per group, allow zero always and one exactly when its bit is high. With global equations $`Az=\tau`$ this is precisely binary span membership on enabled columns and $R$ is Hamming weight. Thus the estimate below also gives a monotone bound on the ordinary Hamming window problem without a selector.

All local membership bits and thresholds $`[r_i\ge j]`$ are increasing. Enumerate affinely independent point sets of the original list and their affine spans. This has constant cost per group. On empty lists use any increasing implementation from this enumeration and handle emptiness by a final AND. All sums of dimensions can be counted from unary thresholds with the binary recurrence $`C_{i,j}=C_{i-1,j}\lor(x_i\land C_{i-1,j-1})`$, using the usual true boundary at zero and false beyond the prefix.

Fix a lower score $a$. We first require acceptance when $`F=1,R=a`$ and rejection when $`F=0,a\le R\le a+g`$. The lower score can be supplied by shared flags as explained below. For each active union $U$ use one bit $`T_U(t)`$ per integer $`0\le t\le D_U`$. Only when

```math
r(\bar U)+t=a \qquad (1)
```

is a guarantee required. Here $`\bar U`$ means all groups outside $U$. In that case demand

* acceptance when $`F=1`$ and $`r(U)=t`$,
* rejection when $`F=0`$ and $`t\le r(U)\le t+g`$.

These conditions depend on the union and the index, independently of the path to it. The root includes all groups and reads $`T_{\rm root}(a)`$.

### Combining smaller tests

Partition $U$ into $`m=g+1`$ nonempty bins. For each bin $B$ let $`V=U\setminus B`$ and compute

```math
p_B=\max\big(\{0\}\cup
\{j+1:0\le j\le\min(t,D_B),\ r(B)\ge j,\ T_V(t-j)=1\}\big).
```

Out-of-range child indices give zero. Use AND for each candidate and suffix ORs for unary thresholds of this maximum. Return

```math
T_U(t)=\left[\sum_B p_B\ge t+m\right]. \qquad (2)
```

On a required true word, the actual $`j=r(B)`$ is in range and gives (1) for the child with $`r(V)=t-j`$. Hence every bin supplies $`r(B)+1`$ and the sum is $`t+m`$.

On a required false word with $`r(U)=t+e`$, $`0\le e\le g`$, a bin with $`r(B)\gt t`$ already gives $`p_B\le t+1\le r(B)`$. Otherwise the choice $`j=r(B)`$ satisfies (1) for the child and $`r(V)=t-j+e`$. That choice fails, and no larger choice passes the rank test. Thus $`p_B\le r(B)`$ even for a bin of weight zero. The sum is at most $`t+e\lt t+m`$. No assumption on child answers away from (1) is needed.

### Reusing the same union

For $`1\le g\le N`$, start with a balanced partition into $g$ bins. Split a largest bin into two nearly equal parts until all are singletons. At any stage with $b$ bins keep all unions of $g$ bins. A union missing the split bin persists unchanged. One containing it is now a union of $`g+1`$ bins. Apply (2) with these bins and the children obtained by omitting one. Every new union is a child. If it contains just one of the two halves, restore the other. If it contains both, first combine them, then add any other old bin outside that union. A union stays the same node until it splits. Its children are strictly smaller sets.

There are $`\binom{b-1}{g-1}`$ splits at stage $b$, hence $`\binom{N-1}{g}`$ internal nodes and $`\binom Ng`$ terminal unions. For comparison, unfolding the children could duplicate a union at every incoming path. Even in the DAG, projecting the original equations afresh at every terminal would give a bound with an extra cubic factor. The next step avoids that price.

### Passing the exterior equations down once

For each $`U,t`$ compute $`A_U(t)=[r(\bar U)+t\ge a]`$. Also supply two signs of every bit of an affine equation system on the coordinates in $U$. Under (1) these equations must describe the projection onto $U$ of the fixed global equations with **only the exterior hulls** imposed. Allow inconsistent systems. At the root use the original equations reduced to a basis of augmented rows, and $`[t\ge a]`$.

Choose just one incoming edge for each smaller union $V$. Write its parent as $`U=V\sqcup B`$. For index $t$ at $V$ use the guards

```math
G_j=A_U(t+j)\land [r(B)\ge j],\qquad
A_V(t)=\bigvee_{j=0}^{D_B}G_j .
```

This threshold identity holds everywhere by taking $`j=r(B)`$. When $`r(\bar V)+t=a`$, that is the **unique** passing choice. The parent has $`r(\bar U)+t+j=a`$ there. For each parent data wire of either sign, OR the corresponding wires at indices $`t+j`$ gated by $`G_j`$. This selects exact parent data on every matched child.

One also needs both signs of the equations defining the local hulls in $B$. For each group $i$ enumerate affine hyperplanes $H$. The bit $`[S_i\not\subseteq H]`$ is an OR of point flags. To supply its opposite when $`r(B)=j`$, require a point in $`S_i\cap H`$ and test

```math
r(B\setminus\{i\})+\dim(S_i\cap H)\ge j .
```

The intersection is represented by its point flags. This is an increasing test. It is exact at the stated rank since a proper nonempty intersection drops dimension. Combine these opposite signs with the same guards. The hyperplanes containing a nonempty affine set cut it out exactly by basis extension, including the empty collection of equations for a full space.

Append those equations, replacing absent ones by zero rows, and eliminate the coordinates of $B$ first. Echelon insertion over the binary field produces at most one row per pivot, including a possible contradiction in the last augmented coordinate. The rows with pivots after $B$ give precisely the projection, because the skipped pivot variables can be solved backwards for every solution of the remaining equations. Keep zero rows in unused slots. With $`M=1+D_U`$, there are $`O_d(M)`$ rows if each group has positive coordinate count, as on the connected quotient. Zero-coordinate groups can be discarded after checking nonemptiness. Insert one row at a time, scanning $M$ positions and conditionally storing or adding $`O(M)`$ bits at a position. This is $`O_d(M^3)`$ Boolean gates per child index. Compute true and false rails throughout using dual AND and OR gates and exchanging wires at complements. All gates are positive on the supplied rails. Even if both signs are wrong off (1), no such data are used in the matched case.

At a terminal enumerate the assignments on its at most $gd$ coordinates. OR over the conjunctions of membership in the active hulls and satisfaction of the projected system on that assignment. This needs no negative literals from the active hulls. Under (1) it gives $F$ exactly. The construction is acyclic. All data flow down before any decisions are combined upwards.

## Price including selection

For fixed $d,g$ a split costs $`O_{d,g}(M^4)`$ including all outgoing work. Per child index, selecting $`O(M^2)`$ data bits over $`O(M)`$ guards costs $`O(M^3)`$. Rank and intersection thresholds fit by quadratic tables for each affected group. Projection has the same cubic allowance. There are $`O(M)`$ indices and $`g+1`$ children. For (2) the number of unary bits per index is $`O(M+g)`$, so even quadratic counting fits. Only the chosen parent supplies each child's data. Each terminal costs $`2^{O_d(g)}`$ including all its indices.

At stage $b$ the largest bin has size $`O(N/b)`$. Indeed the initial sizes differ by at most one and the largest is always at most twice the smallest plus one, preserved when splitting a largest bin. Thus $`M=O_{d,g}(N/b)`$. One lower-score computation costs at most

```math
O_{d,g}\left(N^2+\binom Ng+
\sum_{b=g}^{N-1}\binom{b-1}{g-1}(N/b)^4\right).
\qquad (3)
```

This is $`O_{d,g}(N^4)`$ for $`g\le3`$, $`O_d(N^4\log(2N))`$ at four and $`O_{d,g}(N^g)`$ for $`g\ge5`$. In particular the last exponent is $g$ itself, including all memory represented by physical gates. For a single Hamming window on $N$ columns the same prices hold with $`d=1`$.

For all ranks use $`K=\lceil(D+1)/(g+1)\rceil`$ intervals starting at multiples of $`g+1`$. Compute all original rank thresholds once in $`O(D^2)`$ gates. Use a binary tree with $`Q=2^{\lceil\log_2 K\rceil}`$ leaves, padding beyond the last interval. At each depth OR the ANDs of active flags with their midpoint thresholds, using constant zero past the end. Negate that result once. AND each parent flag with the two polarities to form its children. Exactly one flag survives. With $h$ parents that is $h$ products, $`h-1`$ ORs, one NOT and $`2h`$ child products. Total $`4(Q-1)`$ gates including all $`\log_2 Q`$ NOTs. This also covers $`K=1`$.

For each offset $`i=0,\ldots,g`$ run (3) **once**, with $a$ the selected start plus $i$. Form root thresholds $`[a\le t]`$ from prefix ORs of the flags. Gate each possible root answer at index $t$ by its corresponding start flag and $`[R\ge t]`$, ignoring indices past $D$. OR over starts and offsets and AND with nonemptiness. This costs $`O((g+1)(D+1))`$ extra gates. A true word uses the offset giving $`a=R`$. A false word must reject in every unmasked term since $`a\le R\le a+g`$. This covers the last partial interval and rank zero. At a fixed window the start flag is simply constant. No extra NOT is used for choosing an offset, a lower score or an equation.

## Evidence and limits

[Window.lean](Window.lean) proves the threshold step with arbitrary off-index answers, the arithmetic guard and rank-loss rules and the width-eight integer comparison from the looser cut. [Replay and prior work](checks.md) distinguish the checked statements from hand arguments. The graph count is imported from the earlier review. The present proof supplies an upper bound for a single decision, with no claim that other circuits retain these particular projections. In (3) the number of different unions remains the concern at growing $g$.
