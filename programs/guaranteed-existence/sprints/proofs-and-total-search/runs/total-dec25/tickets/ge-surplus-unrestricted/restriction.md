# Exponential empty-row support without a degree cap

[Surplus obligation](../../../../../../OBLIGATIONS.md) · [Exact checks](restriction.py) · [Two formal lemmas](Matching.lean)

**Claim.** On the Boolean $`2n`$ by $n$ board, even an identity required only on **partial matchings** needs $`\exp(\Omega(n))`$ distinct empty-row refinements. This holds over every field, in particular for arbitrary real coefficients. There is no bound on degree, peak coefficient or precision, and no symmetry assumption.

A partial matching is a set of marks with at most one mark per row and per hole. Write $`E_i`$ for the conjunction forcing every cell in row $i$ to zero. The claim concerns a finite list representing one exactly by terms of the form

```math
E_i\prod_{e\in P}x_e\prod_{e\in N'}(1-x_e). \qquad (1)
```

Use disjoint sets of positive and negative cells off the source row, remove repeats and contradictions, and charge one per distinct nonzero term after merging. If several rows are forced empty, choose one as source. For a proof on the full cube also allowing arbitrary refinements of a same-hole collision or a within-row pair, all pair terms vanish on partial matchings. Consequently (1) alone must already have exponential support, regardless of what is spent on the other two families. The proof tests the same list on every board and introduces no proof variables.

## Why the earlier deletion needs replacing

In [the linear-cap argument (10)](../ge-surplus-degree/support.md) at `862fa2450a5757a409f13fe3e07500c0e1ce6c72` the live holes are fixed, and the other holes are filled by a random injection. Take all cells of the live holes as extra negatives off a source row. That mask survives whenever the source row is undeleted, with probability at least $`3/4`$. Every live hole can then be matched to a different remaining row off the source. This defeats the small probability estimate without the degree cap.

Instead, plant a sparse hard graph together with isolated marks, then randomly relabel **both** sides. A single statistic charges fixed cells that remain usable against negative cells hit by the planted marks.

## The graph and the imported degree statement

Let $`q=\lfloor n/2\rfloor`$, $`r=n-q`$, $`a=2n-q`$ and $`s=\lfloor r/32768\rfloor`$. Use a graph $G$ on $`a\le3r`$ rows and $r$ holes, with six neighbors per row. Choose it so that every set of $k$ rows for $`1\le k\le s`$ has at least $`2k`$ neighbors touched by just one of these rows.

For existence, choose independent uniform six-subsets of the holes. The chance some $k$ rows have their neighbors in at most $`4k`$ holes is bounded by

```math
\binom ak\binom r{4k}(4k/r)^{6k}
\le (48e^5 k/r)^k\le (1/4)^k.
```

The first inequality in the display uses $`\binom uv\le(eu/v)^v`$. Sampling without replacement in one row only lowers the containment probability. Summing over $k$ gives less than one. More than $`4k`$ neighbors among $`6k`$ incidences implies more than $`2k`$ unique neighbors by counting multiplicities. We use only sufficiently large $n$.

Apply [Mikša and Nordström, JACM 2024, Theorem 5.8, pages 37:38–39](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=38). On an $`(s,\delta)`$ boundary expander of left degree bounded by $d$, any polynomial calculus refutation of the functional graph pigeonhole clauses needs degree strictly greater than $`\delta s/(2d)`$. Here this is **strictly greater than $`s/6`$**. Their graph formula uses clauses (3.7a)–(3.7c), with no requirement to fill every hole. We invoke the degree part alone.

