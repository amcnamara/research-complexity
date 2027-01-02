# Exponential cost at the minimum observation dimension

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Consider a single affine map of the [registered binary input](../../../../MODEL.md#the-registered-test) of rank at most $`d=\binom k2`$, followed by a convex set in the observed coordinates. Even on **nonnegative arrays with the second fields fixed to zero**, any such separator has the following properties for sufficiently large $r$.

1. The map has rank exactly $d$. On one long block its entire reading, in suitable coordinates, differs from literal binary decoding by at most 512 units per edge.
2. If the acceptance set has an arbitrary real lift with $s$ inequalities then
```math
                   s+1\ \ge\ (3/2)^{r-2}.                            \qquad (1)
```
3. The same cost bound holds for a lift of the intersection of the inverse image with the cube. More generally it holds if that lifted set contains the required corners and all its points satisfy the pulled-back inequalities used below.

This rules out polynomial cost through **any** affine replacement of the decoded data of the same dimension. The unrestricted separator can pay for more directions and couple them across its lift. Binary agreement with an expensive convex set does not alone charge a different lift for that set. The [first dimension proof](views.md) used duplicate encodings. Here there are no duplicates. The [field comparison](https://github.com/amcnamara/research-complexity/blob/a2289ea60e8228fba512bf791630186b38472ab9/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/fields.md) permits nonlinear factors and is compatible with this restriction.

## Find a block with accurate decoding

Absorb the affine translation and write $A$ for the linear observation. Number bits from the low end starting at zero. Define

```math
 q=d\lceil\log_2(d+1)\rceil,\quad Q=2^q,\quad
 b=8q,\quad W=2b+2+6\lceil\log_2(k+1)\rceil .
```

Use $64d$ consecutive disjoint blocks of $W$ bit levels **on every edge**, starting at bit $k+2$. The first level above these blocks is $H=k+2+64dW$. Within each block the active levels have offsets $`2,\ldots,2b+1`$. Write $P$ for the restriction of $A$ to those $2b$ levels on all edges and $D$ for the ordinary linear decoder of just those digits with the lowest active one worth a unit.

**Claim.** At least one block satisfies

```math
          Pw=0\quad\Longrightarrow\quad
               \|Dw\|_\infty\le128\|w\|_\infty                        \qquad (2)
```

for all real $w$. This is an absolute error in units of the bottom active bit, even though the top active one is worth $`T=2^{2b-1}=Q^{16}/2`$.

Assume otherwise and fix a violating $w$ of norm one for each block. Use the [three edge coefficients](views.md#one-unit-from-the-face) of the unnormalized loss $`\ell_S`$. At an edge of maximum magnitude in $Dw$, varying just its endpoints in $S$ gives a mixed difference of magnitude above 128 in $`\ell_S(Dw)`$. With independent fair membership, the absolute value exceeds 32 with probability at least $1/4$. As in the [one-view proof](views.md#one-observation-of-rank-below-the-number-of-edges), choose one $S$ of size between $r$ and $2r-2$ with at least $8d$ such blocks. Orient the selected $w$ in each so $`\ell_S(Dw)\gt32`$. Call those blocks good.

### Two unsigned patterns tangent to this face

We need a choice of sign per block while the loss remains exactly fixed. In each of the three edge classes, on its $n$ edges choose digits $`j_e\in\{1,2\}`$ summing to a multiple of three. Starting with ones, at most two need changing. For the other sign use $`3-j_e`$ everywhere. The following construction applies to either list.

Repeat $`j_e`$ as a base-four digit in each of the $b$ pairs of active levels. The low two unused bits on each edge allow a value from zero to three. Choose these to sum in the class to $`4\sum j_e/3`$, a feasible integer. Thus the **total** of that class in the block so far is
```math
      4\frac{4^b-1}{3}\sum j_e+\frac43\sum j_e
                     =4^{b+1}\sum j_e/3 .
```

The coefficients of $`r(r-1)\ell_S`$ are $`(r-1)(r-2),-(r-2),2`$ respectively. Consequently its block value divided by $`4^{b+1}`$ is a positive integer $`M=O(k^4)`$ for large $r$. The internal $S$ contribution is of order $`r^4`$, the negative cross contribution of order at most $`r^3`$. Increase one cross edge and one outside edge by $`4^{b+1}x,4^{b+1}y`$, respectively, to make the value zero. Choose $x$ starting at $`\lceil M/(r-2)\rceil`$ with at most one increment so $y=((r-2)x-M)/2$ is integral. For even $r$ all three coefficients are even. Both numbers are nonnegative and fit in the upper reserved bits for large $k$. This changes no active digit.

Let $V$ and $`\Delta`$ be the sum of the tight cliques and the four-edge trade in [the face calculation](views.md#one-unit-from-the-face). Use $`V-\Delta`$ in the bottom $k+2$ positions, the chosen patterns in the blocks, and $`2^t V`$ above them, where $t=H+3q$. All fit since $`t+k+2=O(d^2\log d)\lt dJ`$. This gives a nonnegative array with loss exactly $-1$ for **every** sign list. Replacing $`V-\Delta`$ by $V$ or $`V+\Delta`$ gives a genuine tie or a genuine positive reading. Indeed **any** change inside the blocks leaving loss nonnegative gives a genuine input. The total perturbation from $`2^t V`$ is bounded by $`2^H`$ per edge and $`d!(d+1)2^H\lt2^t`$, so the same minor argument applies. All choices are on the registered grid.

### Rounding across pairs of bits

On each edge the lower and upper active bits in each pair are opposite. For the first pattern let $`s_e`$ be one if the lower bit is zero and minus one otherwise. For block sign $`\tau=\pm1`$ they are initially $`(1-\tau s_e)/2,(1+\tau s_e)/2`$. On a good block replace them by bits with means

```math
            1/2+u_e/8,\qquad 1/2+\tau s_e/4+v_e/8 ,
```

where $`u_e,v_e`$ are the two components of $w$ for that pair. The mean changes are $`\tau s_e/2+u_e/8`$ and $`-\tau s_e/4+v_e/8`$. Their weighted sum is $`(u_e+2v_e)/8`$. Thus the expected decoded change, in active units, is $Dw/8$ and has loss above four.

We require every outcome to have positive enough change. Within each edge class round pairs from highest to lowest. For sufficiently large $r$ each class has at least 48 edges. Keep the cumulative error $E$ of the class total on the part already processed, in units of its lowest processed pair, initially zero. First round the upper bit means with sum error $U$ of magnitude at most one. Use the [common-offset rule](views.md#the-moves-at-one-bit-level) directly on probabilities. Shift each of the $n$ lower bit means by $-(4E+2U)/n$, then round with sum error of magnitude at most one. The shift is bounded by $6/n$ and the original lower means lie in $[3/8,5/8]$. Every shift has mean zero, since each rounding error has conditional mean zero. The newly accumulated error is just the last rounding error. In particular its magnitude stays at most one.

At the bottom the absolute error in loss is at most the sum of the three absolute edge coefficients, less than two. Every outcome therefore gains more than two active units, erasing the deficit of one even before multiplying by the bit scale. Every changed string is required.

But the expected **observation** change is just $`\tau U_i`$ for a fixed vector $`U_i`$ per good block $i$. The parts involving $w/8$ vanish by $Pw=0$, and the coefficients of $`\tau`$ depend only on the fixed first pattern and the observation. Choose block signs to agree with a nonzero linear dependence among the $`U_i`$, taking arbitrary signs at zero coefficients. This is possible since the observation rank is at most $d$. The convex combination of those expected changes, weighted by the normalized absolute coefficients, is zero. The image of the forbidden string is in the convex hull of required images, a contradiction proving (2).

The many-test assertion in [views.md](views.md#many-observations-of-smaller-rank) also holds on this unsigned restriction. For a level block use just the top-bit columns to select a kernel direction as there. On the good event its loss can be made at least $1/4$ before weighting by $T$. Thus the above construction works for each observation on every block, for the **same** $S$ and first patterns. The sign-pattern count then applies unchanged.

## One common chart for all pure columns

Fix the block from (2). Its top-bit map $`P_*`$ is injective since $T\gt128$. It has $d$ columns and spans the image of $A$. Thus the rank is $d$ and we may use the chart $`R=T P_*^{-1}P`$ on this block. For any bit vector $z$ in the block, subtract $Rz/T$ at the top level, obtaining a kernel vector. With $`E=\|Rz-Dz\|_\infty`$ this gives

```math
        E\le128(1+\|Rz\|_\infty/T)
              \le128(3+E/T).
```

In fact the unchanged lower entries have magnitude at most one and the original top entries are zero or one. The displayed estimate already gives $`E\le512`$ for $`T\ge512`$. Equivalently, first remove the top bits of $z$ since their error is exactly zero, and apply the estimate with $2+E/T$ instead of $3+E/T$.

From now on set **all bits outside the active part to zero**. Use the chart divided by $T$. The images of zero and the top-bit clique encodings are exactly zero and the edge indicators $`v_A`$ of every $r$-set. These required points are fixed before choosing any new cut.

For each $S$ in the size range above, use its own $`V,\Delta`$, put $`L=Q^6`$, and take the forbidden string whose active decoding is $`LV-\Delta`$. It fits since the entries are bounded by $`L2^k+1\lt T`$. Its image has the form

```math
                       (LV+\xi)/T,\qquad \|\xi\|_\infty\le513 .
```

The overall physical power of two does not affect a cone sign. The next argument uses only the displayed images and common acceptance set.

## From strict separation to a common nonnegative table

For each cut choose an affine inequality $`\alpha+f(x)\ge0`$ valid on the observed acceptance polyhedron and strictly violated at its forbidden image, with $f$ linear. Normalize the maximum slack on zero and the pure columns to one. This is possible since the tight columns span $`\ker\ell_S`$ and a clique disjoint from $S$ has loss one, so these points affinely span. Write $`s_A=\alpha+f(v_A)`$. Then $`0\le\alpha,s_A\le1`$. Inverting a full minor of clique vectors shows $`\|f\|_1\le dQ`$, since the readings $`f(v_A)`$ have magnitude at most one and $`d!\le Q`$.

Let $m$ be the number of tight columns in $V$. Strict violation gives

```math
       (T-mL)\alpha + L\sum_{A\ \mathrm{tight}}s_A
              \lt 513dQ .
```

Since $`T\ge(m+1)L`$, both $`\alpha`$ and the tight slack sum are smaller than $`Q^{-4}`$ for large $r$. Choose a disjoint column $`v_0`$ and put $`a=f(v_0)`$. For every $A$, with $`j=|A\cap S|`$, the vector $`v_A-g(j)v_0`$ lies in the tight span. Its coordinates have magnitude at most $`1+r^2`$, so the same minor bound gives

```math
 |s_A-g(j)a|\le(1+dQ(1+r^2))Q^{-4}\lt Q^{-2}.
```

Some $`s_A`$ equals one, hence $`a\ge(1-Q^{-2})/r^2`$. Every disjoint entry is at least $`1/(2r^2)`$ and every one-hit entry at most $`Q^{-4}`$.

For a lift with $s$ inequalities, choose a single lift of each required pure column for use on every row. Farkas' lemma on a nonempty polyhedron expresses each row as a nonnegative combination of the same $s$ physical slacks plus a nonnegative constant, with equation terms zero. This applies also to the pulled-back inequalities on the cube intersection and allows unbounded fibers. Thus the resulting table has at most $s+1$ nonnegative products.

Take $m'=r-2$ variable labels, $r$ padding labels on each side, all disjoint. Use all subsets of the variables in each index. Adjoin all the row padding to the row, and enough column padding to bring each column to size $r$. The resulting hit is the variable intersection size. If $`s+1\lt(3/2)^{m'}`$, every disjoint cell has a product contributing at least $`\lambda=1/(2r^2(s+1))`$. Normalize each nonzero product to maximum left factor one, so the right factors are also at most one. Restrict both factors to values at least $`\lambda`$. These rectangles cover disjoint cells and avoid one-hit cells since $`\lambda^2\gt Q^{-4}`$.

By the [Kaibel–Weltge induction, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), also [checked on the earlier table](https://github.com/amcnamara/research-complexity/blob/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-partition/review.md), such a rectangle contains at most $`2^{m'}`$ disjoint cells. Briefly, record disjoint cells as ternary words with symbols neither, row only, column only. In any family avoiding cross intersections of size one, let $X,Y,Z$ be the respective tail sets after the first position. Then $Y,Z$ are disjoint and both $`X\cup Y`$ and $`X\cup Z`$ retain the avoidance property. Their combined size is at least the original size. Induct from the empty word. There are $`3^{m'}`$ cells to cover, proving (1).

## Verification and limit

[Digits.lean](Digits.lean) checks the signed means, scalar carry calculation, chart estimate after dropping top bits, and conversion of strict violation to small slack. Only `propext`, `Classical.choice` and `Quot.sound` occur. [digits.py](digits.py) checks 84,600 paired orientations, 384 successive carry updates and three field budgets with integer and rational arithmetic. Run `python3 -B digits.py` and the [pinned Lean command](caps.md#verification-and-comparison) with `Digits.lean`. The block selection, global transfer and asymptotic bounds remain hand arguments. Priority is open.

The first missing implication for higher rank is precise. The top columns are injective on the good block, but extra image coordinates may contain information independent of those columns. Dropping those coordinates could move a forbidden point into the accepted image. Neither normalizing factor scale nor counting possible bit encodings justifies that projection.
