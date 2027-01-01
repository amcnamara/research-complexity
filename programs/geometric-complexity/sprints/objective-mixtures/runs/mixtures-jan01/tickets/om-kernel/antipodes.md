# A constant correction and a quadratic rank in the same dictionary

**KERNEL · adverse test for [the midpoint bound](midpoints.md).** Keep the original mask prices, fixed zero target winner, all words, all negative vertices and all mixtures of at most two masks. There is one body $Q$ and one dictionary $F$, with $`\mathrm{xc}(Q)=O(r)`$ and $`b=O(r^3)`$, having the following properties. Fix $r$ disjoint pairs of labels, one label selected from each, and pair each such mask with its opposite. The stated ranks concern this collection of **complementary segments**.

| Pure coefficients | What is possible on all complementary segments at once |
|---|---|
| $`O(r^2)`$ active per mask | Every selection at the midpoints has $`\Omega(r^2)`$ affine correction dimension and a positive fraction need $`\Omega(r^3)`$ newly positive entries. A selection of dimension $`\binom r2`$ works on all the segments. |
| $`\Theta(r^3)`$ active per paired mask | One **constant nonnegative correction** supported on $`O(r^2)`$ indices works. It can use the **same midpoint coefficients** as the preceding selection. With these dense pure coefficients fixed one can also select corrections of dimension $`\binom r2`$. |

