# Reducing the exceptional contacts to three disjoint paths

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · ordinary rank four · candidate hand proof

**Reduction.** In a finite simple subcubic graph preserve every return through length five. Beyond these, the exceptional contacts from the [earlier splitting test](https://github.com/amcnamara/research-complexity/blob/2086085ed6e667a05002b1e92a001d5284cb2837/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/splits.md) can all be protected if we can also identify the three routes in each system of three internally disjoint paths of length three with common endpoints. Here this latter problem is posed on a **new simple subcubic graph** obtained by bounded contractions. The contractions are a proof device. The final replacement will restore all original vertices.

## What must cancel

Fix any mark $r$ and use $A,B,C$ for the exact layers one, two and three. In the induced two-ball $K$ each point of $B$ has one or more parents in $A$. Write $`A^+`$ for the members of $A$ of degree at least two. The points of $B$ with a neighbour outside $A$ split into $U$, adjacent to all of $`A^+`$, and $P$, missing at least one. A lateral edge counts toward the neighbour test. For each $`x\in C`$ take

```math
 S=N(x)\cap B,\qquad k=|S|,\qquad d=\deg x,\qquad p=|P|.
```

Join points of $S$ at distance at most three **in** $K$. If the result is disconnected, no member can be in $U$, since a point of $U$ shares a parent with every member. Points in distinct parts have disjoint sets of parents. We protect the following disconnected contacts.

| Condition | Protection |
|---|---|
| $`k=d=2`$ | Saturated pair |
| $`k=p=2,\ d=3`$ | Covering pair with an edge to spare |
| $`k=d=3`$ | Saturated triple |

These are exactly the possible exceptional sizes. Including duplicates is harmless. We will explain later how to demand fewer witnesses. For each $`b\in S`$ choose any one parent $`a_b`$ and the path $`r,a_b,b,x`$. Require that these paths have the same reduced image. All marks and all these requirements are processed on **one graph**.

Map vertices to vertices and edges to walks with reversed edges mapped to reversed walks. Reduction deletes consecutive traversals of the same edge in opposite directions. We call two paths equal after reduction if following one and then the reverse of the other reduces to the empty walk. This is an equivalence by the stack rule, preserved by further substitutions. Each quotient here contracts disjoint connected vertex sets to points, erases loops and keeps one edge for each remaining adjacent pair, mapping parallel edges to that same edge. Thus lengths cannot increase. Whenever an intervening graph has a walk of length at most two between the two endpoint images, all three-step routes are equal modulo returns of length at most five. Compare each with that walk. This includes any step that contracts an arm edge, a repeated vertex on an arm or the merger of the endpoints.

The goal of this note is that any remaining requirements follow from cancelling short walks in the quotient and identifying the three paths in its disjoint triples. We impose no girth assumption.

## Shortening pairs

Use the following simultaneous operations.

1. Take an inclusion-maximal vertex-disjoint family of triangles and copies of the complete bipartite graph $`K_{2,3}`$, allowing additional edges. Contract each member. Each has at most three edges leaving and every vertex in it has at least two internal neighbours. Any simple cycle touching a member therefore uses an edge that is contracted.
2. Make two passes of the following low-degree operation. Attach every vertex of degree one or two having a degree-three neighbour to one such neighbour, contracting it there. On the still unassigned vertices of degree at most two contract the edges of a maximal matching. All choices and degrees within a pass refer to the graph at its start. A fibre is a cubic vertex with some low neighbours, a matched pair, or a singleton. Each has at most three leaving edges. Every simple cycle containing a vertex of degree two loses an edge. Indeed if that point is unassigned and unmatched, either of its two neighbours on the cycle must have been assigned or matched, and has degree at most two. Its contracted edge is on the cycle.
3. Contract a maximal vertex-disjoint family of triangles.

All quotients are simple subcubic. For a pair the two chosen paths form a simple six-cycle. At each stage we can restrict attention to the case of six distinct images and no edge of it contracted. In detail, a repeat at different positions splits the six-step walk into closed walks each of length at most five. A shortened cycle also has length at most five. A saturated pair is settled already since $x$ has degree two.

For a covering pair write the cycle in order $`r,a,b,x,d',c`$, with $`S=\{b,d'\}`$. If it survives the first contraction and the first low-degree pass, all six vertices must originally have had degree three. Denote the third neighbour of $r$ by $t$. If $t$ was a leaf it gets absorbed at $r$ in the first low-degree pass, leaving $r$ with degree at most two for the second. Assume henceforth $t$ is active. Thus $`|A^+|=3`$, so $U$ is empty. Only $b,d'$ have a neighbour outside $A$ among points of $B$.

Look at the original third neighbour $h$ of $a$. It cannot be $`d'`$ because the two parent sets are disjoint. If it lies in $A$, there is a triangle containing $`r,a`$. If it lies in $B$, all its neighbours lie in $A$. For degree three this gives a copy of $`K_{2,3}`$ with sides $`\{r,h\}`$ and $`\{a,c,t\}`$. In both situations the first maximal family meets the six-cycle. Indeed a chosen patch containing the third vertex of the triangle must also contain $r$ or $a$ by the two internal neighbours rule. For the bipartite patch, meeting $h$ forces $a$ or $c$, and meeting $t$ forces $r$ or $h$.

A leaf $h$ is absorbed at $a$ in the first low-degree pass. Finally suppose $h$ has degree two and its other neighbour is $`v\in\{c,t\}`$. Before the low-degree passes $h$ still has neighbours $a,v$. No chosen patch avoiding the six-cycle can contain $h$, and if $`v=t`$ it cannot contain $t$ either, since $t$ touches $r,h$. If $v$ has degree three, the first pass contracts $h$ to $a$ or $v$, creating or retaining a triangle on $`r,a,v`$. If $v$ has degree two then $`v=t`$ and the pass contracts $h$ to $a$ and $t$ to $r$. The extra edge parallel to $`ar`$ is erased, lowering the degree at $a$. Thus either a second low-degree pass shortens the cycle or there is still a triangle containing $`r,a`$. In the latter case, if the triangle lost its third vertex to $r$ or $a$ during the second pass, the parallel edge simplification instead lowered the degree of a cycle vertex. We allow one more low-degree pass after step 3, so this too shortens the cycle. A surviving triangle containing $`r,a`$ is met by the maximal triangle family, which again must touch the cycle. This accounts for all covering pairs.

## One contraction hitting every square

We need a bounded contraction with connected fibres that shortens every **original** four-cycle of its input, while the simple quotient stays subcubic. The following argument refines the [four unused incidences bound of COUNT, Section 5](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md).

Consider each connected component of the union of all square edges. Its squares form a connected family by vertex intersection. Start with one square and add intersecting squares that supply an edge until the component is exhausted. Each addition shares at least one old edge by subcubic degree. The number of unused incidences, three times the number of vertices minus twice the number of edges in the growing union, starts at four and never increases. In fact zero or one new vertex decreases it by at least one, and two new vertices preserve it. In the last case a new pair joined by an edge is attached to the two ends of an old edge with unused slots.

Call a ladder a row of disjoint edges (rungs), with a matching of two edges joining successive rungs. Extra edges are allowed. There are two cases.

* If the component has a ladder of at least five rungs, take a longest one. Only its four corners can have neighbours along additional edges. Any square meeting it without being wholly in it uses one or two excursions along additional edges between corners. One excursion must join corners on the same end because opposite ends are at distance at least four **along the ladder**. The path in the ladder between the two corners is odd. An excursion of length one would duplicate the end rung. One of length three extends the ladder. Two excursions must each be single edges alternating with ladder edges, using the two end rungs. Consequently no square can introduce further vertices. Every square in the ladder uses rungs as well. Contract all rungs. At an internal rung the two neighbours on each side collapse to one. An end rung has one neighbour along the ladder after contraction and at most two more elsewhere.
* Without such a ladder the component has at most 68 vertices. Indeed there are at most four strict decreases and five runs of additions keeping the slot count. In a run there are at most two chains starting on disjoint pairs of the initial slots. A newly created pair can only continue together, since their other old neighbours just used their last slots. The old edge used for a two-vertex addition must already be in the union. Each chain has at most three additions, or it builds a five-rung ladder from its initial edge. This gives $`4+4+5\cdot2\cdot3\cdot2=68`$. If the final slot count is at most three contract the whole component. Otherwise every addition used two new vertices. Starting from the first square these extend a ladder at its ends, after choosing the first shared edge as an end rung. Contract its rungs as before. For a lone square either pair of opposite edges works.

These choices on disjoint components can be made simultaneously. Every square loses an edge. The possible four exits of a contracted rung are accounted for by the simultaneous collapse of the next rung. Thus the **simple** quotient has maximum degree three.

## What remains

After steps 1–3 and the extra low-degree pass, perform the square contraction, then **one final low-degree pass**. This is a single quotient map in stages, with fibres of size at most $`5\cdot4^2\cdot3\cdot4\cdot68\cdot4`$. Keep all returns through five as obligations on its output.

Consider a triple for which no shorter route between the two endpoint images has appeared. Throughout, the two endpoints are at distance three and each of the paths remains a shortest path. The endpoint $x$ originally uses all three incidences for these paths. It remains a singleton during all contractions, since every fibre contracted at a stage is connected and taking any of its neighbours shortens an arm. Thus every surviving incidence of $x$ continues to be used. The same holds for $r$ if its three first steps were distinct.

Immediately before the last low-degree pass, a saturated endpoint using fewer than three distinct neighbours would force a shortening in that pass. If it is unmatched and unattached, a neighbour used by an arm has degree at most two and is matched or attached. That neighbour has its only two incidences on the arm. This also proves the assertion for an endpoint with just one neighbour. Thus the three penultimate vertices are distinct just after the square contraction. They were therefore distinct just before it.

If two first steps had coincided before the square contraction, the two arms beyond that common first step would have formed a square through $x$. Some edge of that square would have been contracted. Thus the first steps were distinct, including originally, and the same saturated-endpoint argument gives their distinctness just after the square contraction. The first and penultimate layers are disjoint by shortest distance three.

Finally the last low-degree pass cannot merge two different first steps or two different penultimate vertices in this surviving triple. Such a fibre would have at least four outgoing edges before simplification, two arm edges from each vertex, with no arm edge internal. Every fibre of a low-degree pass has at most three. This proves that the remaining paths are internally disjoint. The calculation is per requirement, but every contraction made above is common to all of them.
