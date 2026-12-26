# A single distribution against all fixed sets in a forest

**Larger-gap control, conditional on sparse monotone matching hardness.** This changes the upper test. It applies in particular to the [full-cube weak construction](weak.md), where there is correctness at every weight. It gives no lower bound at the assigned square-root logarithmic gap.

Use the external [degree-three matching theorem at 377e003c](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L80-L97) as translated in [TABLE at d3730bf6a](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/obstruction.md#external-input-and-quantifiers). For some fixed $`0\lt\lambda\lt1`$ at every sufficiently large side $u$ there is a host with $`u\lt r\le3u`$ actual edges where monotone perfect matching needs at least $`2^{\lambda u}`$ binary gates. Restricting attention to actual edges is legitimate because those circuits also serve the all-pairs subgraph promise.

## Statement and order

Fix a price exponent $C$ and any desired tail exponent $D$. For a sufficiently large fixed $c$ take

```math
u=\lceil c\log_2 N\rceil,\qquad g_*=2u,\qquad
m_0=\lceil(\log_2 N)^5\rceil.
```

At any central start $w$ and for any star forest $F$ there is **one law** $`\nu_F`$ on true graphs of weight $w$, fixed before the signed answer and price set. For every set $`E\subseteq F`$ of size $`m\ge m_0`$ and every signed answer $H$ of size at most $`N^C`$ rejecting every false graph at $`w+g_*`$, for a fixed $`\kappa\gt0`$ one has

```math
\Pr_{Y\sim\nu_F}
  [\exists T\in\mathcal T_Y(H): |T\cap E|\le\kappa m]
 \le N^{-D}.
\qquad (26)
```

An answer may be incomplete, in which case a low graph without a proof is outside the event. This bound holds separately for each fixed pair. A union bound over a polynomial list applies on taking $D$ larger than its exponent. For complete answers, (26) lower bounds the **distribution-dependent** game of (1) restricted to sets in $F$ by $`\kappa(1-N^{-D})`$. The minimizing policy can see the graph law. Moreover any fixed law on the forest with atoms at most $`1/m`$ obeys the analogous probability bound $`2N^{-D}`$ at price $`\kappa/2`$. Indeed decompose it into a mixture of uniform laws on $m$-sets. On every graph admitting a proof of that price, at least half the mixture gives that particular proof price at most $`\kappa`$. Average (26).

## The common reference

Take the host above. There is a law on actual perfect matchings under which every positive circuit of size at most $`2^{\lambda u/2}`$ rejecting all matching no inputs accepts at most a $`2^{-\lambda u/4}`$ fraction. Otherwise repeatedly cover that fraction of the remaining perfect matchings, requiring at most $`\lceil(r+1)2^{\lambda u/4}\rceil`$ such circuits. Their OR computes the increasing function on all inputs, contradicting the host bound. Use the uniform law on the nonempty remaining set when the process stalls. This is [the earlier hard-law argument (9)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/lower.md#external-input-and-hard-distribution).

Use the [threshold groups (17)–(19)](forest.md) with two modifications. Use the old matching function with $`a=u`$, verified by guessing a selection of high edges with exactly one at each vertex, at cost $`O(r^2)`$ before the threshold counters. Also take $p$ a sufficiently small **constant**. Give each forest edge independent probability $`p/2`$ to join the reserve and $`p/(2r)`$ to enter each data group.

The record construction still fits whenever the used edge count is at most $`2pV`$. The reason for a constant thinning rate is that a binary population count on $b$ bits takes **linear size**. Pad to a power of two below $`2b`$ when needed. At level $i$ add at most $`2b/2^i`$ pairs of $i$-bit counts by binary carry, using $`O(i)`$ gates each. Summing over $i$ and comparing with the threshold costs $`O(b)`$. Thus the record vertices, centers and parts total at most a fixed constant times $`2pV+r^2`$. Choose $p$ so this is below $`V/64`$ eventually. Then the precise [weight-shift inequalities (4)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/placement.md#fit-the-order-start-and-reserve-simultaneously) give the central start. The fixed choices of the remaining records and filler depend only on the partition and parameters.

Choose the random partition, then the matching from the hard law, then the reference graph of (18), independently filling each group at the prescribed count. If the partition exceeds the size allowance or lacks a data group, use any fixed low yes instead. This defines $`\nu_F`$ without $E$ or $H$.

For each fixed $E$, except with probability $`o(N^{-D})`$, the size allowance holds, the intersection with the reserve has size at least $`pm/4`$ and each data intersection has size at least $`pm/(4r)`$. The upper tail follows by domination by a binomial on $V$ sites of mean $`pV`$, and the remaining tails by the half-mean bounds. Conditional on such a partition, (19) for this one set holds except with probability at most

```math
r(V+1)\exp(-pm/(32r^3))=o(N^{-D}).
```

Here $`m\ge m_0`$ and $`r=O(\log N)`$. No union over the possible price sets is used.

## A safe circuit for a fixed actual draw

For the analysis at that fixed $E$ draw the wiring of (18), with one uniform live position from the intersection in each group and $`a+g_*=3u`$ reserve positions from the reserve intersection. Choose $`0\lt\theta\lt1/2`$ with $`3H_2(\theta)\le\lambda/8`$, where $`H_2`$ denotes binary entropy in bits. Buy copies for all subsets of at most $`\lfloor\theta r\rfloor`$ old indices. At each masked index replace the live pair by $`(0,1)`$. The number of masks is at most $`2^{H_2(\theta)r}`$, since each listed subset has Bernoulli probability at least $`2^{-H_2(\theta)r}`$ at inclusion rate $`\theta`$.

Every old false input stays false after deleting its masked ones. Its weight after masking is at most $`r\le3u`$, so the reserve can raise the graph to exactly $`w+g_*`$ with both wired rails dominated by genuine rails, just as for (20). For each fixed actual draw the OR of the masks is safe on every old false input. Its size is at most

```math
(N^C+1)2^{H_2(\theta)r}\le2^{\lambda u/2}
```

eventually for $`c\gt4(C+1)/\lambda`$. Its acceptance probability under the hard matching law is at most $`2^{-\lambda u/4}`$.

Now consider a good reference word with a proof as in (26). Conditional on that word and matching, under the actual experiment the expected number of live positions it requests is at most $`16r\kappa/p`$ by (19). All such positions are absent. For $`\kappa\le p\theta/32`$ the conflict mask is paid with probability at least half. The reserve has at least $`pm/8`$ positions remaining at each step eventually. It misses every request with probability at least

```math
(1-8\kappa/p)^{3u}
   \ge\exp(-48\kappa u/p)\ge 2^{-\lambda u/16}
```

for sufficiently small fixed $`\kappa`$. These conditional choices are independent. On success all requested negatives and the whole positive word remain available. The likelihood ratio of the word in the actual draw to its reference probability is at least half by (18)–(19). Consequently the probability of a good reference word with such a proof is bounded by $`4\cdot2^{-3\lambda u/16}`$. Taking also $`3\lambda c/16\gt D+1`$ and adding the two exceptional probabilities proves (26).

## Arbitrary sets and the remaining range

Choose a random forest as in [(25)](reach.md#large-sets-even-with-many-alternatives), then sample from $`\nu_F`$. The resulting single law works for **all** fixed sets of size $`m\ge8Vm_0`$ with bound

```math
\Pr[\exists T\in\mathcal T_Y(H): |T\cap E|\le \kappa m/(8V)]
 \le N^{-D}+2\exp(-m/(32V)).
\qquad (27)
```

Indeed when the random intersection has size at least $`m/(8V)`$, such a proof would qualify on that intersection. Thus the unrestricted weak value $`W_m`$ for a complete answer in this range is at least $`\Omega(1/V)`$. The support requirement exceeds that of (9). This gives no contradiction to the [ordinary-size weak construction](weak.md).

For a full source, no polynomial list of its upper-sound full-source alternatives can have (16) on one fixed forest if they also reject at this larger gap. This shows precisely why the partial monotonicity of the many alternatives in (4) on unrelated sets cannot simply be concentrated onto one forest while retaining all their rejection guarantees. The current ticket asks only for rejection at $`g`$, well below $`g_*`$.
