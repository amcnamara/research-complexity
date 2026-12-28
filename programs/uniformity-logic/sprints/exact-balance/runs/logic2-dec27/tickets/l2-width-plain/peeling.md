# Defects and deep patches must coexist unless angles repeat

[Main proof](proof.md) · [flat orders](orders.md) · candidate hand proof

Use the same exact observations and $F$ from the main proof. A short cycle here is simple of length three through six. Fix a nonnegative integer $m$. On each connected component $H$ of an input let

* $`k_H`$ count defects for **any selection** as in the main proof,
* $`u_H`$ count vertices where some angle belongs to **two or more** short cycles of the graph,
* $`v_H`$ count centres whose entire closed radius-$`m`$ ball consists of vertices of type $F$.

The last two counts use the actual graph regardless of which cycles are selected.

**Effective replacement.** For fixed $m$, on the class with $`u_H=v_H=0`$ for every component, the exact histogram monoid is effectively finitely generated. For $m=0$ both restrictions are tests of the histogram itself. In particular a construction marking a phase by omitting some cycles with no duplicated angle cannot avoid arbitrarily deep patches of the plane type and still force nonperiodicity.

**Quantitative version for unrestricted witnesses.** Fix a Presburger test $Q$ on the histogram. There is a computable $C=C(Q,m)$ such that for every accepted graph of positive order $n$, either

```math
 n\le C\left(1+\sum_H \min\{k_H,\ u_H+v_H\}\right) \qquad (3)
```

or appending copies of one graph of order between one and $C$ keeps the test true for every number of copies. In particular, for a spectrum with no infinite arithmetic progression and **no repeated angles in the witness**, linearly many vertices in aggregate must lie in components having both a positive density of defects and a positive density of centres of such patches. The constants can depend on $m$. More explicitly if the sum in (3) is at least $`\epsilon n`$, components with both counts at least $`(\epsilon/2)|H|`$ carry at least $`(\epsilon/2)n`$ vertices, by bounding each summand by $`|H|`$. For nonperiodicity alone the obstruction applies along infinitely many accepted orders, as in the main proof.

## From local coverage to a patch

Call a vertex regular if it is cubic and every angle there is in exactly one short cycle of the graph. First consider a connected **infinite** graph regular everywhere. Attach a disk along each short cycle. This gives a locally finite surface with the graph as its one-skeleton. There are two distinct faces at each edge and three sectors around each vertex. Even the stronger condition that distinct faces meet in at most one edge or one vertex holds. Every shared vertex lies on a shared edge by subcubic degree. Shared edges must be disjoint by angle uniqueness. If there are at least two, a gap between consecutive shared edges along one face has length one or two, by the length bound. Join its ends by the shorter arc of the other face, of length at most three. No interior vertex of the gap is shared. Thus we get a new simple short cycle, since a length-one gap cannot coincide with an edge of the other face, and the first face had at least two shared edges. One of its two arcs has length at least two, repeating an angle.

The combinatorial curvature of this surface at $x$ is

```math
 1-\frac32+\sum_{P\ni x}\frac1{|P|}\ \ge\ 0 .
```

