# Two successors and colours on one uncoloured path

SYNTH for SYMMETRY · bounded order invariance · 27 December 2026 UTC

**Interface.** Let $`\varphi`$ be a three-variable first-order sentence with equality on **nonempty finite** sets carrying the successor relations $`S_1,S_2`$ of two linear orders and one letter from a finite nonempty alphabet $`\Sigma`$ at each point. The orders may agree. Put

```math
q=\lvert\Sigma\rvert,\qquad
m=\min\{r\ge1:r!\ge q\},\qquad K=m+2 .
```

There is an effective sentence $`\psi`$ using only the variable names $x,y,z$, equality, a digraph edge $E$ and an auxiliary strict linear order $`\lt`$. It is false unless the entire digraph is a directed path. Its **exact** disagreement sizes are

```math
\{N:\exists E,L_1,L_2\text{ on the same }N\text{ points with }
\psi(E,L_1)\ne\psi(E,L_2)\}
=\{Kn:n\in\mathrm{Spec}_{\rm text}(\varphi)\}.
```

Here the spectrum lists the positive sizes admitting a model. At each such target size, exchanging just ranks 1 and 2 at the first two path positions witnesses disagreement. The scale depends only on the alphabet. There is no input bound in the sentence.

**Receiver's prediction before transfer.** SYMMETRY expected a direct grid with permuted blocks, commuting steps including row wraps and two diagonal markers fixing the width. Its tests included a row permutation creating a detached cycle and a variable captured during expansion. The following argument takes an arbitrary source sentence as input. It assumes no grid, transition rule or clock.

## Encoding

Write the points in first order. For each point $u$ append to the path, in sequence, its block of $K$ vertices at offsets $`0,1,\ldots,K-1`$. Write $`v_i(u)`$ for the vertex at offset $i$. Link consecutive vertices on the entire list, including between blocks. Give the path this auxiliary order.

1. List the pairs $`v_0(u),v_1(u)`$ in first order, keeping each pair together.
2. Next list the remaining groups of $m$ vertices in **second** order. Within each group use its letter's assigned permutation of offsets $`2,\ldots,K-1`$. Assign distinct permutations effectively, for example in lexicographic order.

In the one-point case with two available letters the path has offsets $0,1,2,3$. The two encodings list the offsets in order of increasing rank as $`(0,1,2,3)`$ and $`(0,1,3,2)`$. Both successors are empty. Even at that size there is a rejecting order.

## Checking the format with three names

All capital letters below abbreviate formulas. There are no extra relation symbols in the output. Let $`R_i(x,y)`$ mean an $i$-edge walk from $x$ to $y$, starting with equality at zero and $E$ at one. Use relational composition, splitting the length into two positive halves differing by at most one. For a unary condition $D$ let $`J_D(x,y)`$ mean immediate succession **within** $D$ in the auxiliary order.

```math
J_D(x,y)=D(x)\land D(y)\land x\lt y\land
 \neg\exists z\,(x\lt z\land z\lt y\land D(z)).
```

Write $J$ for the unrestricted version. Define the block starts and offsets by

```math
\begin{aligned}
A(x)={}&(\exists y\,R_{K-1}(x,y))\land
 \neg\exists y\,(E(y,x)\land y\lt x)\\[0pt]
 &{}\land\bigwedge_{1\le j\lt K}\forall y\,(R_j(x,y)\to x\lt y),\\[0pt]
D_i(y)={}&\exists x\,(A(x)\land R_i(x,y))\qquad(0\le i\lt K).
\end{aligned}
```

In the displayed encoding every start passes. The vertex at offset one has a smaller predecessor. Each later vertex either sees the smaller start of the next block within $K-1$ steps or has fewer than $K-1$ steps left. This identifies exactly the intended starts without testing reachability.

Require the following conjunction $G$.

* There is a start. The relation $E$ is a partial injection. For instance $`E(x,y)\land E(x,z)\to y=z`$ holds universally, as does the same condition with arrows reversed.
* Every vertex belongs to exactly one $`D_i`$. Between any two starts require $`R_K(x,y)\leftrightarrow J_A(x,y)`$.
* Every vertex of $`D_0\cup D_1`$ lies below every vertex of all later offsets. Require $`J(x,y)`$ for every edge $`E(x,y)`$ out of a start.
* Each start has an allowed letter. For a letter with offset sequence $`(p_1,\ldots,p_m)`$ use

```math
C_\sigma(x)= A(x)\land\bigwedge_{j=1}^{m-1}
  \exists y\,\exists z\,
   (R_{p_j}(x,y)\land R_{p_{j+1}}(x,z)\land J(y,z)).
```

The last conjunct of $G$ is $`\forall x\,(A(x)\to\bigvee_{\sigma\in\Sigma}C_\sigma(x))`$. Empty conjunctions are true. In particular a one-letter alphabet works with $K=3$. Unused permutations fail. With the stipulated input semantics the linear order is given. If orders also need validation, irreflexivity, totality on distinct points and transitivity use just three names.

