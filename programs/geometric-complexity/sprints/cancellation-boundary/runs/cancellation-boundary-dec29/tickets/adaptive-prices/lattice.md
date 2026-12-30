# Independent adaptive graphs on one rational grid

**Candidate extension of the [separate procedure bounds](separate.md).** Both inequalities (3) and (4) there hold with the leading factor $2$ on their right sides replaced by $8$, for sufficiently fine rational data. Decisions on a finite grid can be completely arbitrary. The row height condition concerns questions asked along actual grid histories only. The conclusion still concerns independent observations in a single graph.

Use the notation and restrictions (1)–(2) of that proof. Assume each original question row pulled back to the $d$ scalar variables has rational entries with absolute numerators and positive denominators at most $`2^b`$. Constants, answers, graph data and bonuses may otherwise be real. Take any positive integer $Q$ satisfying

```math
\Lambda=d!\,2^{bd^2},\qquad\space
\delta=d^2\Lambda/Q\le\epsilon/(2^{14}H d^3). \qquad (1)
```

Require error at most $`\epsilon/128`$ in the scaled output units throughout the part of $`Q^{-1}\mathbb Z^d`$ in the test neighborhoods $`\|x-b_{\rm pin}\|_\infty\lt1/2`$. Here $`b_{\rm pin}`$ is the pin vector of a mask tuple, distinguished from the bit parameter. Thus denominator $Q$ on the original chain prices suffices. On menus denominator $kQ$ on original prices and error $`\epsilon/(128k)`$ suffice. Other blocks can be frozen at zero. The bound requires polynomial bit length in the dimension, row bit bound and bit length of an integer width bound. This concerns precision, even though the grid can contain exponentially many points.

## Two volumes attached to each prefix

Normalize, remove dependent questions and pad as in the real proof. Each actual normalized prefix of length $s$ has orthonormal question matrix $`T_s`$, and $`K_s=\ker T_s`$ has a rational defining system using the independent original rows and any added coordinate rows. There are only finitely many realized prefixes. A grid point in the tested domain satisfying these answers follows that prefix, including every original dependent question interspersed in it, by induction. Graph data are fixed on each final prefix.

