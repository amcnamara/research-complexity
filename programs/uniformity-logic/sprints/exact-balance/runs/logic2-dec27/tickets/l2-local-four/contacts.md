# Exactly what rank four sees at distance three

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · candidate proof · 27 December 2026 UTC

On one finite simple undirected graph of maximum degree three put the singleton $F$ at $r$. Use ordinary first-order formulas of quantifier rank at most four with equality, adjacency and two reusable variables. No counting quantifiers, port numbers or auxiliary colours occur in the language.

**Answer.** Start with the rooted ball of radius two, including true degrees and all edges within the boundary. Usually one needs just a **set of signatures** beyond this. For each of at most two classes on the boundary, does an outside vertex touch the class and does it miss a member? Does it have a neighbour outside the ball? A vertex missing every boundary vertex must also be accounted for. The last neighbour test can detect coalescence of length-three paths even when no class is fully covered. The missing-member tests can detect it even with the last test fixed. Thus one may compress the six-cycle information, but discarding it changes even the exact-half test.

## Exact logical comparison

Define the ordinary one-point types, with $x$ itself excluded from the second set,

```math
\begin{aligned}
T_0(x)&=F(x),\\[0pt]
T_{i+1}(x)&=\bigl(T_i(x),\ \{T_i(y):E(x,y)\},\ \{T_i(y):y\ne x,\ \neg E(x,y)\}\bigr).
\end{aligned}
```

Two marked graphs agree on every such sentence exactly when they have the same **support** of $`T_3`$, the set of its attained values. Indeed a formula of rank $i$ evaluated on two names uses only their $`T_i`$ values and their equality and edge relation. Induct on formula formation with this rank bound. At a quantifier, retain the other point and range over itself, its neighbours and its distinct non-neighbours using the next lower types. A dummy choice works for an unused retained name on a nonempty graph. At the outermost quantification use the support one rank lower. Conversely each type has a characteristic unary formula of its rank. Assert its previous type and, for each lower type, existence or absence in each of the two sets. Shadow the old name inside the new point's type test. Finite alphabets follow recursively. An outer existential detects a missing type.

Use $I$ for the number of isolates and $M$ for the number of live (positive-degree) vertices. Retain globally
$`\min(I,3)`$ and the totals of degrees one, two and three each capped at 23. Write $A,B,C$ for the **exact** distance layers one, two and three, and $R$ for all live vertices outside the closed ball of radius two, including live vertices of other components. The input at the root consists of all edges on $`\{r\}\cup A\cup B`$ and true degrees there. This restores the lateral edges omitted by the radius-two projection. These data determine whether $`|R|\ge5`$ since the ball has at most ten points. Isolates beyond the mark can be clipped to two at every depth. Their types agree among themselves and their exclusively nonadjacent interactions test only nonemptiness and whether a second such isolate exists. This follows at once by induction on the type recursion. Never clip their multiplicity when totaling the votes.

## At least five exterior live vertices

Here $`|R|\ge5`$. The order is at least six, so each vertex has a distinct unmarked non-neighbour after excluding itself, the mark and at most three neighbours. In $`T_1`$ the mark is separate. The vertices of $A$ split into leaves and $`A^+`$, those with an unmarked neighbour. Unmarked isolates form another class. The vertices of $`D=B\cup R`$ have one common type, unmarked with an unmarked neighbour and no marked neighbour. Ignore empty classes throughout.

Every vertex has a distinct non-neighbour of this last type since $`|D|\ge5`$. At level two the following rules are exact.

* For the mark and $A$ use the known neighbours. For any previous type, a distinct non-neighbour exists if its population exceeds the number of neighbours of that type plus one if the vertex itself belongs to it.
* A point of $B$ touches $`A^+`$ and no leaf in $A$. Its two varying bits are whether it covers **all** of $`A^+`$ and whether it has a neighbour in $D$. The latter uses its true degree minus its edges to $A$. All other tests are fixed, including nonadjacency to the mark, to each leaf of $A$ and to each unmarked isolate. The two bits give exactly the $`T_2`$ partition within $B$.
* Every point of $R$ has only neighbours in $D$, at least one. Its distinct non-neighbours include the mark, every point of $A$, all unmarked isolates and a point of $D$. This gives one $`T_2`$ class, separate from $B$ by lack of contact with $`A^+`$.
* For unmarked isolates all other vertices are distinct non-neighbours.

Let $U$ consist of points in $B$ having a neighbour in $D$ and covering $`A^+`$. Let $P$ consist of those having a neighbour in $D$ and missing a member of $`A^+`$. A lateral edge within $B$ counts toward this neighbour test. In particular **keep members with no remaining exterior edge** in the class populations.

For $`x\in R`$ put $`S_x=N(x)\cap B`$. The extra data consist of the set of attained vectors

```math
\left(
\bigl([S_x\cap J\ne\varnothing],\ [J\setminus S_x\ne\varnothing]\bigr)_{J\in\{U,P\}},
\ [\deg x\gt |S_x|]
\right). \qquad (1)
```

