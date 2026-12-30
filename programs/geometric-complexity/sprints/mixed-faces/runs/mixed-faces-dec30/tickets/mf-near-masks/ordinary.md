# The ordinary mixed permutahedron at positive tolerance

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** No large coefficient in the addition is needed for the following obstruction to the [row-ordered prefix experiment](../mf-mixed-motion/prefix.md#2-one-translate-and-a-family-of-faces).

Take $`p=m\ge2`$, $`d=m^2`$, $`0\lt\eta\lt1/2`$, and the same active body $A$ as in [Adverse §2](adverse.md#2-active-body-and-prices). This time add just the permutation hull of $`(1,\ldots,d)`$ in the mixed entries. In particular there is no extra simplex. One table of nonnegative products pays the **exact** support slacks on all points of this sum on the following prices.

* Permute the rows in any way, and the columns within each row independently. Take any initial segment. Choose a constant mask across each completed row, separately for each row. On the last row choose arbitrary masks, including when that row is full. Each mask is a word over the labels.
* Use the even forms (1) with these masks, without any additional price on the margins. Give the positions any nonincreasing nonnegative weights in the chosen order. The same table can include the transposed experiment.

The width is
```math
   O\big(m^2\eta^{-2}(1+\ln(1/\eta))\ln(2m)\big).                       \qquad (15)
```
Thus at fixed positive tolerance even all these orders together cost at most counting order. The bound is subcubic already for $`\eta=m^{-1/2+\gamma}`$ at any fixed $`0\lt\gamma\lt1/2`$ for large $m$. It does not upper bound the all-price cost. Nor does it cover arbitrary masks within **every** row, interleaved orders or extra bank penalties.

For the permutahedron, nonincreasing weights include all common-optimum truncations with positive last coefficient along this full order. Indeed at a truncation ending at $i$ the weight there is positive and the later ones vanish. Every minimizing permutation puts a smaller rank at $i$ than at any later position by exchange. In any convex presentation of a common minimizer each positively weighted permutation minimizes every truncation, so no later price can reverse one of these comparisons. Conversely the permutation in order minimizes them all.

## 1. Unit prefixes

Write a nonincreasing price as a nonnegative sum of unit prefixes, using successive differences and a final zero. The shorter prefixes satisfy the same mask rule. The minima add on the permutahedron by the preceding observation. On $A$ the third additional piece with all means half and zero auxiliaries simultaneously attains $`-\eta`$ at every mask. Therefore paying the unit prefixes with common column functions suffices. This also includes the zero price.

Use $h$ positions $E$ in one unit prefix. Its last row $a$ has a nonempty set $S$ of selected columns, $`b=|S|`$. Write $`\sigma_{ij}`$ for a permutahedron vertex indexed by mixed positions. Its loss is
```math
            G=\sum_{(i,j)\in E}\sigma_{ij}-h(h+1)/2 .
```
On the additional part, its small lift and the ordinary sorting lift pay both losses. On the regular part the necessary payment at one label is
```math
              G+\eta h+\sum_{(i,j)\in E} M_{ij}(u_{ij}),                \qquad (16)
```
with $`M_{ij}(u)=V_{ij}-[u_\ell=0](x_i+y_j-1)`$ at label $\ell$. Full rows before the last cost $`2pm`$ products. Store for each label, row and bit the sum of its $m$ cell masses with that bit, masked by the column label. Those earlier masks are constant across the row.

If $`b\le2\eta h`$, pay the last row at half shift as in [Adverse §3](adverse.md#3-paying-the-support-gaps), using $`\eta h-b/2`$ as a nonnegative constant. Pay $G$ by the ordinary sorting lift. For the remaining cases the permutation will help locate the last row.

## 2. Reading a different row at cost one per error

Suppose a column can supply a row $r$, possibly different from $a$. Allow a uniform average over a fixed collection of such readings. Use a bar for that average and write $`\mu=\Pr(r\ne a)`$. The same readings must work at every $`j\in S`$. Write $`U_{ij}=V_{ij}-x_i/2`$. The regular product intervals imply
```math
             -(1-y_j)/2\le U_{ij}\le y_j/2 .
```
Indeed average the two upper bounds, and separately the two lower bounds. For $`\lambda=[u_\ell=0]`$ there is an exact nonnegative payment
```math
 M_{aj}(u)+\mu =
 \overline{M_{rj}(u)}
 +\big(\mu/2+U_{aj}-\overline{U_{rj}}\big)
 +\big(\mu/2+(1/2-\lambda)(x_a-\overline{x_r})\big).                    \qquad (17)
```

The first term reads the column-selected pair with the requested mask. Its cost will be specified for each way of supplying $r$. The second term uses $d$ column functions indexed by the **requested** $a,j$, irrespective of label. For the last term, at each requested $a$ and label there are only two column readings, since dependence on $j$ has canceled. Sum their multiplicities over $S$ on the price side. Thus all corrections take $`O(d+pm)`$ products per collection. The extra amount charged is $`b\mu`$.

## 3. The first row only

When $`b=h`$ choose $r$ to be the row containing rank one. The first term in (17) uses $`2pm`$ products for label, requested column index and bit. Let $`\rho_{aj}`$ be the rank of $`\sigma_{aj}`$ within row $a$. The remaining loss is
```math
 G-b\mu=\left(\sum_{j\in S}\rho_{aj}-b(b+1)/2\right)
        +\sum_{j\in S}(\sigma_{aj}-\rho_{aj}-[r\ne a]) .
```
The first term uses one ordinary permutation lift per row, of total size $`O(d\log m)`$. The second uses $d$ readings. Each is nonnegative since whenever $`r\ne a`$ there is at least one entry outside row $a$ with smaller rank. The full shift $`\eta h`$ remains available as a constant. This step explains why it suffices to charge just one in (17).

## 4. Later rows

It remains to pay prefixes with $`h\gt b\gt2\eta h`$. Thus $`m\lt h\lt m/(2\eta)`$. Choose the unique $`T=2^s m`$ with $`s\ge0`$ integral and $`T\le h\lt2T`$. We may spend separate tables for the $`O(1+\ln(1/\eta))`$ possible scales. At this scale put
```math
 K=\min(d,2T),\qquad z_{ij}=[\sigma_{ij}\le K],\qquad c_i=\sum_j z_{ij}.
```

**A fixed collection of partitions.** Use $`n=O(\eta^{-1}\ln(2m))`$ maps of the row set into $`q=O(1/\eta)`$ buckets such that any two distinct rows collide on at most an $`\eta/2`$ fraction of the maps. For example take $`q=\lceil8/\eta\rceil`$ and $`n=\lceil24\ln(2m)/\eta\rceil`$ independent uniform maps. At a fixed pair the collision count $Z$ has $`\mathbb E 2^Z=(1+1/q)^n`$. The probability of more than $`n\eta/2`$ collisions is at most $`\exp((1/8-(\ln2)/2)n\eta)`$, enough for a union bound. Fix a successful collection before making any payments.

For each map let the column select in each bucket a row $r$ of largest $`c_r`$ there, breaking ties consistently. A bucket with no positive count can use any default. The price requests the bucket of $a$ for each map and uses their uniform average in (17). Thus the first term needs $`2pmqn`$ column functions, indexed by map, bucket, label, column index and bit. These readings are fixed for all prices of this scale. At each $a$ with $`c_a\gt0`$ a wrong reading requires a colliding row of at least equal count. Hence even allowing $`c_a=0`$,
```math
                \mu c_a\le\sum_{i\ne a} c_i\Pr(i\text{ collides with }a)
                    \le(\eta/2)K\le\eta T .                           \qquad (18)
```
This is a deterministic average in the factorization. Every error will be paid exactly.

**Paying the excess.** Reserve the single step $`[k\gt K]`$ from the ranks $`k=1,\ldots,d`$. The remaining vector $`k-[k\gt K]`$ is nondecreasing and its first $h$ entries are unchanged since $`h\le K`$. The gap on its permutation hull therefore equals
```math
                  G-\sum_{(i,j)\in E}(1-z_{ij}).
```
Pay it with another sorting lift of size $`O(d\log d)`$, including at ties. The part of the reserved step on completed rows is nonnegative and uses at most $d$ products.

In row $a$ write $`l=\sum_{j\in S}(1-z_{aj})`$ and $`w=\sum_{j\notin S}z_{aj}`$. The identity $`b-c_a=l-w`$ gives
```math
     \eta h+l-b\mu =
       \eta(h-T)+(\eta T-\mu c_a)+(1-\mu)l+\mu w .                     \qquad (19)
```
The right side is nonnegative termwise by (18). Its first term depends only on the price. The second uses one reading per requested row. The last two use at most $`2d`$ readings indexed by $a,j$, selected according to membership in $S$. For example the column value for the last term is $`\mu z_{aj}`$ with $\mu$ computed from that requested $a$ and the fixed scale. This pays the remaining amount after charging (17), even if no entry of row $a$ occurs among the first $K$ ranks.

Adding the costs gives (15). The transposed test uses a second copy. For each column use fixed preimages in the permutation lifts with the indicated ranks. Extend to all points by one convex presentation per distinct sum, fixed before the prices as in [Adverse §3](adverse.md#3-paying-the-support-gaps). Neither the permutation rank nor the active label need be uniquely identifiable from the output. As there, a basis of the row equations can append the table to any actual lift.

## 5. Comparisons and verification

The collision estimate is a simple instance of the code construction in Nelson, Nguyễn and Woodruff, [v1, 25 June 2012, p. 6, “Incoherent matrices from codes”](https://arxiv.org/pdf/1206.5725v1#page=6) ([conference](https://doi.org/10.1007/978-3-642-32512-0_53)). A related averaging argument for a fixed coordinate occurs in Cormode and Muthukrishnan, [Theorem 1](https://moodle2.units.it/pluginfile.php/717089/mod_resource/content/0/4.Count_min_sketchl.pdf#page=7) ([journal](https://doi.org/10.1016/j.jalgor.2003.12.001)). Those results concern estimates. Here (18) controls a wrong **row choice**, and (17) and (19) give exact payments for every price and every permutation. The [sorting argument](adverse.md#1-conditioning-on-the-mixed-addition) applies to the repeated rank as well.

[Ordinary.lean](Ordinary.lean) checks centering, the transfer identity and inequalities, the weighted collision bound after summing individual errors, and the nonnegative remainder. All four declarations passed with only `propext`, `Classical.choice` and `Quot.sound`. [ordinary.py](ordinary.py) uses exact integer arithmetic at $`\eta=1/8`$. It enumerates the two-by-two permutations, supports and mask choices at the active label on the last row, then samples twelve-by-twelve examples with fixed seed, including compatible, reversed and shuffled permutations. For these small sizes one constant partition and 15 injections give pair collision $`1/16`$. Across 8,064 cases there were 1,152 first-row transfers, 5,760 short payments, 877 later transfers with positive count and 275 with zero count. There were 562 mistaken retrievals among the positive-count cases, 576 cases with a nontrivial reserved rank step, and 2,312 cases with $`G=0`$. The sampling checks the arithmetic on regular columns. The map existence proof, lift sizes, extension to every sum and all weighted rows are hand arguments. Independent review and priority remain open.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-near-masks
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Ordinary.lean")
python3 -B "$d/ordinary.py"
node graph/github_math.cjs "$d/ordinary.md"
node --test graph/test_markdown_math.cjs
```
