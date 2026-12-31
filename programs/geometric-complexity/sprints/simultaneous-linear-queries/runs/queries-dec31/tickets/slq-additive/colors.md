# What changing the lists buys

**TENSOR · author counterexamples to the splitting step.** There is one cubic dictionary at the [CONSTRUCT rate](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) with the following properties for all sufficiently large $u$. Write $`n=u^2`$, $`\ell=\lceil\log_2 u\rceil`$ and $`s_0=O(n\log\log u/\log u)`$ for the number of slots as in [the carry test](splitting.md). A piece can use arbitrary coefficients on $p$ labels. Different pieces may overlap or cancel.

* On the supplied lists, after deleting even an arbitrary eighth of the grid, agreement of the changes in each piece along the remaining carry-free unit edges leaves dimension $`O(u^{5/4}\log u)`$ for $`p\le\sqrt u`$. This holds with any number of pieces and any choice of exact coefficients on those lists.
* **Reselect anywhere in the entire dictionary** with $m$ pieces of $p$ labels each. In any quotient killing the whole dictionary kernel and making each piece additive on just the Boolean cube, the surviving dimension satisfies (6) below.
* Keeping the supplied lists only at a negligible set of axis queries forces **all** dictionary relations to follow from the full-grid decoder defects. This makes (6) apply to the quotient of [the splitting test](splitting.md) even with arbitrary reselection everywhere else.
* If one also changes the axis lists, there is an exact decoder with $`d_*=n`$ at $p=1$ and $`m=O(s_0)`$. Its quotient need only kill the relations seen by that decoder. Dictionary redesign is another escape.

For arbitrary reselection under the whole kernel condition, the quantitative bound on dimension is

```math
 O\left(p u^{15/8} + mp^2\log(2+pn/m)\right)\qquad (1\le p\le\sqrt u). \qquad (6)
```

Thus it is $`o(n)`$ for fixed $p$ and $`m=o(n)`$. At $`m=O(s_0/p)`$ the same holds for $`p=o(\log u/(\log\log u)^2)`$. Here $`m\log(2+pn/m)`$ increases with $m$, so one may use the upper limit on $m$.

The unrestricted lower bounds remain open. All constructions use exact real coefficients. All the selections and linear combinations are independent of the data. The dimension tests use one projection shared across the grid.

## Building the dictionary and the lists

Start with the pruned tables and reduced grouping of [the carry test](splitting.md), keeping all zero and repeated labels. The original storage $`L_0\le s_0u^{1/8}`$ includes a label for each address at each slot. A row tile and tensor path determine the address as a function of the query alone, **identically for every output tile**. This follows directly from [CONSTRUCT, (6)](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md) since $`H_\lambda(C(X_r))`$ uses only the query digits. Group the $`w=\lceil u/J\rceil`$ labels for a fixed row tile, path and address across those output tiles. Every group is either read in full or unused. Here $J$ is polylogarithmic, so eventually $`2\sqrt u\le w\le u`$. Each original label is supported on polylogarithmically many of the $n$ coordinates.

Use the following parameters.

```math
 c=\lceil u^{3/4}\rceil,\qquad p_0=\lfloor\sqrt u\rfloor,\qquad
 q=\lceil4n/c\rceil,\qquad f=2p_0 q=O(u^{7/4}).
```