Use fixed slots for $U$ and $P$, with two zeros for an empty class. At the point $x$ the two pairs record exactly the neighbour and distinct non-neighbour tests for those classes. All remaining points of $B$, all of $A$, the mark and all unmarked isolates are non-neighbours. The final bit tests for a neighbour in $R$. A distinct non-neighbour in $R$ is automatic even if all three neighbours are there. This lists **every** test. The signature with no contacts occurs exactly when there is a live vertex beyond distance three, and its final bit is one. Such a vertex is guaranteed for $`M\ge23`$ by the ball bound $`1+3+6+12=22`$. At smaller $M$ use $`|R|\gt|C|`$.

Thus (1) gives exactly the $`T_3`$ support over $R$, conditional on the input data. Elsewhere, all neighbours outside the ball have the one $`T_2`$ type of $R$, and their number at a point of $B$ is its degree minus known edges. Apply the population test above at level two, including exclusion of self. The other $`T_3`$ values are therefore fixed. Conversely a change of (1) under fixed input changes the support, since the $`T_2`$ class of $R$ is disjoint from the others and the entries are its exact variable tests. This is a two-way logical criterion, even though a particular sentence can ignore entries. It does not require the number of times a signature occurs at this mark.

## At most four exterior live vertices

Now $`M\le14`$, so all live degree counts are exact. Here is an explicit finite exception rule. Give each $`x\in C`$ its incidences with $B$ and its degree, retaining separate points. Subtract the degrees already accounted for to list the degrees of $`R\setminus C`$. For each point in $R$ its remaining degree inside $R$ is now known. Try the at most $`2^6`$ possible internal edge sets respecting these degrees, and use **any** fit with the type recursion. On genuine data one fit exists. No graph on a growing residual part is needed.

To check independence of this choice, for at most three vertices the labelled residual degrees force every edge, by adding two degrees and subtracting the third. For four and $`C=\varnothing`$, a simple graph on four live vertices is determined up to isomorphism by its degree multiset. With two edges it is a matching. With three it is a path or star, distinguished by maximum degree. With four use the complement of two edges, either incident or disjoint. With five or six there is one possibility each. All these vertices are outside the marked component.

For four with $`C\ne\varnothing`$ we have $`B\ne\varnothing`$ and $`|D|\ge5`$. The argument through $`T_2`$ above still works verbatim. At $`x\in R`$ replace the automatic non-neighbour in $R$ by the exact test

```math
 |R| \gt 1+\deg x-|S_x|. \qquad (2)
```

Both this test and the neighbour bit in (1) are known. No other test changes. This proves independence for the last case, including a vertex with three neighbours in $R$.

## Which endpoint identifications matter?

In the large regime one can construct (1) by taking the exterior incidences from $B$, grouping them by endpoint and checking for a spare edge at each such endpoint. With no spare edge that endpoint has all its neighbours in $B$. Single contacts already need a leaf test. Multiplicities of contacts with one class affect its two bits only at zero or total coverage. A mixed contact can matter, but it uses short-cycle information too. If $`|A^+|=1`$ then $P$ is empty. If $`|A^+|=3`$ then $U$ is empty by the degree bound. If both occur, $`|A^+|=2`$, and a point from each class shares a parent. A common exterior endpoint of the two completes a four-cycle. The same applies to any two contacts sharing a parent. Two contacts with disjoint parent sets instead give a simple six-cycle through the mark. Even if every contact is in just one large class, changing whether a spare edge exists can still change (1).

For a direct test of the **non-neighbour** bit, attach one leaf to a vertex of a six-cycle and mark the opposite point. Compare two such components with a twelve-cycle carrying leaves six steps apart, marking the corresponding vertex. Pad both with the same disjoint edges if desired. The two points of $B$ constitute $P$. The third-layer witness in the first graph covers both with an edge to spare. In the second there are two contacts, each with an edge to spare, each missing a point of $P$. Every other entry of the contact signatures agrees. Use $`L_j`$ for exact distance $j$ from $F$, expressible at rank $j$ by iterating the one-step expansion of the closed ball and subtracting the preceding ball. The separating sentence is

```math
 \exists x\,\bigl(L_3(x)\land
 \neg\exists y\,(L_2(y)\land\neg E(x,y))\bigr).
```

For the no-contact row compare the full degree-three tree truncated at depth three from its centre with the same tree plus one disjoint edge. The first has 22 live vertices, the second has live points beyond distance three. For (2) take a three-vertex path marked at an end together with a separate four-clique or four-cycle. Only the clique gives a live exterior point with no distinct exterior non-neighbour. Membership in $R$ is a rank-two test, so again rank four suffices.

## Cost and quantifiers

For a fixed sentence these finite operations score each root in constant word time on a supplied adjacency list after one degree pass. To produce the data scan only to distance three, reading degrees there. All totals and indices use $`O(\log(n+2))`$ bits. Sum **exact** multiplicities of the accepting records with the same global data. A table over the fixed alphabet can also be evaluated on a trial histogram. It does not certify that one graph realizes it. In particular a separate completion per mark is invalid. The small-case rule uses indifference of the vote to a choice inside one already feasible record.
