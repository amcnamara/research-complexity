# A grid coupling for different adaptive histories

**Candidate.** Inequality (2) of [the individual menu bound](menus.md#precise-test) still holds on one sufficiently fine rational grid. Decision data on that grid can be arbitrary. The procedures need no common ordering of their questions. A pointwise translation to a single rounded price for every procedure would require extra justification. Instead we preserve enough **summed probability of success**.

Use $`k,M,d,\mu,a,\lambda,R,A,J,H,\epsilon`$ from the real proof. Assume each question on every tested grid path has rational linear part in $X$ with absolute numerator and positive denominator at most $`2^b`$ per entry. This is before orthogonalization. No height is required of intercepts, vertex slopes or edge bonuses. Set

```math
\Lambda=d!\,2^{bd^2},\qquad\space
\delta=d^2\Lambda/Q\le\epsilon/(2^{16}H\mu d^3)
```

with $Q$ any positive integer meeting this inequality. On the original menu box require error at most $`\lambda\epsilon/256`$ on points of denominator $`4k\mu Q`$ (including divisors). This covers $`X\in Q^{-1}\mathbb Z^d`$ throughout the tested domain by the price map. Such a denominator can be chosen with polynomial bit length in $`d,b,\log(2H)`$, with no polynomial bound asserted on the number of points. The bound concerns exact answers on rational input. Deliberate rounding rules can also be applied by the procedure as functions of these answers.

## One equal-volume cell per grid point per graph

Use the [lattice construction at the preceding handback](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/lattice.md#two-volumes-attached-to-each-prefix). For clarity the required properties and the simulation follow here.

Remove dependent questions and pad the independently normalized questions to $h$ by coordinate residuals. For a prefix of length $s$, let $`K_s`$ be its kernel and $`D_s`$ the covolume in it of the lattice $`\Gamma_s=K_s\cap\mathbb Z^d`$, with $`D_0=1`$ and covolume one in dimension zero. The original rational rows and the padding coordinate rows suffice to define the kernel. Clearing row denominators gives integer entries of magnitude at most $`2^{bd}`$. Using independent equations, choose a nonsingular square column minor. Set one free variable to its determinant and the rest to zero, and solve for the pivot variables by determinants. This gives integer spanning vectors of coordinate magnitude at most $`\Lambda`$. For any translate of $`K_s`$ through a grid point, rounding coefficients in this basis both ways at spacing $1/Q$ brackets every point by a convex hull of grid points within distance $`\delta`$ in Euclidean norm. This also bounds the covering radius of the entire translated grid on the fiber.

Question $j$ has positive spacing $`\ell_j`$ on $`\Gamma_{j-1}`$, because its restriction is proportional to a rational form. Some spanning vector pairs nontrivially, so $`\ell_j\le\sqrt d\Lambda`$. A vector giving the spacing extends a basis of $`\Gamma_j`$ to a basis of $`\Gamma_{j-1}`$ by subtraction of integer multiples. Taking the height in that unit direction gives $`D_{j-1}=\ell_j D_j`$.

Simulate the normalized questions on a real input, using the **rounded prefix** to select the next direction. At step $j$ assign the exact normalized scalar answer to the half-open interval of length $`\ell_j/Q`$ centered at a realized next grid answer, if any. These intervals are disjoint, since distinct answers after the same prefix differ by at least that much. On failure use default directions to complete the orthonormal list and allow no successes there. The finite tree on the tested grid and these interval rules give a Borel procedure on the real domain.

For one realized final history let $`T_y`$ be its normalized orthonormal matrix and $`\hat y`$ the grid answer vector. The box of true answers yielding this rounded history has volume $`Q^{-h}/D_h`$. On the affine fiber of $`\hat y`$ use nearest-point cells for the entire grid translate, of volume $`D_h/Q^{d-h}`$ and radius at most $`\delta`$. These cells partition up to null boundaries, are translates of one another and have the volume of a fundamental parallelepiped by cutting and translating the pieces into it. In dimension zero use the singleton.

For each grid point $z$ with this history take its section cell and add the answer displacements $`w=T_y^\top(y-\hat y)`$ for exact answers $y$ in the box. Denote the resulting cell by $C(z)$ for this procedure. The displacements have norm at most $`d\Lambda/Q\le\delta`$. Orthogonality gives

```math
|C(z)|=Q^{-h}D_h^{-1}\cdot D_h Q^{-(d-h)}=Q^{-d},\space
\qquad \sup_{x\in C(z)}\|x-z\|_2\le2\delta .
```

For one procedure these cells are disjoint up to null sets. First different answers separate the boxes, and within one history the section cells separate the grid points. Different procedures can have different cells at the same $z$.

## Transfer the total mass

Fix the masks in (3) of the real proof. Under that conditional distribution call an input interior if

```math
\|Z\|_\infty\le a-1,\qquad\space
\epsilon+4d\delta\le|\xi_i|\le2\epsilon-4d\delta\ \text{for every }i,\qquad\space
\sum_j\Delta_{A B_j}T(X)\le A/(128Rd^2).
```

Interior probability exceeds $7/8$. The coordinate tail is at most $`2d\exp(-(a-2)^2/2)`$ by the same conditional Gaussian calculation. In each normal interval the maximum-to-minimum density ratio is at most two, so removing ends costs at most $`16gd\delta/\epsilon`$ in total. The second-difference failure is at most $`512HRd^3 A`$ by the first-difference integral estimate. These bounds sum to less than $1/8$.

Use ambient side $1/Q$ grid cubes that intersect the interior. For every such center $z$ pick one winning graph at $z$. The cubes are in $X$ coordinates. Their centers are legitimate tested inputs. Replace each entire cube by $C(z)$ of **that graph**. Every point of the replacement is within $`3\delta`$ of any point of the original cube. It stays in the normal intervals and satisfies (4) of the real proof since the second-difference sum moves by at most $`12Hd^2\delta`$. The Gaussian density there is at least $7/8$ times that at the original point, by the log density bound $`3d\delta(a+1)`$. Thus summing the conditional probabilities of the cells over graphs, without removing intersections across graphs, gives at least $`(7/8)^2\gt3/4`$. Within any one graph there is no double counting.

## Transfer scores on each exact fiber

For the exact unrounded answer fiber of $y$, use as leaf graph the original graph at $`\hat y`$ evaluated at $x-w$. This is allowed by the real model. The translation is fixed throughout that fiber and changes only constants. In normalized output units write $G$ for the original leaf's maximum of affine functions extended along the grid answer fiber. All tested grid points on this fiber follow the same history by induction.

At a point $x$ of a replacement cell, $x-w$ is within $`\delta`$ of its grid center $z$. In the neighborhood used by the reflection proof, convex interpolation with the bracketing grid points gives

```math
G(v)\le T(v)+\epsilon/256+Hd\delta .
```

Indeed all corners follow the history and the outer upper bound holds on the grid. The corners stay in the box. From a good point the reflection, extrapolation, chord and interpolation moves together are bounded in infinity norm by $`4J\epsilon+2A+6\delta\lt a`$. At the replacement point use

```math
G(x-w)\ge2G(z)-G(2z-(x-w)).
```

The normalized lower loss against $T(x)$ is at most $`3\epsilon/256+6Hd\delta\lt\epsilon/16`$ by the win at $z$, interpolation and translation. All needed translated upper bounds have loss at most $`\epsilon/256+2Hd\delta\lt\epsilon/16`$.

Use the reflection argument **only for the replacement cells** as successes. For fixed exact answers, all required comparisons have the same displacement $w$ and the same graph. Hence the summed probability of successes with fewer than $t$ hits is at most $`L2^{t-g}\le1/4`$. Subtracting from the total transferred mass gives summed probability at least $1/2$ for successes with at least $t$ hits. The final step of the real proof upper bounds a **sum** over procedures, blocks and prefix lengths. It applies unchanged, since the simulated procedures are Borel, of rank at most $h$, with the next direction determined by earlier exact answers. This proves (2) on the grid. No joint real-input accuracy was assumed for the simulated maximum.

If question height is unlimited on a predetermined finite price set, one real row can separate its points. The [explicit integer decoder](https://github.com/amcnamara/research-complexity/blob/8e0f035f80cf01af184f3055a595c36b63bc3979/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/redesign-control/grid.md#the-one-measurement-control) illustrates the resulting price of precision and recovery. The denominator above is chosen from a prior height budget.

## Finite checks

Run `python3 -B cells.py` here. On a two-dimensional periodic grid, the axis rounding rule gets even centers and a rule asking for the sum first gets odd centers. At each of three refinements exactly one eighth of the points are missed and one eighth counted twice. Every center receives the same number of points. The script also tests 13,122 block trace comparisons with 12,798 strict inequalities after revealing the other normal and stopping early. These check the bookkeeping, leaving the measure and interpolation arguments as hand proofs.

The earlier `python3 -B ../adaptive-prices/sections.py` still gives 19 different second spacings and 1,458 off-grid images in 11,664 compositions. The comparison uses the version at [401dbbe8d](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/sections.py).
