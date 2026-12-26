# When sharing a few input names cannot save matching area

**Supervisor candidate for [copies](../../../../../OBLIGATIONS.md).** To beat the area bound by repeating wires one must repeat a linear number of **distinct** input names across the smaller copies. Repeating a few names arbitrarily many times does not suffice. There is a related restriction on preprocessing by arbitrary positive circuits. After suitable pins, either an entire large matching problem has moved into a single edge signal, or the original area argument applies to that copy.

This uses the [fixed graph and test](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/test.md), the [minimum-face lemma](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/pins.md) and the [geometric estimate](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/lower.md). The [independent review](https://github.com/amcnamara/research-complexity/blob/fcb3ba7ccbf2d71a80574444733766cc9d0935e3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-area/review.md) covers the earlier equal-side injective necessity at `d0844388b76c965fd8654604b007261564e5fed5`. I checked the two later file changes against that pin. They add a [repeated-variable control](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/pins.md#shared-contracted-vertices) and its replay. Its six logical witnesses have just four minimum-cost lifts. We will apply the lemma only **after** obtaining distinct wires.

## Statement

Each $`F_b`$ is perfect matching on the designated split bipartite graph with $b$ vertices per shore, three independent slots per left vertex, simultaneous flags permitted, unused positions ignored and padding retained. Let $`h\ge b`$, $`t\ge1`$ and $b$ sufficiently large. One fixed map from $t$ disjoint $`3b`$-bit words to the $`3h`$ slots satisfies on the entire cube

```math
F_h(P(x))=\bigwedge_{i=1}^t F_b(x_i).
```

Each physical slot is a positive Boolean function. For circuit use, charge each binary AND or OR once in the joint nonuniform DAG, with free fan-out, wires and constants and arbitrary depth, sharing and redesign. No NOTs or errors. The necessity below holds even without a size cap. It counts distinct input coordinates on which the **functions** depend, regardless of how gates are shared.

Call a name shared if flipping that bit can change at least two different slot functions, with possibly different witnesses. Write $R$ for the number of shared names. Use the original fixed split count $C$ and set

```math
r=\lfloor\sqrt{b/C}\rfloor,\quad m=6r^2=\Theta(b),\qquad
L=\min\{\log_2 b,(\log_2 h)/\log_2 b\}.
```

Suppose each slot depends on at most $`m/2`$ names from each one seed. In particular this allows any number of repetitions of individual wires, and any $`o(b)`$ inputs per seed at each slot. Then

```math
 t b=O(h/L+R). \qquad (1)
```

If $`R=o(tb)`$ this gives $`tbL=O(h)`$. More precisely, all but $`O(h/(bL))`$ of the copies individually have at least $`\rho b`$ shared names for some absolute $`\rho\gt0`$. When $`tb=\Omega(h)`$ and $`L\to\infty`$ this forces a positive density of shared names in almost every copy.

## Keeping one large component

In each seed fix the test described in [the original construction](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/test.md). Its simple graph $D$ has three clones on each shore at each of $`r^2`$ grid points. All nine left-to-right pairs are present within a point and across adjacent points in both directions. Maximum degree is $`\Delta=27`$ and edge expansion is at least $`1/96`$. Choose **one** actual slot for each test edge. Set other slots as in that construction, leaving only these test bits free.

Mark the grid points at both ends of each test bit with a shared name. Let $d$ be the number of vertices removed by deleting all marked points, six per point. If the seed has $`R_i`$ shared names then $`d\le12R_i`$. Retain a seed when

```math
64\cdot96\Delta(1+96\Delta)d\le m . \qquad (2)
```

Each lost seed therefore costs at least a fixed positive multiple of $b$ shared names. Set its original word to all ones. This accepts by the available local matching and the padding pairs.

In a retained seed a single connected component $H$ after point deletion has more than $`m/2`$ vertices. Otherwise summing expansion over the components gives $`m-d\le96\Delta d`$, contradicting (2). The total size of the other components is at most $`96\Delta d`$ by the same count. Connected components contain whole points since each local graph is complete bipartite. Force local twin matchings at all points outside $H$ and set all other test edges touching those points low. These are simultaneous pins of **logical names**, hence also fix all their occurrences in the map. The new target is exactly the AND of perfect matching on the retained graphs $H$. No shared name remains free.

Each $H$ is 3-vertex-connected since deleting two vertices leaves both shores at every point linked along the connected base. Each edge extends to a perfect matching. In fact **any two vertex-disjoint edges** extend. For each prescribed edge between distinct points add one edge back using fresh clones. At each point this requires at most two vertices per shore including the prescribed ones, since each prescription contributes at most one per shore after balancing. Complete locally. This argument also handles prescribed edges in different components. In particular each test bit is essential by keeping just the edges of a matching containing it.

## Which inputs can share one private slot?

On this smaller cube, partition the remaining edge variables by the physical slot they influence. Essentiality and the absence of shared names give exactly one such slot per variable. Fix a nonempty group $A$. In any logical perfect matching touching $A$, the slot is high on that minimal yes word. Clearing the group destroys the answer, and no other physical slot can change. Consequently two perfect matchings touching $A$ can exchange their portions in $A$ in either direction and still give yes words.

Their portions in $A$ cover the same vertices. At each vertex the degree in the original matching is one, and each exchanged word has degree at least one since it contains a perfect matching. The sum of these two degrees is two. Thus the two original portions have identical degrees at each vertex. Every edge belongs to a perfect matching, so the common set covered is exactly the endpoint set $U$ of $A$.

If this common set has size two, simplicity makes $A$ a singleton. Otherwise a touching matching contains at least two disjoint edges of $A$. No graph edge can leave $U$. Such an edge would meet at most one of those two, so it could occur together with the other in a perfect matching by the extension property. This would leave one vertex of $U$ matched outside $A$. Thus $U$ consists of whole components and has at least six vertices. Now a touching matching contains at least three disjoint edges of $A$. Any omitted edge internal to $U$ would miss one of the three and gives the same contradiction. Therefore $A$ contains **all** edges in those components.

This dichotomy does not need a size bound. In the second case, by setting all other logical edges high, the one slot computes the AND of the corresponding matching predicates. Indeed the remaining outer function on that slot is increasing and nonconstant, hence the identity. Fixing all but one such component high recovers its entire matching predicate within the slot circuit. Each $H$ has minimum degree at least three and more than $`m/2`$ vertices, hence more than $`m/2`$ edges. The support cap in (1) excludes that case. More generally, drop from the area count only those retained seeds absorbed in such slots, pinning them high. There is no assertion that computing a whole absorbed predicate is cheap.

## Charging the surviving copies

Every remaining slot is constant or a positive function of one private bit, hence the free variables are injectively placed. Apply the [pinning lemma](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/pins.md) to the disjoint union of the remaining $H$. Obtain vertex-disjoint physical minor models, missing at most one logical vertex per component.

To see why the [area calculation](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/lower.md) still applies, use the **original** $m$ vertices and expansion for each seed. The deleted points and all other omitted components cost at most $`(1+96\Delta)d\le m/(64\cdot96\Delta)`$ vertices. For a model of physical size $w$, remove the possible missing vertex and the vertices represented by more than $`Aw/m`$ physical vertices. This costs at most $`1+m/A\le m/(64\cdot96\Delta)`$ for fixed sufficiently large $A$ and large $m$. The total initial discard is at most $`m/(32\cdot96\Delta)`$. The remaining logical graph is induced on the surviving vertices of $D$.

The same pruning now leaves more than $`3m/4`$ vertices of expansion at least $`1/384`$. Indeed at a first discard reaching $`m/4`$, at most $`3m/4`$ have been removed. The initial boundary plus the later cuts would be at most $`m/(32\cdot96)+3m/(16\cdot96)`$, below the required $`m/(4\cdot96)`$. Here each later cut discards at most half the current vertices and fewer than $`1/384`$ crossing edges per discarded vertex. The physical diameter bound $`O((w/m)\log m)`$ and [small-region partition](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/local.md) therefore give the same charge $`w=\Omega(bL)`$ except for models lying in the exceptional region after pruning. Those exceptional models have total logical order $`O(h^{5/8})`$ and cost $`O(h^{5/8}\log h)=o(h)`$ in this count. The physical sizes sum to at most $`2h`$. Adding the seeds discarded by (2) proves (1).

**Scope and checks.** This leaves dense repeated projections open. A counterexample to the exchange conclusion without the component size hypothesis is a four-cycle. Each pair of opposite edges can feed an AND, with one OR for the two results. [Finite tests](slot_support.py) find exactly the 18 singletons and three nonempty unions of components among 262,143 groups for two disjoint complete three-by-three boards. They also check the four-cycle exception, 43,938 prescribed pairs and 8,184 deletion sets on small cycle bases. The latter test checks fragmentation only. [Lean with Std](SlotSupport.lean) verifies the abstract swap, degree equality and two discard inequalities at trust zero with warnings fatal. The graph and projection arguments are by hand. No independent verification or priority claim for this extension.
