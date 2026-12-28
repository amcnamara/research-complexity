# How much rounding is compatible with the relative target?

CLOCK · [Weight dispersion](cuts.md) · [First-column replay](weights.py)

Use a fixed realized schedule at width $`w\ge1024`$, sampling fillings with their true multiplicities. Fix any nonempty interval of columns. Put $`m=\lfloor(w-1)/28\rfloor`$. Split the first $28m$ steps into consecutive blocks of 28, and put $r$ blocks in each group, leaving $`g=\lfloor m/r\rfloor`$ full groups. For a step count the interval's digit sum in the destination row. Write $`Y_i`$ for the sum of these observations over group $i$. This defines $g$ integer coordinates. For the whole horizontal interval these are rectangular sums over the full width.

A box gives an interval of radius $h$ in each coordinate. Retaining a list means counting only arrays covered by its union. Allow different lists for each schedule and even for each exterior and set of anchor rows fixed as in [the change argument](cuts.md#from-changes-to-weights). Keep the indicated strip free between anchors. In particular do not give the list selector the unknown values of the coordinates it is trying to predict. The result allows all schedules to contribute.

**Threshold.** Suppose $`j/\log w\to\infty`$ and $`g\ge w^\eta`$ for some fixed $`\eta\gt0`$. This covers the clock exponent $j$ whenever the group length is at most a fixed power of the width below one. The radius scale for losing less than $`2^{-j}`$ in relative weight is

```math
 R=\min\{r,\sqrt{rj}\}.
 \qquad (1)
```

* For any fixed $K$, there is a constant $`c=c(K,\eta)\gt0`$ such that lists of at most $`w^K`$ boxes with radius $`h\le cR`$ miss **more** than $`2^{-j}`$ of the mass for all sufficiently large widths.
* One conditional box of radius $O(R)$ suffices to lose less than $`2^{-j-2}`$. Computing this box for given exterior data takes polynomial unary time. Summing over the exteriors remains a separate cost.

The scale is for **sums**, so divide by $28r$ for the average per row. The lower bound concerns retained mass. It assumes no deliberate extrapolation from the retained terms.

## Conditional variation

Use the fixed strip of at most four columns from the [cut proof](cuts.md). Given the exterior, the schedule and the strip digits at block endpoints, the block sums $X$ are independent. Outside contributions to each are fixed. Their conditional ranges have length at most $`M=4\cdot28\cdot5`$. Every block has a unit change, possibly following one preparatory change, that adds a nonzero signed length to the sum. The same description count as for the parity vectors therefore bounds each atom by $`\rho=B/(B+1)`$, with $B$ from the cut proof. For an independent copy $X'$,

```math
 \mathrm{Var}(X)=\tfrac12\mathbb E(X-X')^2
 \ge\tfrac12\Pr(X\ne X')\ge (1-\rho)/2=:v\gt0.
```

All constants are uniform over nonempty conditionings. For block sums in any one group write $`Z=Y_i-\mathbb E Y_i`$ under that conditioning. Independence and [Hoeffding, 1963, Theorem 2, inequality (2.6)](https://doi.org/10.1080/01621459.1963.10500830) give

```math
 \Pr(|Z|\ge t)\le 2\exp(-2t^2/(rM^2)).
 \qquad (2)
```

Use radius

```math
 H=M\min\{r,\lceil\sqrt{r(j+\lceil\log_2 w\rceil+4)}\rceil\}.
 \qquad (3)
```

The cap at $Mr$ covers the whole range about the mean. Otherwise (2) and a union over at most $w$ groups give the stated small loss. The proof also works at a precision exponent other than $j$ if it dominates $`\log w`$.

## Why a polynomial list needs this radius

For some positive constants $a,C$ depending only on $M,v$, each of the two tails satisfies

```math
 \min\{\Pr(Z\ge t),\Pr(Z\le-t)\}
 \ge \exp[-C(1+t^2/r)]
 \quad(0\le t\le ar/2).
 \qquad (4)
```

To prove this, first take any $n$ centered summands and write their sum as $S$. Then $`\mathbb E S^2\ge nv`$ and $`\mathbb E S^4\le 3M^4n^2`$ by expanding and discarding terms with a singleton index. Hölder gives

```math
 \mathbb E |S|\ \ge\space
 \frac{(\mathbb E S^2)^{3/2}}{(\mathbb E S^4)^{1/2}}
 \ \ge\ \frac{v^{3/2}\sqrt n}{\sqrt3 M^2}.
```

The positive and negative parts have equal mean. Put $`a=v^{3/2}/(4\sqrt3 M^2)`$. Each part has mean at least $`2a\sqrt n`$. Its contribution above $`a\sqrt n`$ is at least $`a\sqrt n`$. Cauchy–Schwarz and $`\mathbb E S^2\le nM^2`$ give probability at least $`(a/M)^2`$ in each direction. Split the $r$ summands into $`q=\max(1,\lceil2t^2/(a^2r)\rceil)`$ nearly equal groups. Here $`q\le r`$ and each group has size at least $`r/(2q)`$. Asking for the same sign on all groups and multiplying the probability bounds proves (4).

Fix $`L=(8M/a)^2`$ and take $c$ small enough in the following two tests. All logarithms in the tests are natural.

**Short groups.** For $`r\le L\ln w`$ take $`t=h+a\sqrt r/4`$. With $`c\le a/4`$ this fits (4). Any chosen coordinate interval misses one of the tails, since $`t\gt h`$. The missed probability is at least

```math
 \exp[-C(1+a^2/8+2c^2L\ln w)]\ge w^{-\eta/2}
```

for all large $w$ by choosing $`2Cc^2L\lt\eta/2`$. Independence across groups bounds the mass of the entire list by $`w^K\exp(-w^{\eta/2})`$.

**Long groups.** For $`r\gt L\ln w`$ put $`u=M\sqrt{2r\ln w}`$ and $`t=2u+3h`$. Then $`2u\le ar/2`$ with room to spare since $`2\sqrt2/8\lt1/2`$. Choose $c$ small enough that $`t\le ar/2`$. Fix an integer $s$ with $`s\eta\gt K`$. For each subset of exactly $s$ coordinates require those centered sums to be at least $t$, with all others in $`[-u,u]`$. By (2), (4) and independence, each such event has probability at least

```math
 (1-2w^{-3})\exp[-Cs(1+16M^2\ln w+18c^2j)] .
```

Indeed $`t^2\le8u^2+18h^2`$. Choose $`18Csc^2\lt(\ln 2)/2`$. The bound then exceeds $`2^{-j}`$ eventually. Distinct subsets differ in a coordinate on which the two events are separated by at least $`t-u\gt2h`$. A box meets at most one event. There are $`\binom gs\gt w^K`$ events for large $w$, proving the loss claim. Averaging the conditional bounds proves the result for the actual weights.

## Locating and adding the box

Given exterior data, enumerate the constant-size fillings within each block with fixed enclosing carries, multipliers and two anchor rows. Compute the mean of its strip contribution from exact counts. The known exterior sum is added to the center. Round each local mean down to a multiple of $1/w$. Over a group this moves the center by less than $r/w$. Use radius $`H+r/w`$, still $O(R)$. All centers are computable by integer arithmetic in polynomial bit time for the given exterior. In fact a block computation needs only the strip boundary data. The known exterior sum cancels in the centered test.

For example take totals over all columns and use only the first column as the variable strip. With its right carry vector fixed, sum over its digits, its free left carries and the anchor digits by a vertical scan. For a block with start digit $a$, end digit $b$ and given right carries, let $`m_z`$ count its fillings with sum $z$ of the destination digits. These are six-state counts with an additive sum counter. For each nonempty endpoint pair use the increment

```math
 wz-\left\lfloor w\frac{\sum_u u m_u}{\sum_u m_u}\right\rfloor
```

with weight $`m_z`$. Carry the end digit forward. Add increments until a group ends, require absolute value at most $`wH+r`$ and reset. Sum the incomplete tail without restriction. The accumulator is $`O(w^2)`$ in magnitude, so this costs polynomial time per right carry vector. It sums the anchors without listing their trajectories. [weights.py](weights.py) implements this operation as `rounded` and integrates it into `weight`. A fixed wider strip likewise has constant alphabet at any height and can be swept with both enclosing vectors given.

This upper construction grants conditional centers. It supplies no unconditional center computable without boundary data. In particular the independently forced changes show exactly why summing all exterior weights cannot be replaced by keeping a polynomial list of right vectors at that cut.
