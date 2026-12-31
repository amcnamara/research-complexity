# Reusing one child lift across all primary faces

**TRANSFER · stronger adverse test.** After the [fixed-height construction](heights.md), require the *entire* projected optimizing faces to be correct on the retained coordinates. Any supplied child pair can be attached **once**, with exactly the same charge of active address rows on every primary face. This works even for arbitrary simultaneous real perturbations on retained coordinates, with all ties. It isolates which part of the price space is missing. The cost of the supplied child remains payable.

## What can be attached

Keep (1) of the [first proof](heights.md), write $P$ for retention of all nonregister singles and pairs, $`K=C_{m-r}`$ for the child and $`\mathcal D_w`$ for the closed native normal cone described there by $S(w)$. Here $K$ denotes a polytope. For nonzero $w$ in (1), $`\mathcal D_w`$ uses the same query and only the allowed signs and penalty slack. For $w=0$ it is zero. Every price in $`\mathcal D_w`$ maximizes on $`C_w`$ since (1) is a strictly positive combination of the allowed generating prices on its support, each of support value zero. Explicitly these prices have $`\tau=1`$ and output vector zero or a signed basis vector, according to the allowed lambda labels. Also $`P C_w=K`$.

Supply any nonempty polytopes $A,B$ in the retained display with $`K+B\subseteq A`$. Affine lifts of arbitrary fiber dimension and recession are allowed. Denote their inequality counts by $`l_A,l_B`$. There exist fixed lifts of $R,Q$ in the original display with costs at most $`l_A+o(u^{5/2})`$ and $`l_B+o(u^{5/2})`$ respectively, $`C+Q\subseteq R`$, satisfying for every $w$ in (1), every real retained price $v$ and $`d=w+P^\top v`$,

```math
 \begin{aligned}\space
 h_R(d)&=H_w+h_A(v),& P R_d&=A_v,\\[0pt]
 h_Q(d)&=H_w+h_B(v),& P Q_d&=B_v,\\[0pt]
 h_C(d)&=h_K(v),& P C_d&=K_v,\space
 \end{aligned}\qquad (8)
```

where $`H_w=\tau F(e)+\|z\|_1`$ is from the first proof and $`H_0=0`$. The normal cones also transfer exactly,

```math
 \begin{aligned}\space
 N_R(R_d)&=\mathcal D_w+P^\top N_A(A_v),\\[0pt]
 N_Q(Q_d)&=\mathcal D_w+P^\top N_B(B_v),\\[0pt]
 N_{C+Q}((C+Q)_d)&=\mathcal D_w+P^\top N_{K+B}((K+B)_v).\space
 \end{aligned}\qquad (9)
```

On the positive side the rows tight throughout the full maximizing preimage are exactly the disjoint union of $S(w)$ and the original child rows tight throughout the preimage of $`A_v`$. At $v=0$ the latter can be taken empty by converting everywhere-tight inequalities to equations for free. The negative side at $v=0$ similarly needs at most $`|S(w)|+u(\log u)^{O(1)}`$ tight rows. If only the positive lift is counted, no estimate on $`l_B`$ is necessary.

**Exact child case.** When $A=K+B$, (8) gives the complete support identity on this price family and equality of the projected maximizing faces. Equation (9) gives equality of the positive and sum normal cones there, hence of the direction spaces of those faces. Their affine hulls agree by containment and nonempty intersection. Conversely the support identity on these prices alone requires a genuine child pair, by using $w=0$ and projecting. Even if zero were omitted, taking the right directional derivative at any fixed interior test forces the same identity for the projected maximizing faces. For polytopes this derivative is support on the maximizing face, by comparison over finitely many vertices.

In particular the optimum **restricted to these prices**, even with global containment, lies between $`V(m-r)`$ and $`V(m-r)+o(u^{5/2})`$ for total lift cost. The analogous interval with $`P_+`$ holds for positive cost alone. These are additive statements for one restriction. The upper bounds say nothing about the cost on **all** native prices. No polynomial estimate on the child optimum is assumed. A prescribed storage cap must accommodate the actual supplied costs as well as the new systems.

