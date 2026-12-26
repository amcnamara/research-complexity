# A limit of the one-sided answer test

In the [array](array.md), the column probes are individual threshold answers. We modify it to force many answers in **either** orientation of [the new criterion](answers.md). The countermeasure is to pool high ranks across many stars with disjoint neighborhoods. The changed vector still has a logarithmic deficit, also detected by [the repair test](repair.md).

## Pool additional ranks

Keep $`s=u^2`$, $`b=s^2`$, $`P=2b^2`$, the same two copies and the $`bu`$ variants indexed by $`(p,j)`$. Change $k$ to $`6b`$ and put $`R=P/k=b/3`$. Label the first-copy stars in both examples by triples as in [the incidence construction](array.md#incidence-and-labels). In the complete example join $`(x,y,z)`$ to $`(t,y,z)`$ for all $t$. In the sparse one join it to $`(t,y+tx,z+tx^2)`$. Take primary bundles to be the rows at fixed $`(y,z)`$, varying $x$. In the complete case these are the components.

On each side also partition the stars by fixing the first two coordinates and varying the third. Call these sets of $s$ stars transversals. **Different members of a transversal have disjoint neighborhoods.** This follows in both examples because a row has exactly one neighbor with a prescribed first coordinate, and so does a column. Associate one transversal on each side to each primary bundle by any fixed bijections.

Take the same probe lists with the extra property that the probe list of each variant on each side contains at most seven stars of the transversal associated to its bundle on that side. The union bound costs at most $`2bu\binom s8 b^{-8}=o(1)`$ by the same sampling as before. All lists and bijections are fixed.

In addition to exporting the probe ranks $`t_j`$, now export the highest $`s/4`$ ranks from **every** first-copy star, those strictly above $`3s/4`$. These ranks are disjoint from all $`t_j`$ for large sizes. Pool the extra ranks separately in each transversal on each side and sort each such pool. Its count is
```math
K_T(x)=\sum_{S\in T}(|x_S|-3s/4)_+ .
```
The primary row pool in a bundle $p$ uses the remaining wires, now numbering $`3b/4-su\gt b/2+u`$. Denote its count by $`H'_p`$. Replace (1) by the same OR with this new primary count and two more terms
```math
[K_{T_p^L}\ge b/8+j]\quad\text{and}\quad[K_{T_p^R}\ge b/8+j]. \qquad (16)
```
The sorted transversal pools each have $`b/4`$ wires and the used ranks are distinct. Keep every unused wire and every AND in the binary OR computations as before. Thus the vector is increasing with weight $`2|x|`$ on the whole cube. The listed stars cost at most $`5b+s\ell\le k`$ per required output and all other supports have size at most $k$. Positive size stays $`O(k^3)`$ since the extra sorts use at most $`4b(b/4)^2`$ binary gates and the additional comparisons use at most $`4bu`$.

## Why every orientation needs many answers

Take any one variant. Choose either side to be free and allow joint access to **any** $`O(s)`$ stars of that side. Put the other side into arbitrary disjoint groups of $`o(s)`$ stars each. Even access to the entire other side through increasing Boolean answers confined to these groups needs $`\Omega(b)`$ answers for this variant. Unused stars may be included as singletons. All estimates are uniform at the fixed constants and group size bound of (15).

Let $T$ be the transversal of (16) on the charged side. Set all labels outside its union low. Set all labels meeting the chosen free stars low as well. This removes only $`O(s)`$ labels from $T$ by disjoint neighborhoods. Zero out every member of $T$ on the probe list for this variant, losing at most $`7s`$ further labels. No probe can reach its threshold. Opposite stars see at most one label each, so the other transversal term is low. The primary bundle sees at most $s$ labels, since when the charged side is horizontal exactly one row is shared, and when vertical each bundle row sees at most one. All private bits are low. The output restricted to the remaining bits is exactly
```math
[K_T\ge b/8+j].
```

Each group of the charged side contributes a nonnegative integer to $`K_T`$, rising by zero or one per insertion. Total available contribution is at least $`b/4-O(s)`$. Indeed before setting any bits of $T$ low the maximum was $`b/4`$, and each lost bit reduces it by at most one. The maximum for each group is $`o(b)`$. Take whole groups up to a first total capacity of at least $`b/16`$, giving a variable set of capacity $`b/16+o(b)`$ and a separate reserve of capacity at least $`3b/16-o(b)`$. No answer sees both.

Along a fixed chain filling the variable set there are at least $`b/16`$ steps of increase. At any such step, with count $a$ before the step, set the reserve to contribute $`b/8+j-1-a`$. This value is attainable by a prefix filling the reserve. The target changes and some charged answer must change. It sees no reserve bit so it changes also on the chain with the reserve empty. Each increasing answer changes at most once. This is the [same chain count](uses.md#otherwise-separate-a-variable-set-and-a-reserve) with a different restriction.

Thus the maximum list length is $`\Omega(k)`$ and the sum is $`\Omega(P k^{1/4})`$ even when the free side, groups and answers are chosen separately per variant. Listing the bits gives matching orders. Neither bound of (15) can hold for any allowed $`\delta,\eta`$. This claim refers to the original two partitions. It does not exclude other partitions for that test.

## Check mass and the other obstructions

The same regularity event as in [the mass proof](array.md#actual-deficit) gives
```math
D(E)=(1/4+o(1))b\ln b=(3/4+o(1))R\ln k.
```
Here are the details of the changes.

* A regular label deletion cannot affect (16) because neither of its two stars reaches any extra rank before deletion. As before, if pivotal it breaks exactly the variant with $`H'_p=r_j`$ and all other OR terms low. The **total** number of ones sent to either type of export from the rows is $`o(b^2)`$ outside the old irregularity exception, since only irregular rows can export a one. Thus even without a per-bundle upper bound of $`b/2+o(b)`$ on the number of ones, $E$ still needs at least $`(1/2-o(1))b`$ active bundles. The count $`H'_p`$ equals the raw count unless a bundle row is irregular. The point probability and independent rank and defect bounds are unchanged. For the lower mass construction all stars are regular and both terms in (16) are low.
* The [new-partition obstruction (4)](covers.md) still holds. In its counting lemma replace $`\tau`$ by $`\gamma/(192C)`$ so $`\tau Ck=\gamma b/32`$ and use its definitions of $`\xi,A,L`$ from this $`\tau`$. The qualifying-product and weighted counts use only $`k=\Theta(b)`$. A regular pivotal deletion still breaks a unique variant and forces all probe conditions in a certificate. The final cost of prescribing the rank and the defect is unchanged. In particular (4) still loses $`\Omega(R\ln k)`$ in conditional log probability.
* For [adaptive grouping of the fixed stars](comparison.md#when-even-choosing-the-classes-after-the-word-fails) use (12) unchanged. A certificate at a regular pivotal deletion must include **every original zero on every regular row of the primary bundle**. Otherwise changing just that zero at the deleted word increases the primary count by one and restores the only broken variant. Its row remains below all exports. Thus in the large slices $`F_{pj}`$ used for (12) there are at most $`s^2/L`$ original zeros per certified slice on regular rows, plus only $`o(b^2)`$ zeros on irregular rows in total. There are at most $`b/\zeta`$ large slices. For a collection of total size $`\Omega(b^2)`$ these bounds again give a vanishing fraction of zeros. The same union and division by the event mass apply.
* The [repair test on the array](repair.md#test-on-the-array) still detects this example. Forbid all listed rows including the new horizontal transversal. The only additional way to restore the broken variant is through the vertical term of (16). With at most one addition per listed column, regular columns contribute zero to its count even after addition. Thus at least $`s/8`$ irregular columns in this transversal would be needed. Only $`o(b)`$ active bundles can have this property outside the old irregularity exception, since the vertical transversals are disjoint. For all others the disjoint repairs would still require the many irregular probe columns excluded in the repair proof.

Consequently the one-sided representation bound and the conditional repair requirement test different features. Here the high ranks are important for exact computation on all words, while at the regular words they cannot supply the required repairs.
