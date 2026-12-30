# Only earlier active inputs, with the intervals chosen on each order

**Strengthening of [the rank product (20)](balance.md).** A large formal matrix can count incoming signals which are zero, or directions which cancel after substitution. The following test charges a set of earlier **strictly positive** hinges and even lets them carry arbitrary replacement slopes. Each tied equation can choose a different start for its local interval after seeing the order. No record of these starts or of the active set is required as a premise.

## Which signals must reach the tied equations?

Fix the conditional description $`T`$ of [equations (1)–(4)](transfer.md), including the order of the remaining labels. Choose a point $`u`$ and abbreviate $`S=S_u`$, $`D_+=D_u`$. Thus $`S=L'+N'D_+S`$. Choose any $`d=t(q-1)`$ tied rows with independent $`J`$ images as before. Independently for each chosen row $`g`$, take any start $`b_g\le g`$ with $`g-b_g+1\le k`$. Indices refer to the surviving order. For $`I_g=[b_g,g]`$ write

```math
 \begin{aligned}
 v_g&=\text{last row of }(I-N'_{I_g,I_g}(D_+)_{I_g,I_g})^{-1},\\[0pt]
 f_g&=v_g L'_{I_g},\\[0pt]
 Z_{gj}&=\begin{cases}
 v_g N'_{I_g,j}, & j\lt b_g\text{ and }(D_+)_{jj}=1,\\[0pt]
 0,&\text{otherwise}.
 \end{cases}
 \end{aligned}                                                          \qquad (29)
```

Here $`I`$ inside the inverse denotes the identity. Expanding the recurrence inside the interval gives $`S_g=f_g+\sum_j Z_{gj} S_j`$. Write $`E`$ for the matrix of rows $`S_g-f_g`$ on the chosen labels. Define

```math
 c_u=\min\{|P|:\mathop{\mathrm{col}} E
                        \subseteq\mathop{\mathrm{col}} Z_{:,P}\}.           \qquad (30)
```

The notation $`\mathop{\mathrm{col}}`$ denotes column space. In particular $`c_u\le\mathop{\mathrm{rank}}Z\le d`$, and zero columns need never be selected. The minimum in (30) permits replacing all the original slopes by **any** matrix $`Y`$ with $`E=Z_{:,P}Y`$. The same replacement at label $`j`$ must serve every use of that label. Erasing groups whose terms cancel is allowed. The rank of $`E`$ alone can be smaller than this cost. For example one dense column can need every column of the identity to span it.

**Theorem.** Use $`R=\mathbb E c_u`$ in place of the tied rank in (17)–(21). All these inequalities still hold. In [the subset statement (26)](subsets.md) one can also use $`R_F=\mathbb E_F c_u`$. These conclusions hold even on minimizing $`c_u`$ over the choice of projected tie basis and all its starts separately for every $`u`$. Consequently at $`G=O(D\log D)`$, $`k\le n^{1-\gamma}`$ and $`H(T)\le(\gamma/4)a\log_2 n`$ for fixed $`0\lt\gamma\lt1`$, some positive fraction of orders need $`\Omega_\gamma(D)`$ different earlier active labels. This counts distinct original maxima even if intervals overlap and individual signals are used arbitrarily often. The rank of the actual $`Z`$ obeys the same lower estimate. The theorem for arbitrary fixed internal subtractions (16) is separate.

## Proof with no list of local intervals

Send $`P`$ as a sorted list with its length, at most $`(1+c_u)\lceil\log_2(G+1)\rceil`$ bits. The values in $`Y`$ are never sent. Group the possible end labels into successive tiles of length $`k`$, truncating the final one. Assume $`1\le k\le G`$. For tile $`B`$ let $`A_B`$ be that tile and its predecessor together, with just the first tile at the start. Every interval ending in $`B`$ is contained in $`A_B`$, and $`\sum_B |A_B|\le2G`$.

Given $`T`$ and $`P`$, use the fixed space spanned by the following rows for this tile.

