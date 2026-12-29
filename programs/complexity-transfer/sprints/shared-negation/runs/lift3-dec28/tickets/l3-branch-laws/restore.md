# Restoring paths against a whole bank of alternatives

**GUARD · reuse · candidate.** Under the [same assumptions and accounting](faces.md) change only the law of the raw permissions. The result below removes the dependence on overlap for a large class of filters. It applies even to filters using other signs of evidence through additional positive tests, and to a polynomial list of entirely different partitions chosen after both laws. All choices use the **same** random experiment. The residual installation is addressed separately.

Use the alternatives, viable tables $Q$, terminals, scores $T$, positive pairs with property (4), veto count $G$ and selected levels $S$ of [the first estimate](faces.md#sharing-at-a-level). Each hit has a designated alternative and score. Allow at most $`P^A`$ distinct alternatives at any fixed $`A\ge1`$. More generally allow several labels per hit if each label is transmitted to the earlier point of any comparable pair with unchanged $G$. There may be arbitrarily many hits per word.

Call a physical edge on a designated path **forced** when the path is still free, the edge crosses blocks and its stabilized projection is a singleton. For each hit count the number $F$ of such edges under its own treatment, allowing arbitrary additional singleton projections elsewhere. For any $`0\le m\le P`$ let $`E_m`$ mean at least one hit with $`F\le m`$. Write

```math
        D_m=1+\log_2\frac{P}{m+1},\qquad
        d_m=1+\frac{\ell}{D_m}.
```

At all sufficiently large orders the same law gives, on **either** sign,

```math
               \Pr[G\in S,\ E_m]\le C_A\,\frac{b\,d_m}{P},
               \qquad b=|S|\ge1. \qquad (6)
```

The identity filter at a positive has $`F=0`$. Every free core bit extends either way to a full solution. Thus arbitrary polynomially many simultaneous identity groupings give only $`O_A(1/P)`$ per count, even when every hit could use a different successful grouping. The same conclusion holds at $`m\le P^{1-\delta}`$ for any fixed $`\delta\gt0`$. Losses above that scale are quantified by (6). The estimates (2) and (5) also hold on this law, including on negatives with unbounded losses.

## A family of paths in the prescribed core

Only the following elementary graph argument is needed. Use the original cubic core of order $n$ and expansion $\lambda$ from [the first estimate](faces.md#the-data-and-the-class). In an auxiliary multigraph keep a subset $W$ of its vertices, initially all. Each connected component outside $W$ has at most two edges to $W$. For an attachment of size two with distinct endpoints represent it by one edge between the endpoints. Omit loops and retain all edges internal to $W$. Thus the degree is at most three and parallel edges are retained. Each edge is realized by a private path with interiors outside $W$, using a simple path through the component in the two-attachment case.

Any cut of $W$ lifts with the same size to the full core by assigning exterior components to one of their incident sides. The auxiliary graph therefore has edge expansion at least $\lambda$. While a nontrivial cut of size at most two exists, discard its smaller shore from $W$. This removes at most $`2/\lambda`$ vertices in a step. The union of discarded vertices and all old exterior components touching them has boundary at most two by the representation, so each new exterior component does as well. Inductively these components have order at most $`2/\lambda`$. Indeed at most a bounded number of old components can merge in a step by cubic degree, so a newly formed one is smaller than half the original core at large orders and the expansion bound applies. There are at most $`3|W|`$ exterior components by connectivity. Hence $`|W|\ge n/(1+6/\lambda)`$ throughout, and the final auxiliary graph $H$ has every nontrivial cut of size at least three. Its edges are represented by edge-disjoint paths of length at most a fixed $K$ in the given core. They may share endpoints. No lifting theorem on $H$ and no physical edge replacement are involved.

Choose a fixed large integer $R$ with $`1/R\lt\lambda/4`$. Take paths for edges whose pairs of endpoints have mutual distance greater than $`2R`$ in $H$ (minimum over the pairs). Removing **all** the chosen edges leaves an expanding bridgeless graph. To check a cut on a connected set of at most half the vertices, let $j$ be the number of removed crossing edges. At $`j\le1`$ there are still at least two left and at least two thirds of the previous boundary. Otherwise take the inside endpoint of each removed crossing edge. Disjoint balls of radius $R$ **within the set** each have at least $`R+1`$ vertices since they can start towards a different endpoint. At most $`1/(R+1)`$ times the order of the set was lost. This leaves expansion at least $`\lambda/2`$ and at least two edges. Sum over connected pieces for general sets.

## Sampling order and forward estimates

Set aside $`o(P)`$ physical core vertices for the installation. Exclude paths meeting them from sampling. Call those paths damaged, and retain their edges in the auxiliary graph only for graph estimates. On every other path initially permit both bits independently on every physical edge, with full Cartesian star lists and agreeing pins off these paths. All other input data may be conditioned on in advance. For a sufficiently small fixed $\xi$ take $`M=\lfloor\xi P\rfloor`$. Sample a uniform **ordered** list of $`2M`$ eligible edges of $H$ at the specified separation, and independent fair bits for every physical edge on each selected path. Fix the whole path at its step. Observe at a uniform step from $M$ through $`2M`$ as in (1). The ordered list is hidden. Each eligible edge excludes at most a constant $B$ others including itself by bounded degree. Choose $\xi$ so $`2BM`$ is sufficiently small compared to $`\lambda|W|/K`$. Greedy completion is always possible. Conditional on all other slots, one slot is uniform among at least a fixed positive multiple of $P$ edges. Conditional on a prefix it is a mixture of these laws. Conditional on the unordered set and bits of the prefix, its order is uniform.

For any one partition the number of edges of $H$ with endpoints in distinct blocks is at least $`\lambda|W|/3`$ by a balanced union of blocks. At each step, conditional even on the other slots, a fixed positive fraction of these choices remains available. In particular for fixed $\kappa\gt0$ small enough, except with probability $`\exp(-\Omega(P))`$, at least $`\kappa P`$ such paths are among the first $M$. Indeed if the chance of a crossing choice given the past is at least $p$, the conditional expectation of the exponential of minus its indicator is at most $`1-p(1-e^{-1})`$. Iterate and use Markov's inequality. Thus the conclusion holds simultaneously for all the polynomially many prescribed partitions. For a specific observed prefix check the number in that **unordered prefix**, without conditioning on the first $M$ positions.

Repeat the cut in [the forward proof](faces.md#why-contraction-cannot-hide-all-the-crossings) weighting by vertices of $W$. Retain just the ambiguous crossings of still free paths. Of at least $`\lambda|W|/3`$ edges of $H$ crossing the balanced cut, all but $`o(P)+2M`$ have free paths. Each has at least one physical crossing. Consequently $`F+D_0\ge\lambda|W|/5`$ with $`D_0`$ the terminal incidences on free paths. There are at least $`\lambda|W|/(10K)`$ distinct obstructing paths. The order estimate leaves a constant hazard for a forbidden fixing, including the factor $`1/2`$ for the wrong bit on a forced projection. This proves (2) and (5) unchanged up to constants. A coherent row still costs at most $`2^{-M}`$ in probability.

## What a restoration costs

First suppose $`m/P`$ is below a sufficiently small fixed constant. At an observed word take any one covered label with $`F\le m`$, chosen without seeing the order. In $H$ remove the prefix, then damage the exceptional edges and the at most $m$ still free paths with forced crossings. In the graph just before damage every cut of smaller side size $u$ has at least $`\max(2,\lambda u/2)`$ edges. After damage a bridgeless component remains on all but $`O_\lambda(m)+o(P)`$ vertices of $W$.

Here is a counting proof of the last assertion. In the remaining graph, split off all bridges and contract the resulting components to nodes in a forest. If every node had weight at most half of $`|W|`$, then either there is a connected component of weight greater than half and one takes a weighted centroid node in that tree, or every whole tree has weight at most half. In the first case the components after removing the node each have at most half the weight of $W$ and boundary at most one in the damaged graph. In the second case take the whole trees. More generally, if a node already has more than half the weight take that node and the components after removing it. In all cases each of the chosen parts of weight $u$ has at least $`\max(2,\lambda u/2)-1\ge\lambda u/4`$ damaged boundary edges. Counting twice bounds their total weight by $`8/\lambda`$ times the number of damaged edges. Thus for small enough damage a single node must have more than half the weight, and all but the stated error.

The paths realizing that large component, after contracting the physical blocks, give a connected bridgeless graph of ambiguous crossings. A path may run through a block more than once. The conclusion follows by lifting any cut to the subdivided component, and holds even for blocks containing exterior vertices. All blocks touched by this graph stay live through every deletion round. Indeed no eligible part can contain all of it and any nonempty proper intersection has at least two live crossings. In particular every touched block has at least two live ambiguous incidences in the component.

At least $`\kappa P/2`$ fixed paths have endpoints **in different blocks** in this component, by the prefix count, taking the allowed constant for $`m/P`$ sufficiently small and using maximum degree three. Call these paths good for the chosen hit. Go back $d$ steps with $`1\le d=O_A(\ell)`$. Suppose both positions are in the observation range and $G$ is unchanged. At the earlier, larger word the same label holds, by positivity of acceptances and constancy of all vetoes. The tables can only be larger, so the same base component still survives. Each good path restored over these steps must have a forced crossing at this earlier word.

Indeed, if all crossings on the restored path were ambiguous, its union with the base would still be connected and bridgeless after contracting blocks. Before contraction the path joins two base vertices and has disjoint edges from the base. Every new crossing lies on a closed walk with no repeated edge. The first crossing from the endpoint block therefore supplies a third live incidence, a terminal. This flag was absent at the observed word, where that physical bit was fixed. The score could not have stayed the same. This proves the assertion even if the filtering has no global solution. At the earlier word the number of forced free crossings is at most $`m+Kd`$. On all paths free at the observation this follows from shrinking nonempty projections. Only the restored paths can contribute others.

## Counting the two orders

Given an unordered prefix with a chosen hit as above, restoring its last $d$ positions samples without replacement. At every draw at least a fixed fraction of the remaining choices are good. With probability at least $`1/2`$ at least $`\tau d`$ good paths are restored for a sufficiently small fixed $`\tau\gt0`$ and $d$ above a fixed constant. This follows from the same exponential estimate used for crossing choices. The lower bound applies after choosing among simultaneous hits, because no choice has seen the order.

Count the same event from the earlier word. For each prescribed alternative with $`F\le m+Kd`$ at that point, there are at most $`m+Kd`$ free paths with a forced crossing. For any specified slots among the next $d$ the probability that all choose such paths is at most $`(C(m+Kd)/P)`$ to the number of slots, by successive conditioning. Ignore scores and use the union bound over the alternatives. The probability of a hit with the good restorations and unchanged count is at most

```math
             P^A\,2^d\left(\frac{C(m+Kd)}P\right)^{\tau d}. \qquad (7)
```

Take $`d=\lceil C_A d_m\rceil`$ with $`C_A`$ sufficiently large. For $`m\le\sqrt P`$ the base in (7) is at most $`P^{-1/3}`$ eventually. Above $`\sqrt P`$ its negative binary logarithm is at least $`D_m/2`$ when the allowed constant for $`m/P`$ is small enough. In the latter case also take $`\tau D_m\ge4`$. In both ranges (7) is at most $`P^{-3}`$ after increasing $`C_A`$. All degree choices were fixed before $m$.

On each realized sequence at most $`bd`$ observed positions can have $`G\in S`$ and either no observed position $d$ steps earlier or a different count there. For each selected value only the first $d$ positions in its contiguous observed run qualify. This charges the initial boundary without assuming anything about labels outside the observation range. Therefore

```math
 \tfrac12\Pr[G\in S,\ E_m]
    \le \frac{bd}{M+1}+P^{-3}+\exp(-\Omega(P)).
```

This proves (6) in the small damage range. Above a fixed positive fraction of $P$, use (5) with at most $`P^A`$ alternatives since each can hit only one score at a time. This completes (6).

**Necessary forcing.** If $`g=P\alpha/b\to\infty`$ for union mass $\alpha$, then on at least half that mass **every hitting label** must force more than

```math
                     P\,2^{-C'_A\ell/g} \qquad (8)
```

crossing edges on free paths, for a large enough fixed $`C'_A`$. Use the floor of this value as $m$ in (6). Indeed $`g=O_A(\ell)`$ by (5), and $`d_m\le 1+g/C'_A`$ up to harmless rounding. Increasing constants gives both this conclusion and the exponential multiplicity from (5) on a common half of the hits. Midpoint gain requires forcing at least $`P\,2^{-O_A(\sqrt\ell)}`$, and endpoint gain requires linear forcing. Nothing here excludes such heavy forcing with large simultaneous overlap.

[Restore.lean](Restore.lean) checks the damage charge per part, the distance of a changed position from the start of its level, the count via residues modulo the stride and the two-order sum. [restore.py](restore.py) checks 949 restorations on subdivided prisms with partial contractions. All 949 controls forcing the first crossing instead gave a score tie for the terminal set, illustrating the need to count forced projections. It also checks 10,010 stride counts. The graph structure theorem, random prefix argument and exponent choice are by hand.
