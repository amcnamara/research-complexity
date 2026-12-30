# The cost of changing the two lists, and a pooling control

**Author result.** There are choices of the [complete payment system (21)](../hamming-width/sharp.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d` for which the prescribed two parity lists do not admit simultaneous directions. Even reallocating the individual positions between parities arbitrarily before assigning their directions fails. At least $`\Omega(N)`$ positions have to serve both parities on the test or be added, opened or changed. On the pairs used to prove this, the order is tight. In particular **pooling** can repair this test without changing even one payment. This distinguishes reallocating a slot from letting its two signed sides contribute to both classes.

Here $t=p=q=m$, $`N=m^2`$ and $D=3m(3m+1)/2$. Use any growing multiple $m$ of $17$, and an integer $`128\le L=o(m)`$. In particular one may take $L$ of order $`\log m`$ or keep it constant. Costs count each position once. The lower bound holds with arbitrary coefficients, including zeros and arbitrarily small positive payments. The comparison has no bound on precision.

## Choosing the supports

Use the [overlap theorem (15)–(17)](overlap.md) at `ffe7a2476f1137b0d210644e4e8428730d6c62cd`. Put $v=m/17$. Act by its eleven residue matrices on the first factor of $`\mathbb R^{17}\otimes\mathbb R^v`$, keeping the second fixed. Retain the notation $`M_i`$ for these $m$ by $m$ matrices. As in [the first embedding](encoder.md) put $`K=\lfloor N/(2L)\rfloor+1`$ and take $H$ invertible binary, unit upper triangular in the seventeen diagonal blocks, with total weight $K$. Use the eleven changes $`D_i=H M_i`$.

Add one further label $`*`$ and take $`D_*=H'P^8`$, where $H'$ has exactly $K$ ones strictly above the diagonal in the diagonal blocks, and zeros elsewhere. These choices are possible for all sufficiently large $m$ since $`m\le K\le 17v(v-1)/2`$. With the same basis in all blocks,

```math
       M_*=H^{-1}D_*,\qquad M_i\pm M_*\text{ is invertible for every original }i.
                                                                    \qquad (24)
```

Indeed $`M_*`$ strictly decreases the within-block coordinate index on basis vectors wherever it has a nonzero coefficient. Every $`M_i`$ and its inverse preserve that index. Thus $`M_i^{-1}M_*`$ is nilpotent. The spare shift $8$ is distinct from every shift in (15), so all twelve supports $`F_i`$ are disjoint and each has size $K$.

As before let the binary base be one on negative entries and zero elsewhere. For every even-weight twelve-bit word $x$, use the tuple

```math
                  A_x=B+\sum_i x_i D_i.                             \qquad (25)
```

All these tuples have the same parity as $B$. Toggle a common spare bit $b$ outside the supports to get the opposite family. The sample is required to annihilate every even combination of the $`F_i`$ over the binary field. This is exactly the [sample construction](encoder.md#choosing-the-sample-in-the-original-construction) with eleven pivots in place of thirteen. The minimum nonzero weight is $`2K\gt N/L`$. The choice of $L$ used for that probability calculation needs only $`L\ge128`$. The circuit size, width $O(NL)$, complete residual, exact distance on **all pairs**, and the weighted tests are unchanged. In particular on either family separately all sampled bits are constant. A sampled bit may differ **between** the families.

## Pinning every orientation despite reassignment

Keep the true odd maps on the original parity groups and zero signed directions on the payment residual. On these two families combine the two lists for counting purposes. For a given original or extra label $i$ and value $`\sigma\in\{0,1\}`$, count the positions that can carry a product when $`x_i=\sigma`$ on the row and $`1-\sigma`$ on the column. There are $2LK$ such raw positions from the two lists. The orientation is the same for the two families since the spare bit is outside the supports.

Allow $`b_0`$ exceptional positions in total, including any positions shared across parities, changed or added. For a shared position count it only once even if used often. Every other position contributes on at most one of the two within-family tests. For a product that is zero on a whole family one of its two sides is identically zero there, so it can be removed on that family. Write $`c^\pi_{i\sigma}`$ for the remaining counts assigned to class $`\pi`$, with

```math
                  c^0_{i\sigma}+c^1_{i\sigma}\le 2LK\le N+2L .
```

When the changes from two labels $i,j$ give an invertible difference for directions $`\sigma,\tau`$, use a pair changing just those labels. Such a pair exists for every prescribed pair of starting values by setting another bit to make $x$ even. The rank on $m$ copies is $N$. The other slots cannot help beyond rank $`b_0`$ on that pair, including any arbitrary changes to the sampled or residual slots. Thus for both $`\pi`$ we have

```math
             N-b_0\le c^\pi_{i\sigma}+c^\pi_{j\tau}
                        \le N+4L+b_0 .                              \qquad (26)
```

The upper bound uses the lower bound for the opposite class and the total budgets. With $`j=*`$ and $`\tau=0`$ this applies to every original orientation by (24). All original counts within one class therefore differ by at most $`4L+2b_0`$. Apply the upper bound to $(0,0)$ and $(1,1)$, meaning the two anchor labels with opposite starting values. Their matrix difference is invertible since $I+P$ is. Every original count in either class is at most

```math
                    N/2+6L+3b_0 .
```

Now restrict (25) to $`x_*=0`$. Remove $H$ by left multiplication as in [the first test](encoder.md#incompatibility-at-the-same-prices). We have (16) on the eleven bits with $k=vm$ copies per residue, $`n_*=N`$ and $`e=6L+3b_0`$, since the rank error from the exceptions is at most $`b_0`$. Consequently

```math
                      6L+3b_0\ \ge\ 10^{-12}N .                     \qquad (27)
```

For a prescribed list **without** reassignment even a single family suffices, with $`e=L+b_0`$ directly in (16). The extra label is then unnecessary. This proves the claimed lower bounds on changes. These are tests of actual simultaneous directions, even though each weighted rank test counts only what the same list can pay.

## Repair with separate lists

Partition the entire tuple cube into cosets of the binary space of even combinations of the twelve supports. Within any one coset all other bits are constant and the tuple parity is fixed. Relative to a chosen representative, write the tuple as in (25) with the base and entry signs appropriate to that coset. Thus there is one signed change matrix per label, common to all tuples **in the coset**. The coefficients of a slot at either endpoint are allowed to depend on that endpoint and therefore on its own coset.

For each support, in each list, increase the number of copies at **each orientation** from $LK$ to $N$ by splitting existing positive payment products into positive multiples summing to the original. It suffices to split one raw bit in the support, in both orientations. Completeness and all distance values and ties are preserved. This uses at most $48N$ extra positions. Order the copies consistently within each support. At a tuple take the $N$ permits of the appropriate orientation, one per copy, for the identity input readings. At a column tuple put the signed matrix change repeated on $m$ columns on its $N$ opposite permits, multiplied by $`1-2x_i`$ using the column's bit relative to its coset base. For an internal pair the readings meet precisely on changed labels and give the required difference. Keep both signed sides zero outside the assigned parity. This realizes every within-coset pair simultaneously and retains all true odd maps. It imposes no requirement on even pairs between cosets.

## Repair by allowing the same slots on both parities

Keep **all** original numerical products. On just the two families (25) and their spare-bit translates, use both lists at once. Each orientation has $`2LK\ge N`$ positions. On the first $N$ use the preceding readings with the same baseline on the twelve supports in both families. The reserved raw positions now contribute $`T_x-T_y`$ on every pair of the two families, where $`T_x`$ is left multiplication by $`\sum_i x_i D_i`$. On equal parities this is right. On opposite parities we must cancel it to leave the prescribed odd groups unchanged.

At least $w/8$ sampled coordinates change under the single spare bit, by the sparse guarantee. Each is constant on either family separately. Counting both lists and the repetitions gives at least

```math
                   2(w/8)\lceil8N/w\rceil\ \ge\ 2N
```

available positions in **each cross direction**. Use $2N$ of them to pair $`(I,T_x)`$ on the row with $`(T_y,-I)`$ on the column, i.e. the product of the horizontal matrix $`[T_y,-I]`$ with the vertical stack of $`I,T_x`$. This gives $`T_y-T_x`$ and no within-family term. Set all new signed readings to zero outside the two families. This is one assignment retaining every prescribed odd block on the whole domain and giving every even block of this test. It works also for the first fourteen-label example with its single spare-bit duplicate. It gives no assignment to the omitted even blocks.

This last comparison is important for interpreting (27). Stacking the families and treating the spare change as a perturbation in just a few raw positions would miss the sampled positions that switch with it. Their actual capacity suffices to cancel the cross contributions. The unrestricted minimum, a different legal encoder and the pooled lists on **all** even pairs remain separate questions.