* The pairs $`(L'_h,N'_{h,P})`$ for $`h\in A_B`$.
* The pairs $`(0,e_j^\top)`$ for $`j\in A_B\cap P`$, using unit rows in the $`P`$ coordinates.

Its dimension is at most $`2|A_B|\le4k`$, and the sum of the dimensions is at most $`4G`$. The actual pair $`(f_g,Z_{g,P})`$ for any end in the tile lies in this space. Indeed the $`v_g`$ combination of the first rows gives the right raw row. Every selected column in $`P`$ is positive, so among the second entries only coordinates inside the tile pair can require resetting to zero for the condition $`j\lt b_g`$. The unit rows allow exactly this correction. The space depends on no unsent sign, start or word.

Use the [selection in (18)](balance.md) on the second components $`Z_{g,P}`$ of the chosen pairs, grouped by their **end tiles** with weights $`|A_B|`$. Total rank is at most $`c_u`$. For a slope penalty $`\tau\gt0`$ the selected tiles have total weight at most $`c_u/\tau`$ and the sum of the unselected marginal ranks is at most $`2\tau G`$. Supply pivot labels for their span, the start of each pivot and the strict positive bits in the associated tile pairs. This costs $`O((1+c_u)\log(2G)+c_u/\tau)`$ bits. To determine a pivot pair, formula (29) needs only its supplied local bits, its start and the knowledge that all the chosen columns are positive. No individual description of the unselected pairs is used.

Within each fixed tile space restrict to second components in the pivot span, subtract the pivot pairs and retain the raw component. As in (19), the corrected spaces satisfy (9) with total dimension at most $`4G`$, largest dimension at most $`4k`$ and deficit at most $`c_u+2\tau G`$. In detail, on combinations of the chosen pairs the second component modulo the pivot span has rank equal to the marginal rank of that tile. Restricting to its kernel loses at most this many independent $`J`$ images. Subtracting the pivots now cancels the same unknown $`Y`$ on **every** remaining combination. Its resulting raw row annihilates $`W_u`$ because all the original rows were ties in (4). Adding back the pivot images costs at most $`c_u`$ across all tiles. Taking all pivots instead costs $`O((1+c_u)\log(2G)+k c_u)`$ bits and loses at most $`c_u`$ directions. This proves the promised substitutions in both coding arguments.

The partition into tiles was used only for the proof. It does not constrain the intervals chosen by the graph or demand any cost for a label crossing more than one interval.

## A consequence stated just with the surviving wiring

Suppose that after the supplied substitutions there is a set of $`m_u`$ earlier active labels such that every older active input to each selected local computation can be taken from this set, with arbitrary signs and reuse of their slopes. If these coefficients are those of (29), then $`c_u\le m_u`$. In particular it suffices that all nonzero columns of $`Z`$ are in that set. The price applies even if $`m_u`$ varies by order and different subsets of $`d`$ ties are used. Many distinct raw skips do not contribute to $`m_u`$.

The qualification about coefficients is essential. Allowing an arbitrary new loading matrix on the selected inputs would only measure $`\mathop{\mathrm{rank}}E`$. The proof needs a common list of directions that is determined by a few labels and the local words at its pivots. Nor can one simply specialize (29) to weight increments alone. Tied rows vanish there and lose the projected rank in (4).

## Local checks

[Window.lean](Window.lean) checks the common cancellation (`cancel`) evaluated on one increment, and the reset by unit rows (`reset`). [windows.py](windows.py) checks the recurrence, column cover and tile spaces exactly on eight labels with three designated ends. It varies all five remaining bits and all three lengths independently between one and three. In 864 cases, 33 need no earlier source and all 864 happen to have $`c_u=\mathop{\mathrm{rank}}Z`$. Two separate fixtures distinguish the costs. One uses the identity with equal nonzero slopes. The other has a column supported on the first row and two columns supported on the second, with opposite slopes on the latter two, so $`c_u=1`$ at rank two. These are linear algebra checks, without any claim of realizability on the price grid.
