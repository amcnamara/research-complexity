# Balance the available spans before choosing the new basis

**SPAN · uniform test after rebalancing.** Suppose a hypothetical cheap scheme is given. One may balance just the available spans, once, and **then** choose arbitrary directions in them. There is a cost even if the new directions are allowed continuously varying real parameters. In a tight frame for full coverage, nearly $u$ units of weight must come from outside any single sufficiently small family of possible directions. This addresses changes of coordinates that can destroy orthogonality, including changes chosen with knowledge of the dictionary.

## Statement

Use the same grid as in [the frame test](frame.md), $`D=u^2`$ and $`d=u(u-1)`$. For every query prescribe a subspace $`V_a`$ in matrix space. For example, take the span of the selected readings, or a larger span of allowed replacements. Write $`s=\max(u,\mathbb E\dim V_a)`$. Fix a free space $B$ of dimension $`o(D)`$. Take $`b\ge 10\log u`$ with $`sb=o(D)`$. We use any common linear map $T$ satisfying

```math
 T B=0,\quad T\{\text{equal rows}\}=0,\quad\space
 \mathrm{rank}(T)=D-o(D),\quad\space
 \mathbb E\Pi_a\preceq cI,\quad cb=o(1),                           \qquad (17)
```

where $`\Pi_a`$ projects onto $`T V_a`$. Such a map exists, as proved below. Its codomain may be taken Euclidean of dimension at most $D$.

For **each fixed** family of unit vectors in this codomain having a Euclidean $`u^{-6}`$-net of at most $`\exp(b)`$ unit points, allow on query $a$ any of the following.

* A subspace of $`T V_a`$ with projector $P$. Write $`d_a(P)=\dim\{z:T(az^\top)\in\mathrm{range}(P)\}`$.
* A positive weighted sum $`F=\sum_j w_j v_j v_j^\top`$ of lines from the family lying in this subspace. The number and weights of the terms are unrestricted. The empty sum is allowed.

Then

```math
        \mathbb E_a\sup_{P,F}\space
        \big(d_a(P)-\|P-F\|_F^2\big)=o(u).                         \qquad (18)
```

The family may depend on $T$ and the whole prescription of spans. It must be fixed across queries. The bound is uniform over those families. The net points need not lie in the selected spans. The actual vectors do, and there is no approximation in the definition of $`d_a(P)`$.

In particular, for unit weights and $P$ projecting on the span of the new readings, the squared error is at most the ordered pair overlap. Therefore **no** selection of these new readings with mean overlap $`o(u)`$ gives positive mean output fraction. A second implication holds when $`E_a\subseteq B+V_a`$ for all $a$. In **any** representation of $`\Pi_a`$ as a positive sum of unit line projectors, omit the terms outside the family to obtain $F$. Then $`0\preceq\Pi_a-F\preceq I`$, so the omitted weight is at least $`\|\Pi_a-F\|_F^2`$. It is at least $`u-o(u)`$ in expectation, and at least $`u-o(u)`$ on all but a vanishing fraction of queries by Markov applied to the nonnegative supremum. This works simultaneously over the frame choices for the fixed family.

## Proof