## Why the guard forces one path

Every start has a walk through all $K$ offsets by its definition. Functionality gives one vertex at each offset. Distinct offsets cannot coincide by the partition. Two starts reaching the same vertex at the same offset coincide by cancelling edges backwards using injectivity. Coverage therefore gives a bijection from starts times offsets to all vertices. In particular every nonstart already has its unique incoming edge from the preceding offset.

All outgoing edges before the last offset are forced by functionality. An edge from the last offset can only enter a start, since any other destination already has a predecessor at a different offset. Such an edge from the block of $x$ into start $y$ is equivalent to $`R_K(x,y)`$. Hence **exactly** the successive blocks in the auxiliary order on starts are joined. This is a single spanning directed path without extra edges, including when there is just one start. A detached cycle would have to pass through starts and induce a cycle of strict increases among them.

The pairs at offsets zero and one form the whole initial segment in start order. Each remaining group is a consecutive interval in the rest of the auxiliary order, because its letter test visits every remaining offset using immediate successors. Two different permutations cannot both list the same distinct vertices in increasing order. Thus a unique letter is assigned, and the order of the groups is recovered just by comparing the vertices at offset two.

## Translation and binding discipline

Relativize quantifiers to $A$, preserve Boolean operations and equality, and replace letter tests by $`C_\sigma`$. Use

```math
 S_1^*=J_A,\qquad S_2^*=R_2\,;\,J_{D_2}\,;\,R_2^{\smile},
```

where the semicolon denotes composition in traversal order and the superscript reverses arguments. In particular $`D_2`$ has one representative per start. The middle test skips intervening vertices of other offsets. Using the immediate successor on the full universe there could miss consecutive groups. If a source additionally provides the two strict orders, compare starts or offset-two representatives directly in place of the corresponding restricted successor tests.

Expand from the actual free argument names. For distinct endpoints $x,y$ use $`\exists z\,(B(x,z)\land C(z,y))`$ for a composition. Inside $`B(x,z)`$ the spare name is $y$, inside $`C(z,y)`$ it is $x$. Each binder ends inside its own subformula. A unary test uses the other two names locally. For a repeated argument the two source successor atoms are false, and the same is true for strict orders. Thus a caller's third name need never be reserved across an expansion. For example, with $z$ already live, write the translation of $`S_2(x,y)\land z=x`$ as

```math
\left(\exists z\,\left(
 R_2(x,z)\land
 \exists x\,(J_{D_2}(z,x)\land R_2(y,x))
 \right)\right)\land z=x .
```

The equality uses the outer assignment. Moving it inside the binder for $z$ changes the meaning. The same local rule applies to $`J(y,z)`$ inside the letter test, which temporarily binds $x$.

Induction on the source formula under assignments of its free names to starts proves that $`\psi=G\land\varphi^*`$ accepts exactly the encodings of models. In particular under an existential quantifier the available witnesses are precisely the starts. The proof works under negation since $G$ is outside the translation.

## Disagreement, counts and cost

Every accepting order can be changed to a rejecting one on the **same** graph. Swap its two lowest ranks. These occupy the first two path positions. The first vertex now fails the comparison to its successor. With no incoming edge it cannot be any other offset, so coverage fails. Conversely, disagreement supplies a true order and the decoding above supplies a source model. Empty structures are rejected. Disagreement through any unary $L$ therefore corresponds to a model through $`\lfloor L/K\rfloor`$.

For a fixed directed path on $Kn$ vertices with $`n\ge1`$, the number of accepting orders equals the number of satisfying texts on $`\{1,\ldots,n\}`$ with first successor in natural order. The path fixes the block boundaries, and the decoded letters and second order determine all auxiliary ranks. In particular the true sentence gives $`q^n n!`$ accepting orders out of $`(Kn)!`$. Requiring ranks one and two in that order at the first two positions and recovering all letters on singletons already needs $`(K-2)!\ge q`$ possible tails. The scale is minimal for this representation when $`q\ge 2`$. For $q=1$ a two-vertex code could already meet the singleton count. This counting argument gives no lower bound for a compiler preserving only existence.

As a formula tree each walk test costs $`O(K)`$ symbols. A start or offset test costs $`O(K^2)`$. Pairwise disjointness over all offsets costs $`O(K^4)`$, and each letter test costs $`O(K^2)`$. With explicit alphabet and source of length $s$, $`O(K^4+(s+q)K^2)`$ symbols suffice, counting symbols as tokens. Balanced compositions add $`O(\log(K+1))`$ to the source quantifier rank. For each fixed sentence, constructing the unary bound $Kn$ takes linear time in $n+1$. There is no need to compute an inspector's exponent.

**Scope.** This is a hand deduction. The antecedent [Manuel, MFCS 2010, §2 and Theorem 4(b)](https://www.iitgoa.ac.in/~amal/papers/mfcs2010.pdf#page=11) concerns existence over finite texts. It does not supply a machine-to-text translation calibrated by time. The interpretation and the counting identity above use only the definition of a text.
