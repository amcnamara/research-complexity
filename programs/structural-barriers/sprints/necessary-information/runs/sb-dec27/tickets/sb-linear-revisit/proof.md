# Linear size requires linearly many extra address tests

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate proof · [Earlier digit construction](https://github.com/amcnamara/research-complexity/blob/cfcb649730801e2c954cecd8690e9dabe5a332f9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-repeat-threshold/proof.md)

Let $`n\ge1`$, $`h=2^n`$ and let $`k\ge0`$ be an integer. A finite deterministic acyclic binary branching program computes $`[x=i]V_i`$ exactly for **all** pairs of $n$-bit strings $x,i$ and all binary tables $V$ on the $h$ strings. The only state is the current gate. Count all $N$ gates, including terminals. Each nonterminal tests one input bit. On every actual execution the program tests every table wire once, every address wire at least once and at most $2n+k$ address wires counting multiplicity. Tests can be adaptive, interleaved and repeated subject to those constraints.

**Answer.** No fixed $C,D$ work on an unbounded sequence of sizes. In fact linear size requires $`k=\Omega(n)`$, and the earlier construction shows that this order suffices. Here is a finite lower bound. Put $`r=\lceil\log_2 n\rceil`$ and $`b_0=4(k+r+2)`$. For every integer $`m\ge1`$,

```math
16\cdot4^{m-1}b_0\le n
\quad\Longrightarrow\quad
m h\le 2N .
\qquad (1)
```

For $`k=O(\log n)`$ the largest admissible $m$ is $`\Theta(\log n)`$. More generally fix any $C$ and take an integer $`m\gt 2C`$. If $`N\le Ch`$, (1) forces $`k\gt n/(64\cdot4^{m-1})-r-2`$. Conversely, for any fixed positive fraction of $n$ available as extra tests, take a digit length $`d=\min(n,\lfloor k/2\rfloor)`$ for large $n$. The [upper bound](https://github.com/amcnamara/research-complexity/blob/cfcb649730801e2c954cecd8690e9dabe5a332f9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-repeat-threshold/proof.md#the-branching-program) is $`(2\lceil n/d\rceil+11)h-4`$ gates with at most $2d$ extra tests. That program recovers the forgotten digit using fresh wires on success and pays for repeats on a failed comparison only once.

The prior lower bound $`nh\le1014\cdot2^kN`$ charges a gate separately for each possible set of table cells seen so far. The new argument charges shared **suffixes** by their sizes on one fixed table. Only exits from long runs pay for ambiguous pasts. The proof applies to every program in the model, including designs with no digit boundaries.

## One table for all scales

Assume the hypothesis of (1). We have $`m\le r+1`$, $`m\le n`$ and $`k\le n`$. We may assume $`h\le N\lt nh`$ by coverage and the trivial large-size case. A **run** is a maximal nonempty stretch of consecutive table tests. Its exit is the first following address gate or terminal. A record is a gate paired with the set of table cells tested strictly before it on some actual execution. We use two facts from the [one-revisit argument](https://github.com/amcnamara/research-complexity/blob/213f0790617bbef4b9c1369aae65a09d823da713/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit/proof.md) with the [general repeat allowance](https://github.com/amcnamara/research-complexity/blob/cfcb649730801e2c954cecd8690e9dabe5a332f9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-repeat-threshold/proof.md#why-bounded-allowances-do-not-suffice).

1. Each gate has at most $`2^k`$ records. Fix a realizing prefix. Start at the gate and toss independent fair coins for future replies, even at repeated tests. As a comparison process, force each repeat to agree with its earlier value, keeping fresh replies fair. Every consistent continuation extends to an input by the full domain. It encounters at most $k$ forced replies, and reads exactly the complementary table set. Thus the independent process assigns mass at least $`2^{-k}`$ to this complementary-set event. Distinct pasts give disjoint events. This use of arbitrary walks imposes **no** coverage rule on them.
2. Fix the diagonal executions $x=i$. There exists one table such that from every record fewer than $6n$ diagonal indices visit it and have their own cell tested from there before the next address or terminal. For a proposed entry and exit record with pasts $R,W$, let $`A=W\setminus R`$. Condition only on table bits outside $A$. Which diagonal indices in $A$ visit the entry record is fixed, since any witnessing prefix only tests cells of $R$. Predict each of their bits by running from the proposed exit with that address and $A$ zeroed. For a fixed full table, all visitors follow the same uninterrupted table stretch from the entry. If this is the actual exit record then precisely $A$ was tested there, so the suffix never reads $A$. Exactness forces all predictions correct. With at least $6n$ such visitors this has probability at most $`2^{-6n}`$ under a uniform table. Union bound over at most $`(2^kN)^2\lt2^{6n}`$ pairs. The exit was never conditioned on.

Fix this table for the rest of the proof. The pivot of index $i$ is the test of cell $i$ on its diagonal execution. Let $`B_L`$ count indices with at least $L$ consecutive table tests immediately **before** the pivot. Charging each to the preceding $L$ distinct records gives

```math
L B_L\le6n\,2^kN .
\qquad (2)
```

A table gate $v$ has a fixed remaining length $`\lambda(v)`$, the number of consecutive table tests starting at $v$ including that gate. Its exit and the list of tested cells up to the exit are fixed by the table alone. On an actual path the cells in that list are distinct. Within a run the lengths decrease by one down to one.

## A gap in the remaining lengths

For any integer $`b\ge b_0`$ with $`16b\le n`$, put

```math
L=2^{n-8b},\qquad U=2^{n-2b},\qquad
Q=2^{n-7b},\qquad H=2^{n-6b}=2^b Q .
```

Let $J$ be the set of cells **without** any gate testing them with $`L\le\lambda(v)\lt U`$. Our main estimate is

```math
b\lvert J\rvert\le4N .
\qquad (3)
```

Call a run long when it has length at least $U$. A shorter run tests at most $L$ cells of $J$, since only its last positions with remaining length below $L$ can test them. Each diagonal path has at most $`2n+k+1\le3n+1`$ runs.

There are at most $N/U$ different exit gates of long diagonal runs. Choose one witnessing run per exit. Their last $U$ gates are pairwise disjoint across exits, since a shared gate fixes the exit. Form a family $`\mathcal E`$ of subsets of $J$ by intersecting each past at such exits with $J$, and include $`\varnothing,J`$. Form $`\mathcal D=\{W\setminus R:R,W\in\mathcal E\}`$, with $`P=\lvert\mathcal D\rvert`$. Then

```math
\lvert\mathcal E\rvert\le 2+2^k N/U\le 2^{k+r+2b+1},
\qquad
P H\le h\,2^{2(k+r+1)-2b}\le h/2^b .
\qquad (4)
```

Also $`B_L\le h/2^b`$ by (2), since $`6n^2 2^k 2^b\le2^{3+2r+k+b}\le2^{8b}\le L`$.

For each index $`i\in J`$ outside the deep case (2), take the projected past $R$ at the last long exit strictly before its pivot, or the empty set if absent. Take $W$ at the first long exit following the pivot, or $J$ if absent. Write $`D_i=W\setminus R`$. The portion between these cuts consists of short runs followed by at most one long run, interspersed with address tests. Full table coverage without repetition gives the following facts.

* The cells of $J$ in this portion occur exactly once each for $`D_i`$, including $i$.
* At most $`(3n+1)L`$ of them come from short runs. If the pivot is in a long run, it lies among the first $L$ tests there. Thus $i$ is among the first $`(3n+2)L\le Q`$ cells of $`D_i`$ in execution order, since $`2^b\ge3n+2`$.

Discard indices with $`\lvert D_i\rvert\lt H`$ at total cost at most $PH$, by the union of all such small sets. Call the survivors $G$. For a physical table gate $v$, let $`S_v`$ be the set of cells of $J$ tested from $v$ through the end of its uninterrupted stretch. For every $`i\in G`$ and integer $`Q\le\ell\lt H`$ there exists a gate $v$ with

```math
S_v\subseteq D_i,\qquad
\lvert S_v\rvert=\lvert D_i\rvert-\ell,\qquad
i\in D_i\setminus S_v .
\qquad (5)
```

Indeed after deleting the first $`\ell`$ projected cells there is a nonempty tail. All the short runs and the pivot have been passed in this projection. The remaining projected cells lie in the single final long run. Choose $v$ testing the first remaining cell. Its uninterrupted stretch ends exactly at the cut giving $W$. This also handles an execution with no subsequent long run, which would have too few projected cells to survive.

## Charging the suffixes

For each $`i\in G`$ and $`d=Q,2Q,\ldots,H/2`$, use (5) for every integer $`d\le\ell\lt2d`$. Charge weight $1/d$ to the pair $`S_v,D_i`$ at time $`t=\lvert S_v\rvert`$. The total weight is $`b\lvert G\rvert`$. At a fixed $t$ each $i$ occurs at most once because $`D_i`$ fixes $`\ell`$, and hence its band. The available labels at that time are

* gates $v$ with $`\lvert S_v\rvert=t`$,
* sets $`D\in\mathcal D`$ with $`t\lt\lvert D\rvert\le t+H`$.

Their total number summed over times is at most $N+PH$. A physical gate contributes at a **single** time even if many paths reach it with different pasts. Each reference set contributes at most $H$ times.

Use the [coordinate contraction lemma](https://github.com/amcnamara/research-complexity/blob/8c61a8bf3b4c2cc637095175e7dee7a7086d6813/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack/Contract.lean) at each time. Pick a heaviest remaining pair of weight $1/d$. Erase all current coordinates on which its endpoints differ, fewer than $2d$ by (5). This deletes weight at most two, since each erased index has at most one pair. The endpoints are now equal on the remaining coordinates. Merge their labels, redirecting all surviving pairs. Each survivor still differs on its own index, and its difference set can only shrink. Repeat, spending at most two per label. Hence

```math
b\lvert G\rvert\le 2(N+PH),\qquad
b\lvert J\rvert\le 2N+(b+2)PH+bB_L\le4N .
```

The last step uses (4), $`B_L\le h/2^b`$, $`2b+2\le2^b`$ and $`h\le N`$. This proves (3).

## Summing disjoint gaps

Use $`b=4^j b_0`$ for $`0\le j\lt m`$. All satisfy $`16b\le n`$. Their half-open intervals $`[L,U)`$ are disjoint, since the upper endpoint at $4b$ equals the lower endpoint at $b$. Each gap contains at least $`h-\lvert J\rvert`$ gates, one per represented cell. Also $`b\ge4m`$, so by (3) each omitted set has $`m\lvert J\rvert\le N`$. Summing, the represented cells cost at most $N$ gates in aggregate and there are at most $N$ omissions in aggregate. This proves (1).
