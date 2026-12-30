# How a cheap split can fill the rank in the width test

The parameter $k$ in [the exceptional width bound](width.md) measures the **given** exceptional contribution. A fixed box used wholly on the exceptional side has $k=0$. Even with the same price coefficients on exactly the same slots, splitting box slacks across the two sides can make $k$ as large as possible on the prefix differences. This shows a specific obstacle to bounding $k$ just from the cost of a perturbation.

## The extra slots

Start with any system (6) on $`X=C_n+H`$ with the specified label action on the good coefficients. Let $s$ have entry $1/n$ at every single and zero at every pair. Append to the sum the invariant image of a box

```math
 Z=\sum_{f\ \mathrm{pair}}[-1,1](e_f+s).
```

For a price $w$ write $`u_f=w_f+w\cdot s`$. For a column with components $`x\in X`$ and $`z_f\in[-1,1]`$, use the standard contribution

```math
 [u_f]_+(1-z_f)+[-u_f]_+(1+z_f).
```

Keep the positive-price product good. Split the negative-price product, with **exactly the same** row coefficient $`[-u_f]_+`$ on both copies. Give the exceptional copy the column entry

```math
                  (1/2+\theta x_f)(1+z_f)                            \qquad (20)
```

and the good copy the balance. Choose $`|\theta|`$ sufficiently small that the fraction lies strictly between $1/4$ and $3/4$ throughout $X$. We have spent $`2\binom n2`$ additional good slots and $`\binom n2`$ additional exceptional slots, with exact equivariance on the good row coefficients and no change of support on either side as $`\theta`$ varies. The new remainder contributed by the box has width at most $`\binom n2`$ on **all** prices. The output and total slack are independent of the split.

This is one common table. On vertices take their actual summand components and the original fixed column factors. Elsewhere one may extend by fixed convex combinations. On the primary face below, the box part has a unique maximizing point. Every convex extension within that face therefore gives exactly (20) since the $`z_f`$ are fixed there. The original part can use the same preimages as before on this face, which is a translate. As in [the cone argument](cones.md#3-one-system-everywhere), the table also defines a finite real lift. No bilinear equation is imposed on lift variables.

## Why the difference has maximal rank

Use the paired prices (14) of [the width test](width.md#1-localize-on-one-face-with-paired-labels). All singles contribute the offset $`\gamma=2\lfloor n/2\rfloor/n`$ to each box price. Thus within groups $`u_f=-2+\gamma\lt0`$. It is positive on every other pair. The signs are strict on the entire primary box. Its maximizing $`z_f`$ equals minus one on internal pairs and one otherwise. This also holds on the prefix columns as the later steps are taken inside that face.

Fix any prefix panel of step 4 of the width test. Consider the change in the exceptional function between two different split parameters and divide it by their difference. Take a formal combination $`\Delta`$ of the $tm$ successive column differences of that panel. At each price this gives the function

```math
 R_\Delta(w)=\sum_f [-u_f]_+(1+z_f)\Delta x_f .
```

If it is linear in price on the primary translates, write it as $`w\cdot v`$. Use the four rows of step 2 there for **any** two groups at distance $`\ell`$, with their contrast $V$. On the left only the four marked supports remain. Each has $`1+z_f=2`$ on the columns, and the signed row coefficient is $`\pm2(2-\gamma)`$. On the right the mixed price is $`(-4-2p_\ell)V`$. Hence

```math
 4(2-\gamma)V\cdot\Delta x=(-4-2p_\ell)V\cdot v .                    \qquad (21)
```

Two different values of $`p_\ell`$ force both readings to vanish. Thus **all** pair contrasts of $`\Delta x`$ vanish. This holds before choosing which distances to delete. All linear changes of the graph entries (17) vanish as a consequence.

In particular each selector times each of its chosen payload neighbors has zero change. On the prefix chains its only jump is a unit at the step adding that payload bit for that selector. The same added point was used throughout the panel, so these readings isolate all $tm$ coefficients of $`\Delta`$. Every coefficient is zero. This proves rank $tm$ modulo linear functions for the difference between the two splits. At $`\theta=0`$ the new exceptional products are constant across the primary columns, so the box contribution alone jumps from rank zero to rank $tm$ on the panel.

For an arbitrary preexisting remainder, the matrix in the quotient is an affine pencil in $`\theta`$ whose slope has full column rank. Some maximal minor has nonzero leading coefficient. For any fixed finite collection of the indicated panels, all but finitely many sufficiently small parameters give rank $tm$ on each. This concerns fixed tests. It does not assert uniformity against later adaptive choices.

## Limit of this example

The box products in (20) can be recombined. This is a real redundancy and is precisely why this example **does not** refute the desired unrestricted width bound. It shows that large rank in the quotient can arise at only $O(D)$ additional cost and with unchanged zero patterns. The useful condition in (12) can be checked after such recombinations if the new good cost remains subcubic. No general procedure for finding a low-rank decomposition of this kind is supplied.

[Exact integer checks](split.py) annihilate the linear price vectors in (21), recover every contrast and check the same supports and the maximum rank on 72 panels, with and without an unused label. The panel checks concern the paired readings and the chosen orders, independently of the existence proof for markers on large dense graphs.
