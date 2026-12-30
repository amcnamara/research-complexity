# How many joint coordinates does a translation witness need?

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument, 30 December 2026

**Finding.** Fix any pair $C+Q=R$. Give the witness arbitrary separate preprocessing of a vertex and of a supporting price, followed by joint scalar features with a fixed affine output map. On the correlation family, polynomial positive lift size forces $\Omega(n/\log n)$ joint scalars, even for **fixed total absolute error** and even if only one negative optimizer per tested price has to work. The features can be arbitrary. This rules out a single joint maximum under those conditions. A circuit returning only the scalar difference has no such output obligation.

## The observations

Use nonempty polytopes in $`\mathbb R^D`$. Allow any nonempty real polyhedron $Y$ with $m$ inequalities, free equations and affine projection $`\pi(z)=Pz+p_0`$ onto $R$. The fibers may be unbounded. Choose any finite nonempty list of rows $i$ with prices $`w_i`$ and any finite nonempty list of columns $j$ with vertices $`x_j`$ of $C$. On this whole rectangle choose

```math
q_i\in F_Q(w_i),\qquad z_{ij}\in Y,\qquad
e_{ij}=\pi(z_{ij})-x_j-q_i,\qquad \|e_{ij}\|_1\le\epsilon .
```

All choices may depend on the pair and the test. Tied choices may be incompatible at different prices. One $`q_i`$ must serve the entire row. There is no requirement that $`x_j`$ maximize the row. No description cost, computability, continuity or probability law is imposed on these choices.

For an array $v$, fix one row and column indexed by $0$ and put

```math
v^a_{ij}=v_{0j}+v_{i0}-v_{00},\qquad
\Delta v_{ij}=v_{ij}-v^a_{ij},\qquad
W=\mathop{\mathrm{span}}\nolimits\{\Delta z_{ij}\},\qquad g=\dim W .
```

This span includes all four-corner differences by subtraction, so the anchors are immaterial. Equivalently $g$ is the least number of fixed vectors needed in

```math
z_{ij}=a_j+b_i+\sum_{t=1}^g d_t f_t(i,j).
```

Indeed every mixed difference is in the displayed span, and coordinates of $\Delta z$ in a basis suffice conversely. A fixed signed affine graph with $G$ physical joint maxima and arbitrary separate input features gives $g\le G$ by treating the outputs of all those maxima as independent scalar wires. Arbitrary fan-out, depth, ties and repeated wires cost no extra dimension. A nonlinear **vector** decoder after those wires must itself be charged. For example a single real encoding of two finite inputs by addition can be decoded by free lookup if that extra operation is allowed.

## Exact comparison

Write $`S_{ij}=h_C(w_i)-w_i\cdot x_j`$ and put $`B(m,g)=\sum_{s=1}^{g+1}\binom ms`$ with out-of-range terms zero. For $\epsilon=0$,

```math
\mathop{\mathrm{rank}}\nolimits_+(S)\le B(m,g)+1. \qquad (1)
```

If each row has a zero in this rectangle, drop the extra one. In particular one joint scalar costs at most $m+\binom m2$ factors on such a rectangle. This comparison uses **no** lift of $Q$.

Write $s(z)=b-Az$ for the vector of inequality slacks. By linear programming duality, for each row choose $`\lambda_i\ge0`$ with

```math
\lambda_i^\top s(z)=h_R(w_i)-w_i\cdot\pi(z)
```

on the equation space of $Y$. Indeed the support is attained and finite, so an optimal dual exists and the free equation terms vanish there. Define $T\lambda$ as the restriction of $`-\lambda^\top A`$ to $W$. The mixed differences satisfy the homogeneous equations. Thus $`T\lambda_i=-w_i^\top P|_W`$, which is zero in the exact case since $P\Delta z=\Delta e$.

The cone of $\lambda\ge0$ with $T\lambda=0$ has at most $B(m,g)$ extreme rays. Intersect with $`\sum_k\lambda_k=1`$. Each vertex has independent supported columns for these at most $g+1$ equations, since otherwise a small perturbation in both directions preserves feasibility. Each independent support determines at most one vertex. Use the vertices as generators $v$, allowing the cone to be zero.

For each generator, $`v^\top s(z_{ij})`$ is nonnegative and has zero mixed differences. Any such array is $`u_v(j)+r_v(i)`$ with both terms nonnegative. Subtract the minimum of the column term from it and add that minimum to the row term. Express $`\lambda_i`$ in these generators. The column terms use one nonnegative factor per generator, and **all** row terms combine into one nonnegative function of $i$ times the constant column vector. Their sum is $S$ by support additivity and the row choice of $`q_i`$. A row containing a zero has zero row term. This proves (1).

