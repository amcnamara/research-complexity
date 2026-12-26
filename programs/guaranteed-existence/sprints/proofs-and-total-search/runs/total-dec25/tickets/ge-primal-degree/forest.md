# Symmetrized forests at the minimum ordering degree

A forest produced by the [chain map](chains.md) at `4d5c3abc1420e8e14105880657d43e874d532501` may contain no violation. We need a way to price these outputs without introducing a degree excess. The price here is high. It will be used only for the rare cases in which the cheaper triangle expansion is unavailable.

On $m$ labels let $`\mathcal A`$ denote the uniform average over their permutations, acting by relabeling. For a forest $W$ whose components are trees directed out of their roots, write $e$ for its edge count. Treat it as the product of the indicated literals. Then

```math
\mathcal A W=c+\sum_U a_U U,\qquad
0\le c\le1,\qquad
\sum_U |a_U|\le 2m H_m,\qquad
H_m=2(3m)^{\lceil\log_2 m\rceil}. \qquad (6)
```

Each $U$ is a literal conjunction containing a directed triangle and fixing at most $`e+1\le m`$ comparisons. This works with the same averaging operator on **every** term. The constant is the probability of the forest requirements under a uniform total order.

## A coarse direct expansion

Write $`s_i(A)=\prod_{j\in A\setminus\{i\}} x_{ij}`$ and $`F(A)=1-\sum_{i\in A}s_i(A)`$ for a nonempty set $A$. Every $`F(A)`$ on at most $m$ labels has a signed unit expansion in triangle terms of degree at most $`|A|`$ with at most $`H_m`$ occurrences. To see this use [the checked split](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7`, expanding its differences directly. For nonempty disjoint blocks $A,R$,

```math
F(A\cup R)=F(R)
+\sum_{i\in A}s_i(A)\big(F(R+i)-F(R)\big)
+\sum_{j\in R}s_j(R)F(A+j). \qquad (7)
```

Here and below $`R+i`$ means adjoining a single fresh label. The difference in parentheses is $`\sum_{j\in R}s_j(R)x_{ij}-s_i(R+i)`$. The cross product cancels the corresponding product in the last sum, leaving exactly the global expression. The multiplier fixes one fewer pair than its block size, so even a child using the other block and one new label respects the degree cap.

Use the zero list through size two and the two triangle orientations at size three. For size $`s\ge4`$ split as evenly as possible. There are at most $`3s`$ children counting signs and repetitions. The size minus two becomes at most $`\lceil(s-2)/2\rceil`$, so the depth is at most $`\lceil\log_2 m\rceil`$. This gives the bound in (6). It is intentionally coarser than [the insertion count](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937`.

## Pruning a star of leaves

Pick a vertex $j$ of positive outdegree whose children are all leaves. Write $D$ for $j$ and its children. First suppose $j$ has parent $i$. The forest factors as

```math
W=R\,x_{ij}s_j(D)
```

where $R$ has no edge touching $D$. While $j$ was specified, averaging makes the choice of any label of $D$ as its root equivalent. Therefore

```math
\begin{aligned}
|D|\,\mathcal A W
&=\mathcal A\left[R\sum_{v\in D}x_{iv}s_v(D)\right]\\[0pt]
&=\mathcal A[R\,s_i(D+i)]
  +\mathcal A[R(F(D+i)-F(D))]. \qquad (8)
\end{aligned}
```

The second equality follows by expanding the two deficits. In the first term all of $D$ has become leaves of $i$. The number of positive-outdegree vertices has decreased by one. For the correction use (7) on each deficit. The multiplier $R$ has $`e-|D|`$ pairs and the child uses at most $`|D|+1`$. Thus the correction has degree at most $`e+1`$, even for a spanning tree. The occurrence mass before averaging is at most $`2H_m`$.

If $j$ has no parent, $`W=R s_j(D)`$ and the same calculation gives

```math
|D|\,\mathcal A W=\mathcal A R-\mathcal A[R F(D)]. \qquad (9)
```

Here $R$ has $`e-|D|+1`$ pairs. Again the correction uses at most $`e+1`$. In either case the remaining forest has at most $e$ edges and one fewer vertex of positive outdegree. The same operator $`\mathcal A`$ stays on it for the next step.

Divide by $`|D|`$ each time and repeat until only the empty product remains. This takes fewer than $m$ steps. None of the divisions or averages increases mass. This proves (6). Evaluation on a transitive tournament gives the stated constant. Its value can differ across input terms. When the input being represented vanishes on transitive tournaments **the sum** of the constants with the original coefficients is zero, provided the other terms are triangles. Dropping constants separately before checking their sum would be unjustified.

For rational accounting, all the steps on one forest use denominators dividing $`m!(m!)^m`$. Each $`|D|`$ divides $`m!`$ and every expanded correction has just one final permutation average. Before merging one may pay $`m!`$ copies of every correction in support. Symmetrization gives a statement about coefficient mass with no matching small support claim.

## Checks

[Prune.lean](Prune.lean) proves the two local identities and the finite averaging step given equality of sums under the different choices of root. That equality follows here by composing all permutations with a swap inside $D$. The graph induction and degree bounds are hand arguments.

[Exact replay](forest.py) first tests (7), then (6) by permutation counts on representatives of all tournament orbits. It tests all 3, 16, 125 and 1,296 labeled outforests on two through five vertices. It also applies the full character scan to a five-label deficit list with a literal-splitting cancellation across two overlapping rows. At cutoff one some characters are rejected. The individual constants after signed projection include $`-1/96`$ and $`1/240`$. Their weighted sum is zero. At cutoff two the individual constants are all zero. At both cutoffs the resulting triangle sum agrees pointwise on all 1,024 inputs and has support 300 and mass 22 after merging. No general optimality is inferred from these costs.
