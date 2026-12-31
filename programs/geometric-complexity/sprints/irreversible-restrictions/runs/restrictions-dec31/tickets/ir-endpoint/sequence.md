# What changes at the second endpoint?

**LIFT · author argument.** On the [adaptive examples](adaptive.md) at `131937f7fc4cbdba5667b0bdcf729ce3ab35031f`, one endpoint can be taken **anywhere** on the path, even before choosing the rest of the exposures. Its obstruction persists. But two successive endpoints suffice on those very examples. The first can reconstruct the slack equations and the second can choose preimages in the new system. With two extra initial inequalities even the first change can remove a nonzero product and halve the whole common summand.

## Moving one endpoint earlier

Keep the notation of (5)–(11). Work first on the supplied systems. Take any path of common exposed faces and linear projections. At an intermediate stage, possibly the start or the end, allow one endpoint of [the joint test](endpoint.md). Then continue the path as desired. Suppose the final target is $`C_n`$, $`m-l\le n\le m`$. Even if all choices are adaptive, each final body still costs at least $H$.

In fact at the intermediate stage it suffices that the new positive body has an affine slack table on the old positive facet prices and marked columns, with the old positive multiplier matrix and arbitrary nonnegative coefficients per column on the union of its attainable old supports. Require a point of the new body for each such column and the true support values on the listed prices. As before include both signs of affine-hull equations if needed. Allow **any** negative body restoring the exact support difference. This includes [the temporary splits](triangular.md#how-to-pay-for-a-change-within-the-old-column-supports) at `0b23cec6dfea03d43fd965e4ac6b42af6b80d599`. All old incidences hold because the multiplier of any slot positive at any preimage of a winning column is zero at the corresponding incident price. Incident combinations therefore preserve every old winner in its primed form.

Write $`B,B'`$ for the positive bodies immediately before and after the change. Use a composite price $`q_0`$ and map $`P_0`$ up to $B$, so $`B=P_0 F_{R+U}(q_0)`$. For the remaining exposures and projections choose a price $r$ and map $`P_1`$ working on **both** $B$ and $`B'`$ and their companion terms and targets. The lexicographic reduction works simultaneously by finiteness, including on the unmodified continuation. Use zero prices and identities for empty paths. Then for sufficiently small fixed $`\kappa\gt0`$ the original composite price and map are
```math
 q=q_0+\kappa P_0^\top r,\qquad P=P_1P_0 .
```
Choose $\kappa$ so each selected original vertex is optimal at $`q_0`$ and its $`P_0`$ image is optimal at $r$ within that stage. This is exactly the lexicographic selection. We have $`P F_{C_m}(q)=C_n`$ because the intermediate change preserved the target.

Use the old calculation (6)–(10) for $`X=P_1 F_B(r)`$. Set $`X'=P_1 F_{B'}(r)`$. For every old vertex of $X$ choose a vertex $x$ of $B$ over it in the face at $r$. Whenever its image wins at $w$, the vertex $x$ wins at $`r+\eta P_1^\top w`$ for all sufficiently small $`\eta\gt0`$. Thus the primed image also wins at $w$, by using the primed point at $r$ and taking the derivative. The cone argument following (10) now applies unchanged. The new test images of the two final faces are translates of the same $`\lambda\Pi`$.

Suppose $`\lambda=0`$. Choose $`w_A,w_B`$ as in Section 4 of the adaptive proof, and take a vertex $x$ of $B$ over an old apex winner. Its primed image wins at $`w_B`$ by collapse. Take the following intermediate prices with $`\eta\gt0`$ sufficiently small for all face selections above.
```math
 r_A=r+\eta P_1^\top w_A,\qquad r_B=r+\eta P_1^\top w_B .
```
Then $x$ wins at $`r_A`$ and $`x'`$ wins at $`r_B`$. Use **intermediate** incident multipliers at $`r_B`$. Every old preimage of $x$ maximizes at $`q+\kappa\eta P^\top w_A`$ for sufficiently small $\eta$. Therefore all its positive slots are apex slots. For each use the same base optimizer and single-slot move as in (11). Both points maximize at $q$, hence are feasible at the intermediate stage and have equal value at $`q_0`$. The base point maximizes at $`q+\kappa\eta P^\top w_B`$ and so its intermediate point wins at $`r_B`$. The moved point loses $`\kappa\eta\delta t`$ at the original perturbed price, hence $`\eta\delta t`$ at $`r_B`$. The slot multiplier at $`r_B`$ must equal $`\eta\delta\gt0`$.

Consequently $`x'`$ winning at $`r_B`$ kills the entire nonnegative coefficient column there, including across the union of old supports. Its slack is then zero on every intermediate facet price. Since these positively span, $`B'`$ is a point, impossible for an intermediate term whose final exact difference is nonconstant. This proves $`\lambda\gt0`$ and the cost bound on both final bodies. No losses from incompatible paths have been combined.

**Optional common additions after the change.** Choose $T$ by [the polygon under arbitrary additions](../ir-contraction/pyramid.md#a-polygon-whose-cost-survives-arbitrary-additions) at `19cd08a93472671078e63a78225439d24f1a0d5f`, so $`H\le\mathrm{xc}(T)\le H+1`$ and $`\mathrm{xc}(T+L)\ge H`$ for every planar polytope $L$. Increase the initial upper budget by at most two. Arbitrary new common Minkowski additions after the endpoint remain sums under every subsequent common exposure and projection. Use the chosen continuation also on the terms without those additions. In (10) the eventual test image is then a translate of $`\lambda\Pi`$ plus some polytope. Taking the base price and projecting to the plane gives a translate of $`\lambda T`$ plus a planar polytope. Rescaling proves the same lower bound $H$ on each side. Further subtractions or changes of the multiplier representation need a new argument.

## How reconstruction defeats the obstruction

Return to the ordinary $H$-row polygon assumption and take any permitted path **before** doing the following two changes. Let the final projected exposed factors of $`Q,R,U`$ be $`Q_0,R_0,U_0`$. They give $`R_0=C_n+Q_0`$ and old pair $`Q_0+U_0,R_0+U_0`$. We will end with $`Q_0,R_0`$ at combined cost at most $`a+b`$.

Use the product duals described at the end of [the adaptive proof](adaptive.md#5-rate-budgets-and-a-countertest-at-the-same-cost). For every old facet price use the same exposing coefficient on the factors, and the **same** $U$ duals and chosen points on the two sides. At a matched column the positive vertex uniquely selects its projected factor points, including the $`U_0`$ point used by the negative column. The lifted factor preimages are feasible simultaneously. Turn all rows forced on the path into equations, leaving their slacks zero.

Write $I$ for the normalized cheap slots belonging to $R$, $J$ for those of the hinges in (7). Let $`g_i`$ denote the factor multipliers in units of the normalized slacks $`s_i`$, let $\nu$ be the multiplier of $`t\ge0`$ in the product presentation of $U$, and let $`\gamma`$ denote the polygon multipliers. Regard all of these as columns indexed by prices. Since $`s_i=\alpha_i+\beta_i`$ and $`t=\sum_i\alpha_i`$, we can use the following duals of the positive split system.
```math
 M_{\alpha_i}=g_i+\nu,\qquad M_{\beta_i}=g_i,\qquad M_{\mathrm{polygon}}=\gamma .
                                                                         \qquad (18)
```
For any complementary index take $`g_i=0`$. The polygon notation groups all its multiplier columns.

Any cheap slack positive somewhere on the exposed factor system can occur on the base. Indeed keep its $R$ point and all hinge fractions and recompute at the base, since $`\psi(q)=0`$ and widths are positive. Thus the corresponding $`\beta_i`$ survives forced stripping. Each complementary slot can occur at the base and at the apex in its respective copy. The polygon slacks on the two sides have the same possible supports. These facts ensure that the rows used below are available.

### First endpoint on the original example

At the complementary slot $0$ in (8) the $`\beta_0`$ multiplier is identically zero. Drop this row by setting its weight to zero, keeping every other weight one. This is an endpoint with a zero product and unchanged bodies. Reconstruct by the slack equations in [the original rule](endpoint.md#accounting-on-a-single-descendant). Retain the other slots even if unused in this first table. There is no requirement to maximize the first loss.

### A first endpoint that halves the common summand

For a variant costing two additional inequalities, normalize the total cheap slack strictly below $`1/4`$. Replace its one complementary slack by two,
```math
 s_*=\tfrac12\left(1-\sum_{i\in J}s_i\right),\qquad
 s_\circ=1-s_*-\sum_{i\in I\cup J}s_i .
```
Both are strictly positive. Split both as in (8). The one-endpoint obstruction is unchanged since it used only strict positivity of the complementary slacks and their continuous dependence along the test moves. The total upper bound is now $`2H+E+2`$.

At each chosen old point take $`\alpha_i=t s_i`$ and $`\beta_i=(1-t)s_i`$ throughout. Use (18). On the negative side halve all remaining $U$ weights. On the positive side perform the following operations simultaneously.

* Set the $`\alpha_*`$ weight to zero. Drop both zero complementary $\beta$ products.
* Halve the weights of both copies of every hinge slot and of the polygon rows.
* Keep all remaining weights one.

The $R$ payment is unchanged, and hinge and polygon payments have halved. The loss of the coefficient of $\nu$ is
```math
 \alpha_*+\tfrac12\sum_{i\in J}\alpha_i=t/2 .
```
Thus the common change is exactly minus half the $`U_0`$ slack table, an affine change. The deleted $`\alpha_*`$ product is nonzero. On an old apex column its slack is positive and an incident combination of its multipliers is positive by (11). The new pair is
```math
 Q_0+\tfrac12 U_0,\qquad R_0+\tfrac12 U_0 .
```
Again reconstruct via the slack equations. At both positive scales the facet rays and matched labels of the positive sums are identical. The maximizing factors of a sum are determined separately, and dimensions of sums of their faces do not change under positive scaling. Equivalently the normal fan is the same common refinement.

### Second endpoint on either example

Write $`\rho=1`$ for the original case and $`\rho=1/2`$ for the variant. In the reconstructed positive system the only constraints on a coefficient vector $p$ at an output point $x$ are
```math
 p\ge0,\qquad M p=h'-W x ,
```
using the surviving **original** multiplier columns. The endpoint weights were put in the coefficient rows. This is the important change of preimage freedom. Choose the following new coefficients per matched column, using the old product witnesses.

1. Put $`s_i`$ on $`\beta_i`$ for $`i\in I`$, and $`\rho s_i`$ there for $`i\in J`$.
2. Put $`\rho t`$ on the remaining complementary apex slot, index $0$ or $\circ$. Set all other apex coefficients to zero.
3. Use $\rho$ times the original polygon slacks.

By (18) this is exactly the required sum of the $`R_0`$ and $`\rho U_0`$ payments, hence is feasible. On the negative side keep the $Q$ payments and the $\rho$-scaled $U$ payments. Use the old multiplier columns as duals at each listed price. The corresponding slack equation proves the upper bound, attained at an incident point. If an additional row is tight throughout a reconstructed lift its coefficient in these witnesses is already zero.

Now the two copies of the $`\rho U_0`$ slack are paid by disjoint slots from the original $Q,R$ terms. Set all those common weights to zero, and drop unused rows. This second endpoint leaves only $`Q_0,R_0`$ and costs at most $`a+b`$. Neither reconstruction adds any rows. The first endpoint only decreases cost. This is a single sequence on the same child and the final saving is the initial cost minus the actual final count.

At the old apex the new $\beta$ coefficients would have been forbidden by (8). After reconstruction they are legal. This explains why the one-endpoint theorem and the two-endpoint escape coexist. The example cannot obstruct arbitrary iteration, much less free redesign. In particular the original $`a+b`$ budget was available from the start.
