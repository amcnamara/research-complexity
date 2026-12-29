# Finite certificate for the ternary induction

Run `python3 -B ternary.py` in this directory. The [driver](ternary.py) compiles [ternary.cpp](ternary.cpp) as C++17 with Clang and the undefined-behaviour sanitizer in a temporary directory. It verifies the [induction](ternary.md) using only integer and rational computations. The table bounds sets of words. It never searches over decoding rules.

## Numerical inputs

The ordinary lower bounds for dimensions zero through six are $`1,2,3,5,8,12,18`$ by the [elementary count and checked examples](capacity.md). The next three inputs are EXTERNAL-PUBLISHED:

* $`C_3(7)\ge29`$ and $`C_3(8)\ge44`$ by Brink, [Theorem 4, 2011](https://cs.uwaterloo.ca/journals/JIS/VOL14/Brink/brink3.pdf#page=3).
* $`C_3(9)\ge68`$ by Kolev and Baicheva, [Theorem 1, 2013](https://www.moi.math.bas.bg/oc2013/a21.pdf#page=6) and [completion of the computation](https://www.moi.math.bas.bg/oc2013/a21.pdf#page=8).

We use their numerical conclusions for ordinary covers. Their finite exclusions were not rerun. For higher dimensions the lower estimates $L_d$ use only $`L_{d+1}=\lceil3L_d/2\rceil`$ by [one-position projection](limit.md). This step also appears in [Brink, equation (1)](https://cs.uwaterloo.ca/journals/JIS/VOL14/Brink/brink3.pdf#page=2).

For upper bounds the driver checks four covers by direct expansion of every box. Their sizes at lengths ten through thirteen are $`104,156,234,361`$. They came from extending graphs on fewer positions. Each mask gives the neighbours of a vertex, with bit zero denoting the first vertex. The driver checks symmetry and absence of loops, uses the [even-degree construction](limit.md#ternary-specialization-and-proof-status) and marks every covered index in a base-three array. For larger lengths we use the proved bound $`C_3(k)\le\lfloor2(3/2)^k-1\rfloor`$. These inputs to the slope checks assert no optimality.

## What a table entry means

Retain $m$ rows with repetitions and strip constant positions. The quantity bounded is $`s=|X(P)|`$ from [the section formula](capacity.md#counting-in-any-dimension). The entry `A[m][d][b]` bounds $s$ with **at least** $d$ varying positions and maximum digit multiplicity in any of them at most $`\lfloor m\,\mathrm{bands}[b]/100\rfloor`$. The last band is 100 percent and band ten is 65 percent, using zero-based numbering. Let $U(m)$ denote the entry for zero required positions and the last band.

Compute in increasing $m$ and, for each $m$, decreasing $d$ from 24 to one. At $d\lt24$ the new case has **exactly** $d$ varying positions. Take the maximum with the already computed bound for at least $d+1$ and with the previous band. For $d=24$ do the calculation for at least 24. At $d=0$ add only the all-constant possibility $s=1$. Thus size one gives zero for all positive $d$ and one at $d=0$. There is no upper cutoff on the true dimension.

The following caps apply in the exact-dimension case:

```math
s\le3^d,\qquad s\le m3^d/L_d,\qquad
s\le3^d-2^d\quad\text{if }m\lt L_d.
```

Use [random replacement](limit.md#how-efficiently-can-a-list-cover-whole-boxes) for the second. An uncovered index excludes all its avoiding words for the third. For at least 24 positions we can use $`10^{12}`$ since $`s\le m^\alpha`$ and $`m\le4600`$. At $m=4$ the [bound of eleven](fibres.md#a-small-refinement-for-three-symbols) applies throughout.

## Projections and bands

Fix an upper bound $H$ on all varying-column multiplicities before a split. A projected list with between $l$ and $u$ surviving rows, $`1\le l\le u\lt m`$, is bounded by `child(l,u,H,d)` as follows.

* If the number of survivors is at most $H$, another varying position could become constant. Use $`U(\min(u,H))`$. The unrestricted optimum is nondecreasing by duplicating rows, so using a bound at the larger size suffices.
* If more than $H$ survive, at least $d-1$ positions still vary, and all their multiplicities are at most $H$. Pad to $u$ rows preserving that cap. With $w$ surviving rows, each position has $`3H-w\ge u-w`$ slots left across the three digits since $`3H\ge m`$. Fill each column independently. Use the smallest band at size $u$ permitting multiplicity $H$ and the requirement of at least $d-1$ positions. In particular, padding need not keep the rows distinct.

Take the maximum of the applicable bounds. For each band we make two estimates on the same new case.

1. Choose a column attaining the greatest multiplicity anywhere. Its maximum digit count lies between the previous band cutoff plus one and the present cutoff, also between $`\lceil m/3\rceil`$ and $m-1$. Split the integer range into intervals $[l,h]$ of at most $`\max(1,\lfloor m/1200\rfloor)`$ integers. For this interval we can use $H=h$. Put $j=m-h$. After deleting the largest digit the survivor count lies in $`[j,m-l]`$. After deleting the second largest it lies in $`[j,m-\lceil j/2\rceil]`$. If $v,w$ are the respective child bounds then $`2v+w`$ bounds $s$. Maximize over intervals and apply the preceding caps.
2. Choose a column with the **least** fraction $f$ of witnesses on full lines. Its maximum multiplicity can be anywhere from $`\lceil m/3\rceil`$ through the current band cutoff $H$ capped at $m-1$. For each interval use the same survivor ranges but this time use the full $H$ throughout. Start with the smaller of $`2v+w`$ and the estimate from step 1. When $2h\lt m$, all three digits occur and deleting the least frequent leaves between $j$ and $2h$ rows. Call this third bound $t$. Refine the estimate by the entropy test below and maximize over the intervals.

Carrying the previous band and the higher-dimensional cases forward by maxima permits skipping an interval whose upper estimate is already covered. Empty intervals do not contribute. These choices round outwards at every projection.

## Both entropy bounds

Use base-three entropy for the uniform distribution on $X(P)$. If $s\gt0$, the [conditional entropy argument](fibres.md#the-count-with-a-strict-shortfall) gives a position where $`f\le\log_3(s)/d`$ even if there are more than $d$ varying positions. We use the least $f$ throughout.

For exactly $d$ varying positions set $`\delta=s/3^d`$. Apply the same entropy argument to the **complement** in that product if $`\delta\lt1`$. Every line there has size zero, two or three. Along axis $i$ the fraction of complement words on two-point lines is $`2s(1-f_i)/(3^d-s)`$. Compared with entropy one, these lines lose $`\log_3(3/2)`$ each. The sum of the conditional entropies is at most $`\log_3(3^d-s)`$. Rearrangement gives

```math
d(1-f)\ \ge\ \max\left\{\frac{-\log\delta}{\log3},
\frac{-(1-\delta)\log(1-\delta)}{2\delta\log(3/2)}\right\}.
```

Both expressions decrease as $`\delta`$ increases. For the second this follows from $`\log(1-\delta)\le-\delta`$. At one use zero. For at least 24 positions retain only the first bound with $d=24$ and $`\delta=\min(1,s/3^{24})`$.

Given an upper bound $R$ on $s$, substitute $R$ for $s$ and round the resulting $`\delta`$ up to a multiple of $`1/32768`$. The table `defect` lower bounds the right side in units of $`10^{-5}`$. For $`0\lt x\le1`$, `neglog` sums the first 50 terms of $`-\log x=2\sum_{i\ge0}u^{2i+1}/(2i+1)`$, $`u=(1-x)/(1+x)`$, scaling by $`10^8`$ and rounding down when forming powers and dividing terms. All terms are nonnegative. At a zero complement we set its contribution to zero. Upper bounds $`1.099,0.406`$ on $`\log3,\log(3/2)`$ follow from the positive exponential sums checked by the driver.

Let $b$ be the resulting integer and $`a=10^5d`$. The [count of full lines and singletons](fibres.md#the-count-with-a-strict-shortfall) for two and three deletions gives, respectively,

```math
s\le \frac{3a(v+w)}{2a+b},\qquad
s\le \frac{a(v+w+t)}{a+b}.
```

Use the latter only when the third child was bounded. Round down, decrease $R$ if possible, and repeat at most four times. Each pass is valid on its own. The iteration need not reach a fixed point.

## Checks on the table

With the notation of [the induction](ternary.md#notation-and-two-bounds-on-lists), the driver checks the first power bound at $`230\le m\le4600`$ with $U(m)$, and the second at $`800\le m\le4600`$ with the 65 percent band. At the last dimension entry only $`(m/2)^\alpha`$ may be used since the true dimension may exceed 24. Earlier entries may use the quartic bound for their exact dimension. Once the power bound holds, the remaining counts can only decrease. It also verifies $`4U(a)/a\le2300^\alpha/4600`$ at every $`1\le a\lt230`$.

For each $`10\le k\le19`$, take the explicit upper size $M$ from above and $`B=3^k/M`$. For $`1\le m\le\min(4600,M-1)`$ check the 65 percent band at $d=k+1$ against $Bm$, and check $`4U(a)\le Ba`$ for $`1\le a\le7m/20`$. For all $`k\ge20`$ together use $`B=2^{19}`$, $d=21$ and every $`m\le4600`$. These slopes never exceed $`3^k/C_3(k)`$.

The power comparisons use $`2.709\lt\alpha\lt2.71`$ checked by integer powers. For bases at least one, use 2.709 in lower estimates. On the unit interval the same exponent gives upper estimates, rounded up by binary search to units of $`10^{-5}`$. The four endpoint checks in `endpoints` use $0.712$ as a lower bound on the denominator $`\lambda`$ in the last two terms of the [column bound](ternary.md#the-balanced-induction). No floating-point approximation enters acceptance. The induction, entropy inequalities and interpretation of this finite computation are hand arguments.
