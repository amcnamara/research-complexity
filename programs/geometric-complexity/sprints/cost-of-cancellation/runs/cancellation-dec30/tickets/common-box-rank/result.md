# The dense array tests have a sharp positive cost

**Candidate for the slack obligation.** The price tests of [dense-orders](../dense-orders/result.md) cannot force $\omega(D\log D)$ positive inequalities after arbitrary cancellation. Even keeping all columns and all tied faces on open neighborhoods of both scalar boxes, the minimum positive inequality count and the minimum all-column nonnegative rank are each $\Theta(D\log D)$. The negative description is free. The positive upper bound is for the local tests. The original all-price problem remains open.

Take the original $p$ by $p$ array, $`d=p^2`$, $m=\Theta(p)$ labels and the single true aggregate $`u=\sum_i x_i y_{i3}`$. Keep $(M,A,u)$ throughout, equivalently $(M,g,u)$ by the fixed shear $`g=A+a\cdot M+\lambda_*u`$. The displayed dimension is $d\le D\le d+2$. Write $P$ for this hull. The old projection before appending $u$ has an ordinary lift with $d+2p+2$ inequalities by the parent. Its independently priced extension gives the following test.

## What the same pair does

Fix polytopes $T,Q,R$ before receiving a price. We obtain

```math
P\subseteq T,\qquad T+Q=R,\qquad \mathrm{xc}(R)=O(D\log D),\qquad
F_T(w)=F_P(w)\quad\text{on the tests}.
```

Here $F$ denotes the whole exposed face. Thus every tested support difference $`h_R-h_Q`$ is correct, and $`F_R(w)=F_P(w)+F_Q(w)`$ on the tests. The stronger identity for $T$ makes this difference convex even outside the tests. The true mixed hull can have other responses there.

At price $w=(-z,\gamma,\mu)$ the original switch coefficient is $`\lambda_*\gamma+\mu`$. The tests include both full boxes $`\|z\|_\infty\le(p+1)\gamma`$, $\gamma\gt0$, at $`\mu=-\lambda_*\gamma`$ and $\mu=0$. They include ambient open neighborhoods of these closed slices. In particular the aggregate price varies independently. At the new box $`2J_0|\mu|\lt\gamma`$ suffices, where

```math
J_0=\min\{m,66(1+\log_2 p)^3\}.
```

This includes all simultaneous rank boxes. The [width calculation](width.md) specifies an inverse polynomial radius in the original unnormalized prices. It also covers the whole intervening range on smaller rank boxes.

Select one feasible point in the positive lift over every $X+q$ with $X\in P$, $q\in Q$. Dual support prices evaluated on those **same** lifted slacks give a nonnegative factorization of

```math
(h_P(w)-w\cdot X)+(h_Q(w)-w\cdot q)
```

on the entire price family. With **all** pairs present, each exact row's zeros project to the original winning face, for any redesign of $Q$. The parent gives $`p!\prod_{j=1}^{p-1}(j!)^2`$ different rank faces, whose logarithm is $`d\log_2 p-O(d)`$. This yields the reverse order bound on factors and positive inequalities. With only one arbitrary $`q_X`$ per column, the [box example](array.md) collapses the rank to one.

## Where the upper bound comes from

1. [The fixed-price control](array.md) lifts the sorted cardinality graphs with interval tags. It covers every wrong record and works with a point for the negative term. It can insert false ties when the actual tag is separately visible.
2. [The common comparison](refinement.md) sorts prefix scores, caps successive gaps, folds cumulative gaps and sorts the folded values. One positive support retains every comparison at every bounded integer shift at once. It costs at most two inequalities per physical maximum, without multiplying by the number of tag choices or orders. A single scale supplies all translations at once.
3. [The neighborhood proof](neighborhoods.md) applies this argument to the actual tags, guarding the whole normal cones. [The convex extension](outer.md) adds two points over each prepared subset to limit the effect of extreme switch prices. [The wider interval](width.md) uses the one-entry change in the actual dyadic registers. It gives an example of a nonprefix winner at the same asymptotic displacement in the full box. This limits the prefix argument alone.
4. [The paid comparison](both.md) is a separate structural counterexample. If the abstract integer tag can change independently by one over each subset, the whole family has one common cheap positive polytope on **all** prices. Some members require $`\Omega(2^{p/3})`$ inequalities in the larger of two paid lifts even on local probes. They also require that many all-column factors for any polynomial-size negative lift. The tags of the actual parent are fixed by its wiring. Its paid complexity does not follow from this counting argument.

[Proof inputs and checks](checks.md) give the pins, finite adverse tests, four Lean lemmas, related theorems and search limits. The polyhedral claims are hand arguments. No priority or independent confirmation is claimed.

**Next decision.** Retire these neighborhoods as a route to a larger positive bound with the negative term free. To press a paid bound, test the actual tag function on displaced rank prices against a shared small negative lift. To press a positive-only bound, one needs additional prices or readings where the cheap refinement no longer suffices. A nonprefix winner alone only breaks this particular comparison.
