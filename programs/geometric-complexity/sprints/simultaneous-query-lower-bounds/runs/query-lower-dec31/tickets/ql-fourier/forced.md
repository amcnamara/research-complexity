# Unique shortest readings still need an expensive frame

**FOURIER · obstruction after optimizing the shortest policy.** The [two-policy example](shortest.md) has a cheap matching policy. Here extra sign coordinates force the tree edges. Every request has **only one** shortest list and only one linear decoder on it. On a fixed positive fraction of the singleton dimensions, every frame of functions in that decoder span with unit lower bound costs quadratic activation energy. The minimum number of readings is smaller by a logarithmic factor. The obstruction disappears on the same store with a constant factor more readings.

## Statement

For every sufficiently large integer $u$ there is a dictionary of at most $`u^3`$ fixed scalar real linear measurements on $`u\times u`$ real matrices. For **every** sign request the unique shortest common list has exactly $`4u\lceil u/\lfloor\log_2 u\rfloor\rceil`$ readings. Let $V$ be the span of its decoder columns as vector functions of the signs. It contains all $`u^2`$ singleton dimensions. There is a subspace $H$ of them of dimension $`(1/2-o(1))u^2`$ such that

```math
             \|P_H f\|^2\le 25\,p_f\|f\|^2 . \qquad (7)
```

Here $`P_H`$ is orthogonal projection and $`p_f`$ is the uniform probability of any nonzero component. The estimate holds even if each scalar component of $f$ is an arbitrary real linear combination of all scalar components of all columns in $V$. In particular deleting dependent columns and arbitrary invertible changes of basis of the fixed decoder span cannot evade it. A family with lower frame bound one on $H$ thus has $`\sum_f p_f\|f\|^2\ge\dim(H)/25`$, by the trace argument in [the first proof](proof.md). This remains of quadratic order after losing $`o(u^2)`$ of the full singleton dimensions, by intersecting the retained space with $H$.

This is a result about **sign** requests. No unrestricted lower exponent follows. All arguments are over real scalars, with rational descriptions of logarithmic bit length sufficient.

## Store and policy on a block

