# Most price directions must reach edges independently

RED · Structural extension of [the shared-ports price test](../shared-ports/prices.md) · Candidate hand proof

The earlier test counts directions from switching alternating components. A single edge can carry a dense vector, and many edges can reuse the same vectors. **Even with unlimited reuse, polynomially many alternatives of polynomial order need almost full dimension in edge prices** on the chain family below. All vertex prices can be arbitrary dense vectors. This concerns a specific way of supplying prices. A small matching with unrestricted edge prices passes the test.

## Model and bound

Use the [chain slice](../shared-ports/slices.md) and [price model](../shared-ports/prices.md) at `bfeaf4c5b885cbd1e8a84aa80198a72831d23787`. Write $u=gk$ for $g$ chains of odd length $`k\ge3`$, with one third interaction and one probe per position. Fix the coefficient vector $`\theta`$ of that slice. The map $P$ inserts the $u$ probe prices at their third exits. For the mixed hull $K$, **any** compact nonempty convex summand $Q$ and positive scale $D$, test

```math
T(p)=h_K(D\theta+Pp)+h_Q(D\theta+Pp).
```

Each of $L$ alternatives uses an arbitrary finite loopless multigraph with arbitrary vertices required covered, required uncovered or free. Take the maximum $G(p)$ over all its feasible matchings and all alternatives. A matching $J$ in alternative $a$ has an arbitrary fixed edge-additive intercept plus a constant, and slope in the probe variables given by

```math
v_a+\sum_{w\ \mathrm{covered\ by}\ J} v_{a,w}+\sum_{e\in J}d_{a,e}.
```

All choices may depend on $K,Q,D$ but precede $p$. The slopes and intercepts may be real, the graphs different, and tie breaking arbitrary. Let $`V_a`$ count vertices. The new parameter $`t_a`$ is the dimension of the span $`W_a`$ of the edge vectors $`d_{a,e}`$. Use **any** such decomposition, including one minimizing dimension after shifting contributions onto vertices. There is no bound on the number of edges. Write $`C_a=(2V_a+1)^2`$ and $`M=2^{k-1}`$.

For every integer $`1\le j\le g`$ we get

```math
\frac{15}{16}\ \le\ L\exp\left(-\frac{(g-j+1)^2}{288\pi^2g}\right) +\sum_{a=1}^L\min\left(1,\ 2^{t_a}\sum_{d=j}^{g}\binom{g}{d} \left(\frac{2C_a}{M}\right)^d\right). \qquad (1)
```

This holds for exact agreement at all real $p$ at any one scale $D$. It also holds with absolute error at most $1/8$ on every point of the integer box $`\lVert p\rVert_\infty\le3D`$ for the explicit scale below. In the exact case rescale all objectives and all intercepts together using homogeneity to apply the finite result at that scale. Vertex counts and edge dimensions are unchanged.

**Consequences.** Put $`V=\max_a V_a`$ and $`t=\max_a t_a`$. Taking $g-j+1$ of order $`\sqrt{g\log(2L)}`$ with a sufficiently large constant makes the first term at most $1/4$. If this requires more than $g$, the next estimate is vacuous. Otherwise, when $`2(2V+1)^2\le M`$, bound the inner sum by $`2^g(2(2V+1)^2/M)^j`$. Taking logarithms gives

```math
t\ \ge\ u-O\left(g\log(2V+2)+k\sqrt{g\log(2L)}+\log(2L)\right). \qquad (2)
```

If the size condition fails the first error term already absorbs $u$. In particular for polynomial $V,L$ and odd $k$ of order $`u^{1/3}`$ we require $`t\ge u-O(u^{2/3}\log u)`$. One can take $`g=k^2`$. For any fixed $`0\lt\epsilon\lt1`$ and polynomial vertex bound, choosing odd $k$ of order $`\log u`$ with a sufficiently large constant forces $`L\ge 2^{\Omega_\epsilon(g)}`$ if $`t\le(1-\epsilon)u`$. Indeed choose $`j=\lceil(1-\epsilon/2)g\rceil`$, so each mask term is at most $`2^{-\epsilon u/4}`$ for large constants and lengths. The two conclusions quantify the cost of using a smaller space of edge prices even with arbitrary changes of graph between alternatives.

## The slice and an integer neighborhood

