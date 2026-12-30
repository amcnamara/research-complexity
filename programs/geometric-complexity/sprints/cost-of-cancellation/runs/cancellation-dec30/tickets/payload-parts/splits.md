# Gluing by a minimum over hidden payments

**RED · slack · author argument.** A feasible split always exists. The extra condition for the unpriced product construction is a feasible split **minimizing the sum of the two added supports over all algebraic splits**. This condition concerns all the tested prices, with both local witnesses fixed in advance. It admits an exact test on the optimizing faces. There is also a version with an explicitly charged restriction on the splits.

## Prices and the width being compared

Use [the full box](../planar-limits/payments.md) at `8428d611b26fd618c71e40b4fb462b3a318ca71e`. Split the $p$ left labels into two nonempty halves $`A_1,A_2`$. Keep all $t$ selectors and all $q$ right labels $B$ in each problem. Write $n=t+p+q$, $D=n(n+1)/2$. The same $`X_{aj}\in[1-\delta,1+\delta]`$ serves every selector, with $0\lt\delta\le1/128$. At each selector $i$, split each weight in nonnegative parts between the two ends. Write $`b_{ia}`$ for left totals, $`R_{ij}`$ for right totals and $`R^s`$ for the hidden right contributions of half $s$. The visible price reads $X,b,R$ with $`R=R^1+R^2`$. The score on binary selector and payload bits $y,x$ is

```math
 P(1-(k-1)^2)+\sum_{a,j} X_{aj}x_ax_j
 -\sum_i y_i\left(\sum_a b_{ia}x_a+\sum_j R_{ij}x_j\right),
 \qquad k=\sum_i y_i,\quad P\gt pq(1+\delta).                           \qquad (1)
```

Retain $P$ locally as well. Center the singles and pairs hull at a word with one selector and empty payload. Its support on this box becomes zero. With selector $i$ alone, left subset $S$ and right subset $J$, the loss equals the payments to selected ends of crossing edges,

```math
 L_{i,S,J}=b_i(S)+R_i(J)-X(S,J)
          =L^1_{i,S\cap A_1,J}+L^2_{i,S\cap A_2,J}.                   \qquad (2)
```

Here $X(S,J)$ sums the weights on $S\times J$. The last equality holds for **every** algebraic split. Other selector counts are dealt with once below.

In each price space include the scale $\lambda$ read from the penalty, equal to one on the tests. Use the linear coordinates above subject to the balance equations $`b_i(A_s)+R^s_i(B)=X(A_s,B)`$ locally and their sums globally. These are the spans of the respective tests. Indeed with weights interior and splits strict, changes on a payload spanning tree give all zero-sum changes of endpoint totals separately for each selector. Identify the centered word hulls $`C_s,C`$ with their projections to the duals of these spaces. Linear readouts there extend to the ambient coordinates for free. All prices in (1) stay unchanged.

At fixed allowed weights and balanced totals, nonnegativity of every local cut loss is equivalent to existence of the payments. To see sufficiency, any linear cost on totals is a constant on the balanced slice plus a nonnegative combination of sums over nested upper level sets of its coefficients. Paying each edge to the cheaper end meets every lower bound by internal weights in this combination. Thus no cost separates the proposed totals from the compact convex allocation set. This also handles ties.

A width $`r_s`$ means one exact nonnegative factorization of

```math
 h_{Q_s}(u_s)-u_s(c_s+z_s),\qquad c_s\in C_s,\quad z_s\in Q_s,          \qquad (3)
```

