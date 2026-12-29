# High powers, simultaneous settings and deletion

We use the previous [interval polynomials](../bit-long-refinements/intervals.md), [printed list](../bit-long-refinements/list.md) and [controls](../bit-long-refinements/width.md) at `7ed41e7ad2a186c4881d25972f2838e57361580c`. Here $`K=\lceil\log_2 n\rceil`$ and $S$ counts first-link switches. The following tests are separate from the [general lower bound](rank.md).

## High powers in the top band

In the previous construction take batches of $`b=2^\ell`$ ports through at most $`\ell`$ successive directions, with $`4\le b\le M`$. Left-child parity readings select one odd batch. Each printed term includes the full path for its batch. A frozen positive setting with $s$ possible magnitudes $`d_i`$ in the top band $`[b/2,b)`$ gives the response

```math
H(D)=1-\prod_{i=1}^s(1-D/d_i)
```

at the selected signed change $D$. This formula for **all** odd $D$ follows from distributivity in the particular printed list, before enforcing the correct setting. We may collect identical cubes and discard conflicting literals without changing this equality.

Fix any switch batch $B$ in copies 2 through 511. There is a lifted assignment with only $B$ of odd change and $`D_B=1-b`$.

* At the first row send all input pairs of equal bits to two zeros. The single unequal pair can send its one to either output. Using the first complete sweep, choose its position one bit at a time so that the one enters $B$. Carry that single one straight in intervening rows. Every switch used so far has even change.
* At the end of the slab containing $B$ put **all** positions in the full $M$-word to one. Interior values can be arbitrary. The other batches of that slab have change $`-b`$, and the designated batch has change $`1-b`$. Send every pair to zero at the next row. Keep all subsequent sites and targets zero. Choose any lifts.

At this assignment freeze the register to the positive setting above. The absolute sum of the terms on the path to $B$ must be at least

```math
|H(1-b)|=\prod_i(1+(b-1)/d_i)-1\ge 2^s-1 .
\qquad (19)
```

Here we take absolute values **after** all products and cancellations. Each conjunction is bounded by one. Different paths have incompatible literals, so their sets of printed terms are disjoint even after collection. There are $`\Theta(S/(b\log_2 b))`$ such interior batches. Each has at least $`b/4`$ positive top-band odd magnitudes to cover, and therefore some setting with $`s\ge b/(4K)`$. The root sets can vary with the batch. Thus linear mass for this path and polynomial rule implies

```math
2^{b/(4K)}-1=O(b\log_2 b),\qquad b=O(K\log_2 K).
```

Taking logarithms gives $`b/\log_2 b=O(K)`$. This ratio increases for $`b\ge4`$, giving the second assertion by comparison with a sufficiently large constant times $`K\log_2 K`$. Extra powers in the largest band cannot increase the batch order under this rule. An arbitrary exact substituted identity may change the values at wrong settings or omit path guards. Equation (19) has no force on such a redesign.

## Cost at the matching order

For clarity, the upper bound in the comparison uses one specific list. With $`k=\lfloor\log_2 K\rfloor`$, take $`\ell=k+\lfloor\log_2 k\rfloor-5`$ for $`k\ge32`$, $`b=2^\ell`$, and $`J=\lceil\log_2\ell\rceil`$. In band $`[b/2^j,2b/2^j)`$ use intervals of $`s_j`$ odd numbers, with $`s_j`$ the largest power of two at most $`\ell/(2(j+3))`$. Use singleton intervals in the remaining core. There are at most $`21b/\ell\le 2^k\le K`$ intervals including both signs. The register exposes only a sign, a band prefix and the remaining free index bits in that one word.

