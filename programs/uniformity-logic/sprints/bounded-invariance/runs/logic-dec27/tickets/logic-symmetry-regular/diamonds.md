# A cubic encoding with an exact half of available starts

Take a nonempty finite set of cells, a label from an alphabet of size $`q\ge1`$ at each cell, and two permutations $`h,v`$. A **local rule** is a Boolean combination of label tests and equalities between endpoints of fixed finite walks from a cell in $`h,v,h^{-1},v^{-1}`$. The rule must hold at every cell. Walk lengths and the alphabet are fixed when the rule is given.

**Translation.** There is an effective ordinary two-variable sentence using just equality, adjacency and the unary singleton $F$ for the actual start. Put

```math
 k=q+9,\qquad C=64k+128 .
```

On every labelled simple undirected **cubic** graph of positive size $n$, the number $b$ of true starts satisfies $`2b\le n`$. There is such a graph with $`2b=n`$ exactly when the rule has a model on $m$ cells with $`n=Cm`$.

The [earlier bounded-degree construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) uses a leaf to mark a port and paths with many degree-two vertices to supply the votes. Here the choices of directions, labels and voting positions are all readable when **every** degree is three.

## Building the graph

Use a diamond, the complete graph on four vertices with one edge deleted. Call its nonadjacent vertices tips and the other two the middle pair. Link diamonds in a chain by single edges between successive tips. Enter a diamond at one tip and exit through the other. From a point joined to its entrance the distances to the entrance, middle pair and exit are $`1,2,3`$. A cap has a new vertex $z$ joined to both tips of one diamond. Its sole external edge joins $z$ to the point being capped. Thus the cap adds five vertices.

An arm runs from a hub through $k$ diamonds. After exactly $s$ diamonds, insert a vertex $M$ between the exit and the next entrance, and join a cap to $M$. Call $s$ the arm code. Each arm adds $`4k+6`$ vertices, and its far tip is at distance $`L=3k+1`$ along it. Every code lies in $`1,\ldots,k-2`$.

For label $`j\in\{0,\ldots,q-1\}`$ use the following three hubs in one cell.

| Hub | Branches |
|---|---|
| $R$ | uncoded voting tail, $1$ toward $X$, $`8+j`$ toward $Y$ |
| $X$ | $2$ toward $R$, $3$ outgoing and $4$ incoming for $h$ |
| $Y$ | $5$ toward $R$, $6$ outgoing and $7$ incoming for $v$ |

Join the far tips of $`(1,2)`$ and $`(8+j,5)`$ inside the cell. Join tip $3$ at a cell to tip $4$ at its $h$-image, and $6$ to $7$ at its $v$-image. A connection has length $`2L+1`$ from hub to hub, including when both are the same hub. The arms always have distinct vertices. Thus permutation fixed points and repeated destinations cause no loops or duplicate edges.

From $R$ run a tail of $`T=8k+18`$ consecutive diamonds without markers, with a cap at the far exit. Reserve the first two diamonds for navigation. Only the remaining diamonds supply voting positions, **all four vertices** in each. Every vertex now has degree three. The two counts per cell are

```math
 \begin{aligned}
 3+8(4k+6)+4T+5 &=64k+128=C,\\[0pt]
 4(T-2)&=32k+64=C/2 .
 \end{aligned}
```

The vertex labelling is arbitrary and gives the sentence no predicates.

## Two-variable operations

All named points and sets are **unary formulas** built from the start singleton and previously defined formulas. Test a named point by existence and $`\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. Use Boolean combinations, set equality, disjointness and neighbors $`N(U)(y)=\exists x\,(U(x)\land E(x,y))`$. Test that every point of a set has exactly the prescribed neighborhood by quantifying over $`x,y`$ and equating adjacency to the membership conditions on the pair. For a clique use adjacency of all distinct members. Unary occurrences can bind the other variable internally. All loops below have finite limits fixed before seeing the bound. Branches on sets of labels or outcomes can be expanded into finite disjunctions with the branch tests included. These instructions give ordinary two-variable formulas with no counting quantifiers. In particular the middle pair of a diamond will stay a **set**.

From a named point form distance layers $`D_i`$ by repeatedly adjoining neighbors to the current ball and taking differences. Say a point in layer $i$ is plain if it has no neighbor in that layer, terminal if it has none in layer $`i+1`$. Both properties are unary. For a terminal at depth $i$ test reachability through a given first neighbor by propagating the terminal set back, taking neighbors and intersecting each preceding layer until layer one. This uses only paths of strictly increasing distance in the forward direction.

## Finding the hub from a voting position

From $F$ write $`P_i`$ for the plain points of $`D_i`$. Find the first $d$ from $7$ through $3T$ at which the following set is nonempty, requiring it to be a singleton. Use that singleton as $R$.

```math
 P_d\ \cap\ N(P_{d-1})\ \cap
 N\big(P_{d+1}\cap N(D_{d+2}\cap N(D_{d+3}))\big).
