# Exact labelled counting for the fourth-layer covering vote

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate proof

**Claim.** For each $`n\ge 1`$ compute the following polynomial in deterministic polynomial bit time on $`1^n`$. Sum over all simple undirected graphs on $`[n]`$ of maximum degree three. In each graph $G$ vary the singleton over every vertex, and let $`W(G)`$ be the successes of [LOCAL's ordinary sentence](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences) $`\phi_{8c}`$. It asks for a vertex at distance four adjacent to **every** vertex at distance three.

```math
 P_n(z)=\sum_G z^{|W(G)|},\qquad
 A_n(t)=P_n(1+t)=\sum_G\sum_{S\subseteq W(G)} t^{|S|}. \qquad (1)
```

The second equality follows by selecting a subset of successful vertices. Each selected vertex gets one factor, even with several covering witnesses. The algorithm computes the second polynomial and shifts back. It does not need a rank-four counting premise.

## A region for a selected root

Write $`K_i`$ for the closed ball of radius $i$ at the root $r$, $C$ for the third layer and $X$ for the set of fourth-layer vertices adjacent to every member of $C$. If $C$ is empty there is no fourth layer. A success has $`1\le k=|C|\le 3`$ and $`1\le w=|X|\le 2`$. Indeed every member of $C$ already uses an edge to layer two. Take the following connected region of diameter at most eight in its own induced graph.

```math
 D_r=
 \begin{cases}
 K_3 & k=1,\\[0pt]
 K_3\cup X & k=2,3 .
 \end{cases} \qquad (2)
```

Write $`\delta(D)`$ for the number of edges leaving a vertex set $D$, and call their inner ends terminals. For one source all exits come from that source, and there are at most two. For two or three sources all exits come from $`C\cup X`$. Each member of $C$ has at most $`2-w`$ incidences left and each member of $X$ at most $`3-k`$. Consequently

```math
 \delta(D_r)\le k(2-w)+w(3-k)
 = \begin{cases}
 3 & w=1,\\[0pt]
 2(3-k) & w=2 .
 \end{cases} \qquad (3)
```

An edge within either layer only consumes available incidences. The three-exit case has the following additional property.

**Terminal property.** The three terminals are distinct and remain mutually connected upon deletion of any one internal edge.

In fact there is one witness $x$. For $`k=2`$ the terminals are both sources and $x$. For $`k=3`$ they are the three sources. For two different sources the path through $x$ and a path with interior in $`K_2`$ are edge-disjoint. Each edge from $x$ to a source lies on such a cycle. This proves the property including the case where a terminal is $x$ itself.

### Why two exits do not suffice for this construction

Use any simple three-edge-connected cubic base, for example two equal cycles of length at least three with corresponding vertices joined. For the example, splitting either cycle costs two edges and a third is necessary from the other cycle or the matching. Separating intact cycles costs the whole matching.

Replace each base vertex by a root with $k$ disjoint arms of length three and a vertex $x$ joined to their tips, for fixed $`k=2`$ or 3. Assign the three base incidences bijectively to the three terminals above and connect paired terminals along each base edge. Each indicated root has exactly those tips in layer three and only $x$ covers them, by simplicity of the base. Its region has three exits. The vertices $x$ are the branch vertices of a subdivision of the base, using the external edges and the appropriate spokes, including the direct exit from $x$ for $`k=2`$. Separating any two such vertices requires at least three edges, by the edge-disjoint images of the edges of a base cut. Thus any region containing the witness and having at most two exits contains **all** these branch vertices. There is no uniform diameter or order bound for such enlargements. Merging the adjacent regions throughout this family would also absorb the unrestricted base. This tests a particular reduction, without imposing any lower bound on algorithms.

## Merge overlaps, leave adjacencies

For each term of (1) partition the selected regions by the connected components of their **intersection** graph. Call the unions pieces. Regions joined only by an edge do not thereby overlap. All uncovered vertices are separate singleton parts. A piece includes all edges induced on it, even those outside the selected regions.

**Overlap lemma.** Let $A,B$ be connected sets with cuts at most three, each satisfying the terminal property whenever its cut is three. If they overlap and neither contains the other, then $`\delta(A\cup B)\le 2`$.

Write $`I=A\cap B`$, let $i$ count edges from $I$ to $`A\setminus B`$ and $j$ those from $I$ to $`B\setminus A`$. Both counts are positive by connectivity. Let $`a,b`$ count edges from the respective differences to the exterior of the union, and put $`d=\delta(A\cup B)`$. Direct edge counting gives

```math
 d+i\le\delta(B)+a,\qquad
 d+j\le\delta(A)+b,\qquad
 d+i+j\le\delta(A)+\delta(B). \qquad (4)
```

For the last inequality edges from the intersection to the exterior are counted twice on the right, and edges between the differences can only increase the right side. Suppose $`d\ge3`$. The first two inequalities force $`a,b\ge1`$. If $`\delta(A)=3`$, a terminal of $A$ lies in $I$ by $`j\ge1`$ and another lies in $`A\setminus B`$ by $`a\ge1`$. The terminal property forces $`i\ge2`$. Thus $`\delta(A)-i\le1`$ in all cases. Similarly $`\delta(B)-j\le1`$. The last inequality contradicts $`d\ge3`$.

Therefore each piece either equals one selected region, or is covered by connected sets of cut at most two and diameter at most sixteen. To see this, keep the distinct inclusion-maximal selected regions for the proof only. Their intersection graph is still connected, since each region can be enlarged to a maximal one. If there are at least two maxima, each has a neighbour. The unions of neighbouring pairs cover the piece and have the stated bounds. This argument uses no enumeration of the enlargement choices.

Any connected union of connected sets with cuts at most two still has cut at most two. For proper overlaps use (4), for containment take the larger set, and for disjoint sets touching by an edge subtract at least two from the sum of the cuts. Add sets in connected order. In particular every piece has cut at most three, and a piece with three exits is exactly one region as a vertex set and has three distinct terminals.

## Bounding and checking the inner graphs

Take breadth-first layers **inside** an induced piece from any one of its vertices. Write $`V(s)=3\cdot 2^s-2`$, the subcubic bound on a closed ball. Every layer has size at most $`2V(16)`$. For a single region this follows from its diameter. In the other case use the cover by sets of diameter at most sixteen and cut at most two. For layer $`i\ge17`$ take all these sets meeting the ball of radius $`i-17`$. Their union contains that ball, is connected, and lies inside the ball of radius $`i-1`$. At most two edges leave it. Any shortest path to layer $i$ leaves by one of these edges and has at most sixteen steps left. For earlier layers use the ball bound directly. This argument allows extra induced edges.

Give the $`q\le3`$ actual edges leaving a part distinct local numbers $`1,\ldots,q`$. An inner graph has a specified vertex for each numbered end, with repetitions allowed. A finite type stores the following information.

1. Specify piece or bare singleton. Partition the numbers by the part at the other end. Each class is one quotient port, named by its least number.
2. Record equality of the inner vertices carrying the numbers, across the entire list. Record equality of the remote ends within each port. Ends across different ports must be different. The latter data describe **vertices** even when two edges go to the same part.
3. Check simplicity internally and degree at most three including the numbered incidences. Check that no two numbers in a port have both ends equal. A bare vertex has no selection and every inner end there is that vertex.

For each piece choose the selected vertices as bits, with at least one selected. Attach a formal exterior point per distinct remote vertex by its indicated edges. At a selected root require the entire $`K_3`$ to be internal. An edge leaving at a distance less than three causes rejection. Once this condition holds all neighbours of $C$ are known, with equality. The fourth-layer candidates are precisely neighbours of $C$ outside $`K_3`$, so the vote, the **whole** set $X$ and (2) can be computed. Require success and the whole region inside. In particular a second cover outside the proposed part is detected when $`k\ge2`$. No edges among the formal exterior points need be specified.

Require every vertex to lie in a selected region. Mark an inner edge exactly when both its ends occur together in some selected region. Require connectivity using just marked edges. Each region induces a connected graph, so with coverage this connectivity is equivalent to consisting of **one** overlap component. This last test prevents joining separate adjacent components. All tests except connectivity have bounded internal radius. For an edge or vertex membership check, try centres at distance at most four and inspect their radius-four walks including the local exit numbers. The finite remote equality table is available throughout. In particular arbitrary completions across the cuts compatible with this table do not affect validity.

### A direct inner count

Let $`N_a(s,j)`$ count the admissible graphs with type $a$ on $`[s]`$ with $j$ selected vertices, including all assignments of the numbered ends. Use a separate entry at $`s=1,j=0`$ for each admissible bare type. For a piece use the [distance-layer method](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/plain.md#counting-pieces) with the bound above.

* Start at label one. Append nonempty layers of bounded size with internal edges and edges to the previous layer, requiring a predecessor for each new vertex. These are exactly the distance layers. After $l$ vertices, multiply for a layer of size $h$ by $`\binom{s-l}{h}`$, placing the chosen labels in increasing order. No predecessor edge is distinguished.
* Guess the edge marks and vertex data. Verify every local rule in a fixed window with empty layers at the ends. A radius $R$ sees only $`2R+1`$ consecutive layers, with an extra layer on each side sufficient for degrees. A finite mask checks occurrences of numbered ends. The equality table on inner ends can be enforced by requiring the numbers at any one vertex to be a whole equality class or empty.
* For connectivity keep the partition of the newest layer by paths of marked edges through the prefix. Join by the new marked edges and forget the old layer. Reject if a class vanishes during a nonempty extension. At the end require one class. Every path to later layers must cross the newest layer, so this is exact. This partition is determined by the current prefix. Likewise the edge marks are forced for every accepted graph.
* Keep size and selection counts. The alphabet, layer bound, partition size and window are fixed. All remaining counters are bounded by $n$, so there are polynomially many states and transitions. Label choices never affect later checks. The computation counts each admissible labelled object once.

## Counting the unrestricted quotient

Contract each part to a vertex and combine parallel edges into one quotient edge carrying a bijection between its two ports' number sets. The quotient is simple subcubic. For a pair of ports count the bijections preserving the prescribed equalities on **both** sides. Require the inner equality at either end restricted to this port to give exactly the remote equality at the other end. Each bijection now specifies its actual edges. There is no loop at a quotient vertex and at most one port pair between two vertices. Two adjacent pieces are allowed.

For $m$ quotient labels and prescribed finite type populations $`\mathbf b=(b_a)`$ summing to $m$, first assign the types by their multinomial. Let $`M(\mathbf b)`$ count the compatible simple port matchings with bijections for one assignment. Use a state counting vertices by type and subset of unused ports. Remove a particular vertex of any present class. Mate its remaining ports in fixed order to distinct other vertices, choosing compatible unused ports. For each ordered list of target classes and port names multiply by the product of the numbers of bijections, and by a falling factorial $`(c)_h`$ for each class with $c$ available targets after source removal and $h$ uses. Update the unused masks. An empty port list gives one removal choice. The empty state has value one. All edges placed so far have a removed endpoint. Thus distinct targets enforce exactly simplicity at this step. Relabelling inside classes preserves all continuations. There is no factor for choosing a source. This is a fixed-dimensional recurrence with at most three targets per step.

Put $`q_a`$ for the number of exits of the type, and use the ordinary size variable $u$. The result for positive size is

```math
 \begin{aligned}
 F_a(u,t)&=\sum_{s=1}^n\sum_{j=0}^s
       \frac{N_a(s,j)}{s!\,q_a!}u^s t^j,\\[0pt]
 A_n(t)&=n![u^n]\sum_{m=1}^n\frac1{m!}
       \sum_{\sum_a b_a=m}
       \binom{m}{(b_a)_a} M(\mathbf b)\prod_a F_a(u,t)^{b_a}.
 \end{aligned}\qquad (5)
```

Here the multinomial is $`m!/\prod_a b_a!`$. To check (5), for fixed part sizes distribute the original labels by $`n!/\prod s!`$, transporting each inner graph by increasing order. An accepted expansion gives a simple labelled graph with every selected root successful. All regions are recovered exactly, hence the parts are precisely the overlap components and remaining singletons. Conversely for a fixed pair $`(G,S)`$ there are $m!$ quotient namings and independently $`q_a!`$ numberings of the actual cut edges at each part, **including both sides** of every interface. These determine all ports, equality data, assignments of ends, and bijections. There is no independent ordering of ports or edges of a bundle. This also handles repeated ends, repeated types and automorphisms. Dividing by the stated factors gives weight one per selected subset before the shift.

## Bit cost and balance

All degrees and counters can be truncated at size $n$ in fixed dimension. Counts of partial layered histories, labelled graphs, possible numberings and residual matchings are at most $`(n+2)^{O(n)}`$ each, using bounded local choices and lists of $`O(n)`$ labels. At size through $n$ the size factorials multiply to a divisor of $n!$, and the exit factorials divide $`6^n`$ in product. The extra quotient denominator divides $n!$. A common denominator $`(n!)^2 6^n`$ suffices when truncating after each product. Together with polynomially many table operations these give polynomial bit cost, including intermediate sums. Shifting $`t=z-1`$ increases the bound on absolute mass by at most $`2^n`$. For even $`n\gt0`$ the plain middle is

```math
 [z^{n/2}]P_n(z)=\sum_{j=n/2}^n(-1)^{j-n/2}
                 \binom{j}{n/2}[t^j]A_n(t).
```

Test positivity for existence. At order zero the enumeration has the single empty graph with zero wins, so $`P_0=A_0=1`$. Reject zero and every odd input for the sprint decision. The count includes disconnected hosts, arbitrary isolates and high-width graphs. No eight-step histogram or general rank-five decision is required.