At fixed sign $`\sigma`$ and band, the coefficient of degree $a$ in $`H(\sigma D)`$ uses $`(-1)^{a+1}\sigma^a`$ times the elementary symmetric sum of the reciprocals. The [nonnegative expansion (6)](../bit-long-refinements/intervals.md#share-each-coefficient-over-all-intervals-in-the-band) gives masks on the index bits, of total coefficient equal to that sum at index zero. Print one factor of $D$ using complete lifted failure patterns with their signed local changes. Print the remaining $`a-1`$ factors by ordered tuples of signed boundary indicators, each using at most two ordinary bits. Each remaining factor costs at most $`4b`$. This gives the polynomial pointwise and one on the consistent output. If $`d_i(0)`$ are the roots at index zero, the entire charge per sign and unit absolute source change in a band is bounded by

```math
\frac{\prod_i(1+4b/d_i(0))-1}{4b}.
```

This is one for the core and at most $`1/(4\sqrt b)`$ per other band by [the band bound (8)](../bit-long-refinements/intervals.md#the-mass-calculation). Its sum is at most two. Both signs and every source together cost at most $`4(512S+16M)\le2112S`$ even before collection.

There are $`G=\Theta(S/(b\ell))`$ batches including aligned comparisons. The left-child readings have rank $`G-1`$. Each batch uses binary XORs on lifted sites, balanced additions of counts, comparison and subtraction. There are $`O(b)`$ binary gates per batch since at height $h$ there are $`b/2^h`$ additions costing $`O(h)`$ each. Parity and count selection take $`O(\ell)`$ gates per tree node. Only the root requires the $`O((J+1)\ell)`$ final coding gates. Thus the [definitions (16)](../bit-long-refinements/list.md#physical-definitions) use $`O(S/\log_2 K)`$ gates and twice as many input incidences, at depth $`O(\log n)`$. Internal counts are unavailable to the list.

With $`s_*=\max_j s_j`$ the [tuple count (15)](../bit-long-refinements/list.md#pay-for-the-entire-list) is bounded by $`(256S+16M)K s_* (4b)^{s_*-1}`$. Each term uses at most $`8+2(s_*-1)`$ ordinary bits and $`\lceil\log_2 G\rceil+k`$ controls. The rationals use $`O(b\log_2 b)`$ bits since the common denominator divides $`b!`$. Indexed gate descriptions, terms and literal occurrences together require $`S\,2^{O((\log_2 K)^2)}=S^{1+o(1)}`$ bits. These counts are for the actual definition circuit and the fixed substituted list. The product (13) used in the lower bound is an analysis of the identity, with coefficient costs charged in (16)–(18). It is never an extra free definition.

## Sparse term on a full reading

Use the preceding **matching-rank** list with frozen sums $`F_a`$ and $`p=K^3`$. Follow [the earlier guard calculation (19)](../bit-long-refinements/width.md#a-sparse-long-refinement-can-be-indispensable-on-a-whole-fiber). At a first-row switch with both inputs fixed to one, fix both output lifts to $`(0,0)`$ each. Add alternating prescribed original bits at $p$ other distinct sites. This conjunction $Q$ has probability $`2^{-p-4}`$ on the unrestricted original cube. Expose those $`p+4`$ bits as additional affine projections and let $I$ be their test for the same pattern. Retain the list, add one opposite-coefficient copy with the extra guard $I$, and add the single original term $Q$ of weight one. The frozen sums become

```math
F'_a=(1-I)F_a+Q,\qquad I=Q .
```

The register is unchanged, the mass is at most $`2A+1`$ and the rank grows by at most $`p+4=o(S/(K(\log_2 K)^2))`$. Projection gates if needed cost $`O(p)`$. The extra $`p+4`$ affine literals per copied term preserve the $`S^{1+o(1)}`$ bit bound. On any attainable reading with $`I=1`$, the product of **all** residuals is zero everywhere, and becomes one everywhere after deleting $Q$. Flipping a prescribed bit makes both guards false and restores the full old product. Thus a uniform probability cutoff on the ordinary cube can fail even at the matching rank. In (16)–(17) this term is kept, and its sites remain in the union even if many factors repeat it.