For $g=1$ the ray count sharpens to $`m_0+m_+m_-`$, counting zero, positive and negative coefficients of the scalar equation. A ray uses a zero singleton or an opposite-sign pair. The general support count is the classical projection-cone argument. The additional restriction here is on the **chosen witnesses**, even inside a high dimensional lift.

### Consequences for cancellation

* Use all facet rows of $C$ and all its vertices, with the affine hull equations understood. For an exact full table, $\mathrm{xc}(C)\le B(m,g)$. Indeed if the slack matrix is $UV$ with nonnegative factors, impose the facet slacks equal to $U t$ and $t\ge0$. This contains all vertices by the columns of $V$ and lies in $C$. A point needs no inequalities. In particular one set of witnesses on all vertex and summand pairs suffices for the implication. Replacing both terms by a new pair or adding any common polytope merely changes the lift and $m$ to which the test applies.
* On $`C_n`$ take columns $p(x)$ and nonempty subset rows $A$ with unit singles in $A$ and pair prices $-2$ inside $A$. For $`t=|A\cap\mathop{\mathrm{supp}}\nolimits x|`$ the score is $`2t-t^2`$, the maximum is one and the slack is $`(1-t)^2`$. Even **overlapping** rectangles with different choices on each obey

```math
1+\sum_\ell \omega_\ell\big(B(m,g_\ell)+1\big)\ \ge\ (3/2)^n . \qquad (2)
```

Here the nonnegative rectangle weights cover every disjoint pair on the nonempty rows with total weight at least one. Feasibility is required throughout each rectangle. A nonnegative rank-one term covers a rectangle of positive entries avoiding singleton intersections. The proof of [Kaibel and Weltge, Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=3) bounds its disjoint entries by $`2^n`$. Count the $`3^n`$ disjoint pairs with weights, adding the empty row separately. This gives (2) even if the optimizers across different rectangles disagree at the same price. Arbitrary successful **cells** of a free guard need not fill a rectangle.

## A fixed total error

Normalize $`\|w_i\|_\infty\le1`$. Write $J$ for all ones. The following bound keeps the shift **constant across entries**.

```math
\mathop{\mathrm{rank}}\nolimits_+(S+11\epsilon J)
\ \le\ B(m,g)+\sum_{s=1}^{g}10^s\binom ms+2D+2 . \qquad (3)
```

An approximate output can move in projection, so $`T\lambda_i`$ need not vanish. Discarding small coordinates of the multiplier is unsafe. Instead pay only for its restriction to $W$.

### A finite list of nonnegative multipliers

On $`W^*`$ use the symmetric compact convex set

```math
K=\{-w^\top P|_W:\|w\|_\infty\le1\}.
```

It is the unit ball of a norm on its span, possibly the zero space. For every $\lambda\ge0$ with $T\lambda\in K$ we can use the old zero-restriction generators and at most $`\sum_{s=1}^{g}10^s\binom ms`$ additional generators **in one common list**. The new generators $v$ satisfy $Tv\in K$. Their nonnegative coefficients in the representation of $\lambda$ sum to at most two. No payment bound is needed on the old generators.

First reduce each $\lambda$ to a convex combination of multipliers with the same restriction and independent supported columns of $T$, plus a conic combination of old generators. For a dependence with both signs move to the two endpoints along it, expressing the current vector as their convex combination. For a one-sign dependence subtract the largest possible nonnegative multiple of its nonnegative orientation and retain the removed vector in the old cone. Supports shrink in both steps. The empty support is allowed.

Now fix an independent support $I$ of size $s\ge1$. On the linear space of vectors supported there with $Tv\in\mathop{\mathrm{span}}\nolimits K$, pull back the norm of $K$ by $T$. Independence makes this a norm. Let $H$ be the part of its unit ball in the nonnegative orthant. For every subset of $I$, including $I$, intersect $H$ with the subspace supported on that subset. Take a half-net **inside** this intersection for the restricted norm. A maximal half-separated set suffices, with at most $`5^s`$ points by packing disjoint open quarter-balls in a ball of radius $5/4$ in the subspace. The zero space needs just the origin. Pool the nets as $N$, adding the origin via the empty subset. Then

```math
|N|\le10^s,\qquad H\subseteq 2\,\mathrm{conv}(N).
```

