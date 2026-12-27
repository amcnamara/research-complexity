# A singly exponential private report for arbitrary label length

In the [exact finite model](patterns.md) let $`0\lt\delta\lt1`$ be fixed. Uniformly in integers $`R,b\ge1`$,

```math
W(R,b,\lfloor\delta R\rfloor)\le 2^{O_\delta(b)}. \qquad (1)
```

This improves the dependence on $b$ in the [exhaustive test reduction](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/proof.md) from double to single exponential. The quadratic target remains stronger.

The obstacle is that a family of label sets can be pairwise intersecting with no label common to all its members. We encode such a family by a decision tree. To keep its depth linear in $b$, discard labels with many errors. The coloring of questions must therefore protect intersections even when the discarded labels are chosen later, for the actual observer input.

## 1. Length and cost of supplier sets

Write $`r(F,C)`$ for triangular length on suppliers $F$ and questions $C$. This is the greatest length of a list satisfying $`P(x_i,z_i)`$ and $`\neg P(x_i,z_j)`$ for $`i\lt j`$, allowing the empty list. In particular $`r(X,Z)\le R`$. At a node with nonempty $F$, keep $C$ fixed and put $`m=r(F,C)`$. Write $`A_z=\{x\in F:P(x,z)\}`$. Use just questions of $C$ with nonempty $`A_z`$ as vertices.

