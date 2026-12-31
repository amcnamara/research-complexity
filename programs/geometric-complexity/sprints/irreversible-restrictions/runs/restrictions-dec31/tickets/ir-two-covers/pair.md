# What a shared negative maximum can and cannot repair

Use the [signed circuit model](../../../../SPRINT.md) and the earlier [one-cover result](../ir-cover/result.md) at `b2c032de06fea20ad6014a94f9f84f2c680fc146`. There is one finite graph on all real prices for the singles and pair products of Boolean words. It may use any real affine maps, signs, skip connections, sharing and depth. Count each physical binary maximum once. A bounded absolute error on that entire space gives an exact homogeneous graph by dividing at $`tw`$ by $`t\gt0`$ and taking $`t\to\infty`$. Each bias disappears by induction and continuity. Below, $h$ is the exact support on the problem under consideration.

Let $`\phi`$ list raw inputs and all the retained hinge signals. A reading is a linear combination of these functions. For a legal initial part keep a basis modulo raw inputs in topological order. A dependent hinge is replaced by the same linear combination at all consumers. This supplies the full retained space at cost $r$, its dimension modulo raw functions, by [the earlier induction](../ir-simplify/child.md#one-simultaneous-substitution). Allow *all* its readings. Test

```math
 h=A-B,\qquad A=\max_{1\le i\le u}a_i,\qquad
 B=\max_{1\le j\le v}b_j,\qquad u,v\ge1 .                                \qquad (1)
```

Each leaf is a reading. The price with two fresh binary trees is $`r+u+v-2`$. This is an upper bound on graph cost. The conclusions on leaf counts concern this representation, even if other output operations would be cheaper. A single negative leaf is absorbable into every positive reading. Neither sign is required to be convex in the original prices.

## A complete test when the negative size is free

A closed prefix mask $K$ is a full-dimensional cone obtained by fixing weak signs of the gaps in the retained circuit. Substitution in order gives linear inequalities. Use the full-dimensional cones covering the space, with all boundaries included. On each such $K$, $`\phi`$ is linear. For each mask the sum $`S_K`$ of the actual gate value minus its prescribed slot over all retained maxima is a nonnegative reading. It vanishes exactly on $K$, by induction. This uses access to the two slots including all raw bypasses. Use an actual retained computation here, not an arbitrary subset of inaccessible signals.

1. For a given positive maximum $A$, **some finite negative list exists if and only if $`A-h`$ is convex on every $K$**.
2. If a common positive rescaling of all $`a_i`$ is permitted, the condition becomes that on every $K$ each positive leaf's full-dimensional region of attainment lies within the winning region of a single target word. The word can depend on both the leaf and $K$. For these tests an empty interior imposes no extra choice. In either sufficiency proof one may take at most $`\sum_K u_K`$ negative leaves, where $`u_K`$ counts positive leaves with full-dimensional attainment in $K$.

For necessity, $B$ is a maximum of linear functions on each $K$. Wherever $A$ is linear there on a convex set, $h$ and $B$ are convex with linear sum. Both are affine there. The attainment region of a fixed positive leaf in $K$ is convex. On a full-dimensional one a target score attaining at an interior point then agrees throughout, by domination and linearity. This also proves that changing negative winners does not avoid the condition.

For sufficiency in part 1, on such an attainment region use the linear form agreeing with $`A-h`$ there. It is a lower support on all of $K$ by convexity, as follows by taking a short step from an interior point toward any other point in $K$. If the form is called $l$, choose $`C\ge0`$ so that

```math
                   l-C S_K\le A-h
```

everywhere. Indeed check a common pointed fan of all the functions. On each generating ray with $`S_K=0`$ the inequality holds. On finitely many other rays a sufficiently large common coefficient works. Take the maximum of these corrected readings for all full-dimensional regions. They cover the entire domain by continuity. This prices the negative list even though its size can be very large.

For part 2, let $`l_x`$ be the raw score selected for leaf $i$ on $K$. On $K$, $`h-l_x`$ and $`A-a_i`$ are nonnegative and the latter vanishes only where the former does. The same finite ray argument gives **one** $`c\gt0`$ with

```math
           h-l_x\le c(A-a_i)
```

for all these choices on their masks. The forms $`c a_i-l_x`$ then give $`c A-h`$ as a maximum on each $K$. Use part 1. In particular the least *positive* count with unbounded finite negative count has this local refinement characterization. It says nothing about the affordability of the second tree.

### The translated-price clique survives every choice of negative contacts

On any convex set where $`\phi`$ is affine, $B$ is convex. If prices $w,z$ there have disjoint sets of winning words then

```math
        2h((w+z)/2)\lt h(w)+h(z).
```

Equality would make any midpoint winner common to both endpoints. The strict inequality persists for $`h+B`$ by convexity of $B$ there. No single positive leaf can touch both endpoints, by its affine midpoint identity and domination by $`h+B`$. [Contacts.lean](Contacts.lean) checks this inference. It does not rely on a common negative maximizer.

For retained gaps $`g=Lw+T[g]_+`$ with strictly lower triangular $T$, every retained hinge is constant on every translate of $`\ker L`$ by induction. Put $`d=\dim\ker L`$. By [the translated-direction theorem (4)](../ir-cover/directions.md) at the pinned revision, one translate has a set of prices with pairwise disjoint winners of cardinality at least

```math
             2^{c_0(\sqrt{2d}-1)-1},\qquad
 c_0=\big(1-\log_2(4/3)-(\log_2 3)/4\big)/196608 .
```

Thus this is a lower bound on $u$ **alone**, for every $v$. It applies also to all further exposed full copies, using the actual derivative prefix and its raw gap matrix there. Differentiate both maxima at that further center, retaining all active leaves on each side. Their counts can only decrease. Hence if a polynomial budget works at the current cut, every such copy must miss at most $`O(\log^2 m)`$ price dimensions for parent size parameter $m$. These tests bound a single count and cannot be added across copies. The argument requires affinity on the tested convex sets. Balancing features between two different mixtures of prices need not have this consequence.

## With both sizes charged

There is a finite condition for specified counts, even when the maximizing sets of both lists can move. Take a complete pointed fan linearizing just $`(\phi,h)`$. For each full cell with ray set $R$, impose for each $i$ a probability vector $`\lambda_i`$ on the negative leaves and for each $j$ a probability vector $`\rho_j`$ on the positive leaves, both local to that cell. The leaf coefficients themselves are common to all cells. Require

```math
 \begin{aligned}
 a_i(w)&\le h(w)+\sum_j\lambda_{ij}b_j(w) &&(w\in R),\\[0pt]
 h(w)+b_j(w)&\le \sum_i\rho_{ji}a_i(w) &&(w\in R).
 \end{aligned}                                                            \qquad (2)
```

These inequalities suffice by nonnegative ray combinations. Conversely if the first system for a fixed $i$ is infeasible at given readings, the convex hull of the vectors $`(h(w)+b_j(w)-a_i(w))_{w\in R}`$ misses the nonnegative orthant. Strict separation of a compact convex set from this closed cone supplies nonnegative ray weights with strictly negative weighted sum for every $j$. At the corresponding price in the cell, $`a_i\gt h+B`$, a contradiction. The other system follows symmetrically. Thus (2) is exact. Joint feasibility includes products of unknowns. Testing just equality of the two maxima at a coarse set of rays would miss switches in the interiors.

## A linear alternative for proposed contact assignments

For the next test fix a finite pointed fan linearizing $`(\phi,h)`$ and assign a positive index and a negative index to each full cell. They must be attaining indices throughout that cell, allowing ties. Additional subdivision is permitted in choosing the assignment. All representations induce such assignments on some finite refinement.

A signed test consists of finite real point measures $`\alpha_i,\beta_j`$. A measure acts by summing the indicated function values with its signed weights. Require

```math
 \begin{aligned}
 &\alpha_i(\phi)=0,\quad \beta_j(\phi)=0\quad\text{for every }i,j,\\[0pt]
 &\sum_i\alpha_i=-\sum_j\beta_j=\nu,\qquad \nu(h)=1 .                      \qquad (3)
 \end{aligned}
```

Here the middle equality is equality of measures at every point. Positive mass in $`\alpha_i`$ is allowed only on the closed cells assigned $i$, and likewise in $`\beta_j`$ for $j$. Negative mass is allowed anywhere. A test exists **exactly** when (1) is infeasible with the assigned contacts, allowing a complete change of the common scalar.

Indeed on a feasible pair $`\alpha_i(a_i)\ge\alpha_i(A)`$, since positive terms require equality and negative terms use domination. The corresponding inequality holds on the negative tree. Summing gives $`0\ge\nu(A-B)=1`$. [Contacts.lean](Contacts.lean) checks this cancellation.

Conversely, on the rays use an unknown common value $`c_w`$ at each ray. Impose $`a_i(w)\le c_w+h(w)`$ and $`b_j(w)\le c_w`$, with equality for every required contact. This finite system is exact by linearity on each assigned cell. In the linear alternative, use rows $`a_i(w)-c_w\ge h(w)`$ and $`b_j(w)-c_w\ge0`$ with free multipliers at contacts and nonpositive multipliers elsewhere. Cancellation of the reading coefficients gives the first line of (3), cancellation of each $`c_w`$ gives the measure identity, and the strict discrepancy normalizes to one. This supplies a ray test in particular. Further subdivision preserving the assigned sets leaves feasibility unchanged.

The coupled signs in (3) are essential. A witness for the old positive cover alone need not survive a new choice of negative contacts. In particular with one negative leaf the measure $`-\nu`$ is available there for free, so (3) recovers the old obstruction on a specified positive block whenever the other positive measures can be taken zero.
