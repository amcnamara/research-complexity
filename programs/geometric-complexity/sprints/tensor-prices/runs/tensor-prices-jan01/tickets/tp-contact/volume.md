# How many individual winners does exact contact equality require?

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [model](../../../../TRANSFER.md#1-the-actual-table) · author result, 1 January 2027.

Let $`d=\binom{3r}{2}`$ and $P$ be the pair-frequency hull, of dimension $d-1$ by [the triangular test](flags.md#one-law-against-arbitrary-redesign). Count distinct vertices of the real body $Q$ whose closed optimizer cells in $P$ have full dimension, keeping all ties. Call this count $W$. Suppose each full cell permits an exact nonnegative factorization of all word losses there with at most $d+t$ terms, $`0\le t\le r`$ integral. Different cells may use entirely different factors. No restriction is placed on their new vertices. Then

```math
 \log_2 W\ \ge\ r(r-1)\log_2\frac{r}{(t+1)\log_2 r}-O(r^2).
```

For $t=0$ the stronger estimate is $`\log_2 W\ge r(r-1)\log_2 r-O(r^2)`$. In particular $`t\le r^{1-\delta}`$ with fixed $`0\lt\delta\le1`$ costs at least $`\Omega_\delta(d\log d)`$ in log individual winners. Counting *lists* of tied vertices would alone give a much weaker conclusion on the number of individual vertices.

**The order is sharp even counting all strict chains of faces.** There is a finite body with a simultaneous exact $d$-term contact completion, continuous row functions and at most $`2^{O(d\log d)}`$ strict face chains of any lengths combined. This concerns counts in the image body. Its lift cost is still charged. In particular, the logarithm of the number of chains cannot by itself give a super-counting obstruction for these contact completions.

**The volume test is cheap with excess.** On the whole set of laws supplying the volume below, even with one common uniform perturbation, one dominated product of weight $`1+O(1/\sqrt r)`$ pays every contact on any $Q$. These rows alone cannot force a large $`\eta`$. This is a specific failure of extending the argument to the sprint's weighted cost.

## A bounded section for every exact dictionary

The word row $`M(y)`$ is linear in the $d$ pair coordinates $y$, after extending from $P$ by homogeneity. Put

```math
 m(y)=\frac{\sum_{i\lt j} y_{ij}}{\binom r2},\qquad
 s_i(y)=\frac{\sum_{j\ne i}y_{ij}}{r-1}.
```

The word image $E$ has dimension $d$ since the pair words give each coordinate. For a full cell write its word factors as columns of $A$, dropping zeros. Its image contains $E$ since the cell spans. If $A$ has $b$ columns then $`d\le b\le d+t`$. Consider the coefficient polytope

```math
 \{z\ge0:Az=M(y)\text{ for some }y,\ m(y)=1\}.
```

The preimage $y$ of the word vector is unique. The equations on $z$ have rank at most $`b-d+1`$ by first projecting the image modulo $E$ and then normalizing. The polytope is bounded. In a recession direction all pairs are nonnegative and sum to zero, so the whole word vector is zero and there is no nonzero nonnegative combination of the retained columns giving it. At each vertex the coefficient support has size at most $t+1$, since dependence on that support would allow perturbation in both signs. There is at most one vertex per support, so the vertex count is at most

```math
 N_t=\sum_{j=1}^{t+1}\binom{d+t}{j}.
```

This extends the local basis observation in [the segment analysis](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-segment-faces.md#how-this-restricts-a-local-basis) at `189f0447bdac871b8c875db718fc30d9c6a9bb68` and [the coefficient review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-coeff/review.md) at `de841c0d42041dfa242389fa40c0dfa15dcc0377`. The equation count requires exactness on the **full cell**.

Partition the labels into $r$ groups of three. Restrict to the face with all within-group pairs zero, first in $P$, then in every coefficient polytope. Pair words are nonnegative, so this second restriction also adds no vertices. On the true face exactly one label per group is present in every mask. Even at the possibly nonphysical coefficient vertices, where we know only word nonnegativity and normalization, the following conclusions hold.

* In a group $G$ we have $`\sum_{j\in G}s_j\le1`$ by the mode $01$ word selecting $G$. Summing over groups gives $r$, so every inequality is tight.
* For $`i\notin G`$ use the same word with $i$ added to get $`\sum_{j\in G}y_{ij}\ge s_i`$. Sum over all other groups. Both totals equal $`(r-1)s_i`$, giving equality throughout.

Thus every pair entry here lies between zero and one. This controls the size of the outer points without assuming that they themselves come from masks. For each group name the labels $0,1,2$. Project onto all pairs between different groups with both labels nonzero. The resulting $`m=4\binom r2`$ coordinates of the cell on this face are contained in the convex hull of at most $`N_t`$ points in the unit cube.

## Two volume estimates

Use ordinary coordinate volume raised to the power $`1/m`$. For a hull of at most $N$ points in $`[0,1]^m`$ this root is at most $`C\sqrt{\log(2N)/m}`$ with an absolute $C$. Indeed, for each convex combination take the mean of $h$ independent samples with its weights. The expected squared distance from the combination is at most $m/h$ by summing variances. The $`N^h`$ possible means therefore cover the hull with balls of radius $`\sqrt{m/h}`$. The unit ball has root volume at most $`C_0/\sqrt m`$ by integrating a Gaussian. Take $`h=\lfloor m/\log(2N)\rfloor`$ when the quotient is at least one, using natural logs here. Otherwise the cube bound suffices.

At $t=0$ use $`N_0=d=O(m)`$ and the sharper $`C_1/\sqrt m`$. By affine dependence elimination the hull is covered by at most $`2^d`$ simplices on its vertices. Those of full dimension have volume at most $`m^{m/2}/m!`$ by the determinant bound on edge columns.

**Lower volume using actual laws.** There is a set of laws on the group face whose projected volume has root at least $`c/\sqrt r`$ for an absolute $`c\gt0`$. They all have singletons $`(1/2,1/4,1/4)`$ in every group. Here are the details to keep the volume estimate and correlations simultaneous.

Index a symmetric matrix $Z$ by the $2r$ nonzero labels. Use zero diagonal blocks and arbitrary entries in $`[-1,1]`$ on the $m$ free pairs. At least half of this box gives $`\|Z\|_{\mathrm{op}}\le12\sqrt r`$. For independent uniform entries and a fixed unit $x$, the scalar $`x^\top Zx`$ is a sum of independent symmetric variables of absolute bounds $`2|x_i x_j|`$ with sum of squared bounds at most two. The exponential moment at parameter $u$ is at most $`\exp(u^2)`$ by the series bound on the hyperbolic cosine. The two-sided tail at $`6\sqrt r`$ is at most $`2\exp(-9r)`$. A maximal quarter-separated net on the sphere has size at most $`9^{2r}`$ by disjoint balls of radius one eighth. The union bound suffices and moving to a nearest net point loses at most half the operator norm in the quadratic form.

Put $`R=I+Z/(16\sqrt r)`$, a positive definite correlation matrix, and take the signs of a centered Gaussian with that covariance. Their pair correlations are

```math
 c_{ia,jb}=\frac{2}{\pi}\arcsin R_{ia,jb}.
```

Indeed two standard Gaussian projections disagree in sign with probability the angle between their unit directions divided by $`\pi`$, by circular symmetry in their plane. Compare Avis, Devroye and Deza, *On the volumes of the elliptope, metric polytope, and cut polytope*, [v2, Section 5, Proposition 5.2](https://arxiv.org/pdf/2604.16735v2#page=14), 2 September 2026. The map below gives individual ternary pair coordinates with a fixed singleton law.

Uniformly and independently in each group $i$ pick an index $`a\in\{1,2\}`$ independently of the Gaussian. Take that label if its sign is positive and label zero otherwise. This selects exactly $r$ labels. The projected frequencies are

```math
 w_{ia,jb}=\frac{1+c_{ia,jb}}{16},\qquad a,b\in\{1,2\},\quad i\lt j .
```

Each coordinate map is increasing with derivative at least an absolute constant times $`1/\sqrt r`$ in its own box coordinate and independent of every other coordinate. Change of variables on the good half of the box gives the claimed lower volume.

**Conclusion.** Full cells cover $P$ by taking limits of points away from ties of distinct linear readings. Duplicated readings cause no problem. Their intersections with the group face cover these laws even on boundaries. The union bound on their projected volumes proves

```math
 W^{1/m}\ge\frac{c\sqrt m}{C\sqrt{r\log(2N_t)}} .
```

Use $`\log(2N_t)=O((t+1)\log r)`$ and $`m=2r(r-1)`$. At $t=0$ omit the logarithmic factor by the sharper bound. Each winning vertex requires some distinct exposed face of any lift, so $`a=\mathrm{xc}(Q)\ge\log_2 W`$. The individual winner estimate does not improve the known unrestricted counting order.

## What a common law can charge on these rows

Let $`\delta=1/(16\sqrt r)`$. On this entire test $`|c_{ia,jb}|\le\delta`$ since $`|(2/\pi)\arcsin x|\le |x|`$ on the unit interval and by oddness. For any selected label set $V$ let $`p_i`$ now denote the probability of a hit **in group** $i$. It is fixed across the laws. Write $`\sigma_{ia}=\mathbf1_{ia\in V}-\mathbf1_{i0\in V}`$ for $`a=1,2`$. Then $`\sum_a|\sigma_{ia}|=4\min(p_i,1-p_i)`$. The covariance of the two groups' hit indicators is

```math
 \frac1{16}\sum_{a,b=1}^2 \sigma_{ia}\sigma_{jb}c_{ia,jb}.
```

Consequently the pair deviation estimate of [the counting-cost slice](slice.md#a-sharp-estimate-for-quadratic-losses) at `b9de5653e09e2b5a2d93e38796bcbaf2e5be6cab` applies to these **group hits**. The hit count equals their sum. Let $`G_x`$ be the word loss when the group choices are independent with these same marginals. For every word and row,

```math
 (1-3\delta)G_x\le M_x\le(1+3\delta)G_x .
```

Indeed mode $01$ uses the factor three. The pair terms in the other modes have relative error at most $`\delta`$ and singleton terms are fixed. Use the constant row factor with column $`(1-3\delta)G_x`$ at every vertex, of weight $`(1+3\delta)/(1-3\delta)`$. Even the full weighted table at any scale costs at most this weight plus $a$ on these rows, by adding the actual deficit decomposition. This uses no local exactness hypothesis.

Mix each test law with the same fraction of the uniform law on all masks, changing the reference losses by the same mixing. The relative inequality persists by nonnegativity. For each fixed $Q$ the winner count lower bound survives on all sufficiently small positive perturbations if the original full-cell exactness hypothesis holds. Otherwise choose perturbations tending to zero with some one fixed smaller collection of full cells covering the perturbed test, possible by finiteness. Those closed cells would cover the original test. The perturbation scale in this conclusion may depend on $Q$.

## A realization with few chains

For the upper count start with the $d$-dimensional pyramid $`K_0=\mathrm{conv}(P\cup\{-z\})`$ for $z$ in the relative interior of $P$. The origin is interior, since $P$ is full in its constant positive coordinate-sum hyperplane. For each original nonempty proper face of dimension at least one, in decreasing dimension, choose a point $`z_F`$ in its relative interior and adjoin $`(1+\epsilon_F)z_F`$ to the hull for sufficiently small $`\epsilon_F\gt0`$. Keep original vertices as the centers in dimension zero.

Each step is a stellar subdivision of the boundary. The chosen original face still exists since earlier steps preserve proper subfaces. Precisely the facets through the face are strictly visible from the new point. Their supporting inequalities are tight at the chosen center and strict at zero. All other inequalities remain strict for a sufficiently small increase. Thus the new facets cone the new point to the ridges between visible and nonvisible facets, with the old nonvisible facets retained. In radial projection the operation just cones from the chosen ray. Inductively each original facet becomes the cone from its center over the same subdivision on its boundary. The final polytope $K$ has simplicial facets with rays exactly the maximal flags of nonempty proper faces of $`K_0`$. Compare the regularity observation of Adiprasito and Izmestiev, [v3, p. 3](https://arxiv.org/pdf/1311.2965v3#page=3), [Israel Journal of Mathematics 208 (2015)](https://doi.org/10.1007/s11856-015-1206-4).

Take $`Q=K^\circ`$ embedded with reversed signs on pair slots. Its winner cells are the intersections of $P$ with cones over the facets of $K$. Indeed a polar vertex wins on the positive span of its active normals. Above the original base facet these cones cut out exactly the simplices of the flag triangulation, since positive rescaling leaves the rays unchanged. A side facet cone intersects the base cone only on a common boundary face of the radial subdivision. Its cell, if nonempty, is therefore contained in one of the base simplices too. The [color construction](flags.md#sharing-coefficients-across-every-optimizer) gives the simultaneous equality on every tie, with $`f(Q)=\eta(Q)=e(Q)=d`$.

To bound the count, omit one pair coordinate in $P$. This is injective and gives a full-dimensional binary polytope in the unit cube of dimension $d-1$. A triangulation by original vertices, for instance by coning recursively from the first vertex in a common order on every face, has at most $`(d-1)!`$ simplices by the integer determinant lower bound. Every flag of $P$ extends to a flag of this triangulation. Starting from the bottom, extend a simplex at each step to a maximal simplex of the next face by purity of the restricted triangulation. The minimal original face containing each simplex recovers the original flag by dimension. Thus the number of maximal flags of $P$ is at most $`d!(d-1)!`$.

For the pyramid flags one chooses in addition the step inserting the apex, giving at most $`(d+1)d!(d-1)!`$ facets of $K$. Each simplicial facet carries $d!$ maximal flags. Every strict chain is a subchain of some maximal flag. Allowing the empty face and the whole polytope, polarity therefore bounds the combined chain count of $Q$ by

```math
 2^{d+2}(d+1)(d!)^2(d-1)! .
```

Using $Q$ itself as its lift gives a bound on inequalities equal to the full expression. This improves the explicit unconditional realization in [the comparison construction](flags.md#what-one-body-has-to-refine) at exact contact width $d$. It says nothing about improving the conditional polynomial lift under the retained comparison hypothesis there.

## Checks and decision

[Volume.lean](Volume.lean) checks equality from matching totals, the outside-label test, the positive sign probability, the product bound and stability under smoothing. Five axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [volume.py](volume.py) checks exact supporting planes of a subdivided square pyramid, with 18 vertices, 32 triangular facets and eight triangles above the base. For three groups it tests the 12 independently chosen directions of a single correlated pair of signs against all 144 pair readings and 24,576 word comparisons. These fixtures do not test the Gaussian volume bound or asymptotic counts. Those, the polyhedral arguments and assembly are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact
python3 -B "$d/volume.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Volume.lean")
node graph/github_math.cjs "$d/volume.md"
```

I checked the cited primary arguments, semantic matches for volume and cut polytopes, and the earlier exact basis results. On the [same incomplete snapshots](flags.md#checks-and-attribution), the volume preprint had two S2AG citations, 14 references and no linked journal identifier. For the subdivision paper the arXiv and journal searches gave one Crossref reference under the DOI and no resolved S2AG record. The volume computation uses the classical sign map and gives its own estimates. The stellar construction uses ordinary radial placement. Priority and independent review remain open.

The unresolved test is a small **lift** for one such subdivision or a different cheap family of cells. A lower bound on the count of winners alone can now attain exactly counting order under near-minimal exact local width. Extending that volume argument to normalized products with excess fails on the very laws it measures.
