# Cheap local bases can force expensive simultaneous coefficients

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author theorem under the specified input hypothesis.** Use only [the direct fixed-winner mixture table](../../../../MODEL.md), on the full probability simplex. For a body $Q$ write $`R(Q)`$ for the maximum target nonnegative rank on its full winning cells, and $`d=\mathrm{rank}(G)`$. When $`R(Q)=d`$, let $`b_{\rm bas}(Q)`$ be the least common nonnegative width of

```math
                  c_{qi}(\lambda)+M_{qi}T_\lambda(q)
```

over **all** choices in [the dilation test](dilation.md). These include the containing full cell for every vertex, any width-$d$ nonnegative bases on those cells, and all nonnegative shifts and common factors. Full-dimensional restriction preserves ordinary rank $d$.

**Separation.** For every sufficiently large $n$, given **any** $`Q_0`$ at that size with $`R(Q_0)=d`$ and $`\mathrm{xc}(Q_0)=a`$, there is a body $Q$ at the **same** size satisfying
```math
  \mathrm{xc}(Q)\le a+O(n^2),\qquad R(Q)=d,\qquad
  b_{\rm bas}(Q)\ge (3/2)^{\lfloor r/100\rfloor},\qquad r=\lfloor n/12\rfloor.      \qquad (1)
```
There is no joint solution premise. By [GROUP (17)](../om-group/slice.md#exact-width-of-a-single-translated-slice), one dilation can also give width at most $`d+1`$ on **each** full translated word slice separately, even at points other than vertices. Positive dilation preserves (1) since every shift can be rescaled.

Thus from any polynomial-cost local family one gets another polynomial-cost local family with exponential optimized width. This applies along subsequences as well. [The quantifier check](#what-the-quantifiers-allow) also identifies the cost that a universal polynomial estimate would require.

**Counterexample with no joint or cheap-input premise.** Apply (1) to [SWITCH (1)](../om-switch-local/local.md) at `44004eeb7de810d77bfb8cfa4e45a647eddef017`. The [independent local review](../om-check-local/review.md) at `9f1847f9ed55d239d322a771bdcab9d1b8062e2c` confirmed the regional theorem at `f3280aebbcf669d73a6d2855a89386d02aa496e0`. Its singleton-layer clarification is immaterial here. For our large $r$ the same pair frequencies, reversed label-pair slots, words and closed optimizer cells give one real $`Q_0`$ in the required space, with polynomial lift cost and target rank exactly $d$ on every full cell. No column agreement or nested supports from that body are needed. Thus for all sufficiently large $n$ there is a **polynomial-lift** $Q$ with individual translated widths at most $`d+1`$ and $`b_{\rm bas}(Q)=2^{\Omega(n)}`$. This uses the external preprint input documented in [the local review](../om-check-local/review.md#exact-geometric-input-and-cost). That review covers the input theorem only. [The joint comparison](joint.md) shows what is preserved when a joint solution is also supplied.

## Geometry required

Use the notation and estimates of [the marker test](marker.md). In particular $P$ is the mass-one pair image of the masks, $X$ the cone on which all word losses are nonnegative, and $`m=w_{ab}`$ a nonnegative marker pair. The dimension of $X$ is $`d=\binom k2`$ for $`k=3r`$. Fix $`\ell=\lfloor r/100\rfloor\ge16384`$ and $`\beta=2/((2\ell-1)(\ell-1))`$.

For each sign string $`y\in\{-1,1\}^\ell`$ the mask $`A_y`$ contains both markers, the selected head set $`J_y`$ and fixed fillers. Let $`B_y`$ replace marker $b$ by a spare filler. Recall the background $`\mu_\eta`$ with marker frequency $`\beta-\eta`$, $`\mu=\mu_0`$, and $`H=\mu_\beta`$. For small positive $`\delta,\theta,\eta,\rho`$ use
```math
 \begin{aligned}
 W_I&=(1-\delta)\mu_\eta+\delta S_I,\qquad b_*=(1-\delta)(\beta-\eta),\\[0pt]
 H_y&=(1-\theta)H+\theta B_y,\qquad U_y=(1-\rho)A_y+\rho H_y .
 \end{aligned}                                                              \qquad (2)
```
Here $`S_I`$ carries the subset $`I\subseteq[\ell]`$ on the positive heads and corresponding unprimed labels. The marker values of these three rows are $`b_*,0,1-\rho`$ respectively. The goal for each $y$ is one full cell containing all $`W_I`$, the probe $`U_y`$, and rows spanning the marker hyperplane on its zero face. On those cells [the forced direction argument](marker.md#a-simultaneous-test-with-unrestricted-choices-of-bases) then proves (1). We must also control the local ranks on **every** full cell.

## Linear readings for the signal

All letters denoting labels in expectations below stand for their membership indicators on a random mask of the mixture. The notation $`\mathbb E`$ denotes evaluation of the indicated linear or quadratic reading at $w$. Let
```math
 Z_i=h_i-h_i',\qquad
 R_i=3h_i'(1-h_i)+Z_i(1-U+V),\qquad
 t=\mathbb E[U(1-V)]/\delta .
```
The hidden pair labels $`h_i,h_i'`$ and event labels $`U,V`$ are those of [the background](marker.md#the-masks-and-a-background-with-one-tight-word). On a mask $`R_i\ge0`$. At zero either $`Z_i=0`$ or $`Z_i=1`$ and $`(U,V)=(1,0)`$. This follows by the four assignments to the hidden pair. Consequently, if $`\mathbb E R_i=0`$ for every $i$, the $`Z_i`$ are bits supported on the event $`U(1-V)=1`$, of mass $`\delta t`$. No conditional moment of degree three is used.

Define
```math
 p=m-b_*t,\quad h=1-t-p,\quad L=p+\theta h,\qquad
 D_i=p_{i^+}-p_{i^-}-\mathbb E Z_i .
```
Here $p$ without subscript is a mixing coordinate and $`p_j`$ a label frequency. For every singleton or pair $e$, write $`A_y(e)`$ in the form
```math
        a_e+\sum_i b_{ei}y_i+\sum_{i\lt j} b_{eij}y_i y_j .
```
This is immediate from membership $`(1\pm y_i)/2`$ and the fixed other labels. In this expression replace $`1,y_i,y_i y_j`$ respectively by
```math
                       L,\ D_i,\ |D_i+D_j|-L
```
to obtain $`C_e`$. If $`D_i=L y_i`$ for all $i$ and $`L\ge0`$, this is exactly $`L A_y(e)`$. The point is that **only linearly many singleton and quadratically many pair absolute values are needed**. Write $`w_e`$ for the singleton or pair reading and define
```math
            F_e=t(1-\delta)\mu_\eta(e)+ C_e +(1-\theta)h H(e).
```

Use the following closed tests on $P$.

1. Require $`0\le p\le1-\rho`$, $`h\ge0`$, and $`\mathbb E R_i=0`$ for all $i$. We already have $`t\ge0`$.
2. Require $`|D_i|=L`$ for all $i$.
3. For every singleton or pair require $`|w_e-F_e|\le\delta t+\theta h`$.
4. On the heads alone also require that $`w_e-F_e`$ equals $`\mathbb E Z_i`$ for a positive head and $`\mathbb E Z_i Z_j`$ for two distinct positive heads. For any head-only singleton or pair involving a negative head require zero difference.

After splitting equalities and the two sides of test 3, every violation is a linear reading plus a linear combination of $`|D_i|`$ and $`|D_i+D_j|`$. There are $`O(n^2)`$ inequalities. Calibration is exact. On $`W_I`$ we have $`(t,p,h)=(1,0,0)`$ and $`D=0`$. The head differences from $F$ are exactly the signal moments. On $`H_y`$ we have $`(0,0,1)`$, $`D=\theta y`$, with discrepancy $`\theta(B_y-A_y)`$, zero on the heads. On $`U_y`$ we have $`(0,1-\rho,\rho)`$ and $`D=(1-\rho+\theta\rho)y`$, with discrepancy $`\rho\theta(B_y-A_y)`$. All satisfy the tests.

## A single simplex per sign

For fixed $y$ restrict to the closed sign chamber $`y_iD_i\ge0`$. At exact tests $`D_i=L y_i`$, even at $`L=0`$. Put
```math
        R_y^0=\frac{\mu-\beta A_y}{1-\beta},\qquad
        R(w,y)=\frac{w-m A_y}{1-m}.
```
Here $`1-m=(1-b_*)t+h\gt0`$ since $`t+h\ge\rho`$. Both points have mass one and marker zero. In this affine space of dimension $`d-2`$, $`R_y^0`$ has just one extra tight word $`L_{J_y}=0`$, and $H$ is strictly interior to the word inequalities, by [the background estimate](marker.md#the-masks-and-a-background-with-one-tight-word). Take a small simplex in the plane of this extra equality around $`R_y^0`$, with that point in its relative interior. Choose the last vertex a little beyond $H$ on the ray from $`R_y^0`$ through $H$. The resulting $`(d-2)`$-simplex $`\Sigma_y`$ lies in $X$. Throughout the segment $`[R_y^0,H]`$ its facet inequalities **other than the base plane** are strict. The plane really cuts this affine space since the two endpoints have distinct losses.

From test 3,
```math
 w-m A_y=t(1-\delta)(\mu_\eta-(\beta-\eta)A_y)
                 +h(\theta A_y+(1-\theta)H)+E,\qquad
 \|E\|_\infty\le\delta t+\theta h .
```
Hence $`R(w,y)`$ is uniformly close to the segment as $`\delta,\eta,\theta`$ decrease to zero, independently of $`\rho`$. More explicitly compare with the point having weights proportional to $`(1-b_*)t,h`$ on the two endpoints. The unnormalized error is $`o(1)(t+h)`$ at fixed $n$ by continuity of the background probabilities, while the denominator is at least $`(1-\beta)(t+h)`$. This retains the strict inequalities off the base plane, simultaneously for the finitely many signs.

For the remaining inequality, test 4 gives the **exact** identity
```math
 \begin{aligned}
 L_{J_y}(w-m A_y)
  ={}&t(1-\delta)\eta g(\ell)
       + h\big(\theta g(\ell)+(1-\theta)L_{J_y}(H)\big)\\[0pt]
     &+\mathbb E\left[U(1-V)\,
                   g\left(\sum_{i:y_i=1} Z_i\right)\right]\gt0 .
 \end{aligned}                                                              \qquad (3)
```
Indeed the event term uses mass $`\delta t`$, single differences and pair differences from test 4. Its integrand expands on these masks to $`U(1-V)-\sum Z_i+\sum_{i\lt j}Z_iZ_j`$ on the indicated indices, by test 1. The background contributes $`L_{J_y}(\mu_\eta)=\beta g(\ell)`$ since its head law is fixed. At least one of $t,h$ is positive. This proves that $`R(w,y)`$ is strictly inside $`\Sigma_y`$.

Choose $`\delta,\theta`$ sufficiently small, then $`0\lt\eta\lt\beta`$ and $`0\lt\rho\lt1`$ sufficiently small to retain this conclusion and [the uniform error condition (5)](marker.md#a-simultaneous-test-with-unrestricted-choices-of-bases). In each sign chamber the conditions $`m\lt1`$ and $`R(w,y)\in\mathrm{relint}(\Sigma_y)`$ are relatively open in $P$. Indeed the residual always has marker zero and mass one where defined. The maximum test violation, clipped below by zero, is continuous and strictly positive on the compact part of that chamber failing these open conditions. Taking the minimum over the nonempty bad parts and then the finitely many chambers gives a positive tolerance $`\zeta`$. If all bad parts are empty any positive tolerance works. Thus violations less than $`\zeta`$ still suffice. On these rows $w$ lies in the simplex with vertices $`A_y`$ and the $`d-1`$ vertices of $`\Sigma_y`$, since $`m\ge0`$. These $d$ points are independent in homogeneous coordinates.

## A body enforcing just these tests

Let $`D_l'`$ run over the list of $`D_i`$ and $`D_i+D_{i'}`$ for $`i\lt i'`$. Index the violations separately by $j$ and write them before clipping as
```math
                   f_j(w)=a_j(w)+\sum_l b_{jl}|D_l'(w)|.
```
Fix $K$ large enough that $`K\ge1`$ and $`K+b_{jl}\ge1`$ throughout. Use a zonotope $Z$ with support $`h_Z=K\sum_l|D_l'|`$. For each test take a translate of a zonotope with support
```math
                   a_j+\sum_l(K+b_{jl})|D_l'|=h_Z+f_j.
```
These bodies are literal sums of symmetric segments in the original moment space, using ambient representatives of the readings. Let $`P_g`$ be the convex hull of these latter translates. Choose a scalar $C$ strictly above $`h_{Q_0}`$ on $P$, and a point $c$ of constant reading $C$. Choose $`\tau\gt0`$ so small that $`\tau(C-h_{Q_0})\lt\zeta`$ everywhere. Use
```math
            Q=\mathrm{conv}\left(Z\cup\big(P_g+\tau(Q_0-c)\big)\right).                  \qquad (4)
```
At every exact test row the second branch strictly loses. Whenever $Z$ wins, including ties, all violations are at most $`\tau(C-h_{Q_0})`$, hence below the tolerance.

**Lift accounting.** Use simplex weights $`\alpha_0,\alpha_j`$ on the first branch and the test translates. For segment $l$ use one signed coordinate with absolute value at most $`K+\sum_j\alpha_j b_{jl}`$, costing two inequalities. This gives exactly the weighted sum of the respective intervals, since the same relative position in each interval attains every point in their sum. Add the weighted translates. Homogenize one old lift by the total test weight $`1-\alpha_0`$, subtract the corresponding multiple of $c$ and multiply by $`\tau`$. At zero weight recession directions have zero image because $`Q_0`$ is bounded. Affine constants scale with the weight. This costs $`a+O(n^2)`$ including nonnegative weights and permits unbounded fibers.

**All full cells.** A vertex of (4) belongs to at least one branch. For a vertex from the second, fix a decomposition. Its entire winning region lies in the region of the chosen old point, hence in a full old cell when the new region is full. This gives target width $d$. For a vertex from $Z$, fix a decomposition by segment endpoints. Its winning region lies in the chamber of the singleton signs of that decomposition. The other endpoint signs can be arbitrary on ties. The preceding simplex works throughout this region. Thus all full cells have rank exactly $d$, including any coincidences. Smaller cells lie in full cells by [the containment argument](dilation.md#one-dilation-pays-all-residuals).

**Simultaneous contacts.** Fix $y$. At $`H_y`$ the second branch strictly loses, each singleton sign is forced, and pair-sum readings with equal signs are strictly of the designated sign. These strict comparisons persist on a relatively open neighborhood in the marker-zero face. For opposite signs the pair-sum reading at $`H_y`$ vanishes. A vertex winning anywhere in a sufficiently small such neighborhood must therefore also win at $`U_y`$ and all $`W_I`$. At the former point all the same strict signs hold and the remaining sums tie. At every latter point the whole zonotope ties. The second branch strictly loses at all these points.

The finitely many closed full cells cover the neighborhood. One must meet it in full dimension relative to the marker face, since finitely many proper affine subspaces cannot cover a relative open set there. This gives exactly the span required in [the marker estimate](marker.md#the-marker-estimate), even if $`H_y`$ itself is a boundary point of the marker face. We have all three contacts. The lower bound (1) follows independently of how the bases on those cells are chosen. The proof needs neither a bound on hidden width nor any convention about correction signs, ties or coincident columns.

## What the quantifiers allow

There is a simple universal upper bound $`b_{\rm bas}(Q)\le\binom kr+\mathrm{xc}(Q)`$ for any such body. In homogeneous mask weights the winning cone of $q$ is cut out by nonnegative weights and comparisons $`u_\lambda(q)-u_\lambda(v)\ge0`$ for all vertices $v$. Each extended coefficient is nonnegative there even for an empty normalized cell. By the finite cone alternative it is a sum of a nonnegative pure-coordinate form and a nonnegative combination of the comparisons. Each comparison is $`T(v)-T(q)`$. Shift by the sum of the corresponding multipliers. The resulting columns share the pure coordinates and the actual negative slacks of one lift.

It follows that a **uniform polynomial bound in $`n+\mathrm{xc}(Q)`$ over all bodies with the local hypothesis** holds if and only if all such bodies have lift cost $`2^{\Omega(n)}`$ for all large $n$. One direction is the preceding upper bound. In the other direction apply the putative polynomial to (4), using $`\ell=\Theta(n)`$ and cost $`a+O(n^2)`$. The input $`a`$ must itself be exponentially large. In particular the proposed polynomial transfer cannot serve as a way from a cheap local input to a cheap shifted-basis representation in general. The reviewed local result above rules out the exponential input cost. The separation gives no lower bound on arbitrary joint dictionaries.

## Verification and comparisons

* At `c9e4ddef8ada2220513290f1a20f8a72733c434b`, [GROUP (33)](../om-group/local.md) obtains the input property after changing a supplied solution. Here the body is changed again and **every** rank-exact basis at the new body is tested. [DUAL's exposed example](../om-dual/exposed.md) obstructs a restricted repair of given factors even near unique winners. Here the forced submatrix is at common **ties**, and no factors are held fixed. The comparison with the direct model, [GROUP (17)](../om-group/slice.md) and the single dilation is in [the initial note](dilation.md).
* [Balas's disjunctive formulation](https://doi.org/10.1016/S0166-218X(98)00136-X) is the general convex-hull comparison. In (4) the aligned segment directions allow one vector of interval coordinates. For rank geometry and the rectangle argument see [the primary locators](marker.md#checks). I compared the program and academic semantic indexes for simultaneous nonnegative rank, local bases and nested simplices, bulk titles, and public papers. I sampled references and citations under `arxiv:1009.0880`, `10.1016/j.laa.2012.06.038`, `arxiv:1307.3543`, `10.1007/s00454-014-9655-9` and the Balas DOI. The arXiv 316 supplement runs through December 29, 2026, S2AG CS through November 10 with citing years from 2020 and Crossref links through July. Some reference records are empty or unmapped, including missing S2AG resolution for the nested-polytope paper. I did not collate all editions. Priority remains open.
* [Regions.lean](Regions.lean) checks the hidden bit implication, absolute pair identity, mass accounting, strict word margin, compact tolerance, guard inequality and shared interval position. Seven declarations passed Lean 4.19.0 at trust zero with warnings as errors. The hidden test has no axioms, the rest use only `propext`, `Classical.choice` and `Quot.sound`. [regions.py](regions.py) checks the exact constraints on 128 rows, 336,384 coordinate comparisons and 1,024 tied entries at $`\ell=5,r=24`$. This small instance tests identities only. The large-size word bounds are in [the marker test](marker.md#checks). The geometric assembly and quantifier conclusions are hand proofs awaiting independent review.
