# Recovering the same vertex classes from different starts

The input is a finite simple graph. The only distinguished point is the first vertex of a directed spanning traversal, given by the unary predicate $F$. The graph edges and the traversal have no promised relation. Here is a way to make arbitrarily many **fixed** unary bits readable from every relevant start, with no guess of an ordering of the vertices in the count.

## The switch

Work inside the class of graphs having exactly one isolated vertex and at least one nonisolated vertex. These two requirements are definable without $F$. In general, for any unary test $P$ write

```math
 \mathrm{One}(P)=(\exists x\,P(x))\land
  \forall x\forall y\,((P(x)\land P(y))\to x=y).
```

Isolation is $`\neg\exists y\,E(x,y)`$. Outside the class always output false. Inside it output false on the isolated start and run a test for defects on every other start. Thus the graphs counted once for disagreement are precisely those in this class having at least one detecting start. Exchanging such a start with the isolate in position two witnesses the disagreement if we place the two points first.

The class has size $`U(1)=0`$ and, on $`n\ge2`$ labels,

```math
 U(n)=n\sum_{j=0}^{n-1}(-1)^j\binom{n-1}{j}2^{\binom{n-1-j}{2}}.
```

Choose the unique isolate. Exclude further isolates by inclusion-exclusion on the remaining labels. The graph is simple so the free bits are unordered pairs. In particular $`U(2)=0`$. We can subtract all graphs passing everywhere from this explicit number. This avoids having to count separately the assignments of a traversal witnessing failure.

## Prescribed layout

Fix a number $`r\ge0`$ of bits per data row. Put $`L=6+r`$. Apart from the isolate the prescribed graph contains the following vertices.

* A vertex $c$ with one simple path of each length $`d=3,\ldots,L+1`$ issuing from it. These paths, called arms here, are otherwise disjoint. Length counts edges. Write $`v_{d,i}`$ for the vertex at step $i$ along arm $d$, and $`w_d=v_{d,1}`$.
* Three disjoint nonempty sets $`A,B,C`$ of data vertices. Each member of $A$ is adjacent to $`w_3`$, each member of $B$ to $`w_4`$, and each member of $C$ to $`w_5`$.
* A member of $A$ can additionally be adjacent to any subset of $`w_6,\ldots,w_{L-1}`$, specifying its $r$ bits. Within the data, only edges between $A$ and $B$ or between $A$ and $C$ are allowed at this stage. All other incidences outside the prescribed paths are forbidden.

In particular the two longest arms have no data attachments. At the layout stage even empty data incidence blocks are allowed. There are exactly

```math
 s_r=2+\sum_{d=3}^{L+1}d
```

vertices outside the data, including the isolate. When $`r=0`$ this costs 27 vertices.

## Pointed formulas

With a unary test for a singleton $p$, let $`D^p_i(x)`$ mean distance exactly $i$ from it. Form the ball of radius zero by the singleton test. For the next ball take the union of the current ball with the vertices having a neighbor in it, using $`\exists y\,(E(x,y)\land\mathrm{Ball}_i(y))`$. Take successive differences for positive layers. Every bound below is fixed. Every definition expands into an ordinary two-name formula by alternating the names, with no simultaneous use of the center as a third variable. The root of this recursion may itself be another defined singleton, and each singleton claim is tested.

1. From a nonisolated start $p$ require all nonisolated vertices within radius $`2L+1`$. Take the last nonempty layer through this radius and require that it consists of one vertex $f$. The choice of layer is a finite disjunction with all larger layers required empty. The isolate never enters a ball.
2. From $f$ look at layer $`L+1`$. If this is a singleton take its member as $c$. Otherwise use layer $L$ and require it to be a singleton.
3. Use layers $`D_i=D_i^c`$. For every $`3\le d\le L+1`$ form the unary tests
   $`Q_{d,d}(x)=D_d(x)\land\neg\exists y\,(E(x,y)\land D_{d+1}(y))`$,
   then for $`1\le i\lt d`$ work downwards with
   $`Q_{d,i}(x)=D_i(x)\land\exists y\,(E(x,y)\land Q_{d,i+1}(y))`$.
   Require all these tests to be singletons, mutually disjoint and disjoint from the isolate and center.
4. Put all remaining vertices in the data. Require them at depth two and adjacent to exactly one of $`w_3,w_4,w_5`$ as just identified. These three alternatives define $`A,B,C`$, each required nonempty. Check **all** edge requirements of the layout. For each ordered pair of the finitely many roles impose the mandatory or forbidden adjacency by $`\forall x\forall y`$, leaving precisely the optional blocks free. Roles include each individual arm position.

All decisions by sentences in these instructions can be expanded as Booleans inside the unary definitions. For example the test for membership in $A$ uses adjacency to a vertex satisfying $`Q_{3,1}`$, binding the other name only in this test. No role names are input predicates.

## Why starts cannot disagree on a passing layout

If the layout checks pass even once, the extracted singleton vertices and remaining sets partition the graph and realize exactly the prescribed incidences. It suffices to show that on **any** such realization every nonisolated start recovers the very same partition.

Work in the nonisolated component throughout this argument. The distance of a data point to $c$ is two. No arm position has gained a shorter route to $c$, since leaving an arm through data requires first reaching depth one. All vertices except the two longest arms and their common center lie at radius at most $`L-1`$. From a point at radius $i$ outside both long arms, including the center, the tip of the longest arm has distance $`i+L+1`$. Its sole route from outside enters through $c$. Every other point has distance at most $`i+L`$ via $c$.

From depth $`i\ge1`$ on the longest arm the tip of the other long arm is at distance $`i+L`$. This exceeds the remaining distance $`L+1-i`$ to the current tip, and all depths back toward $c$ are closer. No other arm reaches length $L$ outside these two. From depth $`i\ge1`$ on the shorter of the two, the longest tip similarly wins at distance $`i+L+1`$. All distances are bounded by $`2L+1`$. Consecutive lengths prevent a tie at the first step on the longest arm.

Starting from the recovered tip of length $`L+1`$, layer $`L+1`$ consists of $c$ alone. Starting from the tip of length $L$, layer $L$ consists of $c$ alone while layer $`L+1`$ contains all the first steps of the other arms, at least two. Thus the second test always recovers $c$.

At depth $`d\ge3`$ the vertices are ordinary path positions. Exactly the tip of arm $d$ has no neighbor one layer farther out. Following successive inward neighbors is unique even at depths two and one, since data is attached only at depth one and is itself at depth two. This recovers all markers and therefore all three sorts and all bits. In particular there is no end reversal, permutation of marker names or alternative choice of a center to divide out. A graph whose nonisolated part is disconnected cannot pass.

## Finite controls

Run `python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/layout.py`. The [script](layout.py) counts the switch class exhaustively at sizes one through six, obtaining 0, 0, 3, 16, 205 and 4,608. It constructs layouts with one or two points per sort and zero, one or four bits in the tested combinations, shuffles labels and independently parses from every start. All 46,456 cases agree, with the isolate disabled.

On a 41-vertex example, all 820 single-edge changes split into 46 outside the guard, 10 optional changes preserving the layout and 764 malformed layouts. Duplicating each vertex in turn with the same open neighborhood gives six data twins that preserve the layout and 35 other duplications that fail the guard or layout. The [incidence checks](incidence.md) are needed to exclude the data twins. These tests are finite. The reconstruction argument above covers arbitrary optional edges and sizes.
