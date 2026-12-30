# Which single scalar survives deletion of all the bits?

Start with only the partial matching pairs $E$ and the labeled exits $Y$ from [the fixed dictionary](statement.md). On the fixed $k$ labels $T$ let $`f_i`$ count the own flags, so $`0\le f_i\le3`$. Add exactly one coordinate

```math
 H=\sum_{i\in T} x_i(d f_i-a).
```

The bits are free in generating the hull and **absent** from its display. Take integers $`d\gt 0`$ and $a$. This covers a uniform rational pair of coefficients for the bit sum and product sum by rescaling, possibly reversing sign. A fixed linear combination of the retained data can always be subtracted first. In particular the sum of XORs on $T$ corresponds to $d=2,a=3$ after subtracting all own flags in $T$ and reversing sign.

* At $`0\lt a\lt 3d`$ the switched copies, grouped dimension bound and sparse strengthening of [the XOR comparison](availability.md) hold, even when $T$ is a small part of the labels. The exact counts below apply to displayed generators and also describe all raw ties.
* At $a\le0$ or $a\ge3d$, including the unsigned product sum $a=0$, the hull is an interval of affine height over the row matching hull. It has a polynomial rectangle cover of positive support slacks. Thus for $m$ polynomial in $n$ and sufficiently large $n$, even a projection of a face onto the correlation polytope $`C_n`$ is impossible.

These conclusions concern the indicated uniform two-coefficient family. They do not classify arbitrary individual weights or all possible encodings in one real coordinate.

## Interior prices

Write $J$ for the active labels. Use the integral change of coordinates

```math
 \lambda=\max(0,d-a),\qquad
 K=H-\lambda\sum_{i\in T} f_i,\qquad
 c=3d-a-3\lambda>0,\qquad L=3d+1.
```