Make $c$ disjoint copies called colors. Identify the data matrix space with $`\mathbb R^n`$. A mask is itself a stored matrix or a summand of one. We use two levels of the shared-mask technique in [the earlier TENSOR test](https://github.com/amcnamara/research-complexity/blob/556aa5abebecf05826f7e18f05a3813e5a9a3ab1/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/reuse.md). Here the purpose is to constrain sparse expressions **after projection**. The old rank test by itself gives no such constraint.

1. In each copy, augment every $w$-label group by $w$ zeros. To these $`2w`$ columns add the matrix $`N_g V_g`$ where $`N_g`$ consists of $w$ masks and every $w$ columns of $`V_g`$ are independent. The last $w$ columns of $`V_g`$ are the identity. Call these $`2L_0`$ labels per color the ordinary labels, including the group auxiliaries.
2. Per color $h$, append $f$ zeros and add $`N_h V_h`$ across **all** $`2L_0+f`$ columns, using $f$ more masks, every $f$ columns of $`V_h`$ independent, the last $f$ the identity. These last labels are the color auxiliaries. All mixing matrices can be rational. Take Vandermonde columns at distinct integers and left multiply by the inverse of the final square.
3. Store all $n$ raw coordinate readings once at additional cost $n$. They are available for reselection and for special axis queries. They are never free.

Here the symbols $g,h$ index disjoint group and color families. Write the full dictionary as

```math
                   D=A+\sum_j N_j V_j ,
```

where $A$ includes raw readings, all original copies and the zeros. Extend each $`V_j`$ by zero on labels outside its group or color. Each $`N_j`$ has all columns supported on a common set $`S_j`$ of at most $`4n/\ell`$ coordinates, specified below. Use jointly algebraically independent real entries at those positions, over the countable field of all initial data and mixing entries. No precision restriction is needed. All nonraw columns are nonzero since the color mixing columns are nonzero. Each is supported in the union of at most two such sets and one original tile.

The size is

```math
             L=c(2L_0+f)+n=o(u^3).
```

For regular queries choose color $`a_1\bmod c`$ and give just its selected groups, including their group auxiliaries, and its $f$ color auxiliaries. First subtract the color masks using those last $f$ readings. Then subtract each group of masks using its $w$ corrected auxiliaries. This recovers every selected original reading. The original combinations recover all outputs, with just $`2s_0+f`$ distinct readings on one list. In particular, the corrections can be shared among all outputs regardless of cancellation.

**Axis queries.** At each $`e_i`$ give the $u$ raw entries of row $i$. For every nonraw label $`D_l`$ choose a nonzero pivot $`(i,k)`$ and a different, as yet unused positive multiple of $`e_i`$ in the grid. There is room since $`L=o(u^3)`$ and $`K=u^4`$. At this multiple give the label and all raw entries in its support and row $i$, omitting the pivot from the raw list. Here we mean the union of the support and the row with that one position removed. Subtraction and division recover the missing entry. This uses $`O(n/\ell+u)`$ readings, within the same worst order. All other queries are regular.

For **any** exact coefficients on these axis lists the used space $`V=\sum_a\mathrm{im}\,B_a`$ contains first every raw axis and then every other label axis. Indeed the row readouts at $`e_i`$ are forced, and the missing pivot requires a nonzero coefficient on its label. Subtract its raw coordinates in the label space. The [dimension identity](amplification.md) now gives

```math
                     V=\mathbb R^L,\qquad H=\ker D,\qquad \dim H=L-n.
```

This also works after arbitrarily changing all other lists. Thus any map killing $H$ has the form $`P D`$ for a map $P$ on the matrix space, and the surviving dimension is the rank of $P$. Deletions below relax only the extra tests. The original exact recovery and full-grid defects are kept.

## Two algebraic facts used in both tests

**Choice of supports.** Use both scales

```math
             T_1=\lceil128 n\ell/c\rceil,\qquad T_2=\lceil u^{15/8}\rceil .
```

For $`T\in\{T_1,T_2\}`$ and every set of $T$ coordinate positions, all but at most $`\lceil8n\ell/T\rceil`$ of the supports $`S_j`$ meet it in at least $`\lfloor T/(4\ell)\rfloor`$ places. To see this, include positions independently with probability $`1/\ell`$ for each support, independently between supports. For the intersection size $X$ with a fixed set,

```math
 \Pr[X\lt T/(4\ell)]\le 2^{T/(4\ell)}\mathbb E[2^{-X}]
 \le \exp(-T/(4\ell)).
```

For $`b=\lceil8n\ell/T\rceil`$ simultaneous failures the probability is at most $`\exp(-2n)`$ for specified supports. There are at most $`2^n`$ tests of positions and $`\exp(O(b\log u))=\exp(o(n))`$ choices of supports, since the number of supports is polynomial. Also $`\mathbb E[2^{|S_j|}]\le\exp(n/\ell)`$, so exceeding $`4n/\ell`$ has exponentially small probability in $`n/\ell`$. The union bound gives both scales and all size bounds simultaneously. Fix any successful choice before the mask entries.

**Sparse lifts of prescribed vectors.** Suppose $`R:\mathbb R^n\to\mathbb R^T`$ has rank $T$. Pick $T$ independent columns and call a support good if it meets those positions in at least $`a=\lfloor T/(4\ell)\rfloor`$ places. For any $`v\le a`$ there is a rational $`v\times T`$ matrix $U$ with $`Q=UR`$ surjective on the coordinate subspace of each good support. We may also demand the first $v$ columns of $U$ be independent. Each test requires one nonzero minor polynomial, and their finite product is nonzero somewhere over the rationals by repeated univariate interpolation. Neither $R$ nor $U$ has to be independent of the dictionary.

Let $C$ have columns with at most $`l`$ nonzero entries each, such that $`R D C`$ is a matrix of rational targets. Let $M$ be the vertical stack of the $`V_j`$ for good supports alone. If $`k=\mathrm{rank}(M C)`$ then

```math
                       (v-l)k\le vn . \qquad (7)
```

Choose just $k$ columns with independent mixed vectors in $`M C`$. In $`Q D C`$ on these columns the right side is rational. Treat $Q$ and those columns of $C$ as given parameters. The coefficient system on the good mask entries has rank $`vk`$. Indeed $`Q N_j`$ can vary freely as a $v$-row matrix for each good $j$, independently column by column, by surjectivity on $`S_j`$. Horizontal concatenation of those matrices followed by right multiplication by the chosen full-column-rank part of $`M C`$ is surjective onto $`v\times k`$ matrices. Thus one can solve rationally for $`vk`$ mask entries from all other mask entries, $`vn`$ entries of $Q$ and at most $`lk`$ entries of $C$. Algebraic independence forces (7). This argument counts field generators even if all choices were made using the masks. It uses no assumption on the sizes of the coefficients.

## Test A. Surviving edges on the supplied lists

Keep all but at most $`|\mathcal A|/8`$ queries, with the initial lists as above. Suppose $`p\le p_0`$ and consider any exact decoder split on those lists. For each $`i\ge2`$ and piece $t$ require

```math
                 P D(B^t_{x+e_i}-B^t_x)=G_{it}
```

for all retained pairs of regular endpoints with $`x_i`$ even. The map $`G_{it}`$ must be the same across the pairs, but it can be arbitrary. Vanishing carry-free piece defects implies this with $`G_{it}=P D B^t_{e_i}`$. The test itself does not require retaining the coordinate queries or specifying the value at them.

At least $`c/2`$ colors have more than two thirds of their original associated queries retained and regular. Indeed the color classes under the residue rule have sizes within a factor $`1+o(1)`$ of one another and the exceptional axes are negligible. Otherwise the deleted and exceptional fraction would be at least $`1/6-o(1)`$. Within any such color, and for any $`i\ge2`$, the disjoint even edges in direction $i$ cover all but at most $`1/K`$ of the class before deletions. Some edge has both endpoints retained and regular. Thus each $`G_{it}z`$ has a representation after $P$ by at most $`2p_0`$ labels in **every** one of these colors.

The sum of the piece increments is $`P(e_i z^\top)`$ on every such edge. Therefore the increments span dimension at least $`\mathrm{rank}(P)-u`$ after allowing all $`i,t,z`$. If this dimension is at least $`T_1`$, select $`T_1`$ independent increments. Choose $R$ by composing $P$ with a map sending the chosen vectors to the standard basis. With $`T=T_1`$ we have $`a\ge q`$ and at most $`\lceil c/16\rceil`$ bad supports. Retain just the colors among the above half whose **color** support is good. Their number $h$ is at least $`3c/8`$ for large $u$.

For the first $q$ increments take one such representation per color. These columns together make a matrix $C$ with rational targets under $`R D`$, each of sparsity at most $`2p_0`$. In any one of the $h$ colors its $q$ columns are independent and use together at most $`2p_0q=f`$ labels. The color mixing matrix is injective on those coordinates. The $h$ color blocks have disjoint labels. Thus $`M C`$ has rank $`hq`$ already on the good color rows. Equation (7) with $`v=q`$ would give

```math
                  h(q-2p_0)\le n ,
```

contrary to $`h\ge3c/8`$, $`q\ge4n/c`$ and $`cp_0=o(n)`$. We conclude $`\mathrm{rank}(P)\lt u+T_1`$. Even relaxing the test to these surviving increments defeats a claim of universally small splitting loss on prescribed lists.

## Test B. Reselecting labels anywhere

Now discard all list restrictions and all supposition of a coloring rule in the decoder. Require $`P D B^t_x`$ to be additive on disjoint Boolean sums for every piece. The target in (6) is $`d'=\mathrm{rank}(P)`$. We give the proof for $`m\ge1`$. Let $`F_{ti}=P D B^t_{e_i}`$.

**Choose independent values.** Process the pieces in any order. For piece $t$ pass temporarily to the quotient by all images of earlier pieces at the coordinate queries. Choose a single $`z_t`$ maximizing the span dimension $`r_t`$ of the current $`F_{ti}z_t`$ in this quotient. Take a family of $`r_t`$ indices $`I_t`$ giving independent values there. By [the contraction argument](splitting.md) the increase in the total dimension of the images at this step is at most $`p r_t`$. The actual chosen values before quotienting are jointly independent, since each new family is independent modulo all earlier values. Write $`r=\sum_t r_t`$. Summing the exact decoder identities gives $`d'\le pr`$.

If $`r\lt T_2`$ this proves (6). Otherwise choose a map of rank $r$ on the matrix space by composing $P$ with a map sending the chosen values to the coordinate basis of $`\mathbb R^r`$. Call this map $`R_0`$. For each $t$ and each subset of $`I_t`$ use the Boolean query supported on the subset, that piece and test vector $`z_t`$. Collect its lift $`B_x^t z_t`$ as a column of $C$. Each column uses at most $p$ labels. By piece additivity, $`R_0 D C`$ consists exactly of the Boolean subset sums in the respective coordinate groups, including the empty sums. Thus by adding one column per piece **all** $`2^r`$ Boolean vectors can be represented, with at most $`mp`$ labels in the union of the supports of $C$. These combinations serve only as a dimension test. No scheme is assumed to read across queries for free.

**Bound that union using the masks.** Apply (7) to the first $`T_2`$ coordinates of $`R_0`$ with $`T=T_2`$, $`v=\lfloor T_2/(4\ell)\rfloor`$ and $`l=p`$. Then $`v\ge2p`$ for large $u$, giving $`k\le2n`$. Take $k$ columns spanning $`M C`$ and let $Y$ be the union of the original label supports of those columns. It has size at most $`pk`$.

* For a good group, every lift in $C$ has its group projection under $`V_g`$ in the span given by $Y$ in that group. If the group has at most $`w-p`$ labels in $Y$, subtract the corresponding combination using $Y$. The difference inside the group uses at most $w$ positions. Independence of every $w$ columns forces it to vanish. All labels used there are therefore in $Y$.
* Each other good group has more than $`w-p\ge w/2`$ labels in $Y$, and contains only $`2w`$ labels. All such groups together account for at most $`4pk`$ labels. The bad groups together account for at most $`2w\lceil8n\ell/T_2\rceil=o(n)`$ labels. Thus among ordinary labels the total support is $`O(pn)`$.
* Project the column span of $C$ onto its ordinary coordinates and then consider the kernel of this projection inside that span. On the kernel, the good color rows of $M$ read the good color auxiliaries directly, because the other coordinates are raw or bad color auxiliaries. This contributes at most $k$ to the kernel dimension. There are only $n$ raw labels and at most $`f\lceil8n\ell/T_2\rceil=o(n)`$ bad color auxiliaries. Hence $`\mathrm{rank}(C)=O(pn)`$. A column basis of $C$ now bounds its total support by $`O(p^2 n)`$.

Finally write $b$ for the size of that total support. Using the earlier representations and padding with $`mp`$ extra blank labels for counting gives

```math
                 2^r\le \binom{b+mp}{mp} 2^{mp}
                 \le \left(2e(1+b/(mp))\right)^{mp}.
```

For each set of labels this uses the pivot bound on the intersection of its span with the Boolean cube. Substituting the support bound and $`d'\le pr`$ yields (6). The key difference from counting all possible lists independently is that the same projection and masks must realize **every** Boolean sum in every selected piece.

## Where the stronger inference fails

The original decoder defects only identify the dictionary on $V$. Once the axis lists may also change, use the regular rule for **every** query. Correct the masks as in the construction. Split into one term per original slot, one per selected group auxiliary and one per color auxiliary, using a fixed ordering of slots and of their matching auxiliaries. Each is a one-label piece. On the label space define a new map that sends each ordinary original label to its unmasked base matrix, all auxiliaries to zero and any raw labels to their coordinates. It gives the same exact total answer on the chosen decoder, so kills $H$. The auxiliary pieces vanish under it. The remaining pieces are exactly the [digit-linear evaluated slots](splitting.md) independently of the color. This kills the extra carry-free defects and proves $`d_*=n`$.

The new map disagrees with $D$ on some label axes. In particular a color auxiliary is a nonzero combination of raw coordinates as a data functional, whereas its new image is zero. This relation is invisible to the new decoder. The full kernel condition in (6) cannot be inferred from exactness of an unspecified decoder. Removing all masks and using the original dictionary also works within the cap. A proof allowing some economical redesign, or using the total relations directly without a split, would have to address these escapes.

All these statements are invariant under invertible output changes of arbitrary condition number. For example right multiplication of every stored matrix by $B$ changes the test vector in the old decoder to $`B^{-\top}z`$. The label supports stay fixed, image spaces in the label domain are unchanged and projections on matrices transport by the inverse right action. Reversing the change covers decoders chosen afresh.

These are hand proofs, using [Local.lean](Local.lean) only for the contraction step. The counting of masks is existential and gives no finite-precision guarantee.
