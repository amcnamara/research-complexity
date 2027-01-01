# The price of the extra vertices is a second nonnegative rank

**Supervisor · mixtures-jan01 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** This is the separate completion investigation at main `3a4a8119c6994845910502b2fb403e439b2f8220`. Fix the functions of the mixtures in the [abstract table](2027-01-01-completion.md). The minimum physical lift cost with those functions and that support is within **one inequality** of the rank below. This gives a necessary and sufficient cost test even when the [subtraction rule](2027-01-01-residual.md) fails. Only the fixed common-winner family is used.

The additional cost can come entirely from rows **absent from every nonnegative decomposition of every actual mixture row** into extreme rays of the cone below. Knowing the ranks or supports used by actual mixtures alone therefore leaves a specific missing estimate.

## The finite matrix

Use all words of the [direct model](../../../MODEL.md), all probability mixtures and the given common winner $0$. Let $U$ be the linear space of quadratic readings on pure masks, extended by averaging. Each reading has an ambient representative, linearly chosen once. Write $G_x$ for the nonnegative target losses, $G_0=0$. Fix a nonempty finite list of readings $`p_z\in U`$, $`h=\max_z p_z`$ and an abstract factorization

```math
 h(\lambda)-p_z(\lambda)+G_x(\lambda)=c_\lambda^\top f(x,z),
 \qquad c_\lambda,f(x,z)\in\mathbb R^b_{\ge0}.
```

