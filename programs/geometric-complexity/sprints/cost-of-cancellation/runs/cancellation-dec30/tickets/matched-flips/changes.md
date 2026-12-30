# How much of a continuation change must cross a cut?

**Signed · author theorem.** One vector of changes can touch every label while spanning only one direction. [The support graph](walls.md) then contains a large clique. Here is an alternative allowing every change to be dense. It also allows the designer to **enlarge** the space of changes to simplify its decomposition.

For any reference, matching and actual table in [the repair proof](repair.md), let

```math
         B\subseteq K\subseteq\ker U^\top,\qquad C=K^\perp
                            \subseteq\mathbb R^J .
```

For example, $K$ can be the exact space of simultaneous changes, their upper certificate by [wall transitions](walls.md), or the entire kernel. For a coordinate set $H$, let $C[H]$ be the vectors of $C$ supported on $H$. Define cut connectivity by

```math
      \lambda_C(H)=\dim C-\dim C[H]-\dim C[J\setminus H].                   \qquad (24)
```

This is the dimension left after removing all purely internal degrees of freedom on either side. It equals $`\lambda_K(H)`$. Indeed the rank of the projection of $C$ on $H$ is both $`\dim C-\dim C[J\setminus H]`$ and $`|H|-\dim K[H]`$. This is the usual linear-code state dimension across the cut, compare [Kashyap, equations (4)–(6)](https://arxiv.org/pdf/0711.1383#page=7). The arguments use only real subspaces.

Let $`j_1,\ldots,j_N`$ be **any order** of the $`N=|J|`$ participating labels. Put $`H_i=\{j_1,\ldots,j_i\}`$, with $`H_0`$ empty. Let $`\tau`$ be the largest $`\lambda_K`$ on an edge of **any** subcubic tree on these labels. Then

```math
 \begin{aligned}
      el&\le4\sum_{i=1}^N c_{j_i}\big(1+\lambda_K(H_{i-1})\big),\\[0pt]
      el&\le4(1+3\tau\lceil\log_2 N\rceil)\sum_{g\in J}c_g .                \qquad (25)
 \end{aligned}
```

Recall $`e=m^2`$, $`l=\min(t,q)`$ and $`c_g`$ is the sum of log count and dimension in an actual affine cover of a selected slot modulo separate terms. In particular for balanced sizes, polynomially many lines per label and $`G=O(D\log D)`$, the average connectivity of **every** order is $`\Omega(n/\log^2 n)`$ and the minimum tree width in (25) is $`\Omega(n/\log^3 n)`$. For bounded $`\tau`$ the gate bound is $`\Omega(n^3/\log^2 n)`$ even with arbitrary fan-out, choice of tied words and dense individual changes. Here and below the case $`G\ge n^3`$ needs no logarithmic estimate on $G$.

## Proof

Every basis of $C$ is a list of checks as in [equation (14)](repair.md) and gives calibration rank $e$ at each destination, since $`C\supseteq\mathop{\mathrm{im}} U`$. Thus it suffices to bound the total support cost of one such basis. Repeated appearances of a label are weights in this estimate. The final cost is a sum over physical labels.

**Order.** Choose a basis of least total interval length from the first to the last nonzero entry of each vector. No two vectors have the same first entry position. Otherwise subtract a multiple of the shorter from the longer to shorten the latter without changing the span. The same holds for the last position. Consequently vectors ending by position $i$ span $`C[H_i]`$, because the latest ending vector in any combination cannot be canceled at its end. Likewise those starting later span $`C[J\setminus H_i]`$. Exactly $`\lambda_C(H_i)`$ intervals cross this cut. The vectors using position $i$ must cross the preceding cut or start at $i$. This proves the first bound. This is the minimal-span basis argument for linear trellises.

**Tree.** For any set $A$ of remaining coordinates work with $C[A]$. Split the leaves of $A$ using a centroid of the tree with unit mass on these leaves. For $`|A|\ge3`$ there is an internal vertex whose at most three branches have mass at most $`|A|/2`$. One finds it by moving toward a side with more than half the mass until there is none, with no edge crossed twice. Split a two-element set into singletons along an edge. Empty parts are discarded. Write $`A_i=A\cap H_i'`$ for the parts, with $`H_i'`$ the corresponding original branch sides.

For each part, project $C[A]$ onto $`A_i`$ modulo $`C[A_i]`$. This quotient has dimension at most $`\lambda_C(H_i')`$. Indeed extend the projection by zeros to $`H_i'`$ and take it modulo $`C[H_i']`$. This latter map has the same kernel for vectors in $C[A]$ since the extension vanishes outside $`A_i`$. On the full space the dimension of the analogous projected quotient is exactly (24). The joint kernel of the part maps is the direct sum of the $`C[A_i]`$. Hence at most $`3\tau`$ vectors supported on $A$ suffice to complete the child bases to a basis of $C[A]$.

Recurse to singletons. Each label participates in at most one subproblem per level and a singleton costs at most one vector. The depth is at most $`\lceil\log_2 N\rceil`$, proving the second bound.

## What the two widths measure

[The input-direction theorem](directions.md) is stronger when $`K=\ker U^\top`$, since in that case $`C=\mathop{\mathrm{im}}U`$ and the two connectivities agree. It uses the full bank product. Here even a proper $K$ with much smaller connectivity has to pay (25). In fact the proof needs coverage only on the matched slab and its four corners. A cheap certificate could be obtained by compressing just those changes, regardless of how complicated the graph is away from the slab. The single-flip assignment can still be perfectly hidden at the level of individual labels when the graph has enough gates, as in [the product control](advantage.md).
