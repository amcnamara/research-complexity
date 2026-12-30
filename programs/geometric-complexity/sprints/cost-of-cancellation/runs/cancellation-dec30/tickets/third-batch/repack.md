# Simultaneous restriction after an adaptive read

**MIMIC · Candidate for signed.** Suppose the remaining scalar target is one common affine function plus a maximum of $j$ independently priced correlation supports of order $N$. An observation can couple every block to every other block. I show that after fixing one answer, we can keep a maximum of independent smaller blocks. We lose at most the observation rank plus $j$ times the old single-parent packing allowance in total dimension. We can choose the required input radius without knowing the observation rows.

The [two-batch review](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md) keeps many blocks on the first read and picks one on the second. Here **each parent can contribute several children at every nonfinal read**. The local combinatorics and quadratic constraints come from the [packing proof](https://github.com/amcnamara/research-complexity/blob/963e48fe4da1343454330ae6d804aa947f4d8c4f/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/packing.md) and its [audit](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/blocks.md). The new point is composing these choices on a coupled subspace without multiplying the dimension loss by the number of possible continuations.

## Statement

Let $`D_s=s(s+1)/2`$. Write $`p_s(x)`$ for the singles and unordered distinct pair products of a binary word of length $s$, and $`h_s`$ for the support of their convex hull. Use positive integers $`N,t,j`$ and

```math
\begin{aligned}
M(t)&=256t\lceil\log_2(8t)\rceil,\qquad r=2^a,\quad a\ge1,\\[0pt]
J&=\lceil D_N/D_t\rceil,\qquad u=6ar+J,\qquad N-u\ge r,\\[0pt]
T&=\left\lceil (1+64M(t))N^2/r\right\rceil,\qquad A=N(u+1)+T .
\end{aligned}
```

Suppose $K$ is any linear subspace of the $`jD_N`$ price coordinates with dimension $`c\gt jA`$. Set $`k=\lceil(c-jA)/D_t\rceil`$. There are integral prices $`U_i`$, a common positive integer $C$, and a linear map $I$ into $K$ such that for every prescribed finite radius $`R\ge1`$, one can use a common multiplier $`\lambda`$ to get

```math
\max_{i\le j} h_N\big(\lambda U_i + I(v)_i\big)
   =\lambda C + \max_{\ell\le k} h_t(v_\ell)
   \qquad (\lVert v\rVert_\infty\le R). \qquad (1)
```

All $k$ child prices can vary independently. The discarded generators never win. All ties among the listed alternatives survive, including all their optimal words. The norm bound on $I$ and a sufficient incoming box depend just on dimensions, packing parameters and the requested radius. Any affine observation with slope kernel containing $K$ has the same answer throughout (1). Its value at $`\lambda U`$ need not be zero.

## Restrict first, then choose the child maps

Reserve the same $u$ control positions in each parent. Work in the subspace $V$ of $K$ supported on data pairs only, in **all** parents at once. Since each parent loses at most $`D_N-\binom{N-u}{2}\le N(u+1)`$ coordinates,

```math
\dim V\ \ge\ c-jN(u+1)\ \gt\ jT .
```

Here is the exact local input from the audit, sections *Internal and cross sums* and *One collection of readouts on reusable labels*. On any space of data-pair prices of dimension greater than $T$, choose one representative per bucket from $r$ nearly equal buckets. There is a choice with $t$ disjoint groups of representatives whose internal edge sums and cross sums are jointly onto $`\mathbb R^{D_t}`$. Indeed a basis of coordinate readings has at most $`N^2/r`$ within-bucket edges. Each cross edge survives independent sampling with probability at least $`(r/(2N))^2`$. Thus some choice has rank at least $`16rM(t)`$, as required by the independent sums lemma there. Each reading has zero-one coefficients, and within a child each data pair occurs at most once.

Process parents successively. Start with residual space $`W=V`$. At parent $i$ project the **current** $W$ to that parent's data pairs. While this projection has dimension greater than $T$, choose a child by the local input and intersect $W$ with the kernel of its $`D_t`$ readings on the full tuple. This drops both the projected dimension at $i$ and the joint dimension by exactly $`D_t`$. A parent contributes at most $J$ children. An earlier projection cannot grow.

The new readings are onto on the simultaneous kernel of all older child readings. Thus they are jointly onto with those earlier readings. For any desired tuple, realize the old part and correct the new discrepancies in that kernel. On exhausting the parents the final residual projects to dimension at most $T$ in each parent. The joint projections separate points, so its dimension is at most $`jT`$. Consequently we produced at least $k$ children. Retain exactly the first $k$. Surjectivity persists under deletion.

This order matters. For the kernel $`(v,2v,-6v)`$ the three projected dimensions sum to three times the true dimension. Requiring changes supported on only one parent instead gives zero. Neither operation gives the available budget.

## One center for all parents

In each contributing parent use the audit's *One quadratic exposure* for its retained groupings. To specify the normalization, write $f$ for its child flags and $P_i$ for all penalties **other than** the one-hot penalty.

* Each bucket has a proxy $y$. With active indicator $d$ given by a sum of flags, each data bit $x$ pays $`x-2xy+dy+2(1-d)x`$. With valid flags this enforces equality for the selected bit and zero for the others. Pin a proxy to zero if no bit uses it in that child.
* A switchable equality between $x$ and $y$ uses a relay $z$ and penalty $`d(x+y)+5z-3dz-2z(x+y)`$. When enabled it sums the squared disagreements with $z$. When disabled it is at least $z$ and vanishes for $`z=0`$ regardless of the endpoints.
* Route each chosen permutation on the same $`2a-1`$ layers of binary switches, then link consecutive outputs within each group. The pairing and alternating-cycle recursion in the audit gives all permutations. The wires, relays and final links fit $`6ar`$ positions. Pin spare bits to zero. All terms are quadratic or linear and have zero constant.

Take the **same** $`C=1+\max_i\lVert P_i\rVert_1`$ over contributing parents, using the sum of absolute expanded coefficients. Use the score

```math
U_i=C-C\left(1-\sum_\ell f_\ell\right)^2-P_i
```

there and the zero score in each empty parent. The constant cancels, so these are legal prices on singles and pairs. Invalid flags give at most $`C-1`$. Valid flags give $C$ precisely for the assignments prescribed by that child, with an integral gap elsewhere. Every child word has a completion. Empty parents have score zero, separated even when compensating movements in those parents are unavoidable. A different multiplier for each one-hot penalty could change the relative optima when constants are dropped.

The perturbations lie in $V$. They see just the data pairs. On each prescribed assignment the perturbed score therefore adds exactly the child score read by its internal and cross sums, with no child-dependent affine correction.

## Choose the inverse jointly

Fix the ambient space of all data pairs and the integer $`c_0=c-jN(u+1)`$. Work in any $`c_0`$-dimensional subspace of $V$. The same argument works there. The list of all possible joint $k$-child maps $H$ is finite and independent of that subspace. For every rank-$`c_0`$ orthogonal projector $P$ on the ambient space,

```math
\max_H \lambda_{\min}(HPH^\top)\gt0 .
```

The maximum is continuous and the set of projectors compact. Choose a maximizing $H$ with its own witnessing groupings. The right inverse $`I=PH^\top(HPH^\top)^{-1}`$ lands in $V$ and has uniformly bounded infinity operator norm, say at most $L$. This is the compactness step of the audit applied to the **whole** list. Inverting the first projection found by dimension alone could cost arbitrarily much, as on $`(\epsilon v,v)`$ when $`\epsilon\to0`$.

Take $`\lambda\gt2D_NLR`$. Every generator score changes by at most $`D_NLR`$, including in empty parents, proving (1). A radius $`\lambda\max_i\lVert U_i\rVert_\infty+LR`$ suffices. Maximize the center norm over the finite list, and if necessary the bounds over all possible $c$ before learning any answers. This is an existence argument over real prices. It makes no claim about bit lengths.

## Formal coverage

[Repack.lean](Repack.lean) checks the simultaneous selection and residual dimension argument over the reals. In `select`, use the data-pair subspace for the domain and its parent projections for the maps. One choice denotes a whole list of children in a single parent, including the empty list. Pad the outputs by zeros. The local input above, iterated on that parent's residual, gives the assumed full range and local kernel bound. Taking all indices gives simultaneous range and small projections of the common kernel. Apply `loss` to the stacked linear map. The geometry, local input, compactness and protocol induction remain written arguments. Both theorems print only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.