As in the [previous normalization](2027-01-01-residual.md#1-a-projection-and-a-residual), a zero minimum and affine quadratic differences suffice. Merge equal readings and retain only those winning uniquely somewhere, indexed by $Z$. These still realize $h$ everywhere by continuity and density of mixtures off the finitely many tie hyperplanes. The retained columns include every word and every loss at those readings. Redundant readings are optional in the physical support problem. If **all** listed points are required in the body, keep all of them in $Z$ instead.

Use one generator $w$ on each extreme ray of the pointed polyhedral cone

```math
 L=\mathrm{span}\{c_\lambda\},\qquad
 W=L\cap\mathbb R^b_{\ge0}.
```

For these finitely many rows define the nonnegative matrix and its rank

```math
 A(w,z)=\min_x w^\top f(x,z),\qquad \rho=\mathrm{rank}_+(A).
```

This definition compares entries on the given finite columns. It entails no procedure for general objectives. The numbers are independent of the choice of old column representatives because $w\in L$.

Let $a_c$ be the least lift cost of a nonempty **polytope** with support $h$ on all mixtures for which the very same $c_\lambda$ give every word and vertex column with some fixed nonnegative vectors. Such a body exists by taking the convex hull of the list. Then

```math
                    \rho-1\le a_c\le\rho+1.                    \qquad (1)
```

In particular the minimum of $`b+\rho`$ over abstract full tables differs from $B(n)$ by at most one. For one direction take the physical vertices as the initial list. For the other apply the upper bound in (1). This does not bound $\rho$ in terms of $b$.

## Why it works

Every admissible physical body maps linearly to a polytope of readings. Each retained strict winner belongs to the image. Indeed strictness persists on a relative open set containing an interior mixture. At such a mixture a maximizing reading agrees with the winning linear function. It lies below that function in a neighborhood, so equality holds on the entire affine hull. Intersection of the image with $`E=\mathrm{aff}\{p_z:z\in Z\}`$ costs only equations, preserves all those points and preserves support. Every image point inherits columns by convex interpolation, including points introduced by intersection. This argument also works with the explicit all-points requirement.

For $`q=\sum_z t_zp_z\in E`$, $`\sum_z t_z=1`$, allow signed $t_z$. Put $`v_x=\sum_z t_z f(x,z)`$. Each $`c_\lambda^\top v_x`$ is the required entry at $q$. Two affine representations change $v_x$ only by an element of $`L^\perp`$. A nonnegative representative exists precisely when $`w^\top v_x\ge0`$ on every generating ray. Indeed the cone $`\mathbb R^b_{\ge0}+L^\perp`$ is polyhedral with dual $W$.

For each $w$ the difference $`w^\top(f(x,z)-f(0,z))`$ is independent of $z$ by linearity from the actual rows. Thus the same word attains the minimum for all $z$ and also after any signed affine interpolation. The simultaneous condition for all words reduces exactly to

```math
           A_w(q):=\sum_z t_z A(w,z)\ge0\quad\text{for all }w.   \qquad (2)
```

These affine functions are well defined on $E$. Any point satisfying (2) has $`q(\lambda)\le h(\lambda)`$ by its zero-word column. Thus any intermediate polytope containing the retained points inside (2) works. Select a single nonnegative representative at each vertex and word. The proof includes arbitrary ties and every losing vertex. It allows the full kernel of the fixed mixture functions.

For necessity, (2) holds on the intersected image. Each affine slack is a nonnegative combination of its lift slacks plus a nonnegative constant by linear programming duality, including unbounded fibers. Fix preimages of the retained points. This gives $`\rho\le a_c+1`$. For sufficiency factor $`A=UV`$ nonnegatively at width $\rho$. Use the equations $`(A_w(q))_w=Uy`$ on $E$, $`y\ge0`$, and cap the sum of $y$ by the largest column sum in $V$. This single cap retains all listed points and bounds the image. Indeed a direction in $E$ annihilated by every affine linear part in (2) gives a whole feasible line through a retained point. All pure evaluations are bounded above on it, hence the direction is zero. Return the image to physical space by the fixed linear section. This proves (1), including the case of a point with empty rank.

## Which rows can add cost?

Set $`g_z=f(0,z)`$, $`l_i=\min_{z\in Z}g_{zi}`$ where $g_{zi}$ denotes coordinate $i$ of $g_z$. Put $`d_w=w^\top g_z-A(w,z)\ge0`$, independent of $z$. Let $\sigma$ be the nonnegative rank of $A$ restricted to rows with $`d_w\gt w^\top l`$. Then

```math
    \sigma\le\rho\le b+1+\sigma,\qquad
    A(w,z)=w^\top(g_z-l)+(w^\top l-d_w)
    \quad \text{on the other rows}.
```

Every ray counted in $\sigma$ has $`w^\top g_z\gt0`$ for **every** retained point. At every actual mixture some retained point wins. Pair any nonnegative ray decomposition of its $c_\lambda$ with this winning $g_z$. Each summand vanishes separately, excluding all rays counted by $\sigma$. A polynomial abstract solution with polynomial $\sigma$ therefore suffices, even if the remaining rays are exponentially numerous. No such bound on $\sigma$ is assumed.

**Adverse case.** The [prescribed-function example](2027-01-01-completion.md#5-the-cost-of-completion) at `32b999167d52346b7a447e7ddc1fa3ed65c632b4` gives $`\sigma\ge (3/2)^m-b-2`$ for its enlarged dictionary of width $b$. This is meaningful when that width is sufficiently small, a conditional premise. Changing the functions is allowed in $B$ and evades that particular obstruction for a physical start.

**Small direct test.** Take $r=1$, three singleton masks with probabilities $a,u,v$. Use readings $a,1-a$ and $`h=\max(a,1-a)`$. Take the listed columns themselves as mixture functions with unit column vectors. They pay the whole original segment by interpolation. At the extra reading $-a$ the zero-word column $h+a$ is already the second reading's column with constant loss one. Yet the combination of the rows at the first pure mask, the second pure mask and their midpoint with coefficients $1,2,-4$ belongs to $W$. On the old columns its values are $`2-G_x(1,0,0)`$ and $`1-G_x(1,0,0)`$, both nonnegative. At the new reading it gives zero on the zero word and $-1$ on the word with loss $a$. The extra point cannot be completed by these functions. At least one ray in this combination must have a strict drop, with $l=0$. The stronger conclusion (1) permits a different body with the same support.

## Comparison and checks

The geometric cost comparison uses the sandwich principle of [Braun, Fiorini, Pokutta and Steurer, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). The extra cap in the upper bound enforces compact output. The [earlier containment comparison](../../../../../SECOND-LOOK.md) discusses the underlying set difference. Here the two sets come from the forced readings and the column minima in (2). [DUAL's counterexample](../tickets/om-dual/corners.md) instead fixes functions on words and vertices and restricts the added factors. No priority claim.

[MinimumRows.lean](MinimumRows.lean) checks four local steps on affine minima, positive combinations, zero contact and the baseline split with Lean at zero trust and warnings as errors. Only standard axioms occur. [minimum_rows.py](minimum_rows.py) checks 64 old columns, 12,960 exact interpolations and the failing extra point. The cone, full continuum, rank equivalence and cost arguments are by hand. Independent review open. No unrestricted price advance or full-pair implication.