## Freedom left in the register

Use bars for the polytopes $`\bar R,\bar Q=(Q_0+\bar R)/2`$ in the first proof. We allow the bounds and box to depend on $A,B$ before any test is chosen. For every $`T\in A\cup B`$, every $w$ and its chosen reference $`q_*`$, there is a point of $`\bar R_w`$ above $2T$ with a lift strictly slack off $S(w)$. The compensation is explicit.

Write $X$ for the symmetric array of retained $x$-products of $T$ with singles on the diagonal, and $Y$ for its $x,y$ products. Extend $T$ to a point $p'$ with all register coordinates zero except

```math
 p'_{U_0}=-a^\top X a,\qquad p'_{U_0 y_j}=(a^\top Y)_j ,
```

where $`U_0`$ is the low register bit. Then $`\langle w_a(\tau,z),p'\rangle=0`$ identically. This point need not belong to $C$. For each binary reference use its own $a$, including a fixed choice at the origin.

For all $`T\in A\cup B`$ put $`J_*=\max(1,\max_T\|T\|_\infty)`$. Increase $`C_2`$ from (6) by a factor $`J_*`$ before choosing the remaining constants. Then (6) applies to this $p'$ **when compared with its own reference**. Indeed replacing the address matrices as there costs at most the earlier estimate times $`J_*`$ since only retained entries are read. The term with $`2U(c-a)^\top x`$ vanishes on $p'$, and the other replacement uses only $X$ with entries bounded by $`J_*`$. The resulting price evaluates to zero. For actual $`p\in C`$, (6) still works against every reference, as needed to construct $`Q_0`$. The larger constants thus give (7) against every alternative combination at $`q_*+2p'`$. Enlarge the box to contain these additional bounded points strictly. The witnesses from the first proof persist. We get a strict-off-list lift above $2T$ and, by averaging with $`q_*`$, also above $T$. Every point of $`Q_0`$ projects to zero.

## Intersecting the projections

Now use

```math
 R=\bar R\cap P^{-1}(A),\qquad\space
 Q=\bar Q\cap P^{-1}(B)\space
   =\tfrac12\big(Q_0+(\bar R\cap P^{-1}(2B))\big).              \qquad (10)
```

These intersections need only the row counts already stated. Couple the projections by free equations, using each child lift once. Containment follows from the barred containment and $`K+B\subseteq A`$. Above every child point we just exhibited a point attaining the primary optimum on the corresponding side. For $Q$, average the point above $2T$ with $`q_*`$. Thus the separate upper bounds on the two score terms are attained jointly above every optimizer of the retained term. This proves (8) including its face equalities.

For the row statement, the whole optimizer preimage of the positive intersection projects onto the entire optimizer preimage in the child lift. Every child lift point there can be coupled to a primary witness strict outside $S(w)$. Conversely every maximizer has to attain both terms. Taking a child witness strict on all its remaining inequalities, obtained for instance by averaging individual witnesses, proves the asserted union. This works without a vertex in either fiber. The same reasoning on the second factor on the right of (10) gives the negative estimate after charging every row of the $`Q_0`$ factor.

At $v=0$, if $B$ is full dimensional we can even use a **single** $`q\in Q_w`$ with $`Pq`$ interior to $B$ so that each $`p+q`$, $`p\in C_w`$, has all positive rows outside $S(w)$ simultaneously slack, after the free conversion above. Use the average of $`q_*`$ and a strict-off-list point above $`2Pq`$. The positive core witness is the average of that point and $`q_*+2p`$ with their lifts. In the child, $`Pp+Pq`$ is interior to $A$ by containment. Any interior image point has a strict lift on all rows not identically tight. Extend the segment from a strict image point a little past it and take a proper mixture of their lifts. A lower-dimensional $B$ still gives the full row statement above. If desired add the same full-dimensional box to both child terms at $`O(m^2)`$ extra cost, preserving exactness of a supplied identity.