Here is the part inherited from the chain argument. Link consecutive bits by pairing the second port row of one to the first of the next. On linked rows allow just the link or the own exit. Penalize violations and disagreements on the first two ports by $u+1$, and disagreements on the third by one. For any fixed third flags, all strong conditions can hold with all bits zero, at cost at most $u$. Thus no strong violation wins. The bits agree along each chain and either choice extends at every third-flag vector. At scale $D$ a block has value

```math
\max_{x\in\{0,1\},\,y\in\{0,1\}^k} \left(p_i\cdot y-D\sum_\ell |x-y_\ell|\right).
```

Independently in each block choose a binary mask $`m_i`$ with an even number of zeros, uniformly among $M$ possibilities. There is a one because $k$ is odd. Use pin prices $b$ zero on the ones and evenly split between $2$ and $-2$ on the zeros, in index order. Near $Db$, within open sup radius $D$, each pinned flag is fixed and the others equal the block bit given that bit. The two pinned costs balance. Hence the mixed support is affine plus $`\sum_i\max(0,m_i\cdot(p_i-Db_i))`$. Fix one pivot at a one in each mask. The $n=u-g$ tangent vectors $`b_\ell`$ are coordinate vectors at nonpivots minus the corresponding mask entry times the pivot vector of that block.

Subtract from $G,T$ the affine form of any one point of $Q$. Write $q$ for its translated support contribution. Choose an integer $H$ at least one plus the largest coordinate width of $`P^\top Q`$. Then $q$ is convex and $(H-1)$-Lipschitz in the one-norm and $T$ is $H$-Lipschitz. Choose the following positive scales.

```math
\begin{aligned}
\tau&=1/(512g^2), & \delta&=\tau/(64g^2u),\\[0pt]
R&=1024Hg, & B&=4Rg,\\[0pt]
N&=\lceil 16Hn/\delta\rceil, & A&=\lceil 32ngH(B+1)/\delta\rceil,\\[0pt]
D&=4(n+1)(N+1)A. \end{aligned}
```

All prices used below fit the integer test box after rounding, including the neighbors used to bound selected slopes. On centers $`p=Db+A\sum_\ell r_\ell b_\ell`$ with $`r_\ell`$ ranging from one to $N$, all tangent neighbors at step $A$ and pivot shifts of size $B+1$ are within the open neighborhood since $`n(N+1)A+B+1\lt D`$. The average of each centered second difference of $q$ at step $A$ is at most $4HA/N$, by telescoping the first differences along that grid line. Fix a common center where the sum is at most $`\delta A/4`$. These differences are also those of $T$ since the mixed hinges remain tied along tangent lines.

## A subspace for all nearby winners of one alternative

Take every integer pivot shift of size at most $B$ in sup norm. Select one winning affine form at each shifted point. A selected slope has sup norm at most $H+1/4$, by comparing the form with $G$ at both adjacent unit shifts in every coordinate. At the center every such form has value at least $T(p)-4gH(B+1)$, by the error bound and the two Lipschitz bounds.

For each alternative that wins somewhere, fix one of its selected matchings as reference. Compare any other selected matching of that alternative to it. Decompose the slope difference into signed changes $`c_l`$ on alternating components. Switching any subset gives two feasible matchings of this alternative with the same combined value at the center. Each $`c_l`$ belongs to $`W_a`$ plus one of at most $`C_a`$ endpoint vectors, since at most two vertex saturations change. For each tangent direction switch the subset that orients its contributions positively. Evaluating the two new forms at opposite neighbors bounds their sum by the two values of $G$. Thus

```math
A\sum_{l,\ell}|b_\ell\cdot c_l| \le \delta A/4+n\left(8gH(B+1)+1/4\right)\le \delta A. \qquad (3)
```

The important bound is on **total** transverse change, allowing an arbitrary number of tiny components. For a comparison with $`s\ge1`$ components divide $`c_l`$ by

```math
\omega_l=\frac1{2s}+\frac{\sum_\ell|b_\ell\cdot c_l|}{2\delta}.
```

The weights sum to at most one. Each resulting vector $v$ has total absolute tangent residual at most $`2\delta`$ and belongs to $`W_a`$ plus the span of one endpoint vector. Every selected slope difference from the reference is a convex combination of such vectors and zero. This includes identical matchings.

