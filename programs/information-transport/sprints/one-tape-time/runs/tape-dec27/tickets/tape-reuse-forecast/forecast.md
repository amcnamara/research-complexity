# Forecasting a late parity from one work tape

**REUSE · candidate.** Put $`p=k^2`$ and use $`K=k`$ blocks for the assigned problem. We prove the same estimate for $`1\le K\le\lfloor\sqrt p\rfloor`$, with $`K`$ fixed by the format. Write $`m=Kp`$. Logs are binary.

Use the [grid order](../tape-reuse-budget/prediction.md) at `29149a4b945ab7e52f966b12ce6f75df042bd7f0`. The header is $`1^p0`$. Each block lists the five bits $`z_0(v),\ldots,z_4(v)`$ together at each vertex in row-major order, then the $`p`$ bits $`y(v)`$ in that order. After **all** blocks come the $`K`$ selector bits $`b_i`$. On the grid $`(\mathbb Z/k\mathbb Z)^2`$ use

```math
T_0(a,c)=(a,c),\quad T_{1+j}(a,c)=(a+2c+j,c),\quad
T_{3+j}(a,c)=(a,c+2a+j),\qquad j=0,1 .
```

Set $`J_0=\{0,1,2\}`$ and $`J_1=\{0,3,4\}`$. The required single bit is

```math
Q(D,b)=\bigoplus_{i=1}^K\bigoplus_v\bigoplus_{j\in J_{b_i}}
z_{i,j}(v)y_i(T_jv).
```

All $`6m`$ physical data bits $`D`$ are independent fair bits. The joint pair of selector and prepared configuration $`(b,P)`$ has any law independent of $`D`$. This joint independence matters. The same machine has fixed finite local control, a separate read-only one-way input with holds and permanent endmarker, and one work head on a two-way tape with fixed finite alphabet. A step reads the two scanned symbols, can change the old work cell and moves each head by at most one. Fresh coins are independent of all inputs and preparation. There is no clock, position query, reset or interim output. Start at $`P`$ before inspecting data, halt almost surely, and count work-head displacements $`M`$ through the final answer $`A`$, including marker work. Drain any early answer with stationary work head and no further coins.

## Two correlation bounds

Put $`Z=(-1)^{A+Q(D,b)}`$. For $`0\le r\lt K`$ define the best posterior mass of a Hamming ball

```math
G_r=\mathbb E_P\max_{v\in\{0,1\}^K}\Pr[d_H(b,v)\le r\mid P].
```

In particular $`G_0`$ is precisely the quantity in the question. Put $`d=r+1`$ and $`L=\log_2(2K/d)`$. For a fixed machine, uniformly over these radii, preparations and laws, at all sufficiently large $`p`$ there is a scale

```math
R_r=\Theta_M(d p^2/L)
```

and a constant $`\beta\gt0`$ such that

```math
|\mathbb E Z|\le G_r+\mathbb E\min(1,M/R_r)+2^{-\beta dp}. \qquad (1)
```

For $`0\le T\le R_r/2`$ put $`\gamma=T/R_r`$ and $`s=2\lfloor\sqrt p\rfloor`$. The signed mass on actual low-movement runs satisfies

```math
\left|\mathbb E[Z\,\mathbf 1_{\{M\le T\}}]\right|
\le G_r\sum_{j=0}^{s-1}\gamma^j + s\,2^{-\beta dp}+\gamma^s . \qquad (2)
```

The indicator in (2) can also be multiplied by any measurable real weight of absolute value at most one depending on $`P,b,M`$ and $`A`$ alone. The estimate is unnormalized. Dividing by the probability of a rare event can destroy it.

**Assigned conclusion.** For $`K=k`$ and $`G_0\le2^{-\epsilon k}`$ choose $`0\lt\delta\lt1/2`$ with binary entropy $`H_2(\delta)\le\epsilon/2`$ and take $`r=\lfloor\delta k\rfloor`$. Then

