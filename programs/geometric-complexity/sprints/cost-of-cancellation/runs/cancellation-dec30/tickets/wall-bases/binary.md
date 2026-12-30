# A binary test on almost the entire price dimension

This control addresses redesign. It also distinguishes two operations. One can ask what a projected price family forces on the **original** active rows. One can separately ask how cheaply the projected target can stand on its own.

## Baseline at a segment

The [permutation control](../merged-fan/incidence.md#why-the-lift-hypothesis-matters) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` already defeats a small-cover theorem for arbitrary targets. Take the join of a segment and the permutahedron on $m$ letters. In dimension $d=m+1$ that segment lies in at least $m!$ different faces, one join per base vertex. A lift with $`O(d\log d)`$ inequalities follows from [Goemans, Theorem 3 and the following paragraph](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([published version](https://doi.org/10.1007/s10107-014-0757-1)) by scaling the base and adjoining the endpoint weights.

For **any** representation of this same target with $`b=O(d\log d)`$ positive inequalities and $J$ local negative winners, [equation (2)](walls.md) gives

```math
 \log_2\max_f\kappa_f\ \ge\ d\log_2 d-O(d\log\log d)-\log_2 J.
```

Thus changing the lift cannot remove the need for factorial-scale covers at this cost with few winners. The example below has binary coordinates, applies at every edge, and occurs as a specified projection of a correlation face. Logs below are binary.

## A tagged join of rows

Let $`m=2^\ell-1`$ with $`\ell\ge2`$. Write $`\psi(k)`$ for the $`\ell`$ bits of $k$ and all their distinct pair products, of total length $`a=\ell(\ell+1)/2`$. A row polytope $X$ is the hull of

```math
 (x,\psi(|x|)),\qquad x\in\{0,1\}^m,\qquad |x|=\sum_j x_j .
```

In particular the empty choice gives the origin. Its dimension is $m+a-1$. On a fixed weight-one layer the differences of data coordinates span the zero-sum space. Any affine relation therefore uses equal data coefficients. Their sum on a word is a linear function of the count bits. Those bits range over the full Boolean cube, on which the constant, singles and distinct pair monomials are independent by testing inputs of weights at most two. Thus the only relation is that the weight equals the encoded integer. Drop the low count bit to use full-dimensional binary coordinates, recovering it linearly when needed.

Let $P$ be the join of $T$ such rows, with $`T\ge3`$. A generator has one tag equal to one, its row entry in that block, and zeros in all other tags and blocks. Keep just $T-1$ tags using the sum equation. The dimension is

```math
 d=T(m+a)-1 .
```

The tags allow independent shifts of row scores up to one common constant. Hence independent nonempty row faces can all win at once. In one row $`k^2`$ is linear on the count features, since squaring the binary expansion uses just singles and pairs. Price by this square minus the odd numbers $`1,3,\ldots,2m-1`$ on the data in any order. The score is at most zero and equality selects exactly the prefixes. Consecutive prefixes recover the order. There are at least $m!$ different row faces.

In **any** edge of $P$ the two endpoints use at most two rows. Fix the whole row on each used block and select independent prefix faces on all untouched blocks. Every such join contains the edge, giving at least

```math
 F=(m!)^{T-2}                                                       \qquad (7)
```

different faces there. The same reasoning works for any face supported on $j$ rows with exponent $T-j$. In particular a face of dimension $k$ uses at most $k+1$ rows, by projection to the tags.

## Cost on all prices

Use the [launch sorting control](../../reports/2026-12-30-045327-startup.md) at `a87172cab578d9420cabbd9796f929329804ba3e` with the full count feature in place of a scalar height. For each row sort the $m$ data prices in decreasing order. For size $k$ add the first $k$ prices and the score of $`\psi(k)`$. Compare over $k$ and then over rows with the tag shifts. All ties are valid, including exchanges within equal data prices and ties of different sizes. One binary maximum suffices per comparator since the smaller output is obtained by subtraction. The [Ajtai–Komlós–Szemerédi size bound](https://doi.org/10.1007/BF02579338) gives $`O(Tm\log m)`$ physical binary maxima for one scalar support on all real prices. Affine operations allow signed coefficients and reuse.

For a lift, give row $i$ nonnegative masses $`\lambda_{ik}`$ for $`0\le k\le m`$. Their total over all rows is one. Row mass $`t_i=\sum_k\lambda_{ik}`$ gives its tag. Feed the sorting network backwards from the sum of the sorted binary prefixes with those masses. Read the count features as $`\sum_k\lambda_{ik}\psi(k)`$. At each comparator require the input sum equal to the output sum, with each input at most the high output. These two inequalities also force both inputs at least the low output. Thus the inputs are a convex mixture of the output pair and its swap. Permuting data positions preserves the row hull with all count features unchanged. This proves containment by backwards induction at positive mass after normalization. At zero mass all wires vanish. Actual sorting realizes every generator. Each row costs $`O(m\log m)`$ inequalities including its masses. This is the reverse-comparator principle of [Goemans](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [Kaibel and Pashkovich, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8). The cardinality-indicating application also appears in [Pashkovich, `2, p. 28 after Theorem 2.9](https://pure.mpg.de/rest/items/item_2520121_2/component/file_2520193/content#page=34). The feature map just reads linear combinations of the size indicators.

Thus $`Q=\{0\}`$ and $R=P$ have the asserted inequality cost. Prefix sums and partial sums of the masses avoid dense prefix wiring. Including the direct count readouts, $`O(Tm(\log m+a))`$ sparse entries with indexed locations and $`O(\log m)`$ bits per numerical coefficient suffice. The same entry order suffices for the scalar calculation. These counts concern existence with a fixed sorting network.

## Realization on correlation labels

Adapt the [block penalty at launch](../../reports/2026-12-30-045327-startup.md) by retaining row tags and all count features **separately**. Use $r$ blocks with $`r(m+a+2)\le n`$. In block $i$ use $m$ data bits $`x_{ib}`$ of sum $`s_i`$, flags $`y_i,z_i`$, $`\ell`$ bits encoding $`u_i`$ and $`\binom\ell2`$ auxiliary bits to record all products of its count bits. Use the negative of this nonnegative penalty as a price on $`C_n`$ after dropping constants.

```math
 (\sum_i y_i-1)^2+(\sum_i z_i-1)^2+\sum_{i\ge j}y_i z_j+
 \sum_i[(s_i-y_i-u_i)^2+(1-z_i)u_i].
```

To the penalty add all unused bits and, for each count-bit pair $v,w$ with auxiliary bit $p$, add $vw-2vp-2wp+3p$. Its four cases on $v,w$ give costs $3p,p,p,1-p$, respectively. All penalties are affine on correlation coordinates. At zero there is one selector block $i$ and one payload block $j$ with $`i\lt j`$. Block $i$ has a single one, say at $b$. The data in $j$ are arbitrary, with their count recorded correctly. Other blocks are empty. Conversely all these choices occur.

For each $`i\lt j`$ and $b$ take the following coordinates.

* The tag is $`x_{ib} z_j`$.
* The row data are the $m$ products $`x_{ib} x_{jc}`$.
* The row features are $`x_{ib}`$ times each of the actual count and auxiliary bits of $j$.

Only the designated row can be nonzero, even if the payload is empty. These are all singles or pairs of actual labels. Dropping dependent coordinates as above gives exactly $P$ with $`T=\binom r2m`$. The auxiliary product bits avoid requiring a triple in the readout. The penalty has $`O(n^2)`$ possible entries of $`O(\log n)`$ bits each, and the projection is a list of coordinate copies. The two repeated roles of a block in different generators are essential to the dimension count.

For all sufficiently large $n$ take $`\ell=\lfloor\log(n/\log n)\rfloor`$ and $`r=\lfloor n/(m+a+2)\rfloor`$. Then $`m=\Theta(n/\log n)`$, $`r=\Theta(\log n)`$, and for $D=n(n+1)/2$,

```math
 d=(1-O(1/\log n))D,\qquad
 (T-2)\log(m!)=\tfrac12 D\log D-O(D\log\log D).                 \qquad (8)
```

Indeed $`rm=n-O(n/\log n)`$, $`a=O(\log^2 n)`$ and $`T m=(rm)^2(1-1/r)/2`$. The projection discards only a vanishing fraction of the ambient dimension, yet the **entire** projected target has $`O(d\log d)`$ positive and scalar cost. The original unprojected face still contains all pair products in a free payload. The argument gives no such cheap description there.

## A consequence for every redesigned pair on this target

Fix any pair representing $P$ after common deletion. On each edge with $`\log J=o(d\log d)`$ and $`b=O(d\log d)`$, [equation (2)](walls.md) and (7)–(8) require

```math
 \log\kappa_f\ge(1/2-o(1))d\log d                                  \qquad (9)
```

except on witness mass at most $1/d$ for the price law of that edge. In particular with $`Q=\{0\}`$ this holds on **every edge in every such lift**. It also forces the distance from independent blocks measured in [the growing-parameter test](walls.md#rates). For each fixed $s$, one must set aside $`\Omega(d\log d)`$ rows plus common dimensions in total before independent blocks of size at most $s$ can remain. These bounds concern all presentations of the chosen size, even with free equalities, unbounded fibers and arbitrary real coefficients. They do not rely on the internal structure of a particular sorting network.

Thus neither binary coordinates nor retaining $(1-o(1))D$ dimensions of a correlation face can justify an upper bound strong enough by itself to beat the counting scale. The [interpolation test](exchange.md) explains what changes when many negative winners are permitted. The [pullback](restriction.md) applies this same test to the original lift without assuming that an active basis projects to a basis.
