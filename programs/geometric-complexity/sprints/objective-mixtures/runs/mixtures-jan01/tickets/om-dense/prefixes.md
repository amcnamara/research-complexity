# A large hidden rank must be spent and retained at the same mixture

DENSE · [faces](../../../../../../OBLIGATIONS.md) · [direct mixture model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1` · Author proof. Only the input on missing dimensions has an independent rank review.

Fix polynomial joint width $b$ on the **whole** mixture simplex, all words and all negative vertices of one added body. Take any nonnegative representation of width $a$ for the negative deficits. Use $M$ for the span of its column changes and $`H\subseteq M`$ for changes invisible to **every** pure reading. For a negative certificate let $I$ be its positive support. Write $F$ for all the winning negative columns at its mixture and $`M_F`$ for the span of their changes.

**Result.** At $`a=O(D\log D)`$ there is one mixture such that **every** certificate there satisfies

```math
 \dim(H|_I)=\Omega(D\log D),\qquad
 \dim(H\cap M_F)=\Omega(D\log D).
 \qquad (1)
```

Here $`H|_I`$ denotes projection onto those factor coordinates. The second space vanishes on $I$. Its dimension and the first rank can be added inside $`\dim H`$. For polynomial $a$ both bounds become $`\Omega(D)`$. Recall $`D=n(n+1)/2`$. A common mixture works for any two specified representations, including the negative lift and the joint dictionary restricted to the zero word, with the appropriate bound on each. Each representation is fixed before the mixture. None of the constants is a claimed increase over counting order.

In particular a cheap projection with many hidden dimensions cannot just use them all at the first contact. The same winning list must still carry many independent, completely invisible changes. This condition is stronger than high ambient width, and concerns even minimal spaces of observed column changes. It permits large ranks on both parts of the same kernel. Arbitrary projections remain open.

## Finite count

The notation and input are those of [the facet test](signs.md#inputs-and-the-finite-statement) at `d160d8b453947997bafb1506471804a7badf7895`. Use $`r=\lfloor n/12\rfloor`$ on the size-$r$ layer of $3r$ labels, or the whole subset cube on $r$ labels. In the latter model the same nonnegative joint rows must still work throughout the simplex on those subsets. It suffices to have the target words with losses $`\alpha g(|A\cap V|)`$, $`g(j)=(j-1)(j-2)/2`$, $`\alpha\gt0`$ fixed. The finite list of negative offsets has minimum zero, with quadratic differences at pure masks and affine differences on mixtures. Keep all ties and losses.

Write $`T_\lambda(z)=d_\lambda^\top j(z)`$ for the negative table. Changes in the columns $j$ map by $P$ to changes in the pure negative losses. This is well defined by pairing with the pure rows. Every valid nonnegative certificate at a mixture pairs on $M$ as evaluation of $P$ at that mixture. Take $`H=\ker P`$. This covers arbitrary signed changes of the multipliers that still give nonnegative rows with the required entries. It covers a lift by fixing a preimage of each negative vertex and taking inequality slacks and supporting multipliers, even with unbounded fibers. One may enlarge $M$ if the same pairing identity holds on it for all the certificates considered.

Set

```math
 \begin{aligned}
 E &= 1+\left\lceil 2^{146}\log_2^8(2b)(\log_2\log_2(4b))^2\right\rceil,\\[0pt]
 m &=\lfloor r/4\rfloor,\quad 2\le k\le m,\quad p=m(k-1),\quad d=p-E,\\[0pt]
 N(a,h)&=\sum_{i=0}^{\min(a,h)}\binom ai,\qquad
 L=\min(m,(2k+1)E),\qquad
 V_k(m,L)=\sum_{j=0}^L \binom mj(k-1)^j .
 \end{aligned}
```

Here $k$ denotes the number of buckets, **not** the number of physical labels. Assume $`m\ge3`$ and $`p\ge E`$. We specify $`k^{m^2}`$ arrays of $p$ masks. The number of arrays where a generic strictly positive average admits even one certificate with $`\dim(H|_I)\le h`$ is at most

```math
              N(a,h)\binom ad\,V_k(m,L)^m.
              \qquad (2)
```

The exceptional sets excluded by genericity depend only on the fixed finite representations and the array. They are finite unions of proper affine subspaces of its simplex. For the claim about any two representations avoid both such lists.

The rank input is [DESCENT](../om-descent/descent.md) at `ab5e9809d14d79fbc5b38b1864cd241adcded81f`, [checked for rank](../om-check-rank/review.md) at `5484d957c6d4140c94ab82b02f382b3b2cc972ec`. We use precisely (3) of [the facet test](signs.md#inputs-and-the-finite-statement). For words forming a cube with a pin, a complementary pair and free positions, the quadratic readings vanishing on all tight masks form a space $W$. A mask is tight if every such word gives one or two hits. At a generic average of **all** tight masks the negative winning differences fill $W$ up to codimension $E$. We also allow repeated ones and copies of a literal sharing its opposite. As in [the two-basis argument](../../reports/2027-01-01-pivots.md#how-much-of-a-tied-cube-survives), each one has the pin row and two positions sharing an opposite have equal rows in the quadratic coefficient identities. Thus padded evaluations on the independent bits still identify $W$ with the full quadratic space. Filler exchanges on the layer and the constant-zero identity on the subset cube are unchanged. This argument needs no quantitative lower bound on the common movement toward the padded price tests.

## Arrays and the two recorded sets

Use $m$ items $`X_j`$, $m$ selectors $`A_i`$, $`k-1`$ gap labels $`Y_l`$, a pin and a spare complementary pair. This uses $`2m+k+2\le r`$ positions, leaving at least $`r+2`$ zero fillers on the layer. Let $`x_j,a_i,y_l`$ denote the corresponding mask membership bits. An array consists of **arbitrary** maps $`\pi_i:[m]\to[k]`$. For each pair $`(j,l)`$ use the mask

```math
 B_{jl}=\{X_j,Y_l\}\ \cup\ \{A_i:\pi_i(j)\gt l\}.
```

Pad in the layer by the first available fillers. All masks are distinct. At a generic positive average keep its entire negative winning list $F$. Define the space of cross terms by the injection

```math
 R(Z,C)=\sum_{j,l}Z_{jl}x_j y_l+\sum_{j,i} C_{ji} x_j a_i .
```

Indeed testing one item with one gap or selector and padding as needed gives the individual coefficients. Fix a linear map $B$ of the coefficient space into $M$ with $`PB=R`$ on $`R^{-1}(PM)`$ and zero on a complement. **This map is fixed before any array.** The rank of $`PB-R`$ is at most $E$. Use a separate probe with all items, gaps and selectors free, the prescribed pin and spare pair. Mixed four-word differences put every indicated product in its $W$. Apply the rank input there.

Consider any certificate support $I$ for this average. The coordinate functionals on $M$ from $I$ span the evaluations of $P$ on **all** $p$ defining masks. Otherwise an average with evaluation in this span lies in a proper affine subspace. Exclude all such subspaces in advance, as there are only finitely many supports. Every coordinate in $I$ vanishes on the winning columns by nonnegativity.

Record a set $`J\subseteq I`$ giving a basis of these coordinate restrictions to $H$. From each coordinate in $I$ subtract the unique combination of $J$ agreeing with it on $H$. Each resulting functional kills $H$ and $`M_F`$, and is determined by $J$ and its own index. The span of the corrected rows still contains all the mask evaluations on $M$. Any combination giving such an evaluation originally annihilates $H$, so its total subtracted combination of independent restrictions is zero.

Compose those corrected rows with $B$. On the gap part $`(Z,0)`$ the evaluations of $R$ at the defining masks are exactly the $p$ coordinates of $Z$. For $PB$ their rank is therefore at least $`p-E=d`$. Record a second set of $d$ indices whose corrected rows after composition are independent on the gap part. Stack the recorded rows in increasing order to obtain the map

```math
                (Z,C)\longmapsto U Z+V C\in\mathbb R^d,\qquad
                \dim\ker U=E .
```

Matrices here are viewed as vectors of entries. Both maps are determined by the two recorded sets alone. This is the [two-basis method](../../reports/2027-01-01-pivots.md) at `0602f85fa20d052e5924c2fafa15d25c39c21949`. Its use with many simultaneous gap coordinates is central to (2).

## Why each selector is determined up to a small Hamming ball

Fix selector $i$ and bucket $s$. In the target words let the bit of $`A_i`$ vary freely, write it as $z$, and turn off the other selectors. Put the gap bits equal to $`1-z`$ for $`l\lt s`$ and one otherwise. An item in a bucket earlier than $s$ is one, an item in a later bucket is zero, and all items in bucket $s$ are independently free. Keep the pin and spare complementary pair away from the defining masks.

All defining masks are tight. Write $`b_j=\pi_i(j)`$. The sum of the selector and gap hits at $`B_{jl}`$ is

```math
 1+z(\mathbf1_{l\lt b_j}-\mathbf1_{l\lt s}).
```

It is exactly one on the tested bucket. It can drop to zero only at an earlier item, which is one, and rise to two only at a later item, which is zero. Thus a generic average of all tight masks can be taken sufficiently close to the original average that all its winners belong to $F$. At each such refinement keep the whole new winning list and the same small step toward all padded prices. The strict gaps exclude previous losers over the convex hull. Different refinements can have disjoint winning lists.

For an item in bucket $s$, vary its bit and $z$. The four-word difference in the target loss, divided by the incoming positive scale, is

```math
                       x_j\left(a_i-\sum_{l\lt s} y_l\right).
                       \qquad (3)
```

Write $`e_{ji}`$ for a selector coordinate in $C$, and $`q_{js}`$ for the gap vector in $Z$ supported on row $j$ with ones exactly at $`l\lt s`$. Formula (3) is $`R(-q_{js},e_{ji})`$. Its span over the items of the bucket lies in the probe space $W$. Up to codimension $E$ the span therefore belongs to $`PM_F`$. Whenever a combination has reading in $`PM_F`$, its image under $B$ agrees with a member of $`M_F`$ modulo $H$. Thus the corrected rows annihilate it. The vectors

```math
                         V e_{ji}-U q_{js}
```

have rank at most $E$ in this bucket. Over all items of this selector they have rank at most $kE$ with $`s=\pi_i(j)`$.

Suppose $`\pi,\rho`$ have the same two records. At each selector subtraction gives

```math
 \dim\mathop{\mathrm{span}}\nolimits_j
     U(q_{j,\pi_i(j)}-q_{j,\rho_i(j)})\le 2kE .
```

Before applying $U$ these differences are independent on the moved items. Each has a nonzero coefficient at its earlier bucket's gap, and distinct items have disjoint supports. Applying $U$ loses at most $E$ dimensions in total. Hence the maps differ on at most $`(2k+1)E`$ items per selector. Relative to any one array with the two records there are at most $`V_k(m,L)^m`$ possibilities. Counting choices of $J$ and of the $d$ rows proves (2). In particular the argument never charges a hidden direction again just because several buckets use it.

## Reading off the bounds

Use binary logs. For polynomial $b$ and $`k=\lfloor m/(\log_2 m)^{12}\rfloor`$ at sufficiently large $m$, one has $`L=o(m)`$. The estimate $`V_k(m,L)\le 2^m k^L`$ gives $`m\log V_k(m,L)=o(m^2\log m)`$. At any polynomial $a$, $`\log\binom ad\le p\log(a+1)=o(m^2\log m)`$. The number of arrays has logarithm $`(1-o(1))m^2\log m`$.

For $`a=O(D\log D)`$ and $`h=o(m^2\log m)`$, $`\log N(a,h)=o(m^2\log m)`$. Use $`N(a,h)\le(\exp(1)a/h)^h`$ for $`1\le h\le a`$, from the binomial expansion with weight $`h/a`$, and $`N(a,h)\le2^a`$ otherwise. In fact a sufficiently small fixed multiple of $`m^2\log m`$ gives a bound below half the array logarithm, with the multiple chosen for the stated budget. For general polynomial $a$ the same is true at a sufficiently small fixed multiple of $`m^2`$ by $`N(a,h)\le(a+1)^h`$. By (2) all but a vanishing fraction of arrays force the asserted first rank on **every** generic support. Intersect the good families for two representations and choose the same generic mixture for both.

For the second rank keep that same mixture and list $F$. Use a further cube with **all items free**, every gap one, every selector zero, and the external pin and complementary pair. Every defining mask now hits one gap and possibly its item. Refine generically as above, obtaining a winning list $`F'\subseteq F`$. Its reading differences lie in the new $W$. Move the common small fraction toward all padded subsets of the $`m+1`$ independent bits and divide the losses by the fraction. This gives the whole subset table on $`m+1`$ labels, with the same width bounds and every member of $F'$ retained. The negative columns restrict unchanged and the negative rows are divided by the fraction. On $`M_{F'}`$ the original average for **this refinement** vanishes in the pairing, so the new reading map is $P$ followed by padded evaluation. That evaluation is injective on $W$. Consequently its kernel on the observed changes is

```math
 H\cap M_{F'}\ \subseteq\ H\cap M_F
 \ \subseteq\ \{v\in H:v|_I=0\}.
```

Apply the **first** rank bound to this entire smaller table. The size parameter $`m+1`$ is still linear in $n$. The second exposure therefore needs the asserted order of hidden rank inside this smaller kernel. This proves the second half of (1) without applying the full conclusion recursively. The two ranks add by rank-nullity for restriction to $I$. The same argument applies even if the first array was exceptional for the active rank.

### Two buckets

With $`k=2`$, $`p=m`$, the Hamming radius is at most $`5E`$. For $`E=o(m)`$, $`\log V_2(m,L)=o(m)`$ by the same binomial estimate. If each generic price used here admits a certificate of active rank $`O(n)`$, (2) implies $`a\ge 2^{\Omega(n)}`$. This includes the intrinsic facets of the negative reading image and its large exposed reading faces, using their own facet slacks as [before](signs.md#facets-residual-faces-and-supports-in-a-lift). [DESCENT's earlier binary proof](../om-descent/binary.md) at `3146f021e9bf2c1244c48dad8dbe1745f98e5361` already obtains this exponential conclusion with a different pair of tests and a larger array. Here a varying selector and its earlier gap complements handle every bucket count in one identity.

## Scope and attribution

The inputs concern one joint dictionary on the exact simplex with the common zero winner. All new prices are probability mixtures on that layout. The [model and transfer checks](directions.md#scope-and-earlier-results) apply. No stronger floor is carried into $B$ from the full pair. The result rules out any representation at the counting budget having only $`O(D)`$ hidden dimensions, even if those dimensions have maximal branchwidth on a dense subspace. It also rules out a presentation at that budget with a larger kernel if each of the selected mixtures has a certificate exhausting all but $`o(D\log D)`$ of the hidden dimensions. The simultaneous statement uses the **same** support and winning list for both charges in one representation. There is no addition of charges from distinct mixtures or different representations.

* [GLUE](../om-glue/blocks.md) at `0a8d48db7c1d276ec9bdf208c3f3ddba938a7626` already uses many ordered gaps for incomparable lists and proves a counting-order bound on the full negative rank. Its comparison selects moved items and fixed selector values. Here arbitrary bucket maps, a variable selector and repeated opposite literals give the linear identity (3). Two row sets determine every selector up to a small Hamming ball. The charge is on the **rank of active restrictions to the kernel**, with a matching order of residual hidden dimension, even inside the changes of the winning columns.
* The [earlier open-wall result](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-micro/ranks.md) at `8197af90b81df16a067eb2e93fff9263e02e1c46` obtains the same orders for active ranks in a full-pair model using a different price family and a different projection. The argument here uses neither those prices nor access to such a pair. In the present model the [supervisor's two bases](../../reports/2027-01-01-pivots.md) and [DESCENT's binary estimate](../om-descent/binary.md) give active ranks of order at least $`D/\log\log D`$ at the counting budget and $`D/\log D`$ at polynomial cost. Their binary conclusions coexist with the earlier [width charge](directions.md), which is a different constraint.
* [SWITCH's reuse example](../om-switch/reuse.md) at `987d43762eb28359fdad51cf3209ddc94332a830` reuses the very same smaller factor across many disjoint faces on copied words. [GLUE's guard example](../om-glue/guards.md) at `030a34dff8e0aeddd695a820316593ee68c6f1b9` pays many optimizer changes on a different restricted mixture family. Those examples warn against summing (1) across arrays. A general projection could still reuse many of the same rows. The missing implication is a cost for that reuse beyond the accounting at one face, or a joint payment on every word and every negative vertex demonstrating such reuse.
* The [reviewed rank input](../om-check-rank/review.md) uses [Braun and Pokutta, revision 5, Theorem 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=14). The [academic snapshot and edition gaps](signs.md#scope-comparisons-and-checks) persist. The additional internal semantic comparison for active support and hidden directions returned the open-wall argument above. No independent verdict on (1) or priority claim follows.

## Checks

Run `python3 -B prefixes.py` here. [The exact checks](prefixes.py) use one selector at a time, including empty and singleton buckets. They cover 81,612 ties, 1,564 prefix differences on 22,720 entries, 10,721 pairs of maps and 64,326 gap projections, including dense bases with missing columns. They also check 175 signed corrections and 491 Hamming ball bounds. The projections use nonzero minors modulo 1009 to certify real rank lower bounds.

[Prefixes.lean](Prefixes.lean), run as in [the width test](directions.md#reproduction-and-attribution) with that filename, checks all bucket and gap orders in the hit calculation, the mixed prefix identity, independence by the first changed gap, the rank loss on restricting a map and the final distance arithmetic. Lean 4.19.0 with trust zero and warnings as errors reported only standard axioms. The two-basis selection, geometric restrictions, counting, simultaneous quantifiers and asymptotics are by hand.
