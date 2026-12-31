# Many large negative faces with independent directions

**Necessary geometry, with no cover hypothesis.** Suppose $`R=C_n+Q`$ has a lift of polynomial size $b$. Fix any lift of $Q$ with $a$ inequalities. We use the [notation and conventions of selection](selection.md#1-selection-and-use) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c`, with $`D=D_n`$ and base-two logs.

For all sufficiently large $n$, put $`\alpha=2^{-48}`$ and fix any integer $`2\le r\le\alpha n`$. One can choose

```math
 L=\left\lfloor2^{\alpha n/r}\right\rfloor
 \quad\text{common prices, each retaining}\quad
 k=\left\lfloor\alpha n/\sqrt r\right\rfloor\quad\text{bits}.
```

For the corresponding faces $`F_i,H_i,F_i+H_i`$ of $`C_n,Q,R`$ and principal projections $`P_i`$, the following hold simultaneously.

* $`P_i F_i=C_k`$ and $`\dim P_iH_i\ge D_k-O(k\log(b+1))`$. In particular $`\dim H_i=\Omega(D/r)`$.
* $`W_i=\mathrm{span}(F_i-F_i)`$ is also the direction space of $`F_i+H_i`$. It contains $`\mathrm{span}(H_i-H_i)`$ and has dimension at most $`153k^2`$. Any at most $r$ of the $`W_i`$ form a direct sum.
* Within each $`H_i`$ and each $`F_i+H_i`$, **every** pair of preimages of distinct outputs in its respective original lift differs on more than
```math
 s=\left\lfloor\frac{\alpha n}{\log(16\max(1,a/D,b/D))}\right\rfloor
```
inequality slacks. At total cost $`O(D\log D)`$ this gives $`\Omega(n/\log\log n)`$ changed slacks.

The conclusion can also avoid any prescribed list of at most $`2^{\alpha n}`$ subspaces of codimension at least $`D/2`$, in the sense $`W_i\cap V=\{0\}`$ for each space and each price. The polynomial bound on $b$ is used only to ensure large dimension at the indicated scales.

## Why the negative face must be large

First consider any $`C_k+J`$ with positive lift cost at most $b$. Put $`j=\lfloor\log_{3/2}b\rfloor+1`$. If the direction span of $J$ has codimension $`h\ge2^{36}k(j+1)`$, it is a one-space list satisfying [selection (1)](selection.md#1-selection-and-use) with $j$ retained bits. In this range $`j\le k`$ automatically. The result would give $`b\ge(3/2)^j`$, impossible. Thus

```math
 \dim J\gt D_k-2^{36}k(j+1).                                        \qquad (1)
```

For any selected face $F$ at a generic price as in selection, $H$ denotes the corresponding face of $Q$. Then $`P(F+H)=C_k+PH`$ has a lift of cost at most $b$ by adding the attained face equation and taking the image. Apply (1) to $J=PH$. This argument works separately at every selected price. Since $`k\ge\sqrt{\alpha n}-1`$ and $b$ is polynomial, the loss is $`o(D_k)`$ uniformly in the stated range of $r$.

For a single face the [earlier dimension bound](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/rank.md) at `5165194a19e0aab44348d9392703b0d0cb44509c` had a logarithmic loss in the codimension threshold. The simultaneous [EXTRACT argument](../ud-extract/existence.md) at `fb0fdad00aa0b92ede98557f007aeae788981285` gives the stronger polylogarithmic dimension loss using a different certificate and the shifted transfer. The elementary (1) suffices here.

## One list for both lifts and all previous directions

On the homogeneous equation space of either lift, its linear output factors through changes of the inequality slacks. A direction of zero slack change permits an entire line through any feasible point. Its output vanishes by boundedness. Extend the resulting linear map to the full slack space and call its columns $`v_j`$. Thus an output difference changing only a specified set of slacks belongs to the span of the corresponding columns, irrespective of the preimages.

Write $A$ for the inequality count of this lift and $`B=\max(1,a/D,b/D)`$. For $`s\ge1`$ divide the columns into $`J=\lceil4sB\rceil`$ balanced groups, allowing empty groups. Each contains at most $`D/(4s)+1\le D/(2s)`$ columns. List all spans from unions of $s$ groups. They have codimension at least $`D/2`$ and their number is at most

```math
 \binom Js\le (5eB)^s\le 2^{\alpha n}.
```

They cover every change supported on at most $s$ slacks. Use both lists. For $s=0$ no list is needed. The grouping accounts for the $`\log(16B)`$ denominator. Compare the individual-subset test of [EXTRACT](../ud-extract/edges.md) at `a679ed13230ef75e15d69a5eeaec4c9ad9482842`, which instead forces the span of the remaining edge directions to miss only polylogarithmically many dimensions.

Choose each new face by selection, listing additionally every sum of at most $r-1$ previous $`W_i`$, including zero. These sums have dimension at most $`153rk^2\le D/2`$ and number at most $`(L+1)^{r-1}\le 2^{2\alpha n}`$. Together with both slack lists and the optional external list, there are at most $`4\cdot2^{2\alpha n}`$ spaces. The lower bound $`\lfloor h/(4n)\rfloor\ge n/32`$ for large $n$ suffices in selection (1) since $`2^{34}(k+\log(2M))\le 2^{34}(3\alpha n+3)`$ for this total count $M$.

Each new $`W_i`$ meets each listed space only at zero. Induction gives the direct sums by splitting off the last chosen member. At each price the generic perturbation ensures that all negative differences lie in $`W_i`$, so the sum face has direction space $`W_i`$. The two slack conclusions follow from the list construction. There is no change of either lift across the prices. The [previous location argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-062327-disjoint-fibers.md) at `d54c0b613be1c1006d164db92f84626e45b42dcb` obtains more disjoint negative faces inside a single direction space. Here the direction spaces themselves are independent in the stated groups. Two faces may still share a point.

## An adverse example with only twice the dimension in inequalities

The number and dimensions of the faces, independence in groups and many changed slacks alone are compatible with a small lift. We can even use a slight perturbation of a cube, a product of squares in even dimension. This isolates the missing requirement that the same prices also have specified correlation faces.

Take $`d=\lfloor D/(32r)\rfloor`$ and $t=D-d$. In a $D$-dimensional cube fix the first $t$ coordinates at endpoints and leave $d$ free. Choose at least $`2^{t/4}`$ patterns with pairwise Hamming distance greater than $`t/8`$. Greedy deletion of balls works since each ball has at most $`(8e)^{t/8}\le2^{3t/4}`$ patterns by the binomial estimate. Each face uses a set $`S_i`$ of $t$ active inequalities. For distinct choices,

```math
 |S_i\setminus S_j|\gt t/8\gt rd .                                    \qquad (2)
```

Slightly perturb the $2D$ inequality normals. All selected faces persist with the same defining sets. At a relative interior point of each old face the active rows are independent, so a nearby point meets the perturbed equalities by solving on their invertible minor, with all other inequalities still strict. The polytope stays bounded since some old normal has uniformly positive dot product on each unit direction, and it still has interior. The selected faces remain pairwise disjoint, since a sequence of arbitrarily small perturbations violating this would give by uniform boundedness a common point of the original two faces. These arguments use only finitely many sets for each $D$.

For a generic such perturbation, the kernels of the active rows in **any** $`p\le r`$ selected sets form a direct sum. Here is a verification of genericity. Stack the equations on $p$ unknown vectors requiring vector $i$ to be killed by rows $`S_i`$, together with the equation that their sum is zero. Full column rank of this system is a polynomial nonvanishing condition on the normals. To show it is possible for this tuple, assign disjoint coordinate blocks $`E_i`$ of dimension $d$. Restrict each normal to vanish on $`E_i`$ whenever its index belongs to $`S_i`$. All remaining entries are free.

For fixed $i$, the square minor on $`S_i`$ outside $`E_i`$ can be made invertible. For every other block $`E_j`$ in turn assign $d$ still unused rows in $`S_i\setminus S_j`$ to its coordinates, possible by (2). Assign remaining rows bijectively to coordinates outside all blocks. The associated permutation matrix respects all forced zeros. Thus each required determinant is a nonzero polynomial in the free entries. They can all be nonzero at once, making the kernels exactly the disjoint blocks. This proves the full column rank condition is attainable for each tuple separately. Finitely many nonzero minor polynomials can simultaneously avoid zero in any open neighborhood of the original normals.

Likewise take **every** $D$ normals independent. Each nonzero difference of outputs then changes at least $D+1$ slacks in this direct description. So $2D$ inequalities support exponentially many pairwise disjoint faces of dimension $`\Theta(D/r)`$ with independence in groups of $r$ and even this stronger slack distance. One can also avoid a finite list of sufficiently high codimension fixed **before** the perturbation by the same generic choice. We claim no avoidance guarantee for an adversarial list chosen after this example is fixed.

For background on deforming products of polygons see [Ziegler, Theorem 1.1 and Proposition 4.1, v1, 3 July 2004](https://arxiv.org/pdf/math/0407042v1#page=2). There the goal is preservation under a projection to four coordinates. The example here is a direct perturbation with a different rank condition. It supplies no lift of a sum with $`C_n`$. Nor does it give correlated winners at the prices in the first part. It rules out charging these geometric statistics alone.
