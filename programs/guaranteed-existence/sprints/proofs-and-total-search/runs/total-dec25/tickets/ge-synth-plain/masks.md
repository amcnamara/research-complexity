# Cheap interpolation and the cost of its residual

Take $M$ rows and $b$ holes with $`M\gt b\ge1`$. Allow all Boolean boards. A row is active when it contains a mark. For a set $S$ of rows let $`E_S`$ require every row in $S$ to be empty. For nonempty $S$ this is one legal plain refinement. A row mask in this section tests **all** $b$ holes.

Let $D(M,b)$ be the minimum of $`\sum_{S\ne\emptyset}|c_S|`$ subject to
```math
\sum_{S\ne\emptyset} c_S E_S=1
```
on boards with at most $b$ active rows. Each such **activity pattern** is realized without collisions, so equivalently require equality just on boards with at most one mark per hole. This equivalence concerns the specified masks. It permits no inference about other functions on the board. Equivalently the mask minimum is the maximum value at zero of a degree at most $b$ polynomial bounded by one in absolute value on the other grid points. This follows by finite-dimensional linear programming duality using the evaluation constraints below.

**Results.**

* Uniformly, $`\log D(M,b)=\Theta(b^2/M)`$. At $`M=b^2`$ there are explicit masks of mass at most 17.
* Their residual has ordinary literal mass at most 18. Charging the residual separately by discrepancies on at most $2b$ groups as in [Tripodo §7](https://hexagonmath.org/pdf/2611.01187v1#page=8) costs at least $`\exp(b/4)`$, even allowing optimal literal expansions of the individual discrepancies. See also [the recursion bound](recursion.md) for the effect of changing the block size.

These statements separate two costs in the transfer to the full cube. The second one is a lower bound under a decomposition rule. It leaves the unrestricted collision expansion cost open.

## Extrapolation on integers

Symmetrize over rows without increasing mass. If $`w_s`$ denotes the total coefficient on subsets of size $s$, each such subset gets $`w_s/\binom Ms`$. On $h$ active rows the mean mask of size $s$ is
```math
p_h(s)=\binom{M-s}{h}/\binom Mh .
```
For $`0\le h\le b`$ these polynomials of distinct degrees form a basis and $`p_h(0)=1`$. Thus the problem is to evaluate degree at most $b$ at zero by a weighted sum of evaluations on the integers from one to $M$. This also explains why repeated hits in one row must be counted only once.

**Square interpolation nodes.** Use the support of [Špalek's dual polynomial for OR, v1, Lemmas 4–5 and Theorem 6](https://arxiv.org/pdf/0803.4516v1#page=3), written as interpolation weights. This is the classical square-node construction with one extra point. At $`M=b^2`$ use interpolation on $`1^2,2^2,\ldots,b^2`$ and the extra node 2. For these $b+1$ nodes take $`w_s=\prod_{t\ne s} t/(t-s)`$. Before inserting 2 the absolute weight at $`s=j^2`$ is
```math
\frac{2(b!)^2}{(b-j)!(b+j)!}\le 2 ,
```
by factoring the differences of squares. Inserting 2 multiplies it by $`2/|j^2-2|`$. Summing over the squares costs at most eight since $`j^2-2\ge j(j-1)`$ for $`j\ge2`$. The weights sum to one, so the extra weight costs at most nine. The restriction $`M\gt b`$ implies $`b\ge2`$ here.

The full expansion has at most $`2^M`$ terms of width at most $Mb$. Computing a coefficient by the product and binomial formulas takes polynomial time in $M,b$ and $`O(M+b\log M)`$ bits suffice per rational numerator and denominator. This is a mass bound. It promises no polynomial list of monomials.

## A discrete lower test

We use uniform discrete orthogonal polynomials, the Gram case of the [Hahn family](https://dlmf.nist.gov/18.19). Here is the normalization and proof. For $`0\le k\lt t`$ use polynomial binomials, the unit forward difference $`\Delta`$ and
```math
F_k(y)=\binom yk\binom{t+k-1-y}{k},\qquad Q_k(x)=(\Delta^k F_k)(x-1).
```
On $1,\ldots,t$ the $`Q_k`$ are orthogonal and
```math
\begin{aligned}\space
Q_k(0)&=\binom{t+k}{k},\quad H_k=\sum_{x=1}^t Q_k(x)^2=\binom{2k}{k}\binom{t+k}{2k+1},\\[0pt]
\frac{Q_k(0)^2}{H_k}&=\frac{2k+1}{t}\prod_{j=1}^k\frac{t+j}{t-j}. \qquad (1)\space
\end{aligned}
```
Only $y=-1$ contributes to the first formula. For a polynomial $P$, expand differences and shift the summation index to get
```math
\sum_{x=1}^t Q_k(x)P(x)\space
=(-1)^k\sum_{y=k}^{t-1} F_k(y)\nabla^k P(y+1)
```
where $`\nabla`$ is the unit backward difference. The boundary terms vanish because $`F_k`$ is zero on $0,\ldots,k-1$ and $t,\ldots,t+k-1$. This gives orthogonality against smaller degrees. The leading coefficient of $`F_k`$ is $`(-1)^k/(k!)^2`$, so $`\nabla^k Q_k=(-1)^k\binom{2k}k`$. The sum of the $`F_k`$ values is $`\binom{t+k}{2k+1}`$ by counting subsets by their middle element. Factorial cancellation gives the ratio.

In particular any coefficients representing evaluation at zero through degree $b$ on $1,\ldots,t$ must have mass at least
```math
\sqrt{K_b(t)},\qquad\space
K_b(t)=\sum_{k=0}^b Q_k(0)^2/H_k\space
\ \ge\ \exp(b(b+1)/t)-1. \qquad (2)
```
Indeed their vector has these prescribed components along the normalized orthogonal vectors. Its absolute sum dominates its Euclidean norm. Each summand in (1) dominates the increment of the product there from $k-1$ to $k$ for $`k\ge1`$, and $`\log((t+j)/(t-j))\ge2j/t`$.

Apply (2) with $t=M$ when $`r=b^2/M\ge1`$. It gives $`\log D\ge r/4`$ since $`e^r-1\ge e^{r/2}`$. For smaller $r$ test the Chebyshev polynomial of degree $b$ scaled to $[1,M]$. Its absolute value at zero is $`\cosh(2b\tanh^{-1}(1/\sqrt M))\ge1+2r`$, while it is bounded by one on every node. This gives the asserted lower estimate.

## Uniform upper estimate

For $`M\lt 8b`$ take the nodes $1,\ldots,b+1$. The absolute weights are the binomial coefficients of order $b+1$ with the zeroth one omitted, so log mass is $O(b)=O(r)$. For larger $M$ use [Tripodo's exterior interpolation](https://hexagonmath.org/pdf/2611.01187v1#page=8) on the Chebyshev extrema of degree $b$ scaled to $[p,1]$. The absolute weight sum is
```math
W=\cosh(2b\tanh^{-1}\sqrt p)
```
by testing the alternating signs of the Lagrange weights against the scaled Chebyshev polynomial. At each node $u$ include each row independently with probability $u$. The mean mask on $h$ active rows is $`(1-u)^h`$, so this gives the low-occupancy identity including the empty mask. If its signed coefficient is $a$ then $`|a|\le W e^{-Mp}`$. For $`|a|\lt1`$, drop that mask and divide by $1-a$. The remaining mass is at most
```math
(W-|a|)/(1-|a|)=1+(W-1)/(1-|a|).
```

* For $`r\ge1`$ take $`p=16b^2/M^2`$. Then $`\sqrt p\le1/2`$, $`\log W\le12r`$ and $`|a|\le e^{-4r}`$.
* For $`r\le1/16`$ take $p=1/M$. Then $`\log W\le9r/2`$ by $`\log\cosh x\le x^2/2`$ and $`|a|\lt1/2`$.
* In between use the square construction on $`b^2`$ rows, ignoring additional rows. For $b=1$ one can instead use nodes $1,M$ at absolute sum $`(M+1)/(M-1)`$.

In each case $`\log D=O(r)`$. The selections encode a finite exact sum. No board is excluded from the cost of converting it to a plain identity.

## What it costs to repair a discrepancy on a few groups

Consider $b$ holes with $`b\ge2`$. For an arbitrary literal cube expansion of a function of the active-row pattern alone, the mass is at least the absolute coefficient sum of its unique multilinear polynomial in the empty-row indicators. This polynomial also attains that mass as an **ordinary** expansion. To see the lower bound, choose each row independently to be zero when its empty indicator $e$ is one, and a uniform singleton otherwise. A row cube with no positive literal has conditional mean $`a+(1-a)e`$ with $`0\le a\le1`$. A single positive literal gives at most $`(1-e)/b`$ with equality if consistent. More precisely its mean is either zero or that polynomial. Two positives give zero. The coefficient sum in absolute value is at most one in each case, and the products use disjoint variables. This proof allows all literal refinements and cancellations.

Let a function $G$ depend on a fixed set of $t$ nonempty disjoint groups of rows only through their activity, with possible additional requirements that other disjoint groups be inactive. Suppose $G$ vanishes when at most $b$ groups are active. Pin all rows outside one representative per group to zero. Now $G$ is a function of $t$ individual activity bits. Write $v$ for its all-active value after restriction. Necessarily $`t\gt b`$ if $`v\ne0`$. The nonconstant empty-row monomials in its polynomial, with coefficients negated and divided by $v$, solve the preceding extrapolation problem. Thus
```math
\|G\|_\square\ge |v|(1+D(t,b)).
```
In particular, if $`t\le2b`$, just the $k=b$ summand of (1) gives $`D(t,b)\ge\exp(b/4)`$. Here $`(2b+1)/t\ge1`$ and $`b(b+1)/(2t)\ge b/4`$. When the original all-active board is killed by a required inactive group we only need the trivial zero lower bound at that board.

For any low-occupancy mask identity using nonempty masks the residual $`R=1-\sum c_S E_S`$ equals one on the all-active board. Hence **any** separately charged decomposition into these discrepancies with at most $2b$ groups costs at least $`e^{b/4}`$, by the triangle inequality. This covers grouping the whole conditional error in Tripodo's Lemma 18 before the split by first active bins. It also covers the pieces after that split, since the masks and the split depend only on bin activity with the prefix inactive. It permits cancellation within a piece, arbitrary real coefficients and even expansions by ordinary cubes. Mixing different partitions before charging can invalidate the hypothesis.

## Every residual on the square board

For $`M=b^2`$ the square masks give $`\|R\|_\square\le18`$. This does not yet charge legal collisions. Here are two explicit ways to complete the accounting.

* For a collision-only expansion partition by the first $b+1$ active rows, ignoring boards with fewer since $R$ vanishes there. For each such subset require the earlier skipped rows empty, a single negative cube. Use [Tripodo Lemma 17](https://hexagonmath.org/pdf/2611.01187v1#page=7) on $b+1$ singleton groups for their activity at collision cost at most $`2^{8b}`$. Multiply by the ordinary expansion of $R$. All surviving terms still contain two marks in one hole. Including the masks gives mass at most $`17+18\binom{b^2}{b+1}2^{8b}`$ on all boards.
* For plain cost allowing both source types, the full residual cost differs from the optimum $T$ by at most 17, by adding or subtracting the legal masks. Thus the subexponential all-board construction of [Tripodo Theorem 7](https://hexagonmath.org/pdf/2611.01187v1#page=2) also gives an upper bound of $`\exp(O(b\log\log b/\log b))`$ for this residual. This use of an existing proof gives no new unrestricted upper bound.

[Exact checks](masks.py) compute 464 discrete polynomials and their evaluation kernels, all 9,837 row cubes through eight holes starting at two, coupled discrepancies at $b=3,5,7,9$, square weights through 16 and at 32 and 64, and all 256 boards at $M=4,b=2$. For the latter the check uses actual collisions on the first three active rows. At $b=64$ the low-occupancy weight is less than 12. [Lean](Masks.lean) checks the row estimate as `Masks.projected` given the two conditional mean cases. The projection argument, Gram calculation and asymptotic bounds are hand proofs.
