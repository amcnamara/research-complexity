# A missing subspace forces an exact support test

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · author theorem, 1 January 2027. No bound on comparison lists, dimensions of lift fibers or numerical width is assumed. The estimate is deliberately coarse.

Use [the subset table and notation](spans.md#1-what-a-change-must-do). Fix $`t\ge2`$ and set

```math
 k=1+t+\binom t2,\qquad L=64k,\qquad h=L^{32}.
```

**If $`\dim\ker D\ge h`$, a single actual vertex and independent maps recover $t$ bits of the exact support test.** Equivalently, unless that test exists, the span of the listed reading differences, as quadratics on the $N$ subset labels, has dimension greater than $`1+N+\binom N2-h`$. This applies to *any* surviving cube and *any* list still attaining all its support values. [The conversion](spans.md) is part of the proof.

In particular, for each fixed $`\delta\gt0`$, take $`t=\lceil(2+2\delta)\log n/\log(3/2)\rceil`$. Reuse the test on $`\lceil m/t\rceil`$ blocks of $`m=\lfloor n/12\rfloor`$ bits, with zero padding as in [the first argument](rounds.md#3-length-and-physical-price). This gives $`(3/2)^{m/\lceil m/t\rceil}\ge n^{2+\delta}`$ for large $n$. Thus **any body escaping this price must have deficiency $`O_\delta(\log^{64} n)`$ on every such cube**. Different tests may miss different single hits. No restriction is made on entries at larger intersections. This necessary condition for escape is independent of the cost of its best lift. It leaves open the simultaneous price of retaining all these spans.

## 1. The space of polynomials

Take $h$ independent polynomials in $`Z=\ker D`$ and choose $h$ monomial coefficients witnessing their independence. Set all labels outside these monomials to zero. The resulting space $U$ has dimension $h$ in at most $2h$ variables. This restriction is a word substitution only. Whenever we find a polynomial of $U$, we use its preimage in $Z$ in the actual test. Include omitted zero labels in the [tight-mask argument](spans.md#2-all-identities-follow-from-tight-masks).

For $`P\in U`$ write $`B(P)`$ for the symmetric matrix of coefficients of products of distinct variables, with zero diagonal. Let $`r(P)`$ be the largest rank of a submatrix on disjoint row and column sets. Put $`R=L^6`$. We use a dichotomy.

1. There is a $k$-dimensional subspace $`W\subseteq U`$ with $`r(P)\ge R`$ for every nonzero $`P\in W`$.
2. There is a subspace $`W\subseteq U`$ of dimension at least $`h-k+1`$ with representations
   $`P=\sum_{\nu=1}^d F_\nu G_{\nu,P}`$ on the Boolean cube. The $`F_\nu`$ are fixed independent affine forms, $`d\le 4R+1`$, and $`G_{\nu,P}`$ are affine forms depending linearly on $P$.

**Proof of the dichotomy.** At any nonzero $P$ of rank $`r=r(P)\lt R`$, fix an invertible block $`A=B(P)_{I,J}`$ of order $r$ with disjoint indices. Use the following smooth functions of the current matrix $B$, on the open set where $`A=B_{I,J}`$ remains invertible.

```math
 E_{ij}(B)=B_{ij}-B_{i,J}A^{-1}B_{I,j},
 \qquad i\ne j,\quad i,j\notin I\cup J .                              \qquad (1)
```

For $r=0$ take just $`B_{ij}`$. All these functions vanish at rank $r$ by bordering the block. Take differentials on $U$.

If at some such point they have joint rank less than $k$, take their common tangent kernel for $W$. Off the exceptional indices and diagonal, each direction there is the differential of the product $`(B_{*,J}A^{-1})B_{I,*}`$. By the product rule it is a sum of at most $2r$ outer products, each with one factor fixed and the other linear in the direction. Restrict both factors to the outside indices and pad with zeros. Evaluate half of the corresponding quadratic form to get the required off-diagonal polynomial. Products incident with $`I\cup J`$ can be grouped by one exceptional variable, costing at most $2r$ further fixed factors. Any diagonal correction is affine on the Boolean cube and can be included with the original affine part using the constant factor one. Passing to an independent sublist yields alternative 2.

Otherwise each rank stratum with such a pivot is contained locally in the zero set of $k$ functions with independent differentials. By the implicit function theorem it is covered by countably many smooth charts of dimension $`h-k`$ (allowing the charts to cover extra points). There are finitely many ranks and index choices. A generic linear map from $`\mathbb R^k`$ to $U$ has no nonzero image in those strata. Indeed normalize one nonzero input coordinate to one, rescaling the output too, which preserves the nonzero rank stratum. Specify that output in its chart, the remaining $`k-1`$ input coordinates, and the other $`k-1`$ columns of the linear map. The last column is forced. This uses $`(h-k)+(k-1)+h(k-1)=hk-1`$ real parameters per chart. The images have measure zero in dimension $hk$, by covering compact boxes on which the map is Lipschitz by cubes of side tending to zero. A generic map also has full column rank. This proves alternative 1.

## 2. Large ranks give all logical quadratics

We first arrange a common bipartition of the variables so that, for all nonzero $`P\in W`$, the rectangular block from left to right has rank at least $`s=8k^3`$. Choose independent fair sides. For fixed $P$ take a disjoint invertible block of size $R$. At least $`R/4`$ rows fall on the left except with probability at most $`e^{-R/10}`$. Given these rows, pick as many pivot columns in the original block. Their sides are still independent. At least a quarter fall on the right except with probability at most $`e^{-R/40}`$, giving rank at least $`R/16\ge s`$. The tail estimate on $m$ items follows by Markov applied to $`2^{-X}`$ for their selected count $X$, since $`2^{1/4}(3/4)\lt e^{-1/10}`$.

Success depends only on which minors of size $s$ vanish. There are at most $`M=(2h)^{2s}`$ minors. At most $`(1+sM)^k`$ patterns occur on $W$. For each realized set of nonzero minors take their product as a polynomial in $k$ parameters. These products are independent by evaluating at representatives ordered by set size, since an entry can be nonzero only under containment. Each variable has degree at most $`sM`$. The count follows. The union bound is strict since $`\log 2+k\log(1+sM)\lt R/40`$. For instance the left side is at most $`200ks\log L`$ with our parameters. Fix a successful partition.

**Sparse witnesses.** In this partition choose $k$ pairs $`u_j,v_j`$ of real vectors on the left and right respectively, using mutually disjoint coordinate supports. With $`P_1,\ldots,P_k`$ a basis, arrange for $`u_j^\top B(P_i)v_j=\mathbf1_{i=j}`$, and for every pairing between distinct pairs of vectors to be zero for every $`P\in W`$, including left with left and right with right.

Here are the details. After $`j-1`$ pairs, remove all previously used indices and impose orthogonality to all earlier vectors for every basis polynomial, separately on the two sides. This costs at most $`e=2k(j-1)`$ linear conditions per side. Choose each new vector with support at most $`e+k`$. Deleting at most $`2(k-1)(2k(k-1)+k)`$ earlier coordinates and restricting the two spaces by at most $`2e`$ conditions still leaves rank at least $k$ for every nonzero cross block, by $`s=8k^3`$.

On the restricted spaces there exists a left vector $u$ for which the $k$ evaluations $`u^\top B(P_i)`$ on the right are independent. Otherwise maximize their span dimension $`b\lt k`$ at $u$, take a basis from the list there, and take a nonzero combination $P$ whose evaluation vanishes there. At $`u+\tau w`$ for small nonzero $`\tau`$ the basis remains independent and the evaluation of $P$ divided by $`\tau`$ is the evaluation at $w$. Let $`\tau`$ tend to zero. Thus every evaluation of $P$ lies in that fixed $b$-space, contradicting rank at least $k$. To get sparse $u$, solve the left conditions by pivot variables. A nonzero minor of these evaluations is a nonzero polynomial of degree $k$ in the free variables. Keep only the variables of one monomial, at most $k$, and the at most $e$ pivots. On the right the $k$ prescribed evaluations and the earlier orthogonality conditions have a solution supported on at most $`e+k`$ indices by column elimination. This proves the induction.

**Boolean substitution.** Associate the pairs in order to $`1,y_i,y_i y_j`$ and split each monomial into two factors, each one or a logical variable. On the support of each of its two vectors assign the corresponding factor times a separate formal scalar per coordinate. On unused coordinates fix the helper bits of [the conversion](spans.md#1-what-a-change-must-do), using at most $20k$ labels, and set any remaining variables to zero. There is room since the rectangular rank alone is at least $s$. Reduce logical squares using $`y_i^2=y_i`$.

The determinant of the $k$ substituted coefficient lists in the logical monomial basis has degree at most $2k$ in the scalar variables. To see a square-free term of degree $2k$, specialize the scalars on each vector's support to that real vector times its own indeterminate. The coefficient of the product of all $2k$ indeterminates is one. Indeed each of the $k$ matrix entries contributing in a determinant term must have degree two, no squared indeterminate can contribute, pairings between distinct pairs vanish and the within-pair evaluations are the prescribed dual basis. Thus a degree-$2k$ term in the original scalars uses one coordinate per vector, with nonzero coefficient. Its coefficient survives multilinear reduction, by maximal degree. Some Boolean assignment of those scalars makes the determinant nonzero. This gives all logical quadratics in the substituted $W$, so [condition (1) of the conversion](spans.md#1-what-a-change-must-do) holds.

## 3. A few common factors give one positive multiplier

Use alternative 2. Write the two vectors of affine forms as

```math
 F(x)=f_0+\sum_i f_i x_i,\qquad G_P(x)=T_0(P)+\sum_i T_i(P)x_i,\qquad
 P(x)=F(x)^\top G_P(x).
```

Here $`f_i\in\mathbb R^d`$ are fixed, and $`T_i:W\to\mathbb R^d`$ are linear, with joint kernel zero including index zero. Put $`S=20k+kd`$.

**Reserve the constant.** From the nonconstant indices take a basis of the remaining $`f_i`$ of largest parallelepiped volume in their span, delete it, and repeat $8S$ times, allowing empty bases. Denote the union by $E$, with $`|E|\le8Sd`$. For every vector $u$,

```math
 \sum_{i\in E}|u^\top f_i|\ \ge 8S\max_{j\notin E,\ j\ne0}|u^\top f_j| .                            \qquad (2)
```

Indeed in each basis every final remaining vector has coefficients bounded by one in absolute value, by replacing one basis vector in the volume comparison. The empty case has only zero vectors left.

Reserve a further $20k$ indices for helpers. There are enough variables, since $h$ independent quadratic polynomials need at least $`\sqrt h-1`$ variables. Include four copies each of positive and negative literals and all four patterns per pair, as well as two pins and a zero. Restrict $W$ to the common kernel of $`T_0`$ and all $`T_i`$ on the reserved indices, including $E$. This leaves dimension at least

```math
 h-k+1-d(1+8Sd+20k)\gt kd^4 ,
```

using $`d\le5L^6`$. The remaining maps still have joint kernel zero.

**Obtain a common direction.** Greedily take a remaining map of maximal rank on the current space and restrict to its kernel. Until dimension zero, positive successive drops are nonincreasing integers at most $d$. There are more than $`kd^3`$ steps. Some constant stretch has length at least $`kd^2`$. On the space just before that stretch the maps of the stretch can be prescribed independently within their individual images. Indeed each already has rank equal to the common drop there, by maximality and monotonicity. Their combined rank is the sum of those ranks by the successive kernel restrictions.

From these nonzero images choose $k$ disjoint groups of at most $d$ indices each whose image sums are the same nonzero subspace. To see this, select a sublist of at most $d$ images spanning the current sum, delete them and repeat $kd$ times. There are enough indices. The sums are nested nonzero spaces, so $k$ consecutive sums have the same dimension and are equal. Fix a nonzero $u$ there.

Assign one group to each logical monomial of degree at most two, and all indices in that group the corresponding Boolean function, including the constant one for the empty monomial. There are at most $kd$ such indices. Use the indicated helper bits and set other nonreserved variables to zero. Whatever bits are later fixed on $E$, **every** logical quadratic $B(y)$ can now be realized as $`G_P(x(y))=u B(y)`$. For each group, prescribe its coefficient vectors to sum to the corresponding scalar times $u$. The maps are independent in the stated sense and the reserved coefficients are zero.

**Choose the sign.** Set the bits on $E$ to constants so the absolute constant contribution

```math
 \left|u^\top f_0+\sum_{i\in E}u^\top f_i x_i\right|
```

is at least half the sum in (2), by taking one endpoint of the range. If that sum is zero, the constant contribution is nonzero since (2) then kills all variable coefficients and the fixed forms were independent. Reverse $u$ if necessary. The resulting positive constant dominates four times the sum of the absolute values of all other used coefficients, since there are at most $S$ of them. In $`H(y)=u^\top F(x(y))`$, absorb positive constants directly. Rewrite any negative multiple of a literal or pair indicator as a negative constant plus its positive multiple of the complement. A complemented pair is a sum of three disjoint patterns. After subtracting the negative constants and expanding complements, the remaining constant is positive and at least the sum of nonconstant weights. Thus $H$ satisfies [equation (4)](spans.md#3-a-varying-positive-multiplier-still-gives-exact-zeros).

Taking $`B=1-j+2\binom j2`$ now gives precisely the asserted product. The [positive-mask and normalization argument](spans.md) completes the proof in both alternatives.

## 4. Comparison

The [triple-space estimate](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples/spaces.md) at `453ad2b8d287b9a6cea62667c75ff877b255fb41` groups signed labels and has a dimension loss depending on the size of the ambient cube. [The reviewed two-vertex rank estimate](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-rank/review.md) at `5484d957c6d4140c94ab82b02f382b3b2cc972ec` has a much smaller polylogarithmic loss for small **numerical width**. Here there is no such premise. Exact zeros on a single actual vertex suffice to contradict failure of the support test. Restricting to independent coefficient positions and using product labels have precedents there. The disjoint rank alternatives, Boolean determinant and common-factor grouping and their combination with the tight-mask identity are author arguments. Independent review and priority are open.
