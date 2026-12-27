# A two-variable comparison that survives counting

Let $E$ be a digraph edge and let $S$ be the auxiliary successor of a linear order, without an edge from last to first. Even with standard counting quantifiers, two-variable sentences have a single bounded inspector polynomial for each fixed sentence. This works on arbitrary digraphs and also when the inspector compares only directed spanning paths. The latter version allows any truth values off paths.

## Keep the two restrictions separate

On all digraphs, a promise that the **sentence** is false off paths makes it safe to ignore nonpaths. A promise on the **inputs** may have no such implication. For instance

```math
(\exists x\,E(x,x))\land\exists x\exists y\,(E(x,y)\land S(x,y))
```

is false on every path but changes with the traversal on two vertices with just a loop and one directed edge between distinct vertices. Even when the stronger support condition holds, there is no upper bound on true model sizes for each formula. The sentence

```math
(\exists x\,x=x)\land\forall x\forall y\,(E(x,y)\leftrightarrow S(x,y))
```

is true on a suitable expansion of paths of every positive size. This defeats the proposed reuse of the [strict-order chord bound](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/two.md). The successor atom can now single out the very edge one might try to duplicate.

## Express two evaluations with one auxiliary successor

For every fixed $E$ the linear orders on its carrier are connected by exchanges of neighboring ranks. If two evaluations differ, there is a true-to-false adjacent exchange at that same size, by walking from a true order to a false one. Use this only in the external satisfiability test. The input sentence has no extra predicates.

Introduce fresh unary singletons $`A,B`$ marking $`a,b`$, require $`S(a,b)`$ via $`\exists x\exists y\,(A(x)\land B(y)\land S(x,y))`$, and define

```math
P(x)\leftrightarrow\exists y\,(S(x,y)\land A(y)),\qquad
Q(x)\leftrightarrow\exists y\,(B(y)\land S(y,x)).
```

Universally close these definitions and use $`U=A\cup B`$ as shorthand. In the second evaluation replace every successor atom by

```math
\begin{aligned}
S'(x,y)\ \longleftrightarrow\ &
(S(x,y)\land\neg U(x)\land\neg U(y))\\[0pt]
&\lor(P(x)\land B(y))\lor(B(x)\land A(y))\lor(A(x)\land Q(y)).
\end{aligned}
```

This keeps all edges disjoint from the pair, reverses the edge between them and reconnects the two possible outside neighbors. If either is missing its marker is empty. The replacement is quantifier-free in the expanded signature and works for any arguments, including equal ones. Thus it preserves the two-variable bound and works under counting quantifiers. [Swap.lean](Swap.lean) proves the replacement equivalent pointwise to conjugating $S$ by the exchange. This is the adjacent-exchange method of [Bednarczyk, Kojelis and Szymański, Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=9) specialized to successors and using unary markers in the test.

Consequently, with the marker requirements, the sentence $`\theta(E,S)\land\neg\theta(E,S')`$ has a model at a given size iff the original sentence has a disagreement there. The same graph and all original vertices occur in both evaluations. The test is an effective finite sentence with no cardinality change. Only the two-variable syntax and the counting quantifiers present in the source are needed for this part, since singletonhood itself uses just two names.

## Apply the finite satisfiability theorems

* For ordinary $`\mathrm{FO}^2`$ on all graphs, [Zeume and Harwath, Theorem 13](https://informatik.rub.de/wp-content/uploads/Zeume/ZeumeH2016-fo2invariant.pdf#page=10) already give global decidability for successor-invariance. We use just the decision guarantee.
* For ordinary $`\mathrm{FO}^2`$ on paths, $E$ and $S$ are two genuine successors. The preceding test only adds unary predicates. Use [Figueira, Theorem 1](https://arxiv.org/pdf/1204.2495v3#page=3) for finite satisfiability. Unary sets can equivalently be represented by one letter recording their membership vector.
* For $`\mathrm{C}^2`$, use [Charatonik, Guskov, Pratt-Hartmann and Witkowski, Theorem 1](https://easychair.org/publications/paper/f6fB/download#page=2). This is finite satisfiability of two-variable logic with counting, one or two independent forest relations and arbitrary additional unary and binary predicates. A [forest in that theorem](https://easychair.org/publications/paper/f6fB/download#page=4) has at most one predecessor per point and no infinite chain of predecessors. To require that a distinguished forest $T$ be a successor, add

```math
(\exists^{=1}x\,\neg\exists y\,T(y,x))
\land
(\forall x\,\exists^{\le1}y\,T(x,y)).
```

Every vertex is reached from a root in a finite forest. There is now exactly one root and there is no branching. This is one spanning directed path, and conversely every nonempty successor satisfies the requirements. Missing the forest premise would allow extra cycles. On all digraphs constrain just $S$ in this manner and leave $E$ arbitrary. On paths constrain both $S$ and $E$. The adjacent exchange keeps the two-successor test inside the theorem even on paths with counting. Disagreement is impossible on the empty carrier.

This yields a single effective computation of the first failure size or a special value for no failure. Decide global existence of a disagreement on the chosen class. If it exists, enumerate sizes in increasing order and test the finitely many structures and orders until the first witness. Termination follows from the first answer. All this work is finite and depends only on the sentence. Compare the resulting threshold with the unary input in linear time. No efficiency in the description length is required.

An effective map to one such two-variable sentence per blank machine with an unbounded sequence of inclusive cutoffs would make eventual blank acceptance decidable by the global test. That contradicts the halting problem, by hardwiring an input and accepting on halt. This rules out that translation format even with counting. The existence of a general inspector for the three-variable inputs remains a different question.

## Boundary tests

[boundary.py](boundary.py) checks the replacement on each ordered pair and every neighboring exchange of the canonical traversals of sizes two through ten, 2,640 comparisons. It also tests what happens to the three-variable [direct grid](direct.md) if one supplies a raw binary relation in place of a genuine $S$. On a legitimate zero-step block plus the spurious loop block, take the auxiliary path on the first block and a disjoint auxiliary cycle in offset order on the second. The relation is a partial injection with one source and one sink. Now $C$ is a loop on the extra start and both shift tests pass. All direct clauses hold. With a genuine successor putting the extra block last, the endpoint test rejects as proved. This is a counterexample to weakening the auxiliary input convention. It does not affect path support on arbitrary $E$ under genuine $S$.