Indeed, maximize a linear functional on $H$ at $v$ with positive value $M$. On the subspace supported on the **actual positive support** of $v$, the maximum on the whole symmetric unit ball is also $M$. A better point there would improve $v$ by a small convex step preserving positivity on its support. Thus the restricted dual norm is $M$, and the net on this subset reaches at least $M/2$. A zero maximum is handled by the origin. Separation proves the inclusion. Using a net only on the full orthant slice would lose the dual-norm argument at a narrow boundary. This completes the list proof.

### Recovering the prescribed shift

Put $`s_{ij}=s(z_{ij})`$. For every new generator, $`Tv=-u^\top P|_W`$ for some $`\|u\|_\infty\le1`$. Therefore

```math
|v^\top\Delta s_{ij}|=|u\cdot\Delta e_{ij}|\le4\epsilon .
```

For old generators this mixed value vanishes. Thus $`v^\top s^a_{ij}`$, increased by $4\epsilon$ only for new generators, is nonnegative and separate. Split each into nonnegative column and row terms as in (1). The budget of two gives a factorization of $`\lambda_i^\top s^a_{ij}+8\epsilon`$ with one column function per generator and one combined row term, including any unused budget. This avoids any bound on ambient dual coefficients. Since the equation identity is affine and $`q_i`$ is common across its row,

```math
\lambda_i^\top s^a_{ij}=S_{ij}-w_i\cdot e^a_{ij}.
```

Restore $`w_i\cdot e^a_{ij}+3\epsilon`$. The part $`w_i\cdot(e_{i0}-e_{00})+2\epsilon`$ is a nonnegative row function. For $`e=e_{0j}`$ write $`e=e^+-e^-`$ by positive and negative parts. Then

```math
\epsilon+w_i\cdot e=(\epsilon-\|e\|_1)+
\sum_{k=1}^D\big((1+w_{ik})e_k^++(1-w_{ik})e_k^-\big).
```

This adds at most $2D+1$ column functions. Combining row terms proves (3).

### Applying the shift

Halve the nonempty subset prices above, then multiply the resulting factored matrix by two. Append the empty row of constant $1+22\epsilon$ at cost one. This gives exactly $1+22\epsilon$ on disjoint pairs and $22\epsilon$ on singleton intersections. The same argument works on a partition of the nonempty rows times the columns into rectangles, summing the bounds (3) by zero extension. Overlaps here require weights summing to exactly one on the two prescribed levels.

[Braun, Fiorini, Pokutta and Steurer, v3, Theorem 5, p. 16](https://arxiv.org/pdf/1204.0957v3#page=16) gives nonnegative rank $`2^{\Omega(n)}`$ at each fixed shift and $`2^{\Omega(n^{1-2\beta})}`$ for $`1+22\epsilon=O(n^\beta)`$ with $0\le\beta\lt1/2$. With polynomial $m$ and polynomially many rectangles, the log of the upper bound is $`O((1+\max_\ell g_\ell)\log n)`$. Thus some rectangle needs $`g_\ell=\Omega(n^{1-2\beta}/\log n)`$. The fixed-error result takes $\beta=0$. Unrestricted separate features and even discontinuous joint features are included. No precision or time bound on finding them follows.

## Precedents and limit

The [projection cone in Conforti, Cornuéjols and Zambelli, February 2010, Theorem 2.1 and Section 4](https://personal.lse.ac.uk/Zambelli/papers/surveyextended%20formulations-Feb2010.pdf#page=3) and the two published rank inputs above are prior mathematics. [Sadraddini and Tedrake, v1, Theorems 1–2](https://arxiv.org/pdf/1903.05214v1#page=4) give a sufficient affine containment certificate and a separate condition for necessity. [R2](../../../../../../SECOND-LOOK.md) at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6` allows arbitrary vertex-dependent affine coefficients on fixed polyhedral domains, charging their inequalities. Here separate preprocessing is free, and the output directions for joint dependence are shared within each rectangle. A vertex-dependent linear map of the whole column feature need not have small $g$. The two tests have different hypotheses.

Every pair admits some exact full table by the identity. A transfer would have to bound the least $g$ for some chosen pair in terms of scalar work. Even an upper bound by the entire polynomial gate budget would leave the lower bound compatible with a cheap pair. A choice of $q$ depending on both indices would invalidate the additive cancellation used here. At the zero price, for example, $Q=-C$ permits the choice $q=-x$ and one constant output for every vertex. The results are structural and nonuniform. The comparisons for $`C_n`$ import only the indicated rank theorems from the literature. Priority and independent verification remain open.
