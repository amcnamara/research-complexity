# Retaining all the named vertices at bounded degree

Take finite simple undirected graphs of maximum degree at most $D$. Besides equality and adjacency the only tests are $s\ge1$ unary singleton predicates on distinct vertices. There is no order, counting quantifier, extra color or degree test inside the sentence. A degree cap restricts the graphs being considered. All formulas use two reusable variable names.

**Induced subgraph lemma.** For quantifier rank at most $q$, put

```math
 B=\sum_{j=0}^{q+1} D^j,\qquad L(s)=s B+2(D+2)+2 .
```

There is an induced subgraph of size at most $L(s)$ retaining all $s$ named vertices and agreeing on **every** sentence of this rank with all $s$ predicates in the vocabulary at once. The bound is linear in $s$ for fixed $D,q$. A ball of radius $`q+1`$ contains at most $B$ points by counting walks, including the walk of length zero. This includes $D=0$.

In particular one can mark $k$ true and $k$ false first vertices on a shared graph and preserve the $`2k`$ answers. For each of these answers use only its own flag as the first predicate. The lemma even allows joint use of all the flags in one two-variable sentence. There is no constraint on the answers at unmarked vertices.

## A comparison with two reusable variables

Call a point positive if its degree is nonzero. This is unrelated to its truth value. Use a set of centers containing all named vertices. Additional centers are for the argument only. Write $`U_i`$ for the points within distance $i$ of any center. Distances across components are infinite. Compare two graphs with the following properties.

* The induced subgraphs on $`U_{q+1}`$ are isomorphic, with centers matched and all flags preserved. Use this same correspondence throughout. It preserves all smaller layers by shortest paths. It also preserves positive degree on $`U_q`$ since all neighbors there are included in the next layer.
* For each of the two classes, positive and isolated, one of two alternatives holds. Either all points of the class in both graphs belong to $`U_0`$, or in **each** graph, for every point $x$, there is a point of that class outside $`U_q`$ different from and nonadjacent to $x$.

Under these hypotheses the sentences of rank through $q$ agree. In applications a reserve of $`D+2`$ positive vertices outside $`U_q`$ suffices for the second alternative. At most $`D+1`$ points lie in the closed neighborhood of $x$. For isolates outside the centers, two suffice since they have no neighbors. If there is just one unnamed isolate in each graph, add it as a matched center. It has no other points in its ball.

With $i$ moves remaining relate points whenever they correspond inside $`U_i`$, or both lie outside $`U_i`$ with the same positive degree **status**. Exact degree is immaterial. Keep the relation for each placed variable, and preserve equality and adjacency between the two. The relation weakens as the remaining number decreases, since the correspondence inside $`U_q`$ preserves positive status. Every pair related at any stage agrees on all unary flags.

Start both names at one corresponding center. Suppose a move with $`i+1\le q`$ remaining retains $x$ matched with $x'$ and chooses $y$. There is just **one** retained point. The response works in either direction.

1. For $y=x$ take $x'$. Otherwise if $`y\in U_i`$, take its correspondent. When $`x\in U_{i+1}`$ the pair is in the given isomorphism. When $`x\notin U_{i+1}`$ neither retained point can equal or be adjacent to a point of the smaller ball.
2. Suppose $`y\notin U_i`$ and it is adjacent to $x$. For $`x\in U_{i+1}`$ use the given correspondence on $`U_{i+2}`$. Both endpoints of an edge are positive. For $`x\notin U_{i+1}`$, the mate $x'$ is positive. Take any neighbor. It is positive and outside the smaller ball, since otherwise $x'$ would lie in $`U_{i+1}`$.
3. In the remaining case $`y\notin U_i`$ is distinct and nonadjacent to $x$. Its class cannot lie entirely among centers. Use the second alternative in the other graph outside $`U_q`$, avoiding $x'$ and its neighbors.

These cases preserve the invariant with $i$ moves left. Equivalently, induct on the formula. Atoms agree under the invariant, Boolean operations preserve agreement, and an existential quantifier uses one such move, forward and backward. Variable reuse discards the old value of the quantified name. Sentences are independent of the initial assignment.

## Construction inside the given graph

Start with centers at all flags. Include the whole $`U_{q+1}`$. Of the **unnamed** isolates keep up to two, retaining all if fewer. If there is just one, include it as a center in both graphs as above.

* If fewer than $`D+2`$ positive points lie outside $`U_q`$, retain the entire positive part. For the comparison, promote every positive vertex to a center in both graphs. The ball is then the common positive part and the chosen centers among isolates. No further vertices are required. At most $`D+1`$ positive vertices were added beyond the original balls.
* Otherwise keep $`D+2`$ such outside points, and for each keep one original neighbor as well. Take the induced subgraph on the union. Every positive vertex in the original balls stays positive. A center of positive degree has its neighbors in the retained ball, and any other nonisolated vertex there has the preceding point of a shortest path. The extra points and their chosen neighbors have their mutual edges. Thus there are no new isolates. Distances to the centers cannot decrease, and the paths witnessing the original balls are retained. Both graphs have the required reserve.

At most $`2(D+2)`$ extra positive vertices and two unnamed isolates have been charged. This proves the lemma, without arbitrary pair fillings, degree increases or loss of any singleton. A bijection onto the new label set is harmless.

## A useful one-root consequence

Put $`K=B+D+2`$. Suppose each graph has at least $K$ positive vertices, the counts of isolates agree after truncation at three, and the induced balls of radius $`q+1`$ about the respective first points are isomorphic as rooted graphs. Then their answers agree.

Indeed remove the root from the isolate counts if it is isolated. The remaining counts agree up to two. Use the single extra center if needed. It removes no positive point from the reserve. Each ball excludes at most $B$ positive vertices from that reserve. The comparison therefore applies. If the positive parts are small but **identical**, the same conclusion holds for corresponding roots by making the whole positive part central.

The radius, reserve and truncation above are sufficient bounds. No optimality of all three is needed. The cutoff three for isolates cannot in general be lowered to two. With an isolated first point, two further distinct isolates outside its singleton are expressible using just the two names. For example, conjoin isolation of the first point with

```math
 \exists x\exists y\,\bigl(x\ne y\land\neg F(x)\land\neg F(y)
 \land\mathrm{Iso}(x)\land\mathrm{Iso}(y)\bigr),
 \qquad\mathrm{Iso}(x)=\neg\exists y\,E(x,y).
```

The inner names are rebound locally. Take two versus three isolates alongside arbitrarily many disjoint edges. Conversely, preserving a ball alone can miss a remote isolate. The comparison controls precisely this kind of outside test without preserving a census of all remote neighborhoods.