Here and below the exact dimensions are for $`r\ge5`$ and refer to the normalized corrections in [equation (3)](../../../../MODEL.md#the-exact-subtraction-problem). The two-mask dictionary is charged in full even when a column block is unused in one of the choices. The constant claim does not include the other segments. A [packed consequence](#simultaneous-blocks) gives the same distinction at total cost $`O_c(D\log D)`$.

## Set-up on one cube

Take $d$ signs $`z_i\in\{-1,1\}`$. In the direct case $`d=r`$ and $`A_z`$ takes one of two labels at each position. In a packed block take $`d=d_e`$ and use its real and dummy labels. For any fixed word, including all the other mode bits, the loss is

```math
      G_z=g\left(f+\sum_i x_i(z_i)\right),\qquad
      g(j)=(j-1)(j-2)/2
```

as in [the two-pattern calculation](triples.md#a-local-payment-for-two-patterns). All hit counts are between zero and $`k+2`$. The complementary mask is indexed by $`-z`$.

Let $`Q_0`$ be the [two-pattern body](triples.md). In the direct case use it on all $k$ label bits. In the packed case it is the local body of this block, separate from the global bit segments. Write $`h`$ for mass and $`m_i`$ for the mass choosing the positive label at position $i$. In the direct case these are the unit mass and the chosen positive label's individual frequency. Add one more segment per position, with endpoint readings zero and $`B(2m_i-h)`$, using the same original moment directions. Choose

```math
       \gamma=2(k+3)^2,\qquad B=\gamma\left(1+\binom{d-1}2\right).
```

At a pure pattern the new deficit at a column of signs $y$ is $`B\,\mathrm{dist}(z,y)`$ for Hamming distance. The deficit vanishes everywhere at its complementary midpoint. These are actual component deficits in the Minkowski sum. Fix one decomposition of each image vertex into component vertices. All formulas hold on the entire product, including any losing tuples.

The old dictionary with the new endpoint indicators works at unchanged width order. Its pure representation is sparse as in [the earlier proof](midpoints.md#sharpness-at-quadratic-pure-activity). Adjoin the following slots to those columns once. They will give the dense representation.

## Split the paired loss using one sign

Write $`P_z=G_z+G_{-z}`$. It has a nonnegative expression using at most $`O(d^3)`$ indicators of the patterns of $z$ **up to simultaneous sign reversal** on subsets of at most three positions. Indeed the total hit count of the two patterns is column data. Apply [the base formula](triples.md#why-three-positions-suffice-even-at-a-wrong-count) with $`m=H=2f+\sum_i (x_i(-1)+x_i(1))`$. This leaves just the nonnegative base, a constant and a sum of pair or triple terms including terms from the fixed hits. For each subset average the two opposite assignments to get a coefficient depending only on their class, since the whole expression is even. Thus write $`P_z=\sum_j A_j(z)F_j(x)`$. Use a slot for each subset and local class, so precisely one class is active per subset.

For the column define

```math
  \alpha_y=\frac{G_y-G_{-y}}{2P_y}\quad(P_y\gt0),\qquad
  \alpha_y=0\quad(P_y=0).
```

Double these slots by $`b'\in\{-1,1\}`$, taking pure row entries $`A_j(z)1_{z_1=b'}`$ and column entries $`F_j(x)(1/2+b'y_1\alpha_y)`$. They are nonnegative since $`|\alpha_y|\le1/2`$. They pay

```math
             P_z(1/2+z_1y_1\alpha_y).
```

On the opposite row the two payments sum to $`P_z`$. At $`z=y`$ the payment is exactly $`G_y`$, also at zero denominator. **None of these cubic many coefficients needs any subtraction.**

## Pay the odd residual on at most three positions

Set $`D(z)=G_z-P_z(1/2+z_1y_1\alpha_y)`$ for the current column. This is an odd function with $`D(y)=0`$. Each $`G_z`$ is quadratic in the signs. Its odd part is linear, and $`P_z`$ has just a constant and pair terms. Multiplication by the first sign leaves only singletons and triples containing position one. For this list $`\mathcal S`$ write $`\chi_S(z)=\prod_{i\in S}z_i`$. Then

```math
            D(z)=\sum_{S\in\mathcal S} a_S(\chi_S(z)-\chi_S(y)),\qquad
            |a_S|\le (k+3)^2 .
```

Indeed the coefficients are the uniform averages of $`D(z)\chi_S(z)`$ by orthogonality. The absolute difference of the two nonnegative payments defining $`D(z)`$ is at most $`P_z\le(k+3)^2`$. Evaluation at $y$ permits the subtraction of the displayed constants.

For each $S$ spend $`\gamma`$ of the Hamming budget per position in $S$. No position occurs more than $`1+\binom{d-1}2`$ times. The local function

```math
    L_S(z_S)=\gamma\,\mathrm{dist}(z_S,y_S)
                     +a_S(\chi_S(z)-\chi_S(y))                            \qquad (1)
```

is nonnegative, since a nonzero difference costs at least one disagreement. Its values at opposite local inputs add to the same number $`W_S=\gamma|S|-2a_S\chi_S(y)`$ regardless of the input. Include any remaining Hamming budget as separate singleton functions with the same constant-sum property.

Here is the factorization of such a local function. For **each** choice of exactly one input out of each antipodal pair, take its membership indicator as a row coefficient. There are at most $`2^4=16`$ choices on three bits. For a nonnegative function $L$ with opposite sum $W$, the column weights are zero if $`W=0`$. Otherwise use $W$ times the product probabilities selecting each input $a$ with probability $`L(a)/W`$ within its pair, independently across pairs. The resulting payment at $a$ is $`L(a)`$. These probabilities specify fixed real entries, with no randomization of the table.

Every indicator used here adds to one at opposite rows. The column weights of all these slots sum to $`Bd`$ because the odd function cancels and opposite Hamming distances sum to $d$. Their pure payment is $`D(z)+B\,\mathrm{dist}(z,y)`$. They use $`O(d^2)`$ slots in total. After adding the doubled paired-loss slots, the pure target and all the additional segment deficits are exact.

## Incorporate the original negative body

At each vertex $`q_0`$ of $`Q_0`$ its pure deficit on this cube is

```math
                T_z(q_0)=a+\sum_i b_i z_i,\qquad
                a=\delta+T_{\rm mid}(q_0),\qquad a\ge\sum_i |b_i| .       \qquad (2)
```

To see affinity, on the direct cube each actual label bit is fixed or affine in one sign. The reading on the original body uses just those bits and mass. In a packed block its local readings do the same. At unit pure mass the segment part of its support is linear in the number of positive bits, the count lift has $`w=1`$, every absolute reading equals one and each best count score is zero. Thus the pure support is affine as well. The common midpoint readings and the average pure support are independent of $z$. Their Jensen gap is the fixed $`\delta\ge0`$. Nonnegativity on every sign assignment proves the last inequality.

Use the row indicators $`1_{z_i=\sigma}`$ with column weights

```math
              |b_i|+\sigma b_i+\frac{a-\sum_j|b_j|}{d}.
```

They pay (2) and sum over both signs and all positions to $`2a`$. Duplicate these slots. Multiply one copy's column entries by $`\delta/a`$ when $`a\gt0`$ and the other's by the complementary fraction. When $`a=0`$ all weights vanish. The first copy's column sum is exactly $`2\delta`$ and the second's is $`2T_{\rm mid}(q_0)`$.

## One correction on the entire collection

The midpoint subtraction for the enlarged body is $`\Delta_*=\delta+Bd/2\gt0`$. Take $J$ to consist of the local indicators for (1), the leftover Hamming indicators, and the first copy from (2). Every such coefficient has pure average $`1/2`$ on **every** opposite pair. Their column entries sum to $`Bd+2\delta=2\Delta_*`$. Thus

```math
                    v=\frac{1_J}{2\Delta_*},\qquad F^\top v=\mathbf 1 .
```

At the midpoint $`\Delta_* v`$ removes exactly those averaged entries. The others stay unchanged, paying $`P_z/2+T_{\rm mid}(q_0)`$.

For weights $`1-\tau,\tau`$ with $`0\le\tau\le1/2`$ the exact Jensen gap is $`2\tau\Delta_*`$. Indeed the added segments and the original bit segments have affine support on each half. In the count lift the absolute readings of the changing bits equal $`w=1-2\tau`$ and the fixed ones equal one. The best scores are zero on the changing bits and $`\tau`$ on the fixed ones, so its support too is affine on each half. Thus the same $v$ subtracts $`\tau`$ from every entry of $J$, leaving $`(1-2\tau)`$ times the heavier pure coefficient there. No other subtraction is needed. Relabel the heavier sign to cover both halves.

On the other two-mask segments take the original two-pattern payments plus the actual new endpoint deficits. These rows may use different parts of the dictionary. Any change in pure representation leaves (3) of [the model](../../../../MODEL.md#the-exact-subtraction-problem) valid at positive subtraction by taking the difference from the new pure average divided by the gap. At zero subtraction use that average. The direct negative body has individual readings only and linear lift cost, so [the cubic width lower bound](triples.md#four-columns-per-triple) still holds.

## Holding different data fixed

Keep the dense midpoint coefficients just given and switch to the sparse pure coefficients of the old dictionary. Interpolate between these new endpoints and the retained midpoints on every complementary segment. This is exact by the affine supports on each half. The old pure coefficients involve at most two positions per polynomial term and affine lift deficits. The retained midpoints use $`A_j(z)/2`$ for each choice of pivot, zeros on $J$ and constant entries in the remaining copy of (2). Every one of the midpoint coefficients and pure averages is an even function given by constants and pair products. For a three-position indicator this follows from [the opposite-pattern identity](midpoints.md#sharpness-at-quadratic-pure-activity). The normalized corrections therefore have affine dimension at most $`\binom d2`$, also along the halves since both gap and unnormalized change interpolate from zero. The paired slots were all absent from the sparse pure representation. Their midpoint indicators include all three-sign patterns up to reversal, whose signed sums give every pair product. This gives equality and $`\Theta(d^3)`$ new positive entries at every midpoint. For any **other** selection with the same sparse pure coefficients, [the general midpoint bound](midpoints.md#a-quantitative-version) applies.

Alternatively keep the **dense pure coefficients** and use the old midpoint rule, with the symmetric choice between orientations and the additional endpoint deficits. On the dense paired slots the correction now includes the entire average $`A_j(z)/2`$ before normalization. It has the same pair-product lower bound. All dense antipodal indicators have constant average, and the old symmetric midpoint coefficients use at most the pair products, giving equality again. Thus even with both $C$ and $F$ fixed, dimension of the feasible set and dimension required of a selection can differ. In both comparisons it is the **column dictionary**, including all of its unused slots, that stays fixed.

## Simultaneous blocks

In the [packed two-pattern family](triples.md#local-means-held-fixed-in-every-block) keep the same anchors, balancing masks, markers and bit body. Enlarge each local body as above. For arbitrary pure masks outside the designated masks keep all new segment deficits by endpoint indicators. The cost remains $`O(D+\sum_e d_e^3)=O_c(D\log D)`$ with a single dictionary and all two-pattern choices. The common vertex hypothesis holds on the complementary midpoint list as before.

Allow arbitrary weights of both opposite patterns within each block, arbitrary anchors and balancing masks, and absent blocks. The local readings vanish off their own main masks within this union. Thus the unnormalized correction in the dense representation is the sum of each block's fixed direction times its local gap and the $k$ global bit corrections of [the earlier control](polygons.md#the-joint-dictionary-on-the-restricted-union). For a block with lighter mass $t$ the local gap is $`2t\Delta_{*,e}`$ by homogeneity. Every block's local corrected coefficients stay nonnegative. At a positive total gap normalize by its value. This uses at most one direction per block and one per label, supported on $`O(k+\sum_e d_e^2)=O(D)`$ indices.

At the balanced array midpoints all local masses, minority masses and global single frequencies are fixed. Hence even this sum is constant. The sparse pure choice on the same dictionary still requires $`\Omega_c(D)`$ independent directions on $`\Omega_c(D\log D)`$ new entries in the sense of [the midpoint theorem](midpoints.md), freezing the extra block. This control does not extend the constant choice to the convex hull of these rows. The extra segments use exactly the local bit readings, so the [one-pin obstruction](triples.md#local-means-held-fixed-in-every-block) on the full array hull remains unchanged.

## Evidence and scope

* [The segment comparison](segment.md) used different, exponentially wide dictionaries. Here the dictionary and negative body can be held fixed, the changes concern a simultaneous collection of complementary segments at optimal order in the individual-frequency class, and the pivot avoids removing any paired target payment. This tests the pure-activity premise of [the midpoint argument](midpoints.md) at `715c0ffdf37689a4a2ffe933256be35e26e47d28`. The antipodal split is just the vertex representation of a product of intervals. The sign expansion is elementary orthogonality. No priority or independent review claim.
* [Antipodes.lean](Antipodes.lean) checks the share, its bound, opposite payments, local nonnegativity and opposite sum, a product split, the offset split and the half-segment substitution. Eight declarations passed Lean 4.19.0 at trust zero with warnings as errors and only `propext`, `Classical.choice` and `Quot.sound`. The column assembly, support computation, dimension and packed argument remain hand proofs.
* [antipodes.py](antipodes.py) tests 209,712 target entries at one through four signs, four integer weight pairs and 704 distinct local selector tables. It includes 2,528 word and endpoint combinations of zero denominator. A separate check tests 88,428 count-lift entries on the local cube, including losing tuples. It omits the extra fixed bits of the direct case. All checks use integer scaling. Run `python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/antipodes.py` and substitute `Antipodes.lean` in the [Lean replay](corrections.md#evidence-and-comparisons).
