# Recovering two directed paths from two undirected adjacencies

## Transfer statement

Use nonempty finite source structures with arbitrary directed $D$ and the **immediate directed successor** $T$ of a linear order. Fix a sentence $`\eta(D,T)`$ with equality and at most three variable names. Assume that whenever $`\eta`$ is true, $D$ is exactly one directed path spanning the carrier. The target has an arbitrary simple undirected graph $E$ and the **undirected adjacency** $S$ of a linear order of the entire carrier. No closing edge is added. Neither linear order is available to the corresponding sentence.

There is an effective three-name first-order sentence $`\theta(E,S)`$ for each of the following choices of $k$.

* Use $`k=4`$ without further hypotheses.
* Use $`k=3`$ if every true source structure has $`(D\cap T)(D\cap T)=\varnothing`$. The restriction concerns successive agreements **in the same direction**. Reverse overlaps are allowed.

Truth forces $E$ to be one undirected spanning path. The sizes where $`\theta`$ disagrees for two choices of $S$ at **fixed** $E$ are exactly $k$ times the positive sizes where $`\eta`$ has a model. This takes source **satisfiability** to target disagreement. For example one source vertex can already contribute, though there is just one source order on it.

More precisely, fix an undirected path on $kn$ points, $`n\ge1`$. Fix the standard increasing directed path on $n$ source positions and let $h$ count its possible satisfying $T$. The target has $2h$ satisfying adjacency relations on that particular $E$, represented by $4h$ lists. Reversal of a list preserves its adjacency. The two readings of $E$ account for the other factor of two.

## The interpretation

Relations compose in traversal order. Let $I$ denote equality, $J$ the full relation, $`d(R)=I\cap RJ`$ the domain diagonal and $`r(R)=d(R^{-1})`$. A diagonal also represents its set of points. Define

```math
M=E\cap S,\qquad L=d(M),\qquad Z=I\setminus L .
```

A block has $k$ positions numbered from zero. Its graph word is $`0,\ldots,k-1`$. Its auxiliary word $w$ differs. Define a diagonal $X$ of representatives and binary terms $`P_i`$ meant to send each representative to its position $i$ in the block. These terms read only $`E,S`$ and equality.

**Four positions.** Use $`w=(2,0,1,3)`$ and

```math
X= Z\cap d((EM)\cap S),\qquad
(P_0,P_1,P_2,P_3)=(XSL,XEL,X,XEZ).
```

**Three positions.** Use $`w=(0,2,1)`$ and

```math
\begin{aligned}
X &= Z, \qquad Q=X(E\cap SM),\\[0pt]
F &= d(Q\cap Q(J\setminus I)), \qquad B=d(Mr(Q)),\\[0pt]
P_0 &= X,\qquad P_1=Q\setminus FQB,\qquad P_2=P_1 M.
\end{aligned}
```

The test $F$ detects two distinct $Q$ targets of the same point. The test $B$ detects a point with an $M$ neighbor targeted by some $Q$ edge.

### Guard and projection on arbitrary inputs

Require $X$ nonempty and, for every $i$,

```math
d(P_i)=X,\qquad P_i^{-1}P_i\subseteq I,\qquad
P_iP_i^{-1}\subseteq I .
```

Require the $`r(P_i)`$ to be pairwise disjoint and to cover $I$. This gives a bijection between the vertices and the pairs of a representative and a position. For $`R=E,S`$ use its respective word $v$ and put $`a=v_0`$, $`b=v_{k-1}`$. Set

```math
\begin{aligned}
R' &= P_b R P_a^{-1},\\[0pt]
U &= \bigcup_{0\le i\lt k-1} P_{v_i}^{-1}P_{v_{i+1}},\\[0pt]
W &= U\cup P_b^{-1} R' P_a .
\end{aligned}
```

Require $`R=W\cup W^{-1}`$. In particular, the only possible edges between distinct blocks go between a last position and a first position of that word.

**Why the projected auxiliary relation is a successor.** Choose either traversal of the actual $S$ for the proof. The internal edges of a block trace $k$ distinct points with successive ranks differing by one. A change of sign would repeat a point. They therefore occupy an interval in word order or its reverse. These disjoint intervals cover the list. Since $`k\ge3`$, the two ports in a single interval are separated by at least one interior point, so no loop in $`S'`$ is possible. Neighboring intervals read in opposite directions would have two first ports or two last ports meeting at their boundary. Reconstruction excludes both. By induction along the intervals every reading agrees. Exactly one traversal reads all auxiliary words forwards, including in the one-block case. In this traversal $`S'`$ is precisely the directed successor of the sequence of representatives. Changing the original traversal simply reverses the provisional readings.

The argument here uses the promised connectivity of $S$. It makes no inference of connectivity from the local conditions on $E$. A detached cycle in $E$ remains possible at this stage.

Conjoin the guard with $`\eta`$ evaluated on $X$ with $`D=E'`$ and $`T=S'`$. Relativize quantifiers to $X$. Each relation term with two distinct argument names uses the remaining name locally for a product witness. A diagonal test at $x$ uses a fresh local $y$ with $`y=x`$ and the term at $`(x,y)`$, also handling repeated arguments of an atom. Local bound names can shadow other names since only the arguments are free. Emptiness uses two existentially bound endpoints and negation. Neither extra predicates nor simultaneous storage of four vertices is needed.

