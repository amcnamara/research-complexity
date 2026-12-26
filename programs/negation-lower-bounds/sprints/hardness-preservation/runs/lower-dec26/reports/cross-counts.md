# Preserving both sets of counts while forcing linear score span

**Supervisor · [family](../../../../../OBLIGATIONS.md) · candidate method obstruction.** Each winning word may now use two partitions, with arbitrary intersections. In place of swapping within one cell, we change all the bits of a short alternating cycle. An entire collection of disjoint paths is prepared for each pair of partitions. This permits the choice of the pair and of the certificate to change after every move.

## Claim

Use the [seed and boundary condition](https://github.com/amcnamara/research-complexity/blob/0d2f8bca928e95aac249f5c5e8d2b27450e36034/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reserve-steps.md#statement) at length $n$. Put $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log_2 m)`$ with $`m^c\le 2^{k/2}`$. The seed $h$ accepts sets containing the image of $`1,\ldots,k`$ under some polynomial of degree below $c$ over the field of order $m$, with at least $`\lceil k/2\rceil`$ distinct image points. Let $s$ be a nondecreasing integer score on the cube, strictly increasing on each edge where $h$ changes. Write $v$ for its span.

Fix $`A\ge1`$ and $`0\lt\eta\lt1`$. Before seeing any word, list at most $`n^A`$ signed CNFs with at most $`n^A`$ clauses in total. Also list at most $`n^A`$ systems. Each system gives all of the following observations.

* The counts of ones in **both** of two partitions of the $m$ positions, each with at most $`k^{1-\eta}`$ cells.
* All bits on a designated set $E$ of at most $`2^{-16}m`$ positions. This set can be different for every system.

At each winning $X$ of weight in $`[m/32,m/16]`$ suppose there are one system and at most $`\kappa k/L`$ listed CNF answers such that agreement with $X$ on those observations and answers implies $`s(Y)\ge s(X)`$ for every agreeing $Y$, including losers. Choice of system and answers may depend arbitrarily on $X$. For sufficiently small $`\kappa\gt0`$ depending on $A$, this forces

```math
v=\Omega_{A,\eta}(m). \qquad (1)
```

The total weight score attains order $m$. Taking the common refinement in [the one-partition estimate](https://github.com/amcnamara/research-complexity/blob/0d2f8bca928e95aac249f5c5e8d2b27450e36034/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reserve-steps.md) would use up to $`k^{2-2\eta}`$ cells even without $E$. For $`\eta\lt1/2`$ that number can exceed $k$ by a power and can even exceed the permitted range of the estimate. A certificate here sees the two marginals. The intersection counts may change in the exchange. Normalize $s$ by subtracting its minimum throughout.

## A batch of independent samples

Write $`\alpha=2^{-10}`$. Choose an integer $`d\ge2`$ with $`(1-\eta)(1+1/d)\lt1`$. There is a fixed integer $D$ depending only on $`\eta`$ with the following property for a fixed system.

Take $c$ independent uniform positions called marks, and $Dc$ independent uniform auxiliary positions, all with replacement. Each auxiliary slot has its own independent fair bit. With failure probability $`\exp(-\Omega_\eta(c))`$, or smaller, all but at most $`3\alpha c`$ marks have the following **simultaneously disjoint** replacements, where disjointness for now means auxiliary slot indices.

Represent a position by an edge from its first cell to its second cell, keeping the two vertex classes separate. A replacement for a mark is an odd path of at most $`2d-1`$ auxiliary edges between its endpoints with current bits $`0,1,0,\ldots,1,0`$. Neither the mark nor any slot on its path lies in $E$. Repeated physical labels in this experiment will be handled below.

**Short cycles.** In a bipartite multigraph with at most $`a=2k^{1-\eta}`$ vertices, greedily remove edge-disjoint cycles of length at most $`2d`$, allowing a pair of parallel edges as a cycle. Fewer than $`2a^{1+1/d}+2a`$ edges remain. Indeed a graph with at least that many edges would have a nonempty subgraph of minimum degree at least $`2a^{1/d}+2`$, by deleting vertices of lower degree. Without short cycles this subgraph is simple and the nonbacktracking paths of length $d$ from a fixed vertex have distinct endpoints. A repeated vertex or two distinct paths to the same vertex would give a cycle of length at most $`2d`$. There would be more than $a$ endpoints. The remainder bound is $`o(c)`$ by the choice of $d$.

**Few marks sharing a cycle.** Use $C c$ auxiliary slots for one round, where $C$ is a fixed integer large enough that $`2d/(C+1)\le\alpha/8`$. Shuffle the $`N=(C+1)c`$ samples without exposing their roles or bits. They are independent uniform positions. The roles of the $c$ marks are a uniform $c$-subset independent of the shuffled positions. Discard the slots in $E$ and select cycles by the rule above, breaking ties using only positions and shuffled indices. Except with probability $`\exp(-\Omega_\eta(c))`$, at most $`\alpha N/8`$ slots lie outside the cycles, counting the discarded ones. Indeed the number discarded has independent indicators of mean at most $`\alpha/64`$ and the remainder is $`o(c)`$.

To see the tail for the marks, temporarily mark slots independently with probability $`p=1/(C+1)`$. Charge one miss for a marked slot outside the cycles or in a cycle with at least one other mark. Given a good set of cycles the expected misses are at most

```math
c(\alpha/8+2dp)\le \alpha c/4.
```

The separate charges $`X_j`$ from individual cycles and leftover singletons are independent and between zero and $`2d`$. For their sum $X$,

```math
\Pr[X\ge\alpha c]\le
\exp\left(\frac{(e-1)\mathbb E X-\alpha c}{2d}\right).
```

This follows by bounding each $`\exp(X_j/(2d))`$ by the line through its endpoint values. The same estimate with bound one gives the discarded-slot tail above. Conditioning on exactly $c$ marks costs at most $`N+1`$, since $c$ is a mode. Thus all but at most $`\alpha c`$ marks have cycles containing no other mark except with exponentially small failure probability.

**Signs.** Use an even constant number $H$ of rounds with the same marks, independently shuffled with fresh auxiliary slots each time. Set $`D=HC`$. A union bound applies to the round failures, even though the marks are shared. At most $`2\alpha c`$ marks get fewer than $`H/2`$ usable cycles. In each usable cycle remove the mark. The remaining path has the desired bits with probability at least $`2^{-(2d-1)}`$. Conditional on all positions, roles and shuffles, these trials involve disjoint auxiliary slots, including across rounds. Choose $H$ so that $`(1-2^{-(2d-1)})^{H/2}\le\alpha/4`$. Among marks with at least $`H/2`$ trials, at most $`\alpha c`$ fail except with exponentially small probability by the preceding exponential estimate with bound one. Choose one successful path per surviving mark. This proves the batch assertion. The choices of shuffles can be forgotten since we only require existence of the paths.

## From slots to actual bits, uniformly over the lists

Use [the ordered experiment](https://github.com/amcnamara/research-complexity/blob/0d2f8bca928e95aac249f5c5e8d2b27450e36034/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reserve-steps.md#one-sample-for-all-blocks). A random polynomial with independent uniform coefficients gives an image $S$. A uniform ordering of its complement supplies an initial set $B$ of size $`f=\lceil m/32\rceil`$, then $J$ disjoint ordered reserves $`R_i`$ of size $r$, with

```math
r=\lfloor\epsilon m/L\rfloor,\quad
J=\left\lfloor\frac{\lfloor m/16\rfloor-f-k}{r}\right\rfloor,\quad
B_i=B\cup\bigcup_{a\lt i}R_a .
```

Give each reserve slot an independent fair initial bit. Fix $`\epsilon`$ sufficiently small in terms of $A$. The supply and decision path conclusions there hold simultaneously with probability tending to one.

1. $S$ is eligible. All words between $B$ and $`B_{J+1}\cup S`$ lie in the stated weight range. Every winning such word has more than $`k/16`$ points of $S$.
2. For each block, with $`S\cup R_i`$ live and exterior ones $`B_i`$, every listed CNF has a decision tree of depth less than $`t=\lceil4(A+1)L\rceil`$ on **all** completions. This uses [the finite switching estimate](https://github.com/amcnamara/research-complexity/blob/027946218bea41ea295ef06e6b09fa66cc97e091/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md) with inclusion probability parameter at most $`2\epsilon/L`$ through order $c$ and exterior bias between $`1/64`$ and $`1/8`$. The initial bits play no role in that estimate.

For each block we also require the following property. For every system and every $`U\subseteq S`$ of more than $`3k/64`$ points, there are at least $`Fk/32`$ paths of the stated form, with

```math
F=\lfloor r/(Dk)\rfloor ,
```

each joining the two cells of some mark in $U$. The source point can recur, but the paths use disjoint **physical reserve positions**. All paths and their respective marks avoid the designated $E$ for that system.

For one block first use $r$ independent uniform auxiliary draws on the entire field, independent of the polynomial. Split them into $F$ groups of $Dk$ slots, ignoring leftovers. In each group batch the $k$ polynomial evaluations by consecutive chunks of $c$ indices, ignoring fewer than $c$ last indices. Assign each full chunk its own $Dc$ slots. Within one chunk the evaluations are independent uniform by interpolation. This application does not condition on $S$ or eligibility. A union bound over chunks, groups, systems and blocks costs at most $`n^A`$ times a polynomial in $m$, affordable since $`c/L\to\infty`$. Independence across chunks or groups is unnecessary. For each system each group thus loses at most $`3\alpha k+c\lt k/128`$ evaluation indices eventually.

Now convert the auxiliary draws into the required uniform ordered reserve outside $S$. At each step keep the draw if it is outside $S$ and all earlier **outputs**, otherwise redraw uniformly from the remaining eligible positions. Keep each slot's bit. This gives exactly the correct law conditional on $S$. At each step the conditional replacement probability is at most $`(k+r)/m`$. For the number $M$ replaced, successive conditioning gives

```math
\mathbb E[2^M]\le (1+(k+r)/m)^r,\qquad
\Pr[M\gt Fk/128]\le 2^{-Fk/128}\exp(r(k+r)/m).
```

This is $`\exp(-\Omega_\eta(r))`$ since $`r/k\to\infty`$, $`Fk=\Theta_\eta(r)`$ and $`r=o(m)`$. We need only this coupling for a single marginal block. The required property involves just $S$, its evaluations and that block with its bits, so sum the failure bounds over the actual blocks.

For a given $U$ choose one evaluation index per distinct point. In each group more than $`3k/64-k/128`$ of these indices have paths. Discard every path touching a replaced slot. Since the paths for a fixed system are slot-disjoint across all groups, at most $M$ are discarded. All surviving paths occupy distinct actual reserve positions. There are at least $`F(3k/64-k/128)-Fk/128=Fk/32`$, as required. This deduction is deterministic for all $U$ at once.

## An exchange and its repair

Fix an experiment satisfying all conclusions. Start at $`B\cup S`$. At block $i$ turn on the initial ones of $`R_i`$. These additions preserve a win. Carry out

```math
T=\lfloor Fk/(256d)\rfloor
```

moves before filling the entire block with ones. At each move take the current winner $X$, its chosen system, and the union of the paths in the chosen CNF decision trees at $X$. At most $`k/128`$ bits are queried for sufficiently small $`\kappa`$. Let $U$ be the unqueried points of $`S\cap X`$. It has more than $`3k/64`$ points. The available paths for this system and $U$ are disjoint in the reserve. Queries and all earlier moves within the block exclude at most

```math
k/128+(2d-1)T\lt Fk/32
```

paths, even if the earlier systems were different. Mark every slot used in a move as spent, including restored slots. The chosen fresh path therefore still has its initial bits.

Delete its mark $z$ and flip the path bits to get $Y$. At each internal vertex one addition cancels one deletion. At each endpoint the extra addition offsets deletion of $z$. Thus all counts in both partitions persist. Bits in $E$ and on the chosen decision paths stayed fixed, so $`s(Y)\ge s(X)`$.

* If $Y$ wins, keep it and retire $z$ permanently. No future reserve can supply a point of $S$.
* If $Y$ loses, restore **every** removed one, including $z$. This gives a superset of $X$ and hence a winner. Along the increasing chain from $Y$ there is a boundary edge. The score strictly increases. Restoring $z$ alone need not suffice.

Filling the rest of the block recovers exactly the exterior $`B_{i+1}`$ and cannot decrease the score. Thus $`v\ge JT-k`$ by [the accumulation inequality](https://github.com/amcnamara/research-complexity/blob/0d2f8bca928e95aac249f5c5e8d2b27450e36034/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/ReserveSteps.lean). Since $`J=\Theta(m/r)`$, $`T=\Theta_\eta(r)`$ and $`k=o(m)`$, this proves (1).

**Scope and checks.** The [odd comparison consequence](https://github.com/amcnamara/research-complexity/blob/0d2f8bca928e95aac249f5c5e8d2b27450e36034/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/reserve-steps.md#statement) applies under this certificate assumption. It leaves unrestricted cuts, a general vector of overlapping measurements, and both full-target NOT budgets open. [Lean with Std](CrossCounts.lean) verifies the incidence identity for any odd path and strict gain along a restoration chain at trust zero with warnings fatal. The first uses `propext` and `Quot.sound`, the second no axioms. [Finite checks](cross_counts.py) via `python3 -B cross_counts.py` cover 42 cycle anchors, 455 role placements, 512 sign patterns and 73 ordered refill laws. A toy conjunction still loses after restoring just the mark in 40 of 42 cases. These are controls for the individual steps. The sampling and assembly remain hand proofs pending independent review. No priority claim.
