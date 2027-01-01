# A polynomially priced control with three large ranks at the same facets

**Supervisor adverse test · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** The [joint test](2027-01-01-common-facet.md) puts two positive ranks and one negative rank on a common set of actual facets. Can their coexistence already exclude all polynomial costs? Here is a binary control matching the first two orders at polynomial budget and approaching the third. It applies **after arbitrary redesign**, even to the differences of the chosen negative witnesses. It does not match the full third bound.

The comparison uses the two bounds of [Black, Hertrich, Kober and Loho v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) as external premises. The [binary example](../tickets/cv-target-rows/binary.md) alone allowed zero mixed variation. The [odd-component example](../tickets/cv-active-control/active.md) alone forced mixed variation. Neither fact alone shows what happens at the **same** facets. This note uses their published evidence at `344a12a4d0fac4497f6e31a0216802adbe22d2f9`. It concerns other targets only.

## Comparison

There is one family of full-dimensional binary polytopes $`P_d`$ for every sufficiently large dimension $`d`$, with virtual cost $`O(d^4)`$. For each fixed $`p\ge4`$ use any single identity $`R=P_d+Q`$ for all signed prices and ties. Charge $`b`$ positive and $`a`$ negative inequalities in real affine lifts with free equations, possibly unbounded fibers and compact images. Suppose $`a+b\le d^p`$. The family itself is independent of $`p`$. The upper premise makes the polynomial regime nonvacuous, for example at $`p=5`$ for large $`d`$.

