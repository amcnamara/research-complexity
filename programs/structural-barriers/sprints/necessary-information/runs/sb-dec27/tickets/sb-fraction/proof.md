# A constant private report at every positive linear budget

**Theorem.** For every fixed $`0\lt\delta\lt1`$ and every integer $`R\ge1`$,

```math
W(R,1,\lfloor\delta R\rfloor)=O_\delta(1).
```

Use the [exact model at the assigned revision](https://github.com/amcnamara/research-complexity/blob/cd94f4db18fa88ac237aea671fe0907b2fd12d5f/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header/endpoint.md). On arbitrary finite alphabets the nonempty legal domain is $`P(x,z)\land Q(y,z)`$. The same Boolean value is given there by $`D_1(y,z)`$ and $`D_2(\beta(x,y),z)`$, with $`\beta`$ one bit. The chain has output $`D(B(A(x),y),z)`$. The observer alone sees the supplier message $`A(x)`$. The maps are public, local computation free, lengths fixed with padding and answers exact. The worst minimum bit length of $B$ is $W$ for the stated incidence and supplier budgets.

The construction first separates suppliers whenever a question has a large family of incompatible questions, or when the incompatible questions in turn have a large such family. The second test is important. In the resulting classes, questions with identical neighborhoods can be merged to give a graph of bounded degree. We turn the resulting local colorings into one decoder by recording only those that account for a large share of the original triangular length.

## 1. Incidence and the graph on questions

For $`F\subseteq X`$ and $`C\subseteq Z`$ write $`r(F,C)`$ for the largest length of a list of pairs from $`F\times C`$ satisfying

```math
P(x_i,z_i),\qquad \neg P(x_i,z_j)\quad(i\lt j).
```

Every diagonal is required, the empty list is allowed and $`r(X,Z)\le R`$. The length cannot increase under restriction. For each $`z\in C`$ put $`A_z=\{x\in F:P(x,z)\}`$. On the questions with nonempty $`A_z`$ make a graph with adjacency exactly disjointness of these supports. Use the open neighborhood $`N(v)`$ and the set

```math
U(v)=\bigcup_{u\in N(v)}N(u).
```

The latter includes $v$ when $v$ has a neighbor. It contains every possible neighbor of every question in $`N(v)`$. Both the graph and its supports are local to the indicated $F,C$.

Three list facts will be used.

1. If $`F'\subseteq F`$ misses every question in $`E\subseteq C`$, then $`r(F',C)+r(F,E)\le r(F,C)`$. Append a list on $`F\times E`$ to a list on $`F'\times C`$. All old suppliers miss all appended questions.
2. Within any subfamily of length at most $d$, at most $d$ suppliers suffice to hit all its nonempty supports. Repeatedly choose a supplier hitting an as yet unhit question. These choices paired with the new questions form a list. This works also after restricting the allowed suppliers to any subset, for the questions still incident there.
3. A union of question supports in a subfamily of length at most $d$ is the union of at most $d$ of the same supports. Add sets only while they contribute a fresh point. Pair each chosen question with one fresh supplier and **reverse** the order. Each new point had missed all previously chosen sets.

In particular, for a list of $M$ questions in such a subfamily, repetitions allowed, the patterns of hits by single suppliers number at most $`(M+1)^d`$. For a supplier take the union of the supports of its missed questions. A listed support is contained in this union exactly when it is missed, since the union omits that supplier. By fact 3, $d$ indices padded with zero specify the union.

## 2. Two bounded lengths give a bounded coloring

Here is the counting step. For two families $`\mathcal A,\mathcal B`$ of supports on the same supplier set with lengths at most $a,s$, the number of distinct rows of their disjointness matrix, rows indexed by $`\mathcal A`$, is at most

```math
L(a,s)=1+a+\cdots+a^s. \qquad (1)
```

If $s=0$ every column support is empty and there is just one possible row. In general, all rows missing the union of $`\mathcal B`$ have the all-disjoint pattern. By fact 2, restricted to the union of $`\mathcal B`$, at most $a$ points hit all remaining rows. Assign each such row to one hitting point $x$.

Within a group the columns containing $x$ are fixed nonedges. The remaining columns have length at most $`s-1`$ on the **original** supplier set. Indeed prepend $x$ and any column containing it to a list of remaining columns. Such a column exists because $x$ was picked from their original union. Induction bounds the patterns in a group by $`L(a,s-1)`$, proving (1).

Suppose at a node that for every vertex $v$,

```math
r(F,N(v))\lt d,\qquad r(F,U(v))\lt M. \qquad (2)
```

Apply (1) to $`N(v)`$ against $`U(v)`$ with bounds $d,M$. The row of each neighbor specifies its **entire** open neighborhood. Outside $`U(v)`$ it has no neighbors. Thus among the neighbors of $v$ there are at most $`L(d,M)`$ different open neighborhoods. Identify vertices with identical open neighborhoods throughout the graph. Each class is independent, since adjacent vertices cannot have identical open neighborhoods in a loopless graph. Adjacency between classes is uniform. The quotient has maximum degree at most $`L(d,M)`$. Greedy coloring and pulling back the colors gives a proper coloring with

```math
B_*=1+L(d,M)
```

colors, independent of all alphabet sizes. There is no assumption that different questions with the same color have identical supports.

## 3. The supplier can pay for both tests

Use $`\eta=\delta/2`$ and $`\varepsilon=\delta/4`$. Fix positive integers $d,M$ large enough that

```math
2^{-\eta d}\le\eta/4,\qquad
(M+1)^d\,2^{-\eta M/(2d)}\le\eta/4 . \qquad (3)
```

Choose $d$ first and then $M$. The second inequality is possible by exponential decay for each fixed $d$. Also $`2^{-\eta}\le1-\eta/2`$ by convexity on $`[0,1]`$.

For a fixed $C$ grow a tree starting at $F=X$. At each node recompute the graph. Use public choices throughout. For length $`m=r(F,C)`$ use potential $`2^{\eta m}`$.

**First test.** If some $`r(F,N(v))\ge d`$, split by membership in $`A_v`$. The suppliers inside miss every neighbor of $v$. Those outside miss $v$. Fact 1 bounds the two child lengths by $`m-d`$ and $`m-1`$. The ratio of the sum of child potentials to the parent is at most $`2^{-\eta d}+2^{-\eta}\le1`$.

**Second test.** Now assume all first tests fail. If $`r(F,U(v))\ge M`$, take a triangular list of length $M$ on $`U(v)`$, writing its questions in order as $`w_1,\ldots,w_M`$. Choose for each $j$ a partner $`u_j\in N(v)`$ adjacent to $`w_j`$. Repetition of partners is allowed. Define

```math
J(x)=\{j:P(x,u_j)\}.
```

Use one child per realized pattern of size at least $`M/(2d)`$. Put **all** suppliers with smaller patterns together in one more child. Ignore empty children.

* A child for a fixed large pattern $J$ misses every $`w_j`$ with $`j\in J`$, by disjointness of the paired supports. Restricting the original list to these indices keeps it triangular. Hence fact 1 gives a loss of at least $`|J|\ge M/(2d)`$. The number of patterns is at most $`(M+1)^d`$ because all partners belong to $`N(v)`$.
* For the one remaining child, fact 2 gives at most $d$ suppliers **from that child** covering all partner questions that the child sees at all. Their patterns together have size less than $`M/2`$. Thus some $`u_j`$ is missed by the whole child. It has a nonempty parent support, giving a loss of at least one by fact 1. This counts positions, so the argument works even with repeated partners.

By (3) the potential ratio is at most

```math
(M+1)^d\,2^{-\eta M/(2d)}+2^{-\eta}\le1 .
```

All children strictly decrease the integer length. At termination every class satisfies (2). The sum of the leaf potentials is at most the initial potential, so there are at most $`2^{\eta R}`$ leaves. These tests use only the relation and public choices. The supplier can follow the path before the observer input is known.

## 4. One report for all first messages

The bound on the number of colors by itself would allow a different decoder at every leaf. To obtain one decoder, start with $C=Z$ and use the following construction, as in the [local reduction](local.md#conditional-conversion).

Build the tree of Section 3. If some terminal $F$ has $`r(F,C)\ge\varepsilon R`$, take all questions in $C$ incident to $F$. Fix their coloring from Section 2. Record this set and its rule publicly, delete the set from $C$, discard the tree, and repeat. Lists attaining the successive removal lengths concatenate in order. Later questions miss every supplier from each earlier selected class, and all questions of an attaining list are among those removed at that step. Thus the total of the lengths is at most $R$ and at most $`\lfloor1/\varepsilon\rfloor`$ sets are recorded.

Here is why these records work for every supplier. At the actual $y$, a question permitted by $Q$ in a recorded set allows one or both labels under $`D_2`$ for the answer $`D_1(y,z)`$. If two such questions force opposite labels, no supplier can admit both. Otherwise $`\beta(x,y)`$ would have to be both bits. In particular the two questions were adjacent at removal. On each color the observer can send one working bit, choosing arbitrarily if unconstrained. This answers the questions even for suppliers outside the selected class, by the independence of $`D_1(y,z)`$ from $x$.

Keep only the last tree. Each leaf now has length below $`\varepsilon R`$. Refine it on the residue by splitting on any adjacent pair of questions. Split according to whether the supplier admits the first question. Each child misses at least one of the pair, so the length drops by at least one. At most $`2^{\varepsilon R}`$ descendants per leaf suffice. At a final leaf no two incident questions force opposite labels for any one $y$. The observer can therefore send one label for the residue, using this leaf and $y$.

For $`\varepsilon R\ge1`$ the supplier sends just the final leaf index. There are at most $`2^{(\eta+\varepsilon)R}\le2^{\lfloor\delta R\rfloor}`$ possibilities. The report contains at most

```math
1+B_*\lfloor 1/\varepsilon\rfloor
```

bits. The public division of the questions and the recorded colorings tell the reader which bit to use with $`D_2`$. A question on the residue always uses the last bit. No leaf name reaches the reader.

For $`\varepsilon R\lt1`$ no first message is needed. Assign every incident question to its first admitting supplier in a public order and report those suppliers' labels, omitting empty blocks. One question per nonempty block in order witnesses length equal to the number of blocks. This costs at most $`R\lt1/\varepsilon`$ bits. Pad fields in either case. This proves the theorem.
