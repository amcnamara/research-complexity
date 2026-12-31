# What adding the positive body can hide

**EXTRACT · Limit on the existence proof.** There is a change to any pair that defeats both [small projected diameter](existence.md) and the [edge list condition](edges.md) on **every** subsequent correlation face image. All existing simultaneous tightening witnesses can still be realized. This separates these sufficient criteria from the full extraction problem.

## 1. Cost and quantifiers

Given $`R=C_n+Q`$, set

```math
 Q'=Q+R=C_n+2Q,\qquad R'=2R=C_n+Q'.
```

The cost bounds are $`a+b`$ for $`Q'`$ using a product and $b$ for $`R'`$ by scaling the output. Thus the positive budget is unchanged. We charge up to $`a+2b`$ in total, which preserves polynomial size and counting order but need not preserve a strict finite cap on the combined budget. This is the [earlier padding operation](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-112327-outside-words.md#4-two-adverse-cases) at `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`.

Taking common exposed faces and linear images commutes with both identities, including any finite sequence. If the image of the target is $`C_j`$, $`j\ge1`$, the new negative body therefore contains $`C_j`$ as a Minkowski summand. Translations in the choice of target coordinates only translate the summands.

**Diameter.** The new negative body has full affine dimension. In signed edge coordinates the random vertex of $`C_j`$ given by independent uniform signs on the $`j+1`$ labels has zero mean and identity covariance by cancellation of distinct sign products. Project by any matrix of $r$ orthonormal rows. The mean squared distance between two independent images is $`2r`$, so the diameter of the projected new negative body is at least $`\sqrt{2r}`$ by fixing the other summand. This excludes (8) at every $`r\ge1`$.

## 2. Edge directions outside any allowed list span the whole space

Work in ordinary binary coordinates. Each nonzero $`p(x)`$ gives an edge from zero of $`C_j`$. Fix the zero bits to zero and force all remaining bits equal by penalizing squared differences. Exactly two words remain. An edge of a polytope survives as an edge direction after arbitrary addition. In the relatively open set of prices exposing that edge in its perpendicular hyperplane, avoid all vertex ties of the other term with difference nonparallel to the edge. The sum of the two faces is a nondegenerate segment in the same direction. This includes the one-dimensional case.

**Fraction of directions in a subspace.** For a linear subspace $V$ of codimension $`h\ge1`$ in dimension $`D_j=j(j+1)/2`$,

```math
 2^{-j}|\{x:p(x)\in V\}|\le(3/4)^{\lceil h/(2j)\rceil}.             \qquad (17)
```

Here is the elementary degree-two argument, using the [downward-closed evaluation basis](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/identified-inputs/ties.md#what-dimension-alone-gives) at the same revision. On the displayed set order all squarefree monomials by degree and then lexicographically on their incidence vectors. Retain columns greedily if linearly independent of earlier ones. The retained supports form a downset. Indeed, multiplying a dependence for an omitted monomial by a variable outside its support expresses the enlarged monomial by earlier ones, using binary idempotence. Lower degrees stay lower and lexicographic priority persists at equal degree. The number retained equals the number of points by the polynomial point indicators.

The ranks through degree two total at most $`1+D_j-h`$, as the nonconstant evaluations belong to $V$ when viewed as rows. The constant is retained since the zero word belongs. At least $h$ singletons or pairs are missing. Pick a disjoint collection greedily. Each pick removes at most $`2j`$ missing sets, so at least $`\lceil h/(2j)\rceil`$ picks are made. Every retained support avoids containing each picked set. A uniform subset avoids each with probability at most $`3/4`$, independently for the picks. This proves (17).

Now take any list satisfying (11) for that $j$. Its union captures a fraction at most $`\sum_i e^{-16 l_i}\lt1/4`$ of the words by (17), since $`h_i\ge129(j+1)l_i`$ and $`(3/4)^{64}\le e^{-16}`$. The strict inequality follows directly from the sum in (11) and also holds for the empty list. If the remaining nonzero edge directions lay in **any** proper subspace, that space would capture at most $`3/4`$ of the words including zero. This is impossible. Thus the remaining directions span the entire space, even after the list is chosen using both bodies and lifts. This rules out the extra exceptional subspace used by the edge test.

## 3. The same tightened table survives

After any chosen common operations write the original terms again as $`C,Q,R`$. Use any presentation of this $R$ and any common columns $`c_B+q`$ with preimages $`y_B`$. Pick one feasible $`y_0`$ with output $`r_0`$. Use twice the old affine output on the unchanged lift for $`2R`$. The points

```math
 y'_B=(y_B+y_0)/2
```

are feasible and have the required outputs $`c_B+(q+r_0)`$, with $`q+r_0\in Q+R`$. If the original tightened vector was $`g_*`$, the new one is $`(g_*+Fy_0)/2`$. The affine change $`y'= (y+y_0)/2`$ is a bijection of tightened systems, including their affine equations. The new tightened image is exactly $`T+r_0`$. Thus every residual is unchanged. Use this separately per group with the same number of inequalities. The inverse need not send arbitrary *untightened* preimages back to feasible ones.

For the [selector test](selector.md), when both projected additions have interior, even the optimal residual at fixed projected presentation is invariant under this scaling of the output. The homogeneous problem at $`2P`$ just divides the old column displacements and right sides by two. More generally (13) itself always gives a polytope of cost at most $b$ on the prescribed columns by projecting $`Fv\le h`$ in $L$. Its recession directions have zero output. Thus a positive budget below the rank bound forces a violation of (15) for **every** selector label choice regardless of the original interior. The interior condition licenses realizing a success by tightening the original presentation.

As an unconditional example take $`Q=0`$ and any ordinary lift of $`C_n`$. The padded pair $`Q'=C_n,\ R'=2C_n`$ evades the geometric tests just proved and admits exact tightening. It is expensive. The argument neither constructs a cheap pair nor rules out other ways of finding a table after redesign.