**Balance.** Take one label for each distinct available space, with weight its probability. Quotient first by $B$ and the equal-row space. Apply the maximization and log determinant argument of [SPAN, proof of (6)](https://github.com/amcnamara/research-complexity/blob/5e4d5d80b509749b6918f7ea52d628b2f9da4ad0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/overlap.md#1-balance-the-available-subspaces-after-a-common-deletion) with those weights and $`c=2s/(\xi d)`$ for $`\xi=\sqrt{sb/d}`$. The extra quotient has dimension at most $`s/c`$ since the weighted sum of dimensions is at most $s$. The strict inequality on the remaining quotient gives the claimed projector bound. This proves (17). In particular this choice does not depend on any subsequent decomposition into new readings.

**Normalize the target.** Use the second minimization in [SPAN, proof of (20)](https://github.com/amcnamara/research-complexity/blob/5e4d5d80b509749b6918f7ea52d628b2f9da4ad0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/partial.md#proof), with parameter $b$ and $`M_j z=T(e_jz^\top)`$. We recall the parts needed here. On a subspace $Z$ of output directions with $`r=\dim Z\ge\mathrm{rank}(T)/u-2b=u-o(u)`$, there are positive definite matrices $X$ on $Z$ and $`0\prec C\preceq I`$ on the image space with

```math
 N_j=C M_j X^{1/2}/\sqrt b,\quad\space
 \sum_j N_j^\top N_j=I_r,\quad\space
 \sum_j N_j N_j^\top=L/b,\quad L=I-C^2,\quad\mathrm{tr} L=br .
```

Here the $`M_j`$ are restricted to $Z$. Indeed first minimize $`\dim(\sum_j M_j U)-2b\dim U`$ over output spaces $U$ and take the orthogonal complement of a minimizer. It loses image dimension at most $`2bu`$. Each remaining prefix of $t$ independent directions has joint image dimension at least $`2bt`$, giving the escaping-eigenvalue bound there. Differentiating the minimum of $`\log\det(I+\sum_j M_j X M_j^\top)-b\log\det X`$ gives the identities with $C$ the inverse square root of the matrix inside the first determinant.

For the independent centered variance-one query coordinates $`x_j`$ put $`Y=\sum_j x_j N_j`$. Then $`\|Y\|^2\le 3u`$ in operator norm by Cauchy–Schwarz, and

```math
               \mathbb E\|Y^\top Y-I_r\|_F^2\le 2r/b .             \qquad (19)
```

In the fourth moment expansion the right covariance pairing contributes $r$, and the left and crossed pairings contribute at most $`r/b`$ each by $`L\preceq I`$ and the Frobenius bound on the crossed trace. The fourth cumulants are nonpositive. This is the calculation in the cited partial estimate.

**Trace against the contraction.** On each query choose $P,F$ within $`1/u`$ of the supremum, using the zero choice if the value would be negative. Put $`e_a=\|P-F\|_F^2`$. Then $`e_a\le u`$, $`\mathrm{tr} F\le D+\sqrt{Du}`$ and

```math
 \delta_a=\mathrm{tr}(L F)\space
 \le\mathrm{tr}(L P)+\sqrt{\mathrm{tr}(L P)e_a}.
```

Indeed $`P F=F P=F`$ and $`\|P L P\|_F^2\le\mathrm{tr}(LP)`$. Since $`P\preceq\Pi_a`$, taking expectations gives

```math
            \mathbb E\delta_a\le cbr+\sqrt{cbr\,u}=o(u).           \qquad (20)
```

This is where balancing the available space suffices even though the actual weighted directions may have been chosen later.

**A simultaneous tail bound.** For one fixed unit vector $v$ and each scalar coordinate of $`Y^\top C v`$, the variance proxy is the sum of squares of its linear coefficients in $x$. Those proxies sum to $`v^\top C L C v/b\le v^\top L v/b`$. Symmetry and $`|x_j|\le\sqrt3`$ give the bound $`2e^{-t/6}`$ on the probability that the square of a scalar form exceeds $t$ times its proxy. Forms with zero proxy vanish. Use $`t=18b`$ for all $r$ coordinates and all net points. Except on an event of probability at most $`2u e^{-2b}`$, for every vector $v$ in the family,

```math
              \|Y^\top C v\|^2\le 18 v^\top L v+O(u^{-5}).
```

The extension from the net uses $`\|Y\|^2\le3u`$ and $`\|L\|\le1`$. Multiply by the actual weights and sum. Even on the exceptional event the result is bounded by $`3u\,\mathrm{tr}F`$. Hence by (20),

```math
             \mathbb E\,\mathrm{tr}(YY^\top C F C)=o(u).          \qquad (21)
```

**Recovered directions.** Put $`G=C F C`$ and let $`P'`$ project onto $`C\,\mathrm{range}(P)`$. Its trace equals that of $P$. Contraction gives

```math
        \|P'-G\|_F^2\le e_a+2\delta_a .
```

Let $R$ be the projector in $Z$ onto the inverse image under $`X^{1/2}`$ of the recovered directions intersected with $Z$. It has trace at least $`d_a(P)-(u-r)`$. Put $`A=Y R Y^\top`$. Since $T$ kills the centering direction, $`AP'=A`$. Expanding the square of $`P'-G-A`$ and using cyclicity gives

```math
 \mathrm{tr}R-\|R(Y^\top Y-I_r)R\|_F^2\space
 =2\mathrm{tr}A-\mathrm{tr}(A^2)\space
 \le 2\mathrm{tr}(A G)+\|P'-G\|_F^2 .
```

Now $`A\preceq YY^\top`$. Equations (19)–(21) prove (18). The compression identity and pointwise square are also instances of [Partial.lean](https://github.com/amcnamara/research-complexity/blob/5e4d5d80b509749b6918f7ea52d628b2f9da4ad0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span/Partial.lean) with $`m=\mathrm{tr}P`$, loss $`m-\mathrm{tr}G`$ and overlap parameter $`\mathrm{tr}(G^2)-m`$. That Lean result has no sign hypothesis on either parameter. Their charged sum is exactly $`\|P'-G\|_F^2`$. The uniform estimates here are hand proofs.

## How many variants are allowed?

For a cubic dictionary take every unit direction in the image under $T$ of the span of any $k$ readings, **including readings outside the selected list**. The choice is permitted when the resulting direction belongs to $`T V_a`$. The net count is at most $`\sum_{j=1}^k u^{3j}(1+2u^6)^j`$ by the volume bound. Thus $`b=O(k\log u)`$ suffices. Every hypothetical $`s=o(u^{3/2})`$ scheme would force the weight conclusion above for $`k=O(\sqrt u/\log u)`$. At $`s=o(u^2/\log u)`$ it holds for every constant $k$.

There is a second application to dense substitutions. Suppose the directions are normalized nonzero outputs of one of $M$ fixed polynomial maps in at most $p$ real parameters each and degree at most $`t\ge1`$. The coefficients may include the actual dictionary and balancing map. The choice of parameters is arbitrary for each new reading. Common denominators of rational maps can be cleared, with both signs permitted. One may take

```math
                  b=O\big(\log(Mu)+p\log(tu)\big).                \qquad (22)
```

For example at polynomially bounded degree, $`M=u^{O(k)}`$ and $`p=O(k)`$ give the same thresholds as above, irrespective of the number of original indices mixed by each formula. This charges the selection of a formula. A different free formula for every list could make $M$ much too large.

To prove (22), round each normalized coordinate to intervals of length $`u^{-7}`$. A representative per occupied box suffices since the ambient dimension is at most $`u^2`$. Given a polynomial vector $g$, the signs of the entries and of $`g_i^2-\theta^2\sum_j g_j^2`$ for nonnegative grid thresholds determine the box. There are $`m=O(u^9)`$ tests per map of degree at most $`2t`$.

For comparison [Goldberg and Jerrum, Theorem 2.1 and Corollary 2.1](https://www.cs.ox.ac.uk/people/paul.goldberg/papers/goldbergjerrum.pdf#page=7) give Warren's strict bound and an extension including zero signs. An elementary weaker count suffices here. Keep one witness per realized sign pattern and replace each test by both its small positive and negative shifts, taking shifts small enough to separate all these witnesses into distinct strict patterns. Let $f$ be the product of the $`2m`$ shifted tests. Set $`E=4mt+1`$. For a sufficiently small $`\eta\gt0`$,

```math
              f(x)^2-\eta\left(1+\sum_{j=1}^p x_j^{2E}\right)
```

is positive at the witnesses, negative on the boundaries of their strict sign regions and tends to minus infinity at infinity. Each such region therefore contains a critical point. The gradient equations express each $`x_j^{2E-1}`$ as a polynomial of strictly smaller total degree. On the critical points, monomial reduction leaves a spanning set of at most $`(2E-1)^p`$ monomials. Any finite set of distinct points admits polynomial interpolation, by taking products of affine forms separating one point from the others. Thus there are at most that many distinct critical points. This proves the count, with the case of zero parameters immediate.

## Scope

A sufficient step for a lower bound would be to find a cheap family of **available spans** in which an exact or approximate frame can be chosen from the displayed small catalogue *after* the balancing step. Equation (18) rules this out under the indicated cheap-scheme hypothesis. The proof gives no guarantee that a frame which was good before balancing will remain good. The image of an orthogonal pair can be nearly parallel even under a common invertible shear. Also, a low-rank **new** span need not lie in the old span at all. In that case the available spaces and their balancing map must be chosen again. The proof does not compare the resulting geometries automatically.
