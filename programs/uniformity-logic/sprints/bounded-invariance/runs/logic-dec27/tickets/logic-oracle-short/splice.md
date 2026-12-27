# Splicing short nondeterministic paths with both signs of query

This finite lemma is the obstruction to replaying short guesses in a small workspace. It bounds **path length and layer width simultaneously**. The bound on length is essential.

## Statement

For an integer $`h\ge8`$ put

```math
T=2^h,\qquad B=T^4,\qquad W=2^{h^2},\qquad
k=h^2,\qquad D=2^{16h}.
```

Use a graph with $k$ disjoint parts, each having $D$ vertices. A variable says whether an unordered pair in different parts is an edge. A tuple $`x\in[D]^k`$ selects one vertex in each part. Let $`C_x`$ be the graph with **only** the edges of the clique on those vertices.

Consider a layered nondeterministic branching program with a designated start and finish, $T$ transitions on a path and at most $W$ nodes per layer. A transition is free or carries one positive or negative edge literal. A path works on a graph if all literals hold there. Arbitrarily many choices and parallel transitions are allowed. There are no read restrictions, and a syntactic path need not be consistent.

**Lemma.** If the program accepts at least $`D^k/B`$ of the graphs $`C_x`$, it accepts some $`(k-1)`$-colorable graph on these parts.

In particular a program rejecting all such colorable graphs detects a fraction strictly below $`T^{-4}`$ of isolated transversal cliques. No bound on the time needed to construct the program is assumed. The proof allows both repeated guesses and repeated tests of arbitrary earlier answers.

## Split a family, preserving many choices

Fix one working path for each accepted tuple. Let $F$ be a nonempty family of these tuples whose original paths share the two boundary nodes of an interval of $m$ transitions. We will only use dyadic intervals obtained by recursive bisection. Track a set $I$ of vertices common to all tuples in $F$, with their part indices understood. Initially $I$ is empty. It need not list every common vertex.

When $`m\ge2`$, first partition by the path node halfway through the interval. Discard cells of size less than $`|F|/(WB)`$. The total discarded is at most $`|F|/B`$. Within each remaining cell $P$ do the following.

1. Start with residual set $R=P$. While $`|R|\ge |P|/B`$, start a new group $G=R$, with fixed set $J=I$.
2. If a vertex in an unfixed part occurs in more than a $`1/B`$ fraction of $G$, restrict $G$ to the tuples containing that vertex and add the vertex to $J$. Repeat this step until no such vertex exists.
3. Output this group with its fixed vertices and remove all its tuples from $R$. Reset to $I$ for the next group. Discard the final residual set.

The second discard costs at most another $`|F|/B`$ in total. For every resulting group, writing $`j=|J|-|I|`$,

```math
|G|\ge\frac{|F|}{W B^{2+j}},\qquad
|\{x\in G:v\in x\}|\le |G|/B\quad(v\notin J).
```

Indeed each new fixed coordinate retains at least a $`1/B`$ fraction. Other values of a fixed coordinate have frequency zero. Each group supplies **both** child intervals with the same family $G$ and the same set $J$.

### Budget for fixed vertices

Along any branch let $d$ splits have occurred and let $a$ vertices have become fixed. The initial family has size at least $`D^k/B`$. The current family lies in a subcube of size $`D^{k-a}`$. Multiplying the lower bounds along the branch gives

```math
\frac{D^k}{B W^d B^{2d+a}}\le D^{k-a},
\qquad 12ha\le 4h+d(h^2+8h)\le 4h+h^3+8h^2 .
```

Hence $`a+2\le k-1`$ for $`h\ge8`$. This counts all midpoint choices even when they encode information about the whole computation. The charge for a fixed coordinate occurs only once on a branch.

## Recombine the paths

For any path segment $P$ let $`V(P)`$ be the vertices of its positive literals, and $`H(P)`$ the vertices of **all** its literals. A segment of length $m$ has $`|H(P)|\le2m`$. We construct a list of output segments indexed by $F$, allowing blank rows. Nonblank rows have the specified path boundaries but may use transitions from different tuples. A row need not work on the tuple indexing it.

Prove the following properties by induction from the leaves. Put $`N_F(v)=|\{x\in F:v\in x\}|`$.

1. There are at most $`4m^2|F|/B`$ blank rows.
2. For each vertex $v$, at most $`m N_F(v)`$ rows use $v$ positively.
3. In each nonblank row no edge has both signs. No negative edge has both endpoints in $I$.
4. For each nonblank row, **every** injective assignment of $`k-1`$ available colors to $I$ extends to a proper coloring of its positive edges. Only $I$ and the endpoints of positive edges need be colored.

For $m=1$ use each original transition. A positive literal uses selected vertices. A negative literal cannot join two common selected vertices. At most two fresh colors are needed, and the budget above provides them.

Now let $m=2u$. Leave blanks for discarded tuples. In a retained group $G$, take the two lists for its child intervals. Put $`g=|G|`$. Arrange each list cyclically in any order. Pair each left row with a right row using one common cyclic shift. Discard pairs containing a blank. For nonblank pairs $P,Q$, also discard a pair if either

```math
V(P)\cap H(Q)\not\subseteq J
\qquad\text{or}\qquad
V(Q)\cap H(P)\not\subseteq J .
```

This test concerns vertices of positive literals against **all** probes of the other side. No restriction is needed between two negative probes.

### Counting collisions

For each fixed right row there are at most $2u$ vertices to check. Each outside $J$ appears positively in at most $`u N_G(v)\le ug/B`$ left rows. Thus at most $`2u^2g^2/B`$ ordered pairs fail the first test. The same bound holds for the other direction. Each ordered pair appears in exactly one of the $g$ shifts. There is a shift losing at most $`4u^2g/B`$ pairs to collisions. Choose such a shift separately for each group.

Each shift preserves the two child blank counts. Including the initial discards, the number of blanks over $F$ is at most

```math
\frac{(2+8u^2+4u^2)|F|}{B}
\le \frac{4m^2|F|}{B}.
```

For any vertex the number of positive uses, counted once per row, is at most the sum of the two child bounds across all groups. The groups are disjoint and each child row is used at most once. This proves property 2 with $m=2u$ and prevents a vertex from becoming too frequent in the next pairing.

### Consistency and colorability

Concatenate a retained pair at its shared midpoint node. A cross conflict on one edge would force both endpoints to be in $J$ by the collision test, contrary to property 3 of the child with the negative literal. Negative edges still avoid pairs within $`I\subseteq J`$.

Extend the given injective coloring of $I$ to an injective coloring of $J$. Both children allow that same prescription. Outside $J$ their positive vertex sets are disjoint, so their extensions combine. This proves properties 3 and 4, completing the induction.

At the root the blank fraction is at most $`4T^2/B=4/T^2\lt1`$. Take one nonblank path. Give the graph exactly its positive edges and leave all other edges absent. This is a single graph satisfying every literal, and it admits a proper coloring with $`k-1`$ colors. This proves the lemma.

## Quantitative boundary

For graph size measured in all potential edges, $T$ is sublinear and the width is larger than any fixed polynomial in that size. The conclusion concerns programs that must have a **short** accepting path. A polynomial-size program allowed to inspect the whole graph falls outside this lower bound. In the application the unary horizon is much shorter than the explicit graph, and only individually written questions reveal its edges.
