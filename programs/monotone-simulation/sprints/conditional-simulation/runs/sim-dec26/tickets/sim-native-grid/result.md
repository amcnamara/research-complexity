# NATIVE · the square-root grid boundary

**Candidate for [native](../../../../../../OBLIGATIONS.md). The general bound remains open, even on disjoint complete grids.** I obtain two sufficient conditions, a necessary repair condition, and a common obstruction to several ways of extending the strict product proof. The obstruction has the proposed logarithmic deficit. It shows why proving it can require changing which inputs are exposed.

## The question

Let $`P=\Theta(k^2)`$ labels be independent fair bits. On the full cube fix one increasing Boolean vector with support at most $k$ per output and weight $`c+2|x|`$. Require one fixed conjunction of outputs to be high. Two fixed partitions have parts of size $`\Theta(\sqrt k)`$ with at most one label in each cross intersection. Thus labels are edges of a simple bipartite graph, and the parts are its row and column stars. Every required support fits a list of stars with total size at most $`Ck`$. Let $E$ be acceptance with at least $`P/8`$ distinct present labels whose individual deletion breaks the conjunction. Write
```math
R=P/k,\qquad D(E)=-\ln\Pr(E).
```
The target is $`D(E)=\Omega(R\ln k)`$. The [strict product proof](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/overlap.md#statement) needs the product of containing sizes normalized by $`4Ck`$ to be at least $`k^{-1+\epsilon}`$ on many pivots. Here the product is only $`\Theta(1/k)`$.

## Positive results

**Dispersed pivots.** Fix a partition of the stars into classes. If $`\rho P`$ pivotal labels have both endpoints in a common class for that label and a broken requirement listing at most $`\sqrt k/L`$ stars there, the deficit of this event is $`\Omega(R\ln L)`$, for any fixed $`\rho\gt0`$, $`L\le\sqrt k`$ and $`\ln\ln k=o(\ln L)`$. [The proof of (8)](selection.md) activates classes, then stars within them. Two endpoints in one class are more likely to be retained together. Maximizing other retained bits gives independent tests under the conditional fair law. The proof charges only their expected number, allowing arbitrary class sizes.

On disjoint complete grids use one class per grid. In any putative sequence with $`D(E)=o(R\ln k)`$, almost every pivotal label at a typical word must break only requirements with **many listed stars in its own grid**, yet with many support labels outside every bounded collection of grids. [The precise exponents](comparison.md#disjoint-complete-grids) hold for every fixed choice of covering lists. The [sparse comparison (11)](comparison.md#two-different-geometries) uses a four-cycle-free Wenger graph. In it no partition into classes with vanishing relative size contains even a constant fraction of all edges internally.

**Disjoint repairs.** Fix $`0\lt\epsilon\lt1/4`$ and $`M=k^\epsilon`$. Under that same little-oh hypothesis, for almost all pivotal labels of almost every word in $E$, every broken output needs $`\Omega(k/M^2)`$ pairwise disjoint repairs, each using $`O(M)`$ original zeros. Even after forbidding **all** its listed rows and any further $`O(\sqrt k)`$ rows, each repair can use just listed columns and at most one bit per column. The reverse orientation holds as well. For a listed row the repairs can restore the output even with $`M^{1/8}/3`$ other pivots in that row deleted simultaneously. [The repair proof (13) and (14)](repair.md) compares downward perturbations of a retained row with additions on all other rows.

**An unrestricted computation on one side.** For each output choose a side freely and read all its listed stars there jointly. In addition, take increasing Boolean answers each reading one listed star on the other side. The target follows if the total number of such answers charged per use across outputs is $`O(Pk^{1/4-\eta})`$ or the maximum per list is $`O(k^{3/4-\eta})`$, for fixed $`\eta\gt0`$. [Theorem (15)](answers.md) permits groups of stars as well with adjusted exponents. Its proof uses the disjoint repairs to force a large number of **individual insertions** that change the supplied answers in the same word. [The original array](array.md) meets this one-sided condition but [requires](uses.md) $`\Omega(P k^{1/4})`$ uses when both sides are charged, even allowing two arbitrary replacement partitions of total touched size $`O(k)`$ per output.

## One common obstruction

For **each** of the complete and sparse geometries the [four-copy construction (18)](responsive.md) has positive binary size $`O(k^3)`$ and
```math
D(E)=(1+o(1))R\ln k.
```
It satisfies all the original support and conservation conditions. The same vector exhibits the following failures before any restriction.

* For any fixed number of replacement partitions, the chance **conditional on** $E$ of covering deletion certificates at cost $`O(k)`$ each for $`\rho P`$ pivots meeting the improved product bound is at most $`\exp(-\Omega(R\ln k))`$. This allows a separate cover per deletion. The [weighted list argument](covers.md) forces a large number of prescribed ranks and matching private defects. Even a randomized choice of replacement partitions succeeding with constant probability requires $`\Omega(R\ln k)`$ information about the word.
* Even choosing the vertex classes after the entire word cannot give the dispersed hypothesis on $`\rho P`$ pivotal labels on more than an $`o(1)`$ fraction of $E$, for any $`L\to\infty`$. This follows from [the forced zeros in large intersections](comparison.md#when-even-choosing-the-classes-after-the-word-fails).
* [Pooling high ranks](tails.md) forces $`\Omega(k)`$ answers per required position on the charged side in either orientation of (15). At the same time, [the added batches](responsive.md#repairs-before-exposure) supply abundant disjoint repairs in both directions. The mean forced-deletion failure in (14) tends to zero.

A single fixed exposure of the two extra copies [removes the last obstruction](responsive.md#a-fixed-exposure-restores-the-bound). The remaining bits are fair at every leaf under the reference law. There is no guess of the batch values. The repair estimate then proves the logarithmic order uniformly, with a negligible exception for pivots on the exposed bits.

## Scope and next decision

Unrestricted singleton parts cover every support for cost $k$. They give neither the degree condition nor the $`O(\sqrt k)`$ list length. The [previous unconditional order](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/result.md) for that general conserved model remains $`\Omega(R\ln\ln k)`$. The selection theorem works also for [zero certificates](selection.md#remove-the-double-incidences) chosen per word with a common list per broken output, or per deletion under single coverage. The repair conclusion for listed columns uses a cover of the **support**, as [the three-bit example](repair.md#scope) illustrates. For choices of classes $J$ made after a transcript $T$, [inequality (10)](selection.md#adaptive-choices) charges $`I(X;J\mid T)`$ in addition to the deficit. Which deletion to count needs no guess.

For [native HALF-CLIQUE at a single middle weight](native.md), the one-sided representation bound or the stated uniform dispersion condition gives worst-case placement order $`\Theta(v\sqrt{\ln v/\ln\ln v})`$. The unrestricted lower order is still $`\Omega(v\ln\ln v)`$. Hosting the four copies on one physical witness gives a false positive. The [conditional budget](native.md#exact-cost-with-the-additional-source-hypothesis) retains the hypothetical ordinary size $`n^{A_0}`$ and additionally needs a common polynomial-size signed source on the entire band. There is no new NOT budget or unconditional circuit lower bound here.

**Next decision.** Test whether under little-oh deficit a partial exposure can preserve $`\rho P`$ pivotal labels while making the restricted $`b_i^*`$ of (14) bounded below by a fixed constant on that many labels in one orientation. A fixed tree would suffice if this happens on a subfamily of conditional mass $`\exp(-o(R\ln k))`$ with the counted stars still of size $`\Omega(\sqrt k)`$. Apply (13) and (14) uniformly on the leaves and average. The example rules out simply demanding this before exposure. The first missing step is to isolate the labels supplying remote repairs without exposing most of the pivots.

[Verification and comparisons](checks.md) separate the nine Lean lemmas, four finite controls, earlier proof dependencies and literature. Independent verification and priority are pending.
