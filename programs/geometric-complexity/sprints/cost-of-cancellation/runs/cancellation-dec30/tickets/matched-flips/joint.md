# Joint calibration ranks across a tree

**Signed · author theorem.** This sharpens the tree estimate in [(25)](changes.md) by using two properties of the matched test. A destination can choose the identity of its flipped pair as well as whether to flip. Also, a cut can lose only its own connectivity in rank, however many other cuts have already been made.

Use the same reference, matching, actual incident choices and gate costs as in [the repair theorem](repair.md). Write $C$ here for the check space $`K^\perp`$ of [(24)](changes.md), for **any** $`B\subseteq K\subseteq\ker U^\top`$. For $`A\subseteq J`$, write $`C[A]`$ for checks supported on $A$, and $`c(A)=\sum_{g\in A}c_g`$. At each matched destination $p$ define a linear calibration map to the $e$ data coordinates by

```math
   \Phi_p(z)_h=z^\top R_p(w_{p,h}),\qquad
   r_p(A)=\dim\Phi_p(C[A]),\qquad
   a(A)=\frac{1}{l}\sum_{p\in P}r_p(A).
```

Here $`w_{p,h}`$ changes the specified pair of bits at $p$ alone. The map is defined on all gate vectors. Its restriction to $`\mathop{\mathrm{im}}U`$ is an isomorphism by [(12)](repair.md), so $`a(J)=e`$.

## Bound

For every $A$ with $`a=a(A)\gt0`$ put $`h=\dim C[A]`$. Choose **any** tree as in (25), of maximum edge connectivity $`\tau`$ for $K$, equivalently for $C$. Put $`b=2(\tau+1)`$, $`L=\lceil\log_2(2h/a)\rceil`$. Then

```math
   \boxed{\displaystyle
         l a\le 8(L+1)\,\frac{b}{\log_2(1+b)}\,c(A).}                     \qquad (30)
```

The depth factor uses the ratio of available dimensions to retained rank. For $`A=J`$ at balanced sizes, with polynomially many actual backward lines modulo separate terms, the consequence is

```math
      G=\Omega\left(
        \frac{n^3\log(2+\tau)}
        {(\tau+1)\log n\,(1+\log(G/e))}
                    \right).                                             \qquad (31)
```

In particular $`G=O(D\log D)`$ requires $`\tau+1=\Omega(n/(\log n\log\log n))`$ for **every** intermediate $K$ and every tree. Indeed $`G/e=O(\log n)`$ first forces $`\tau+1=\Omega(n/(\log^2 n\log\log n))`$, hence $`\log(2+\tau)=\Omega(\log n)`$. Even one choice with $`\tau=o(n/(\log n\log\log n))`$ gives a diverging gain over counting. For bounded width and $`h=O(e)`$ the lower bound is $`\Omega(n^3/\log n)`$ directly from (30). Equation [(22)](directions.md) remains stronger at the endpoint $`K=\ker U^\top`$, where the entire bank product can be used on each group.

## Pay for all calibrations on the same support

For every set $S$ of labels,

```math
                 \sum_{p\in P}\log_2(1+r_p(S))\le4c(S).                   \qquad (32)
```

Take a basis of $`C[S]`$ and form the list of readings at a destination by applying all these checks to $`R_p(w)`$. On the matched slab the list depends only on the chosen pair at $p$, since the checks annihilate $B$. The unchanged pair gives zero. The other possible lists include $`r_p(S)`$ independent vectors by column rank of the calibration matrix. Thus some fixed linear transformation for each $p$ sends the chosen lists to zero and the respective standard units. Make the choices simultaneously over all $p$. This gives $`\prod_p(1+r_p(S))`$ different binary vectors, a product of vertex sets of simplices.

Each gate contributes to the **entire** list by a single linear map on its anchored response vector. Even with many checks, the number of pieces in the affine cover multiplies once per gate and the dimension adds once per gate, using the four corners as in [(13)](repair.md). A $k$-dimensional affine space contains at most $`2^k`$ binary points by projection onto independent coordinates. This proves (32). In particular, for any $`b\ge1`$,

```math
          \sum_{p\in P}\min(b,r_p(S))
                \le4\frac{b}{\log_2(1+b)}c(S) .                            \qquad (33)
```

Use concavity of $`\log_2(1+x)`$ between zero and $b$, then monotonicity above $b$.

## Rank lost on one cut

Suppose an edge has sides $`H,\bar H`$. For any current set $S$, even after earlier deletions,

```math
          r_p(S)\le r_p(S\cap H)+r_p(S\cap\bar H)+\lambda_C(H).             \qquad (34)
```

Indeed $`C[H]+C[\bar H]`$ has codimension $`\lambda_C(H)`$ in $C$. Its intersection with $`C[S]`$ is precisely $`C[S\cap H]+C[S\cap\bar H]`$, since the two terms have disjoint support. Intersecting loses at most this codimension and applying a linear map cannot increase the loss. [RankCut.lean](RankCut.lean) proves (34) for arbitrary linear maps over a field, including the restriction to $S$ and the cut dimension formula used here.

## Proof of (30)

Give unit mass to $h$ coordinates of $A$ determining all of $`C[A]`$, chosen by taking independent rows of a basis matrix. Other leaves have zero mass. Every $`S\subseteq A`$ satisfies $`\dim C[S]\le\mathop{\mathrm{mass}}(S)`$, since the determining coordinates outside $S$ vanish there.

**Discard large scales.** Set $`s=b2^L`$. Partition by cutting at most $`2h/s`$ tree edges so each piece has mass at most $s$. Use the bottom-up construction of [the basis-leaf partition](directions.md#partition-by-basis-leaves), cutting off a surviving subtree as soon as its mass reaches $`s/2`$. Retain also the final root piece. Intersect the leaf sets with $A$. By (34) each cut decreases the sum of ranks by at most $`\tau`$ for each $p$. Since $`s\ge4(\tau+1)h/a`$, summing ranks over the pieces and all $p$ gives at least $`la/2`$.

**Small scales.** Split each remaining set of mass greater than $b$ at a centroid of its determining leaves in the original tree. The at most three branches partition this set into parts of at most half its mass. This uses at most two successive edge cuts within the current set. By (34) the rank of this node at $p$ exceeds the sum of the child ranks by at most $`2\tau`$, and trivially by at most its own rank. Stop when mass is at most $b$, where rank itself is at most $b$. Thus at each node $S$, including terminal nodes, at most $`\min(b,r_p(S))`$ is needed in addition to child ranks. Sum (33) over the nodes. At any depth the supports are disjoint, with total cost at most $`c(A)`$. There are at most $`L+1`$ depths, counting the initial pieces as depth zero. This bounds $`la/2`$ by $`4(L+1)b c(A)/\log_2(1+b)`$ and proves (30).

One can reduce $h$ while preserving all ranks by taking a coordinate set determining the common kernel of the $`\Phi_p`$ inside $C$, with size equal to its dimension. Delete these coordinates from $J$ to obtain $A$. Every check differs from one in $`C[A]`$ by a vector of this kernel, by matching the deleted values. Hence $`a(A)=e`$ and $h$ is exactly the joint calibration rank, even when $`\dim C`$ is larger. The connectivity in (34) is still measured on the original space.

All the inequalities hold for the actual choices in one graph. A large number of nonzero input rows or a large support of one invisible change alone gives no upper bound on the minimum connectivity. No small tree has been established for unrestricted signed graphs.