## Why (9) holds even at ties

A face of an intersection of polyhedra here is the intersection of the indicated two faces by joint attainment. The closed normal cone on that face is the sum of the two corresponding cones. For clarity, the active rows of any description of the first polytope throughout the intersection are exactly the ones active throughout its original maximizing face in this application. Indeed the strict core lift above any given retained point projects into the relative interior of the core face. To see this, any supporting equality there must hold throughout the core face by taking short steps in both directions parallel to its lifted face. For the other factor the full retained face occurs. Apply the polyhedral normal cone formula to the stacked inequalities, including equations in both orientations, to get the sum. This proves the first line and gives $`\mathcal D_w+P^\top N_B(B_v)`$ for the cut by $2B$. In the Minkowski sum for $Q$ we intersect with the normal cone of $`Q_0`$ at its $w$-face. That cone already contains this sum because $`Q_0\subseteq\bar R`$ attains the core value at $w$, and $`P Q_0=\{0\}`$. This proves the second line.

Finally for $`w'\in\mathcal D_w`$, $`w'+P^\top y`$ maximizes on all of $`C_d`$ precisely when $y$ maximizes on all of $`K_v`$. Indeed $w'$ vanishes on $`C_w`$, its maximum is zero, and this face projects onto $K$. Use $`C_d\subseteq C_w`$ and $`P C_d=K_v`$. Intersect the second cone with the normal cone of $`C_d`$ in $C$ to get the third line. This argument keeps the whole face even if a price has more than one optimal completion.

## A cheap unconditional stress test

Let $L$ be the local pair polytope on retained labels. It uses means $`0\le x_i\le1`$ and pair entries $`\max(0,x_i+x_j-1)\le y_{ij}\le\min(x_i,x_j)`$. Use $B=L$ and $A=2L$. These cost $`O(m^2)`$, have interior, and satisfy $`K+B\subseteq A`$. Both systems together still fit the cubic cap. By (8) the support error is now **exactly** $`h_L(v)-h_K(v)`$.

* It vanishes for all prices with arbitrary singleton coefficients whose nonzero pair coefficients can be made positive by complementing some bits. Complementation permutes the entries in the two-bit probability tables and gives the same affine change on actual words. For positive coefficients use a common uniform threshold on the singleton means. The resulting words realize every upper pair bound at once in expectation, so some word scores at least the relaxed value. Every forest permits the sign choice by working from roots, and dense graphs with consistent signs work too. For each forest the projections onto all singles and its pairs therefore agree between $`R_w`$ and $`(C+Q)_w`$ by support equality for all prices there.
* A triangle suffices to show the limit. Let $`d_{ij}=x_i+x_j-2y_{ij}`$. Take prices scoring $`d_{12}+d_{23}`$ and $`d_{13}`$. In $L$ all three edge disagreements can simultaneously be one at half means with pair entries zero. In $K$ the separate maxima are two and one, but the combined maximum is two. By (8) this gives subadditivity gap zero on the retained image $2L$ of every $`R_w`$ and gap one on $K$. No other negative term can repair that projected identity.

## Even an exact child misses a register price

For (10) with **any** exact supplied child pair, choose query $`a=e_1`$, $`\tau=1`$ and $z=0$. Thus $`U=x_1`$ on $`C_w`$. Take one spare retained bit $b$ outside the two banks. The coordinate $`U_0 b`$ appears only in its independent box bounds on the positive side. It has zero primary coefficient and is forgotten by $P$. Consequently $`R_w`$ is a product in that coordinate. For secondary prices scoring $`-x_1`$ and $`U_0 b`$, the support subadditivity gap on $`R_w`$ is zero. On $`C_w`$ it is one, since the first maximum is zero, the second is one and $`-x_1+x_1 b\le0`$. This also contradicts the summand identity for every replacement of $Q$.

Thus even full retained information leaves a genuine constraint on directions involving the register **inside** the maximizing face. A test that uses such directions must be applied to arbitrary original lifts. One free coordinate in this example by itself gives no universal charge.