Write $`\Gamma_s=\mathbb Z^d\cap K_s`$, with covolume $`D_s`$ in its Euclidean span, and $`D_0=1`$. Use covolume one in dimension zero. There are spanning vectors in $`\Gamma_s`$ with every coordinate bounded by $`\Lambda`$. Indeed clear row denominators and solve for pivot coordinates with one free entry equal to a nonzero determinant, just as in [the center argument](center.md#finite-precision-on-the-center-transcript). These vectors need not generate the whole lattice. Rounding real coefficients in this basis brackets any point within Euclidean distance $`\delta`$ by grid points on its affine fiber, whenever the fiber contains a grid point. The bracketing corners have the point in their convex hull. This also bounds the covering radius there by $`\delta`$.

At the next question let $`\ell_{s+1}`$ be the positive spacing of the values of its normalized row on $`\Gamma_s`$. There is a spacing because its restriction to $`K_s`$ is proportional to a rational linear form. Some spanning vector pairs nontrivially, so $`\ell_{s+1}\le\sqrt d\Lambda`$. The kernel is $`\Gamma_{s+1}`$. Adjoining a vector achieving that spacing to a lattice basis of the kernel gives a basis of $`\Gamma_s`$ by subtraction of integer multiples. The height in the unit question direction is exactly the spacing, hence

```math
D_s=\ell_{s+1}D_{s+1}.
```

This is a relation on one path. The spacings can change with the prefix. The next question is fixed **before** its answer, so at the first differing normalized answer of two histories their centers differ by at least the same spacing divided by $Q$ in that coordinate.

Use two cells at depth $s$.

* Around each realized answer prefix, take a box with side lengths $`\ell_j/Q`$ in coordinates $`j=1,\ldots,s`$. Their interiors are disjoint at fixed depth by the preceding first-difference argument. Each box has volume $`Q^{-s}/D_s`$. For histories reaching $`b_{\rm pin}+W`$ these boxes stay in the ball of radius $`4\sqrt d`$ by orthonormality, since each original coordinate has magnitude at most $`3+\rho`$ and the side lengths are at most $`\delta`$.
* In its affine fiber tile by nearest-point cells for the translate of $`\Gamma_s/Q`$ through any grid point with that prefix. Use the whole lattice translate for this tiling. Each cell has volume $`D_s/Q^{d-s}`$ and radius at most $`\delta`$. Indeed the cells partition up to equality hyperplanes and are translates of one another. Summing those pieces in a fundamental parallelepiped gives the cell volume. In dimension zero take a singleton.

The product of answer volume and section cell volume is $`Q^{-d}`$ at **every** prefix. This replaces the continuous slicing identity without assuming uniform spacing down different paths.

## Counting good grid points

Use the same random masks, now with uniform grid points conditional on $`x-b_{\rm pin}\in W`$. For $`W_u`$ of the [tube estimate](separate.md#thin-neighborhoods-and-reflections-on-one-fiber) write $`W_u^{+}`$ and $`W_u^{-}`$ for relaxation and tightening by $`3d\delta`$ of the box bound and of both endpoints of every absolute normal interval. Put $`\alpha=8d\delta/\epsilon`$. On each normal sign region contract by factor $`1-\alpha`$ toward the point

```math
\frac{3\epsilon}{2}\sum_i \mathrm{sign}(\xi_i)e_i .
```

Its margin in each inequality is at least $`\epsilon/2`$. The contraction takes $`W_u^+`$ into $`W_u`$ and takes $`W_u`$ into $`W_u^-`$, preserving normal signs. Consequently

```math
|W_u^-|\ge(1-d\alpha)|W_u|,\space
\qquad |W_u^+|\le |W_u|/(1-d\alpha),\qquad d\alpha\le1/2048 .\space
\qquad (2)
```

The union of ambient side $1/Q$ cubes about sampled points, translated back by the pins, contains $`W_0^-`$ and lies inside $`W_0^+`$. Indeed ambient nearest grid rounding moves by at most $`\delta`$ and changes each normal by at most $`d\delta`$. In particular the number of sampled points times $`Q^{-d}`$ is at least $`|W|/2`$. No integrality of the pins is needed.

Declare a grid point good using the sum in (6) of the real proof with threshold $`A/(64Rd^2)`$. Its value varies by at most $`4d^2 H\delta\le A/(128Rd^2)`$ within distance $`\delta`$. The mean estimate in the real proof implies failure on at most $1/32$ of $W$ at the weaker threshold $`A/(128Rd^2)`$. Ambient cubes of bad points therefore occupy at most $`|W|/32+|W_0^+\setminus W|`$. By (2) the fraction of bad grid points is below $1/16$.

## Reflecting whole cells

Fix a final prefix and a mask tuple. For each successful good grid point use its whole section cell, with success meaning graph value at least target minus $`\epsilon/128`$. On this fiber extend the leaf graph by the same maximum $G$ of affine functions, even at points off the grid. At points needed near these cells the bracketing corners are in the tested neighborhoods, since the original radius is $`\rho`$, the cell and rounding radii are at most $`\delta`$ each, and the doubled steps and tangential tests cost at most $`4J\epsilon+2A`$ in one-norm. In particular $`\rho+4d\delta+4J\epsilon+2A\lt1/2`$. Convexity therefore gives

```math
G(z)\le T(z)+\epsilon/128+Hd\delta .
```

For $z$ in a successful cell centered at $x$, also use $`G(z)\ge2G(x)-G(2x-z)`$. The resulting lower bound is $`T(z)-3\epsilon/128-5Hd\delta`$. These give errors at most $`\epsilon/16`$ on the needed upper or lower sides. Every point in the good cells satisfies (6) of the real proof by the variation estimate.

Now apply the reflections (9) of that proof to these continuous cells in their common fiber. The normal magnitudes lie between $`3\epsilon/4`$ and $`3\epsilon`$. Displacement to the orbit center is at most $`3g\epsilon(1+2dR)\le J\epsilon`$. The midpoint loss is at most $`4\epsilon/16`$, less than half of even the smallest differing magnitude. The same switch contradiction follows, so all images for distinct subsets of missed blocks are disjoint up to null boundaries. **No reflected grid point is required to lie on the grid.**

Each image lies in cells of the same tiling. Their grid centers are within $`\delta`$ of image points, hence are in the original test domain and have the same history. In box norm those centers are within radius $`\rho+A+2\delta`$ from the pins and their normal magnitudes satisfy the original bounds relaxed by $`2d\delta`$. This follows from the two cell radii and the reflection displacement of at most $`2J\epsilon\le A`$. Therefore their ambient grid cubes are inside the translated $`W_A^+`$. Equal section cell volumes bound the number of good successful centers times $`2^{g-q_*}`$ by the number of these enlarged grid centers on the same history, where $`q_*`$ is the hit count.

Sum this cardinality comparison over final histories with $`q_*\lt t`$. The enlarged grid centers on distinct histories are disjoint. Their total count relative to the original sample is at most

```math
\frac{|W_A^+|}{|W_0^-|}\space
\le\frac{1+4dA/\rho}{(1-d\alpha)^2}\lt2 .
```

This gives the same probability bound $`2^{t-g}`$ as before for each procedure on good successful inputs with fewer than $t$ hits. Thus some procedure has $t$ hits with probability at least $1/2$.

## Counting histories without counting transcripts as alternatives

For a fixed prefix and mask, the number of sampled grid points on its fiber times $`D_s/Q^{d-s}`$ is at most the section volume with coordinate radius increased by $`\delta`$ and both normal endpoints relaxed by $`d\delta`$, by the section cells. Apply the two determinant estimates of the [real proof](separate.md#how-much-volume-can-those-hits-cover), using the second only for prefixes before a pure hit. Each estimate increases by at most

```math
(1+\delta/\rho)^d(1+2d\delta/\epsilon)^g\le2
```

by (1). Multiply by the answer box volume. The left side now counts grid points times $`Q^{-d}`$. Normalize by the sample size times $`Q^{-d}`$, at least $`|W|/2`$. At each prefix the same uniform mask count bounds which masks can pass. The answer boxes have disjoint interiors and their total volume is at most that of the same answer ball as before. This proves the two probability upper bounds with at most a factor four increase, proving the claimed versions of (3) and (4). For the stopping argument sum separately at each prefix length.

Thus bounded rational question height permits a grid chosen from the budgets, including arbitrary decision tables on the grid. The argument pays no internal decoder cost. A fixed finite grid with unbounded height is different. The [integer decoding control](https://github.com/amcnamara/research-complexity/blob/8e0f035f80cf01af184f3055a595c36b63bc3979/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/redesign-control/grid.md) prices such a decoder. This proof assumes that observations are exact at the tested prices. It provides no stability for rounding the answers.

## Finite checks

Run `python3 -B sections.py` in this directory. [The script](sections.py) computes squared spacings on an adaptive three-question example, including 19 distinct second spacings. It checks disjointness at the first differing answer for all 7750 pairs, with 7292, 436 and 22 separated at successive questions. It checks 11664 reflection compositions with 1458 off-grid individual images, 444 nonsingular and 180 singular minors for the pure-hit test, and 54 exact scale cases. These are arithmetic and small-example checks. The adaptive volume formulas, lattice transfer and lower bounds have no independent review or full formalization.