As in [the tree](shortest.md#one-block), let the first $`r+1`$ input signs be $`a,x_1,\ldots,x_r`$ and use the new coordinates $`(a,a1_S)`$ for $`S=\{i:x_i\ne a\}`$. Take $`r\ge2`$. Append nine independent signs $`y=\beta p`$, where $`\beta=y_1`$ and $`p_1=1`$. Write $`\tau=p_2`$ and $`N=2^r`$. Fix

```math
 M=2^{20}(r+1)^3 N,\qquad
 U:\mathbb R^5\longrightarrow\mathbb R^9
```

with $U$ an injection whose image intersects every span of at most four nine-bit sign vectors trivially. Here is an explicit choice. Regard length-nine vectors as coefficient lists of polynomials of degree at most eight. Take $U$ to multiply a length-five polynomial by

```math
                 \prod_{i=0}^3 (X-26^{9^i}).
```

For any $`l\le4`$ independent sign columns, evaluate them at the first $l$ roots. Expand the resulting determinant by multilinearity in the rows. Each term before summing has the form $`26^{\sum_i d_i9^i}`$ times the determinant of the rows with indices $`d_i\in\{0,\ldots,8\}`$ of the original columns. The exponents for different tuples are distinct. The integer coefficients have magnitude at most $`4!=24`$, and some minor is nonzero. The leading nonzero power dominates by the geometric series. Evaluation is therefore injective on the sign span and zero on the image of $U$. The fixed integers here are large but independent of $u$.

Use $`s=|S|`$ locally. Put $`d(S)=\min S`$ with $`d(\varnothing)=0`$, and define $`J(S)`$ to record the size and first two elements of $S$ in increasing order with missing elements set to zero. Define

```math
       v_S=(1,s,s^2,s,d(S)),\qquad c=(0,0,0,1,0).
```

Use the tree edge with upper endpoint $`Q=S`$ and lower endpoint $`P=S\setminus\{d(S)\}`$ when $S$ is nonempty. At the empty set take $`Q=\{1\}, P=\varnothing`$. Write $`Q=P\cup\{i\}`$. The vector

```math
 w_{\tau,J(S)}=v_S+(M\tau-s)(v_Q-v_P-c) \qquad (8)
```

depends only on the displayed indices. In particular its first, second and fourth coordinates are $`1,M\tau,s`$.

Store the following directions, using the inverse coordinate change on the first positions as before.

```math
 \begin{aligned}
 G_S&=(1,1_S,Uv_S)  &&(S\subseteq[r]),\\[0pt]
 E_i&=(0,e_i,Uc) &&(i\in[r]),\\[0pt]
 L_{p,\sigma,J}&=(0,0,p-\sigma U w_{p_2,J})
          &&(p_1=1,\ \sigma=\pm1,\ J\text{ attained}).
 \end{aligned}
```

For $`\sigma=a/\beta`$ the requested vector is

```math
      aG_S+a(M\tau-s)(G_Q-G_P-E_i)+\beta L_{p,\sigma,J(S)} . \qquad (9)
```

Indeed the marker contribution of the first two terms is $`aUw_{\tau,J(S)}`$ and the remaining term corrects it to $y$. These four columns are independent. Reduction modulo the image of $U$ in the last nine coordinates eliminates all but the last label. On the first coordinates the only relation is the edge difference, whose lift has nonzero second coordinate in $`\mathbb R^5`$.

## Why no other four labels work

Any feasible set of at most four labels needs a vertex $G$ by the first coordinate and a label $L$ by reduction modulo the image of $U$. Call the $G,E$ labels core labels. If the selected $L$ labels have indices $`(p_l,\sigma_l,J_l)`$ and coefficients $`\lambda_l`$, the choice of $U$ gives **ordinary equality** $`\sum_l\lambda_l p_l=\beta p`$, since at most four sign patterns occur including $p$. After canceling these signs we have equality of the corresponding five-dimensional vectors from the core and $`\sum_l\lambda_l\sigma_l w_{(p_l)_2,J_l}`$. Thus

```math
    \sum_l\lambda_l\sigma_l=a,\qquad
    \left|\sum_l\lambda_l\sigma_l(p_l)_2\right|\ge1 . \qquad (10)
```

For the inequality, consider all possibilities with at most three $L$ labels.

* If all patterns coincide, use the first equality.
* If all are distinct, up to three distinct sign patterns with first coordinate one are independent. A line through two vertices has no third cube vertex, by projecting onto a differing coordinate. The coefficients in the sign equation are integers by Cramer's rule. Nonzero determinants of sign matrices of orders one, two and three have absolute values one, two and four respectively, by subtracting the first row from the others and using the two-by-two formula in order three. The coefficients sum to $`\beta`$, so the signed sum in (10) is odd.
* In the remaining case one pattern occurs twice and a different one once. The target must be one of them by the same line argument. If it is the repeated one the single coefficient is zero. Otherwise the single coefficient is $`\beta`$. Its contribution to the first equality in (10) is a sign, so the combined contribution of the other two is zero or twice a sign. Multiplying these two groups by their respective second signs still gives an odd integer.

If the at most three core labels are independent on the first $`r+1`$ coordinates, their coefficients have magnitude at most six. Use a nonsingular integer minor and bound each numerator by the factorial of its order. The second coordinate of their five-dimensional contribution then has magnitude at most $`18r\lt M`$, contradicting (10).

Hence there must be three core labels, dependent on the first coordinates. They must be two vertices of one cube edge and its axis. Three distinct vertices are affinely independent, and a vertex and two distinct axes are independent. For two vertices their difference must be parallel to the selected axis. The requested vertex $S$ must be on that edge. The only $L$ label has pattern $p$, coefficient $`\beta`$ and $`\sigma=a/\beta`$. Its fourth coordinate forces the size in $J$ to be $s$. The second coordinate forces exactly the multiplier in (9) on the edge difference.

Let $l$ be the size of the upper endpoint of this candidate edge. Its third coordinate after division by $a$ is

```math
 s^2+(M\tau-s)(2l-1)=(2l-1)M\tau-l(l-1).
```

Here $`s=l`$ or $`s=l-1`$. These values are distinct for different $l$ since $`M\gt r`$. Thus $`l=\max(1,s)`$. In the last coordinate equality requires both the same value of $`d(S)`$ and the same integer difference $`d(Q)-d(P)`$ as in (8), since the factor $`|M\tau-s|`$ exceeds $r$. At size zero the difference forces the edge to $`\{1\}`$. At size one the edge is already determined. At larger sizes the required difference is negative, forcing deletion of the minimum. This also fixes the recorded second element and therefore $J$. This proves uniqueness even on the boundary rows.

## What a scalar combination can do

Write $`z_S,c_i',h_{p,\sigma,J}`$ for arbitrary coefficient values at the three types of labels. Any scalar combination of decoder columns is

```math
 f=a\big(z_S+(M\tau-s)b_S\big)+\beta h_{p,\sigma,J(S)},\qquad
 b_S=z_Q-z_P-c_i'. \qquad (11)
```

Assume $`\|f\|=1`$. Conditional on $S$, average $`a\tau f`$ over the other signs. The result is $`M b_S`$ plus a function of $`J(S)`$ and has magnitude at most $`\sqrt N`$ by Cauchy. Thus for some function $B$ of the profile,

```math
             |b_S-B(J(S))|\le\sqrt N/M . \qquad (12)
```

Telescope from the root to recover $`z_S`$ from $`z_\varnothing`$, the sum of $`c_i'`$ over $i$ in $S$, and the sum of $`b_T`$ over nonempty suffixes $T$ of the sorted list of $S$. Now fix $a$, $`\beta`$ and $`p_3,\ldots,p_9`$, and average $`af`$ over $`\tau`$ only. Call this function $g$. The term in $`M\tau`$ disappears. Replacing each remaining $`b_T`$ by its approximation in (12), including the term $`-s b_S`$, changes $g$ pointwise by at most $`\eta=2r\sqrt N/M`$. No bound on the coefficient values was used.

Pair positions $`(1,2),(3,4),\ldots`$ in $S$. Within each pair fix the count of selected positions, fixing a possible unpaired position as well. Conditional on these counts, the pairs of count one have independent uniform signs specifying the selected position. Call these the swap signs. **On each such slice the approximation to $g$ has degree at most two in the swap signs.** Indeed every position in the sorted list depends on at most one swap sign. Each suffix size is fixed and its first two entries together depend on at most two swap signs. This handles the sums in the telescoping formula and the arbitrary function $h$ in (11), after the indicated averaging.

## Charging the pair differences

For this block take $H$ spanned by the orthonormal forms $`(x_{2i-1}-x_{2i})/\sqrt2`$. Multiplying them by $a$ on a fixed slice gives zero for equal membership, and $`\sqrt2`$ times a swap sign up to sign otherwise. Thus the vector of correlations of $f$ with these forms is the average over slices of the corresponding correlations of $g$ with these scaled swap signs. A slice fixes the counts and the other signs held fixed in forming $g$. Only swaps and $`\tau`$ vary.

Let $`p_C`$ be the conditional activity of $f$ in slice $C$. Slices with $`p_C\ge1/8`$ have total probability at most $`8p_f`$. By Bessel, the squared norm of the correlation vector on each slice is at most twice the conditional mean square of $g$. The unconditional mean square is at most one by averaging. By Cauchy the contribution from these slices to the norm of the average is at most $`4\sqrt{p_f}`$.

On every other slice $g$ is zero on more than three quarters of the swap cube, since its support has density at most $`2p_C`$. Write its degree-two approximation as $P$. For every two distinct swap coordinates there exists a two-face varying them with $g$ identically zero, by partitioning the cube into those faces. Taking the signed average on this face bounds the corresponding quadratic coefficient of $P$ by $`\eta`$. Similarly for each single coordinate there is a zero edge. Taking the half-difference there, and allowing for at most $`r-1`$ mixed terms, bounds that linear coefficient by $`r\eta`$. Thus every singleton coefficient of $g$ is at most $`(r+1)\eta`$ in magnitude. This includes the one-swap case, and the vector is empty when there are no swaps. The norm contribution of the remaining slices is at most

```math
             \sqrt{2r}(r+1)\eta\le1/\sqrt{1024N}\le\sqrt{p_f}.
```

The last inequality counts all possible $`(a,S,y)`$ for a nonzero function. Adding the two estimates proves (7).

## Cost and boundary

Use the [same division into blocks](shortest.md#direct-sums-keep-the-common-list) of nearly equal sizes, now with $`r+10`$ signs per block. For each block and output there are at most $`2^r+r+512(r+1)^3`$ labels, hence at most $`u^3`$ in total eventually. Direct sums preserve uniqueness of the lists and coefficients by restriction to each component. Coefficients use only the signs of their own block. Every scalar function (11) is odd because negating the entire request keeps the list and reverses both $a$ and $`\beta`$. Thus the independence and largest-atom argument in the two-policy proof applies to (7) as well. If total activity is at least half use contraction. Otherwise each block summand has activity at most the total activity, so orthogonality gives (7) for the sum. Sum over output components using the probability of the union for $`p_f`$. The space $H$ takes all output copies of all block pair differences. Only ten signs and at most one unpaired position per block have been set aside before taking pairs.

**More readings defeat this obstruction.** One can use just $`G_S`$ and nine fixed independent $L$ labels per block and output. Those labels span the last nine coordinates since summing over opposite values of $`\sigma`$ gives twice each $p$. Read $`G_S`$ with coefficient $a$ and correct the marker coordinates linearly. This decoder span contains the normalized orthogonal functions $`\sqrt N\,a1_{\{S=T\}}`$ for all subsets $T$ and the nine marker signs, covering all singleton directions at total activation energy ten per block and output. The new list size is at most ten. Thus (7) concerns exact minimum lists on this dictionary. The allowable constant increase alone shows why this does not give an access lower bound. The [full-grid control](proof.md#consequences-at-the-assigned-sizes) and the original question of bounding the dimension by the unweighted activity remain separate.