In mark variables, the polynomials are the product of the six negative literals for each row and the positive products for incompatible pairs of edges. In [their convention (2.2) and Definition 2.2](https://jakobnordstrom.se/docs/publications/GeneralizedMethodPCdegree_JACM.pdf#page=6) true is encoded by zero. Substituting $`x_e=1-y_e`$ for their variable $`y_e`$ gives their polynomials. A step multiplying by $`x_e`$ becomes a multiplication by $`y_e`$ and a subtraction from the parent. Degrees are preserved as upper bounds over all fields. There is no assertion here about preserving expanded monomial counts in that substitution.

## Degree needed from one surviving mask

Fix $q$ isolated ones on disjoint rows and holes, leave exactly the edges of $G$ free on the remaining rectangle and set all other cells to zero. Every partial matching on $G$ extends to a partial matching of the full board. This remains true after any row and hole relabeling. Let $H$ denote the resulting free graph, and $I$ the set of isolated ones. Write $W$ for the set of **all** fixed cells of a term (1), $N$ for all its negatives including the source row, and $`\nu`$ for maximum matching size. Put

```math
w=\nu(H\cap W).
```

If a term survives, its source row remains free of planted ones. In the residual multiplier off that row expand each negative literal. Discard every monomial whose support is not a matching, since it vanishes throughout the test domain. Each kept monomial has degree at most $w$. Multiply these by the residual empty-row polynomial of degree six. The product is multilinear because the multiplier omits the source row.

Suppose all surviving terms have $`w+6\le s/6`$. Let $F$ be one minus the sum of these new products with their given coefficients. This is multilinear of degree at most $`s/6`$, and vanishes at every partial matching. If $`f_T`$ is its coefficient on the positive monomial indexed by $T$, evaluation on any matching $A$ gives

```math
0=\sum_{T\subseteq A} f_T.
```

By induction over subsets $`f_A=0`$ for every matching, including the empty one. Each remaining monomial contains a conflicting pair and is a multiple of its graph axiom. Therefore the row products and these residual pair multiples give a **formal** refutation of degree at most $`s/6`$. To derive it, multiply each source by the indicated extra variables one at a time and take linear combinations. There is no need to derive any of the high-degree terms that were discarded, since correctness of the new formal sum follows from the coefficient calculation. This contradicts Theorem 5.8. Thus for **every** placement at least one surviving term has

```math
w\gt s/6-6 . \qquad (2)
```

## One probability estimate for all densities

Fix the graph and isolated marks in advance. Permute the $`2n`$ row labels and the $n$ hole labels independently and uniformly. No choice depends on the terms. Ignore terms whose positive part is not a matching, which vanish on the test domain before any restriction. For every other term $`|P|\le n`$. With $`L=30`$ define

```math
Y=\nu(H\cap W)-L|I\cap N|.
```

The marginal probability for each fixed cell to be free is $`6a/(2n^2)`$ and for it to be a planted one is $`q/(2n^2)`$. Since $`q\ge n/3`$ and $`6a\le Lq`$ for $`n\ge3`$,

```math
\mathbb E Y
 \le \frac{6a(|P|+|N|)-Lq|N|}{2n^2}
 \le 6. \qquad (3)
```

The first inequality bounds matching size by edge count. This works even when $`|N|`$ is quadratic. Survival forces $`I\cap N`$ empty, so the term required by (2) also has $`Y\gt s/6-6`$.

Swapping two row labels changes the first summand in $Y$ by at most two. Discard the at most two edges of a maximizing matching meeting those rows and use the same argument with the placements reversed. The second count changes by at most two since $I$ is a matching. The same proof applies to a swap of holes, without any bound on right degrees. Thus the change in $Y$ is at most $`B=2(1+L)=62`$.

Expose the two permutations one label at a time. Swapping the names of two candidate next labels couples the conditional completions, so the conditional expectation process has at most $`3n`$ increments, each of conditional mean zero and absolute value at most $B$. For each such increment $Z$ convexity between the endpoints gives conditional exponential moment at most $`\cosh(tB)\le\exp(t^2B^2/2)`$ for $`t\gt0`$. Iterating and applying Markov's inequality with $`t=u/(3nB^2)`$ gives

```math
\Pr[Y-\mathbb E Y\ge u]\le
 \exp\left(-\frac{u^2}{6n B^2}\right).
```

For sufficiently large $n$, $`s/6-12\ge n/(24\cdot32768)`$. By (2)–(3) one specified term supplies the needed surviving degree with probability at most $`\exp(-c n)`$ for $`c=1/(6B^2(24\cdot32768)^2)`$. A union bound over the distinct terms, whose events must cover every placement, proves the claim.

**Control.** Without the planted ones the all-negative full-board mask always survives and contains every free edge. Its matching size is at least $s$ because the expansion property provides a matching on any $s$ rows by Hall's criterion. Thus sparse free edges alone would not give the required tail. Dropping exactness itself has a stronger effect. The sum of the $`2n`$ bare empty rows is at least one on every partial matching, and the sum of all bare violations covers the whole Boolean cube. Both inequalities have polynomial support.
