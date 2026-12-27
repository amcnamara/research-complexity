# Preserving every finite size with one or two successors

**SYNTH · candidate for [symmetry](../../../../../../OBLIGATIONS.md).** Write $`C^2`$ for first-order logic with equality, two reusable names and ordinary counting quantifiers with fixed integer bounds. Use a finite unary and binary relational signature. Designate one or two binary symbols as successors. In the intended models each must be the directed immediate successor of some linear order on the **whole** universe. Different designated symbols may have unrelated orders. Neither underlying order is available.

**Claim.** From a sentence $`\Phi`$ one can effectively form an ordinary $`C^2`$ sentence over an expanded relational signature with exactly the same **positive finite model sizes** as the intended models of $`\Phi`$. No special interpretations are required in the output. All expansions and repairs use the original number of vertices. An ordinary binary predicate can change during repair. The conclusion compares spectra, without prescribing the edge table of a given model.

This is a path specialization of the method of [Charatonik, Guskov, Pratt-Hartmann and Witkowski, LPAR 2018, Lemma 9 and §2.6](https://easychair.org/publications/paper/f6fB/download#page=11). The proof below avoids the general forest normal form and gives the joint condition needed where two successors overlap. The conversion is for effectivity. No small bound on formula size is needed.

## Step 1. Make the counted information local

In the ordinary sentence require each designated $T$ to have indegree and outdegree at most one, no loop or opposite pair, and exactly one vertex with no incoming edge. These requirements are expressible with two names using counting. In a nonempty finite structure this gives a single directed path starting at that root, possibly just one vertex, and zero or more disjoint directed cycles of length at least three. Indeed, following the unique outgoing edges from the root cannot repeat a vertex by injectivity. The remaining vertices all have a predecessor among themselves and so form a permutation. Call the root component the **root path**.

Rewrite counting using Boolean operations and $`\exists^{\ge k}`$ with $`k\ge1`$. Process each quantified occurrence $`q=\exists^{\ge k}y\,\alpha`$ in $`\Phi`$, interchanging the names if necessary. Its only possible free name is $x$. Give it a unary bit $`P_q(x)`$, including when the occurrence is closed. After replacing proper quantified suboccurrences by their bits, its matrix $`\alpha^*(x,y)`$ is quantifier-free. A closed suboccurrence can use either name as its dummy argument, since its bit will be constant. Introduce a binary predicate $`W_q(x,y)`$ and impose the following for each $x$.

* If $`P_q(x)`$ holds, exactly $k$ elements $y$ satisfy $`W_q(x,y)`$, and all of them satisfy $`\alpha^*(x,y)`$.
* Otherwise, fewer than $k$ elements $y$ satisfy $`W_q(x,y)`$, and for every $y$ this predicate is equivalent to $`\alpha^*(x,y)`$.

Allow $x=y$ in both tests. Require the Boolean result of the whole sentence after replacement at all assignments. Nonemptiness is required. In a true model choose the indicated witnesses, all of them in the false case. Conversely induction from the innermost quantified occurrences proves the bits correct, including independence of any dummy argument. Apart from the path requirements, these constraints consist of universal tests of diagrams on one or two vertices and tests of individual outgoing witness counts against a vertex bit.

Write $R(x,y)$ for the disjunction of all designated adjacencies in either direction, and define

```math
M(x,y)=(x\ne y)\land\left(R(x,y)\lor\bigvee_q W_q(x,y)\right),
\qquad D=4+\sum_q k_q .
```

Here $`k_q`$ is the threshold of occurrence $q$. Every element has at most $D$ outgoing $M$ edges. A pair of distinct vertices is **silent** if $M$ is false both ways. It can still carry arbitrary ordinary predicates, including a digraph edge.

## Step 2. Make the two cross pairs silent

Add a unary colouring with $8D+1$ colours. Require one colour per element. For each colour $c$ impose

```math
\forall x\left[
 \big(\exists y\,(R(x,y)\land c(y))\big)
 \ \longrightarrow\ \exists^{\le1}y\,(M(x,y)\land c(y))
\right].
```

A colouring exists on the same carrier. Form a directed conflict graph with arc from $y$ to $z$ if they are distinct and some $x$ satisfies $R(x,y)$ and $M(x,z)$. There are at most four choices for $x$ at each $y$ and at most $D$ outgoing choices for $z$ per $x$. Every induced subgraph has average undirected degree at most $8D$. Remove a vertex of degree at most $8D$ repeatedly and colour in reverse. This argument only proves existence. The formula uses the displayed two-name test.

Freeze the signature so far as the **base**. The full ordered type of distinct vertices comprises all unary and diagonal binary facts at the two ends, all binary facts in both directions between them, and their negations for absent facts. It includes colours and witness predicates. In particular it specifies which designated symbols occur and their directions.

Suppose $`(a,b),(u,v)`$ are four distinct vertices paired into edges of the same full type carrying some designated adjacency. Then both $`(a,v)`$ and $`(u,b)`$ are silent. For example $a$ already has designated neighbour $b$ of the colour of $v$, forbidding $M(a,v)$. Vertex $v$ already has neighbour $u$ of the colour of $a$, forbidding $M(v,a)$. The other pair follows by exchanging the two edges.

## Step 3. Require an occurrence on the relevant root paths

For each full type $`\tau`$ carrying at least one designated symbol, if it is realized require a realization $`(a,b)`$ that lies on the root path of **every** symbol carried by $`\tau`$. The following finite syntax enforces this.

For each such $`\tau`$ and carried symbol $T$ use a fresh unary predicate $`U_{\tau,T}`$ outside the base. Require it to be predecessor-closed,

```math
\forall x\forall y\,
 ((T(x,y)\land U_{\tau,T}(y))\longrightarrow U_{\tau,T}(x)).
```

If $`\exists x\exists y\,\tau(x,y)`$, require $`\exists x\exists y`$ satisfying that same type **and** all its cut tests together. For $T(x,y)$ the test is $`U_{\tau,T}(x)\land\neg U_{\tau,T}(y)`$. For $T(y,x)$ interchange $x,y$. There are only finitely many types to list. A predecessor-closed set on a cycle contains all or none of the cycle, so a crossing is necessarily on the root path. Conversely, given the required occurrence, take the prefix of each corresponding path through the earlier endpoint of the edge. Other cuts may be empty.

This completes the ordinary sentence. In a genuine model the root paths already span, so the choices in steps 1–3 give the forward implication at every positive size. In the reverse argument forget the cuts and retain the resulting **existence condition** on base types. Including the cut marks in those types would make the construction circular.

## Step 4. Splice a cycle without changing size

Suppose a designated relation $T$ has a cycle. If some cycle edge is private to $T$, take such an edge $`u\to v`$. If none is private, the other designated relation uses every undirected edge of the cycle. At each cycle vertex it must have one incoming and one outgoing edge there, since the two neighbours are distinct. Propagating around the cycle gives either the same direction throughout or the opposite direction throughout. In particular the other relation has that **whole cycle** as a component. Take any edge $`u\to v`$ on it. With just one relation the first case always applies.

Choose $`(a,b)`$ of the same type $`\tau`$ on the required root paths by step 3. These are four distinct vertices because the two edges are in different $T$ components. Write $`\rho`$ and $`\sigma`$ for the old types of $`(a,v)`$ and $`(u,b)`$, respectively. They are silent by step 2. Reassign the four ordered diagrams using the following table, setting their converses consistently.

| Pair | Old | New |
|---|---|---|
| $`(a,b)`$ | $`\tau`$ | $`\rho`$ |
| $`(u,v)`$ | $`\tau`$ | $`\sigma`$ |
| $`(a,v)`$ | $`\rho`$ | $`\tau`$ |
| $`(u,b)`$ | $`\sigma`$ | $`\tau`$ |

All other facts stay fixed. Endpoints match because $a,u$ agree in every one-vertex fact and so do $b,v$. In particular diagonal binary values do not change. Check the following invariants.

1. Every new ordered diagram has already occurred, so every universal test is preserved. Each affected vertex loses one incident copy of $`\tau`$ and gains one in the same role. Both remaining diagrams are silent. Thus the counts of outgoing $`W_q`$ facts are unchanged at **each vertex**, including the diagonal. The same is true for the incoming and outgoing designated degrees, the root tests and the step 2 counts by colour. No argument requires arbitrary ordinary edges to be silent in the sense of being absent.
2. In $T$ the root path now goes through $a$, crosses to $v$, goes around the old cycle to $u$ and crosses back to $b$. This adds exactly the cycle vertices to the root path. For a shared cycle the second relation performs the same operation, in reverse if necessary. For a private edge all four edited pairs lack the other designated relation before and after, so that relation stays fixed.
3. No root path loses vertices. For types carrying designated adjacencies, all earlier required occurrences outside the removed edges survive. The removed type and its inverse have replacements on **all** of their required root paths by item 2. Thus the joint existence condition persists. In particular it is unnecessary to keep a previously guessed cut fixed during repair.

Each step strictly decreases the total number of cycles. At termination all designated relations are actual spanning successors. By step 1 the reduct satisfies the original sentence. No operation added, deleted or identified any vertices. The argument does not handle a third distinguished successor by the same case split. Two other relations could split the edges of a cycle between them.

## Consequence for exact spectra

Apply [Kopczyński and Tan, Theorem 2.1 and Corollary 2.2, arXiv v4, p. 4](https://arxiv.org/pdf/1304.0829v4#page=4) to the **ordinary** sentence with all extra predicates. Their construction gives an effective Presburger definition of its spectrum. Existential choice of interpretations of the extra symbols comes for free in the definition of a spectrum. Intersect with the positive integers and handle zero separately. This proves effective ultimate periodicity for one or two designated successors with arbitrary additional unary and binary relations. All counting bounds here are fixed numerals in the input sentence. No spectrum theorem for a relation already semantically constrained to be a successor has been assumed.
