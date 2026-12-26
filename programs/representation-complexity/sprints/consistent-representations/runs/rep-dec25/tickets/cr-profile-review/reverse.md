# Rechecking the three positive cells

The last row of the [score table](geometry.md#reconstruction-with-exact-cuts) uses [the pinned reverse estimate (2)](https://github.com/amcnamara/research-complexity/blob/285da5eeba7da651a4e5906768f022721da355f6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/reverse.md#what-to-clip). I kept the signed square of that proof. I checked the balanced product by comparing pairs of translated scores and derived a second estimate for the unequal-cell products by fixing the signs of one block. All restrictions below occur inside a proof about one label.

Use $`G=\mathbb F_2^3`$ with addition of parity labels. Let $H$ be an affine plane, $`z\in H`$, $`T=H\setminus\{z\}`$, $`O=G\setminus H`$. For three block sizes $`\mathbf r=(r_1,r_2,r_3)`$, possibly zero, use

```math
 N=\sum_i r_i,\qquad B_m=\binom m{\lfloor m/2\rfloor},\qquad
 B(\mathbf r)=\prod_i B_{r_i},\qquad
 h(N)=\sqrt{\max(1,N-1)},\qquad M(\mathbf r)=B(\mathbf r)h(N).
```

Use $B,M$ without arguments for the current system. Let $`f=\exp(q)`$ with any real quadratic including a constant. At cap $`t\gt0`$ let $F_i$ be the cell mass and $A_i$ the sum of $`\min(f(x),t)`$ in cell $i$. Set subscripts sum over cells. We need

```math
 J(f;H,z,t)=2A_T-F_G-2F_z\le4Mt.
```

## Trimming and the sign of the remaining test

Use the [checked single-cell bounds](https://github.com/amcnamara/research-complexity/blob/da940943257207aec5d2839e593d6920dd0b27ca/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds/review.md) for $`p_0=2,4`$ with respective costs $`D_2=B,D_4=M`$. On ignoring $`k\le p_0-2`$ cells other than $i$, the bound for $A_i$ is the full sum outside $i$ and the ignored cells divided by $`p_0-1-k`$, plus $`D_{p_0}t`$. In particular, ignoring the other two cells of $T$ gives

```math
 A_i\le F_z+F_O+Mt\qquad (i\in T).
```

For clarity, the [trimming rule](https://github.com/amcnamara/research-complexity/blob/da940943257207aec5d2839e593d6920dd0b27ca/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds/proof.md#why-the-cutoff-gives-exactly-the-requested-comparison) takes $`u=\min_{|S|\lt p_0} F_{G\setminus S}/(p_0-|S|)`$. A smallest minimizer is exactly the set of cells above $u$, by testing insertion and deletion of one cell. When the denominator is one, the remaining sum already bounds every remaining cell. Trim those heavy cells to $u$, largest atoms first with at most one split per cell. The remaining total is $`p_0u`$. At the weight $t$ of the last removed atom in a heavy cell $i$, the sum of fractions removed there equals $`(A_i-u)/t\le D_{p_0}`$ by ignoring $`S\setminus\{i\}`$. This works even when $`u=0`$.

Let $f,g$ be two such weights on disjoint signs, with labels added and costs $`B^{(i)},M^{(i)}`$ for sides $`i=1,2`$. Suppose each side passes the $J$ test for every plane, omission and cap with coefficient $`\lambda M^{(i)}`$ in place of $`4M`$, for some $`\lambda\ge4`$.

**Right side at most half in each cell.** Trim the left to quarter balance. For retained left cell totals $U$ with sum $m$, the score at right label $j$ on using full positive weights is

```math
 e_j=2U_{H+j}-m-4U_{z+j}.
```

For distinct $j,k$ the two planes are complementary or equal. In the first case $`e_j+e_k\le0`$ immediately. In the second the two omitted entries differ, leaving two entries in the plane with total at most $`m/2`$. Again $`e_j+e_k\le0`$. If one score is positive all others are at most its negative, so the right cell weights have nonpositive weighted sum of scores. See [opposed and half_average](ProfileCheck.lean).

This calculation bounds the retained **fraction of the original signed contribution** in each row. For the removed fraction use that a whole row with positive weight $w$ and label $i$ contributes
$`wJ(g;H+i,z+i,t/w)\le\lambda M^{(2)}t`$.
Total removed fractions are at most $`3M^{(1)}`$. Hence the bound for the product is $`3\lambda M^{(1)} M^{(2)}t`$. This argument only needs half balance and the stated test on the right.

**Right side with a dominant cell.** Write $`g=g_0+g_1`$ by trimming cell $j$ down to the total of all other cells. The removed part $g_1$ has support at most $`B^{(2)}`$ since that bound on the sum of fractions is integral and at most one atom is split. Subadditivity of clipping allows the two parts to be bounded separately. Columns in $`fg_1`$ cost at most $`B^{(2)}\lambda M^{(1)}t`$ together.

The retained $g_0$ needs its own test. For example, for one atom in each occupied cell with masses $`(10,1,1,0,0,0,0,0)`$, the maximum of $`J/t`$ over all tests rises from $`6/5`$ to $2$ after trimming to $`(2,1,1,0,0,0,0,0)`$. This example concerns the trimming operation on weights.

Write $V$ for the retained right cell totals. If $`j\notin T`$, then $`V_T\le V_G/2`$. Otherwise the clipped mass at $j$ is at most $`V_z+V_O+M^{(2)}t`$ by applying the single-cell comparison to the original $g$, since cells outside $T$ were unchanged. The remaining two cells in $T$ have total $`V_G/2-V_z-V_O`$. Thus $`J(g_0;H,z,t)\le2M^{(2)}t`$. The half-balanced calculation costs at most $`6M^{(1)}M^{(2)}t`$ for $`fg_0`$. Combining the two cases gives

```math
 J(fg;H,z,t)\le\max(3\lambda,\lambda+6)M^{(1)} M^{(2)}t
              =3\lambda M^{(1)} M^{(2)}t.
```

This also validates the slack allowed in the pinned product bound (4).

## Which pairs enter the square

Set $`a=A_T`$, $`b=F_T-A_T`$, $`c=F_z`$, $`d=F_O`$ and $`r=J(f;H,z,t)=a-b-3c-d`$. Only $`r\gt Mt`$ needs work. I checked the excess term by writing $`F_i^2-A_i^2=2A_i(F_i-A_i)+(F_i-A_i)^2`$. Its sum over $T$ is at most $`2(c+d+Mt)b+b^2`$. Consequently

```math
 \begin{aligned}
 Y&=a^2-\sum_{i\in T}(F_i^2-A_i^2)-3c^2-d^2-2cF_T,\\[0pt]
 Y-r^2&\ge2b(r-Mt)+4cd+2r(2c+d)\ge0.
 \end{aligned}
```

Write $`L=H+z`$. Each nonzero $`v\in L`$ pairs the eight cells. One pair $`\{i,j\}`$ lies in $T$. Denote the other three unordered pairs by $`\mathcal P_v`$. Then

```math
 \begin{aligned}
 Y&=Y_0+2\sum_{v\in L\setminus\{0\}}Y_v,\\[0pt]
 Y_0&=2\sum_{i\in T}A_i^2-\sum_{i\in G}F_i^2-2F_z^2,\\[0pt]
 Y_v&=A_i A_j-\sum_{\{k,l\}\in\mathcal P_v}F_k F_l .
 \end{aligned}
```

The partners of $z$ enumerate $T$ once. The other negative pairs enumerate all unordered pairs in $O$ once, accounting for the cross terms of $`d^2`$.

Every ordered word pair has a unique disagreement set $D$, hence the form $`(x,x^D)`$. Its cell difference $`\partial D`$ is the vector of block parities of $D$. In $`W_D(x)=f(x)f(x^D)`$ the quadratic terms crossing the cut cancel in the exponent. Thus $W_D$ factors into two exponential quadratics with block lengths $`\mathbf s`$ and $`\mathbf r-\mathbf s`$ where $`s_i`$ counts the sites of $D$ in block $i$. A product of clips is at most the product clipped at $`t^2`$. Negative terms retain the full products.

In one block of length $m$, for $`v\in\{0,1\}`$,

```math
 \sum_{k\equiv v\bmod 2}\binom mk B_k B_{m-k}
 =\binom m{\lfloor (m-v)/2\rfloor}\binom m{\lfloor (m+v)/2\rfloor}
 \le B_m^2.
```

Use zero for an impossible lower index. Count ordered subsets of the two indicated sizes by their symmetric difference of size $k$. The first contains $`\lfloor k/2\rfloor`$ elements of the difference, and they share $`\lfloor(m-k)/2\rfloor`$ outside. Multiply these counts across blocks.

Assume $`N\ge5`$. Then $`2h(j)h(N-j)\le h(N)^2`$ by the sum of squares bound for two positive sizes, and by $`2\le\sqrt{N-1}`$ at an endpoint. If all factors pass with coefficient $`\lambda`$ times their respective costs $M$, the product computation gives

```math
 Y_0\le\sum_{\partial D=0}J(W_D;H,z,t^2)
 \le(3\lambda/2)M^2t^2 .
```

## Unequal labels by fixing one block

For each nonzero difference $`v\in L`$, choose a block $k$ with $`v_k=1`$. If its length $`m=r_k`$ is zero then $`Y_v=0`$. Otherwise keep **both** orientations in $`2Y_v`$. For each mask of that difference fix the exact $m$ signs of $x$ in block $k$. Among the two possible labels in each pair $`\{i,i+v\}`$ exactly one agrees with the fixed parity. Thus membership in the positive pair is a single prescribed label on the two remaining blocks. The negative pairs give its full complement.

The restrictions leave a product of two exponential quadratics across the cut. For this product use the [half test for a product of labels](https://github.com/amcnamara/research-complexity/blob/25c4fde753344fcd173c3b4d536c6317efa3e761/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-pairing/induction.md#the-product-step-from-a-row-estimate). Here is the cost calculation by trimming. On each side use half balance with removal fractions $`\alpha_x,\beta_y`$. The portion with factor $`1-\alpha_x\beta_y=(1-\alpha_x)+\alpha_x(1-\beta_y)`$ has nonpositive full signed contribution since each summand has a half-balanced factor. For the remaining fraction drop negative terms and bound each positive clipped entry by $`t^2`$. The cost is at most $`t^2(\sum_x\alpha_x)(\sum_y\beta_y)`$. Each sum is bounded by the central product for the two remaining blocks on that side. The same argument covers a cell with no attainable word.

Thus the cost for this mask and fixing is at most $`t^2\prod_{l\ne k} B_{s_l} B_{r_l-s_l}`$. There are $`2^m`$ fixings of the signs and $`2^{m-1}`$ choices of the odd mask in block $k$. Summing over the other two blocks gives

```math
 2Y_v\le t^2 2^{2m-1}(B/B_m)^2,\qquad
 Y_v\le\frac{t^2 B^2}{4b_m^2}\le t^2 M^2,\qquad b_m=2^{-m}B_m.
```

Indeed $`b_m\ge1/\sqrt{2(m+1)}`$. For $`a\ge1`$, start with $`b_2=1/2`$ and use $`b_{2a+2}/b_{2a}=(2a+1)/(2a+2)\ge\sqrt{a/(a+1)}`$ to get $`b_{2a}\ge1/(2\sqrt a)`$. Then use $`b_{2a+1}=b_{2a+2}`$ and $`(m+1)/2\le N-1`$.

The pinned argument (8) reaches the same bound with the [quarter product estimate](https://github.com/amcnamara/research-complexity/blob/da940943257207aec5d2839e593d6920dd0b27ca/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-thresholds/proof.md#a-product-with-repeated-differences) and one orientation. Its factor of one half on the six charged cells is correct. The involution $`x\mapsto x^D`$ preserves $W_D$ and exchanges each pair, so half the total in each pair gives one representative's entire mass. The product constant two is canceled by the bound on the two $h$ factors.

## Closing the bound

For $`N\le4`$ every cell has at most $M$ words. Each nonempty block contributes $`2^{r_i-1}`$ per parity, equal to $`B_{r_i}`$ through size two, and at most one block can have size three or four, with ratio $`4/3\le h(N)`$. Hence $`J\le A_T\le3Mt`$.

For larger $N$, take $`\lambda`$ to be the maximum of four and the supremum of $`J/(Mt)`$ at the current sizes over all quadratics, planes, omitted cells and positive caps. Cardinality makes it finite. The induction hypothesis supplies four for each strictly smaller factor. A cut with one side empty uses $`\lambda`$ for the unchanged sizes. If $`\lambda\gt4`$, we can take the supremum using only $`r\gt Mt`$, giving

```math
 \lambda^2\le 3\lambda/2+6 .
```

This is impossible, even with the pinned proof's nine in place of six. The supremum need never be attained. This proves the needed comparison for finite coefficients, extending to normalized limits by continuity.

## Replay

Run `python3 -B -W error masks.py`. The exact tests cover both parities through length 250, all 3,920 choices of extreme quarter-balanced support and plane with omission, and all 2,640 integer vectors of sum ten with a strict majority. In 34 systems with caps, including empty blocks, dense interactions, tied levels and limiting maximizers, the code checks 1,632 oriented pair sums and 225,408 restricted comparisons. It tries every changed block as the fixed one and checks the product and clipping accounting against direct word sums. These are finite checks of the hand argument.
