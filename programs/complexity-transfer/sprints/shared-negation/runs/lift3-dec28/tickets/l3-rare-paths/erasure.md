# Arbitrary rates and a necessary generalized weight defect

The [balanced upper](balanced.md) has an extension using a higher support weight. It handles all rates and allows many short dependencies. Keep the [same model](pairs.md). At fixed detector data take a binary projection with length $m$ and dimension $d$, and put

```math
 t=1+\lfloor\ell/2\rfloor,\qquad
 D_t=\min_{\substack{J\le K\\ \dim J=t}}|\mathrm{supp}(J)|,\qquad
 \Delta=\max(0,m-d-D_t).
```

Take $`D_t=m+1`$ if $`d\lt t`$. This is the generalized Hamming weight of the **direction space**. Only use the definition. No algorithm for computing it is needed.

One sufficient observation, chosen before any masks or spaces and costing $`O(P^{15/2})`$ monotone gates, retains the tree and balanced conclusions and has height at most

```math
 O\left(1+\frac m\ell+\frac{\Delta\log_2(2m)}{\ell}\right)
```

through the last individually independent prefix for each nonempty binary space of positions. In particular $`\Delta=O(m/\log_2(2m))`$ suffices for the endpoint height $`O(P/\ell)`$. For a midpoint lower bound on such paths the defect must be $`\Omega(P/\sqrt\ell)`$, and for a linear lower bound it must be linear. For a gain by a factor $`f(P)\to\infty`$ over $`P/\ell`$ it must be $`\Omega(P f(P)/\ell)`$. A lower bound for **every** sufficient observation must apply to this one. The same estimates apply on each qualifying data component after [the six-position compression](balanced.md#selecting-the-pieces-from-data), with a sum of the large-component bounds and a single combined small-part test. The estimates give necessary conditions, not a construction of a path attaining them.

## Two schedules and where to hide the second

Use exact enumeration on $`m\le\ell`$, including a zero-length space. Suppose $`m\gt\ell`$. Work on live lists and count the $k$ singleton positions and the $`r=m-k`$ pairs. The increasing quantity used by the circuit is $r$. A change in list contents while nonempty can only open a pair. Independence implies $`k\ge d`$, by projection to the closed positions. On a projected component sharing at most one bit with the exterior one may use $`k\ge d-1`$. Otherwise the subspace supported on the ambiguous positions would have dimension at least two, so some nonzero such direction would have zero interface bit and extend by zero elsewhere. The [independence lifting](cuts.md#which-cut-works) and intersections preserve this reasoning after compression.

**Outer intervals.** Put $`h=m/\log_2 m`$. Start with the ranks where $`s=k-d\gt 8h`$. Group them by

```math
 i=\left\lceil\log_2\frac{m}{\max(s,\ell)}\right\rceil,\qquad
 g_i=\left\lfloor\frac{\ell}{8(i+12)}\right\rfloor .
```

Use windows of length at most $`g_i+1`$, splitting to $`\min(m,2^{i+7}g_i)`$ bins as in [the two ranges](balanced.md#two-ranges-of-closed-counts). As before all terminal lists of at most $`\sqrt P`$ points are enumerated. There are $`O(m/\ell)`$ windows. Indeed each group has at most $`m/2^i+1`$ integer positions, even in the truncated last group, and there are at most $`2+\log_2(m/\ell)`$ groups. The counts follow by the same convergent geometric sum. Both dimensions and lengths are data computations. Circuits for different $d$ need not be replicated. For each $i$ use intervals of $`s=k-d`$ specified by the displayed formula and clip by the corresponding rank thresholds using the known $d$. The anchor index can run over all $`0,\ldots,m`$ separately for each of $`O(\log\ell)`$ levels.

If the bins have reached singletons, or $`s\le\ell`$, the terminal size is at most $`\ell/2`$ by the choice of $g_i$ and the balancing estimate. Otherwise its size is at most $`3s/128`$. At a match all differences of solutions are supported on the union of the $r$ pairs and this terminal. When $`s\gt 2\Delta`$ the union has size strictly less than $`m-d-\Delta\le D_t`$. Therefore the dimension of the remaining differences is less than $t$, and the list fits. This includes affine translations and an extra bit constraint. Both answers in the outer test then agree.

Use one overflow interval for $`s\le 8h`$ with decisions zero and one. The outer record thus changes at most $`O(m/\ell)`$ times including boundary crossings and local answer rises even if many answers disagree.

**Inner intervals.** Independently compute the exact second-range test of [the balanced upper](balanced.md#two-ranges-of-closed-counts) on all ranks, using $`g=\lfloor\ell/(32\log_2 m)\rfloor`$ and singleton windows when zero. Its terminals always fit. Include the record of this schedule, with its own clipped bits and window thresholds, only through the outer mask $`D\lor(H\land Y)`$ in each active outer window. Here $D,H$ are the outer lower and upper answers and $Y$ is an inner bit. Clip the mask too. A change must then involve an outer event or an inner change where the outer decisions disagree. At all independent prefixes these exposed ranks lie in

```math
 -1\le k-d\le\max(8h,2\Delta).
```

The number of inner events in this entire range is $`O(1+(1+h+\Delta)\log_2 m/\ell)`$ since each window costs at most a constant and $`g+1\ge\ell/(32\log_2 m)`$. This proves the estimate. For the [balanced condition](balanced.md) on all paths, keep its original schedules available as described below. In particular the interval $`k\lt d-1`$ is not being charged to an independent chain.

## One observer by monotonicity of the defect

First take the original tree test if it eliminates all positions. Otherwise run the [balanced observation](balanced.md#selecting-the-pieces-from-data) with these two changes. Where the data requirements fail on a binary projection, use the two schedules directly on the original space in place of all the raw lists. Where the requirements hold, replace each large part's masked raw payload by the two schedules **on that part**, for the queried bit. Its old mask, old clips and old window thresholds remain in place. When the old answers agree the new payload is hidden. When they disagree the decoder sees the new record and can decide. This gives one sufficient full observation.

The following two facts prevent an accumulation of defects across parts.

1. At fixed $t$, $`\Delta`$ cannot increase under a coordinate minor. Setting one coordinate to zero and deleting it never decreases $D_t$ as long as the surviving dimension is at least $t$, and the corank cannot increase. Projection deleting a free unit permits lifting every projected word with zero there, with unchanged corank. Projection deleting any other position drops the corank by one and loses at most one in $D_t$, by lifting the subspace and adding at most that one position. A dimension below $t$ always gives defect zero. Use the [minor representation](cuts.md#why-greedy-reductions-suffice-on-the-whole-tree-class) for each six-block and identification. Projection away from the marked part is also a minor.
2. On a direct product the **sum** of the defects is at most the defect of the product. If one part has positive defect, use a minimizing $t$-space in that part and zeros elsewhere. This witnesses at least its defect plus the entire corank of every other part. Otherwise there is nothing to check.

Consequently all the component bounds sum to the stated bound for the original space. Count only large parts in the sum of constant terms. There are at most $`m/\ell`$ of them and the small parts have one combined record. The old balanced windows add only $`O(1+m/\ell)`$ changes independently of whether they have agreement, since each masked change not due to their own events is already a change of the shared new payload. Likewise the exact tree branch preserves zero height on a single sign. Neither presence of small subspaces nor their support sizes are gate inputs.

All size estimates of the [balanced construction](balanced.md#what-the-observer-and-a-signed-selector-receive) apply. There is at most a further $`O(\log\ell)`$ factor in the anchor counts, so $`O(P^{29/4}\log P\log\ell)`$ fits $`O(P^{15/2})`$. Use data flags to route an anchor to its own window at its given $i$. Inner and outer schedules are computed once per slot and question. Only masks for the output bits are repeated. Even $`O(P)`$ old windows times $`O(P)`$ outer windows times $`O(P)`$ inner bits at every slot and data weight fits this estimate. These counts are for the sufficient vector. The restricted signed application already follows from the older short record. The potentially long inner record is not being supplied at no cost to that selector.

## How restrictive is the hypothesis?

Take a uniform $d$-dimensional subspace of $`\mathbb F_2^m`$. For $`d\ge t`$ draw a uniform $`d\times m`$ binary generator and condition on full row rank, an event of probability at least $`1/4`$. Indeed the independence product is bounded below by that for a square matrix, whose first two factors in order of increasing exponent give $`3/8`$ and whose remaining losses sum to at most $`1/4`$. For fixed independent coefficients of $t$ row combinations and fixed $k$ positions, the probability before conditioning that all these combinations vanish there is $`2^{-kt}`$. Union over at most $`2^{dt}`$ coefficient choices and $`2^m`$ sets of positions. If $`k\ge d+4m/\ell`$ then $`t(k-d)\ge2m`$. Thus

```math
 \Pr[\Delta\ge 4m/\ell]\le 4\cdot 2^{-m}
```

for positive $m$, taking the event empty if the corresponding number of positions is impossible. This is a statement about abstract binary spaces at every rate, **not** a claim of such a distribution of physical data, nor a conditioning on any particular permutation. The bound on height holds simultaneously for every individually independent path of each qualifying installed space, including adversarially rare ones.

The proof also tolerates direct sums of arbitrary numbers of short dependencies if removed by the compression or confined to parts with small total defects. A large defect by itself need not force height. Even the [first paired example](transversal.md) has $t$ disjoint pair words supported on only $2t$ positions, with linear corank, yet zero fixed-sign height. This is the first failure of a converse from support counts alone.
