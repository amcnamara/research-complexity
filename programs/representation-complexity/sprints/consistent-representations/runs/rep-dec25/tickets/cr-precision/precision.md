# Does feedback make high precision cheaper?

MIX · rep-dec25 · cr-precision · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

**The extra cost survives.** Let $`k=5\cdot 2^b`$ grow. There are $k$ positives on $`n=k^2`$ sites, each of mass $`1/k`$. A balanced partition has $`d=2k`$ cells of size $`k/2`$. Before each row choose any binary mask from the available history and independent coins. Its only output is the number detected, with independent fresh detection probability $`0\lt\theta\lt1`$ fixed and known for each included positive. The policy can stop adaptively.

For each support and partition require a joint list of answers within additive $`0\le\varepsilon\le1/20`$ for **every** cell union with probability at least $`2/3`$. At zero tolerance this is exact cell totals. The partition is fixed independently of experimental randomness given the support. It is revealed before the first mask (early) or after stopping (blind). Minimize worst expected rows, with unrestricted storage and computation. Put $`u=\max\{1,\varepsilon k\}`$.

| Disclosure | Optimal worst expected rows, uniformly in tolerance |
|---|---|
| Early | $`\Theta_\theta(k(1+\ln(k/u)))`$ |
| Blind | $`\Theta_\theta(k\ln k)`$ |

At fixed positive tolerance the early cost is linear. At tolerance $`1/\ln k`$ it is of order $`k\ln\ln k`$. For any polynomial decay $`\varepsilon=k^{-\alpha}`$ with fixed $`\alpha\gt0`$, and for exact counts, it has the full blind order.

