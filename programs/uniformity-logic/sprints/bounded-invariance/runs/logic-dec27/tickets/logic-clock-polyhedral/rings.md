# One square on each side of a sphere

CLOCK · [readable three-terminal graph](pole.md) · [previous planar rule](../logic-clock-planar/euler.md) · candidate

For any finite nondeterministic blank machine $M$ there is an effective two-variable sentence $`\theta_M`$ using equality, undirected adjacency and a unary singleton $F$. Among cubic polyhedral graphs the positive sizes admitting exactly half true choices of $F$ are precisely

```math
 \{184d(t+1)^2:t\in A_M\},
```

where $`A_M`$ is the set of exact accepting transition counts and $d$ is fixed before the query. This construction uses two matching square boundaries, without having to read an embedding. All checks below are performed from one first point at a time on the **same** graph.

## From the 23 positions to a directed ring

Take a finite alphabet of $q$ letters including a sheet bit, a sign and the machine fields described below. Choose $`d\ge3`$ with $`L=4d\ge q+4`$. A site will be a directed ring of $L$ disjoint copies of [the 23-vertex graph](pole.md). Call such copies poles. Use the three distinguished terminals at template positions $10,1,21$ as ports numbered $0,1,2$.

Each position of a ring sends port zero to port one or two of the next pole. At the **receiving** pole, read a bit zero if arrival is at one and a bit one if arrival is at two. The other of ports one and two is spare. Require the circular bit word to be a rotation of

```math
 110\,0^j\,1\,0^{L-4-j},\qquad 0\le j\lt q .
```

The last run has at least one zero. There is exactly one adjacent pair of ones, and its beginning identifies position zero. The remaining isolated one identifies $j$. Number forward from zero. No supplied orientation is needed.

From any read pole follow port zero for $L$ steps, requiring a full entry read at each step, arrivals at nonzero ports, return to the initial pole at precisely step $L$ and disjoint positions of all the $L$ poles before that return. Equality of poles means equality of their named vertices in the same template roles. Check the code and alignment. Call this a ring read. No spare edge is needed in this definition.

