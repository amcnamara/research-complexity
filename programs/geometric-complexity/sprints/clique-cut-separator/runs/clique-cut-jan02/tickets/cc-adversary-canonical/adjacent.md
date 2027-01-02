# An exact extension across one-bit ties and strict losses

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The [full table on a fixed quadratic part](carrier.md) can be placed inside a larger comparison in which **every original defect is one bit from a genuine row**. That same row is tied at a second defect one bit away. At every second defect the one-bit ties affinely span the **entire hyperplane of loss quadratics** vanishing at its violated cut. Other one-bit neighbors are strict. All these rows and columns have distinct loss polynomials and share their actual payment vectors. Serving the entire enlarged table adds at most $4N+2$ products, with $N$ the **source** bit length. The argument uses every cross-comparison.

This leaves a concrete distinction. The common row has strict loss on the original defect's violating cuts. It is tied on the second defect's cut. We do not assert that the original defect has a one-bit neighbor tied at its own violation.

## The comparison

Use the [signed source grid](../../../../MODEL.md#the-registered-test) with required list $X$, forbidden list $Y$ and distance $H$. Keep **every** encoding. Use all $N$-bit words as indices $z$ for the added comparisons, including exact cancellations and free words. With the [cover notation](cover.md#statement) of `9a47e38eec565f97d726de21e3e1964f6923e8a2` let $`c=192mk`$. There is a canonical positive grid at the polynomially larger size $`S=64kR`$ with the following words.

* $`B_z`$ preserves all three classes exactly. Its distance to $`B_{z'}`$ is $`cH(z,z')`$.
* $`D_z`$ is forbidden at just one designated cut, the same cut for every $z$.
* $`T_{z,I}`$ and $`R_{z,I}`$ are genuine one-bit neighbors of $`D_z`$, tied and strict respectively there. The indices $I$ are the subsets of at most two axes in the final section. In particular $`T_{z,\varnothing}`$ is also one bit from $`B_z`$. It has positive loss on every violating cut of $`B_z`$.
* $`U_z`$ is another one-bit neighbor of $`B_z`$, genuine with strictly positive loss everywhere.

The final comparison uses $`B_X`$ and **all** the added genuine rows against $`B_Y`$ and **all** the $`D_z`$. Let $\widehat H$ denote its distance. For every $`0\lt\alpha\le1`$, the entire admissible range,
```math
 \begin{aligned}
    a&=\mathrm{rank}_+(H-(\alpha/c)\mathbf 1),\\[0pt]
    a&\le \mathrm{rank}_+(\widehat H-\alpha\mathbf 1)
                                   \le a+4N+2 .                       \qquad (26)
 \end{aligned}
```
There are no false instances, separate preimages of a repeated row or assumptions on product precision. The comparison is a restriction of the larger signed table. The upper estimate in (26) is for this restriction. On the source side it charges the complete signed table at the indicated positive decrease.

## Adding one switch to the section

Use the four-cycle construction of [the adaptive cover](cover.md#literal-realizations) at the new $S$. Its cycles use multipliers $`R^2`$ and $R$, independent of $S$. Write $`F_z(t)`$ for (24) in that note and choose one common zero $`t_0`$. All its coefficients are integers. Choose literals $`l_i`$ of $t$ vanishing at $`t_0`$ and take a new axis $u$. Put
```math
    C=\binom S2,\qquad M=2^{5kW_R},\qquad K=2^{6kW_R},\qquad
    d=K(S-2)/S .
```
As $S$ is a power of two, $d$ is integral and divisible by four. Prescribe for $`B_z`$ the homogeneous reading
```math
        4F_z(t)+M(1-u)\sum_i l_i+\frac{d}{S-1}(1-u).                \qquad (27)
```
At $u=1$ this is the original comparison with positive scaling. At $u=0$ it is strictly positive and larger than every original absolute reading. Indeed all coefficients and values of $`4F_z`$ are bounded by $`2^{4kW_R}`$ times a polynomial in $S$. The two extra terms are nonnegative sums of literal and literal-product readings. Conversely fixing $u=1$ in a genuine decomposition leaves the inverse argument in [the block construction](cover.md#a-block-with-many-common-zeros) intact. This proves the original sign and genuineness statements, including the free gap. All readings of the original objective comparisons remain available at their common scale. The inactive choice does not introduce another loss there.

Let $E_f$ denote a unit edge. Use an edge $g$ from a filler to the endpoint selected by $1-u$. Its reading is $`1/C-(1-u)/(S-1)`$. Put $`T_z=B_z+K E_g`$. The exact equality
```math
       \frac{d}{S-1}(1-u)+K\left(\frac1C-\frac{1-u}{S-1}\right)
                                      =\frac KC u
```
gives the reading $`4F_z+M(1-u)\sum l_i+(K/C)u`$ for $`T_z`$. Choose two other edges $f,h$ between fillers and take
```math
               D_z=T_z-E_f,\qquad U_z=B_z+K E_h.
```
For the complete list of axes put $`l_0=u`$. Let $`e_\varnothing=f`$. For a singleton $I$ take the edge from a neutral filler to the endpoint selected by that literal, and for a pair take the edge between their selected endpoints. Use
```math
            T_{z,I}=D_z+E_{e_I},\qquad R_{z,I}=D_z+2E_{e_I} .
```
In particular $`T_z=T_{z,\varnothing}`$. The change from $`T_z`$ in readings for the two families, with $a=1,2$ respectively, is
```math
          \frac{a-1}{C}-\frac a{S-1}\sum_{i\in I}l_i+
              a\,\mathbf 1_{\{|I|=2\}}\prod_{i\in I} l_i .             \qquad (28)
```

## All signs and the span

At the cut $`(u,t)=(0,t_0)`$, (28) gives readings zero and $1/C$ and the defect $`D_z`$ reads $-1/C$. At every other designated cut $`T_z`$ has loss greater than two, by the bounds on $M,K$ and $`F_z`$. The changes in (28) cannot make these losses nonpositive.

For genuineness, write $`4F_z`$ in the literals vanishing at the chosen zero. Its constant term is zero. Replace any negative pair term $`-b l_i l_j`$ by $`b l_i(1-l_j)-b l_i`$ for $b$ positive. Thus it is a nonnegative sum of literal products and literals minus $`\sum_i p_i l_i`$ for $`p_i\ge0`$. Even after including the negative unary terms of (28) on these axes we have $`\sum_i p_i\lt M-1`$ and $`M+2\lt K/C`$. For each $i$ use
```math
        p_i((1-u)l_i+u-l_i)=p_i u(1-l_i).
```
This pays the subtraction using the two available terms of $`T_z`$. The remaining coefficient on $u$ also covers its possible subtraction in (28). All other terms of (28) are nonnegative mask readings. For $`U_z`$ the constant $K/C$ suffices directly, using $`p_i(1-l_i)`$ to cover the negative unaries. Thus all the claimed genuine readings have actual nonnegative mask representations, even when $z$ itself is forbidden.

For $a=1$ the changes (28) give zero, nonzero multiples of every $`l_i`$, and each $`l_i l_j`$ after removing the two singleton changes. These form the promised affine basis of the hyperplane. At the chosen cut the five types $B,D,T,R,U$ have distinct values. Within a type, unequal source words differ by a nonzero integral reading of $`F_z`$ somewhere, by [the distinctness result](cover.md#why-even-sets-of-values-suffice) applied to the full sections. Its factor four defeats any difference of the two unit-edge changes, whose absolute difference is at most two since the range of edge readings has length less than one. At equal words, (28) distinguishes the indices by their coefficients. Thus even a complete identification by the selected loss polynomial leaves all these comparison words distinct.

## Reserving the bits

Use the same fixed reference correction and scaled tight center as in [the literal layouts](carrier.md#putting-the-slopes-in-actual-unsigned-fields). Shift all blocks of (24) left by two, so the low two places are unused, and include the integer terms of (27) by the monomial masks in the fixed part. Use $`d(E_{f'}-E_{g'})`$ for its last term with a filler edge $f'$ and a second filler to the same endpoint as $g$. The difference of their readings is $`(1-u)/(S-1)`$. Use fresh fillers for these roles. Avoid the fillers of $g,h,f$ and the singleton-test filler in the fixed corrections, cycle layout and monomial completions. There is ample room since doubling the previous size adds $`32kR`$ to the mask size and three times that many labels. The new singleton and pair test edges cannot belong to a varying cycle, since the endpoint-to-filler tests use a fresh filler, and each cycle uses one literal endpoint only.

The center is divisible by more than $2K$. All perturbations just described are divisible by four. Add one tight mask consisting of a neutral marker and fillers containing $f$ and missing the fillers of $g,h$. It touches none of the other test edges. This sets the low two places at $f$ to $01$ and leaves the high $K$ places zero at $g,h$. The changes from $`B_z`$ to $`T_z,U_z`$ are therefore single bit flips. In $`D_z`$ the low two places of every $`e_I`$ are zero, giving the other one-bit assertions. The special bit values are independent of $z$.

These perturbations and all the nonnegative representations have weight at most $K$ times a polynomial in $S$. The tight kernel estimate with $`kW_R+S^2\log S=o(W_S)`$ applies unchanged, keeping all edges positive, every other cut strictly positive and all genuine representations inside the cone after absorbing their kernel differences. The literals, fixed arrays and reserved bits have polynomial generation cost and $`O(W_S)`$-bit constants. No unknown mixture is required.

## Paying the complete table

For each word its variable bits are exactly $c$ copies per source bit, allowing complements. The remaining bits depend only on its type and index. Call their distance $d(i,j)$ between a row type with index $i$ and a column type $j$. Outside the original block these two patterns always differ. There are only two column types.

Restricting to $`B_X\times B_Y`$ proves the lower bound in (26). Extend the original products scaled by $c$ by zero off that block. Put one copy of the $2N$ directed source-bit products scaled by $c$ on the added rows against **all** columns. Put another on the original rows against the added columns. These supply the entire contribution $cH$ outside the original block. Finally for each of the two column types pay one row function equal to $`d(i,j)-\alpha`$ outside the original block and zero inside, times the column type indicator. This is nonnegative since $`\alpha\le1`$. The resulting vector on each physical row is used at every column, including on the shared nearest neighbors and the full affine bases. One-bit comparisons force the upper endpoint one for $\alpha$. This proves (26).

For widths optimized over positive decreases, a source decrease greater than $1/c$ can first be reduced to $1/c$ at cost one constant product. Thus all of these adjacency tests together preserve the full price up to linear cost. This conclusion does not require the inherited list to follow any bit allocation. It also gives no reason to assume a list for the original restriction can pay a further untested column of the larger signed grid.

## Checks and provenance

[Adjacent.lean](Adjacent.lean) proves the switch identity, simultaneous payment of the negative unaries, the secondary sign check and the scalar payment identities. [adjacent.py](adjacent.py) checks 153,664 neighbor readings at four reduced sizes, the pair basis differences and 17,856 exact table entries at three decreases including $`2^{-256}`$ and one. The table check uses small disjoint index lists to test all type interactions. The global realization, resource estimates and rank comparison are by hand. Use the [pinned commands](parity.md#provenance-and-checks) with `Adjacent.lean` and `adjacent.py`.

I compared the [shared slack test](../cc-adversary-sharing/common.md) and searched the program index for adjacent Hamming payments. The same [Hamming sources](parity.md#provenance-and-checks), [physical section](carrier.md#checks-and-sources) and coverage limitations apply. The proposed additions are the switch, the one-bit affine bases and the bound for one full comparison. Priority and independent verification are open.