```math
G_r\le G_0\sum_{j=0}^r\binom{k}{j}
\le 2^{-\epsilon k/2}.
```

The volume bound follows by giving each such pattern its probability under bias $`\delta`$, at least $`2^{-kH_2(\delta)}`$. Here $`R_r=\Theta_{M,\epsilon}(kp^2)`$. Equation (2) gives $`2^{-\Omega_\epsilon(k)}`$ absolute signed mass below $`R_r/2`$. In particular success at least $`1/2+\eta`$ forces

```math
\Pr[M\gt R_r/2]\ge2\eta-2^{-\Omega_\epsilon(k)},\qquad
\mathbb E M\ge (2\eta-o(1))R_r .
```

The first inequality uses (2) and the second uses (1). All estimates apply to a law varying with size. No bound on the number of different preparations is needed.

## Labels and a forecast before the selector

Let $`g\ge1`$ bits suffice for a tape symbol and partition the tape into tiles of $`W=\lfloor p/(16g)\rfloor`$ consecutive cells, at each of the $`W`$ offsets from the prepared head. At one fixed offset denote by $`C`$ the total number of boundary crossings on the path. Every unit movement is a crossing at exactly one offset. Each step, including its write, belongs to its departing tile. The owner of an input bit is the tile on its advancing step.

In every block insert a visit boundary just after advancing past the last bundle. If a tile has owned more than $`p/2`$ of the zeroth ports in this block, call the block heavy and split this one tile's label there. The step is in the earlier part. A label is the tile and the number of its own previous splits. There are no other label changes within a tile. Insert the boundary even on a light block, without changing a label then.

For each block $`i`$ and orientation $`e`$, let $`s_i(e)`$ count the distinct $`y`$ positions with at least one selected source port of **different label**. This is a count of incidences of physical data positions under the selected maps. Their values can be arbitrary. Let $`a_i`$ count bundles containing any internal label change. Then

```math
\sum_i a_i\le C,\qquad p\le D_0\big(s_i(0)+s_i(1)+a_i\big),\qquad D_0=448 . \qquad (3)
```

