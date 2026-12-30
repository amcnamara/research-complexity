# All partitions of the original price coordinates

Let $`t+p+q=n`$ be balanced with $`p,q\ge2`$. A partition is an assignment of the actual bit labels to the three roles. Within-role orders will be fixed by the partition, independently of any order point, center weight or gradient. Use all $`m=n!/(t!p!q!)`$ partitions, or any subfamily. No extra price coordinates or tidied versions of the winning vertices are used.

**Claim.** Let $`g`$ be the minimum signed scalar cost for the whole attached target. There is an all-real representation of cost at most $`2g+O(D)`$ with a single physical subgraph $`B`$ of size $`h=\Omega(D\log D)`$ that is minimum on each of the open price regions below. On all the original centers and their ambient neighborhoods in the regions, the entire graph reduces to $`B`$ by known substitutions and relabelling the raw input. This includes every independent mixed weight increment. The result is about equivalent representations with unknown minimum costs. It gives neither a small representation of the target nor a method to find a minimizer.

There are two choices of regions.

1. **Near equal weights, including equality.** For $`p\ne q`$ all partitions identify with the same ordered roles. One can take $`q=p+1`$. For $`p=q`$ there are at most two orientations after identification. At least half of any requested list has the same orientation.
2. **Distinguished right column.** For $`p=q`$ one slightly more general choice of open weight box identifies all the ordered roles. The cost is the same order. We specify the changed weights explicitly below.

## Ambient regions with a common interior margin

Regard a raw ambient price $`w`$ as a symmetric $`n`$ by $`n`$ display with singles $`w_i`$ on the diagonal and one coordinate $`w_{ij}`$ for each unordered pair. Let $`s=[\sum_i w_i/t]_+`$ and $`\sigma=1/(8pq)`$. Take a canonical assignment of the roles. For $`0\lt r\lt 1/8`$ let $`K_r`$ be the open cone with $`s\gt0`$ and the following requirements.

* Every coordinate has magnitude below $`(2+r)s`$. Each selector single differs from $`s`$ by less than $`rs`$. Each payload single has magnitude below $`rs`$.
* For the near-equal variant, mark all left-right pairs. Require $`w_{ij}/\sigma\gt (1-r)s`$ on marks, $`w_{ij}/\sigma\lt rs`$ on all other pairs.
* For the distinguished-column variant mark just the $`p`$ pairs from all left labels to one named right label. Require $`w_{ij}/\sigma\gt (3-r)s`$ on marks and $`w_{ij}/\sigma\lt(1+r)s`$ elsewhere.

The two marking rules define separate families. In each use $`r_- \lt r_+`$ chosen with equal minimum as in [the locality lemma (6)](regions.md). One may choose them both in $`(1/16,1/8)`$. Put $`r_0=(r_-+r_+)/2`$.

To check the interleavings, use the original price

```math
 P\big(1-(\textstyle\sum_i y_i-1)^2\big)
       +x^\top X z-y^\top B_0 x-y^\top C_0 z,                             \qquad (11)
```

where $`y,x,z`$ are selector, left and right bits. Here $`B_0,C_0`$ are the arrays of [the order test (1)](congestion.md), not circuit labels. Choose $`P=8pq`$ and let each $`X_{lj}`$ vary independently within $`1/32`$ of one, except that entries of the distinguished column in variant 2 vary within $`1/32`$ of three. Then $`s=P`$. The pairs of selectors cost $`-2P`$, the selector-payload terms are nonpositive with magnitude below $`P`$, and positive left-right entries give exactly the stated marks. These prices lie in the smaller open cone. They also have $`\sum_{lj}X_{lj}\lt P`$.

At selector count other than one the score is below $`P`$. With one selector the deficit is a sum of positive edge weights, one for each edge whose later endpoint alone is selected. Hence a winner is exactly one selector and any payload ideal of its oriented bipartite graph. This describes all extra ties as well as the prefixes. Every displayed point is a true binary word with all pair products attached. An arbitrarily small perturbation of singles towards that word selects it uniquely. Conversely an incident open gradient is necessarily such a word's displayed vector. These arguments use support of the whole hull. For fixed words the all-order difference (1) follows by direct substitution, and still holds after relabelling the same two indices of each price. Changing just $`X_{22}`$ is allowed in both boxes. When the position of the second left label moves across the second right threshold at one selector, the corresponding paired reading on this increment has magnitude one. No additive reconstruction is used.

## Detecting the roles with strict comparisons

Here and below all capacities, control tests and coordinate moves count in the graph. At scale $`s\gt0`$ use a saturated bit on an interval $`[a,b]`$ of fixed real constants, with input $`v`$. Its value is

```math
          \min\{s,[(v-as)/(b-a)]_+\}.                                    \qquad (12)
```

Also include in a nonnegative sum of violations the quantity $`\min\{[v-ls]_+,[hs-v]_+\}`$ for a wider interval with $`l\lt a\lt b\lt h`$. If the quantity is less than $`\epsilon s`$ and $`\epsilon\lt\min(a-l,h-b)`$ then the bit is saturated with both comparisons strict. On the two regions $`v\lt ls`$ and $`v\gt hs`$ the violation vanishes and all its comparisons too are strict. Use the following constants.