**Uniqueness before saturation.** One successful vote already exhibits $L$ disjoint poles, so the [equal-shore lemma](pole.md#why-readings-cannot-overlap-ambiguously) applies to all full pole reads. From a read pole its port zero has just one outside neighbor. If that neighbor admits another pole reading, the copy and entry identity are unique. Hence any rings meeting at a vertex have the same pole there and the same directed circuit. Its alignment is unique. This handles potential spurious spare connections and competing ways to group vertices, without assuming that the whole graph is an encoding.

## Four intervals and two kinds of neighbor

Partition the ring into four consecutive intervals of $d$ positions indexed by $E,N,W,S$ in that order. Within each interval use indices $`0\le i\lt d`$. For each interval follow **all** spare edges, reading a full destination ring through each entry, and compare the results. Require a single destination site different from the source, the entry at its spare port, and one of the following two patterns throughout the interval.

| Sheet of destination | Destination of position $(D,i)$ | Interpretation |
|---|---|---|
| Same | $`(\bar D,d-1-i)`$ where $`\bar D`$ is the opposite direction | A genuine step $D$ |
| Different | $(D,i)$ | Missing step $D$ and a join across the boundary |

At a site all missing directions must lead across to the **same** partner site. A boundary site means one with at least one missing direction. At each such site $x$ require the following.

* Its partner $b(x)$ has exactly the same missing directions and $b(b(x))=x$.
* If a genuine step $D$ goes from $x$ to another boundary site $y$, require the genuine step $D$ from $b(x)$ to end at $b(y)$.

All these tests have bounded depth. A bare ring read ignores spares. An interval test calls only bare ring reads. Reading the four interval results supplies the partial steps, partner and boundary flags. Use finitely many such lookups along the required walks, with no recursive call to a voting test. Compare destinations by their aligned position-zero pole. Both ends of every join are checked once all sites satisfy the rule. Thus same-sheet moves have the indicated partial inverses. Every edge between rings is accounted for, including corners with two or four missing directions.

## Exactly half forces global coverage

Start at $F$ by trying the twelve possibilities of [the pole certificate](pole.md#reading-from-the-singleton). Require a ring read containing that pole. In an even position allow all twelve listed starts. In an odd position allow the first eleven. In either case require the interval, boundary, square and history rules at this site. These tests can be made from any eligible point since the circuit names every pole of the site. All sets, including possible readings after a guessed entry, are finite formula constructions from $F$. A guess here means a disjunction over fixed template cases.

In a graph with any true starts, count all distinct rings admitting a ring read, even those whose further tests fail. Let $p$ be the total number of even positions in them, also the number of odd positions. By disjointness, with $n$ vertices and $a$ true starts,

```math
 2a\le 2(12p+11p)=46p\le n .
```

In particular a sign, sheet or history inconsistency cannot gain compensating votes via a different reading. Equality forces coverage by rings and success at every eligible position. Each site has at least one such position. Therefore all required tests now hold simultaneously at every site. Conversely, on a realization satisfying the rules all eligible starts succeed by the pole lemma, so equality holds. [Balance.lean](Balance.lean) checks the arithmetic.

## Recovering the two squares

Work in the graph of sites, retaining only genuine steps. It is planar. Contract the connected rings in a planar drawing of the covered graph, delete all cross-sheet edges and keep one copy of each remaining edge. On each component apply the local rule of [the earlier planar clock](../logic-clock-planar/euler.md) at `281dbaf0d35b63a0b35bc3067aa9bd47467dbbdc`. In detail, require distinct defined directions to give different neighbors and no endpoint of a two-step walk to equal a one-step neighbor. Require perpendicular availability to agree across each step and both orders of every defined perpendicular pair to commute. Stays at missing steps then give commuting perpendicular maps.

Use signs with horizontal transitions $(-,-),(-,0),(0,+),(+,+)$, forbidding positive on the left and negative on the right. Apply the same condition to the negated sign vertically, from bottom to top. Each path has one zero, each cycle none. A component without a zero would have no path on either axis and hence be simple four-regular and triangle-free. Its $v$ vertices would give $2v$ edges and $v+2$ faces, all of length at least four. This contradicts the total face length $4v$. The argument uses the planar **logical** graph after contraction and the distinctness test after deleting duplicate edges.

A zero lies on paths on both axes. Following both backward with commutation gives a common corner. The rectangle swept out from that corner is injective by resetting one index at a time with reverse steps. It is closed under all four moves and hence exhaustive in this component. Counting zeros by rows and columns shows that the rectangle is square. See [the coordinate proof](../logic-clock-connected/squares.md#why-a-connected-system-cannot-contain-two-squares) and [checked cardinality argument](../logic-clock-planar/Euler.lean).

Every square has nonempty connected boundary under genuine edges between boundary sites, including the one-site square. By the second partner test, the entire boundary of any square maps into the boundary of one other square. Applying this fact at the partner and using the involution shows the two boundaries correspond bijectively. Their sizes are one for side one and $4(s-1)$ for side $`s\ge2`$. Thus the two sides agree. No third square attaches to either, since every external edge of this pair would have to be a genuine step or an already accounted boundary join. Connectivity of the physical graph makes this pair exhaustive. This rules out assembling the requested size from multiple computations via a partially switched boundary.

## Machine payload and cost

On each square apply the [blank history checks](../logic-clock-connected/squares.md#machine-and-exact-cost) at `f7531c6fe49f247d65cfa2838e578a4c18265f39`. Columns index tape locations and rows index time. Require the bottom row blank with one head per tape at column zero. One indexed instruction, constant on a nonlast row, performs all reads, writes, state update and moves of at most one simultaneously. At every column check the read at a head, the new symbol or unchanged symbol, legal moves and the next head bits from precisely the supporting neighbors or current position. No bit arrives across a missing step. A one-sided tape cannot leave the left end. For two-sided tapes use the two tracks for absolute positions with a common origin and check side changes through zero. Require a legal accepting stop in the last row with no extra tick, permitting an initial stop. A forced halt has no continuation.

By induction each side $s$ gives a real accepting computation of $s-1$ transitions. The histories on the two squares may differ. Equal side alone suffices. Conversely the same accepting run can be used on both sides since heads start at zero and reach distance at most $t$ in $t$ transitions. Use sign of column minus row. At $t=0$ each sheet consists of one site with both first and last row checks.

For a side $s$ there are $`2s^2`$ sites of $4d$ poles of $23$ vertices, hence $`184ds^2`$ vertices. Only the [realization and connectivity proof](#realizing-the-core) is needed to complete the converse. The alphabet, pole tests, finite walks, disjunctions and full syntax are fixed effectively from $M$. The size starts at $184d$ and increases by $184d(2t+3)$. Two rows of $t+1$ unary marks, sweeping and rewinding the second for each mark on the first, write $184d$ symbols per pair. The time including writing is $`O_M((t+1)^2)`$.

## Realizing the core

Draw two copies of the grid of side $s$ in two disks with their perimeters facing one another on a sphere. Give each site four ordered sectors for $E,N,W,S$. Use opposite handedness in the two disks. Extend each missing unit step to the disk boundary. These extensions can be taken straight toward the corresponding sides of a slightly larger square, also at corners. The cyclic lists around the two outer boundaries correspond under reflection. Join the corresponding extensions across the intervening annulus, with no crossing. At $s=1$ four parallel connections join the two sites.

Thicken each genuine edge and each of these boundary joins into a strip with $d$ strands. Replace each site by a small circle with $L$ vertices in sector order and join consecutive vertices cyclically. A strand ends at the corresponding vertex of that circle. Within either disk the two ends of a strip require reverse index order. Across the two oppositely oriented disks they require equal indices in the respective local orders. These are exactly the two interval patterns. Each circle vertex now has two cycle neighbors and one external neighbor. The core is simple even where there are parallel strips between sites, because the strands have distinct endpoints and there are no strips to the same site.

The graph of sites before thickening stays connected after deleting any one site. For $`s\ge2`$ a square grid minus a vertex is connected. Indeed pick one intact row. Every vertex off the damaged column can reach that row, and every survivor on the damaged column can first step to a neighboring column. The squares remain joined through another boundary site. For $s=1$ one site remains.

Delete up to two **core** vertices. If each circle loses at most one, its remnant is connected and every strip retains a strand since $`d\ge3`$. If two vertices on one circle are lost, the intact circles are connected by the preceding site argument. Every surviving point of the damaged circle still has its external neighbor on one of them. This proves the required connectivity even when the two deletions split the circle.

Finally substitute the rigid pole for every core vertex, assigning port zero to the successor, the bit-selected port to the predecessor and the remaining port to the strand. The [substitution argument](pole.md#the-23-positions) allows every such choice with the existing cyclic order. This completes the realization at the stated cost.
