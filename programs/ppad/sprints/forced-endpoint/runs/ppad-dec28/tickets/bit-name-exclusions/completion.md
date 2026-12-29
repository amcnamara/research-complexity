# Small exclusions and accepting affine regions

Use [the printer](printer.md) and the [parent positive certificate](../bit-variable-names/count.md#domain-and-positive-implication) at `a017ae3f7c75cb615388f07117d32f3dc6c78da5`. Fix a promised core $X$. On the full slice of ternary loop backgrounds with the first three successor functions identically zero, a term consists of

* a conjunction of any number of Boolean predicates on at most $w$ affine binary forms apiece, on arbitrary printed name and truth bits, and
* a separate arbitrary forbidden set $`F_s`$ in each name slot, all to be avoided.

A listed bad background $Y$ is targeted by this term if it satisfies it and at most $n$ complete records of $Y$, together with the term, imply badness **throughout this slice**. Pins may be different at each hit. Suppose the [exclusion weight](exclusions.md) is $`\lambda\lt z^{12}`$.

## An accepting region

Fix any accepted catalog and row selectors. Suppose a targeted hit $Y$ lies in a region specified by the following data.

* At most $C$ records have their actual three affine index maps imposed. Every other name ranges over the entire $`\ell`$-bit cube, with the separate leading bit zero. In particular the larger region need not give legal names.
* Keep all initial entries and the successor tables on $H$ zero. Impose at most $B$ affine equations of the printed fields.

Assume every point in this region satisfies the **predicate part** of the term. We will produce many distinct valid backgrounds inside it that avoid the forbidden sets as well. This excludes such a targeted hit under the global budget. The [partition](partition.md) explains why these are exactly the regions to charge.

## Positions to keep

Declare a record heavy if the sum of the sizes of its three forbidden sets exceeds $`m z^{-12}`$. Declare a coordinate heavy if more than $`m z^{-12}`$ slots forbid it. There are fewer than $`z^{24}`$ objects of each kind, because the total number of forbidden incidences is $m\lambda$. Collect the positions of the heavy records and heavy coordinates, the certificate records and the $C$ or fewer restricted records.

Close these positions under the actual dependencies of $Y$ and include $H$. Keep **both** records at each resulting position. By [the layer argument](printer.md#loop-and-closure) each added starting position costs at most seven positions outside $H$, even if its chosen names also occur in other rows. [Supply.lean](Supply.lean) proves this bound. Restricted records now have their original indices, and all retained records obey their exclusions.

Substitute the retained fields and all forced bits into the path equations. If some linear combination has a nonzero name part supported on at most $B$ remaining **records**, add their positions to the initial set, close it again and substitute. At each such operation the dimension of the projected span of name masks drops by at least one. Thus there are at most $B$ operations and at most $`B^2`$ extra starting positions. For the final closed block $P_0$,

```math
|P_0|\le p+7(n+C+2z^{24}+B^2)=O_{a,w,d}(n).
```

Here $`p=O(z^2)`$, $`z^{24}\le n^{24/100}`$, $`B=O_{a,w}(\log m)`$ and $C$ is bounded. The affine system stays consistent by $Y$. Each combination with nonzero remaining name part now touches **more than** $B$ records.

## Reserving legal bit choices

In the column space of the remaining binary coefficient matrix start with a basis for the truth columns. Extend it to a basis by individual name bit columns, using a different record for each name column. Indeed, if the chosen span is proper, a linear functional zero on it and nonzero on the column space gives a combination with nonzero name part, since it annihilates the truth columns. More than $B$ records have a detected name bit. Fewer than $B$ records have already provided name columns, so some new record supplies an independent bit column. This also allows a truth and a name choice in the same record.

Let $V$ be the output positions of all these basis choices, with $`|V|\le B`$. Let $U$ consist of the other positions outside $P_0$, with $`u=|U|=k-|P_0|-|V|=m-O_{a,w,d}(n)`$. Every slot in $V$ permits at least $`u-mz^{-12}\gt m/2`$ labels in $U$. For a chosen bit column its allowed subset of the $m$ low-bit strings therefore contains two strings differing in **exactly this bit**, since flipping the bit permutes the alphabet. [Supply.lean](Supply.lean) checks the pigeonhole argument. Reserve that pair. The other two slots can avoid both labels and each other, because each has more than $m/2$ choices. Records with no name column can choose their permitted triples greedily in $U$.

These choices are made after identifying $V$. One cannot assume that the former fixed pool of names has enough labels left. On $V$ take a baseline with one of each pair and arbitrary noninitial truth entries. Toggling each reserved name or truth bit is an independent legal choice. For any assignment of the fields in $U$ consistent with their format, the residual right hand side is in the column space, by subtraction from the original witness. Thus a unique combination of basis toggles satisfies the equations. This calculation only counts possible completions.

## Counting the remaining free block

For $U$ use only internal names and restrict the forbidden sets to $U$. At the scale of [the loop count](loops.md) the row and incoming-column fractions are at most $`(m/u)z^{-12}`$. Also

```math
\sum_r\delta_r\le (m/u)\lambda,\qquad
\sum_r\delta_r^2\le (m/u)^2 z^{-12}\lambda=O(1).
```

The maxima are polynomially small in $u$ at fixed $d$. Consequently the number of different loop backgrounds on $U$ is at least

```math
F_u^{2u}\,2^{-O(z^{12}+\log^2 m)}\ \ge\ F_k^{2k}\,2^{-O_{a,w,d}(n\log m)} .
```

Here $`F_j=1+2j+8(j)_2+128(j)_3`$ and $`\log_2(F_k/F_u)=O((k-u)/k)`$. This price allows both rows to be lost at every reserved coordinate.

The positions in $P_0$ form a closed witness block with only the zero loop. The $U$ block is closed with only the zero loop. The remaining records at $V$ read only $U$ and vanish at zero. Thus every mutual tail is zero, and the zero loop is present. All records are legal, match the required pins, avoid the exclusions and satisfy the predicate part by acceptance. No name $m$ was used, since this position belongs to $H$ and the witness never reads it. The first three successor functions are still zero. Every product is bad by the positive implication. The entire $U$ block can be read back, so all counted prints remain distinct even after assembly with the same core.

Write $`B_m`$ for the number of distinct promised locality-three prints. Use [the parent source estimate](../bit-variable-names/count.md#domain-and-positive-implication), in particular $`B_m\le F_m^{2m}2^{\gamma m+O(\log m)}`$. Since $`2m\log_2 F_m-2k\log_2 F_k=O(n\log m)`$, a single targeted hit in such a region would require

```math
|E|/B_m\ge 2^{-\gamma m-O_{a,w,d}(n\log m)}\gt 2^{-\gamma m-m^\epsilon}
```

eventually, since $`d\gt1/\epsilon`$. This is the required contradiction. No distributional assertion on the selected catalog alone could replace the positive implication on the full slice.