| Reading $`v`$ | $`l`$ | $`a`$ | $`b`$ | $`h`$ |
|---|---|---|---|---|
| All singles in either variant, all $`w_{ij}/\sigma`$ in variant 1 | $`1/4`$ | $`3/8`$ | $`5/8`$ | $`3/4`$ |
| $`w_{ij}/\sigma`$ in variant 2 | $`5/4`$ | $`3/2`$ | $`5/2`$ | $`11/4`$ |

The single bits select the selectors. Count incident marked pairs at each payload label by summing the pair bits, in units of $`s`$. In variant 1 with $`p\ne q`$ the degrees on the left and right are $`q`$ and $`p`$ respectively. For definiteness call a payload left when its degree equals $`q`$ and right otherwise. In variant 2 at $`p=q`$ the left degree is one, the named right degree is $`p`$ and the other rights have degree zero. Use these first two tests and classify the rest as other rights. In variant 1 at $`p=q`$ use the side of the least numbered payload as the first side. This is the anchor itself and the payload labels not marked adjacent to it. The other side is the second. The anchor is found by prefix tests on the selector flags. The two sides might have to be interpreted in the opposite order from the requested labels. Fix the canonical cone with the least payload on its first side. On valid regions the two marking rules separate the cases asserted in the claim.

These Boolean operations on saturated inputs cost $`O(n^2)`$ strict maxima by [equation (8)](exchange.md). Include violations $`[\pm(c-c_0s)-s/2]_+`$ for both signs at each required color count $`c`$ with target count $`c_0`$ in units of $`s`$. Use the target colors and sizes of the canonical region. In addition, for every original price coordinate $`v`$ include both $`[\pm v-(5/2)s]_+`$. Whenever the total violations are below $`\epsilon s`$ for $`\epsilon\lt1/8`$, the colors have the prescribed counts and all price magnitudes are below $`3s`$. On valid smaller regions these extra violations vanish strictly. It is unnecessary to assume the detected pair pattern is valid on arbitrary inputs.

## Validation before using the common restriction

Apply [the role exchange](exchange.md) to the color flags, producing a transformed array $`U`$. This graph is always defined. Under the preceding small-violation conditions it is an actual simultaneous permutation of both indices. The permutation is determined by the colors alone. Include a final sum of violations by testing **all** defining inequalities of $`K_{r_0}`$ on $`U`$ with scale $`s`$. For each strict upper bound $`v\lt a`$ use $`[v-a]_+`$ and for each strict lower bound use $`[a-v]_+`$. Separate the two signs of an absolute bound before testing. Check pairs in the units $`w_{ij}/\sigma`$ specified above. Call the sum of all violations, including the earlier ones, $`Z`$. Use

```math
        0\lt\epsilon\lt\min\{1/8,r_+-r_0\},\qquad T=[s-Z/\epsilon]_+.     \qquad (13)
```

All violations are nonnegative also on invalid data. Thus $`T\gt0`$ requires $`s\gt0`$, strictly saturated flags, valid counts, bounded inputs and hence an actual permutation preserving $`s`$. The final violations give $`U\in K_{r_+}`$. The symmetry required by (6) follows by permuting the bits of every binary word, including all pair coordinates.

For each partition fix the permutation determined by its **valid** colors in the exchange, and write $`P_s`$ here for its inverse as a coordinate map, with the subscript denoting the split. On $`P_s K_{r_-}`$ all color tests return exactly those same flags and the exchange applies the intended inverse permutation. All comparisons are strict, all violations are zero, and $`T=s`$. The inner test for $`K_{r_0}`$ is strict by the gap between the radii. Thus (6) applies with $`M=4`$, preprocessing cost $`b=O(n^2)=O(D)`$ and fixed choices throughout each smaller open cone. One may take the named right label arbitrarily in each right class in variant 2. No data from a realized order are used to choose the within-role permutation. In variant 1 with $`p=q`$ the same open cone can describe either orientation because the marked bipartite graph is unchanged by exchange of its sides.

Finally $`h=\Omega(aL)`$ already on the canonical inner region. At the grid centers there are $`(q+1)^a`$ distinct winning faces. For a changed threshold the prefix including the earlier endpoint but omitting the later one is allowed on one side and forbidden on the other. A ternary comparison record fixes the whole directional derivative by retaining ties and substituting strict gates. Therefore it fixes the whole winning face, since $`B`$ is exact on an ambient neighborhood. Thus $`3^h\ge(q+1)^a`$. In particular $`g\ge h`$ and the total cost (7) is at most $`(2+o(1))g`$, without assuming a counting-size realization. The same local lower bound survives arbitrary redesign on each of these individual regions.

[The exact price check](prices.py) applies the role flags and two-index routing on 560 partitions at $`(t,p,q)=(3,2,3)`$, on all 90 equal-size partitions at $`(2,2,2)`$ and on 180 choices including the named column there. The near-equal square case splits into two groups of 45. In all 3,320 tests the full returned price array is the prescribed one. The second diagonal increment gives the expected zero at the uncrossed order and a difference of $`-1`$ at the crossed order in all 830 cases. Prices are scaled by 256. This checks exact array transport and the specified paired reading, without any support solver.