At **every prescribed edge** there is a product family of $`2^{\Omega(d\log d)}`$ distinct incident target facets, fixed before choosing the lifts. At each facet fix a normal and any one negative lift witness mapping to a maximizer. Let $`Y`$ list these witnesses and any finite additional feasible points. Use any fixed table of positive preimages above sums of the indicated target vertices and all images of $`Y`$, allowing distinct preimages of repeated sums. The definitions are those of [the common facet test](2027-01-01-common-facet.md#quantifiers).

| Requirement on the same facets | Moment hull, $`d=D`$ | This control |
|---|---|---|
| Positive rank on $`G`$, allowing target dependencies | $`\Omega_p(d)`$ | $`\Omega_p(d)`$ |
| Positive rank on $`W`$, using only four-corner differences | $`\Omega_p(\sqrt d/\log d)`$ | $`\Omega_p(\sqrt d/\log d)`$ |
| Negative rank on $`L=\mathrm{span}(Y-Y)`$ | $`\Omega_p(d/(\log d\,\log\log d))`$ | $`\Omega_p(d/\log^2 d)`$ |
| Log number of negative points needed to hit the retained tests | $`\Omega_p(d/\log\log d)`$ | $`\Omega_p(d/\log d)`$ |

The table gives **lower estimates**. The true values may be larger. In the first column replace a polynomial in $`d`$ by the corresponding polynomial in $`n`$. The example has a polynomial upper bound, with no claim of cost $`O(d\log d)`$. The negative estimates differ by a factor of order $`\log d/\log\log d`$. They concern ranks including visible movement. No separation between the true minima follows.

The three ranks hold on every triple outside exceptional coordinate sets, of combined relative size at most $`2^{-\Omega_p(\sqrt d)}`$. They apply to every positive and negative supporting certificate on that triple. The negative conclusion also applies to any tight list meeting $`Y`$ whose whole image maximizes at that price. This includes one selected disappearing list per facet by taking its witness when making $`Y`$. The estimates hold simultaneously for any menu of $`2^{\delta_p\sqrt d}`$ independently redesigned tables if $`\delta_p>0`$ is sufficiently small, by taking unions of the exceptions. Normalization may be chosen separately at each facet.

## The control bodies

All logs below are binary. Take $`m=\lfloor d/12\rfloor`$. Use a free sum here in the literal sense of the convex hull of polytopes in separate coordinate spaces, all containing the origin. The origin can be a vertex. Use these blocks.

1. Take the binary tagged block of [Castillo and Ferroni v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6), as checked in [binary.md](../tickets/cv-target-rows/binary.md#the-published-block-and-its-row-count). It has dimension $`m+O(\log m)`$. The order facets have slack equal to the sum of the positions of the chosen elements minus the triangular number of their size. Complement exactly the bits of one fixed tagged singleton, making it the new origin. Retain all orders $`\pi`$ in which that element is not first. These $`m!-(m-1)!`$ facets miss zero. An ordinary $`O(m^2)`$ bound suffices. Each of the $`O(m)`$ tag classes fixes a size, so its bit hull is a cube section by the sum equality. A vertex cannot have two fractional coordinates because they admit opposite perturbations, or one because the sum is integral. The ordinary convex hull of the classes costs $`O(m^2)`$ by the mixture accounting below.
2. For even $`r`$ use the binary odd-component hull $`O_r`$ of spanning subgraphs on $`r`$ vertices with at least one odd component. Its dimension is $`\binom r2`$, since zero and every singleton are present. Take one block at $`r_*=2\lfloor\sqrt m/2\rfloor`$. Its selected facets will supply the second coordinate of the product.
3. For every integer $`0\le j\le\lfloor\log\log m\rfloor`$ use

```math
 r_j=2\lceil 2^j\log m\rceil,\qquad k_j=\left\lfloor\frac{m}{2^j r_j^2}\right\rfloor
```

copies of $`O_{r_j}`$. Zero copies are harmless. For every fixed $`j`$ the count is $`\Theta_j(m/\log^2 m)`$ eventually. These blocks supply the third coordinate, a tuple of facets. For the estimates one fixed scale depending on $`p`$ suffices. All other scales can use a fixed facet missing zero.

Write $`P`$ for this free sum. Its dimension $`l`$ is the sum of the dimensions since the blocks span separate spaces. In particular $`\sum_j k_j r_j^2\le2m`$, so $`3l+2\le d`$ eventually. Use the ordinary **join** of three copies of $`P`$, adding $`d-(3l+2)`$ further singleton parts. Place the private coordinates separately, and tag the parts by zero and the distinct unit vectors in a new coordinate space. This is $`P_d`$, binary of dimension $`d`$. Every edge has its endpoints in at most two parts. Take one unused copy of $`P`$. All of its facets give facets of the join through the prescribed edge by retaining all other parts. Indeed an affine slack on the chosen part extends by zero on the others using the tag coordinates, and the dimension drops by one.

For each block in that unused copy choose a facet missing zero. Normalize each slack there to value one at zero. Their linear parts on separate coordinates and the one constant give a single valid slack, restricting to the chosen slack on every block. It cuts a facet. Any affine reading vanishing on the ties is proportional to the chosen slack in each block. Its common value at zero fixes a single scale on every block. The restrictions determine the reading. Distinct tuples give distinct facets by restriction. Use for $`X`$ the vertices of this unused copy embedded in the join. Every one of these points remains a vertex since it is binary. Each target facet also exposes a facet of $`R`$, since that exposed face contains a translate of the target facet.

## Cost under the external premises

The input on even $`r`$ is $`\mathrm{xc}(O_r)\ge2^{cr}`$ for an absolute $`c>0`$ and $`V(O_r)=O(r^8)`$. Only the upper premise is used in this paragraph. For clarity, an upper bound for the price of a convex hull of a union of known blocks follows directly from

```math
 \mathrm{conv}\left(\bigcup_i P_i\right)+\sum_i Q_i
 =\mathrm{conv}\left(\bigcup_i\left(R_i+\sum_{h\ne i}Q_h\right)\right),
 \qquad P_i+Q_i=R_i.
```

The common summand is convex, so distributing it over convex mixtures gives both inclusions. Coordinate embeddings act linearly on each $`Q_i`$, with any translation assigned to $`R_i`$. For $`s`$ parts of total positive and negative prices $`B,A`$, the negative cost is $`A`$. The positive cost is at most $`B+(s-1)A+s`$ by the product and convex mixture bounds. Indeed within each disjunct scale its inequalities, affine equations and affine output by its own mixture weight in homogeneous coordinates. Charge one nonnegativity inequality per weight and a free sum equality. At zero weight only recession directions remain and their images vanish by compactness. This also prices lineality and avoids any coefficient restriction. The comparison only audits closure and costs for these supplied control bodies.

First group just the small odd blocks. There are at most $`2m`$ of them, $`r_j=O(\log^2 m)`$, so this step uses $`O(m^2\log^{16}m)`$ rows. Combine the group with the tagged block and the single large odd block at constant multiplicative overhead. The large block costs $`O(m^4)`$. The three-copy join costs only another constant factor. Join any remaining singleton parts as **one simplex** at $`O(d)`$ ordinary cost with one more two-part convex union. Hence the claimed $`O(d^4)`$ total. No copy of a negative body used on the positive side has gone unpriced.

## Choosing hard facet alphabets

For $`O_r`$ let $`h`$ be its dimension. The facets containing zero are just the coordinate lower bounds, by the contained unit vectors. Removing those rows leaves a facet-by-vertex slack matrix of nonnegative rank $`\rho\ge 2^{cr}-h`$ by [the factorization theorem, FKPT v2, Theorem 2.6](https://arxiv.org/pdf/1111.0444v2#page=7) and subadditivity when stacking rows. Scaling rows to one at zero preserves rank. There are at most $`2^{h^2}`$ rows, since a facet is determined by $`h`$ affinely independent binary vertices.

Use [the selection inequality (13)](../tickets/cv-translate/anchors.md) with $`e=h^2`$. It gives a nonempty row alphabet $`\mathcal H_r`$ on which any subfamily of nonnegative rank at most $`B`$ occupies at most a fraction $`2eB/\rho`$. Indeed a maximizer of rank to the power $`e`$ divided by cardinality has rank at least $`\rho/2`$. Deleting rank at most $`B`$ leaves rank at least the original rank minus $`B`$. Comparison with the ratio on the remainder and $`1-(1-t)^e\le et`$ for $`0\le t\le1`$ give the bound. This is an existence argument.

Use $`\mathcal H_{r_*}`$ as alphabet $`A`$ on the large block. At a fixed scale $`j`$ large enough that $`c2^j>p+3`$, take every tuple $`c'`$ of $`k_j`$ independent entries from $`\mathcal H_{r_j}`$. Such a scale occurs for all large $`d`$ with no change in the body. The product is over $`\pi,A,c'`$ and uses no choices from the lifts. Thus changing the polynomial exponent can change the tests on the same body.

## Why the charges coincide

Write $`B(s,t)=\sum_{i=0}^{\min(s,t)}\binom si`$. Use the exact same table in all three arguments.

**First positive rank.** Use $`G`$ on $`X`$ as in [the common facet proof](2027-01-01-common-facet.md#charging-the-same-tests). On the table, a positive certificate has value equal to the sum of the target and negative support deficits. It annihilates $`G`$. Split it into extreme nonnegative dependencies on $`G`$, each supported inside the original positive entries. Every contributing dependency splits into a nonnegative affine profile on $`X`$ and a nonnegative function of the witness alone. Indeed differences across $`X`$ agree on every witness slice, and affine dependencies vanish on each slice. Subtract the minimum on each slice. At the designated witness all profiles vanish on the target ties. Some profile is nonzero and must therefore determine the entire normalized facet of $`P`$. Each extreme ray is unique on its support and uses one more row than its restricted rank. Thus at most $`B(b,K)`$ orders allow even one certificate of rank below $`K`$, regardless of the other coordinates. For $`K=\lfloor\alpha_p d\rfloor`$ sufficiently small this loses a fraction $`2^{-\Omega(d\log d)}`$.

**Mixed rank.** For $`W`$ use only the target columns of the single large odd block, against all witness images. Take a contributing ray in the previous paragraph, now split it into extreme nonnegative dependencies on $`W`$. Its target profile on the large block is a positive multiple of the selected normalized facet slack there. On this smaller table each second ray splits into nonnegative functions of the two arguments because four-corner differences vanish. The component depending only on the witness vanishes at the designated one. Hence the large-block slack is a nonnegative combination of the second rays' fixed target profiles, as in [the active support inequality](../tickets/cv-active-control/active.md#the-localized-inequality).

Collect all $`A`$ for which even one contributing first ray in any certificate admits such a decomposition using only second rays of rank below $`t`$. These rows together have nonnegative rank at most $`B(b,t)`$, since the profiles are shared across **all** choices of $`\pi,c'`$ and all witnesses. The exceptional fraction is at most $`2eB(b,t)/\rho`$ for the large block. Take $`t=\lfloor\beta_p\sqrt d/\log d\rfloor`$ sufficiently small. Then $`B(b,t)\le(1+b)^t`$ gives a loss of at most $`2^{-\Omega_p(\sqrt d)}`$. Thus a high mixed rank occurs inside every contributing first ray on the retained triples.

**Negative witnesses.** Fix any one $`q\in Q`$. For each small block of the chosen scale, project all the triples on which $`q`$ wins to the facet of that block alone. These projected rows have nonnegative rank at most $`b`$. For each row take one winning triple. At its normal, evaluate the positive slacks on one fixed set of preimages of the block's target vertices translated by $`q`$. The negative deficit is zero. Hence the positive multipliers give precisely the projected slack after positive rescaling. It follows that each slot uses at most $`2 e b/\rho`$ of its alphabet in relative size, now with $`r=r_j`$. The fraction of tuples $`c'`$ hit by $`q`$ is at most

```math
  \left(\frac{2 e b}{\rho}\right)^{k_j}\le 2^{-H},
  \qquad H=\Omega_p(d/\log d).
```

Indeed the logarithmic saving per slot is $`\Omega_p(\log d)`$ by the chosen scale. A set is contained in the product of its projections, even if the coordinates of the triples it hits are correlated.

If the active negative rows of some certificate have rank less than $`r`$ on $`L`$, a basis of at most $`r-1`$ of them has the same common zeros on $`Y`$. Translate to a listed point where the original rows are tight. The identical statement holds for the alternative tight lists. For each basis pick just one listed witness tight on it. Its image hits all corresponding triples. Thus the exceptional fraction of $`c'`$ is at most $`B(a,r-1)2^{-H}`$. Taking $`r=\lfloor\gamma_p d/\log^2 d\rfloor`$ with a small positive constant makes this at most $`2^{-H/2}`$. Hitting all the retained tuples takes at least $`2^{H-1}`$ points, even allowing points outside the table.

## Decision and checks

This rules out charging the two positive ranks together with the stated weaker negative rank as a general obstruction to polynomial price. It leaves a precise gap. A family of binary control blocks with at most $`O(r\log r)`$ dimensions, exponential ordinary price in $`r`$, polynomial virtual price and only polynomially many facets through a common zero would close the logarithmic gap by the same argument. In fact the last condition holds automatically at the origin for a full binary hull containing all the unit vectors. With such blocks the number of slots at scale $`r=\Theta_p(\log d)`$ would grow to $`\Theta_p(d/(\log d\,\log\log d))`$ up to constants by allocating the same dimension budget to that scale. No such stronger input is asserted here. The unrestricted question on the moment hull and all priority questions remain open.

[FacetControl.lean](FacetControl.lean) checks the finite product and union inequalities given slot bounds, and a resource estimate given the mixture inequality. [facet_control.py](facet_control.py) checks 36 distinct codimension-one traces on 61 binary vertices in dimension 19, using two four-vertex odd-component graphs and a three-element tagged block. It also tests 95 dimension allocations. The full proof is by hand, conditional on the stated external results. Neither the general growth rates nor the new combination has independent or end-to-end formal verification.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/facet_control.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/FacetControl.lean")
```