Form the matrix of pivot coordinates of all these normalized vectors as rows. Among **all** square minors $E$, including the empty one, maximize $`|\det E|/\tau^d`$ where $d$ is the order. Let $U$ be the span in $`\mathbb R^g`$ of the $d$ selected rows. It has dimension $d$.

* Every row is within sup distance $`\tau`$ of $U$. Interpolate on the $d$ selected columns. Each remaining residual is a bordered determinant divided by $`\det E`$, hence bounded by $`\tau`$. For order zero this is the one-entry comparison.
* Each entry of $`E^{-1}`$ has magnitude at most $`1/\tau`$ by the cofactor comparison. This assertion is used only at positive order.

In particular, the pivot parts of all selected slopes for this alternative lie within $`\tau`$ of the same translate of $U$. For a never selected alternative set $d=0$ and assign it no probes.

## High dimension costs many masks

Suppose the minor has order $`d\ge j`$. Project to the **entire** $d$ blocks selected by its columns. The corresponding normalized vectors lie in the projection of $`W_a`$ plus the span of $d$ endpoint vectors. This subspace has dimension at most $`t_a+d`$. Take the linear combination of the $d$ rows whose pivot coordinates on these blocks are all one. Its coefficients have magnitude at most $`d/\tau`$. Each tangent residual of the combination is at most $`2d^2\delta/\tau\le1/(32u)`$. Thus the concatenation of those $d$ masks is within this sup distance of the subspace.

A fixed subspace of dimension $`b\le u`$ has at most $`2^b`$ binary vectors this close. Choose $b$ coordinate positions with a largest absolute basis minor. All other coordinates of a point in the subspace are linear combinations of the selected ones with coefficients of magnitude at most one by Cramer's rule. If two such binary vectors agree there, their distance is at most $`2(b+1)/(32u)\lt1`$, forcing equality. This also handles dimension zero.

For each choice of $d$ blocks and ordered list of $d$ endpoint vectors the subspace is fixed **before** the masks. The center and winning matchings need not be fixed. There are at most $`2^{t_a+d}`$ eligible mask tuples among $`M^d`$. The union bound is exactly the second term per alternative in (1).

## Low dimension costs many sign choices

Fix the masks and center. Draw a standard Gaussian vector $X$ in $`\mathbb R^g`$ only for counting. If $`\lVert X\rVert_\infty\le4g`$, round $RX$ to the nearest integer vector and give $X$ to the selected winner there. This event has probability at least $15/16$ by the union bound and the second moment. In this paragraph perturbations of the center use just the pivot coordinates.

Suppose $X,Y$ are assigned to the same alternative and have the same orthogonal projection onto its $U$. Put $`v_X,v_Y`$ for the two selected pivot slopes. The forms chosen by rounding are within $2Hg$ of $T$ at the corresponding unrounded points, using the bound on their slopes, the error $1/8$ and the rounding distance at most $g/2$ in one-norm. At the unrounded midpoint each form is at most $2Hg$ above $T$, by the same comparison with a nearest integer point. The block hinges give the following lower bound on the midpoint gap because $q$ is convex. The upper bound follows by subtracting the two affine midpoint values.

```math
\begin{aligned}
R\,J(X,Y)&\le T(p+RX)+T(p+RY)-2T(p+R(X+Y)/2)\\[0pt]
&\le (R/2)(X-Y)\cdot(v_X-v_Y)+8Hg,\\[0pt]
J(X,Y)&=\tfrac12(\lVert X\rVert_1+\lVert Y\rVert_1-\lVert X+Y\rVert_1). \end{aligned}
```

The common projection kills the difference of the interpolated slopes. Since $`\lVert X-Y\rVert_1\le8g^2`$, it follows that $`J(X,Y)\le 8g^2\tau+8Hg/R\lt1/12`$.

Write $S$ for orthogonal projection onto $U$. For the probability estimate take $Y=SX+(I-S)Z$ with $Z$ an independent standard Gaussian. Conditional on $SX$ these are independent copies with the same projection. If the assignment probability of this alternative is $`\lambda`$, both are assigned to it with probability at least $`\lambda^2`$ by Jensen. On the other hand, using the one-dimensional Gaussian absolute moment and $`\mathrm{tr}(S)=d`$,

```math
\mathbb E J=\sqrt{2/\pi}\sum_{i=1}^g \left(1-\sqrt{(1+S_{ii})/2}\right) \ge (g-d)/6.
```

