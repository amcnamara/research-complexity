# Ordinary rank on every full cell without a joint premise

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author proof for [the fixed-winner mixtures](../../../../MODEL.md).

**Yes.** There is one real polytope $Q$ of polynomial lift size such that, for the full target table $G$ of ordinary rank $d$,

```math
 \max_{q\in Q}\mathrm{rank}_+(G|_{K_q})=d,\qquad
 K_q=\{\lambda:u_\lambda(q)=h_Q(u_\lambda)\}.                         \qquad (1)
```

Each full-dimensional cell attains equality. Even on lower-dimensional closed cells the factors below use all words. Their column maps may change between cells. This removes the joint premise for the **local** conclusion of [GROUP (33)](../om-group/local.md). No bound on one joint dictionary follows. Empty cells cost zero.

The [one-way check](../om-switch/orders.md#1-scope-of-the-price-comparison) gives $`B(n)\le V(C_n)`$ from fixed preimages of all sums and support duality, including unbounded fibers. Identifying quadratic mask readings compares the specified old prices only at one fixed order array. No lower bound on $B$ or common correction is assumed.

## Pair coordinates

Write $`k=3r`$ and $`w_{ij}=\Pr_\lambda(i,j\in A)`$. The pure target loss is $`t(1-s)+(s-t)j+\binom j2=g(s+1-t+j)`$ for $`j=|A\cap V|`$. It is nonnegative and the zero word wins throughout. For $`r\ge2`$ put $`L=r(r-1)`$. Summing incident pairs recovers each single frequency times $r-1$, so for every word $x$,

```math
 LG_\lambda(x)=b_x^\top w,\qquad
 b_{x,ij}=2t(1-s)+r(s-t)(v_i+v_j)+L v_i v_j .
```

Thus $`d=\binom k2`$. Mode $`(0,0)`$ on two labels supplies each pair column. If a combination vanishes on every mask, exchanging two labels shows the differences of their coefficients against all remaining labels sum to zero on every $`(r-1)`$-set. Exchanging again makes those differences constant, hence zero. All coefficients are then equal and vanish. For $r=1$ take $d=k=3$, $L=1$, singleton frequencies for $w$ and pure losses for $`b_x`$. Singleton words in mode $`(1,0)`$ give independence.

## One lift retaining a short list of directions on a whole cell

Use the **residuals only** from the external preprint by [Black, Hertrich, Kober, Loho and Stargalla, v1, 4 Dec 2026, Sections 4, 6–8](https://hexagonmath.org/pdf/2612.00451v1#page=10), with the function identically zero. Take a power of two $`U\ge(n+2)^2`$ of polynomial size, $`H=2dU`$, $`C=2(8H+1)`$. Then $`\|b_x\|_1\le H`$. We use the following properties of that graph.

* Their polynomial-size list of homogeneous piecewise linear graphs takes $w$ as input. Each copy has $d$ rounds with $`r_0=w`$, $`a_i=\|r_{i-1}\|_\infty`$. The bits representing integers $`q_i,v_i`$ have values in $`[0,a_i]`$, even in inexact copies. When all these bits are endpoints, their residual equation (27) is $`r_i=q_i r_{i-1}-a_i v_i`$, by (19)–(20).
* At every $w$ at least one copy has genuine endpoint bits through all nonzero rounds. In it $`q_i\ge1`$, $`v_i\in\mathbb Z^d`$, $`C a_{i+1}\lt a_i`$ until termination, and $`a_{h+1}=0`$ after $`h\le d`$ nonzero rounds. This is Lemmas 4.3, 8.1 and 8.3 with the size accounting of Proposition 8.5. Also $`\|v_i\|_\infty\le q_i`$ by the residual equation, strict contraction and integrality.

Retain all copies and add $`\max(0,Ca_{i+1}-a_i)`$ at every round. Use [the comparison lift](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md#a-polytope-retaining-every-comparison) at `bf5229212ec1f5fc239a07d4402b133619feb174`. It costs two inequalities per binary maximum and makes **every** signal affine on a common winner region. For $`r\ge2`$ put its projected coordinates with reversed sign in the original label-pair slots. For $r=1$ use the $`t v_i`$ slots with positive sign. All other slots are zero, so the scores are exactly the pairings with $w$.

Fix any nonempty $`K_q`$, including for a tied nonvertex. Its cell lies in the vertex cell of each term with positive weight in any fixed vertex decomposition. At one relative interior mixture choose a good copy. A nonnegative affine function zero there vanishes on the whole cell. Apply this to each bit or its difference from its upper bound, to every added comparison output through round $h$, and to $`a_{h+1}`$. Hence the **same integers** work on the entire closed cell with $`C a_{i+1}\le a_i`$. Where a scale vanishes the residual equation still holds with these integers. No choice among tied copies at boundary points is needed.

## Positive coefficients

Put $`P_i=\prod_{j=1}^i q_j`$, $`Z_0=0`$ and

```math
 Z_i=v_i+Cq_iZ_{i-1},\qquad
 w=\sum_{i=1}^h\frac{a_i-Ca_{i+1}}{P_i}Z_i .                          \qquad (2)
```

Indeed, putting $`P_0=1`$, unrolling the residual gives $`\sum_i a_i v_i/P_i=w`$, then substitution telescopes. The variable multiplier $`Cq_i`$ makes both sides of the factorization nonnegative.

For each $x$ consider the first nonzero $`b_x^\top v_i`$. At the interior point $`b_x^\top r_{i-1}=P_{i-1} b_x^\top w\ge0`$, and $`|b_x^\top r_i|\le H a_{i+1}\lt a_i`$. Thus this first nonzero integer is positive. Once $`b_x^\top Z_{i-1}\ge1`$, the next value is at least $`(C-H)q_i\ge1`$. Earlier values are zero. Therefore (2) gives nonnegative row coefficients and fixed nonnegative columns $`b_x^\top Z_i/L`$. A full cell spans the original rows by affinity, and finitely many vertex cells cover the simplex. This proves (1).

The positive supports of these column functions increase with $i$. The support of a row is the largest such support used with positive weight, or empty if none is used. Thus the sets of winning words at **any two mixtures sharing a negative maximizer** are nested. On [the padded cube with fixed singles and strict pair order](../om-switch/orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube), singleton words tie exactly for the members of the row subset. Two incomparable subsets cannot share even a tied negative point. This defeats extraction from one cell while leaving unrestricted joint width open. The [verification and comparisons](checks.md) cover the graph inputs and adverse cases. Independent review and priority remain open.
