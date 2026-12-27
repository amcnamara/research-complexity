# Which seed and pair quantifiers change the fraction?

## The uniform range over seeds is sharp at both ends

Fix **any** seed row weights $`b_x`$. The interval between the every-seed bounds in [the shell calculation](literals.md#how-sharp-is-this) cannot in general be reduced knowing just those weights. Indeed it is filled to leading order. Keep exactly $k$ allowed chunk names. Write

```math
U_j=\sum_{0\le x\lt j}\log_2\binom Q{b_x},\qquad 0\le j\le Q.
```

Then $`U_0=0`$ and $`U_Q=E_0`$. There exist seeds $`s_j`$ of these **same weights**, simultaneously for all $j$, with

```math
\frac{c_*(s_j)}D=a(U_j/D)+O_\mu(\ell/L).
```

For those same seeds, (5) of [the profile theorem](profiles.md) and the [adaptive comparison](adaptive.md) hold with both budgets equal to $`D-U_j`$ on every eligible profile. In particular if every discrepancy row is half full, its shortest NO certificate has size $`(D-U_j)/2+O_\mu(S\ell)`$.

**Construction.** Draw independent uniform rows at the prescribed seed weights. For $`s_j`$ keep the drawn rows below $j$ and replace all later rows by the prefix of ones of their prescribed length. This planting has a circuit of size at most

```math
U_j/(L-18\ell)+O_\mu(S/L).
```

Use the [variable-piece estimate](https://github.com/amcnamara/research-complexity/blob/44be4971d64a023100ee5077a932cabe68416fc1/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform/masks.md#a-simultaneous-circuit-for-a-mask-with-different-row-weights) on the kept seed rows, outputting zero on other rows. The remaining rows need just equality on the slot and a comparison of the projected seed index in that row to its weight. Their $`O(Qn)`$ gates and the affine projection fit the additive error. Both constant conventions fit. Thus both completion proofs use $`U_j`$ in place of $`E_0`$.

There are exactly $`2^{U_j}`$ equally likely seeds in this construction at fixed $j$. The [nearby YES count](profiles.md#uniform-and-typical-conclusions) uses only that number and the at most $`2^Q`$ multiplicity of a planting. It gives $`\log Y_P\le D-U_j+cS`$ except on probability at most $`2^{-S}`$ for large enough $c$. Union over $Q+1$ choices of $j$. There is a single draw of all rows working simultaneously, even if the first few classes are tiny. The profile bounds now follow verbatim. A shell with log size exceeding that nearby count contains a NO, giving the matching upper bound on the overall minimum.

Adjacent budgets differ by at most $Q=o(S)$, so any amount between zero and $E_0$ can replace $`U_j`$ in these conclusions for an appropriate seed within the indicated errors. In the example of **balanced seed rows**, $`E_0=T-O(Q\log Q)`$. Here $`T/D\gt2^{-18}`$ and the two limiting formulas differ by a positive constant uniformly in $n$, despite rounding. In particular an asymptotic equality using the full seed row charge for *each* individual planting would be false. This result describes the attainable range. It does not identify the best budget for an arbitrary supplied seed.

## First-in-order negatives on the actual joint intervals

[The published trade](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md#joint-patterns-and-the-same-negatives) fixes $`t\to\infty`$, $`t\le Q/\sqrt n`$, $`H=Q\lfloor Q/t\rfloor`$ and $`m=\lceil32D/H\rceil`$. Off its single exceptional seed event of mass $`2^{-\Omega(H)}`$, changes are confined to $m$ aligned intervals of length $H$, each a union of chunks. Their combined length satisfies

```math
32D\le mH\lt32D+H,\qquad H=O(D/t).
```

This matters even if the profile is given on all $k$ chunks. Counts zero off these intervals already force the other entries. Apply the prefix completion to the smaller domain of $mH$ positions. For $`a_\lambda(\tau)`$ the small positive solution of $`\lambda H_2(a_\lambda/\lambda)=1-\tau`$, **every** qualifying negative on these intervals satisfies

```math
\frac{c(z)}D\ \ge\ a_{32}(E_0/D)-O_\mu(\ell/L+1/t)
\ \ge\ a_{32}(2^{-16})-O_\mu(\ell/L+1/t).
```

Indeed use $`\binom{mH}r`$ for the correction count. The entropy estimate and the uniformly positive derivative in $r$ near the threshold give the two error terms. The last leading number is approximately $0.10286229$. On the exceptional fallback, where only the first $33D$ suffix positions can change, the universal [33-unit bound](literals.md) still applies. In particular there is no exception to $`c(z)\gt D/10`$. The profile bound, [input movement](blocks.md) and [conditional marker movement](motion.md) all apply pointwise. None requires drawing uniform positions within the altered rows.

## What a different allowed selection rule would imply

[The cited selection rule](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#combine-enough-changes-to-force-genuine-no) takes the first qualifying NO and mentions a uniform alternative. For clarity the following applies to **uniform choice among all genuine NOs of the certified product**, holding the good seed and chosen product fixed. It gives no short-witness guarantee for the first qualifying NO.

In each interval the allowed set of patterns has size at least $`2^{H/2}`$ and the stopped histories are valid for all mixtures. Write $d=D$ for any base or $d=D-T$ when the [typical planted count](profiles.md#uniform-and-typical-conclusions) holds. Fix

```math
q=\left\lceil 2(d+(c+2)S)/H\right\rceil\le m.
```

For a uniform **product** draw before conditioning on NO, the probability that the entire contents of the first $q$ chosen intervals agree with a particular YES is at most $`2^{-qH/2}`$. Any compatible YES belongs to the nearby catalogue. Union over that catalogue gives probability at most $`2^{-2S}`$ of a match. It suffices to pin just the actual minority positions of each whole chunk in those intervals. With counts fixed, agreement there forces agreement throughout those intervals. Thus outside the match event one has a true NO and

```math
c(z)\le qH/2 \le d+(c+2)S+H/2.
```

Conditioning on NO increases the failure probability by a factor of at most $`1/(1-2^{-2S})`$. The calculation uses product size and a choice of **whole** intervals. There is no conditional uniformity assumption about any row profile. The bound with $d=D$ is conditional on each good seed, so no change in the published seed tail is needed there. For $d=D-T$ allow the additional $`2^{-\Omega(S)}`$ seed event separately. The original first choice has the pointwise upper bound $`\sum_i\min(h_i,Q-h_i)`$ with the tighter estimate near the [profile threshold](profiles.md#high-entropy-examples).

All comparisons here are hand deductions. For the numerical root one may evaluate $`32H_2(a/32)`$ at $0.10286228$ and $0.10286229$, which bracket $`1-2^{-16}`$ on the increasing branch.
