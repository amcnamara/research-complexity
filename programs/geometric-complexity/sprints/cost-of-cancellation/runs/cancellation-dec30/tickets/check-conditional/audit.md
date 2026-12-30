# Audit of the two published arguments

Checked the [outside-switches result](../outside-switches/result.md) and the four mathematical inputs below at `7a9cbc9d6caf8092e0927421b75843deb5023e85`. This note follows the author's method. The [independent argument](proof.md) replaces the simultaneous realization of subspace changes by a direct estimate on the widths of individual conditional faces.

## Shared steps

**Linear programming.** A finite support value on an affine image has an optimal dual row with nonnegative inequality multipliers. For a feasible lift the equations contribute zero to the slack identity. Choosing one lift per distinct image point gives a column that works against every chosen row, regardless of fiber dimension, degeneracy or boundedness. The two assertions need only this direction.

**[Payment, Sections 1–2](../outside-switches/payment.md).** Let $c$ count slots, $d$ denote row rank here and $`D=2^L`$. Maximum absolute determinant in the row span bounds the first basis coefficients by one. The second basis contains scaled original coordinates and scaled auxiliary coordinate readings. Its indices alone specify the interpolation system, since scaling does not change a zero constraint or the coordinate to copy. In the limit of a vanishing positive regularizer, indices can be held fixed along one subsequence for the entire finite list. For two rows of the same label, the second row controls the interpolation error by $`d\eta`$ in maximum norm. The first bounds the interpolated slot magnitudes by $`d/\eta`$ times its own entries, including zeros. This justifies (1) also for signed column differences. Zero row rank gives one class directly.

For $`\eta=1/(8c^2PD)`$ and absolute payment at most $`\epsilon=1/(64c^3PD)`$, the first term in (1) is at most $`1/8`$. The common response bound is at most $`P(D-1)+\epsilon\le PD`$ by the crossed identities, so the second term is at most $`1/8`$. The pairing with each array difference from the representative therefore has magnitude at most $`1/4+\epsilon\lt1/2`$. Choose the pivot coordinates only for the representative's subspace by a largest absolute minor. Each dual basis vector is in the unit cube. Two class members agreeing off those pivots have integer pivot differences of magnitude less than one. This explains why no cell-subset or optimizer index is transmitted. At most $`2^{2c}`$ basis labels suffice since $`d\le c`$.

**[Lengths, Sections 1–3](../outside-switches/lengths.md).** Set $`j=k_*+1`$, $`\delta=\rho t^3`$. A $j$-space of narrow forms would display $`C_m`$ plus a summand of coordinate width at most $`\delta`$ by a pivot minor and the quadratic product penalties. All necessary pair coordinates are present. A disjoint-pair contribution of at least $`1/b`$ cannot share a rank-one term with another pair having a singleton cross, since $`m^2\delta(m^2+1)\lt 1/b^2`$. The empty row accounts for $`2^m`$ pairs. The valid-set bound then requires $`3^m\le (b+1)2^m`$, impossible.

For the projected difference body, let $H$ contain the maximizing determinant columns from its span of dimension $r$. The image of the unit sum-norm ball lies inside by symmetry and convexity. The body lies inside the image of the unit maximum-norm ball by determinant replacement. Including left null directions, $j$ singular values at most $`\delta/t^2`$ would give widths at most $`\sqrt{rt}\,\delta/t^2\le\delta`$ on that narrow space, already excluded. On the larger singular space a unit maximum-norm vector has a preimage of sum norm at most $`t^2\sqrt{rt}/\delta\le1/\rho`$. This proves precisely the needed radius, including when the difference body is deficient in rank.

## (i) The allowed faces and losses

In [Switches, Sections 1–4](../outside-switches/switches.md), maximizing the comparison on an allowed primary target face leaves a full designated group at any surviving assignment of the other bits. Fix that assignment by unary prices. Successive sufficiently small perturbations implement the refinements on both finite polytopes. A relatively open neighborhood in the cone exposing the target subcube still retains only vertices of the last negative face on the negative side. Avoid every negative tie hyperplane that cuts this neighborhood properly. Each remaining tie annihilates the span of that cone, which is the orthogonal complement of the subcube's difference space by the face equalities and strict inequalities for all other vertices.

Consequently the negative differences have zero outside coordinates, and the relevant crossing differences equal the free changes times the fixed outside word. This proves (6)–(7) with arbitrary and unequal resets, including changes in outside pair prices. The direct sum goes into distinct array slots even when several cells use the same free group. Adding the same global target winner to both endpoints costs one loss at each endpoint. Division of the sum of column differences by $`\rho`$ gives absolute payment at most $`\epsilon`$ for $`c=b`$. Selecting one witness per qualifying array before grouping proves (5) for the adaptive event in the question.

## (ii) The projected average

In [Averages, Section 1](../outside-switches/averages.md), fix the primaries, target anchors and outer polytope once. For each array the $N$ matched summands can vary simultaneously within their maximizing faces. In all other summands choose identical maximizers. The two averages are optimal on $K$ and feasible on $T$. The anchors need not be target winners since they disappear in the difference. The crossed reading has factor $`\gamma\rho/D`$ after price normalization. Each lifted endpoint pays the outer excess at the normalized price. The absolute payment after restoring the reading is bounded by

```math
 \frac{2D}{\gamma\rho}\frac{\gamma\rho}{128B^3PD^2}
 =\frac{1}{64B^3PD}.
```

Here $`c=B`$ for grouping while $b$ continues to determine $`k_*`$ and $`\rho`$ through the full identity. The hypothesis $`2B\lt N(t-k_*)L`$ makes it impossible for every array to meet the non-strict upper bound. Neither a lift of $Q$ nor any procedure for extracting $K$ from the lift of $R$ enters.