The first inequality charges disjoint intervals between the old work positions at successive advances inside bundles. In a heavy block the identity port gives $`s_i(e)\gt p/2`$ at both orientations. Otherwise color the vertices by the zeroth port's tile. By the [four-shear estimate](../tape-check-order/derivation.md#a-direct-estimate-for-the-four-shears) at `6966ce399a53c9731153b4da869d6fde832e0ff5` at least $`p/112`$ forward shear edges differ in color. The color indicator variances sum to at least $`1/2`$. Each differing edge adds $`2/p`$ to the summed energy before the factor 28. Discard at most $`4a_i`$ edges from changing bundles. On each remaining differing edge the source port and target's identity port have different labels. One must differ from the target $`y`$ label. At most four edges enter a target. This is the deterministic geometry in [equation (5) of the budget proof](../tape-reuse-budget/prediction.md#from-one-record-to-a-prediction).

At this offset predict the cheaper orientation in each block by minimizing $`s_i(e)`$, choosing zero on ties. All labels are determined by the history through the last data advance. That step cannot read the selector. Given $`P`$, this predictor depends only on independent data and coins. Its probability of coming within $`r`$ of $`b`$ is at most $`G_r`$ after averaging over $`P`$. This assertion is for each fixed offset **before** any filtering of executions.

Write $`t=\sum_i s_i(b_i)`$ and $`h`$ for the number of heavy blocks. A forecast error in a block implies $`s_i(0)+s_i(1)\le2s_i(b_i)`$. Consequently

```math
p\,d_H(b,\widehat b)\le D_0(2t+C),\qquad hgW\le t/8 . \qquad (4)
```

Let $`\lambda=1/(4D_0)`$ and choose a sufficiently small fixed $`0\lt\rho\le\lambda`$. Set

```math
c=\lfloor \rho dp/L\rfloor,\qquad R_r=W(c+1).
```

Call an offset usable if $`C\le c`$. A usable offset with forecast farther than $`r`$ has $`t\ge\lambda dp`$ by (4).

## The complete record and fresh coins

Fix $`P,b`$ on the support, more precisely for almost every $`P`$ and all $`b`$ of positive conditional probability. Fix an offset. Begin visits on entering the data, after each tile crossing and at the prescribed bundle cuts. Simultaneous boundaries are merged. Use independent infinite arrays of fresh draws indexed by visit number and by draw number within the visit. These indices are used in the proof only. Both are decided before the next draw and no address is reused on any path. Thus the entire path on each input has its actual law. In particular this preserves movement and all offset counts jointly. Fix the arrays. Almost surely every one of the finitely many data inputs at these fixed parameters halts. A new coupling can be used for each *fixed* tested offset, always returning to the original path law before averaging.

Save the ordered crossing list through halt, recording direction, post-step state, cumulative ordinary input advances and newly exposed symbol, possibly the marker. Include the answer. Save placement of each bundle cut among the crossings, including ties, state, work position relative to the current tile and exposed symbol. At a heavy cut save the heavy tile's $`W`$ contents just after the write, even if the head is elsewhere. The record determines consumed intervals, tile entry positions, all labels, the forecasts and $`t`$. It uses no elapsed times.

For the fixed arrays the **full class** of each such record is a product over labels. Take one realizing input per label and use it on all visits of that label. Each visit sees its own consumed bits and possibly the next exposed symbol, fixed at exit or at the terminal marker. This includes repeated empty visits while the input pauses. Each tile starts with the common preparation and keeps its donor's previous writes until a possible switch authorized by the snapshot, which also reproduces that snapshot in the mixture. State, work position, cursor and visit number match at each boundary. Visits can have different durations across donors. They still use the correct draws, and the same crossings and cuts recur. The combined input realizes exactly this record. This is the [visit coupling](../tape-reuse-bit/error.md#coupling-that-respects-visits) at `bfc15c7227a835e79cdadb4de12f96718a9d9bff` extended to all the block cuts.

## Cancellation with shared targets

In a usable far record, for each of the $`t`$ split targets pick one selected source port with different label. This gives a matching of physical bits because each source bit is used only once. Fix a two-coloring of the labels separating at least $`l\ge t/2`$ of these pairs by independent fair coloring and averaging. Make these choices by fixed tie rules from the record.

The product is a rectangle across these two sides. Fix all bits except the two ends of the $`l`$ separated pairs. Each free source bit occurs only in its chosen product. Each free target bit can multiply **other** sources, but these have been fixed. Thus the remaining sign is a length-$`l`$ inner-product sign times one sign on each side, even if some source bits are on the right. This argument explicitly handles the other edges in each star. Simply using the number of separated edges as a rank would fail.

For $`n=2^l`$, let $`H_{xy}=(-1)^{x\cdot y}`$. Its columns have squared norm $`n`$ and are orthogonal by pairing strings differing in a coordinate on which the columns differ. For the two rectangle indicators times the local signs, $`a`$ and $`b'`$, Cauchy–Schwarz gives

```math
|a^\mathsf{T}H b'|^2\le \|a\|_2^2\,n\,\|b'\|_2^2\le n^3 .
```

After normalization by $`n^2`$ in the unsquared sum and averaging over fixed bits, the absolute signed mass is at most $`2^{-l/2}\le 2^{-t/4}`$. The answer is constant. This estimate is relative to the entire uniform data cube, including when the rectangle is tiny. It holds for any further restriction that remains a rectangle on the same two sides.

## Preserving a movement filter

Fix a list of $`j\lt s`$ other offsets, repetitions allowed. Require that all those offsets are unusable and the current offset is usable and far. We need an estimate **also** after restricting to $`M\le T`$, where $`T\le R_r/2`$. A condition on a sum of costs across the two sides could destroy a rectangle.

Refine the record by saving, separately on each side, the subtotal of work moves in its visits and the subtotals of crossings at each of the $`j`$ other offsets during those same visits. On the filtered runs these integers are at most $`T`$. Within the original rectangle, all these side contributions are functions of that side's data only. Indeed each visit starts at its prescribed work position and follows its donor even at the internal positions of the visit. Count a departing movement on its old side. The refined class is therefore still a rectangle. Its sums fix $`M`$ and every earlier failure test, so the entire refined class passes the filter or none of it does. This also handles weights depending on $`P,b,M,A`$. We need no record of the other offsets' labelings.

For $`q`$ normalized states the total number of crossing lists with $`C\le c`$ is bounded by

```math
(c+1)(6q)^c\binom{7m+c}{c},
```

using weakly increasing cursors over at most $`6m+K`$ ordinary symbols. Its log apart from the polynomial factor is at most $`O_M(\rho(1+\log(1/\rho)))dp`$, uniformly in $`d`$. Indeed use $`\binom{7m+c}{c}\le(e(7m+c)/c)^c`$ for $`c\gt0`$ and the increasing function $`x\log_2(e(7m+x)/x)`$ at $`x=\rho dp/L`$. The logarithm there is at most $`O(1)+L+\log_2 L+\log_2(1/\rho)`$. All cut metadata, the answer, the choice of $`t`$ and the extra side counts cost $`O_M((K+s)\log(p+2))=o(p)`$ bits because $`T`$ and $`m`$ are polynomial in $`p`$. The offset list is fixed for this bound. Snapshots cost at most $`t/8`$ bits.

Choose $`\rho`$ so that all nonsnapshot log costs together are eventually at most $`\lambda dp/16`$. Summing $`2^{-t/4}`$ over the records, with the snapshot factor $`2^{t/8}`$ and $`t\ge\lambda dp`$, gives absolute signed mass at most $`e_*=2^{-\beta dp}`$ with $`\beta=\lambda/16`$. This estimate holds for each fixed list after integrating the arrays and $`P,b`$. It also holds without any movement filter or other offsets by using the original classes. Only independence of the data and $`(P,b)`$ justifies the uniform-cube estimate here.

## Averaging without selecting favorable offsets

For one actual execution write $`q_*`$ for the fraction of unusable offsets. Since each move crosses once over the offsets,

```math
q_*\le\min(1,M/R_r).
```

With one independent uniform offset, usable near forecasts contribute at most $`G_r`$ in absolute value, unusable ones at most $`\mathbb E q_*`$, and usable far ones at most $`e_*`$. This proves (1).

For (2) sample $`s`$ independent uniform offsets with replacement **after** the path, using the first usable one. On a filtered path $`q_*\le\gamma`$. All samples fail with conditional probability at most $`\gamma^s`$. If $`n_*`$ is the fraction of usable near offsets, the probability of $`j`$ failures then a usable near one equals $`q_*^j n_*`$. Its contribution is at most $`\gamma^j G_r`$ by the unfiltered forecast bound. For $`j`$ failures then a usable far one, first fix the $`j+1`$ sampled offsets. The refined rectangle estimate gives absolute signed contribution at most $`e_*`$. Average those bounds, then sum over $`0\le j\lt s`$. This proves (2). Choosing a favorable offset without charging its selection event would not justify the signed summation.

## Verification scope

Run `python3 -B formal.py` here with the sibling mathlib checkout. [Sign.lean](Sign.lean) proves `GridForecast.rectangle` given column orthogonality and the vector norm bounds. [Offset.lean](Offset.lean) proves `GridForecast.firstGood`, the finite signed summation in (2) given the bounds on the individual far terms. To apply it group filtered executions by sign and the three fractions of offsets, using signed mass for each group. Bounded weights can be integrated within these groups. There are finitely many groups even for arbitrarily long pauses. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` use `propext`, `Classical.choice` and `Quot.sound`. The tape, expansion, rectangle construction, coin laws and asymptotic estimates are hand proofs.