We use three consequences of the definition, as in [the binary proof, Section 1](https://github.com/amcnamara/research-complexity/blob/ff9cd4c134f0126ebac0e2b66bdcd3a82ecc09f2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-fraction/proof.md#1-incidence-and-the-graph-on-questions).

* If every supplier in $`G\subseteq F`$ misses every question in $`E\subseteq C`$, then $`r(G,C)+r(F,E)\le m`$. Append a list on $E$ to a list on $G$.
* In a family of length at most $d$, at most $d$ suppliers hit all nonempty supports, also after restriction to any subset of suppliers. Repeatedly hit a new question.
* In such a family the union of any subfamily is a union of at most $d$ of its supports. Repeatedly choose a set adding a fresh supplier, pair the two and reverse the list. Hence on $M$ listed questions of the family, with repetitions allowed, single suppliers have at most $`(M+1)^d`$ different hit patterns. The union of the supports missed by a given supplier is specified by $d$ indices padded with zero. A listed support is missed exactly when it is contained in this union.

Put $`\eta=\delta/2`$. For $`H\subseteq F`$ define a cost at this node by

```math
v(H)=\min\left\{\sum_i 2^{\eta(r(G_i,C)-m)}:
H\subseteq\bigcup_i G_i,\quad \varnothing\ne G_i\subseteq F\right\}.
```

The empty cover costs zero. The finite minimum is monotone and subadditive under unions. All costs in a local argument use the same $F,C,m$. Cover pieces can be intersected with $H$ and made disjoint without increasing cost. When $`v(F)\lt1`$, split by such a minimizing partition. Every child has strictly smaller length, and the sum of child potentials $`2^{\eta r(G_i,C)}`$ is at most the parent potential.

At a terminal node $`v(F)=1`$. For every vertex $z$ the complement of $`A_z`$ misses $z$. Thus

```math
v(A_z)\ge 1-2^{-\eta}\ge\eta/2, \qquad (2)
```

using convexity on the interval from zero to one. We will work at such a node through Section 4.

## 2. Even small intersections can be treated as edges

Choose integers $`1\le d\le M`$ depending only on $`\delta`$ so large that

```math
2^{-\eta d}\le\eta/8,\qquad
(M+1)^d2^{-\eta M/(2d)}\le\eta/8.
```

Choose $d$ first, then $M$. Put $`T=\eta/(16M)`$. Make a graph by joining vertices $z,w$ when $`v(A_z\cap A_w)\le T`$. By (2) this has no loops. Let $`N(z)`$ be its open neighborhood and $`U(z)=\bigcup_{w\in N(z)}N(w)`$.

For each vertex,

```math
r(F,N(z))\lt d,\qquad r(F,U(z))\lt M. \qquad (3)
```

**First bound.** Otherwise choose a triangular list of $d$ neighbors. Cover the intersections of their supports with $`A_z`$ at total cost at most $dT$. Suppliers outside $`A_z`$ cost at most $`2^{-\eta}`$. The remainder misses every listed neighbor and costs at most $`2^{-\eta d}`$. This sums to less than one, impossible.

**Second bound.** If it fails, take a triangular list of $M$ questions $`w_j`$ in $`U(z)`$ and partners $`u_j\in N(z)`$ adjacent to $`w_j`$. First cover and set aside all $`A_{u_j}\cap A_{w_j}`$ at cost at most $MT$. For the other suppliers form $`J(x)=\{j:P(x,u_j)\}`$.

Group suppliers with $`|J(x)|\ge M/(2d)`$ by their exact patterns. Each group misses all $`w_j`$ at its hit indices, so it loses at least $`M/(2d)`$ in length by the corresponding sublist. There are at most $`(M+1)^d`$ groups by the first bound in (3). Combine all remaining suppliers into one group. By the hitting property applied inside that group, at most $d$ of its suppliers suffice to hit every partner it sees. Together they hit fewer than $`M/2`$ indices. This group thus misses a whole nonempty partner support and loses at least one in length. The total cost is bounded by

```math
MT+(M+1)^d2^{-\eta M/(2d)}+2^{-\eta}\lt1.
```

This contradiction proves (3). These tests extend [the binary split, Section 3](https://github.com/amcnamara/research-complexity/blob/ff9cd4c134f0126ebac0e2b66bdcd3a82ecc09f2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-fraction/proof.md#3-the-supplier-can-pay-for-both-tests) by first covering the intersections themselves.

## 3. A bounded coloring with a positive margin

We claim that the vertices can be colored with $`C_\delta`$ colors so that same-color pairs, repetitions included, have intersection cost **greater** than a positive $`t_0`$ depending only on $`\delta`$. The graph used for (3) supplies the local families. We will need to color only a subgraph.

Two facts for support families of lengths at most $d,M$ will be useful.

1. Their disjointness matrix has at most $`L=1+d+\cdots+d^M`$ distinct rows, also after any restriction of the common supplier set. Indeed apart from the all-disjoint row one may assign the rows to at most $d$ hitting points in the union of the column supports. Within a group, columns containing its point are fixed nonedges. The other columns have length smaller by one, by prepending the point paired with a column containing it. Induction gives the bound, starting with a single row type at column length zero.
2. The union of any collection of pair intersections, one factor from each family, equals the union of at most $`J=\binom{d+M}{d}`$ of them. Choose successive intersections with a fresh point and reverse, obtaining a triangular list for the intersections. For each earlier and later pair of positions color their edge by a factor of the later intersection missed by the earlier point. A monochromatic clique of size $`d+1`$ for the first factor or $`M+1`$ for the second would violate its length. The elementary two-color Ramsey bound excludes a list of length $J$. For completeness, the threshold for clique sizes $a,s$ is at most $`\binom{a+s-2}{a-1}`$ by splitting the neighbors of one vertex by edge color, using induction with the respective target decreased by one and applying Pascal's identity. A target of one is immediate.

Set $`t_2=T`$, $`t_1=T/(J+1)`$ and $`t_0=T/(J+1)^2`$. Give a pair score $`s(z,w)`$ equal to the first index $`i\in\{0,1,2\}`$ for which $`v(A_z\cap A_w)\le t_i`$, or three if there is none. This symmetric array has diagonal three. Use the maximum absolute difference between two score rows as their distance. It obeys the triangle inequality, and equal rows can have distance zero.

For any fixed center $z$ consider the rows from $`N(z)`$ against the columns from $`U(z)`$. Outside these columns every such row has score three. For each of $i=0,1$ delete from the supplier set the union of the intersections in this matrix with score at most $i$. Make the two deletions separately. The corresponding union has cost at most $`Jt_i\lt t_{i+1}`$ by fact 2 and (3). Compute ordinary disjointness on the remaining supplier set for each deletion. Each resulting matrix has at most $L$ row types by fact 1.

Rows agreeing in both disjointness matrices have score distance at most one. Indeed, if one score is $`i\le1`$, its intersection disappears in deletion $i$. The other intersection in that column must also disappear, and thus its cost is less than $`t_{i+1}`$. Its score is at most $`i+1`$. This excludes every difference of two or more, in either direction. Consequently any set of rows at pairwise distance greater than one contains at most $`L^2`$ members of $`N(z)`$.

Take a maximal such separated set of rows over the whole vertex set. Assign each vertex a center in this set at distance at most one. If two vertices have score zero their centers have score at most two, by changing one argument at a time and using symmetry. Thus their centers are distinct and adjacent in the graph of Section 2. The graph induced on centers has degree at most $`L^2`$ by the preceding local count. Greedy coloring and assigning each vertex its center's color proves the claim with $`C_\delta=1+L^2`$.

## 4. Removing unreliable labels and encoding intersections

Fix an observer input $y$ and put $`h(x)=\beta(x,y)`$, a labeling with values in $`[K]`$ for $`K=2^b`$. For each label $l$ let $`E_l`$ consist of the vertices whose support has no supplier with that label. Put

```math
k=\left\lceil\frac{b+\log_2(2/t_0)}{\eta}\right\rceil .
```

Discard label $l$ if $`r(F,E_l)\ge k`$. Its suppliers all miss $`E_l`$, so the total cost of the discarded fibers is at most $`K2^{-\eta k}\le t_0/2`$. For every vertex $z$ let $`H_z`$ be the set of surviving labels appearing on $`A_z`$.

Within each color the sets $`H_z`$ are nonempty and pairwise intersecting. In fact, by Section 3 even a pair of equal vertices has support intersection of cost greater than $`t_0`$, so the intersection contains a supplier whose label survived. Whenever $`Q(y,z)`$ holds, **every** label in $`H_z`$ gives the required answer at $z$.

The incidence between surviving labels and the sets $`H_z`$ has triangular length at most $k$. In a nonempty triangular list the first label $l$ is absent at all later questions, so they lie in $`E_l`$. For each later diagonal choose an actual supplier with the indicated label admitting that question. Each chosen supplier misses the still later questions, since its surviving label is absent there. This gives a list of length less than $k$ after dropping the first position.

**Decision tree.** Take two copies of the family of sets for one color, called left and right. Maintain that every left set meets every right set. Mark an empty left family by a zero leaf. Mark an empty right family by a one leaf if the left family is nonempty. Otherwise choose one label $l$ common to a pair of sets, one on each side. The node tests the bit $`D_2(l,z)`$.

* On zero retain only left sets missing $l$ and keep all right sets.
* On one retain only right sets missing $l$ and keep all left sets.

The restricted side drops in triangular length by at least one. Prepend $l$ and the chosen set on that side to any list on the retained sets. Thus the sum of the two lengths decreases and depth is at most $`2k`$. For a permitted question with answer one, its set stays on the left throughout evaluation, since a zero test can only use a label missing from that set. With answer zero it stays on the right. The returned bit is correct.

A complete padded binary tree of depth $`2k`$ needs fewer than $`2^{2k+1}`$ slots. Use $`b+2`$ bits per slot to indicate a leaf bit or a testing label, with unused slots fixed. Send one tree per color, using empty-family trees as needed. The reader knows the color of its question. This description is valid for every actual supplier admitting the question, even outside $F$, since the answer is $`D_1(y,z)`$.

## 5. Accounting for all first messages

Use the [global removal argument](https://github.com/amcnamara/research-complexity/blob/ff9cd4c134f0126ebac0e2b66bdcd3a82ecc09f2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-fraction/proof.md#4-one-report-for-all-first-messages). For $`\delta R\lt4`$, use no supplier bits and send a working label for each of at most $R$ public hitting suppliers, assigning each question to its first hit. This costs less than $`4b/\delta`$ bits.

Otherwise start with $C=Z$. Grow the splitting tree of Section 1 from all suppliers. If any terminal class has $`m\ge\delta R/(4b)`$, record and delete from $C$ all its incident questions. Store the coloring publicly. Discard that tree and repeat. Lists witnessing the recorded lengths concatenate, since later questions miss every supplier of the earlier selected classes. Hence the number of records is at most $`4b/\delta`$. The observer sends the trees of Section 4 for all records in public order. This portion requires only $y$.

In the last splitting tree the leaf count is at most $`2^{\eta R}`$ by the potential bound. Refine each leaf on the remaining questions until one label suffices for each $y$. If a particular $y$ has no common working label on all permitted incident questions, partition the suppliers by $`\beta(x,y)`$. Each nonempty child misses a whole question witnessing failure of its label, decreasing the length by at least one. This uses at most $`2^{bm}`$ descendants of a leaf of length $m$, also for zero length. All tests in these trees use fixed public choices, independent of the actual observer input.

Thus the final number of classes is at most $`2^{3\delta R/4}\le 2^{\lfloor\delta R\rfloor}`$. Send the class index to the observer. Add one $b$-bit working label to the report for the residue. The reader uses its question alone to select a recorded set and tree or the final label. The report length is bounded by

```math
b+\frac{4b}{\delta}(1+L^2)(b+2)2^{2k+1}.
```

All lengths can be fixed before the inputs arrive. Since $`k=O_\delta(b)`$ this proves (1).
