# The full-board conclusion follows from prior results

[Empty-row lower bound](restriction.md) · [Exact polynomial checks](pivot.py) · [Pivot identities](Pivot.lean)

**Attribution.** Exponential total support for the full functional board follows by combining [Braulov, Filmus and Smal, Lemma 3.1(a)](https://arxiv.org/pdf/2612.37676v1#page=10) with [Mikša and Nordström, JACM 2024, Theorem 5.8](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38). Their Corollary 3.2 illustrates the passage for unweighted Hitting. We use the lemma on a polynomial with arbitrary real coefficients and spell out the composition. We claim no priority for that consequence. This route charges **all** terms. A small empty-row list with arbitrarily many pair terms would escape its size comparison. The [separate argument](restriction.md) addresses that stronger question.

## Restrict to an expander

Suppose $J$ distinct literal masks with real coefficients give one on the full $`2n`$ by $n$ cube. First choose a six-neighbor graph on **all** $`2n`$ rows and $n$ holes, with unique-neighbor expansion at least two up to $`\lfloor n/32768\rfloor`$ rows. The counting proof in [the graph construction](restriction.md) applies with $`a=2n`$ and $`r=n`$. Set every cell outside the graph to zero. A source requiring an excluded mark dies. Empty-row sources become the products of the negatives on their six neighbors. Remaining refinements still have either literal sign. Merge identical masks, deleting zero coefficients. The result has at most $J$ terms on $`v=12n`$ variables. No symmetry or coefficient bound is needed.

For each edge $e$ let $`X_e`$ represent a mark and $`Y_e`$ its absence, now two *formal* variables. Each surviving mask gives a multilinear monomial $`M_i`$ never divisible by $`X_eY_e`$. Let

```math
P=\sum_i c_i M_i-1,\qquad \sigma=|\mathrm{supp}(P)|\le J+1 .
```

The polynomial vanishes at all complementary Boolean pairs. There is a difference between this statement and formal equality. Even the two terms $`X_e+Y_e`$ need the complementarity relation to equal one formally. Expanding all $`Y_e=1-X_e`$ at once could cost exponentially many monomials in one term.

## Price of formalization

Here is a weaker quadratic count using the pivot of [Braulov, Filmus and Smal, §3](https://arxiv.org/pdf/2612.37676v1#page=10). It avoids any reliance on binary length or a rationality assumption. Write $P$ as a sum of at most $`\sigma^2`$ scalar monomial multiples of $`X_e+Y_e-1`$. Each multiplier omits that pair, uses at most one literal per other pair and has no repeated variables.

Induct on the number of variable pairs. With no variables, vanishing makes the constant zero. At the next pair $`x,y`$ write $`P=A+yB+xC`$ with all three polynomials independent of $`x,y`$. Both $`A+B`$ and $`A+C`$ vanish at valid assignments of the remaining pairs. Choose the sparsest of $`A,B,C`$ and use its line below, writing $`U=x+y-1`$.

```math
\begin{aligned}
P&=-AU+y(A+B)+x(A+C),\\[0pt]
P&=BU+(A+B)+x(C-B),\\[0pt]
P&=CU+(A+C)+y(B-C).
\end{aligned} \qquad (4)
```

Expand the first product directly and recurse on the two smaller vanishing polynomials, restoring any displayed outer literal. If the sparsities are $`i\le j\le k`$ then $`\sigma=i+j+k`$, and the recursive calls have sparsities at most $`i+j`$ and $`i+k`$ in some order. The total is bounded by

```math
i+(i+j)^2+(i+k)^2\le(i+j+k)^2,
```

since $`2jk\ge i^2+i`$ for nonnegative integers in this order. This proves the required version over every field. The auxiliary polynomials are used only to infer the formal lower bound. There is no extension of the board being tested.

## From monomial multiples to PCR lines

Use polynomial calculus resolution (PCR) as in [Definition 2.2 and (2.2)–(2.3)](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=6). In that convention the unbarred variable encodes **false** by one. Thus its unbarred coordinate here is $`Y_e`$ and the barred coordinate is $`X_e`$. A row clause gives $`\prod_{e\text{ in row}}Y_e`$, and each hole or functionality clause gives $`X_e X_f`$ on the two conflicting edges. Each $`M_i`$ is formally divisible by such an axiom. The additional relations $`X_e+Y_e-1`$ are allowed PCR axioms.

Derive each $`c_i M_i`$ from its axiom by successive multiplications by variables and one scaling. Do the same for the complementarity multiples with opposite signs. The formal sum is now one. Each of at most $`K=J+(J+1)^2`$ summands costs $`O(v+1)`$ monomial occurrences, since individual derivation lines have at most three monomials. Sum them in a balanced binary tree. At each level at most $`3K`$ monomials occur, counting repetitions. Using the **restricted** support in place of $J$ throughout the construction bounds the logarithm of its summand count by $`O(v+1)`$, because there are at most $`3^v`$ masks. Thus this yields a PCR proof of size

```math
O\big((v+1)(J+1)^2\big). \qquad (5)
```

Degree is at most $v$. This conversion uses polynomially many field operations by the same squares bound on each recursion level. For rational input, each intermediate coefficient in a pivot subproblem is a signed sum of original coefficients coming from disjoint input monomials in that subproblem. Reuse across calls is allowed. A common input denominator suffices throughout, with a further $`O(\log(K+1))`$ bits of growth from summation. Equation (5) measures PCR monomial occurrences regardless of coefficient size.

By the size conclusion of Theorem 5.8, every such PCR proof on this bounded-degree graph costs $`\exp(\Omega(n))`$. This forces $`J=\exp(\Omega(n))`$ as claimed. The [earlier preprint, Theorem 4.9](https://arxiv.org/pdf/1505.01358#page=20), contains the corresponding graph result. In the journal version Theorem 5.9 alone concerns $`n+1`$ rows. Adding rows also adds available sources, so that special case alone would not justify this step. The number of rows here remains a fixed multiple of the number of holes in the graph theorem.

## Which prior bounds are comparable

* [The parallel full-list calculation](../ge-primal-actions/arbitrary.md) at `83395b406d5b1e3b5216fb8df6889cfbe5b199fb` gives this same consequence throughout the interval from one surplus row to twice as many rows as holes, using eight neighbors and reduction to rationals. I found that published comparison after committing the six-neighbor deduction here at `81f5628f9a64bb2257017613c3aa3fefc2478b87`. This overlap does not provide independent review. The two arguments both pay for every term.
* [CslibFrontier's restriction theorem](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/PolynomialCalculus/FunctionalPigeonholeSize.html) records the graph-to-complete PCR size implication with arbitrary row and hole counts and a supplied boundary expander. [The hitting certificate declarations](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/Hitting/Certificate.html) document the two components of the static conversion. These are prior leads. The local Lean check concerns (4) and the integer count.
* [The algebraic size–degree comparison](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/FunctionalPigeonhole/SizeDegree.html) concerns polynomial calculus with row sums. The [two-presentation simulation](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/FunctionalPigeonhole/Simulation.html) uses formal twins. A lower bound counting only positive-variable monomials does not automatically price one negative cube. Our argument matches the graphical **product** clauses and both literal signs directly.
* The [2026 preprint](https://arxiv.org/abs/2612.37676) measures weighted rational proofs in bits and also studies unary signs and bijective matching. We use just the formalization step. The present identity has no onto clauses, has unrestricted real coefficients for the lower bound and charges support after merging. Neither the proof above nor a PCR size bound implies a real absolute mass lower bound of the same order.
