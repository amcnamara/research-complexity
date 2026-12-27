# Free choice of partners with prescribed counts

Let $`\Phi`$ be a two-variable sentence with equality and fixed integer counting quantifiers, over arbitrary unary and binary predicates and $k$ designated binary predicates $`S_1,\ldots,S_k`$. Require each designated predicate to be the directed immediate successor of a linear order of the same nonempty finite domain. The orders can be unrelated. Only their successors are visible.

**Claim.** Compute a finite alphabet of vertex profiles, an effectively semilinear set of allowed profile multiplicity vectors and a list of paired positions in these profiles, called slots below. For each allowed vector one can independently match the two sides of every slot class by **any** bijection. All resulting labelled successor configurations admit completions satisfying the counting constraints. Retaining exactly the configurations without directed cycles in any designated relation gives precisely the desired models projected onto their successors. There is no copying of vertices.

This replaces the bounded witness pool of [Jeż, Michaliszyn and Witkowski, pp. 3–5](https://arxiv.org/pdf/2610.19943v1#page=3). Their redirection may change counts. Here complete diagrams on pairs are moved within disjoint sets. We prove freedom of the choices simultaneously, without assuming a cycle has an edge private to one path.

## Local counting data

This first step adapts the [witness bits and colouring of the two-successor argument](https://github.com/amcnamara/research-complexity/blob/997cee91b988fc3a8ee34446caa61be7bdcaa3cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-spectra/paths.md). Temporarily treat all $`S_i`$ as ordinary binary predicates. For each require no loops or opposite arcs, indegree and outdegree at most one, and exactly one vertex of indegree zero. Call this the local path condition. On a positive finite set it gives one path, possibly a singleton, and disjoint cycles. Indeed following the unique source cannot revisit a vertex by the indegree bound. Every remaining vertex has a predecessor among the remaining vertices. Counting those incoming edges exhausts their outgoing capacity. Absence of cycles is therefore sufficient to finish.

Rewrite quantifiers using Boolean operations and $`\exists^{\ge h}`$ for fixed $`h\ge1`$. Eliminate trivial bounds. For each occurrence $`q=\exists^{\ge h_q}y\,\alpha`$ use a fresh unary truth bit $`P_q(x)`$ and a binary witness bit $`W_q(x,y)`$, interchanging the two names as necessary. The matrix $`\alpha^*`$ replaces proper quantified occurrences recursively by their unary bits. Closed occurrences use the remaining name as dummy in their definitions and may be read at either name. Impose the following at every $x$, considering all $y$ including $x$.

* When $`P_q(x)`$ holds, require exactly $`h_q`$ witnesses $`W_q(x,y)`$ and impose $`W_q(x,y)\Rightarrow\alpha^*(x,y)`$.
* Otherwise require fewer than $`h_q`$ witnesses and impose $`W_q(x,y)\leftrightarrow\alpha^*(x,y)`$.

Require the top Boolean result after replacement, universally closing any dummy names. In a model one selects the prescribed number of true witnesses, or all of them below threshold. Conversely induction on occurrences gives the correct truth values, constant on all dummy arguments at a closed occurrence. The tests are universal conditions on vertex or ordered pair diagrams and comparisons with outgoing witness counts. In particular a rewiring preserving those tests need not preserve the number of **unselected** solutions to an already true lower bound.

For distinct vertices let $`R(x,y)`$ mean that some $`S_i`$ joins them in either direction. Such a pair is **active**. Put

```math
M(x,y)=(x\ne y)\land\left(R(x,y)\lor\bigvee_q W_q(x,y)\right),
\qquad d=2k+\sum_q h_q.
```

Each vertex has at most $2k$ active neighbors and at most $d$ outgoing $M$ neighbors. Call a pair silent when both directions of $M$ are absent. Ordinary predicates can still hold there.

## Colours separate the active neighbors

Use $`4k(d+1)+1`$ auxiliary unary colours. Require one colour per vertex. Active neighbors must have different colours from their centre. For each colour $c$, impose

```math
\forall x\left((\exists y\, (R(x,y)\land c(y)))\Rightarrow
   \exists^{\le1}y\, (M(x,y)\land c(y))\right).
```

A valid colouring exists on the same domain. For each active neighbor $y$ of $x$ create directed conflicts from $y$ to $x$ and to all other outgoing $M$ neighbors of $x$. Outdegree in the conflict graph is at most $`2k(d+1)`$ because $R$ is symmetric. Every induced undirected subgraph has average degree at most twice that. Repeatedly remove a vertex of at most this degree, then colour in reverse order. This existence proof is external to the two-name tests.

Freeze as base the original predicates, truth bits, witness bits and colours. A vertex label specifies **all** unary and diagonal binary base facts at a vertex. For each active pair orient the description from smaller to larger colour. Its class $e$ specifies both endpoint labels and **all** base binary facts in both directions on that pair, including the complete bundle of successor directions. Its slots are the low and high ends of this class. The profile of a vertex stores its label and the set of incident slots. It omits the other endpoint's entire profile. A set suffices because there is at most one active neighbor of any given colour.

Use a unary predicate for each possible profile and require exactly one such predicate at every vertex. Require the indicated label and exactly the declared set of incident slots. Existence of a slot is a two-name existential test on the complete pair diagram, and exclusion uses negation. These profile predicates are bookkeeping outside the base. All conditions through this point form one **ordinary** two-variable counting sentence $`\Lambda`$. They place no external successor constraint on any relation.

## Which vectors are allowed

Let $`\mathcal P`$ be the finite profile alphabet. Use the set $`L\subseteq\mathbb N^{\mathcal P}`$ of vectors of the profile predicate cardinalities in models of $`\Lambda`$. All profiles partition the carrier, so the sum is the exact size. The [unary cardinality image theorem of Kopczyński and Tan, Corollary 9.1](https://arxiv.org/pdf/1304.0829v4#page=29) gives semilinearity. For effectivity keep the coordinates in their [Section 6 construction](https://arxiv.org/pdf/1304.0829v4#page=9) for [Theorem 2.1](https://arxiv.org/pdf/1304.0829v4#page=4). For each profile predicate $P$ add the equality

```math
z_P=\sum_{(T,f):P\in T} X_{(T,f)}
```

before projecting away the type counts. The unary predicates can be retained in the type vocabulary, adding tautological tests if needed. In both directions of the construction the variables count the vertices of those types. This gives the joint effective Presburger formula. A finite union of linear sets can also be obtained by enumerating such unions and testing Presburger equivalence until one succeeds. Semilinearity guarantees termination. No joint image is inferred merely from the one-dimensional spectrum.

Fix any assignment of the profiles with vector in $L$. A local model with this very assignment exists by renaming vertices within each profile. In it let $`A_e`$ and $`B_e`$ be the sets bearing respectively the low and high slot of $e$. They are determined by the assignment. Active edges of class $e$ are a bijection $`f_e:A_e\to B_e`$, since each slot has exactly one partner and the full diagram specifies the reciprocal slot. This proves balance automatically.

## Independent replacement in every class

**Separation.** Consider the whole rectangle $`A_e\times B_e`$, including pairs not matched in class $e$. Its sides have different constant colours. Two distinct classes give disjoint rectangles, even viewed as sets of unordered pairs. Indeed an overlap would put the same low vertex in two classes asking for a neighbor of the same high colour. The two slots would then have the same actual neighbor in the local model. The oriented complete diagram of that pair fixes its class uniquely. Moreover every off-matching pair $`(a,b)`$ in this rectangle is silent. At $a$, the actual partner $`f_e(a)`$ consumes the one possible outgoing $M$ neighbor of the colour of $b$. Apply the same reasoning at $b$ with $`f_e^{-1}(b)`$.

**Replacement.** Choose arbitrary bijections $`g_e:A_e\to B_e`$ independently. Write $`\delta_e(a,b)`$ for the old complete pair diagram, read in low-to-high order. Copy the two directions together according to

```math
\delta'_e(a,b)=\delta_e\big(a, f_e(g_e^{-1}(b))\big).
```

Leave all vertices, diagonal facts and pairs outside these rectangles unchanged. The new diagram is active exactly when $`b=g_e(a)`$, and then it is precisely $e$. Every other diagram in the rectangle remains silent. The different replacements are consistent by separation.

1. Both endpoint labels agree with the old endpoints of the copied diagram. Every universal test on base diagrams therefore holds in both argument orders.
2. Each low vertex sees a permutation of the old row. At a high vertex all witness bits on off-matching entries are false in both directions. Its only possible contribution per witness predicate inside this rectangle is the single matched diagram $e$, unchanged in type. Thus the number of its outgoing witnesses in that rectangle is also unchanged. Sum over disjoint affected pairs and retain the diagonal. This preserves **every** threshold, including upper bounds encoded by negation.
3. The same argument preserves each successor indegree and outdegree, the identity of the sources and sinks, and outgoing $M$ counts by neighbor colour. Every active slot at each vertex is retained with its original class and side. So the colour conditions and profile definitions persist.

[Rectangle.lean](Rectangle.lean) checks the two directions of this counting argument for arbitrary old and new bijections, including arbitrary thresholds. It also verifies vacuity of messages on cross pairs under the colour hypothesis. In particular no spare pool of distinct witnesses is assumed.

This proves simultaneous completion for **all** matchings of the slots. It also specifies the limit of the guarantee. Ordinary facts can move during construction. For disagreement one starts with a **single** sentence containing both evaluations and completes its ordinary predicates once. Both evaluations use exactly that completed table. This does not solve extension with a partially prescribed external graph.

The only remaining restriction is to match slots so that none of the designated relations contains a cycle. The next steps use the profile family in two different ways, through a finite sum for exact inspection and through an additional successor for the global question.
