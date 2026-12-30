# A cheap addition can force large defects even after shallow removal

**Quantifiers.** Start with $`C_n`$. Choose a loss cap $0\le k\lt n$, integers $p,r\ge1$, and a threshold $D\ge0$. There is one rational polytope $Z$ in the same coordinates with the following property.

1. After seeing $Z$, take any finite sequence of maximizing faces and affine maps ending at exactly $`C_m`$, $m\ge n-k$. Apply the same normals and linear parts to $Z$, splitting translations as necessary. Call the resulting addition $Z'$. Every maximizing face includes all ties. There is no requirement that the map be a coordinate selector.
2. Add any other nonempty polytope $Y$ and allow any actual decomposition $`Z'+Y=Q+\sum_j S_j`$ chosen at this stage. Suppose the removed supports meet the line budget below. The empty removal is allowed.
3. Choose any point $q\in Q$, and any one of the [row families](defect.md#rows-and-statement) on the $m$ labels with fixed $1\le h\le m$. Write $`\mathcal F=\{A: |A|\ge h,\ h_Q(w_A)-w_A\cdot q\le D\}`$.

Set

```math
H=r\left\lceil 2^{(2k+2)/r}\right\rceil,\qquad
c=n+nH\lceil\log_2 n\rceil .
```

Then

```math
\mathrm{VC}(\mathcal F)\le \sqrt{2(c+1)},\qquad
\mathrm{VC}(\mathcal F)\le 2H+1\quad\text{for a coordinate selector}.\qquad (4)
```

Here the second assertion applies when the composite map selects any $m$ bits and their pair products, with relabeling allowed. It also applies after undoing a prescribed invertible change of price coordinates. Each bound on the largest shattered size $s$ gives the count $`|\mathcal F|\le\sum_{i\le s}\binom mi`$, hence the same list, distribution and information bounds as in [the positive-lift test](defect.md#sparse-exceptions-many-possible-points-and-adaptivity). They now hold for a **cheap added term itself**, without a small lift premise for the sum with the target.

For $`k\le C\log_2 n`$ with fixed $C$ and any fixed $0\lt\epsilon\lt1/2$, choose integer $r$ with $C/r\lt\epsilon/4$. The good family has binary log size $`O(n^{1/2+\epsilon})`$ for all maps and $`O(n^\epsilon)`$ for coordinate selectors. This uses $`H=O_r(n^{2C/r})`$ and the elementary binomial sum bound $`(m+1)^{s+1}`$. In particular one addition spoils every distribution of positive min-entropy rate, even chosen last, for every point and every subexponential list. The fraction of rows with low defect is exponentially small in that regime. A point mass at a row can always use an exact optimizer. See [the small-block escape](escape.md) for a larger distribution left entirely unspoiled by this addition.

## Costs and line budget

Put $`M=2^p`$. Let $B$ be the least power of two at least $`4n^2`$, and use

```math
G=8MB^3,\qquad N=2BG,\qquad K=2(\lceil D\rceil+1).
```

For each removed support allow a signed real affine and maximum circuit with unrestricted reuse, counting every physical maximum with $f$ slots by $`\binom f2`$. Let $`B_{ji}`$ be the total at height $i$ measured by maximum gates on a longest path, including paths from constants. Even allow a last free maximum over $`L_j`$ outputs sharing that DAG. Require

```math
\sum_j\left(L_j\prod_i(1+B_{ji})-1\right)\lt M/2 .\qquad (5)
```

It suffices that the circuits approximate those terminal supports on the integer box of radius $`8nGB^2`$ with sum of uniform absolute errors $E\lt G$. For exact real supports there is no box restriction. A circuit as above has at most the indicated number of breakpoints on any affine line by the common refinement in [depth.md](../deep-summand/depth.md#accounting-for-one-network) at bb5e533ce46c6439ec5c783fd82d2e5d04d83891. Summing approximate outputs uses the union of their knots. More generally only that total line bound and the stated approximation are needed. With $p=n$, (5) includes polynomially many polynomial-size bounded-depth terms, indeed polynomial budgets with maximum depth $`o(n/\log n)`$. For a known polynomial piece budget one may instead take $p=O(\log n)$ large enough for (5).

The construction uses the [sparse masks](masks.md) in dimension $`n+\binom n2`$. Each is zero on singles, with pair entries a product of two ternary vectors on disjoint supports of size at most $2r$ each, and zero elsewhere. Include every sign. There are $`J\le (2n+1)^{4r}`$ masks by padded signed lists. For **each ordered pair** $U,V$ include the polygon

```math
Z(U,V)=\mathrm{conv}\{K(2GiV-i^2U):-N\le i\le N,\ i\in\mathbb Z\}.
```

Take their Minkowski sum $Z$. The [folded polygon](../deep-summand/depth.md#a-folded-lift) for indices $0,\ldots,2N$ followed by the translation of the parameter $i=j-N$ gives each lift with $`2\log_2(2N)+2`$ inequalities. The output is affine in $`j,j^2`$. There are at most $`J^2`$ lifts, $`O(J^2(p+\log(2n)+r^2))`$ nonzeros including sparse output sums, and coefficient bits $`O(p+\log(2n)+\log(2+D))`$ per entry, plus logarithmic indices in the printed size. Enumeration takes polynomial time in those lengths using nested lists and the fold equations. All outputs can be integral on the listed generators. The threshold dependence enters through $K$, which must be paid. A fixed finite addition cannot cover an unbounded threshold. For fixed $r$, polynomial $p$ and polynomial bit length of $K$ this is a polynomial lift. At a prescribed polynomial piece budget with polynomial $D$ even the coordinate magnitudes are polynomial. The construction does not depend on any selected normals, map or test prices.

## Two small endpoint defects force proportional readings

By [the mask lemma](masks.md) there is a sublist of masks annihilated by **every** pulled exposure, with images spanning a subspace $W$ of codimension at most $c$ in terminal coordinates. Each witnessed image is an alternating sum of four terminal binary generators, hence integral. Every polygon built from two such masks stays whole, because each pulled score vanishes on it. For a sum the maximizing face is the sum of maximizing faces by additivity of nonnegative deficits. This remains true through projections by linearity, and also for a sequence with tied faces. Translations of a surviving polygon can be placed in the remaining summand.

For each terminal row take its vector of evaluations on these images. All entries have magnitude at most $B$, since on any binary generator $`|2ht-t^2|\le m^2`$. I claim the evaluation vectors of the good rows span at most a line. If two are independent, select two witnessed masks with an invertible evaluation matrix. Denote their terminal images again by $U,V$. By swapping and signing the masks one can arrange

```math
\begin{pmatrix} w\cdot U&w\cdot V\\[0pt] w'\cdot U&w'\cdot V\end{pmatrix}
=\begin{pmatrix}a&b\\[0pt]c'&d\end{pmatrix},\qquad a\ge1,\qquad \Delta=ad-bc'\ne0.
```

Here $w,w'$ are the two row prices. Consider $`w(s)=(1-s)w+sw'`$ for $`0\le s\le1/(4B)`$. Its first reading $u(s)$ stays at least $1/2$ by the coefficient bound. The ratio of its second reading to the first varies continuously in $[-2B,2B]$. The endpoint ratios differ by

```math
\frac{|\Delta|}{4B a\,u(1/(4B))}\ge\frac1{4B^3}
```

by direct subtraction and integrality. Thus this interval contains $i/G$ for at least $M+1$ consecutive integer indices in $[-N,N]$. On those indices use the integral prices

```math
P_i=\mathrm{sign}(\Delta)\big((dG-c'i)w+(ai-bG)w'\big).
```

The readings on $U,V$ are exactly $`|\Delta|(G,i)`$. The coefficients of $w,w'$ are nonnegative with sum at most $`2G|\Delta|`$. Indeed the positive multiple $`G|\Delta|w(s)/u(s)`$ has those same readings when the ratio is $i/G$, and invertibility makes the coefficients unique. Since the input prices have sup norm at most $2n$ and $`|\Delta|\le2B^2`$, the box above suffices.

The residual defect $`f(P)=h_Q(P)-P\cdot q`$ is nonnegative and sublinear. Small endpoint defects therefore imply

```math
0\le f(P_i)\le 2DG|\Delta| .
```

The designated surviving polygon contributes exactly $`KG|\Delta|i^2`$ there, since index $j$ scores $`KG|\Delta|(2ji-j^2)`$. The rest of $`h_{Z'+Y}(P_i)-P_i\cdot q`$ is a convex function of $i$, including the linear subtraction. Its second difference is nonnegative.

Among the $M/2$ disjoint open intervals of length two starting at alternate samples, (5) leaves one with no knot of the summed approximate removal. That sum is affine through the two endpoints by continuity. The true removal then has second difference at most $4E$. Hence $`f(P_i)`$ has second difference at least

```math
2KG|\Delta|-4E\ \gt\ 4DG|\Delta|.
```

This contradicts the upper bound at the two outer samples and nonnegativity at the center. The argument prices the **amplitude** of the residual at the two given row prices, without choosing a new line after discarding those endpoints. It also covers exact removals made before a sequence if their supports have the stated all-real circuits. Apply the sequence to every term and use [FACE's derivative with all ties](../face-transfer/directions.md#applying-the-same-direction-on-both-sides) at be060ebd61fe5310eb9156d82b0eb2715928a859. Use zero error in this transfer. Approximate starting circuits do not supply derivatives.

## From readings to the row count

The dimension of the span of the good prices is now at most $c+1$ by restricting linear functionals to $W$. If their sets shatter $s$ terminal labels, projection to the singles and pairs on these labels spans dimension $`s+\binom s2`$. Indeed singleton traces give all single directions and two-element traces isolate each pair, with coefficients $2h-1$ and $-2$ nonzero. This proves the first bound in (4).

For a coordinate selector fix the deletion set after seeing the construction. If a shattered set has at least $2H+2$ labels, [the localized mask lemma](masks.md#localized-selector) gives at least two independent witnessed images supported entirely on its pairs. The same trace argument would then give two independent evaluation vectors on those masks. This proves the second bound.

## Scope and provenance

[RED, planes.md](../aligned-addition/planes.md) at 52440b3f7756e1ac2bcaa0e2320109752d47e68a already uses a surviving plane and a line-piece budget to protect a direction space from shallow removals. [FACE, windows.md](../vary-selector/windows.md) at 3f4cf0acfbd04c10782285618089db6f81e4c054 supplies the alternating rectangle witnesses and determinant probes. Count those ideas once. Here the line consists of **nonnegative combinations of two alleged low-defect prices** on a fixed, preinstalled polygon. This gives a quantitative threshold with terminal error, and combining many sparse witnesses gives a distributional obstruction. The direction span alone does not control defects of a particular point.

In an arbitrary pair add $Z$ to both terms, once to each, at the stated cost. Use the same restrictions. The difference of supports is unchanged and (4) holds for each term with any further summands. Removing the entire common addition is still possible. Bounds (4)–(5) do not cover all polynomial lifts as removals. An unrestricted cheap addition can spoil the small-defect premise even in a control, as illustrated by [the matching comparison](controls.md#matching-and-changes-of-presentation). The claim is about this obstruction test alone.
