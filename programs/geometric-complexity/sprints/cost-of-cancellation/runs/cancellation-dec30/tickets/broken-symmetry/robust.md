# Charging the loss from incompatible maxima

Use [the numerical model (1)](descent.md#the-coefficient-hypothesis) and [the groups and stage prices](cliques.md#the-three-tests) of the tree or binary test. Assume $`|J|\lt\binom n3`$ so the good slots have supports of size at most two and $T$ slots over each pair. The opposite case already costs cubic size. The argument below allows a different maximizing face of $H$ at every stage. Keep all the prices and columns in one system.

## A finite loss test

Fix **one arbitrary point** $`h\in H`$. Write $`\delta(w)=h_H(w)-w\cdot h`$ and $`\Delta=\sum_{j=1}^L\delta(w_j)`$. For each stage $j$ and group $i$, choose a single translate $`w^*_{ji}`$ of $`w_j`$ reversing the together or apart status of all pairs in $`A_i\times B_i`$ while keeping both cores active.

* If $`i\gt j`$, swap $`B_i`$ with $`C_i`$. The two active cliques become $`A_i\cup B_i`$ and $`C_i\cup D_i`$.
* If $`i\le j`$, swap $`B_i`$ with $`A_k`$ for a fixed $`k\ne i`$. The old clique of $`A_k`$ is active whether or not group $k$ has merged. Now the two cores of group $i$ are in different active cliques.

Let $`\tau=2`$ for trees and $`\tau=0`$ for the binary display. Take

```math
 B=\max\left\{\max_j\delta(w_j),\ \max_{j,i}\big(\delta(w^*_{ji})+\tau\big)\right\},\qquad p=\lfloor d/2\rfloor^2 .
```

**Claim.** For $`L,d\ge2`$ and $`4dL\le n`$,

```math
 \frac rp + TB+\sqrt{(TB)^2+4TB\Delta}\ \ge\ L .                       \qquad (10)
```

The loss is a property of a point in the summand. The slack factorization is still exact. No loss hypothesis is required at the four individual rows per contrast used below.

In the [common tree construction](cliques.md#the-three-tests) use a fixed tree inside **each** of the four halves of group $i$, one edge from $`C_i`$ to $`A_i`$ and one from $`D_i`$ to $`B_i`$, and the variable joining edge from $`A_i`$ to $`B_i`$. Connect to the root as before. All actual stages still attain all clique ranks. After either swap only two cliques change. Each of these retains a tree on each of its two halves, losing at most one unit from its rank bound. For the binary test each half has exactly one selected bit, so every new active clique still has two. This argument only needs the indicated words and price maxima in the binary image. Thus at $x=y+h$, for each such tree or word $y$, the actual row slacks equal $`\delta(w_j)`$ and the opposite row slacks are at most $B$.

## Two arrays per column

For an orbit $o$ of pair-supported slots let $`a_j(o)`$ and $`c_j(o)`$ be its apart and together values on active labels at stage $j$. They are well defined even for oriented slots by [the stabilizer argument](cliques.md#a-stage-must-pay-either-a-new-orbit-or-a-rank-contribution). At $x$ write $`Z_i(o)`$ for the sum of $`z_s(x)`$ over slots $s$ of this orbit supported on a pair in $`A_i\times B_i`$. Form two $L$ by $L$ nonnegative arrays

```math
 U_{ji}=\sum_o a_j(o) Z_i(o),\qquad W_{ji}=\sum_o c_j(o) Z_i(o).
```

Each is the sum of at most $T$ nonnegative outer products. At the actual price the relevant entries across groups charge disjoint nonnegative terms in a **single** row. The unused entry for each group is bounded separately by the opposite price. Consequently

```math
 \sum_{i\gt j} U_{ji}+\sum_{i\le j}W_{ji}\le\delta(w_j),\qquad 0\le U_{ji},W_{ji}\le B .                \qquad (11)
```

Let $`M=U\oplus W`$ and $`D_x=\mathrm{tr}(M)`$. For a sum of at most $2T$ nonnegative outer products, Cauchy on their traces gives

```math
 D_x^2\le 2T\,\mathrm{tr}(M^2)\le 2TB(D_x+2\Delta).
```

Indeed for each outer product $R$, $`\mathrm{tr}(R)^2=\sum_{i,j}R_{ij}R_{ji}\le\sum_{i,j}R_{ij}M_{ji}`$. This is the first [Johnson–Loewy–London inequality](https://arxiv.org/pdf/1610.00545v2#page=3) in the inner dimension of a nonnegative factorization, proved directly in [Trace.lean](Trace.lean). For the second inequality the diagonal squares cost at most $`BD_x`$. Of the two entries in each off-diagonal product in a block, one belongs to a triangle charged in (11). The other costs at most $B$, and both orders occur. Therefore

```math
 D_x\le E=TB+\sqrt{(TB)^2+4TB\Delta}.                                  \qquad (12)
```

## Spending the diagonal bound only once

In each group take disjoint row pairs in $`A_i`$ and disjoint column pairs in $`B_i`$, using every combination to make $p$ rectangles of size two by two. Their **cells** are disjoint. On each rectangle use [the four signed rows](cliques.md#a-stage-must-pay-either-a-new-orbit-or-a-rank-contribution) of stage $i$. Divide the alternating sum by two on trees or by $-4$ on binary words. The price becomes the contrast $v$ with entries $+1,-1,-1,+1$ on the rectangle and zero elsewhere. The good coefficients vanish except on slots over those four cells. Their magnitudes after division are $`|c_i(o)-a_i(o)|`$ on trees and half this on words.

For fixed $x$, the total absolute contribution of the good part to **all** readings is therefore at most $`\sum_i(U_{ii}+W_{ii})=D_x`$. The corresponding transformed exceptional columns belong to one fixed subspace $`V\subseteq\mathbb R^{Lp}`$ of dimension at most $r$, since the transformation of rows is fixed. Changing the joining edge, or the selected bit of each core, realizes **any** tuple of $L$ signed standard basis vectors of length $p$ on the tested summand. For each tuple use the columns giving it and its negative with the same $h$. Subtract their transformed slacks and divide by two. This cancels the support constants and the contribution of $h$ to the linear price. Up to an overall sign the tuple is a vector of $V$ plus an error of $`\ell_1`$ norm at most $E$ by (12).

If $`r\lt Lp`$, choose an extreme point $u$ of $`V^\perp\cap[-1,1]^{Lp}`$. At least $Lp-r$ coordinates have absolute value one. Otherwise there is a nonzero vector of $`V^\perp`$ vanishing on all of them, permitting two short opposite steps. At least $(Lp-r)/p$ groups therefore have a saturated coordinate. Choose a signed unit vector in each group maximizing its pairing with $u$. The resulting tuple has inner product at least $L-r/p$ with $u$, so its $`\ell_1`$ distance from $V$ is at least this much. This proves (10), which is automatic for $`r\ge Lp`$.

## Rates and limits

For $`r/p\le L/2`$ the trace bound forces $`L/2\le E`$, hence

```math
 \frac{L^2}{4}\le TB(L+4\Delta),\qquad TB\ \ge\ \frac{L}{4(1+4\Delta/L)} .
```

In particular for $B$ bounded and $r=O(n)$, choose a sufficiently large fixed $d$ and take $`L=\lfloor n/(4d)\rfloor`$. Then $`T=\Omega(n)`$ and (4) gives cubic size. Even $`B=o(\sqrt{n/\log n})`$ suffices to beat $`n^2\log n`$ for linear rank since $`\Delta\le LB`$.

If $B$ stays bounded for all relevant scales and $`r=o(n^2)`$, take $`L=\lfloor n^2/(1200(r+n))\rfloor`$, $`d=\lfloor n/(4L)\rfloor`$. Eventually $`L\ge2`$ and $`p\ge n^2/(576L^2)`$ since $`d\ge n/(8L)`$ and $`\lfloor d/2\rfloor\ge d/3`$. Thus $`r/p\le L/2`$ and $`T=\Omega(n^2/(r+n))`$. In particular $`r=o(n^2/\log n)`$ forces growth beyond the counting scale.

Every addition of bounded $`\ell_1`$ diameter has bounded $B$, since the price entries have magnitude at most one on trees and three on the binary display. This includes the [conflicting segment](cliques.md#rates-and-scope) scaled to unit length. A segment of arbitrary length annihilated by these prices also costs no loss. Conversely scaling a conflicting segment without bound can make even the best joint loss unbounded. Equation (10) then need not add to [the unconditional descent](descent.md#main-bound). The exact common-face test (7) is still useful when the opposite rows have huge losses. No small-loss assumption follows from invariance alone.
