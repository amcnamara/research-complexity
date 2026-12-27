# A single forecast independent of the tape cuts

For the [format, distribution and machine](forecast.md) of the first proof, one can **keep the posterior term exactly**, even on a movement filter. The price is a smaller fixed constant in the movement scale. Use $`d=r+1`$, $`L=\log_2(2K/d)`$ and the same $`G_r,Z`$.

**Claim.** There are machine constants $`a,\beta'\gt0`$ such that, for all sufficiently large $`p`$ and every allowed radius, the following holds for all weights $`|w(P,b,M,A)|\le1`$.

```math
T_r=a\,d p^2/L,\qquad
\left|\mathbb E[Z w(P,b,M,A)\mathbf 1_{\{M\le T_r\}}]\right|
\le G_r+2^{-\beta' dp}. \qquad (5)
```

In particular $`|\mathbb E Z|\le G_r+\Pr[M\gt T_r]+2^{-\beta' dp}`$. Smaller cutoffs are included by choosing the weight. This improves [the first filtered estimate](forecast.md#two-correlation-bounds) at the level of the coefficient of $`G_r`$ and the exponent of the remaining error. It also gives the one-bit threshold with no loss in the fast part. There is no conditioning on an event of small probability here.

## Geometry before seeing the selector

Use $`D_0=448`$ from [the per-block inequality](forecast.md#labels-and-a-forecast-before-the-selector). Put

```math
J=12D_0,\quad D_1=2(J+1),\quad
W=\left\lfloor\frac{p}{8gD_1}\right\rfloor,\quad
\lambda'=\frac1{2D_1}.
```

In each block count a target once in $`u_i(e)`$ if some selected source is **at least** $`W`$ cells away from it. Use the actual work positions at the advancing steps. Predict the orientation minimizing $`u_i(e)`$, resolving ties in favor of zero. This forecast uses no tile offset or information after the data. Its unfiltered chance of being within $`r`$ is bounded by $`G_r`$.

At any fine offset of width $`W`$ call a block heavy if a tile owns more than $`p/D_1`$ zeroth ports. Split just the most populated such tile at the cut after the bundles, breaking ties by leftmost position. As in the first proof write $`s_i(e)`$ for the count of selected targets separated in label from at least one source. Every long pair separates, so $`u_i(e)\le s_i(e)`$. A heavy block has $`s_i(e)\gt p/D_1`$ from the identity alone, on both selectors. The snapshot costs at most $`s_i(b_i)/8`$ bits.

Let $`M_i`$ count movements in the disjoint internal bundle intervals in block $`i`$, from the advancing step of a first port up to but excluding the advancing step of its last port. For a light block, **every** tiling of width $`JW`$ is light in the old sense. A coarse tile touches at most $`J+1`$ fine tiles, hence owns at most $`p/2`$ zeroth ports. Apply (3) of the first proof to this block at each coarse offset. There is no split inside this block on a coarse tiling. For orientation $`e`$, a long target can contribute at most $`JW`$ to the sum of the coarse split counts. For every other target each of its three pairs contributes at most $`W`$, by counting boundaries between the two work positions. The sum of internal bundle changes over coarse offsets is at most $`M_i`$. Therefore

```math
JWp\le D_0\big(JW(u_i(0)+u_i(1))+6Wp+M_i\big).
```

When wrong, the forecast gives $`u_i(0)+u_i(1)\le 2s_i(b_i)`$. Absorb $`6D_0Wp`$ into the left. A light error costs $`Wp\le 4D_0Ws_i(b_i)+(2D_0/J)M_i`$. A heavy error costs $`Wp\le D_1Ws_i(b_i)`$. Since $`\sum_i M_i\le M`$, at **every** fine offset, writing $`t=\sum_i s_i(b_i)`$ gives

```math
Wp\,d_H(b,\widehat b)\le D_1(Wt+M). \qquad (6)
```

In particular if $`M\le \lambda' Wdp`$ and $`t\lt\lambda'dp`$, the prediction is within $`r`$. The prediction may vary inside a record class. We only use the inclusion of the entire small-$`t`$ class in the near event, which avoids logging the prediction.

## Selecting an offset without discarding the selection event

For a fixed actual path, count crossings at every fine offset. Their sum is $`M`$. Bisect the ordered list of offsets into halves as equal as possible. Recurse on the half having smaller **mean** crossing count, ties to the left, until one offset remains. The mean never increases. The chosen offset has $`C\le M/W`$. This descent, like the prediction, is external to the machine.

Take $`c=\lfloor \rho' dp/L\rfloor`$ for sufficiently small fixed $`0\lt\rho'\le\lambda'`$. For example, once $`\rho'`$ has been chosen, $`a=\rho'/(16gD_1)`$ ensures $`T_r\le \rho' Wdp/L`$ eventually. Every filtered path thus selects an offset with $`C\le c`$. The stage of the proof using fresh coins must account for the dependence of that choice on the whole path.

Fix a **candidate** final offset, couple the visit arrays for it, and use the [full product record](forecast.md#the-complete-record-and-fresh-coins) with the new heavy rule. For each record with $`t\ge\lambda'dp`$ take its [separated matching and two sides](forecast.md#cancellation-with-shared-targets). Along the unique bisection route to this candidate, use both child intervals of each ancestor. Save the following integer subtotals separately on each side.

* Count all work displacements on that side.
* For each child interval count those displacements that cross a boundary of an offset in the interval. Each displacement contributes to exactly one offset.

All these subtotals are functions of that side's data on the original rectangle. The starting work position is fixed on each visit and all steps are reproduced by its label's donor. Fixing the subtotals preserves a rectangle. Together the two lists certify or refute each prescribed choice of half. They also determine $`M`$, so the weight, the movement filter and the choice of this final offset are all constant on the refined rectangle. In particular the test can reject the entire rectangle even if it has the right final crossing count. Allowing every cheap offset to contribute would not be valid.

The two lists cost $`O(\log^2(p+2))`$ bits on the filtered paths. They account for all selection tests, even when $`W`$ is not a power of two. The answer and cut fields cost $`O_M(K\log(p+2))`$, and summing over possible final offsets costs a further $`\log_2 W`$ bits. These costs and recording $`t`$ total $`o(p)`$. The monotone cursor estimate in [the first proof](forecast.md#preserving-a-movement-filter) makes the total nonsnapshot log count at most $`\lambda'dp/16`$ for sufficiently small $`\rho'`$ and large $`p`$. Snapshots still cost at most $`t/8`$ bits, while each refined rectangle contributes at most $`2^{-t/4}`$ in absolute signed mass. Integrate the fixed-offset draws and preparation, returning to the actual law for each candidate. Summing for $`t\ge\lambda'dp`$ gives at most $`2^{-\lambda'dp/16}`$, including the offset count above.

The remaining selected paths together contribute at most $`G_r`$ by (6). Each path has **one** selected offset and the same forecast works for all of them. There is no need to apply cancellation to the subset defined by a forecast error. This proves (5) with $`\beta'=\lambda'/16`$.

## Formal coverage

[Distance.lean](Distance.lean) proves `GridForecast.nearOfSmall` for the grid constants. Supply $`N=Wp`$, scale both target counts by $`W`$ and use the heavy or summed coarse inequality for each block. It verifies the deterministic inclusion including strictness at the radius boundary. [Sign.lean](Sign.lean) supplies the rectangle inequality as in the first proof. Run `python3 -B formal.py`. Both use only `propext`, `Classical.choice` and `Quot.sound`. The incidence, tape, descent, probability and counting arguments remain mathematical proofs by hand.

Run `python3 -B filters.py` for finite checks. Of 66,429 pairs of side crossing vectors of widths one to five, 38,326 pass the example cap. Their 4,766 classes by selected offset and side lists are all rectangles. Selecting just an offset, or just imposing a cap, can retain three corners of a square. The script also tests 50,176 slices with row masks for two stars with shared targets, including both directions of separation, and 78,732 tuples of work positions at small widths. These tests concern the combinatorics without simulating an arbitrary machine.
