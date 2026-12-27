# Can the check insist on a single connected witness?

With the given two names and first point, a sufficiently large **connected** balanced graph always has a disconnected balanced double at the same degree bound. This statement concerns enforcement by the sentence and the external half test. It does not impose connectedness as a new promise.

## Duplication lemma

Fix positive degree cap $`\Delta`$ and quantifier rank $`r\ge1`$. A ball of radius $s$ contains at most

```math
 B_s=1+\sum_{i=0}^{s-1}\Delta(\Delta-1)^i
```

vertices by exploring nonbacktracking paths. Let $G$ be simple of maximum degree at most $`\Delta`$ **without isolates**, with at least $`B_{r-1}+\Delta+2`$ vertices. For each start $f$, the pointed graph $`(G,f)`$ and the disjoint double $`(G\sqcup G,f)`$ with just the corresponding point of the first copy marked agree on every two-variable sentence of rank at most $r$.

Use the [two-pebble comparison](https://arxiv.org/pdf/1212.2747#page=3) in either direction at every step. Identify the original with the first copy for this proof. With $s$ moves left, preserve equality, adjacency and the mark on the occupied names. Corresponding points within distance $s$ of the mark must coincide under the identification. All other pairs must be farther than $s$ on both sides, allowing infinite distance. Begin with no names occupied.

On a move at $`s\ge1`$ at most one old name is retained. Its pairing remains valid at radius $`s-1`$.

* Copy a move onto the retained point by equality. A move to a different point at distance at most $`s-1`$ from the mark can be answered identically. A retained point beyond distance $s$ on its side cannot touch that point on either side.
* For a farther point adjacent to the retained one, if the retained point is within distance $s$, answer identically. Both of its neighborhoods are in the identified copy. If it is farther than $s$, choose **any neighbor** on the responding side. There is one by the no-isolates hypothesis. It is farther than $`s-1`$.
* For a farther distinct nonneighbor, select any point outside the ball of radius $`s-1`$ and outside the closed neighborhood of the retained point. Their union has size at most $`B_{s-1}+\Delta+1`$. This also handles no retained name by dropping its neighborhood.

These replies work from either graph and preserve the requirements. To see why they suffice, use induction on formulas. Atomic tests agree at a matched position, Boolean operations preserve agreement, and a witness for an existential quantifier in either graph can be matched by moving that variable's pebble and using induction with one fewer move.

The second copy gives the same answers by symmetry. Both $n$ and $b$ double. In particular a sentence for which **all** balanced witnesses under the cap must be connected can have no balanced witness at or above the stated bound. A large connected witness has no isolates, and its double would contradict the requirement. Under that guarantee even global existence is decidable by bounded enumeration. The argument applies also at rank zero by using rank one.

## Limits

For small cycles of length $`2r-1`$ with $`r\ge2`$, all points are within distance $`r-1`$ of the mark. This is a two-name test of rank at most $r$ that fails on the double. For an example with isolates, require exactly one isolated vertex globally and exactly one neighbor of the marked vertex. Both are singleton tests on unary predicates. Take a tree with $`m\ge1`$ degree-three vertices and $`m+2`$ leaves, subdivide one edge once and add an isolate. Such a tree is obtained by adding leaves to a path of $m$ vertices until each original vertex has degree three. The graph has $`2m+4`$ vertices and $`m+2`$ true starts. Its double has no true starts. Thus the no-isolates condition cannot simply be dropped.

The [construction](squares.md) instead recovers an accepting square in every joint orbit of cells. It permits many such squares. For an **inclusive** size question one of them already supplies a witness with no more vertices than the original graph.

[Two-pebble checks](doubling.py) compare iterative point types on both graphs, taking sets of attainable types at equal, adjacent and distinct nonadjacent positions. They also test both exceptions.