Use this same shear on the two other polytopes in the identity $P+Q=R$. Use the [forced readers and grouping](availability.md#a-forced-product-in-the-matching-coordinates) with $n\ge3$, $q=\binom{n+1}2$ and $k\ge2(n+1)(n-1)+3q$. In particular choose all active labels from $T$ away from the external rows. There is at most one legal own flag per inactive label, even when the prescribed fallback on its external row is its own. Let $`A_0`$ count rows with permitted choices and $`y_*`$ be the root flag as in that construction. Use

```math
 u_0=L A_0+y_*+3K-c\sum_{i\in J}f_i.
```

For an active label the deficit beyond the row terms is exactly

```math
 (3d-a)f_i-3x_i(df_i-a)
 =(3d-a) f_i(1-x_i)+a(3-f_i)x_i.
```

Thus it counts at least one per disagreement, vanishing exactly when $`f_i=3x_i`$. For an inactive label in $T$ write $`b_i`$ for the number of its ports making forbidden choices. Then $`f_i\le1+b_i`$, so

```math
 x_i(df_i-a)-\lambda f_i\le d b_i.
```

Indeed the best contribution before shearing is zero at zero flags and $\lambda$ at one, and rises by at most $d$ for each further flag. Outside $T$ there is no bit term. Since the $`b_i`$ count distinct rows, the deficit from $Ls+1$ is at least the total forbidden row count plus all active disagreements and the root flag loss.

Double the primary and apply the same enabled and disabled pair prices as in [the switch proof](availability.md#independent-switching-inverse-and-controls). Every positive secondary term requires a distinct bad row or binding. Maximum $2(Ls+1)$ requires the same legal bound choices and has unit gap on losing generators. Conversely all prescribed words and inputs attain it by taking each inactive bit to maximize its own term. For an inactive label in $T$ the winning contribution to $K$ is zero. Therefore

```math
 K=c\sum_{i\in J} x_i
```

on this face. As before the active copy bits are read from the path flags, including the root. All row choices are recovered from the selected monomials and $H$ from $K$ and the flags. In particular the affine inverse on the displayed coordinates holds for every word. Only the external triple changes under switching **in the sheared chart**. Without the shear, the change in $H$ can be nonzero at an inactive own fallback when $`a\lt d`$.

At an inactive label in $T$, zero flags require bit zero. A single flag requires one if $`a\lt d`$, zero if $`a\gt d`$, and permits either if $a=d$. Hence for each winning displayed record the exact number of raw configurations is

```math
 2^{m-k+t},\qquad t=\#\{i\in T\setminus J:f_i=1,\ a=d\}.
```

All these ties survive any secondary score on the display. Outside $T$ the bits are arbitrary. Their designated products are their bits times the corresponding known flags. The same rule holds at the tied labels inside $T$. At a uniquely fixed inactive label each designated product equals its own flag when $`a\lt d`$ and zero when $`a\gt d`$. Active products equal their path bits. Thus even a unique displayed winner need not determine all the raw data. This version makes no claim to recover nonport products.

Let $D=\binom s2+sm+1$. Define $W$ as in [the alignment theorem](span.md#statement) in the sheared chart with pivot $`u_K=6`$ and integral coefficient bound $4L+1$. This bound includes the doubled allowed pair rewards and the secondary changes. The sparse price and shear use $O(m(\log(2m)+\log(2d)))$ indexed bits, with $O(D\log(2d))$ bits for a dense price. The same magnitude bound suffices after undoing the shear on prices since subtracting $6\lambda$ changes only exit prices. Coordinate magnitudes on generators are $O(md)$, so the [secondary gap prescription](paired.md#inverse-and-price-accounting) costs an additional $O(\log(2m)+\log(2d))$ bits beyond secondary precision. There is no hypothesis on how many such scores can be listed cheaply.

For $`b\lt (3/2)^n`$ inequalities on the positive side and $h=s-6(q-1)$ the [grouped exchange](availability.md#independent-switching-inverse-and-controls) gives

```math
 \dim Q\ge\dim W\ge\binom h2-3m+h(m-1)-(q-1).
```

The same price proof applies to [the sparse comparison with complementary bridge rows](sparse.md#variant-keeping-rows-and-just-the-xor-sum). Use its exact capacity, replacing the requirement on available labels by $`k\ge\sum_i\ell_i+2r`$. Continue to count the total rows using $m$. Omit the root bonus and double the primary without any secondary term. That construction controls each switch by its permitted rows. Its maximum is $2Ls$ and its inverse again reads only active flags and row choices. The same raw multiplicity formula applies. Replace $q$ by $r$ in the grouped bound when $b$ is less than the ordinary extension complexity of the chosen stable-set polytope. It follows that for any fixed $p$ at $`b\le m^p`$, the [published quantitative input](sparse.md#quantitative-regimes) gives

```math
 k\ge C_p\log(2m)\log\log(4m)
 \quad\Longrightarrow\quad D-\dim W=O_p(m\log(2m)\log\log(4m))
```

for sufficiently large $m$. This strengthens the full-label XOR statement by allowing ties among the hidden bits.

## Endpoints and exterior prices

If $a\le0$ every coefficient $`df_i-a`$ is nonnegative. The interval for $H$ over each row generator has endpoints zero and $`A=\sum_{i\in T}(df_i-a)`$, attained by the all-zero and all-one inputs. For $a\ge3d$ these endpoints reverse. Their affine dependence on the row data gives the exact hull over fractional rows too. For any convex decomposition of the rows use the same interpolation parameter between the two endpoints on every generator. Conversely all raw generators satisfy the two affine bounds. At a nonzero scalar price the endpoint pins each bit with nonzero contribution. Every zero coefficient is a free bit. At zero price all bits are free. If $d=0$ the same interval proof applies for every $a$.

The row hull is a projection of perfect matching on two copies of the complete row graph, with $m$ labeled vertical edges joining each row to its twin. A pair in the first copy keeps its indicator. A vertical edge carries the labeled exit. To extend a row record, mirror its pairs in the second copy. Conversely the first copy and the vertical edges always decode a row record. With $p'$ first-copy pairs there are $(2p'-1)!!$ possible completions, including one when $p'=0$. The graph has $2s$ vertices and $F=2\binom s2+sm$ labeled edges, taking $`O(m^2\log(2m))`$ indexed bits. The two height bounds add $O(m)$ nonzeros and constants with $`O(\log(2m)+\log(2+|a|+d))`$ bits.

For completeness, $\rho$ denotes the minimum number of all-positive rectangles covering the positive entries of the support slack matrix on all directions and points. The lifted interval has $\rho\le F+\binom F2+2$. Here is the matching argument from [FACE](../face-transfer/count.md#proof) and [Rothvoß, pp. 3 and 6](https://arxiv.org/pdf/1311.2369#page=6), using the perfect matching inequalities of Edmonds. The degree equations, edge nonnegativity and odd-cut bounds still suffice with parallel labels by merging the labels and splitting each chosen edge in the required proportions. Missing edges are fixed to zero.

Use matching columns at each height endpoint. They generate the lift by the preceding interpolation. For each maximizing face take its tight defining inequalities. A column with positive slack must fail to be tight on one of them. An edge tight at zero gives one rectangle with all columns using it. A tight odd cut has exactly one crossing at equality. Every matching off that equality contains two distinct crossing edges, by parity. For each edge pair collect the directions admitting such a tight cut crossed by both edges and the columns using both edges. They form a positive rectangle. The two height bounds need one rectangle each. This covers every positive entry, and a fixed convex decomposition per column extends it to all points since slacks are nonnegative. Projection pulls back directions and chooses one preimage per point. Faces inherit the bound by exposing any subface upstairs and restricting columns.

Thus $`C_n`$ as the image of a face would force $`(3/2)^n\le F+\binom F2+2`$ by [the disjoint-pair bound](span.md#the-ordinary-correlation-price). This excludes the transfer itself in the stated polynomial regime, regardless of the number of hidden ties. No bound on the ordinary lift size of matching was used.

## Checks

[Threshold.lean](Threshold.lean) proves the active and inactive deficit bounds and both endpoint signs. The three declarations use `propext`, `Classical.choice` and `Quot.sound` with the [pinned invocation](paired.md#adverse-tests) using `Threshold.lean`. The simultaneous placement, affine reconstruction, rectangle cover and asymptotics are hand arguments.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/threshold.py`. The [script](threshold.py) checks $1482$ interior loss cases and $2304$ exterior and endpoint fibers. It also checks $2560$ complete switched charts at five prices on the same $34$ observed labels out of $36$. Raw multiplicities range from $4$ to $16384$ with no change to the displayed monomial selector.