on all local tests, with $`Q_s`$ any nonempty polytope. Word columns suffice by convex interpolation. Fix one column for each sum throughout. Equivalently use a lifted outer set $`T_s\supseteq C_s+Q_s`$ with $`h_{T_s}=h_{Q_s}`$ on the tests. The factorization gives the equations $`u_s(a)+f_s(u_s)^\top v=h_{Q_s}(u_s)`$ for $v\ge0$, visible output $a$ and row factor $`f_s`$. A finite affine basis suffices. Bound the projection by one extra inequality giving a lower bound on the sum of the evaluations on a basis of tested prices, valid on $`C_s+Q_s`$. Each evaluation already has an upper bound. Thus we can take $`T_s`$ a polytope at cost $`r_s+1`$, with arbitrary fibers. Conversely optimal dual multipliers and fixed preimages of all the sums give the factors without an extra constant. Compare [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) and [the one-cut bound](../planar-limits/sectors.md#cost-of-one-recombination).

## The exact condition

Write $E$ for the space of pairs $`u=(u_1,u_2)`$ with equal scale. The linear map $\pi$ to the visible space keeps that scale, all weights, all left totals and the sum of the right totals. Its kernel consists of $(d,-d)$ on those right totals with $`\sum_j d_{ij}=0`$ for each $i$. An algebraic split of $w$ means $\pi u=w$. A legal split also has both local prices feasible. Every global test has a legal split by grouping any realizing payments. Write $K$ for the cone over all legal pairs.

Allow any polyhedral cone $G\subseteq E$ containing $K$, with a lift using $g$ inequalities. The unrestricted rule is $G=E$, $g=0$. For $`B_s=Q_s`$ or $`T_s`$ let

```math
 H_B(w)=\inf_{\pi u=w,\ u\in G}
           \big(h_{B_1}(u_1)+h_{B_2}(u_2)\big).                       \qquad (4)
```

Denote the corresponding **minimum over legal splits** by $`H_*(w)`$. This is well defined on the tests, with the same value for the two choices of $B$, by pointwise equality and compactness.

**Proposition.** On the tests $`H_Q\le H_T\le H_*`$. At a given test the following conditions are equivalent.

1. $`H_Q=H_T`$ with finite values.
2. $`H_Q=H_*`$.
3. A legal split minimizes the objective for $Q$ in (4).

Moreover every minimizer for $T$ in case 1 is legal and minimizes both objectives. Indeed finite minima in (4) are attained by polyhedral linear programming. At a positive minimizer giving equality, the individual gaps are at least $`h_{C_s}(u_s)\ge0`$ by (3) and $`0\in C_s`$. They must both vanish. Equation (2) and the allocation criterion then force legality. The remaining implications follow from the displayed ordering. Merely having a simultaneous minimizer with **different values** would not suffice.

For $G=E$ the test in condition 3 has a direct interpretation. Some legal split must admit points $`z_s`$ in the respective optimizing faces of $`Q_s`$ whose linear forms on zero-sum right changes agree. Indeed along the hidden variables the subgradients of the objective are exactly the differences of these restrictions. This follows by taking the convex hull of the active linear pieces of a maximum. An optimum requires and suffices for zero to belong to that hull, by separation. The points may be arbitrary mixtures of tied vertices. For a general $G$ include the normal cone of its slice in this optimality condition.

## One positive lift if the condition holds everywhere

Restriction of a pair of linear forms to $E$ is implicit below. Let $`G^\circ`$ consist of the forms nonpositive on $G$. Define

```math
 B'=\{a:\pi^\top a\in(B_1\times B_2)|_E+G^\circ\}.                     \qquad (5)
```

This gives $Q'$ and $T'$. For $G=E$ it simply matches the two restrictions on hidden right changes. At any test with finite value (4), $B'$ is nonempty with support $`H_B`$ there. Indeed minimize two epigraph variables with constraints from all vertices of the two polytopes, the cone constraints and $\pi u=w$. In the dual the vertex multipliers sum to one on each side. The cone multipliers give the nonpositive form, and stationarity is (5). Strong LP duality gives attainment, including at the boundary. This argument requires no interiority hypothesis. The same formula holds for all $w$ when $G=E$ and $B'$ is nonempty.

Assume the equivalent conditions hold for every test. A lift of $T'$ costs at most $`r_1+r_2+2+g`$. Indeed the polar uses one nonnegative multiplier per inequality of a lift of $G$ and free equation multipliers, by Farkas. For an affine description of a lift of the cone one can take its recession system, since polyhedral projection commutes with taking recession cones. Equations suffice for the other operations in (5).

For each centered one-selector word $c$, the pullback $`\pi^\top c`$ is precisely its pair of local restrictions by (2). Consequently $c+Q'\subseteq T'$ for these words, including $c=0$. Clip $Q'$ to a nonempty polytope $Q$ retaining the support at every tested price. For instance take the convex hull of one representative per nonempty exposed face of $Q'$, which is polyhedral with only finitely many faces. No negative lift is charged. A fixed preimage in the positive lift for every $c+z$, $z\in Q$, and one dual optimum per visible row now give (3) globally for these words. This includes every losing translation.

For $k\ne1$ use the zero-word column at the same translation and append the ordinary loss factors from [the selector cover, (10)](../overlapping-columns/overlap.md) at `7cdccc0a25df9dfc2cc158bef3ed1e6fe103e2ec`,

```math
 \left(P-\sum_{a,j}X_{aj}\right)+P((k-1)^2-1)+
 \sum_{a,j}X_{aj}(1-x_ax_j)+
 \sum_i y_i\left(\sum_a b_{ia}x_a+\sum_j R_{ij}x_j\right).
```

Mask their columns to these words. Every term is a nonnegative product there. If sums coincide fix one presentation once, since the required entries depend only on the sum. This yields the bound

```math
 r\le r_1+r_2+g+pq+t(p+q)+4 .                                        \qquad (6)
```

The construction permits arbitrary reuse, real coefficients, free equations, ties and unbounded fibers. There is no extra observation of prices. Exact legality $G=K$ works with $2tpq+2pq+1$ inequalities by using two payment variables per edge and selector, the scaled weight box and nonnegative scale. This can cost cubic order in balanced sizes. If a relaxation meeting the condition costs $`O(r_1+r_2+D)`$ for suitably chosen locals of total width of that order, (6) gives the requested enlargement.

For a selector cover, [equation (8)](../overlapping-columns/overlap.md) needs only visible restrictions and can assign each one-selector word to one group. Here both pieces of its loss contribute. If the right contributions were disclosed, concatenation would work with the product addition in the enlarged observation space. In the original space, equality on **all** hidden transfers is exactly what allows a pair of linear readings to descend through $\pi$.