The channel is [Li, Sangwan, Li and Mazumdar v2, equation (3)](https://arxiv.org/pdf/2601.11797v2#page=5) with $`\theta=1-p`$. Their default uses an independent fair matrix and targets exact support with vanishing error. Here the design may use feedback and the loss concerns one partition at constant success probability. The table agrees with [SYNTH's nonadaptive comparison](../cr-channel/precision.md) at `0641c08163052d3d96f398b89984d357979c4c19` on this parameter family. The issue is the early lower bound after allowing feedback on arbitrary **site** masks.

## Why the previous hard family gets easier

Take a block with one deletion among $B$ designated sites. A detection at any queried singleton certifies it is present. Cycle through all unresolved sites, removing each detected site, until only the deletion remains. The $`B-1`$ present sites take $`(B-1)/\theta`$ expected singleton rows in total. The deleted site takes at most as many rows, since each pass tests at least one remaining positive. Thus independent such blocks take only $`O_\theta(k)`$ expected rows for the exact answer on the transferred family. This defeats the deletion test for feedback. It motivates concealing the locations **within** occupied cells.

## What carries over immediately

Use [cr-feedback](../cr-feedback/proof.md#one-partition-early-and-blind) at `c09ca034765a64d29b3920822905749562e9acfb`. Its fixed-tolerance converse at $`1/20`$ already costs $`\Omega_\theta(k)`$ early and $`\Omega_\theta(k\ln k)`$ blind, including stopping. There is one independent uniform address per block of $k$ sites and each balanced disclosure asks for one column of address bits. Separate possible disclosures act on the same blind record. Smaller tolerances preserve the bounds. The blind upper bound there recovers the whole support with vanishing error in $`O_\theta(k\ln k)`$ rows. This suffices throughout.

## Early lower bound

Fix one balanced partition. Define

```math
 r=\max\{1,\lceil12\varepsilon k\rceil\}.
```

We need only $`r\le k/1600`$. Otherwise $`r\le13u`$ makes the linear lower bound sufficient.

### Random positions with a constant probability of legality

Place one mark in each of $`3k/5`$ cells and two in each of another $`k/5`$. Assign the cell types uniformly to the labels and index the $k$ marks in uniform random order. This gives the cell vector $C$ of the [comparison](comparison.md). Conditional on $C$, independently pick a uniform site within each specified cell, **with replacement**. A collision in a double cell has probability $`2/k`$. By a union bound, the event $V$ that all sites are distinct has probability at least $`3/5`$. Conditional on $V$ these are valid inputs.

Take any protocol of finite worst expected cost $B$ on valid inputs. Stop the experiment after at most $`m=\lceil6B\rceil`$ rows, using a fixed answer on overrun. Markov's inequality leaves success at least $`1/2`$ on each valid input, also when $`B=0`$. Run this bounded rule on all paths, extending any undefined choices arbitrarily. No success requirement is imposed on collisions or auxiliary inputs.

### A subset the reference experiment hides

Use the two laws $P,Q$ of [the comparison](comparison.md#statement). Under both, a uniform $r$-subset $J$ of the $k$ indices designates cells for one additional mark per selected index. Let $U$ count how many selected indices come from original single cells. Its mean is $`3r/5`$, so $`G=\{U\ge r/3\}`$ has probability at least $`2/5`$ since $`U\le r`$. Under $P$ the choice of $J$ is independent of the original experiment, and this bound holds for every original cell vector.

Let $E$ be $G$ together with simultaneous success on the **original** histogram. Then $`P(E)\ge(2/5)(3/5)(1/2)=3/25`$. Success here compares with the list of original cell masses, also defined for a multiset.

Under $Q$, condition on the augmented cell histogram and $U$. Among the $H$ cells now containing exactly two marks, $U$ are promoted singles, and the rest are untouched doubles. In particular

```math
 H\ge k/5-r\ge k/10.
```

The promoted set is uniform among the $U$-subsets of those $H$ cells by permutation symmetry of the original allocation and selection. Even after conditioning on the record it stays uniform. Given any assignment of original and extra marks producing this histogram, all positions in each cell are independent uniform and all marks use the same detection law. The policy uses only the fixed partition, its tape and the counts. Consequently its entire record and answers depend on the assignment only through the augmented histogram in distribution.

For any two possible promoted sets $`D,D'`$ consistent with success of the same list, the union of cells in $`D\setminus D'`$ has original totals differing by $`|D\setminus D'|`$. Hence $`|D\setminus D'|\le2\varepsilon k`$ by the triangle inequality after normalization. This applies even if the answer list violates additivity. On $G$, $`2\varepsilon k\le r/6\le U/2`$. Fix any successful set if one exists. Every other successful set must contain at least $`\lceil U/2\rceil`$ of its elements. A uniform $U$-subset contains any specified $h$ of them with probability at most $`(U/H)^h`$. A union bound gives

```math
 Q(E\mid\text{augmented histogram},U)\le 2^U (U/H)^{U/2}
 \le (40r/k)^{r/6}
 \le \exp\left(-\frac r{12}\ln(k/r)\right),
```

where the first bound is conditional on the histogram and $U$ on $G$, and the last two bounds are uniform there. Off $G$ the event is empty.

### Comparing the costs

Projecting the divergence to the indicator of $E$ and using the [upper bound (1)](comparison.md#statement) gives, for a constant $`K_\theta`$,

```math
 K_\theta\frac rk\,m
 \ \ge\ D(P\Vert Q)
 \ \ge\ P(E)\ln(1/Q(E))-\ln2
 \ \ge\ \frac r{100}\ln(k/r)-\ln2 .
```

Here $`r\ln(k/r)\ge\ln k`$ in the stated range. Thus $`B=\Omega_\theta(k\ln(k/r))`$. Since $`u\le r\le13u`$, this and the linear bound give the early order, including $`r=1`$ for exact counts. The truncation only uses a time guarantee on actual supports. Conditioning on validity **before** the comparison would destroy the independence used to price the additional positions.

## A matching early budget with two rounds

SYNTH's nonadaptive upper bound already suffices. A direct budget argument for this adaptive experiment also avoids any likelihood comparison on histograms. Choose $`L=\lceil A_\theta(1+\ln(k/u))\rceil`$. Measure each cell $L$ times and call its total detected count $T_i$. Allocate $`R_i=L+T_i`$ fresh repetitions to that cell. Across the two rounds,

```math
 dL+\sum_i R_i\le 2dL+kL=5kL .
```

For a cell containing $`s\ge1`$ positives, $`T_i\sim\mathrm{Bin}(sL,\theta)`$. With probability at least $`1-\exp(-\theta sL/8)`$, $`R_i\ge\theta sL/2`$ by a binomial lower tail. Divide the fresh total by $`\theta R_i`$ and round to a nearest integer. On this good pilot event, an absolute integer error at least $`j\ge1`$ requires deviation before rounding of at least $`j-1/2\ge j/2`$. Conditional on the pilot, Hoeffding's inequality on $`sR_i`$ trials bounds this tail by

```math
 2\exp\left(-\frac{\theta^2 R_i j^2}{2s}\right)
 \le 2\exp\left(-\frac{\theta^3 L j^2}{4}\right).
```

The error on a bad pilot is at most $`1+s/\theta`$, and empty cells are exact. Summing the tails and using the exponential pilot bound gives expected absolute error at most $`C_\theta'\exp(-c_\theta L)`$ per cell, uniformly in its size. Choose $`A_\theta`$ so that the expected sum of absolute errors is at most $`u/3`$. With probability at least $`2/3`$ this integer sum is strictly below $u$. For $`u=1`$ every cell is exact. Otherwise summing estimates on each union and dividing by $k$ gives the required accuracy simultaneously.

Only a structural count of measurements is claimed. All real observations in both rounds use the specified $`\theta`$. The proof gives no uniform dependence as it approaches the endpoints.
