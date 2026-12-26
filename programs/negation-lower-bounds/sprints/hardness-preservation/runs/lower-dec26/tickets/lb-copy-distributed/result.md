# One linear positive map passes the cut test on every retained half

**Candidate for [copies](../../../../../../OBLIGATIONS.md).** Choosing the surviving half of the logical inputs cannot force a cheap cut from size alone. One fixed map passes the simultaneous test on every such restriction, with a fresh choice of exclusions, realizations, implementation of its slot functions and cut allowed each time. It fails the full matching identity by one site.

## The requirement and the test

Keep [the same three-slot matching sequence](https://github.com/amcnamara/research-complexity/blob/7a7e8e5d49ffd31b54e1ba1c74800eaf74ac492c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/result.md). For fixed $`0\lt\delta\lt1`$, put $`b=\lfloor\log_2 h\rfloor`$ and $`t=\lfloor\delta h/b\rfloor`$. The open application requires a nonuniform positive map $P$ to the $`3h`$ slots satisfying

```math
F_h(P(x_1,\ldots,x_t))=\bigwedge_{i=1}^t F_b(x_i)
```

on **all simultaneous** $`3b`$-bit inputs per copy. Count each binary AND or OR gate once, with free constants, wires and fan-out and unrestricted sharing and depth. If $P$ satisfies the identity then fixing all flags of the discarded copies high leaves the same requirement at density $`\delta/2`$ on **any** $`\lfloor\delta h/(2b)\rfloor`$ retained copies, with $h$ and $b$ unchanged.

Write $`D_0=\log_2 b`$, $`J=\log_2 D_0`$, $`m=\lfloor hJ^3/D_0\rfloor`$ and $`B=\lceil D_0^2\rceil`$. In [the test (14)–(15)](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/avoid.md#choice-of-tests) forbid any $`O_\delta(hD_0^6)`$ pairs of sites as individual endpoint pairs. For each allowed system of $m$ short vertex-disjoint paths, choose any ordinary control word realizing the conjunction of its endpoint disjunctions on the full retained site cube. At a cut, substitute independent bits for the cut signals.

* $`r_E`$ counts the worst minimum number of pairs to fix in satisfying orientations to hold the **actual** cut vector constant on all remaining endpoints, allowing arbitrary settings of nonendpoints.
* $`q_E`$ counts gates in a common positive circuit on the sites producing all nonconstant remaining slot sections over the chosen words and all independent bit settings.
* $`e_E`$ counts distinct remaining slot functions with more than $B$ nonconstant sections.

The inherited necessary test at fixed positive density requires $`m-r_E-e_E\le O_\delta(m/J)`$ whenever $`q_E=o(hJ)`$.

## Counterexample to the inference from size

[The bound (10)](tradeoff.md) for our single $`O_\delta(h)`$-gate map is

```math
r_E\ge m-O_\delta(m^2 J^{13}/h)
\quad\text{or}\quad
\left(e_E\ge m \ \text{and}\ q_E\ge 2^{\Omega_\delta(m^2 J/h)}\right).
```

The loss in the first alternative is $`o(m/J)`$. The bound holds for every retained set of size at least $`\lceil t/J\rceil`$, hence for every required half eventually. The assertion for smaller densities concerns the constructed map only.

1. [Select data and guards](pool.md) by reserving 13 sites per copy. One low selector in the data field exposes the chosen copy’s ordinary controls and unreserved sites. Twelve other fields supply independent guards. Unlike the [earlier fixed source set](https://github.com/amcnamara/research-complexity/blob/e03b052200df3006938923979b534145cbb62429/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/guards.md), the sources can be chosen after the retained copies are known.
2. [Choose a single layout](layout.md) after the sparse exclusions. Each of $m$ cells receives two disjoint paths. Choosing one path in each cell gives $`2^m`$ distinct pooled control words under every assignment of realizations. The guards stay fixed.
3. [Read the control positions](tradeoff.md#reading-free-columns-with-independent-cut-bits) from the remaining sections on common site assignments, even when pin orientations vary and the actual cut vector changes. If many columns remain free, the section labels must encode at least half the choice bits. Many separate tags on a row with a witnessed zero supply distinct output functions.
4. [Check the physical answer](tradeoff.md#first-failed-physical-requirement). Fix the selectors and guards, and set all other retained nonendpoints low. The map agrees on each entire active endpoint cube. When one chosen pair is low and every other pair is high, raising one endpoint of its **unchosen** path completes a fixed physical perfect matching. The logical product still rejects.

[Other discarded assignments](pins.md) defeat the first map. A second fixed map passes the same test with discarded sites arbitrary if each discarded copy has a prescribed positive certificate on its ordinary flags alone, with linear total certificate size. The certificate can check one fixed matching avoiding all sites. This leaves open arbitrary accepting assignments that may require sites.

The next question is whether **correctness** on the full cube forces a cheap cut, for instance by allowing arbitrary accepting assignments to the discarded copies or enforcing rejection as unused sites rise. This result changes neither the K3 nor the native HC negation budget. [Author checks](verification.md) cover finite selection, counting and routing steps. [Source comparisons](comparison.md) separate the earlier rank review and the simultaneous shift bound from this construction. Independent review and priority remain open.