Each coordinate contribution is zero for equal signs and the smaller absolute value for opposite signs. It is piecewise linear and one-Lipschitz in its two entries for the Euclidean norm. The sum is $`\sqrt g`$-Lipschitz. The map from $(X,Z)$ to $(X,Y)$ has norm at most $`\sqrt2`$.

For completeness, a piecewise linear $C$-Lipschitz function $f$ of a standard Gaussian $`G_0`$ has lower-tail bound $`\exp(-2t^2/(\pi^2 C^2))`$ at distance $t$ below its mean. Take an independent $`G_1`$ and rotate from $`G_0`$ to $`G_1`$ along $`G(s)=G_0\cos s+G_1\sin s`$ for $`0\le s\le\pi/2`$. Jensen bounds the exponential moment of $`\mathbb E f-f(G_0)`$ at parameter $`l\gt0`$ by that of $`f(G_1)-f(G_0)`$. Integrate the derivative on the arc and apply Jensen again with normalized arc length. At each $s$, the derivative is the gradient dotted with an independent standard Gaussian velocity. Its conditional variance is at most $`C^2`$. The arc integral is valid by absolute continuity and the exceptional linear boundaries have Gaussian measure zero. This gives the moment bound $`\exp(l^2\pi^2 C^2/8)`$. Optimizing Markov's bound proves the claim.

When $`d\lt j`$, the necessary gap below the mean is at least $(g-d)/12$. Use $`C^2=2g`$ and take the square root to get $`\lambda\le\exp(-(g-j+1)^2/(288\pi^2g))`$. Summing assignment probabilities and averaging over the masks gives (1). Neither the represented function nor its approximation uses randomness. Both the determinant and the Gaussian are proof devices.

## Controls, resources and limits

* The **same probes** after deleting the third products leave a sum of independent positive parts, one priced vertex with a private neighbor per probe. The other fixed penalties can all vanish at each flag word. Its edge dimension is zero. At three products the [two-path matching control](../shared-ports/slices.md) has $4k+8$ vertices and $6k+7$ edges per chain. A perfect matching uses a path for one value of the common bit and chooses each exit flag on parallel arcs along that path. The price at a one flag includes the corresponding basis vector. This gives dimension at most $u$ with one graph and preserves every optimizing bit and flag combination. The two controls refer to the specified slices and $Q$ a point.
* Adding **any common summand** keeps the lower bound after replacing $Q$ and choosing $H$ again. It need not keep an upper bound. For example, a common box of independent probe segments remains inexpensive on both controls by one disjoint vertex-priced optional edge per segment. The role of scale in the approximate result is essential. The proof preserves the same probe directions when passing between product and XOR by the dual coordinate change. If a new observation mixes vertex prices into edge prices, the charge is on the resulting map.
* All scales have $`O(\log(uH+2))`$ bits. The original mixed coordinate list with padding takes $`O(u^2)`$ entries. The fixed penalties and the prices need $`O(\log(uH+2))`$ bits each. One can print an indicated test in polynomial time directly from the links and prices. The universal grid has exponentially many points and the proof supplies no efficient method of finding a bad one. The lower bound permits free preprocessing, arbitrary auxiliary vertices and arbitrary affine reinterpretations on the given probes. For an arbitrary lift there is no reason its edges must decompose into endpoint changes and a common space of low dimension.
* The new step beyond [the earlier count](../shared-ports/prices.md) is a bound on **dimension after reuse**, allowing even unboundedly many directly priced edges. The center and switching argument follows that work with smaller transverse tolerance. The determinant ratios use classical maximal minors, compare [Cortinovis, Kressner and Massei, section 1](https://arxiv.org/pdf/1902.02283v1#page=1). The Gaussian step is Pisier's rotation argument, compare [Bobkov and Volzone, Theorem 1.1](https://arxiv.org/pdf/2311.03506v1#page=2). The conditional two-probe use, variable minor order and pricing conclusion are deductions here. No priority or independent verification claim.


Run `python3 -B minors.py` in this directory. The independent arithmetic checks cover 36 scale choices, 220 small rational matrices including nearly dependent rows and all selected orders zero through three, and 3,996 local hinge tests. They exercise the interpolation and approximation constants. They do not certify the general determinant argument, the probability bound or the assembly of the matching model. Those remain hand proofs.