For a source already written as binary terms with emptiness tests, [lift.py](lift.py) substitutes $X$ for $I$, $XJX$ for $J$ and the two projections for the source letters. All atoms are supported on $`X\times X`$. Union, intersection, relative difference and converse preserve this property. In a product any witness belongs to $X$ by support of the two factors. Thus induction gives exactly the restricted semantics, including under negation of emptiness tests.

In every true target, the hypothesis on $`\eta`$ now applies and forces $`E'`$ to be a directed spanning path on $X$. Expanding its list with the graph word visits every vertex once and has exactly the edges of $E$ by reconstruction. Hence the whole sentence rejects every nonpath, with no input promise on graph connectivity.

## Completeness and orientation recovery

For any true source, replace each vertex $x$ by $k$ vertices written $`i_x`$. Traverse its block by the graph word in $D$ order to obtain $E$, and by $w$ in $T$ order to obtain $S$. Keep only unordered consecutive pairs. We verify that the displayed terms recover the intended positions. This step rules out spurious relabellings of an individual block.

**Four positions.** The common edges are exactly $`0_x1_x`$. Indeed external edges join types $`3,0`$ in $E$ and $`3,2`$ in $S$ and cannot be internal edges of the other path since their blocks differ. Among the two nonincident positions, $`2_x`$ has graph neighbor $`1_x`$ and auxiliary neighbor $`0_x`$, joined by $M$. At $`3_x`$ the only possible graph neighbor incident to $M$ is $`0_y`$ of its next graph block. Its only auxiliary neighbor incident to $M$ is $`1_x`$. A common edge between these would require $`y=x`$, impossible for a directed path. Thus $X$ selects exactly the twos. At each of them the unique auxiliary neighbor incident to $M$ is its zero, its unique graph neighbor incident to $M$ is its one and its only other graph neighbor is its three.

**Three positions.** External edges have types $`2,0`$ in $E$ and $`1,0`$ in $S$. Again they do not contribute to $M$, which consists exactly of the pairs $`1_x2_x`$. Hence $X$ consists of the zeros. From $`0_x`$ the possible graph neighbors are $`1_x`$ and a predecessor's two. The auxiliary neighbors are $`2_x`$ and a predecessor's one. Consequently

```math
Q(0_x)=\{1_x\}\cup\{2_y : D(y,x)\land T(y,x)\}.
```

If there is only one candidate, $F$ is false there. If there are two, $`2_y`$ has mate $`1_y`$ targeted by $Q$ from $`0_y`$. In contrast the mate $`2_x`$ of $`1_x`$ could be targeted only if $x$ had a common forward step out as well as one in. This is excluded. So $`P_1`$ selects exactly $`1_x`$ and $`P_2`$ selects $`2_x`$. [Roles.lean](Roles.lean) proves this selection from the expanded edge definitions. Conversely if $`D=T`$ on three consecutive points the middle representative loses both candidates. This is an obstruction to this particular rule. Four positions avoid the extra premise.

For either code these are exactly the intended maps. Both reconstructions hold, and the projected relations reproduce $`D,T`$. Thus every source model lifts, with no endpoint, bit of direction, or other decoration supplied.

## Counting and changing the answer on the same graph

Given a satisfying expansion, the terms recover all roles and both directed paths. The directed graph projection and its words determine one of the two vertex lists of the fixed $E$. Indexing the blocks by this list identifies the source with the standard directed path, hence determines its $T$. Conversely this list and $T$ specify every auxiliary edge by reconstruction. Each such pair lifts by completeness. This proves the count even if $`h=0`$. For $`h\gt 0`$ the reflection automorphism of $E$ interchanges the two families with no fixed satisfying $S$. Simultaneous relabelling preserves truth. Reversing a whole list preserves even its relation. Reversing an individual block before joining it to the others can change the relation.

Use the recovered forward auxiliary list of any true model. In its first block exchange ranks $`2,3`$ for $`k=3`$, or ranks $`1,2`$ for $`k=4`$, counted from one. Keep $E$ unchanged. In any true expansion the blocks must be the consecutive segments of length $k$ in the fixed graph path. Either reading gives the same partition. Within each segment the induced auxiliary edges must therefore be the word edges or their image by reflecting **graph positions** $`i\mapsto k-1-i`$. Here $ij$ denotes an unordered pair.

| Size | Word edges | Reflected edges | After exchange |
| --- | --- | --- | --- |
| $3$ | $`02,12`$ | $`02,01`$ | $`01,12`$ |
| $4$ | $`02,01,13`$ | $`13,23,02`$ | $`02,12,13`$ |

Neither modified set is allowed. This gives the required disagreeing traversal even for one block. Exchanging the first two ranks of the three-position word instead can yield a true reflected reading on a singleton source. On two target points both lists give the same single edge, so disagreement is impossible there and also at smaller sizes. Thus three is the least pure multiplicative factor for a transfer of **positive satisfiability sizes** that includes a true singleton. No minimality for the machine family follows.
