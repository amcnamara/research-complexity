# A finite integer test for bounded observation heights

This strengthens the [real two-batch result](fiber.md) at `6331afffdbd52899ec3df4bb5f01e85f8fa2f332` under one additional height premise. Keep its notation, deficit inequality (1), integral gate budgets and comparison counts. On each realized path, freeze the earlier answers as constants and expand each observation back to the original raw prices by choosing one winning slot at every preceding maximum. Require that each resulting **slope row** is proportional to an integer row of entry magnitudes at most $`H\ge1`$, allowing zero. Require this for all consistent choices at ties. Different rows and paths can have different proportionality factors. No separate height condition applies to biases, ordinary maxima or answers. The premise is on raw slopes before composing the two substitutions below.

With this premise the protocol need only work at integer prices on a single box. Its radius has polynomial bit length in $`n,\log(2H)`$, and the layer allowances. Only paths at these prices need satisfy the premises. On some common pair of answers all probes on a smaller integer box recover $`h_{C_{m-L_2}}`$ times a positive integer plus an affine offset, and the ordinary signals are affine. Unit absolute error is impossible for an affine terminal answer. A positive envelope as in [the real model](fiber.md#protocol-and-claim) requires $`b+2\ge(3/2)^{m-L_2}`$ inequalities. We make no claim of exact real interpolation from a finite grid.

## One explicit radius

Let $`D=D_n`$, $`L=L_0+L_1+L_2`$ and let $`B_*`$ bound the comparison count in any charged layer, for example $`2^L`$. Take $H$ and $`B_*`$ integral. Use the constants

```math
\begin{aligned}
F&=(D+1)!(B_*+1)^D,\qquad
P=512(n+1)^4,\\[0pt]
I_1&=D!\,H^D,\qquad I_2=D!\,(D H I_1)^D,\\[0pt]
U&=1+4(B_*+1)^3(8DF^2+2D+1),\\[0pt]
V&=P(2D^2 I_2+1)+D I_2,\\[0pt]
R_0&=3\cdot16(n^2+1)(2+4n+2n^2)4^n .
\end{aligned}
```

Then radius $`U^{L+3}V^2 R_0`$ suffices. Products, determinants and factorials in this expression count sizes. The proof does not require searching a grid of this radius. The deliberately large constants avoid any conditioning premise on projections of the observation kernels.

### Uniform comparison margins with real coefficients

At either avoidance in an [ordinary layer](fiber.md#ordinary-layers-preserve-a-maximum-of-blocks), normalize each nonzero affine polynomial by its largest absolute coefficient, including the constant. There are at most $B$ such polynomials and at most $D$ variables. Indeed $`jD_t\le D_N`$ for the actual number of packed blocks by the independent readings, and all later dimensions decrease. There is a nonnegative integer tuple of sum at most $B$ on which every normalized absolute value is at least $`1/(2F)`$.

Otherwise assign each simplex point to a factor taking smaller absolute value. Some color class affinely spans the full space. If none did, choose one nonzero affine form vanishing on each color class, using one for empty classes. Their product of degree at most $B$ would vanish everywhere on that integer simplex, contradicting [simplex avoidance](../vary-selector/oracles.md#one-algebraic-fact). On an affinely independent set of $`d+1`$ points of the spanning color in dimension $d$, the evaluation matrix with constant column one has integer determinant of magnitude at least one. The inverse has row sums of absolute values at most $`(d+1)!(B+1)^d\le F`$ by cofactors. Thus every coefficient of this color's normalized factor is smaller than $`1/2`$ in absolute value, a contradiction.

For integer requested radius $`R\ge1`$, use the integer multiplier $`(8DF^2+2D+1)R`$ in that layer. The two successive margins give strict dominance over the variation, including any real bias in the second avoidance. Coefficients of the register price have magnitudes at most $`4(B_*+1)^3`$ by expansion. The incoming radius is at most $`UR`$. These maps use integer offsets and coordinate selectors. Padding by setting unused bits to zero needs only one such map in each of the three stretches of ordinary layers. No separate map is needed at unary maxima.

### Two integer right inverses

In the first batch restrict unknown prices to the data pairs, with all other entries set to zero. Write the homogeneous observation equations there with integer rows of height at most $H$, since preceding linear substitutions were just coordinate inclusions. A solution must map under the group readings in [the packing lemma](packing.md) to arbitrary prescribed block scores. These readings have entries zero or one. Stack a row basis of the homogeneous system above the independent readings. The stack has full row rank by surjectivity on the kernel.

Choose as many columns as rows to obtain a nonsingular square matrix $Q$. Use zero on other coordinates. Applying $`\mathrm{sign}(\det Q)\,\mathrm{adj}(Q)`$ to a column of zeros followed by the desired readings yields an integer linear map. Its observations have zero variation and **every block** is multiplied by the same positive integer $`|\det Q|`$. By the determinant expansion the magnitudes of the matrix entries and this scale are bounded by $`I_1`$. Thus a maximum of the scaled block supports is scaled by that same factor. A terminal error bound can only improve on division.

The second raw observations, after expanding the actual winning slots, now pull back through a matrix of entry magnitudes at most $`I_1`$ and coordinate inclusions. Their slope equations have integer representatives of height at most $`D H I_1`$. Constants can be arbitrary, as only variations are being annihilated. The dimension proof of [the second projection](fiber.md#second-answer) gives a choice of component and group assignments for which extracting the nonconstant coefficients is onto on this kernel. This extraction also has entries zero or one. The distinguished bit is fixed to one, unused bits to zero, and all other bits equal their assigned group bit. Every pair contributes either zero, a constant, a single or one pair. Repeat the square minor construction, now with bound $`I_2`$. A constant part of the readout only adds an affine function of the new score.

Both batch centers can be chosen integral with entries of magnitude at most $P$. For [the switching face](packing.md#one-exposed-face-with-all-the-groupings) there are fewer than $`4N`$ penalties before the one-hot term, each of coefficient absolute sum at most $`16+6J`$ since a flag sum uses at most $J$ terms. This totals at most $`100N^2`$. The final one-hot square has absolute sum at most $`(1+J)^2`$ before its multiplier, which is at most $`1+100N^2`$. The second center uses just singleton prices and squared pair disagreements. Every gap is at least one.

The perturbations have infinity norm at most $`D I_2 R`$. Each generator has zero-one entries in at most $D$ places, also when represented as a member of one among multiple blocks. Thus the integer multiplier $`(2D^2 I_2+1)R`$ preserves the desired faces throughout the output box. This costs at most $`VR`$ incoming radius per batch.

### Transcript and accuracy

Allocate the radii backwards before any answer. Each restricted integer point maps to an earlier integer point. In particular when the next batch is reached, a representative point exists in the promised set. All prior answers are unchanged there. The new observation rows may depend arbitrarily on those values. The height and budget bounds apply at this actual history. The output probes all have the same next answer because the new variation solves the homogeneous equations. No stability of any branch under rounding has been used.

There are at most $L$ positive-cost layers and three padding maps. The claimed initial box suffices. At the last step divide out the common positive scale and subtract the affine remainder. The [terminal integer probes](../../reports/2026-12-29-192116-depth.md#from-integer-values-to-positive-rectangles) at `720ed8d2bb853df6ec8e6e18545bbf2205740073` fit in radius $`R_0`$ and apply with error at most one. Without an envelope just use zero and opposite singleton prices of magnitude six.

## Wiring and scope

One sufficient height premise is a bound $S$ on the total binary description of the realized rational affine **slope** wiring up to each batch, after constants selected by answers are treated as fixed. Include every coefficient occurrence, every wire and its indices, and expand repeated uses of a succinct coefficient if necessary. Choosing one winning slot leaves a linear graph for slopes. Each path uses each edge at most once. Clearing the product of all denominators costs at most $S$ bits in the logarithm. Each scaled path product has magnitude at most $`2^{2S}`$, and there are at most $`2^S`$ paths by their edge subsets. Thus $`H=2^{3S}`$ suffices. Fan-out and shared signals require no duplication of upstream subgraphs. This is a sufficient convention, not a charge already present in the rank model.

Unbounded-height real measurements can separate any prescribed finite set of distinct prices by one generic row. That is a limitation of a finite test without height control. The real theorem does not assume such a bound. Compare [the earlier center-transcript precision test](../adaptive-prices/center.md#finite-precision-on-the-center-transcript) at `401dbbe8dc162d03032386c922043d3054baa632` for a different family of observations.

The [exact checks](fibers.py) include overlapping readings, one common integer inverse scale and a second kernel with no nonzero variation in just one block. They check finite arithmetic. The general height, exposure and adaptive arguments are human proofs.