```

This detects three consecutive plain points with two further steps available. The start will also have to lie at a voting position of the exact cell read from $R$.

To prove recovery, suppose the start really is a voting vertex in the construction. Let $w$ be its distance to $R$, so $`7\le w\le3T`$. Until reaching $R$ or the terminal cap, increasing-distance paths go along the two directions of the tail. A shortest path from inside the starting diamond can leave on either side. After the first diamond, distances to subsequent units in either direction are measured from their respective entrance. Their middle pairs have an edge in their own layer, whereas the tips are plain. This remains true starting at either middle vertex of the initial diamond. Any exceptional layers inside that diamond have depth at most two.

In the direction of $R$, for $`3\le i\lt w`$, a point in layer $i$ is in a middle pair precisely when $`w-i`$ is $2$ modulo $3$. The point $R$ itself is plain. Thus no three consecutive plain points centered at $`7\le d\lt w`$ are possible on that side. At $`d=w`$, the last tip before $R$, then $R$, then an entrance tip on either coded arm are plain. The next two steps exist through the first diamond on that arm.

On the other side let $e$ be the distance to the root of the cap. The same congruence applies with $e$ in place of $w$ up to that root. The root is plain, followed by two nonadjacent tips and then an adjacent terminal pair. The three plain points centered at the root can imitate the approach to a hub, but the side ends at $`e+2`$. No candidate with $`d\ge e`$ can have the required continuation there. As the tail has no other exits, these arguments exhaust the possibilities up to the first candidate, giving $R$ uniquely.

## Reading a cell and crossing a join

**Directions at a hub.** For each neighbor compute its set of reachable terminal depths through $3k$. Require exactly one neighbor in each branch class from the table and no others. Code $s$ means just the singleton depth $`3s+4`$. The tail has no terminal in range. Indeed the marker $M$ is at depth $`3s+1`$, its cap root one farther and the terminal middle pair two steps beyond that. All other positions in range have continuations to a farther layer. Neither the other half of a connection nor its join interferes, since even the near tip is at depth $`3k+1`$ and the outward arms have disjoint interiors. The tail goes beyond the tested radius.

**Ordinary step.** Given the predecessor $p$ and next entrance $a$, take $`B=N(a)\setminus\{p\}`$, requiring a nonempty clique. Require $`N(B)\setminus(B\cup\{a\})`$ to be a singleton $b$. Require for each $`u\in B`$ the exact neighborhood $`(B\setminus\{u\})\cup\{a,b\}`$ and require $`N(b)`$ to be $B$ and one further point. Here and below a point in a set operation denotes its singleton. Require the entrance adjacent to the predecessor. Cubicity forces $B$ to consist of two points. This finds the exit $b$ and next step without naming either middle individually.

**Cap check.** From predecessor $p$ and adjacent cap root $z$ set $`A=N(z)\setminus\{p\}`$ and $`B=N(A)\setminus\{z\}`$. Require disjoint nonempty sets. Require $`N(a)=B\cup\{z\}`$ for each $`a\in A`$, and $`N(b)=A\cup(B\setminus\{b\})`$ for each $`b\in B`$. Together with distinctness from $`p,z`$, cubicity gives exactly two points in each set. All their edges are fixed.

**Marker step.** When a marker is present after a diamond with exit $p$, the next vertex $M$ has two forward neighbors $`U=N(M)\setminus\{p\}`$ which are **not adjacent**. Form $`W=N(U)\setminus\{M\}`$ and take the points in $W$ with neighbors in $W$. Exactly one member of $U$ has a neighbor in that last set. Use it as the next diamond entrance, and the other as the cap root with predecessor $M$. Require both singletons and the cap check. This works because the forward diamond presents its adjacent middle pair to $W$ and the cap presents its nonadjacent tips. When the next vertex is an ordinary entrance instead of a marker, its forward pair is adjacent. The distinction therefore works from either direction.

Read $k$ diamonds per arm and exactly one marker at its prescribed offset. At an unknown offset use the forward-pair test at the gaps to locate the marker, translating $s$ to $`k-s`$ when walking in reverse. Thus the walk from a hub along an internal connection determines the opposite hub even when the opposite arm encodes a label yet to be read.

**Weak cell.** From a supplied $R$ read the label from its branches and walk to $`X,Y`$. Read all three hubs and name their eight arms, all markers and caps, and the tail with its cap. Within the cell require pairwise disjointness of all its positions, using disjoint nonempty sets for the unnamed pairs. Require the exact neighborhoods just given and check both internal joins in both directions. Each external far tip must have just one neighbor beyond its middle pair. That neighbor may be a tip of the same cell. Require no further edges at any position. These are exact tests on the whole cell, including the reserved tail diamonds and the last cap.

**Checked cell.** Require a weak cell. At each external tip go to the matched end, read the reverse arm up to its hub, require the reverse code, and follow its inward branch to a root. Require a weak cell there. Match the recovered hub and the two ends of the join in reverse order. Thus the directed pairs are $`(3,4),(4,3),(6,7),(7,6)`$.

**Sentence.** Recover $R$ as above. Require $F$ to be in one of the voting diamonds of that weak cell. Require the checked test at $R$ and every cell reached by the rule's walks and all their prefixes, and at the four immediate neighbors. Evaluate the rule at $R$ by comparing the recovered root singletons and labels. The tests do not call the sentence at another vertex. No information about other starts is available inside the sentence.

## Counting on an arbitrary cubic input

The previous recovery argument was for intended models. For soundness consider **all** roots passing the checked test when supplied directly. We prove that their cells are identical or disjoint, before making any assumption on the count. The following geometric facts are for this proof and need no unpointed formulas.

Call a vertex a hub if it is in no triangle, each neighbor is in a triangle, and no two neighbors have a second common neighbor besides that vertex. In a weak cell exactly $`R,X,Y`$ have these properties. Each of them leads to three separate diamonds with disjoint middle pairs. All diamond vertices are on triangles. A marker has a neighbor, its cap root, outside triangles. A cap root has two neighbors with a common middle neighbor. These statements follow from the specified neighborhoods even when a tip's external edge is yet to be matched.

Here is a way to check this distance argument that permits repeated vertices along a route. For a checked arm and its matched opposite half, associate each occurrence of a chain point to $`(l,r)=(i,2L+1-i)`$, measured from the two ends. Use the same index $i$ for both members of a middle pair. To label a point inside a marker cap add its distance from the marker to both coordinates of the marker. On the tail use $`(l,l+1)`$ where $l$ is the length on the tail to $R$, including any final cap offset. The second coordinate there is only an upper limit on the short paths to consider. Include the endpoints. The resulting relation has three properties.

1. A zero first coordinate gives the designated hub. With both coordinates positive the point is outside the hub class.
2. At an occurrence with both coordinates positive, **every** actual edge out has a continuation in the relation decreasing each coordinate by at most one. Within a diamond the two middle vertices have the same coordinates. The tips lie one step away. Joins advance by one, side attachments increase both coordinates, and steps within an attachment change both by at most one. These exhaust the incident edges, including beyond the external tip because the matched half passed the weak test.
3. From an occurrence in the checked cell, the first length $l$ is attained by a walk to its own hub and $`l\lt r`$. On the arms this uses $`i\le L`$ and the odd connection length. A hub is its own closest hub.

Lift any path of length at most $l$ to a hub, starting with this occurrence. Until its last step the two coordinates stay positive, so the lift continues even if another occurrence of some vertex has different coordinates. At the end the second coordinate is still positive. The first must be zero. This proves uniqueness of the closest hub even on a connection returning to the same hub. [Geometry.lean](Geometry.lean) formalizes the path and uniqueness arguments from these local properties. [Recovery.lean](Recovery.lean) checks the depth arithmetic under the layer patterns above and the size calculation.

If two checked cells share a vertex, they share its closest hub. At a common hub the terminal-depth classes fix its role and branches. At $X$ and $Y$ the uniquely specified inward branch and deterministic marker steps recover $R$. Then every named position and set is fixed by the tests. This proves disjointness of distinct cells without presupposing any global layout.

For $m$ checked cells all true starts lie in their designated halves. Therefore

```math
 2b\le Cm\le n .
```

Equality $`2b=n\gt0`$ forces coverage of the whole graph and every available position voting. This is the setting of the [cell coverage lemma](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/Cells.lean), indexing either half by $`C/2`$ positions. In particular each checked cell has a true start which must have recovered that very cell. Its rule holds, all immediate neighbors are checked, and the matched opposite tips give inverse permutations. The cells form the required model.

Conversely the intended graph of any such model passes at every designated voting position by recovery and the finite tests. Its cells already cover the graph. By disjointness there are no further checked cells, and no marker, cap, hub, port arm or reserved tail position can vote. Thus the exact count is attained. This proves the translation on arbitrary finite simple cubic graphs, allowing disconnected components.

[Decoder](cubic.py) · [Changes preserving cubic degree](mutations.py) · [History examples](histories_cubic.py) · [Application](result.md).
