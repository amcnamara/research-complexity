# Stress tests for named cuts

The following use [checks.py](checks.py). The examples concern original singleton views, with the vertex deletions performed externally.

## A strict difference between the two budgets

There is a fixed sentence with unbounded counts under one deletion but no true vertex on any graph surviving two deletions. In each view define
```math
 N(x)=\exists y\,(F(y)\land E(x,y)),\qquad
 D(x)=\neg F(x)\land\neg N(x)\land\exists y\,(E(x,y)\land N(y)).
```
Thus $D$ is the set at distance two. Put
```math
 L(x)=N(x)\land\exists y\,(E(x,y)\land D(y)\land
       \exists x\,(E(y,x)\land D(x))).
```
A neighbor in $L$ sees an endpoint of an edge inside $D$. Use exactly one vertex in $L$ and exactly one in $`N\land\neg L`$ as the sentence. Each unary test $Q$ supports the two-variable singleton test
```math
 \exists x\,Q(x)\ \land\ \forall x\forall y\,((Q(x)\land Q(y))\to x=y).
```
Definitions use the two variable names with local rebinding, so all tests are in the required syntax. Truth forces degree exactly two. Deleting the two neighbors of a true start in a graph of order at least four isolates the start with at least one other survivor.

For any $k$ use a cycle of length $`8k`$ with indices starting at zero. For each $`u=8i+2`$, $`0\le i\lt k`$, add the chord between $`u-2`$ and $u$, and a fresh vertex $r$ with exactly the neighbors $`u,u+1`$. Any one deletion leaves the old cycle vertices connected and each surviving new vertex attached. In the view at $r$ the distance-two set is $`\{u-2,u-1,u+2\}`$. Its only edge joins the first two vertices. Hence $u$ lies in $L$ and $`u+1`$ does not. Every new vertex is true and every such $u$ is false by its degree. The script checks counts one through 24.

## The old single far word can fail

For $`h=1,2`$ take a long even cycle, joining vertices whose cyclic distance is from one through $h$. Add $h$ mutually nonadjacent hubs each adjacent precisely to every even cycle vertex. For one deletion the cycle survivors stay connected. For two deletions in the square of the cycle, a consecutive pair of missing vertices leaves a path and each isolated gap can be crossed by a distance-two edge. Each surviving hub retains a neighbor. Thus the graphs meet their respective deletion budgets.

Use the sentence that some point is at distance greater than two from the start. Equivalently some point is outside $F$, outside $N$ and has no neighbor in $N$. The hubs give false and the odd vertices at indices one through $`2h-1`$ give true on sufficiently long cycles. Indeed distant odd vertices have no common neighbor. Select these starts and delete the hubs for the connectivity test. Arbitrarily far from the surviving starts, even and odd vertices still have **different original letters** in the hub views because of $N$. For length 64 the script finds two distinct far types in each case after two refinement rounds.

## Two arbitrary prescribed incidences may need four positions

This test concerns the number of marks in the [row argument](decision.md#one-certificate-for-all-large-counts). Use five universal positive starts, paired with negative starts $`a,b,c,d,z`$ in this order. In addition to all edges at universal points put seven points in correspondence with
```math
 \{a,b\},\quad\{c,d\},\quad\{a\},\quad\{b\},\quad\{c\},\quad\{d\},\quad\varnothing.
```
Join each to precisely the indicated subset of the first four negatives, also to $z$ and to both of two further points $x,y$. Add no other edges. This graph has 19 vertices and survives two deletions by the universal starts.

Use the test that the start is universal, written using $N$. Include two more unary slots by conjoining the tautologies $`(\exists x\,Q(x))\lor\neg(\exists x\,Q(x))`$ for each of
```math
 Q_1(x)=\exists y\,(E(x,y)\land\neg F(y)\land\neg N(y)),\qquad
 Q_2(x)=\exists y\,(x\ne y\land\neg E(x,y)).
```
Keep the syntax as given so the slots occur. The second test distinguishes universal points, which would otherwise contaminate the intended singleton cells. Other than closed bits the letters are determined by flag, $N$, $`Q_1`$ and $`Q_2`$.

The first listed point can be named using the pair of negative views $`a,b`$, and the second using $`c,d`$. For either point every view of a negative start has $`Q_1`$ true because of $x$, while a positive view always has it false. Both are nonuniversal. If one of the two required negative views is missing, a point for a singleton subset or for the empty subset has identical letters at the inspected pair. Thus every choice of names for these two endpoints uses all four positions. The script checks both orders among all 100 ordered view pairs.

The two points $x,y$ have the same ordinary word and both incidences. In the view at $z$, neither is flagged or adjacent to $z$ and $`Q_1`$ is false on both. In particular their copies cannot be adjacent to one another. This example tests representation of two specified incidences. It makes no claim that these links are indispensable to connectivity or that every other certificate system requires four marks.

## Other finite controls

* On all admissible labelled graphs through size five, with the first $`2h`$ vertices designated as roots, test the code for two rounds of existential color refinement. The refinement uses all old colors on neighbors and distinct nonneighbors in the **original** graph. The compressed code keeps the old code, deleted incidences and two sets of codes of far targets. Equality of codes must imply equality of joint words. Under one deletion there were 249 graphs and 1,482 cuts. Under two deletions there were 27 graphs and 427 cuts. These designated views need no truth assignment for the profile lemma.
* For two disjoint named triangles, add independent bridge points each adjacent to all six names. Even when every named cut test succeeds, removing all bridges disconnects the triangles. Two and three copies respectively are the exact thresholds for budgets one and two. The script also checks grouped active assemblies on 15 and 21 vertices, with a single self-compatible active word and three named points attached by separate replicated witnesses. These are abstract assembly tests.
* There are 11,520 size and block calculations across budgets $`0,1,2,3,7,12`$, positive slot counts through 16 and positive counts through 120. These check arithmetic and rounding. The script does not run the general certificate enumeration.