It is strictly positive exactly at vertices incident with a face shorter than six. By [Hua, Jost and Liu, Theorem 2.6](https://arxiv.org/pdf/1107.2826v3#page=9), only finitely many vertices have nonzero curvature. The hypotheses here use their semiplanar graph definition on page 2, with finite disk faces in a surface, and no negative vertices. Their result records the Gauss–Bonnet and finiteness facts of DeVos–Mohar and Chen–Chen. Orientability is unnecessary.

At distance greater than three from the short nonhexagonal faces the observed type is $F$. Indeed there can be no cycle of length at most five in the ball. The tree through layer two has no extra edges, and any merger on layer three is between distinct first branches and closes a six-cycle. Each pair of branches has exactly one such merger by regularity. Two mergers using the same child of a first branch would repeat the angle there, excluding triple mergers as well. All true degrees are three. This gives exactly $F$. Hence there are centres of radius-$`m`$ patches of $F$ in every such infinite graph.

It follows effectively that there exists $`q\ge m+6`$ such that if a root has a vertex at distance $q+3$ and all vertices through distance $q$ are regular, there is a centre counted by $`v_H`$ within distance $q-m$ of the root. Search for the first such $q$ by enumerating all finite induced rooted subcubic balls through $q+4$. The regularity tests and patch tests fit, including true degrees. If counterexamples persisted, a diagonal subsequence of consistent finite restrictions would give an infinite connected graph regular everywhere, with no radius-$`m`$ patch of $F$ anywhere. The vertices at exact distance $q+3$ ensure infinitude. This contradiction proves termination. In particular small closed exceptional components are allowed.

## Peeling with a bounded error in the histogram

Work separately on a component $H$. If it has at most $`V_{q+3}=3\cdot2^{q+3}-2`$ vertices simply take the component itself. Otherwise every vertex has another at distance $q+3$. Start with **all** short cycles. In each round discard every remaining cycle having at least one edge used just once in the current family. For each discarded cycle delete one such edge in a working copy and write it as the complementary path of at most five edges. Those substitute paths survive the round. Substitute recursively, preserving reversal, through $r=q+1$ rounds. Write $X$ for the union of the vertex sets of cycles left. Then

```math
 |X|\le V_q(u_H+v_H). \qquad (4)
```

Indeed take a vertex on a surviving cycle. If within distance $q$ of a repeated angle it is already charged. Otherwise at that vertex both cycle edges were used at least twice in the previous family. The absence of a repeated angle forces a third edge and the other two angles, so the vertex is regular and all its neighbours belonged to the previous union. Iterate for $q$ more levels to deduce regularity through distance $q$. Apply the preceding paragraph. Each charged centre accounts for at most $`V_q`$ vertices.

We record the exact consequence for the observations. There is a computable $A=A(m)$ such that

```math
 h(H)=x_H+y_H,\qquad y_H\ge0,\qquad
 |y_H|_1\le A(u_H+v_H), \qquad (5)
```

where $`x_H`$ is a sum of histograms of actual subcubic graphs of order at most $A$. Nothing requires $`y_H`$ to be realizable on its own. The argument uses the walk views of [WIDTH, Sections 3–4](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md) and the endpoint colours in [LOCAL, replacement](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md). The new point is to keep whole small components avoiding a controlled set, even if some short walks were never made to cancel.

1. Each old edge becomes a walk of length at most $`D=5^r`$ in the surviving working graph $B$ on the original vertices. Every discarded cycle now freely cancels, since its deleted step was replaced by the other way round. This persists under substitution of reverse walks on reverse steps. Every closed walk of length at most six from a root outside the old distance-six neighbourhood of $X$ therefore projects to a freely cancelling walk. Split it at repeated vertices into simple cycles and backtracks. No cycle left in the family can occur in that walk.

2. Give each vertex a colour different from all **other** vertices at old distance at most six, greedily using at most $`V_6`$ colours. Also mark its old distance to the vertices of type different from $F$, capped at $m+1$ and using that cap for infinity. Number incident edge ends locally both in $H$ and separately in $B$. Store the colours, the mark, the degree in $H$, and for each old incident number the sequence of departure ports in $B$ and the reciprocal old incident number at the destination. This is finite data of bounded size.

3. At each vertex of $B$ take the depth-$`6D`$ tree of all walks, with the stored data at nodes and both departure and arrival port numbers at steps. Orient each edge of $B$ arbitrarily. Give its two ports the same class consisting of the ordered views and port numbers at tail and head, with signs plus and minus respectively. A vertex type consists of its view and its signed port classes. Counts of types balance in every class. Partition the vertices into bounded groups, each balanced, by subtracting minimal nonzero balanced vectors. They are finite by Dickson and computable by enumerating and testing the existence of an uncovered nonzero balanced vector by Presburger decision. All possible types are bounded using $D$ and the finite decoration list. Within each group pair plus to minus in each class, permitting a working multigraph. The views survive by induction on depth, since the new partner has the required old view and port. Let $a$ bound the group size.

4. Execute the stored old edge instructions in this new working multigraph. Each reciprocal instruction traces the path back by the arrival ports, since the old paths were reverses and the views preserve those numbers and instructions. This pairs old incidences. A walk of at most six old steps executed from any vertex now has the same recorded degrees, marks, colours and incidence numbers as its original execution from that vertex, by the view depth. If it closes now, its old endpoint has the same colour as its start and was at distance at most six, so it closed originally. This rules out loops and parallel edges by walks of length one and two, using a different return incidence for a parallel pair. The graph is therefore simple with the prescribed degrees and all edges within groups.

5. Conversely every old return through length six at a root away from $X$ as in step 1 still closes. Its projected walk cancelled by successive immediate reversals, and the same cancellations are forced by the recorded port pairs. From such a root, comparing any two old routes of length at most three by reversing the second now preserves equality of endpoints in both directions. Reversed instructions are deterministic and their port traces agree. This identifies all vertices of the observed balls and their degrees. Every retained edge is a step from a vertex reached in at most two steps, so it too corresponds.

Keep only groups disjoint from the old distance-six neighbourhood of $X$. They contribute $`x_H`$ exactly. Discarded groups contain at most $`a V_6|X|`$ vertices, proving (5) with $A$ enlarged to cover $`aV_6 V_q`$ and the small components. The error records their **old** observations.

If $`u_H=v_H=0`$ all groups are kept. Then all vertices still have no repeated angle, a property of the retained type. The mark of distance to a non-$`F`$ type survives as well. Every positive old mark at most $m$ has an old neighbour with mark one less. This fact persists by the views, and zero marks still mean non-$`F`$. Thus all new vertices remain within distance $m$ of a non-$`F`$ type. This proves effective replacement by enumerating the graphs up to $A$ satisfying the same restrictions.

## Combining the two bounds component by component

Use $s$ for the sum in (3). On components with $`u_H+v_H\le k_H`$ take (5). Put all their $`x_H`$ into the supplied part of the histogram and their $`y_H`$ into the remainder. Add all nonzero histograms up to size $A$ to the initial list $J$ of [Section 6](proof.md#6-an-effective-period-bound-with-arbitrary-defects). On the **other** components apply that section just as written, with $D$ now denoting its bound from (2). The appended entries in the finite tree are still taken only from zero-defect components on this other side. The total defect count on this side is at most $s$. The tree proof is unchanged since the extra initial list is fixed and finite.

At the stopping node the combined decomposition $h=x+y$ has $`x\in\langle J\rangle`$ and

```math
 |y|_1\le P+(2D+A)s+Dn/L_J .
```

So the same coefficient argument gives (3) or the stated addition, with the maximum of $`2B_J(P+2D+A+1)`$ as a permissible constant. The added graph may now include arbitrary small components. This uses the unrestricted accepted spectrum. The componentwise minimum prevents evading both estimates by adjoining a separate, very large, fully covered component.

This still leaves dense repeated angles, or large patches of type $F$ together with many defects. Peeling for a fixed number of rounds has no uniform guarantee of consuming an arbitrarily deep hexagonal patch.
