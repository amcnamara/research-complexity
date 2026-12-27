# Two names on simple graphs and on paths

For ordinary first-order sentences with at most two variable names, **global** invariance under changing the auxiliary undirected adjacency is decidable. This holds separately on all finite simple graphs and on inputs restricted to undirected paths. It still holds with standard counting quantifiers. In particular there is a single algorithm for the bounded question, polynomial in the unary cutoff for each fixed sentence, on each domain.

## What the two domains mean

We compare $`\varphi(E,S)`$ with $`\varphi(E,S')`$ for the identical $E$ and identical carrier. Each auxiliary relation is the undirected adjacency of one linear order. The path-only question places no restriction on truth elsewhere. For example take

```math
(\forall x\forall y\,(E(x,y)\to S(x,y)))\land
(\exists x\forall y\,\neg E(x,y)).
```

It is invariant on paths, including a singleton. On three points with one edge and one isolated vertex it holds for four of the six traversals. If a sentence is guaranteed false for every nonpath, the two inspection questions do agree. Even with this guarantee true sizes may be unbounded. Consider the conjunction of nonemptiness with $`\forall x\forall y\,(E(x,y)\leftrightarrow S(x,y))`$.

## A finite satisfiability test

Write $`s(T)=T\cup T^{-1}`$ for symmetrization. All possible $S$ are exactly the $`s(T)`$ for directed linear successors $T$. Every nonempty undirected path $E$ likewise has a directed reading $D$ with $`s(D)=E`$. These are auxiliary choices for the **decision procedure**. The input formula has no access to the choices.

1. **All graphs.** Conjoin symmetry and irreflexivity of $E$ to the formula obtained by replacing $S$ with $`s(T)`$. This maintains the variable count. An inadmissible $E$ can no longer create a disagreement. Ordinary two-variable global decidability follows immediately from [Zeume and Harwath, LICS 2016, Theorem 13](https://informatik.rub.de/wp-content/uploads/Zeume/ZeumeH2016-fo2invariant.pdf#page=10). With counting, directly ask for two directed successors $`T,U`$, one shared simple graph $E$, and $`\varphi(E,s(T))\land\neg\varphi(E,s(U))`$. This uses two special binary relations with one further ordinary binary predicate.
2. **Path inputs.** Use $`s(D)`$ for the graph letter in **both** evaluations. Having already used one directed successor for the input path, we need only one more for the auxiliary traversals. This follows from the next exchange argument, which retains only additional unary predicates.

For fixed $E$ the lists of vertices are connected by exchanges of neighboring ranks, since a list can be sorted by such exchanges. If any answers differ, somewhere along a walk from a true to a false list is a true-to-false exchange. The fact that a list and its reverse always give the same answer does not change this argument.

Choose a true list with successor $T$ and mark adjacent points $`a,b`$ by unary singletons $`A,B`$. Singletonhood uses nonemptiness and $`\forall x\forall y\,((A(x)\land A(y))\to x=y)`$, and similarly for $B$. Require $`\exists x\exists y\,(A(x)\land B(y)\land T(x,y))`$. Use fresh unary predicates with definitions

```math
P(x)\leftrightarrow\exists y\,(T(x,y)\land A(y)),\qquad
Q(x)\leftrightarrow\exists y\,(B(y)\land T(y,x)).
```

Universally close the definitions. Put $`C=A\cup B`$. Use the following quantifier-free replacement for $`U(x,y)`$.

```math
\begin{aligned}
 &(T(x,y)\land\neg C(x)\land\neg C(y))\\[0pt]
 &\lor (P(x)\land B(y))\lor(B(x)\land A(y))\lor(A(x)\land Q(y)).
\end{aligned}
```

It retains the disjoint edges, reverses the central edge and reconnects the outside neighbors if present. Thus $U$ is precisely the successor after the exchange. Use $`\varphi(s(D),s(T))\land\neg\varphi(s(D),s(U))`$, expanding the two orientations of each auxiliary atom. This is valid under variable reuse, equality and counting. On two points the central edge alone reverses and symmetrization makes disagreement impossible. There is no exceptional small counterexample. This is the [adjacent exchange argument](https://arxiv.org/pdf/2610.20937v1#page=9) of Bednarczyk, Kojelis and Szymański, Observation 4.2, in the [directed control's marker formulation](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/control.md). Symmetrization is needed here for the input and both auxiliary relations.

For ordinary path inputs the final satisfiability problem has two genuine successors and unary letters, covered by [Figueira, Theorem 1](https://arxiv.org/pdf/1204.2495v3#page=3). Membership in the marker predicates can be stored in a single finite alphabet.

For **both counting cases** apply [Charatonik, Guskov, Pratt-Hartmann and Witkowski, LPAR 2018, Theorem 1](https://easychair.org/publications/paper/f6fB/download#page=2) on finite satisfiability of two-variable counting logic with two distinguished forests and additional ordinary predicates. For each distinguished forest $R$, directed parent to child, impose

```math
(\exists^{=1}x\,\neg\exists y\,R(y,x))\land
(\forall x\,\exists^{\le 1} y\,R(x,y)).
```

Every point has at most one parent and in a finite forest its chain of parents terminates. The unique root and outdegree bound make this a single spanning directed path. Every genuine successor satisfies these requirements. This proves the needed equivalence with the two-forest tests on nonempty structures. The empty structure has just one auxiliary order.

## Cost and consequence

Use the global decision first. If a failure exists, finite enumeration by increasing size on the chosen domain terminates at a least failure. This computation is charged once per invocation and is bounded by a constant depending on the sentence. A comparison with the inclusive unary bound then costs at most linear time in that bound. No practical estimate in the description length is claimed.

An effective map from each blank machine to one such two-variable sentence preserving eventual acceptance as existence of a disagreement would decide blank acceptance. This is impossible by hardwiring an input and accepting on halt. In particular the exact time-image construction cannot work with two names, even with counting. The conclusion concerns that translation format. It supplies no lower bound on unrestricted inspectors for the three-name family.
